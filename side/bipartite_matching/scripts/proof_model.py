#!/usr/bin/env python3
"""Generate one proof body for a frozen Lean task using the pinned local model."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import time

import local_model as model
from proof_check import ROOT, task_by_id, safe_run_id, sha256

MAX_HINT_BYTES = 16 * 1024
MAX_FEEDBACK_BYTES = 3000
HINT_HEADER = "Proof-outline hint (additional mathematical guidance):\n"
FEEDBACK_HEADER = "Previous candidate and verifier feedback (repair the same fixed declaration):\n"

SYSTEM = ("You are a Lean 4.15 proof assistant. Return only a complete proof term "
          "starting with by, optionally in one lean code fence. Prove the exact "
          "given declaration. Do not change its assumptions or conclusion. "
          "Do not use sorry, admit, new axioms, native_decide, run_tac, or imports. "
          "Only the provided definitions and imported generic library are available.")


def extract_proof(answer):
    text = answer.strip()
    if text.startswith("```"):
        match = re.fullmatch(r"```(?:lean|lean4)?\s*\n(.*?)\n```", text, re.S)
        if not match or text.count('```') != 2:
            raise ValueError("Expected one complete Lean fence and no extra prose.")
        text = match.group(1).strip()
    if not re.match(r"by\b", text):
        raise ValueError("Expected a proof body beginning with by.")
    return text + "\n"


def read_hint(hint_file):
    """Read one bounded UTF-8 hint; preserve exact bytes for provenance."""
    if hint_file is None:
        return None
    path = Path(hint_file).resolve()
    with path.open("rb") as stream:
        data = stream.read(MAX_HINT_BYTES + 1)
    if len(data) > MAX_HINT_BYTES:
        raise ValueError("Hint file exceeds 16 KiB.")
    text = data.decode("utf-8")
    if not text.strip():
        raise ValueError("Hint file must not be empty.")
    return {"source": str(path), "bytes": data, "text": text,
            "sha256": hashlib.sha256(data).hexdigest()}


def read_feedback(feedback_file):
    """Read a bounded repair context; retain exactly what the model receives."""
    if feedback_file is None:
        return None
    path = Path(feedback_file).resolve()
    with path.open("rb") as stream:
        data = stream.read(MAX_FEEDBACK_BYTES + 1)
    if len(data) > MAX_FEEDBACK_BYTES:
        raise ValueError("Feedback file exceeds 3000 bytes.")
    text = data.decode("utf-8")
    if not text.strip():
        raise ValueError("Feedback file must not be empty.")
    return {"source": str(path), "bytes": data, "text": text,
            "sha256": hashlib.sha256(data).hexdigest()}


def generate(task_id, mode, seed, run_id, timeout, hint_file=None, feedback_file=None):
    pipeline_start = time.monotonic()
    safe_run_id(run_id)
    hint = read_hint(hint_file)
    feedback = read_feedback(feedback_file)
    task = task_by_id(task_id)
    config = model.load_config(required=True)
    name = model.model_name(config)
    engine = model.server_start()
    info = model.model_info(name)
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())["model"]
    if (name, info.get("digest")) != (lock["name"], lock["digest"]):
        raise ValueError("Model identity differs from model-lock.json.")
    if info.get("details", {}).get("family") != "qwen3":
        raise ValueError("This renderer supports the pinned Qwen3 family only.")
    if config.get("prompt_format") != "qwen3-official-raw-v1":
        raise ValueError("Unsupported prompt format.")
    basic = (ROOT / "lean/MatchingProofs/Basic.lean").read_text()
    prompt = (
        "Prove the following general mathematical statement in Lean 4.15.0.\n"
        "Available import: MatchingProofs.Basic. No reference proof module is imported.\n"
        "The full contents of Basic are:\n\n" + basic +
        "\nTask: " + task["statement_en"] + "\n\n"
        "Frozen declaration:\n" + task["declaration"] + " :=\n\n"
    )
    if hint is not None:
        prompt += HINT_HEADER + hint["text"] + "\n\n"
    if feedback is not None:
        prompt += FEEDBACK_HEADER + feedback["text"] + "\n\n"
    prompt += "Return only the proof body, beginning with by.\n"
    if re.search(r"<\|[^>]*\|>", prompt + SYSTEM):
        raise ValueError("Special chat tokens are not permitted in source prompts.")
    rendered = ("<|im_start|>system\n" + SYSTEM + "<|im_end|>\n"
                "<|im_start|>user\n" + prompt + "<|im_end|>\n"
                "<|im_start|>assistant\n")
    if mode == "cheap":
        rendered += "<think>\n\n</think>\n\n"
    options = dict(config["options"])
    budget = config["budgets"][mode]
    allowance = max(1024, len(rendered.encode()) + 512)
    if options["num_ctx"] <= budget + allowance:
        raise ValueError("Context budget insufficient for conservative input allowance.")
    options.update(seed=seed, num_predict=budget)
    out = ROOT / "runs/proofs" / run_id
    out.mkdir(parents=True, exist_ok=False)
    request = {"model": name, "prompt": rendered, "raw": True, "stream": False,
               "think": mode == "think", "keep_alive": 0, "options": options}
    metadata = {
        "schema_version": 1, "purpose": "setup/development proof generation",
        "started_utc": model.utc_now(), "task_id": task_id, "task": task,
        "run_id": run_id, "mode": mode, "seed": seed, "config": config,
        "engine": engine, "model": info,
        "generator_source_sha256": sha256(Path(__file__)),
        "proof_outline_supplied": hint is not None,
        "compiler_feedback_supplied": feedback is not None,
        "assistance": {
            "condition": (
                "proof_outline_and_compiler_feedback" if hint is not None and feedback is not None
                else "compiler_feedback" if feedback is not None
                else "proof_outline_hint" if hint is not None else "none"
            ),
            "hint_source": hint["source"] if hint is not None else None,
            "hint_sha256": hint["sha256"] if hint is not None else None,
            "hint_bytes": len(hint["bytes"]) if hint is not None else 0,
            "hint_snapshot": "hint.txt" if hint is not None else None,
            "feedback_source": feedback["source"] if feedback is not None else None,
            "feedback_sha256": feedback["sha256"] if feedback is not None else None,
            "feedback_bytes": len(feedback["bytes"]) if feedback is not None else 0,
            "feedback_snapshot": "feedback.txt" if feedback is not None else None,
        },
        "task_manifest_sha256": sha256(ROOT / "proofs/tasks.json"),
        "basic_sha256": sha256(ROOT / "lean/MatchingProofs/Basic.lean"),
        "model_lock_sha256": sha256(ROOT / "configs/model-lock.json"),
        "official_template_sha256": sha256(ROOT / "configs/qwen3-official-chat-template.txt"),
        "raw_prompt_sha256": hashlib.sha256(rendered.encode()).hexdigest(),
        "reference_proof_supplied": False, "executed_proof": False,
        "context_allowance_bytes_plus_512": allowance, "status": "running",
        "token_note": "Ollama eval_count includes its reported output tokens; retain full thinking and response.",
    }
    if hint is not None:
        (out / "hint.txt").write_bytes(hint["bytes"])
    if feedback is not None:
        (out / "feedback.txt").write_bytes(feedback["bytes"])
    model.save_json(out / "request.json", request)
    model.save_json(out / "metadata.json", metadata)
    (out / "prompt.txt").write_text(prompt)
    start = time.monotonic()
    metadata["setup_wall_seconds"] = start - pipeline_start
    try:
        response = model.api("/api/generate", request, timeout=timeout)
        model.save_json(out / "response.json", response)
        metadata["usage"] = {k: v for k, v in response.items()
                             if k.endswith("_count") or k.endswith("_duration")}
        metadata["done_reason"] = response.get("done_reason")
        if response.get("done") is not True or response.get("done_reason") == "length":
            raise ValueError("Incomplete or token-limited generation; no proof extracted.")
        proof = extract_proof(response.get("response", ""))
        (out / "candidate.leanproof").write_text(proof)
        metadata.update(status="generated", proof_sha256=sha256(out / "candidate.leanproof"))
    except Exception as exc:
        metadata.update(status="generation_failed", error=str(exc))
        if not (out / "response.json").exists():
            model.save_json(out / "response.json", {"error": str(exc)})
    finally:
        metadata.update(finished_utc=model.utc_now(), wall_seconds=time.monotonic() - start,
                        total_wall_seconds=time.monotonic() - pipeline_start,
                        wall_seconds_scope="API request, response persistence, and proof extraction")
        model.save_json(out / "metadata.json", metadata)
    print(json.dumps({"directory": str(out), "status": metadata["status"],
                      "usage": metadata.get("usage", {}), "wall_seconds": metadata["wall_seconds"]}))
    return metadata["status"] == "generated"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", required=True)
    p.add_argument("--mode", choices=["cheap", "think"], required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--run-id", required=True)
    p.add_argument("--timeout", type=float, default=1800)
    p.add_argument("--hint-file", type=Path,
                   help="Optional UTF-8 proof outline (at most 16 KiB); saved and hashed with the run.")
    p.add_argument("--feedback-file", type=Path,
                   help="Optional UTF-8 previous candidate and verifier feedback (at most 3000 bytes); saved and hashed.")
    a = p.parse_args()
    return 0 if generate(a.task, a.mode, a.seed, a.run_id, a.timeout,
                         hint_file=a.hint_file, feedback_file=a.feedback_file) else 1


if __name__ == "__main__":
    raise SystemExit(main())

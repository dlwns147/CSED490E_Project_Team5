#!/usr/bin/env python3
"""Generate a symbolic weak-duality plan locally, then run the unchanged Lean gate."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time

import local_model as model
import lean_export
from proof_check import ROOT, task_by_id, safe_run_id, sha256
from proof_model import read_hint, HINT_HEADER
from proof_plan import MAX_PLAN_BYTES

RULES_FILE = Path("prompts/proof_plan_rules_v1.txt")
HINT_FILE = Path("prompts/weak_duality_partition_hint.txt")
RULES_FILES = {"v1": RULES_FILE, "v2": Path("prompts/proof_plan_rules_v2.txt")}
SOURCE_FILES = (
    "scripts/plan_model.py", "scripts/proof_model.py", "scripts/local_model.py",
    "scripts/proof_plan.py", "scripts/plan_check.py", "scripts/lean_export.py",
    "scripts/proof_check.py", "scripts/lean_env.py", "proofs/tasks.json",
    "lean/MatchingProofs/Basic.lean", "lean/ProofAudit.lean", "lean/lake-manifest.json",
    "configs/model.json", "configs/model-lock.json", "configs/qwen3-official-chat-template.txt",
    str(RULES_FILE), str(HINT_FILE),
)
SYSTEM = (
    "You construct symbolic mathematical proofs using only the supplied rule language. "
    "Return only one complete JSON proof plan, optionally in one json code fence. "
    "Prove the exact target under the fixed hypotheses. Do not emit Lean code, invent "
    "rules or assumptions, or change the goal. Every node must use existing premises."
)


def extract_plan(answer):
    """Remove at most one enclosing fence; do not repair or interpret the JSON."""
    if not isinstance(answer, str):
        raise ValueError("Expected text in the final response.")
    text = answer.strip()
    if text.startswith("```"):
        match = re.fullmatch(r"```(?:json)?[ \t]*\n(.*?)\n```", text, re.S)
        if not match or text.count("```") != 2:
            raise ValueError("Expected one complete JSON fence with no extra prose.")
        text = match.group(1).strip()
    if not text:
        raise ValueError("Empty final response; thinking is not a candidate.")
    if len((text + "\n").encode("utf-8")) > MAX_PLAN_BYTES:
        raise ValueError("Candidate exceeds the 64 KiB plan limit.")
    return text + "\n"


def build_prompt(task, basic, rules, hint):
    return (
        "Construct a general weak-duality proof as a symbolic JSON plan.\n"
        "The exact Lean declaration will be checked after deterministic export.\n"
        "Available import: MatchingProofs.Basic. Its full contents are:\n\n" + basic +
        "\nTask: " + task["statement_en"] + "\nFrozen declaration:\n" +
        task["declaration"] + "\n\n" + HINT_HEADER + hint +
        "\n\nRule language and output contract:\n" + rules +
        "\nReturn only your complete JSON plan.\n"
    )


def prepare(mode, seed, rules_version="v1"):
    if mode not in ("cheap", "think") or type(seed) is not int:
        raise ValueError("Expected cheap/think mode and an integer seed.")
    task = task_by_id("weak_duality")
    if task["declaration"] != lean_export.DECLARATION:
        raise ValueError("Frozen task changed; review the structured-plan adapter.")
    hint = read_hint(ROOT / HINT_FILE)
    if rules_version not in RULES_FILES:
        raise ValueError("Unknown rule-language version.")
    rules = read_hint(ROOT / RULES_FILES[rules_version])
    basic = (ROOT / "lean/MatchingProofs/Basic.lean").read_text(encoding="utf-8")
    prompt = build_prompt(task, basic, rules["text"], hint["text"])
    if re.search(r"<\|[^>]*\|>", prompt + SYSTEM):
        raise ValueError("Special chat tokens are not permitted in source prompts.")
    rendered = ("<|im_start|>system\n" + SYSTEM + "<|im_end|>\n"
                "<|im_start|>user\n" + prompt + "<|im_end|>\n"
                "<|im_start|>assistant\n")
    if mode == "cheap":
        rendered += "<think>\n\n</think>\n\n"
    config = model.load_config(required=True)
    if config.get("prompt_format") != "qwen3-official-raw-v1":
        raise ValueError("Unsupported prompt format.")
    options = dict(config["options"])
    budget = config["budgets"][mode]
    allowance = max(1024, len(rendered.encode("utf-8")) + 512)
    if options["num_ctx"] <= budget + allowance:
        raise ValueError("Context budget insufficient for conservative input allowance.")
    options.update(seed=seed, num_predict=budget)
    return task, hint, rules, config, prompt, rendered, options, allowance


def generate(mode, seed, run_id, timeout=1800, rules_version="v1"):
    started = time.monotonic()
    safe_run_id(run_id)
    safe_run_id(run_id + "-check")
    for path in (ROOT / "runs/plan_model" / run_id, ROOT / "runs/plans" / run_id,
                 ROOT / "runs/proofs" / (run_id + "-check")):
        if path.exists():
            raise FileExistsError("Run artifact already exists: " + str(path))
    task, hint, rules, config, prompt, rendered, options, allowance = prepare(mode, seed, rules_version)
    name = model.model_name(config)
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    engine = model.server_start()
    info = model.model_info(name)
    if (name, info.get("digest")) != (lock["model"]["name"], lock["model"]["digest"]):
        raise ValueError("Model identity differs from model-lock.json.")
    if info.get("details", {}).get("family") != "qwen3":
        raise ValueError("Only the pinned Qwen3 family is supported.")
    if engine.get("version") != lock["engine_version"]:
        raise ValueError("Engine version differs from model-lock.json.")
    # Fail before generation if provenance inputs cannot be read.
    files = list(dict.fromkeys((*SOURCE_FILES, str(RULES_FILES[rules_version]))))
    hashes = {f: sha256(ROOT / f) for f in files}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True, check=True).stdout.strip()
    state = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all",
                            "--", *files], cwd=ROOT, capture_output=True,
                           text=True, check=True).stdout.splitlines()
    out = ROOT / "runs/plan_model" / run_id
    out.mkdir(parents=True, exist_ok=False)
    request = {"model": name, "prompt": rendered, "raw": True, "stream": False,
               "think": mode == "think", "keep_alive": 0, "options": options}
    metadata = {
        "schema_version": 1, "purpose": "development structured-plan model experiment",
        "started_utc": model.utc_now(), "run_id": run_id, "task": task,
        "mode": mode, "seed": seed, "config": config, "engine": engine, "model": info,
        "status": "running", "lean_verified": False, "model_calls": 0,
        "source_commit": commit, "source_git_status": state, "source_sha256": hashes,
        "raw_prompt_sha256": hashlib.sha256(rendered.encode()).hexdigest(),
        "reference_proof_supplied": False, "human_solution_plan_supplied": False,
        "assistance": {"condition": "partition_hint_and_rule_language",
                       "rules_version": rules_version,
                       "hint_sha256": hint["sha256"], "hint_bytes": len(hint["bytes"]),
                       "rules_sha256": rules["sha256"], "rules_bytes": len(rules["bytes"]),
                       "feedback_supplied": False},
        "context_allowance_bytes_plus_512": allowance,
        "usage": None, "usage_known": False,
        "token_note": "Runtime output count includes thinking. Subordinate exporter reports only its own zero model calls.",
    }
    (out / "hint.txt").write_bytes(hint["bytes"])
    (out / "rules.txt").write_bytes(rules["bytes"])
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")
    model.save_json(out / "request.json", request)
    model.save_json(out / "metadata.json", metadata)
    phase = "generation"
    api_start = time.monotonic()
    metadata["setup_wall_seconds"] = api_start - started
    try:
        metadata["model_calls"] = 1
        response = model.api("/api/generate", request, timeout=timeout)
        model.save_json(out / "response.json", response)
        metadata["usage"] = {k: v for k, v in response.items()
                             if k.endswith("_count") or k.endswith("_duration")}
        metadata["usage_known"] = all(
            type(metadata["usage"].get(k)) is int and metadata["usage"][k] >= 0
            for k in ("prompt_eval_count", "eval_count"))
        metadata["done_reason"] = response.get("done_reason")
        if response.get("done") is not True or response.get("done_reason") == "length":
            metadata.update(status="GENERATION_INCOMPLETE",
                            error="Incomplete or token-limited generation; no plan extracted.")
            return metadata
        phase = "extraction"
        candidate = extract_plan(response.get("response", ""))
        phase = "candidate_persistence"
        source = out / "candidate.json"
        source.write_text(candidate, encoding="utf-8")
        metadata["candidate_plan_sha256"] = sha256(source)
        metadata["generation_wall_seconds"] = time.monotonic() - api_start
        metadata["status"] = "GENERATED"
        phase = "validation_export_verification"
        metadata["plan_run_id"] = run_id
        verify_start = time.monotonic()
        try:
            checked = lean_export.run(source, run_id, verify=True)
        finally:
            metadata["validation_export_verification_seconds"] = time.monotonic() - verify_start
        if checked.get("plan_sha256") != metadata["candidate_plan_sha256"]:
            raise RuntimeError("Validated plan does not match the extracted model candidate.")
        metadata.update(status=checked["status"],
                        lean_verified=checked.get("lean_verified", False),
                        plan_error=checked.get("error"),
                        plan_report=str(ROOT / "runs/plans" / run_id / "report.json"))
        return metadata
    except Exception as exc:
        metadata.update(status=("GENERATION_FAILED" if phase == "generation"
                                else "OUTPUT_FORMAT_REJECTED" if phase == "extraction"
                                else "INFRASTRUCTURE_ERROR"), error=str(exc))
        if not (out / "response.json").exists():
            model.save_json(out / "response.json", {"error": str(exc)})
        return metadata
    finally:
        metadata.setdefault("generation_wall_seconds", time.monotonic() - api_start)
        metadata.update(finished_utc=model.utc_now(), total_wall_seconds=time.monotonic() - started)
        model.save_json(out / "metadata.json", metadata)
        print(json.dumps({"run_id": run_id, "status": metadata["status"],
                          "usage": metadata.get("usage"),
                          "report": str(out / "metadata.json")}), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--mode", choices=("cheap", "think"), required=True)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--run-id", required=True)
    p.add_argument("--timeout", type=float, default=1800)
    p.add_argument("--rules-version", choices=tuple(RULES_FILES), default="v1")
    a = p.parse_args()
    result = generate(a.mode, a.seed, a.run_id, a.timeout, a.rules_version)
    return 0 if result["status"] == "ACCEPTED" else 1


if __name__ == "__main__":
    raise SystemExit(main())

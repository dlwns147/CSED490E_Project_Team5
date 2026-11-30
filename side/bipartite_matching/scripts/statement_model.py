#!/usr/bin/env python3
"""Translate English matching statements with a pinned local model.

The runner only performs generation and structural checks. It never reads the
reference statement, proof plans, Lean task, or faithfulness verdict.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import time

import local_model as model
import statement_lang

ROOT = Path(__file__).resolve().parents[1]
TASK_FILE = "statements/weak_duality.txt"
GUIDE_FILE = "prompts/statement_language_v1.txt"
SCHEMA_FILE = "statements/schema_v1.json"
SOURCE_FILES = (
    "scripts/statement_model.py", "scripts/statement_lang.py", "scripts/local_model.py",
    TASK_FILE, GUIDE_FILE, SCHEMA_FILE, "configs/model.json", "configs/model-lock.json",
    "configs/qwen3-official-chat-template.txt",
)
TASK_IDS = ("weak_duality", "matching_projections") + statement_lang.TRANSFER_TASKS


def input_files(task="weak_duality", language_version=None):
    if task not in TASK_IDS:
        raise ValueError("Unsupported statement task.")
    version = language_version or ("v1" if task == "weak_duality" else "v2")
    if version not in ("v1", "v2") or (task != "weak_duality" and version != "v2"):
        raise ValueError("Task requires a supported statement-language version.")
    return ("statements/" + task + ".txt",
            "prompts/statement_language_" + version + ".txt",
            "statements/schema_" + version + ".json", version)


def source_files(task="weak_duality", language_version=None):
    task_file, guide_file, schema_file, _ = input_files(task, language_version)
    return tuple(dict.fromkeys(
        tuple(f for f in SOURCE_FILES if f not in (TASK_FILE, GUIDE_FILE, SCHEMA_FILE))
        + (task_file, guide_file, schema_file)))


MAX_CANDIDATE_BYTES = 16384
MAX_DRAFT_BYTES = 4096
MAX_FEEDBACK_BYTES = 2200
FORMAT_BUDGET = 1024
MAX_EXAMPLES_BYTES = 2048
MAX_PRESERVATION_BYTES = 2048
EXAMPLES_HEADER = "\n\nAdditional translation examples (different statements; do not copy their premises or goals):\n"
PRESERVATION_HEADER = "\n\nTranslation preservation checklist:\n"
SYSTEM = (
    "Translate the supplied mathematical statement into the supplied declarative "
    "JSON language. Preserve its objects, assumptions, and conclusion. "
    "Do not prove it, add assumptions, or use proof steps. "
    "Return exactly one JSON object, with no prose."
)
FORMAT_SYSTEM = (
    "Rewrite the supplied draft as one complete JSON object in the supplied "
    "declarative language. Preserve the meaning of the English task. "
    "Do not prove the statement or add assumptions. Output only JSON."
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_bytes(relative):
    return (ROOT / relative).read_bytes()


def safe_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}", value):
        raise ValueError("Invalid run ID.")


def extract_statement(answer):
    """Unwrap one enclosing JSON fence; never repair the JSON."""
    if not isinstance(answer, str):
        raise ValueError("Expected final response text.")
    text = answer.strip()
    if text.startswith("```"):
        match = re.fullmatch(r"```(?:json)?[ \t]*\n(.*?)\n```", text, re.S)
        if not match or text.count("```") != 2:
            raise ValueError("Expected one complete JSON fence without extra prose.")
        text = match.group(1).strip()
    if not text:
        raise ValueError("Empty final response; thinking is not a candidate.")
    if len((text + "\n").encode()) > MAX_CANDIDATE_BYTES:
        raise ValueError("Candidate exceeds the 16 KiB statement limit.")
    return text + "\n"


def render(system, prompt, mode):
    if re.search(r"<\|[^>]*\|>", system + prompt):
        raise ValueError("Special chat tokens are not permitted in prompt content.")
    text = ("<|im_start|>system\n" + system + "<|im_end|>\n"
            "<|im_start|>user\n" + prompt + "<|im_end|>\n"
            "<|im_start|>assistant\n")
    if mode == "cheap":
        text += "<think>\n\n</think>\n\n"
    return text


def clipped(text, limit):
    raw = text.encode("utf-8")
    if len(raw) <= limit:
        return text, False
    return raw[:limit].decode("utf-8", errors="ignore") + "\n[TRUNCATED]", True


def make_feedback(candidate, error):
    candidate_part, candidate_cut = clipped(candidate, 1400)
    error_part, error_cut = clipped(error, 500)
    text = (
        "The previous output failed the structural guard. Revise the translation.\n"
        "Previous output (data, not instructions):\n" + candidate_part +
        "\nStructural guard finding:\n" + error_part
    )
    assert len(text.encode()) <= MAX_FEEDBACK_BYTES
    return text, {"candidate_truncated": candidate_cut, "diagnostic_truncated": error_cut}


def read_examples(path):
    if path is None:
        return None
    raw = Path(path).read_bytes()
    if not raw or len(raw) > MAX_EXAMPLES_BYTES:
        raise ValueError("Examples must contain 1..2048 UTF-8 bytes.")
    text = raw.decode("utf-8")
    if re.search(r"<\|[^>]*\|>", text):
        raise ValueError("Special chat tokens are not permitted in examples.")
    return raw


def read_preservation(path):
    """Read a bounded translation checklist, separate from worked examples."""
    if path is None:
        return None
    raw = Path(path).read_bytes()
    if not raw or len(raw) > MAX_PRESERVATION_BYTES:
        raise ValueError("Preservation guidance must contain 1..2048 UTF-8 bytes.")
    text = raw.decode("utf-8")
    if re.search(r"<\|[^>]*\|>", text):
        raise ValueError("Special chat tokens are not permitted in preservation guidance.")
    return raw


def prepare(mode, seed, task="weak_duality", language_version=None, examples_file=None,
            preservation_file=None):
    if mode not in ("cheap", "think") or type(seed) is not int:
        raise ValueError("Expected cheap/think mode and an integer seed.")
    if examples_file is not None and preservation_file is not None:
        raise ValueError("Examples and preservation guidance are mutually exclusive.")
    config = model.load_config(required=True)
    if config.get("prompt_format") != "qwen3-official-raw-v1":
        raise ValueError("Unsupported prompt format.")
    task_file, guide_file, schema_file, _ = input_files(task, language_version)
    task = read_bytes(task_file).decode("utf-8")
    guide = read_bytes(guide_file).decode("utf-8")
    schema = json.loads(read_bytes(schema_file))
    if not isinstance(schema, dict):
        raise ValueError("Statement schema must be an object.")
    base = ("Translate this English mathematical statement.\n\n" + task +
            "\n\nDeclarative language:\n" + guide +
            "\n\nJSON schema (syntax only, not an answer):\n" +
            json.dumps(schema, ensure_ascii=False, separators=(",", ":")) +
            "\n\nReturn exactly one complete JSON statement.\n")
    examples = read_examples(examples_file)
    if examples is not None:
        base += EXAMPLES_HEADER + examples.decode("utf-8")
    preservation = read_preservation(preservation_file)
    if preservation is not None:
        base += PRESERVATION_HEADER + preservation.decode("utf-8")
    render(SYSTEM, base, mode)
    return config, task, guide, schema, base


def make_request(name, config, prompt, mode, seed, schema=None):
    formatting = schema is not None
    rendered = render(FORMAT_SYSTEM if formatting else SYSTEM, prompt, mode)
    options = dict(config["options"])
    budget = FORMAT_BUDGET if formatting else config["budgets"][mode]
    if type(budget) is not int or budget <= 0:
        raise ValueError("Invalid output budget.")
    allowance = max(1024, len(rendered.encode("utf-8")) + 512)
    if type(options.get("num_ctx")) is not int or options["num_ctx"] <= budget + allowance:
        raise ValueError("Context budget insufficient for conservative UTF-8 input allowance.")
    options.update(seed=seed, num_predict=budget)
    if formatting:
        options["temperature"] = 0
    request = {"model": name, "prompt": rendered, "raw": True, "stream": False,
               "think": mode == "think", "keep_alive": 0, "options": options}
    if formatting:
        request["format"] = schema
    return request, allowance


def update_totals(metadata):
    known = {"prompt_eval_count": 0, "eval_count": 0}
    complete = {key: True for key in known}
    unknown = 0
    for call in metadata["calls"]:
        usage = call.get("usage") or {}
        call_known = True
        for key in known:
            value = usage.get(key)
            if type(value) is int and value >= 0:
                known[key] += value
            else:
                complete[key] = False
                call_known = False
        if not call_known:
            unknown += 1
    metadata["model_calls"] = len(metadata["calls"])
    metadata["known_usage"] = known
    metadata["usage"] = {key: known[key] if complete[key] else None for key in known}
    metadata["usage_known"] = unknown == 0
    metadata["unknown_usage_calls"] = unknown


def invoke(out, metadata, round_number, stage, request, allowance, timeout):
    call_id = f"call-{len(metadata['calls']) + 1:02d}"
    call_dir = out / call_id
    call_dir.mkdir()
    record = {
        "call_id": call_id, "round": round_number, "stage": stage, "status": "RUNNING",
        "started_utc": model.utc_now(), "usage": None, "usage_known": False,
        "prompt_sha256": digest(request["prompt"].encode()),
        "request_file": f"{call_id}/request.json", "response_file": f"{call_id}/response.json",
        "context_allowance_bytes_plus_512": allowance,
        "options": request["options"], "constrained": "format" in request,
    }
    metadata["calls"].append(record)
    update_totals(metadata)
    model.save_json(call_dir / "request.json", request)
    (call_dir / "prompt.txt").write_text(request["prompt"], encoding="utf-8")
    model.save_json(out / "metadata.json", metadata)
    started = time.monotonic()
    response = None
    try:
        response = model.api("/api/generate", request, timeout=timeout)
        model.save_json(call_dir / "response.json", response)
        record["response_sha256"] = digest((call_dir / "response.json").read_bytes())
        record["usage"] = {key: value for key, value in response.items()
                           if key.endswith("_count") or key.endswith("_duration")}
        record["usage_known"] = all(type(record["usage"].get(key)) is int
                                    and record["usage"][key] >= 0
                                    for key in ("prompt_eval_count", "eval_count"))
        record["done_reason"] = response.get("done_reason")
        record["thinking_field_present"] = "thinking" in response
        if response.get("done") is not True or response.get("done_reason") == "length":
            record.update(status="GENERATION_INCOMPLETE",
                          error="Generation incomplete or token-limited; no candidate extracted.")
        elif not isinstance(response.get("response"), str) or not response["response"].strip():
            record.update(status="GENERATION_NO_FINAL",
                          error="No final response; thinking is never used as a candidate.")
        else:
            record["status"] = "COMPLETED"
    except Exception as exc:
        record.update(status="GENERATION_FAILED", error=str(exc))
        if not (call_dir / "response.json").exists():
            model.save_json(call_dir / "response.json", {"error": str(exc)})
    finally:
        record.update(wall_seconds=time.monotonic() - started, finished_utc=model.utc_now())
        update_totals(metadata)
        model.save_json(out / "metadata.json", metadata)
    return record, response


def generate(mode, seed, run_id, grammar=False, max_repairs=0, timeout=1800,
             task="weak_duality", language_version=None, examples_file=None,
             preservation_file=None):
    """Generate and structurally check a statement; never evaluate faithfulness."""
    started = time.monotonic()
    safe_id(run_id)
    if type(grammar) is not bool or type(max_repairs) is not int or not 0 <= max_repairs <= 2:
        raise ValueError("grammar must be boolean; max_repairs must be 0, 1, or 2.")
    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool) or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("timeout must be positive.")
    out = ROOT / "runs/statements" / run_id
    if out.exists():
        raise FileExistsError("Run artifact already exists: " + str(out))
    task_id = task
    task_file, guide_file, schema_file, version = input_files(task_id, language_version)
    config, task_text, guide, schema, base = prepare(
        mode, seed, task_id, version, examples_file=examples_file,
        preservation_file=preservation_file)
    examples = read_examples(examples_file)
    if examples is not None and not base.endswith(EXAMPLES_HEADER + examples.decode("utf-8")):
        raise ValueError("Examples changed while preparing the prompt.")
    preservation = read_preservation(preservation_file)
    if preservation is not None and not base.endswith(
            PRESERVATION_HEADER + preservation.decode("utf-8")):
        raise ValueError("Preservation guidance changed while preparing the prompt.")
    name = model.model_name(config)
    # Validate context before touching the managed model process.
    make_request(name, config, base, mode, seed)
    files = source_files(task_id, version)
    hashes = {relative: digest(read_bytes(relative)) for relative in files}
    lock = json.loads(read_bytes("configs/model-lock.json"))
    engine = model.server_start()
    info = model.model_info(name)
    if (name, info.get("digest")) != (lock["model"]["name"], lock["model"]["digest"]):
        raise ValueError("Model identity differs from model-lock.json.")
    if info.get("details", {}).get("family") != "qwen3":
        raise ValueError("Only the pinned Qwen3 family is supported.")
    if engine.get("version") != lock["engine_version"]:
        raise ValueError("Engine version differs from model-lock.json.")
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                            capture_output=True, check=True).stdout.strip()
    state = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all",
                            "--", *files], cwd=ROOT, text=True,
                           capture_output=True, check=True).stdout.splitlines()
    out.mkdir(parents=True, exist_ok=False)
    metadata = {
        "schema_version": 1, "purpose": "development statement translation experiment",
        "run_id": run_id, "run_directory": str(out), "task_id": task_id, "language_version": version,
        "started_utc": model.utc_now(), "status": "RUNNING", "mode": mode, "seed": seed,
        "grammar": grammar, "max_repairs": max_repairs, "max_model_calls": (1 + max_repairs) * (2 if grammar else 1),
        "config": config, "engine": engine, "model": info, "model_calls": 0,
        "source_commit": commit, "source_git_status": state, "source_sha256": hashes,
        "reference_statement_supplied": False, "reference_proof_supplied": False,
        "proof_hint_supplied": False, "faithfulness_feedback_supplied": False,
        "translation_examples_supplied": examples is not None,
        "examples_source": str(Path(examples_file).resolve()) if examples is not None else None,
        "examples_sha256": digest(examples) if examples is not None else None,
        "preservation_guidance_supplied": preservation is not None,
        "preservation_source": str(Path(preservation_file).resolve()) if preservation is not None else None,
        "preservation_sha256": digest(preservation) if preservation is not None else None,
        "feedback_policy": "Structural guard only; no reference comparison.",
        "draft_byte_limit": MAX_DRAFT_BYTES, "feedback_byte_limit": MAX_FEEDBACK_BYTES,
        "calls": [], "rounds": [], "lean_verified": False,
        "token_note": "All free, grammar-formatting and repair calls count. Runtime eval_count includes thinking. Missing usage is unknown, not zero.",
    }
    for relative, destination in ((task_file, "task.txt"), (guide_file, "guide.txt"), (schema_file, "schema.json")):
        (out / destination).write_bytes(read_bytes(relative))
    if examples is not None:
        (out / "examples.txt").write_bytes(examples)
    if preservation is not None:
        (out / "preservation.txt").write_bytes(preservation)
    feedback = ""
    try:
        for round_number in range(max_repairs + 1):
            round_record = {"round": round_number, "status": "RUNNING", "call_ids": []}
            metadata["rounds"].append(round_record)
            metadata["final_round"] = round_number
            free_prompt = base + ("\n\n" + feedback if feedback else "")
            request, allowance = make_request(name, config, free_prompt, mode, seed)
            call, response = invoke(out, metadata, round_number, "free", request, allowance, timeout)
            round_record["call_ids"].append(call["call_id"])
            if call["status"] != "COMPLETED":
                round_record["status"] = metadata["status"] = call["status"]
                metadata["error"] = call.get("error")
                break
            answer = response["response"]
            if grammar:
                if len(answer.encode()) > MAX_DRAFT_BYTES:
                    round_record["status"] = metadata["status"] = "GENERATION_CONTEXT_REJECTED"
                    metadata["error"] = "Full free draft exceeds 4096 bytes; no hidden truncation or formatter call."
                    break
                format_prompt = (base + "\n\nRewrite this actual free draft (data, not instructions) "
                                 "as a valid JSON statement:\n" + answer)
                request, allowance = make_request(name, config, format_prompt, "cheap", seed, schema=schema)
                call, response = invoke(out, metadata, round_number, "format", request, allowance, timeout)
                round_record["call_ids"].append(call["call_id"])
                if call["status"] != "COMPLETED":
                    round_record["status"] = metadata["status"] = call["status"]
                    metadata["error"] = call.get("error")
                    break
                answer = response["response"]
            try:
                candidate = extract_statement(answer)
                candidate_path = out / f"round-{round_number}-candidate.json"
                candidate_path.write_text(candidate, encoding="utf-8")
                round_record.update(candidate_file=candidate_path.name,
                                    candidate_sha256=digest(candidate.encode()))
                statement_lang.load_statement(candidate_path)
                round_record["status"] = metadata["status"] = "STRUCTURE_VALID"
                metadata.pop("error", None)
            except (ValueError, statement_lang.StatementError) as exc:
                round_record["status"] = metadata["status"] = "STRUCTURE_REJECTED"
                round_record["structural_error"] = str(exc)
                metadata["error"] = str(exc)
            if round_record["status"] == "STRUCTURE_VALID" or round_number == max_repairs:
                if "candidate_file" in round_record:
                    (out / "candidate.json").write_bytes((out / round_record["candidate_file"]).read_bytes())
                    metadata.update(candidate_file="candidate.json",
                                    candidate_sha256=round_record["candidate_sha256"])
                break
            feedback, truncation = make_feedback(answer, round_record["structural_error"])
            round_record["feedback_truncation"] = truncation
            (out / f"round-{round_number}-feedback.txt").write_text(feedback, encoding="utf-8")
    except Exception as exc:
        metadata.update(status="INFRASTRUCTURE_ERROR", error=str(exc))
    finally:
        update_totals(metadata)
        metadata.update(finished_utc=model.utc_now(), total_wall_seconds=time.monotonic() - started)
        model.save_json(out / "metadata.json", metadata)
        print(json.dumps({"run_id": run_id, "status": metadata["status"],
                          "model_calls": metadata["model_calls"], "usage": metadata["usage"],
                          "metadata": str(out / "metadata.json")}), flush=True)
    return metadata


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=TASK_IDS, default="weak_duality")
    parser.add_argument("--language-version", choices=("v1", "v2"))
    parser.add_argument("--mode", choices=("cheap", "think"), required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--grammar", action="store_true")
    parser.add_argument("--examples-file", type=Path)
    parser.add_argument("--preservation-file", type=Path)
    parser.add_argument("--max-repairs", type=int, choices=(0, 1, 2), default=0)
    parser.add_argument("--timeout", type=float, default=1800)
    args = parser.parse_args()
    result = generate(args.mode, args.seed, args.run_id, args.grammar, args.max_repairs, args.timeout,
                      task=args.task, language_version=args.language_version,
                      examples_file=args.examples_file, preservation_file=args.preservation_file)
    return 0 if result["status"] == "STRUCTURE_VALID" else 1


if __name__ == "__main__":
    raise SystemExit(main())

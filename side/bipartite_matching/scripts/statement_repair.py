#!/usr/bin/env python3
"""Continue a frozen one-shot statement using only actual structural errors.

The initial model call is snapshotted and counted once, never regenerated.
Metadata is compatible with statement_pipeline: calls/usage are cumulative;
incremental_* fields identify only newly incurred repair calls and tokens.
This module never reads references, faithfulness reports, proof plans or Lean.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
from pathlib import Path
import subprocess
import time

import statement_model as sm
import statement_lang

ROOT = sm.ROOT
MAX_REPAIRS = 3
MAX_ARTIFACT_BYTES = 1024 * 1024


def read_bytes(path):
    path = Path(path)
    if path.is_symlink() or not path.is_file():
        raise ValueError("Expected a regular immutable artifact: " + str(path))
    raw = path.read_bytes()
    if len(raw) > MAX_ARTIFACT_BYTES:
        raise ValueError("Artifact exceeds the 1 MiB limit.")
    return raw


def read_json(path):
    return json.loads(read_bytes(path))


def _snapshot_hashes(snapshots):
    return {name: sm.digest(raw) for name, raw in snapshots.items()}


def validate_initial(initial_generation_id):
    """Recompute structure and bind one original call to current frozen inputs."""
    sm.safe_id(initial_generation_id)
    source = ROOT / "runs/statements" / initial_generation_id
    metadata_raw = read_bytes(source / "metadata.json")
    meta = json.loads(metadata_raw)
    if meta.get("run_id") != initial_generation_id:
        raise ValueError("Initial run ID differs from metadata.")
    if (meta.get("task_id") not in sm.TASK_IDS or meta.get("language_version") != "v2"
            or meta.get("grammar") is not False or meta.get("max_repairs") != 0
            or meta.get("translation_examples_supplied") is not False
            or meta.get("examples_sha256") is not None
            or meta.get("examples_source") is not None):
        raise ValueError("Continuation requires a v2, one-shot, no-examples free translation.")
    if any(meta.get(key) is not False for key in (
            "reference_statement_supplied", "reference_proof_supplied",
            "proof_hint_supplied", "faithfulness_feedback_supplied")):
        raise ValueError("Initial assistance policy differs from the no-examples condition.")
    if meta.get("status") not in ("STRUCTURE_VALID", "STRUCTURE_REJECTED"):
        raise ValueError("Initial generation must have a completed structurally checked response.")
    calls, rounds = meta.get("calls"), meta.get("rounds")
    if (not isinstance(calls, list) or len(calls) != 1 or meta.get("model_calls") != 1
            or not isinstance(rounds, list) or len(rounds) != 1
            or meta.get("final_round") != 0):
        raise ValueError("Expected exactly one initial call and round.")
    call, original_round = calls[0], rounds[0]
    if (call.get("call_id") != "call-01" or call.get("round") != 0
            or call.get("stage") != "free" or call.get("status") != "COMPLETED"
            or call.get("request_file") != "call-01/request.json"
            or call.get("response_file") != "call-01/response.json"
            or original_round.get("round") != 0
            or original_round.get("call_ids") != ["call-01"]):
        raise ValueError("Initial call/round lineage is invalid.")
    task, version = meta["task_id"], meta["language_version"]
    mode, seed = meta.get("mode"), meta.get("seed")
    config, task_text, guide, schema, base = sm.prepare(
        mode, seed, task, version, examples_file=None)
    if config != meta.get("config"):
        raise ValueError("Current configuration differs from the initial request.")
    files = sm.source_files(task, version)
    hashes = {name: sm.digest(sm.read_bytes(name)) for name in files}
    if meta.get("source_sha256") != hashes:
        raise ValueError("Initial generation source hashes differ from current inputs.")
    lock = read_json(ROOT / "configs/model-lock.json")
    name = sm.model.model_name(config)
    if (name != lock["model"]["name"]
            or meta.get("model", {}).get("digest") != lock["model"]["digest"]
            or meta.get("engine", {}).get("version") != lock["engine_version"]):
        raise ValueError("Initial model/runtime identity differs from the pinned lock.")
    expected_request, _ = sm.make_request(name, config, base, mode, seed)
    snapshots = {"initial_metadata.json": metadata_raw}
    for relative in ("call-01/request.json", "call-01/response.json",
                     "candidate.json", "round-0-candidate.json"):
        snapshots[relative] = read_bytes(source / relative)
    request = json.loads(snapshots["call-01/request.json"])
    response = json.loads(snapshots["call-01/response.json"])
    if (request != expected_request
            or call.get("prompt_sha256") != sm.digest(request["prompt"].encode())
            or call.get("options") != request["options"]
            or call.get("constrained") is not False):
        raise ValueError("Initial request differs from the frozen no-examples prompt/options.")
    if sm.digest(snapshots["call-01/response.json"]) != call.get("response_sha256"):
        raise ValueError("Initial response digest differs from the recorded response.")
    if response.get("done") is not True or response.get("done_reason") == "length":
        raise ValueError("Initial response is incomplete.")
    answer = response.get("response")
    candidate = sm.extract_statement(answer).encode()
    digest = sm.digest(candidate)
    if (meta.get("candidate_file") != "candidate.json"
            or original_round.get("candidate_file") != "round-0-candidate.json"
            or snapshots["candidate.json"] != candidate
            or snapshots["round-0-candidate.json"] != candidate
            or meta.get("candidate_sha256") != digest
            or original_round.get("candidate_sha256") != digest):
        raise ValueError("Initial candidate does not match the actual final response.")
    raw_usage = {key: value for key, value in response.items()
                 if key.endswith("_count") or key.endswith("_duration")}
    if call.get("usage") != raw_usage:
        raise ValueError("Initial call usage differs from the raw response.")
    counted = {"calls": copy.deepcopy(calls)}
    sm.update_totals(counted)
    for key in ("model_calls", "known_usage", "usage", "usage_known", "unknown_usage_calls"):
        if meta.get(key) != counted[key]:
            raise ValueError("Initial cumulative accounting differs from the raw call: " + key)
    error = None
    try:
        statement_lang.load_statement(source / "candidate.json")
        status = "STRUCTURE_VALID"
    except statement_lang.StatementError as exc:
        status, error = "STRUCTURE_REJECTED", str(exc)
    if (meta["status"] != status or original_round.get("status") != status
            or meta.get("error") != error
            or original_round.get("structural_error") != error):
        raise ValueError("Initial structural finding differs from the current guard.")
    task_file, guide_file, schema_file, _ = sm.input_files(task, version)
    for relative, destination in ((task_file, "task.txt"), (guide_file, "guide.txt"),
                                  (schema_file, "schema.json")):
        expected = sm.read_bytes(relative)
        if read_bytes(source / destination) != expected:
            raise ValueError("Initial input snapshot differs: " + destination)
        snapshots[destination] = expected
    prompt = request["prompt"].encode()
    if read_bytes(source / "call-01/prompt.txt") != prompt:
        raise ValueError("Initial prompt snapshot differs from its actual request.")
    snapshots["call-01/prompt.txt"] = prompt
    if (source / "examples.txt").exists():
        raise ValueError("Unexpected example snapshot in the initial run.")
    return {
        "source": source, "metadata": meta, "metadata_sha256": sm.digest(metadata_raw),
        "snapshots": snapshots, "snapshot_sha256": _snapshot_hashes(snapshots),
        "config": config, "lock": lock, "name": name, "base": base,
        "answer": answer, "structural_error": error, "status": status,
        "source_sha256": hashes,
    }


def update_accounting(metadata):
    """Count the reused initial call once; missing usage remains unknown."""
    sm.update_totals(metadata)
    incremental = {"calls": [call for call in metadata["calls"]
                             if not call.get("reused_initial", False)]}
    sm.update_totals(incremental)
    metadata.update(
        incremental_model_calls=incremental["model_calls"],
        new_model_calls=incremental["model_calls"],
        incremental_usage=incremental["usage"],
        incremental_known_usage=incremental["known_usage"],
        incremental_usage_known=incremental["usage_known"],
        incremental_unknown_usage_calls=incremental["unknown_usage_calls"],
        cumulative_model_calls=metadata["model_calls"],
        cumulative_usage=dict(metadata["usage"]),
        cumulative_known_usage=dict(metadata["known_usage"]),
        cumulative_usage_known=metadata["usage_known"],
        repairs_used=incremental["model_calls"],
        incremental_model_wall_seconds=sum(c.get("wall_seconds", 0) for c in incremental["calls"]),
        cumulative_model_wall_seconds=sum(c.get("wall_seconds", 0) for c in metadata["calls"]),
    )


def _verify_sources(hashes):
    for relative, expected in hashes.items():
        if sm.digest(read_bytes(ROOT / relative)) != expected:
            raise ValueError("Frozen continuation source changed: " + relative)


def continue_generation(initial_generation_id, run_id, max_repairs=3, timeout=1800,
                        *, repair_seeds=None):
    """Reuse one completed call and perform at most three structural repairs.

    The default retains the initial seed. An explicit per-round schedule changes
    only request seeds, leaving the actual-error feedback and stopping rule intact.
    """
    started = time.monotonic()
    sm.safe_id(run_id)
    if type(max_repairs) is not int or not 1 <= max_repairs <= MAX_REPAIRS:
        raise ValueError("max_repairs must be an integer from 1 to 3.")
    if (not isinstance(timeout, (int, float)) or isinstance(timeout, bool)
            or not math.isfinite(timeout) or timeout <= 0):
        raise ValueError("timeout must be finite and positive.")
    out = ROOT / "runs/statements" / run_id
    if out.exists():
        raise FileExistsError("Continuation artifacts already exist; never overwrite.")
    initial = validate_initial(initial_generation_id)
    original = initial["metadata"]
    task, version = original["task_id"], original["language_version"]
    mode, seed = original["mode"], original["seed"]
    if repair_seeds is None:
        seed_schedule = [seed] * max_repairs
        seed_policy = "initial_seed_each_round"
    else:
        if (not isinstance(repair_seeds, (list, tuple))
                or len(repair_seeds) != max_repairs
                or any(type(value) is not int or value < 0 for value in repair_seeds)):
            raise ValueError("repair_seeds must contain one nonnegative integer per repair round.")
        seed_schedule = list(repair_seeds)
        seed_policy = "explicit_per_round"
    hashes = dict(initial["source_sha256"])
    hashes["scripts/statement_repair.py"] = sm.digest(read_bytes(Path(__file__)))
    if initial["status"] == "STRUCTURE_REJECTED":
        first_feedback, _ = sm.make_feedback(initial["answer"], initial["structural_error"])
        # Fit the actual first feedback before starting a model server.
        sm.make_request(initial["name"], initial["config"],
                        initial["base"] + "\n\n" + first_feedback, mode, seed_schedule[0])
    out.mkdir(parents=True, exist_ok=False)
    for relative, raw in initial["snapshots"].items():
        destination = out / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(raw)
    meta = copy.deepcopy(original)
    meta.update(
        purpose="bounded continuation using structural guard feedback only",
        run_id=run_id, run_directory=str(out), started_utc=sm.model.utc_now(),
        source_commit=subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
                                     capture_output=True, check=True).stdout.strip(),
        source_sha256=hashes,
        source_git_status=subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all", "--", *hashes],
            cwd=ROOT, text=True, capture_output=True, check=True).stdout.splitlines(),
        initial_generation_run_id=initial_generation_id,
        initial_generation_metadata_sha256=initial["metadata_sha256"],
        initial_snapshot_sha256=initial["snapshot_sha256"],
        initial_status=initial["status"], initial_model_calls=1,
        initial_usage=copy.deepcopy(original["usage"]),
        initial_known_usage=copy.deepcopy(original["known_usage"]),
        initial_usage_known=original["usage_known"],
        initial_generation_wall_seconds=original["total_wall_seconds"],
        max_repairs=max_repairs, max_new_model_calls=max_repairs,
        max_model_calls=1 + max_repairs,
        repair_seed_schedule=seed_schedule, repair_seed_policy=seed_policy,
        feedback_policy="Actual structural guard error only; stop at first structurally valid output.",
        feedback_byte_limit=sm.MAX_FEEDBACK_BYTES,
        reference_statement_supplied=False, reference_proof_supplied=False,
        proof_hint_supplied=False, faithfulness_feedback_supplied=False,
        translation_examples_supplied=False, examples_source=None, examples_sha256=None,
        grammar=False, lean_verified=False,
        token_note="Cumulative calls/usage include one reused initial call plus new repairs. incremental_* is new spending only; output includes thinking.",
    )
    meta.pop("finished_utc", None)
    meta["calls"][0].update(reused_initial=True, charged_this_run=False,
                            source_generation_run_id=initial_generation_id)
    meta["rounds"][0]["reused_initial"] = True
    update_accounting(meta)
    sm.model.save_json(out / "metadata.json", meta)
    answer, error = initial["answer"], initial["structural_error"]
    try:
        if initial["status"] == "STRUCTURE_VALID":
            meta["stop_reason"] = "INITIAL_STRUCTURE_VALID"
            meta["runtime_validation"] = "No new call; retained initial identity validated against lock."
            return meta
        engine = sm.model.server_start()
        info = sm.model.model_info(initial["name"])
        if (engine.get("version") != initial["lock"]["engine_version"]
                or info.get("digest") != initial["lock"]["model"]["digest"]
                or info.get("details", {}).get("family") != "qwen3"):
            raise ValueError("Repair runtime identity differs from the frozen model lock.")
        meta.update(engine=engine, model=info, runtime_validation="Pinned engine, model digest and family.")
        for number in range(1, max_repairs + 1):
            repair_seed = seed_schedule[number - 1]
            _verify_sources(hashes)
            feedback, truncation = sm.make_feedback(answer, error)
            feedback_path = out / f"round-{number}-feedback.txt"
            feedback_path.write_text(feedback, encoding="utf-8")
            record = {
                "round": number, "status": "RUNNING", "call_ids": [],
                "reused_initial": False, "feedback_source_round": number - 1,
                "repair_seed": repair_seed,
                "feedback_file": feedback_path.name,
                "feedback_sha256": sm.digest(feedback.encode()),
                "full_previous_answer_sha256": sm.digest(answer.encode()),
                "full_structural_error_sha256": sm.digest(error.encode()),
                "structural_feedback": error, "feedback_truncation": truncation,
            }
            meta["rounds"].append(record)
            meta.update(final_round=number, status="RUNNING")
            meta.pop("candidate_file", None)
            meta.pop("candidate_sha256", None)
            meta.pop("error", None)
            request, allowance = sm.make_request(
                initial["name"], initial["config"], initial["base"] + "\n\n" + feedback,
                mode, repair_seed)
            call, response = sm.invoke(out, meta, number, "repair", request, allowance, timeout)
            call.update(reused_initial=False, charged_this_run=True,
                        repair_seed=repair_seed)
            record["call_ids"].append(call["call_id"])
            if call["status"] != "COMPLETED":
                record["status"] = meta["status"] = call["status"]
                meta.update(error=call.get("error"), stop_reason="GENERATION_STOPPED")
                break
            answer = response["response"]
            try:
                candidate = sm.extract_statement(answer)
                candidate_path = out / f"round-{number}-candidate.json"
                candidate_path.write_text(candidate, encoding="utf-8")
                record.update(candidate_file=candidate_path.name,
                              candidate_sha256=sm.digest(candidate.encode()))
                statement_lang.load_statement(candidate_path)
                record["status"] = meta["status"] = "STRUCTURE_VALID"
                error = None
            except (ValueError, statement_lang.StatementError) as exc:
                error = str(exc)
                record["status"] = meta["status"] = "STRUCTURE_REJECTED"
                record["structural_error"] = error
                meta["error"] = error
            if "candidate_file" in record:
                (out / "candidate.json").write_bytes((out / record["candidate_file"]).read_bytes())
                meta.update(candidate_file="candidate.json", candidate_sha256=record["candidate_sha256"])
            update_accounting(meta)
            sm.model.save_json(out / "metadata.json", meta)
            if meta["status"] == "STRUCTURE_VALID":
                meta.pop("error", None)
                meta["stop_reason"] = "STRUCTURE_VALID"
                break
        else:
            meta["stop_reason"] = "REPAIR_BUDGET_EXHAUSTED"
        return meta
    except Exception as exc:
        meta.update(status="INFRASTRUCTURE_ERROR", error=str(exc),
                    stop_reason="INFRASTRUCTURE_ERROR")
        return meta
    finally:
        update_accounting(meta)
        meta.update(finished_utc=sm.model.utc_now(), total_wall_seconds=time.monotonic() - started)
        sm.model.save_json(out / "metadata.json", meta)
        print(json.dumps({"run_id": run_id, "status": meta["status"],
                          "stop_reason": meta.get("stop_reason"),
                          "incremental_model_calls": meta["incremental_model_calls"],
                          "incremental_usage": meta["incremental_usage"],
                          "cumulative_model_calls": meta["model_calls"],
                          "cumulative_usage": meta["usage"]}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initial-generation", required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--max-repairs", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--timeout", type=float, default=1800)
    parser.add_argument("--repair-seeds", type=int, nargs="+",
                        help="Optional seed for each allowed repair round; otherwise reuse the initial seed.")
    args = parser.parse_args()
    result = continue_generation(args.initial_generation, args.run_id,
                                 args.max_repairs, args.timeout,
                                 repair_seeds=args.repair_seeds)
    return 0 if result["status"] == "STRUCTURE_VALID" else 1


if __name__ == "__main__":
    raise SystemExit(main())

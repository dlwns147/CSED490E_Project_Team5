#!/usr/bin/env python3
"""Continue frozen no-examples statements with independent, feedback-free samples.

The initial call is reused once. Each new call receives exactly the original
base prompt and a preregistered distinct seed, with no previous answer or error.
Structural validity controls stopping; semantic checks remain downstream.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
from pathlib import Path
import subprocess
import time

import statement_lang
import statement_model as sm
import statement_repair as repair

ROOT = sm.ROOT
MAX_RESAMPLES = 3
validate_initial = repair.validate_initial


def sampling_seed(initial_seed, round_number):
    """A fixed, disjoint schedule for cohort seeds 0..2 and new rounds 1..3."""
    if type(initial_seed) is not int or initial_seed not in (0, 1, 2):
        raise ValueError("Initial seed must be an integer from 0 to 2.")
    if type(round_number) is not int or not 1 <= round_number <= MAX_RESAMPLES:
        raise ValueError("Round number must be an integer from 1 to 3.")
    return 1000 + 10 * initial_seed + round_number


def update_accounting(metadata):
    """Retain cumulative/new cost semantics while naming fresh samples correctly."""
    repair.update_accounting(metadata)
    metadata["repairs_used"] = 0
    metadata["resamples_used"] = metadata["incremental_model_calls"]


def _verify_sources(hashes):
    for relative, expected in hashes.items():
        if sm.digest(repair.read_bytes(ROOT / relative)) != expected:
            raise ValueError("Frozen resampling source changed: " + relative)


def continue_generation(initial_generation_id, run_id, max_resamples=3, timeout=1800):
    """Reuse one completed call, then draw at most three feedback-free samples."""
    started = time.monotonic()
    sm.safe_id(run_id)
    if type(max_resamples) is not int or not 1 <= max_resamples <= MAX_RESAMPLES:
        raise ValueError("max_resamples must be an integer from 1 to 3.")
    if (not isinstance(timeout, (int, float)) or isinstance(timeout, bool)
            or not math.isfinite(timeout) or timeout <= 0):
        raise ValueError("timeout must be finite and positive.")
    out = ROOT / "runs/statements" / run_id
    if out.exists():
        raise FileExistsError("Resampling artifacts already exist; never overwrite.")
    initial = validate_initial(initial_generation_id)
    original = initial["metadata"]
    mode, seed = original["mode"], original["seed"]
    schedule = [sampling_seed(seed, number) for number in range(1, max_resamples + 1)]
    hashes = dict(initial["source_sha256"])
    for relative, source in (("scripts/statement_resample.py", Path(__file__)),
                             ("scripts/statement_repair.py", Path(repair.__file__))):
        hashes[relative] = sm.digest(repair.read_bytes(source))

    # Verify every planned request before any artifact or model call is created.
    original_request = json.loads(initial["snapshots"]["call-01/request.json"])
    planned = []
    for actual_seed in schedule:
        request, allowance = sm.make_request(
            initial["name"], initial["config"], initial["base"], mode, actual_seed)
        expected = copy.deepcopy(original_request)
        expected["options"]["seed"] = actual_seed
        if request != expected:
            raise ValueError("Fresh request may differ from the initial request only in seed.")
        planned.append((request, allowance))

    out.mkdir(parents=True, exist_ok=False)
    for relative, raw in initial["snapshots"].items():
        destination = out / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(raw)
    meta = copy.deepcopy(original)
    meta.update(
        purpose="bounded independent resampling without previous-output or error feedback",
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
        initial_seed=seed, sampling_seed_schedule=schedule,
        sampling_seed_policy="1000 + 10 * initial_seed + round_number (new rounds 1..3)",
        max_repairs=0, max_resamples=max_resamples, max_new_model_calls=max_resamples,
        max_model_calls=1 + max_resamples,
        feedback_policy="None. Exact original base prompt; structural guard controls stopping only.",
        previous_output_supplied=False, structural_feedback_supplied=False,
        reference_statement_supplied=False, reference_proof_supplied=False,
        proof_hint_supplied=False, faithfulness_feedback_supplied=False,
        translation_examples_supplied=False, examples_source=None, examples_sha256=None,
        grammar=False, lean_verified=False,
        token_note="Cumulative calls/usage include one reused initial call plus fresh samples. incremental_* is new spending only; output includes thinking.",
    )
    meta.pop("finished_utc", None)
    meta["calls"][0].update(reused_initial=True, charged_this_run=False,
                            source_generation_run_id=initial_generation_id,
                            sampling_seed=seed)
    meta["rounds"][0].update(reused_initial=True, sampling_seed=seed)
    update_accounting(meta)
    sm.model.save_json(out / "metadata.json", meta)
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
            raise ValueError("Resampling runtime identity differs from the frozen model lock.")
        meta.update(engine=engine, model=info,
                    runtime_validation="Pinned engine, model digest and family.")
        for number, (request, allowance) in enumerate(planned, 1):
            _verify_sources(hashes)
            record = {
                "round": number, "status": "RUNNING", "call_ids": [],
                "reused_initial": False, "sampling_seed": request["options"]["seed"],
                "previous_output_supplied": False, "structural_feedback_supplied": False,
                "prompt_matches_initial": request["prompt"] == original_request["prompt"],
            }
            meta["rounds"].append(record)
            meta.update(final_round=number, status="RUNNING")
            meta.pop("candidate_file", None)
            meta.pop("candidate_sha256", None)
            meta.pop("error", None)
            call, response = sm.invoke(
                out, meta, number, "resample", request, allowance, timeout)
            call.update(reused_initial=False, charged_this_run=True,
                        sampling_seed=request["options"]["seed"])
            record["call_ids"].append(call["call_id"])
            if call["status"] != "COMPLETED":
                record["status"] = meta["status"] = call["status"]
                meta.update(error=call.get("error"), stop_reason="GENERATION_STOPPED")
                break
            try:
                candidate = sm.extract_statement(response["response"])
                candidate_path = out / f"round-{number}-candidate.json"
                candidate_path.write_text(candidate, encoding="utf-8")
                record.update(candidate_file=candidate_path.name,
                              candidate_sha256=sm.digest(candidate.encode()))
                statement_lang.load_statement(candidate_path)
                record["status"] = meta["status"] = "STRUCTURE_VALID"
            except (ValueError, statement_lang.StatementError) as exc:
                record["status"] = meta["status"] = "STRUCTURE_REJECTED"
                record["structural_error"] = str(exc)
                meta["error"] = str(exc)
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
            meta["stop_reason"] = "RESAMPLE_BUDGET_EXHAUSTED"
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
    parser.add_argument("--max-resamples", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--timeout", type=float, default=1800)
    args = parser.parse_args()
    result = continue_generation(args.initial_generation, args.run_id,
                                 args.max_resamples, args.timeout)
    return 0 if result["status"] == "STRUCTURE_VALID" else 1


if __name__ == "__main__":
    raise SystemExit(main())

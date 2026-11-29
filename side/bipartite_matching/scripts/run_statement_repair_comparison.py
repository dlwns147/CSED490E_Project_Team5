#!/usr/bin/env python3
"""Run a frozen structural-feedback continuation comparison without fresh baselines."""
import argparse
import json
from pathlib import Path
import subprocess
import time

import local_model as model
import proof_check
import run_method_comparison as comparison
import statement_pipeline
import statement_repair

ROOT = proof_check.ROOT


def aggregate(records):
    """Cumulative route costs plus separately identified newly paid repair costs."""
    result = comparison.aggregate(records)
    def incremental(rows):
        out = {}
        for key in ("model_calls", "input_tokens", "output_tokens"):
            field = "incremental_" + key
            vals = [r.get(field) for r in rows]
            out[key] = sum(vals) if all(type(v) is int for v in vals) else None
            out["known_" + key] = sum(v if type(v) is int else r.get("known_" + field, 0)
                                     for v, r in zip(vals, rows))
        out["usage_known"] = all(r.get("incremental_usage_known", False) for r in rows)
        return out
    result["incremental_totals"] = incremental(records)
    result["incremental_by_mode"] = [
        {"mode": mode, **incremental([r for r in records if r["mode"] == mode])}
        for mode in ("cheap", "think") if any(r["mode"] == mode for r in records)]
    return result


def validate_protocol(protocol):
    if (protocol.get("task"), protocol.get("language_version"),
            protocol.get("audit_policy"), protocol.get("max_repairs")) != (
            "weak_duality", "v2", "unused_symbols_v2", 3):
        raise ValueError("This registered continuation requires weak_duality/v2, fixed audit and three repairs.")
    proof_check.safe_run_id(protocol["run_id"])
    trials = protocol.get("trials")
    if not isinstance(trials, list) or len(trials) != 6:
        raise ValueError("Register all six initial trajectories.")
    seen, initial_seen, settings = set(), set(), set()
    calls, cap = 0, 0
    config = model.load_config(required=True)
    for trial in trials:
        rid, initial = trial["run_id"], trial["initial_generation_id"]
        proof_check.safe_run_id(rid)
        proof_check.safe_run_id(rid + "-proof-check")
        proof_check.safe_run_id(initial)
        if rid in seen or initial in initial_seen:
            raise ValueError("Duplicate new or initial run ID.")
        seen.add(rid); initial_seen.add(initial)
        mode, seed = trial["mode"], trial["seed"]
        if mode not in ("cheap", "think") or type(seed) is not int or seed not in (0, 1, 2):
            raise ValueError("Unsupported mode or seed.")
        settings.add((mode, seed))
        validated = statement_repair.validate_initial(initial)
        meta = validated["metadata"]
        if (meta["task_id"], meta["language_version"], meta["mode"], meta["seed"],
                meta["model_calls"], meta["grammar"], meta["max_repairs"],
                meta["translation_examples_supplied"]) != (
                "weak_duality", "v2", mode, seed, 1, False, 0, False):
            raise ValueError("Initial trajectory is not the frozen one-shot no-examples condition.")
        eligible = meta["status"] == "STRUCTURE_REJECTED"
        if meta["status"] not in ("STRUCTURE_REJECTED", "STRUCTURE_VALID") or trial["repair_eligible"] is not eligible:
            raise ValueError("Eligibility must use the structural guard only.")
        if eligible:
            calls += 3
            cap += 3 * config["budgets"][mode]
    if settings != {(mode, seed) for mode in ("cheap", "think") for seed in (0, 1, 2)}:
        raise ValueError("Missing paired mode/seed condition.")
    if (calls, cap) != (protocol["max_new_model_calls"], protocol["max_new_output_tokens"]):
        raise ValueError("Registered repair bounds disagree with initial structural failures.")
    return calls, cap


def row_from_metadata(trial, meta):
    usage, new = meta["usage"], meta["incremental_usage"]
    return {**trial, "route": "structural_repair", "task": "weak_duality",
            "status": "INFRASTRUCTURE_ERROR", "accepted": False,
            "generation_status": meta["status"],
            "model_calls": meta["model_calls"],
            "input_tokens": usage["prompt_eval_count"], "output_tokens": usage["eval_count"],
            "known_input_tokens": meta["known_usage"]["prompt_eval_count"],
            "known_output_tokens": meta["known_usage"]["eval_count"],
            "usage_known": meta["usage_known"],
            "incremental_model_calls": meta["incremental_model_calls"],
            "incremental_input_tokens": new["prompt_eval_count"],
            "incremental_output_tokens": new["eval_count"],
            "known_incremental_input_tokens": meta.get("incremental_known_usage", {}).get("prompt_eval_count", 0),
            "known_incremental_output_tokens": meta.get("incremental_known_usage", {}).get("eval_count", 0),
            "incremental_usage_known": meta["incremental_usage_known"],
            "generation_wall_seconds": meta["cumulative_model_wall_seconds"],
            "incremental_model_wall_seconds": meta["incremental_model_wall_seconds"],
            "continuation_wall_seconds": meta["total_wall_seconds"],
            "initial_generation_wall_seconds": meta["initial_generation_wall_seconds"],
            "repair_rounds_used": meta["incremental_model_calls"],
            "round_statuses": [r["status"] for r in meta["rounds"]],
            "candidate_sha256": meta.get("candidate_sha256"),
            "structural_error": meta.get("error")}


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    comparison.verify_sources(protocol)
    validate_protocol(protocol)
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison already exists.")
    for trial in protocol["trials"]:
        for directory, suffix in (("runs/statements", ""), ("runs/statement_pipeline", "-proof"),
                                  ("runs/plans", "-proof"), ("runs/proofs", "-proof-check")):
            if (ROOT / directory / (trial["run_id"] + suffix)).exists():
                raise FileExistsError("Trajectory already exists: " + trial["run_id"])
    engine = model.server_start()
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    info = model.model_info(model.model_name(model.load_config(required=True)))
    if engine.get("version") != lock["engine_version"] or info.get("digest") != lock["model"]["digest"]:
        raise ValueError("Pinned runtime identity mismatch.")
    out.mkdir(parents=True)
    ledger = {"schema_version": 1, "run_id": protocol["run_id"], "task": "weak_duality",
              "protocol_sha256": proof_check.sha256(protocol_path), "started_utc": model.utc_now(),
              "status": "RUNNING", "records": [], "engine_version": engine["version"],
              "model_digest": info["digest"], "source_commit": subprocess.run(
                  ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, capture_output=True,
                  check=True).stdout.strip(),
              "cost_scope": "Cumulative includes each reused initial call once; incremental is newly paid repairs only."}
    started = time.monotonic()
    try:
        for trial in protocol["trials"]:
            comparison.verify_sources(protocol)
            ledger["active_trial"] = trial
            model.save_json(out / "ledger.json", ledger)
            print("START " + json.dumps(trial), flush=True)
            meta_path = ROOT / "runs/statements" / trial["run_id"] / "metadata.json"
            try:
                meta = statement_repair.continue_generation(
                    trial["initial_generation_id"], trial["run_id"],
                    max_repairs=protocol["max_repairs"], timeout=protocol["per_call_timeout_seconds"])
                row = row_from_metadata(trial, meta)
                checked = statement_pipeline.run(
                    trial["run_id"], trial["run_id"] + "-proof", task="weak_duality",
                    audit_policy=protocol["audit_policy"])
                row.update(status=checked["status"], accepted=checked["end_to_end_success"],
                           structure_valid=meta["status"] == "STRUCTURE_VALID",
                           faithful=checked["faithful"],
                           faithfulness_evaluated="faithfulness_sha256" in checked,
                           faithfulness_reason=checked.get("faithfulness_reason"),
                           removed_symbols=checked.get("removed_symbols"),
                           search=checked.get("search"), plan_nodes=checked.get("plan_nodes"),
                           plan_sha256=checked.get("plan_sha256"),
                           verification_seconds=checked.get("verification_seconds"),
                           pipeline_report_sha256=proof_check.sha256(
                               ROOT / "runs/statement_pipeline" / (trial["run_id"] + "-proof") / "report.json"))
            except Exception as exc:
                if meta_path.exists():
                    row = row_from_metadata(trial, json.loads(meta_path.read_text()))
                    row["error"] = str(exc)
                else:
                    initial = json.loads((ROOT / "runs/statements" / trial["initial_generation_id"] / "metadata.json").read_text())
                    row = {**trial, "route": "structural_repair", "status": "INFRASTRUCTURE_ERROR",
                           "accepted": False, "error": str(exc), "model_calls": None,
                           "input_tokens": None, "output_tokens": None, "usage_known": False,
                           "known_input_tokens": initial["known_usage"]["prompt_eval_count"],
                           "known_output_tokens": initial["known_usage"]["eval_count"],
                           "incremental_model_calls": None, "incremental_input_tokens": None,
                           "incremental_output_tokens": None, "incremental_usage_known": False}
            if meta_path.exists():
                row["generation_metadata_sha256"] = proof_check.sha256(meta_path)
            ledger["records"].append(row)
            ledger.update(aggregate(ledger["records"]))
            model.save_json(out / "ledger.json", ledger)
            print("RESULT " + json.dumps(row), flush=True)
        ledger["status"] = "COMPLETED"
        return ledger
    finally:
        ledger.update(finished_utc=model.utc_now(), wall_seconds=time.monotonic() - started)
        model.save_json(out / "ledger.json", ledger)
        print("COMPARISON " + json.dumps({"status": ledger["status"], "totals": ledger.get("totals"),
              "incremental_totals": ledger.get("incremental_totals"), "ledger": str(out / "ledger.json")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protocol", type=Path, required=True)
    run(parser.parse_args().protocol)

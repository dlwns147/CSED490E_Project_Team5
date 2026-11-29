#!/usr/bin/env python3
"""Run fresh no-feedback resampling under the registered structural-repair budget."""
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
import statement_resample
import run_statement_repair_comparison as repair_comparison

ROOT = proof_check.ROOT


aggregate = repair_comparison.aggregate


def validate_protocol(protocol):
    if (protocol.get("task"), protocol.get("language_version"),
            protocol.get("audit_policy"), protocol.get("max_resamples")) != (
            "weak_duality", "v2", "unused_symbols_v2", 3):
        raise ValueError("This registered continuation requires weak_duality/v2, fixed audit and three fresh samples.")
    proof_check.safe_run_id(protocol["run_id"])
    trials = protocol.get("trials")
    if not isinstance(trials, list) or len(trials) != 6:
        raise ValueError("Register all six initial trajectories.")
    seen, initial_seen, settings = set(), set(), set()
    calls, cap = 0, 0
    config = model.load_config(required=True)
    historical = json.loads((ROOT / protocol["historical_repair_results"]).read_text())["records"]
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
        expected_seeds = [statement_resample.sampling_seed(seed, n) for n in (1, 2, 3)]
        if trial["fresh_seeds"] != expected_seeds:
            raise ValueError("Fresh seed schedule differs from preregistration.")
        if type(trial["historical_call_cap"]) is not int or not 0 <= trial["historical_call_cap"] <= 3:
            raise ValueError("Historical call cap must be an integer from zero to three.")
        prior_rows = [r for r in historical if r["initial_generation_id"] == initial]
        if len(prior_rows) != 1 or trial["historical_call_cap"] != prior_rows[0]["incremental_model_calls"]:
            raise ValueError("Historical call cap must match the frozen repair record.")
        validated = statement_repair.validate_initial(initial)
        meta = validated["metadata"]
        if (meta["task_id"], meta["language_version"], meta["mode"], meta["seed"],
                meta["model_calls"], meta["grammar"], meta["max_repairs"],
                meta["translation_examples_supplied"]) != (
                "weak_duality", "v2", mode, seed, 1, False, 0, False):
            raise ValueError("Initial trajectory is not the frozen one-shot no-examples condition.")
        eligible = meta["status"] == "STRUCTURE_REJECTED"
        if meta["status"] not in ("STRUCTURE_REJECTED", "STRUCTURE_VALID") or trial["resample_eligible"] is not eligible:
            raise ValueError("Eligibility must use the structural guard only.")
        if eligible:
            calls += 3
            cap += 3 * config["budgets"][mode]
    if settings != {(mode, seed) for mode in ("cheap", "think") for seed in (0, 1, 2)}:
        raise ValueError("Missing paired mode/seed condition.")
    if (calls, cap) != (protocol["max_new_model_calls"], protocol["max_new_output_tokens"]):
        raise ValueError("Registered fresh-sampling bounds disagree with initial structural failures.")
    return calls, cap


def row_from_metadata(trial, meta):
    row = repair_comparison.row_from_metadata(trial, meta)
    row["route"] = "fresh_resample"
    row["resamples_used"] = row.pop("repair_rounds_used")
    row["actual_fresh_seeds"] = [r["sampling_seed"] for r in meta["rounds"][1:] if "sampling_seed" in r]
    return row


def historical_prefix(meta, final_row, call_cap):
    """Derive a predeclared call-capped policy from the observed trajectory."""
    if type(call_cap) is not int or not 0 <= call_cap <= 3:
        raise ValueError("Historical call cap must be an integer from zero to three.")
    if meta["incremental_model_calls"] <= call_cap:
        return {**final_row, "route": "fresh_historical_call_cap",
                "historical_call_cap": call_cap,
                "prefix_scope": "Actual stopped trajectory fits the historical call allowance."}
    prefix = dict(meta)
    prefix["calls"] = meta["calls"][:1 + call_cap]
    prefix["rounds"] = meta["rounds"][:1 + call_cap]
    if len(prefix["rounds"]) != 1 + call_cap or any(
            round_record["status"] != "STRUCTURE_REJECTED" for round_record in prefix["rounds"]):
        raise ValueError("A truncated prefix must contain structural failures only.")
    statement_repair.update_accounting(prefix)
    last = prefix["rounds"][-1]
    prefix.update(status=last["status"], candidate_sha256=last.get("candidate_sha256"),
                  error=last.get("structural_error"), total_wall_seconds=None)
    row = row_from_metadata(final_row, prefix)
    row.update(route="fresh_historical_call_cap", historical_call_cap=call_cap,
               status="TRANSLATION_REJECTED", accepted=False, structure_valid=False,
               faithful=False, faithfulness_evaluated=False, faithfulness_reason=None,
               removed_symbols=None, search=None, plan_nodes=None, plan_sha256=None,
               verification_seconds=0, pipeline_report_sha256=None,
               prefix_scope="Derived first calls only; all candidates failed structure, so no downstream call is needed.")
    return row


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
              "status": "RUNNING", "records": [], "historical_call_cap_records": [], "engine_version": engine["version"],
              "model_digest": info["digest"], "source_commit": subprocess.run(
                  ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True, capture_output=True,
                  check=True).stdout.strip(),
              "cost_scope": "Cumulative includes each reused initial call once; incremental is newly paid fresh calls only; maximum calls/output caps match repair."}
    started = time.monotonic()
    try:
        for trial in protocol["trials"]:
            comparison.verify_sources(protocol)
            ledger["active_trial"] = trial
            model.save_json(out / "ledger.json", ledger)
            print("START " + json.dumps(trial), flush=True)
            meta_path = ROOT / "runs/statements" / trial["run_id"] / "metadata.json"
            try:
                meta = statement_resample.continue_generation(
                    trial["initial_generation_id"], trial["run_id"],
                    max_resamples=protocol["max_resamples"], timeout=protocol["per_call_timeout_seconds"])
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
                    row = {**trial, "route": "fresh_resample", "status": "INFRASTRUCTURE_ERROR",
                           "accepted": False, "error": str(exc), "model_calls": None,
                           "input_tokens": None, "output_tokens": None, "usage_known": False,
                           "known_input_tokens": initial["known_usage"]["prompt_eval_count"],
                           "known_output_tokens": initial["known_usage"]["eval_count"],
                           "incremental_model_calls": None, "incremental_input_tokens": None,
                           "incremental_output_tokens": None, "incremental_usage_known": False}
            if meta_path.exists():
                row["generation_metadata_sha256"] = proof_check.sha256(meta_path)
            ledger["records"].append(row)
            if meta_path.exists():
                prefix = historical_prefix(json.loads(meta_path.read_text()), row, trial["historical_call_cap"])
            else:
                prefix = {**row, "route": "fresh_historical_call_cap",
                          "historical_call_cap": trial["historical_call_cap"],
                          "prefix_scope": "Infrastructure failure before metadata; usage remains unknown."}
            ledger["historical_call_cap_records"].append(prefix)
            ledger["historical_call_cap_summary"] = aggregate(ledger["historical_call_cap_records"])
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

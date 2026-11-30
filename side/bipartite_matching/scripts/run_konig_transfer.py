#!/usr/bin/env python3
"""Registered transfer comparison using shared one-shot initial translations."""
import argparse
import copy
import json
from pathlib import Path
import subprocess
import time

import local_model as model
import proof_check
import run_method_comparison as comparison
import statement_model
import statement_pipeline
import statement_repair
import statement_resample

ROOT = proof_check.ROOT
TASKS = ("submatching_projections", "submatching_cover_bound", "expanded_left_cover_bound")
POLICIES = ("one_shot", "structural_repair", "fresh_resample")


def summarize(records):
    result = comparison.aggregate(records)
    result["by_task"] = [
        {"task": task, **comparison.aggregate([r for r in records if r["task"] == task])}
        for task in TASKS if any(r["task"] == task for r in records)]
    spent = []
    for row in records:
        item = {"route": "unique_spend", "mode": row["mode"], "accepted": False,
                "usage_known": row["incremental_usage_known"],
                "generation_wall_seconds": row["incremental_model_wall_seconds"]}
        for key in ("model_calls", "input_tokens", "output_tokens"):
            item[key] = row["incremental_" + key]
            item["known_" + key] = row.get("known_incremental_" + key, 0)
        spent.append(item)
    result["unique_inference_spend"] = comparison.aggregate(spent)
    return result


def validate_protocol(protocol):
    if (tuple(protocol["tasks"]), tuple(protocol["policies"]), protocol["language_version"],
            protocol["audit_policy"], protocol["max_new_calls_per_continuation"]) != (
            TASKS, POLICIES, "v2", "unused_symbols_v2", 3):
        raise ValueError("Registered tasks, policies, language, audit or call bound differ.")
    proof_check.safe_run_id(protocol["run_id"])
    cohorts = protocol["cohorts"]
    if len(cohorts) != 18:
        raise ValueError("Require three tasks, two modes and three initial seeds.")
    settings, ids = set(), set()
    allowance = 0
    config = model.load_config(required=True)
    for cohort in cohorts:
        task, mode, seed = cohort["task"], cohort["mode"], cohort["seed"]
        if task not in TASKS or mode not in ("cheap", "think") or type(seed) is not int or seed not in (0, 1, 2):
            raise ValueError("Unknown cohort setting.")
        settings.add((task, mode, seed))
        for policy in POLICIES:
            rid = cohort["run_ids"][policy]
            proof_check.safe_run_id(rid)
            proof_check.safe_run_id(rid + "-proof-check")
            if rid in ids:
                raise ValueError("Duplicate run ID.")
            ids.add(rid)
        if cohort["fresh_seeds"] != [statement_resample.sampling_seed(seed, n) for n in (1, 2, 3)]:
            raise ValueError("Fresh seed schedule mismatch.")
        if cohort["repair_seeds"] != [seed] * 3:
            raise ValueError("Repair must retain the initial seed.")
        # This preflight prepares requests only; it never starts a model.
        conf, _, _, _, base = statement_model.prepare(mode, seed, task, "v2")
        statement_model.make_request(model.model_name(conf), conf, base, mode, seed)
        worst_feedback, _ = statement_model.make_feedback("x" * 5000, "e" * 2000)
        statement_model.make_request(model.model_name(conf), conf,
                                     base + "\n\n" + worst_feedback, mode, seed)
        allowance += 7 * config["budgets"][mode]
    expected = {(task, mode, seed) for task in TASKS for mode in ("cheap", "think") for seed in (0, 1, 2)}
    if settings != expected:
        raise ValueError("Cohort coverage is incomplete.")
    if protocol["max_unique_model_calls"] != 126 or protocol["max_unique_output_tokens"] != allowance:
        raise ValueError("Worst-case unique budget mismatch.")
    return 126, allowance


def generation_row(cohort, policy, meta):
    cumulative = meta["usage"]
    new = cumulative if policy == "one_shot" else meta["incremental_usage"]
    known = meta["known_usage"]
    new_known = known if policy == "one_shot" else meta["incremental_known_usage"]
    new_calls = meta["model_calls"] if policy == "one_shot" else meta["incremental_model_calls"]
    return {
        "task": cohort["task"], "mode": cohort["mode"], "seed": cohort["seed"],
        "route": policy, "run_id": cohort["run_ids"][policy],
        "generation_run_id": meta["run_id"],
        "initial_generation_id": cohort["run_ids"]["one_shot"],
        "status": "INFRASTRUCTURE_ERROR", "accepted": False,
        "generation_status": meta["status"], "model_calls": meta["model_calls"],
        "known_model_calls": meta["model_calls"],
        "input_tokens": cumulative["prompt_eval_count"], "output_tokens": cumulative["eval_count"],
        "known_input_tokens": known["prompt_eval_count"], "known_output_tokens": known["eval_count"],
        "usage_known": meta["usage_known"],
        "incremental_model_calls": new_calls, "known_incremental_model_calls": new_calls,
        "incremental_input_tokens": new["prompt_eval_count"],
        "incremental_output_tokens": new["eval_count"],
        "known_incremental_input_tokens": new_known["prompt_eval_count"],
        "known_incremental_output_tokens": new_known["eval_count"],
        "incremental_usage_known": meta["usage_known"] if policy == "one_shot" else meta["incremental_usage_known"],
        "generation_wall_seconds": sum(call.get("wall_seconds", 0) for call in meta["calls"]),
        "incremental_model_wall_seconds": sum(call.get("wall_seconds", 0) for call in meta["calls"]
            if policy == "one_shot" or not call.get("reused_initial", False)),
        "round_statuses": [round_record["status"] for round_record in meta["rounds"]],
        "candidate_sha256": meta.get("candidate_sha256"), "structural_error": meta.get("error"),
        "actual_call_seeds": [call["options"]["seed"] for call in meta["calls"]],
        "generation_metadata_sha256": proof_check.sha256(ROOT / "runs/statements" / meta["run_id"] / "metadata.json"),
    }


def evaluate(cohort, policy, meta):
    row = generation_row(cohort, policy, meta)
    checked = statement_pipeline.run(meta["run_id"], row["run_id"] + "-proof",
                                     task=cohort["task"], audit_policy="unused_symbols_v2")
    row.update(
        status=checked["status"], accepted=checked["end_to_end_success"],
        structure_valid=meta["status"] == "STRUCTURE_VALID", faithful=checked["faithful"],
        faithfulness_evaluated="faithfulness_sha256" in checked,
        faithfulness_reason=checked.get("faithfulness_reason"),
        removed_symbols=checked.get("removed_symbols"),
        search=checked.get("search"), plan_nodes=checked.get("plan_nodes"),
        plan_sha256=checked.get("plan_sha256"),
        lean_verified=checked.get("lean_verified", False),
        verification_seconds=checked.get("verification_seconds"),
        verification_reused=False,
        pipeline_run_id=row["run_id"] + "-proof",
        pipeline_report_sha256=proof_check.sha256(
            ROOT / "runs/statement_pipeline" / (row["run_id"] + "-proof") / "report.json"))
    return row


def reuse_terminal(cohort, policy, baseline):
    """A terminal initial response ends either policy; no repeated verification."""
    row = copy.deepcopy(baseline)
    row.update(
        route=policy, run_id=cohort["run_ids"][policy],
        continuation_status="INITIAL_TERMINAL_REUSED",
        incremental_model_calls=0, known_incremental_model_calls=0,
        incremental_input_tokens=0, incremental_output_tokens=0,
        known_incremental_input_tokens=0, known_incremental_output_tokens=0,
        incremental_usage_known=True, incremental_model_wall_seconds=0,
        verification_seconds=0, verification_reused=True)
    return row


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    comparison.verify_sources(protocol)
    validate_protocol(protocol)
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison already exists.")
    for cohort in protocol["cohorts"]:
        for rid in cohort["run_ids"].values():
            for directory, suffix in (("runs/statements", ""), ("runs/statement_pipeline", "-proof"),
                                      ("runs/plans", "-proof"), ("runs/proofs", "-proof-check")):
                if (ROOT / directory / (rid + suffix)).exists():
                    raise FileExistsError("Run artifact already exists: " + rid)
    engine = model.server_start()
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    info = model.model_info(model.model_name(model.load_config(required=True)))
    if engine.get("version") != lock["engine_version"] or info.get("digest") != lock["model"]["digest"]:
        raise ValueError("Pinned model/runtime mismatch.")
    out.mkdir(parents=True)
    ledger = {
        "schema_version": 1, "run_id": protocol["run_id"], "status": "RUNNING",
        "protocol_sha256": proof_check.sha256(protocol_path),
        "source_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                       text=True, capture_output=True, check=True).stdout.strip(),
        "model_digest": info["digest"], "engine_version": engine["version"],
        "started_utc": model.utc_now(), "records": [],
        "cost_scope": "Each policy includes its shared initial once. Unique spend counts initial calls once plus all newly incurred continuations."}
    started = time.monotonic()

    def save():
        ledger.update(summarize(ledger["records"]))
        model.save_json(out / "ledger.json", ledger)

    try:
        for cohort in protocol["cohorts"]:
            comparison.verify_sources(protocol)
            ledger["active_cohort"] = cohort
            save()
            print("START " + json.dumps(cohort), flush=True)
            initial_id = cohort["run_ids"]["one_shot"]
            meta = statement_model.generate(cohort["mode"], cohort["seed"], initial_id,
                                             task=cohort["task"], language_version="v2",
                                             timeout=protocol["per_call_timeout_seconds"])
            baseline = evaluate(cohort, "one_shot", meta)
            ledger["records"].append(baseline)
            save()
            print("RESULT " + json.dumps(baseline), flush=True)
            for policy in ("structural_repair", "fresh_resample"):
                comparison.verify_sources(protocol)
                ledger["active_policy"] = policy
                save()
                if meta["status"] != "STRUCTURE_REJECTED":
                    row = reuse_terminal(cohort, policy, baseline)
                else:
                    rid = cohort["run_ids"][policy]
                    if policy == "structural_repair":
                        continued = statement_repair.continue_generation(initial_id, rid,
                            max_repairs=3, timeout=protocol["per_call_timeout_seconds"])
                    else:
                        continued = statement_resample.continue_generation(initial_id, rid,
                            max_resamples=3, timeout=protocol["per_call_timeout_seconds"])
                    row = evaluate(cohort, policy, continued)
                ledger["records"].append(row)
                save()
                print("RESULT " + json.dumps(row), flush=True)
        ledger["status"] = "COMPLETED"
        return ledger
    except Exception as exc:
        ledger.update(status="INTERRUPTED", error=str(exc),
                      error_note="Raw artifacts retain incurred calls; reconcile them before reporting aggregate spending. No automatic rerun.")
        raise
    finally:
        ledger.update(finished_utc=model.utc_now(), wall_seconds=time.monotonic() - started)
        save()
        print("COMPARISON " + json.dumps({"status": ledger["status"],
            "unique_inference_spend": ledger.get("unique_inference_spend"),
            "ledger": str(out / "ledger.json")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protocol", type=Path, required=True)
    run(parser.parse_args().protocol)

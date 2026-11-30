#!/usr/bin/env python3
"""Diagnose structural feedback with the retained fresh arm's seed schedule."""
import argparse
import copy
import json
from pathlib import Path
import subprocess
import time

import local_model as model
import proof_check
import run_method_comparison as comparison
import run_konig_transfer as transfer
import statement_model
import statement_repair
import statement_resample

ROOT = proof_check.ROOT
TASKS = transfer.TASKS
NEW_POLICY = "seed_matched_repair"
POLICIES = transfer.POLICIES + (NEW_POLICY,)
HISTORICAL_RUN = "konig-transfer-v1"


def relative_file(name):
    rel = Path(name)
    if not rel.parts or rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Artifact path must stay inside the lab.")
    return ROOT / rel


def row_key(row):
    return row["task"], row["mode"], row["seed"], row["route"]


def historical_index(historical):
    rows = historical["records"]
    indexed = {row_key(r): r for r in rows}
    expected = {(t, m, s, route) for t in TASKS for m in ("cheap", "think")
                for s in (0, 1, 2) for route in transfer.POLICIES}
    if len(rows) != 54 or set(indexed) != expected:
        raise ValueError("Historical cohort/policy coverage is not the frozen 54-row grid.")
    return indexed


def reconcile_call(source, call):
    """Bind usage and request identity to one retained, actually incurred call."""
    request_path = relative_file(str(source / call["call_id"] / "request.json"))
    response_path = relative_file(str(source / call["call_id"] / "response.json"))
    if (proof_check.sha256(request_path) != call["request_sha256"]
            or proof_check.sha256(response_path) != call["response_sha256"]):
        raise ValueError("Retained raw call hash mismatch.")
    request = json.loads(request_path.read_text())
    response = json.loads(response_path.read_text())
    if request["options"] != call["options"]:
        raise ValueError("Retained request options mismatch.")
    if (proof_check.sha256(request_path.parent / "prompt.txt") != call["prompt_sha256"]
            or statement_model.digest(request["prompt"].encode()) != call["prompt_sha256"]):
        raise ValueError("Retained prompt mismatch.")
    if response.get("done") is not True:
        raise ValueError("Retained response was not complete.")
    if any(type(call[k]) is not int or call[k] < 0 for k in ("input_tokens", "output_tokens")):
        raise ValueError("Retained usage must be known and nonnegative.")
    if (response.get("prompt_eval_count") != call["input_tokens"]
            or response.get("eval_count") != call["output_tokens"]):
        raise ValueError("Retained token usage differs from the raw response.")
    return call["input_tokens"], call["output_tokens"]


def load_historical(protocol):
    blobs = {}
    for key in ("historical_results", "historical_ledger"):
        spec = protocol[key]
        path = relative_file(spec["path"])
        if proof_check.sha256(path) != spec["sha256"]:
            raise ValueError("Retained comparison changed: " + key)
        blobs[key] = json.loads(path.read_text())
    historical, ledger = blobs["historical_results"], blobs["historical_ledger"]
    if (historical.get("run_id") != HISTORICAL_RUN or ledger.get("run_id") != HISTORICAL_RUN
            or historical.get("status") != "COMPLETED" or ledger.get("status") != "COMPLETED"
            or historical["records"] != ledger["records"]
            or historical["ledger_sha256"] != protocol["historical_ledger"]["sha256"]):
        raise ValueError("Retained results do not match the completed raw ledger.")
    for key in ("model_digest", "engine_version"):
        if historical[key] != protocol[key] or ledger[key] != protocol[key]:
            raise ValueError("Historical and registered runtime identities differ.")
    hashes = protocol["retained_artifact_sha256"]
    if not hashes or hashes != historical["artifact_sha256"]:
        raise ValueError("Freeze every historical raw artifact, not a selected subset.")
    for name, digest in hashes.items():
        if proof_check.sha256(relative_file(name)) != digest:
            raise ValueError("Retained artifact changed: " + name)
    index = historical_index(historical)
    for row in index.values():
        source = ROOT / "runs/statements" / row["generation_run_id"]
        if proof_check.sha256(source / "metadata.json") != row["generation_metadata_sha256"]:
            raise ValueError("Retained generation metadata changed.")
        meta = json.loads((source / "metadata.json").read_text())
        pipeline = ROOT / "runs/statement_pipeline" / row["pipeline_run_id"] / "report.json"
        if proof_check.sha256(pipeline) != row["pipeline_report_sha256"]:
            raise ValueError("Retained pipeline report changed.")
        report = json.loads(pipeline.read_text())
        if (report["status"] != row["status"]
                or report["end_to_end_success"] != row["accepted"]
                or meta["status"] != row["generation_status"]
                or meta["model_calls"] != row["model_calls"]
                or meta["usage"]["prompt_eval_count"] != row["input_tokens"]
                or meta["usage"]["eval_count"] != row["output_tokens"]
                or meta.get("candidate_sha256") != row["candidate_sha256"]):
            raise ValueError("Retained row differs from generation or verification evidence.")
    seen, inputs, outputs = set(), 0, 0
    for call in historical["unique_calls"]:
        key = (call["generation_run_id"], call["call_id"])
        if key in seen:
            raise ValueError("A historical call is counted twice.")
        seen.add(key)
        inp, out = reconcile_call(Path("runs/statements") / call["generation_run_id"], call)
        inputs += inp
        outputs += out
    total = historical["unique_inference_spend"]
    if (len(seen), inputs, outputs, inputs + outputs) != (
            total["model_calls"], total["input_tokens"], total["output_tokens"],
            total["total_tokens"]):
        raise ValueError("Historical unique spending does not reconcile.")
    return historical


def validate_protocol(protocol, historical):
    if (tuple(protocol["tasks"]), tuple(protocol["policies"]), protocol["language_version"],
            protocol["audit_policy"], protocol["max_new_calls_per_continuation"]) != (
            TASKS, POLICIES, "v2", "unused_symbols_v2", 3):
        raise ValueError("Task, policy, language, audit or continuation cap differs.")
    proof_check.safe_run_id(protocol["run_id"])
    if protocol["per_call_timeout_seconds"] != 1800:
        raise ValueError("Per-call timeout differs from the frozen condition.")
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    if (protocol["model_digest"] != lock["model"]["digest"]
            or protocol["engine_version"] != lock["engine_version"]
            or protocol["model_name"] != lock["model"]["name"]):
        raise ValueError("Protocol runtime identity differs from the model lock.")
    index = historical_index(historical)
    cohorts = protocol["cohorts"]
    if len(cohorts) != 18:
        raise ValueError("Require all eighteen retained initial cohorts.")
    seen, ids, eligible, output_allowance = set(), set(), 0, 0
    config = model.load_config(required=True)
    for cohort in cohorts:
        task, mode, seed = cohort["task"], cohort["mode"], cohort["seed"]
        if task not in TASKS or mode not in ("cheap", "think") or type(seed) is not int or seed not in (0, 1, 2):
            raise ValueError("Unsupported cohort.")
        key = task, mode, seed
        if key in seen:
            raise ValueError("Duplicate cohort.")
        seen.add(key)
        if set(cohort["run_ids"]) != {"one_shot", NEW_POLICY}:
            raise ValueError("Only the retained initial and new repair ID belong in a cohort.")
        initial = index[(*key, "one_shot")]
        if cohort["run_ids"]["one_shot"] != initial["generation_run_id"]:
            raise ValueError("Initial generation differs from the retained cohort.")
        rid = cohort["run_ids"][NEW_POLICY]
        proof_check.safe_run_id(rid)
        proof_check.safe_run_id(rid + "-proof-check")
        if rid in ids or rid in {r["run_id"] for r in historical["records"]}:
            raise ValueError("Duplicate or historical new-run ID.")
        ids.add(rid)
        expected_seeds = [statement_resample.sampling_seed(seed, n) for n in (1, 2, 3)]
        if (cohort["repair_seeds"] != expected_seeds
                or any(type(s) is not int for s in cohort["repair_seeds"])):
            raise ValueError("Repair seeds must match the retained fresh policy by round.")
        fresh = index[(*key, "fresh_resample")]
        if fresh["actual_call_seeds"] != [seed] + expected_seeds[:fresh["model_calls"] - 1]:
            raise ValueError("Historical fresh calls do not follow the registered schedule.")
        if initial["generation_status"] == "STRUCTURE_REJECTED":
            eligible += 1
            output_allowance += 3 * config["budgets"][mode]
    expected = {(t, m, s) for t in TASKS for m in ("cheap", "think") for s in (0, 1, 2)}
    if seen != expected or eligible != 9:
        raise ValueError("The retained cohort grid or eligible set changed.")
    if (protocol["max_new_model_calls"] != 3 * eligible
            or protocol["max_new_output_tokens"] != output_allowance
            or output_allowance != 110592):
        raise ValueError("Registered new inference allowance differs from actual eligibility.")
    return 3 * eligible, output_allowance


def retained_row(row):
    """Reuse a historical policy outcome without charging its calls again."""
    result = copy.deepcopy(row)
    result["historical_incremental_spend"] = {
        k: result.get("incremental_" + k)
        for k in ("model_calls", "input_tokens", "output_tokens", "model_wall_seconds")}
    result["historical_verification_seconds"] = result.get("verification_seconds")
    for key in ("model_calls", "input_tokens", "output_tokens"):
        result["incremental_" + key] = 0
        result["known_incremental_" + key] = 0
    result.update(incremental_usage_known=True, incremental_model_wall_seconds=0,
                  verification_seconds=0, verification_reused=True,
                  historical_outcome_reused=True, incurred_this_study=False)
    return result


def new_spend(records):
    result = {"usage_known": all(r["incremental_usage_known"] for r in records)}
    for key in ("model_calls", "input_tokens", "output_tokens"):
        values = [r["incremental_" + key] for r in records]
        result[key] = sum(values) if all(type(v) is int for v in values) else None
        result["known_" + key] = sum(
            r["incremental_" + key] if type(r["incremental_" + key]) is int
            else r.get("known_incremental_" + key, 0) for r in records)
    result["total_tokens"] = (result["input_tokens"] + result["output_tokens"]
                              if result["input_tokens"] is not None and result["output_tokens"] is not None
                              else None)
    result["known_total_tokens"] = result["known_input_tokens"] + result["known_output_tokens"]
    result["model_wall_seconds"] = sum(r.get("incremental_model_wall_seconds") or 0 for r in records)
    return result


def summarize(records):
    result = comparison.aggregate(records)
    result["totals_scope"] = "Dependent cumulative policy rows; not actual experiment spending."
    result["by_task"] = [
        {"task": task, **comparison.aggregate([r for r in records if r["task"] == task])}
        for task in TASKS if any(r["task"] == task for r in records)]
    result["new_inference_spend"] = new_spend(records)
    result["new_inference_by_mode"] = [
        {"mode": mode, **new_spend([r for r in records if r["mode"] == mode])}
        for mode in ("cheap", "think")]
    return result


def preflight_initials(protocol):
    """Revalidate old raw outputs against current inputs without model calls."""
    for cohort in protocol["cohorts"]:
        initial = statement_repair.validate_initial(cohort["run_ids"]["one_shot"])
        if (initial["metadata"]["task_id"], initial["metadata"]["mode"],
                initial["metadata"]["seed"]) != (cohort["task"], cohort["mode"], cohort["seed"]):
            raise ValueError("Validated initial belongs to another cohort.")
        worst, _ = statement_model.make_feedback("x" * 5000, "e" * 2000)
        for seed in cohort["repair_seeds"]:
            statement_model.make_request(initial["name"], initial["config"],
                initial["base"] + "\n\n" + worst, cohort["mode"], seed)


def ensure_new_ids_unused(protocol):
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison exists; never overwrite completed or partial calls.")
    for cohort in protocol["cohorts"]:
        rid = cohort["run_ids"][NEW_POLICY]
        for directory in ("runs/statements", "runs/statement_pipeline", "runs/plans", "runs/proofs"):
            for suffix in ("", "-proof", "-check", "-proof-check"):
                if (ROOT / directory / (rid + suffix)).exists():
                    raise FileExistsError("New-run artifact already exists: " + rid + suffix)
    return out


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    comparison.verify_sources(protocol)
    historical = load_historical(protocol)
    validate_protocol(protocol, historical)
    preflight_initials(protocol)
    out = ensure_new_ids_unused(protocol)
    index = historical_index(historical)
    engine = model.server_start()
    info = model.model_info(protocol["model_name"])
    if (engine.get("version") != protocol["engine_version"]
            or info.get("digest") != protocol["model_digest"]):
        raise ValueError("Actual runtime differs from the registered identity.")
    out.mkdir(parents=True, exist_ok=False)
    ledger = {
        "schema_version": 1, "run_id": protocol["run_id"], "status": "RUNNING",
        "classification": "Posthoc developmental seed-control diagnostic on retained tasks.",
        "protocol_sha256": proof_check.sha256(protocol_path),
        "source_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
            capture_output=True, text=True, check=True).stdout.strip(),
        "started_utc": model.utc_now(), "model_digest": info["digest"],
        "engine_version": engine["version"],
        "historical_run_id": HISTORICAL_RUN,
        "historical_unique_spend": copy.deepcopy(historical["unique_inference_spend"]),
        "records": [retained_row(row) for row in historical["records"]],
        "cost_scope": "Policy totals retain shared initial costs once per policy. New spending excludes every retained historical call; historical unique spending is separate.",
    }
    started = time.monotonic()

    def save():
        ledger.update(summarize(ledger["records"]))
        model.save_json(out / "ledger.json", ledger)

    save()
    try:
        for cohort in protocol["cohorts"]:
            comparison.verify_sources(protocol)
            ledger["active_cohort"] = cohort
            save()
            print("START " + json.dumps(cohort), flush=True)
            baseline = index[(cohort["task"], cohort["mode"], cohort["seed"], "one_shot")]
            if baseline["generation_status"] != "STRUCTURE_REJECTED":
                row = transfer.reuse_terminal(cohort, NEW_POLICY, baseline)
                row.update(historical_outcome_reused=True, incurred_this_study=False)
            else:
                meta = statement_repair.continue_generation(
                    cohort["run_ids"]["one_shot"], cohort["run_ids"][NEW_POLICY],
                    max_repairs=3, timeout=protocol["per_call_timeout_seconds"],
                    repair_seeds=cohort["repair_seeds"])
                if meta["status"] in ("INFRASTRUCTURE_ERROR", "GENERATION_FAILED"):
                    row = transfer.generation_row(cohort, NEW_POLICY, meta)
                    row.update(status=meta["status"], error=meta.get("error"),
                        structure_valid=False, faithful=False, lean_verified=False,
                        verification_seconds=0, verification_reused=False,
                        historical_outcome_reused=False, incurred_this_study=True)
                    ledger["records"].append(row)
                    save()
                    print("RESULT " + json.dumps(row), flush=True)
                    raise RuntimeError(meta.get("error") or meta["status"])
                row = transfer.evaluate(cohort, NEW_POLICY, meta)
                row.update(historical_outcome_reused=False, incurred_this_study=True)
            ledger["records"].append(row)
            save()
            print("RESULT " + json.dumps(row), flush=True)
        ledger["status"] = "COMPLETED"
        return ledger
    except Exception as exc:
        ledger.update(status="INTERRUPTED", error=str(exc),
            error_note="Raw artifacts retain all incurred calls. Reconcile any unfinished row before reporting; no automatic reruns.")
        raise
    finally:
        ledger.update(finished_utc=model.utc_now(), wall_seconds=time.monotonic() - started)
        save()
        print("COMPARISON " + json.dumps({"status": ledger["status"],
            "new_inference_spend": ledger["new_inference_spend"],
            "ledger": str(out / "ledger.json")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protocol", type=Path, required=True)
    run(parser.parse_args().protocol)

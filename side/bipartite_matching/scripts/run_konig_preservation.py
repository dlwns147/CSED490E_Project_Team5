#!/usr/bin/env python3
"""One-shot preservation-guidance comparison against exact retained requests."""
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
import run_konig_seed_control as retained
import statement_model

ROOT = proof_check.ROOT
TASKS = transfer.TASKS
NEW_POLICY = "preservation_guide"
POLICIES = ("one_shot", NEW_POLICY)


def canonical_hash(value):
    return statement_model.digest(
        json.dumps(value, sort_keys=True, separators=(",", ":")).encode())


def guide_path(protocol):
    rel = Path(protocol["preservation"]["path"])
    if not rel.parts or rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Preservation guide must stay inside the lab.")
    path = ROOT / rel
    if proof_check.sha256(path) != protocol["preservation"]["sha256"]:
        raise ValueError("Registered preservation guide changed.")
    return path


def baseline_rows(historical):
    retained.historical_index(historical)
    return [r for r in historical["records"] if r["route"] == "one_shot"]


def validate_protocol(protocol, historical):
    if (tuple(protocol["tasks"]), tuple(protocol["policies"]),
            protocol["language_version"], protocol["audit_policy"]) != (
            TASKS, POLICIES, "v2", "unused_symbols_v2"):
        raise ValueError("Task, policy, language or audit differs.")
    proof_check.safe_run_id(protocol["run_id"])
    if protocol["per_call_timeout_seconds"] != 1800:
        raise ValueError("Per-call timeout differs from the retained condition.")
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    if (protocol["model_name"], protocol["model_digest"], protocol["engine_version"]) != (
            lock["model"]["name"], lock["model"]["digest"], lock["engine_version"]):
        raise ValueError("Protocol runtime differs from the model lock.")
    path = guide_path(protocol)
    if statement_model.read_preservation(path) is None:
        raise ValueError("Preservation guidance is required.")
    if protocol["source_sha256"].get(protocol["preservation"]["path"]) != protocol["preservation"]["sha256"]:
        raise ValueError("Preservation guide must be part of frozen source inputs.")
    baseline = {(r["task"], r["mode"], r["seed"]): r for r in baseline_rows(historical)}
    expected_order = [(t, m, s) for t in TASKS for s in (0, 1, 2) for m in ("cheap", "think")]
    cohorts = protocol["cohorts"]
    if [(c["task"], c["mode"], c["seed"]) for c in cohorts] != expected_order:
        raise ValueError("Require the original eighteen-cohort execution order.")
    ids = set()
    for c in cohorts:
        if type(c["seed"]) is not int:
            raise ValueError("Seed must be an integer.")
        if set(c["run_ids"]) != {"one_shot", NEW_POLICY}:
            raise ValueError("Unexpected cohort routes.")
        old = baseline[(c["task"], c["mode"], c["seed"])]
        if c["run_ids"]["one_shot"] != old["generation_run_id"]:
            raise ValueError("Cohort does not pair with the exact retained initial.")
        rid = c["run_ids"][NEW_POLICY]
        proof_check.safe_run_id(rid)
        proof_check.safe_run_id(rid + "-proof-check")
        if rid in ids or rid in {r["run_id"] for r in historical["records"]}:
            raise ValueError("Duplicate or historical new run ID.")
        ids.add(rid)
    config = model.load_config(required=True)
    output_cap = sum(config["budgets"][c["mode"]] for c in cohorts)
    if (protocol["max_new_model_calls"], protocol["max_new_output_tokens"], output_cap) != (
            18, 92160, 92160):
        raise ValueError("New one-shot allowance must be eighteen calls / 92160 output tokens.")
    plans = protocol["planned_requests"]
    if len(plans) != 18 or {x["run_id"] for x in plans} != ids:
        raise ValueError("Every guided request must be preregistered exactly once.")
    return 18, output_cap


def prepare_matched_request(cohort, preservation_path):
    """Prepare only; no runtime/model call and no old source-check weakening."""
    task, mode, seed = cohort["task"], cohort["mode"], cohort["seed"]
    old_request_path = (ROOT / "runs/statements" / cohort["run_ids"]["one_shot"]
                        / "call-01/request.json")
    old = json.loads(old_request_path.read_text())
    config, task_text, guide, schema, base = statement_model.prepare(
        mode, seed, task, "v2")
    baseline, _ = statement_model.make_request(
        model.model_name(config), config, base, mode, seed)
    if baseline != old:
        raise ValueError("Current default request differs from the retained baseline.")
    new_config, new_task, new_guide, new_schema, guided_base = statement_model.prepare(
        mode, seed, task, "v2", preservation_file=preservation_path)
    appendix = statement_model.read_preservation(preservation_path)
    if (new_config, new_task, new_guide, new_schema) != (config, task_text, guide, schema):
        raise ValueError("Preservation changes a task, schema, guide or model setting.")
    if guided_base != base + statement_model.PRESERVATION_HEADER + appendix.decode("utf-8"):
        raise ValueError("The common appendix must be the only unrendered prompt change.")
    guided, allowance = statement_model.make_request(
        model.model_name(new_config), new_config, guided_base, mode, seed)
    if {k: v for k, v in guided.items() if k != "prompt"} != {
            k: v for k, v in old.items() if k != "prompt"}:
        raise ValueError("Guidance changed a non-prompt request field.")
    expected_prompt = statement_model.render(
        statement_model.SYSTEM, base + statement_model.PRESERVATION_HEADER + appendix.decode("utf-8"), mode)
    if guided["prompt"] != expected_prompt:
        raise ValueError("Guidance changed system text or chat framing.")
    plan = {
        "run_id": cohort["run_ids"][NEW_POLICY],
        "baseline_request_sha256": proof_check.sha256(old_request_path),
        "guided_request_canonical_sha256": canonical_hash(guided),
        "guided_prompt_sha256": statement_model.digest(guided["prompt"].encode()),
    }
    return guided, plan, allowance


def preflight_requests(protocol):
    path = guide_path(protocol)
    planned = {x["run_id"]: x for x in protocol["planned_requests"]}
    requests = {}
    for c in protocol["cohorts"]:
        request, observed, _ = prepare_matched_request(c, path)
        if observed != planned[c["run_ids"][NEW_POLICY]]:
            raise ValueError("Actual planned request differs from registration.")
        requests[c["run_ids"][NEW_POLICY]] = request
    return requests


def ensure_new_ids_unused(protocol):
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison exists; never overwrite actual calls.")
    for c in protocol["cohorts"]:
        rid = c["run_ids"][NEW_POLICY]
        for directory in ("runs/statements", "runs/statement_pipeline", "runs/plans", "runs/proofs"):
            for suffix in ("", "-proof", "-check", "-proof-check"):
                if (ROOT / directory / (rid + suffix)).exists():
                    raise FileExistsError("New artifact already exists: " + rid + suffix)
    return out


def as_new_one_shot(cohort):
    """Reuse accounting/evaluation code without calling a guided run a repair."""
    c = copy.deepcopy(cohort)
    c["run_ids"] = {"one_shot": cohort["run_ids"][NEW_POLICY]}
    return c


def label_new_row(row, cohort):
    row.update(
        route=NEW_POLICY, historical_outcome_reused=False, incurred_this_study=True,
        paired_baseline_generation_id=cohort["run_ids"]["one_shot"],
        preservation_guidance_supplied=True)
    return row


def generation_row(cohort, meta):
    return label_new_row(transfer.generation_row(as_new_one_shot(cohort), "one_shot", meta), cohort)


def evaluate(cohort, meta):
    return label_new_row(transfer.evaluate(as_new_one_shot(cohort), "one_shot", meta), cohort)


def verify_actual_request(cohort, meta, request, protocol):
    if (meta.get("model_calls") != 1 or len(meta.get("calls", [])) != 1
            or meta.get("max_model_calls") != 1 or meta.get("grammar") is not False
            or meta.get("max_repairs") != 0 or meta.get("translation_examples_supplied") is not False
            or meta.get("preservation_guidance_supplied") is not True
            or meta.get("preservation_sha256") != protocol["preservation"]["sha256"]):
        raise ValueError("Generation changed registered one-shot assistance or call count.")
    if (meta["task_id"], meta["mode"], meta["seed"]) != (
            cohort["task"], cohort["mode"], cohort["seed"]):
        raise ValueError("Generated cohort differs from registration.")
    source = ROOT / "runs/statements" / meta["run_id"]
    call = meta["calls"][0]
    if call["round"] != 0 or call["stage"] != "free":
        raise ValueError("Unexpected formatter or repair call.")
    if proof_check.sha256(source / "preservation.txt") != protocol["preservation"]["sha256"]:
        raise ValueError("Saved guidance bytes differ from registration.")
    actual = json.loads((source / call["request_file"]).read_text())
    if actual != request or call["options"] != request["options"]:
        raise ValueError("Actual request differs from its preregistered one-shot request.")
    if (call["prompt_sha256"] != statement_model.digest(request["prompt"].encode())
            or (source / call["request_file"]).parent.joinpath("prompt.txt").read_text() != request["prompt"]):
        raise ValueError("Actual rendered prompt differs from registration.")


def summarize(records):
    result = comparison.aggregate(records)
    result["totals_scope"] = "Historical baseline plus new guide; new inference spending is separate."
    result["by_task"] = [
        {"task": t, **comparison.aggregate([r for r in records if r["task"] == t])}
        for t in TASKS if any(r["task"] == t for r in records)]
    result["new_inference_spend"] = retained.new_spend(records)
    result["new_inference_by_mode"] = [
        {"mode": m, **retained.new_spend([r for r in records if r["mode"] == m])}
        for m in ("cheap", "think")]
    return result


def interrupted_row(cohort, meta, error=None, failure_status=None):
    row = generation_row(cohort, meta)
    row.update(
        status=failure_status or (meta["status"] if error is None else "REQUEST_AUDIT_FAILED"),
        structure_valid=meta["status"] == "STRUCTURE_VALID", faithful=False,
        faithfulness_evaluated=False, lean_verified=False, verification_seconds=0,
        verification_reused=False, interruption_error=error or meta.get("error"))
    return row


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    comparison.verify_sources(protocol)
    historical = retained.load_historical(protocol)
    validate_protocol(protocol, historical)
    requests = preflight_requests(protocol)
    out = ensure_new_ids_unused(protocol)
    engine = model.server_start()
    info = model.model_info(protocol["model_name"])
    if (engine.get("version") != protocol["engine_version"]
            or info.get("digest") != protocol["model_digest"]):
        raise ValueError("Actual model/runtime differs from registration.")
    old_rows = baseline_rows(historical)
    out.mkdir(parents=True, exist_ok=False)
    ledger = {
        "schema_version": 1, "run_id": protocol["run_id"], "status": "RUNNING",
        "classification": "Development preservation-guidance comparison on known tasks.",
        "protocol_sha256": proof_check.sha256(protocol_path),
        "source_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
            capture_output=True, text=True, check=True).stdout.strip(),
        "started_utc": model.utc_now(), "model_digest": info["digest"],
        "engine_version": engine["version"], "historical_run_id": historical["run_id"],
        "historical_baseline_cost": comparison.aggregate(old_rows),
        "historical_unique_transfer_spend": copy.deepcopy(historical["unique_inference_spend"]),
        "records": [retained.retained_row(r) for r in old_rows],
        "cost_scope": "The baseline is retained at zero new cost. Each new guided one-shot call is charged once; no initial call is reused inside a guided trajectory.",
    }
    started = time.monotonic()

    def save():
        ledger.update(summarize(ledger["records"]))
        model.save_json(out / "ledger.json", ledger)

    save()
    try:
        for c in protocol["cohorts"]:
            comparison.verify_sources(protocol)
            ledger["active_cohort"] = c
            save()
            print("START " + json.dumps(c), flush=True)
            meta = statement_model.generate(
                c["mode"], c["seed"], c["run_ids"][NEW_POLICY],
                grammar=False, max_repairs=0, timeout=protocol["per_call_timeout_seconds"],
                task=c["task"], language_version="v2", preservation_file=guide_path(protocol))
            if meta["status"] in ("INFRASTRUCTURE_ERROR", "GENERATION_FAILED"):
                row = interrupted_row(c, meta)
                ledger["records"].append(row)
                save()
                raise RuntimeError(meta.get("error") or meta["status"])
            try:
                verify_actual_request(c, meta, requests[c["run_ids"][NEW_POLICY]], protocol)
            except Exception as exc:
                ledger["records"].append(interrupted_row(c, meta, str(exc)))
                save()
                raise
            try:
                row = evaluate(c, meta)
            except Exception as exc:
                ledger["records"].append(interrupted_row(c, meta, str(exc), "PIPELINE_ERROR"))
                save()
                raise
            ledger["records"].append(row)
            save()
            print("RESULT " + json.dumps(row), flush=True)
            # The pipeline can return an error report instead of raising.
            # Keep its charged row, then stop before any subsequent cohort.
            if row["status"] == "INFRASTRUCTURE_ERROR":
                raise RuntimeError("Verification pipeline returned an infrastructure error: "
                                   + row["pipeline_run_id"])
        ledger["status"] = "COMPLETED"
        return ledger
    except Exception as exc:
        ledger.update(status="INTERRUPTED", error=str(exc),
            error_note="Raw artifacts preserve all incurred calls. Reconcile any unfinished row before reporting; never silently rerun used IDs.")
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

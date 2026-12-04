#!/usr/bin/env python3
"""Paired new-seed replication with two freshly generated one-shot arms."""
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
import run_konig_seed_control as accounting
import run_konig_preservation as preservation
import statement_model

ROOT = proof_check.ROOT
TASKS = transfer.TASKS
POLICIES = ("one_shot", "preservation_guide")
SEEDS = (3, 4, 5)
MODES = ("cheap", "think")
canonical_hash = preservation.canonical_hash


def reference_path(cohort):
    proof_check.safe_run_id(cohort["reference_run_id"])
    return Path("runs/statements") / cohort["reference_run_id"] / "call-01/request.json"


def guide_path(protocol):
    rel = Path(protocol["preservation"]["path"])
    if not rel.parts or rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Preservation guide must stay inside the lab.")
    path = ROOT / rel
    if proof_check.sha256(path) != protocol["preservation"]["sha256"]:
        raise ValueError("Registered preservation guide changed.")
    return path


def verify_references(protocol):
    expected = {str(reference_path(c)) for c in protocol["cohorts"]}
    if set(protocol["reference_request_sha256"]) != expected:
        raise ValueError("Historical reference request coverage differs.")
    for name, digest in protocol["reference_request_sha256"].items():
        if proof_check.sha256(ROOT / name) != digest:
            raise ValueError("Historical reference request changed: " + name)


def validate_protocol(protocol):
    if (tuple(protocol["tasks"]), tuple(protocol["policies"]), tuple(protocol["seeds"]),
            protocol["language_version"], protocol["audit_policy"]) != (
            TASKS, POLICIES, SEEDS, "v2", "unused_symbols_v2"):
        raise ValueError("Task, policy, seeds, language or audit differs.")
    proof_check.safe_run_id(protocol["run_id"])
    if protocol["per_call_timeout_seconds"] != 1800:
        raise ValueError("Per-call timeout differs.")
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    if (protocol["model_name"], protocol["model_digest"], protocol["engine_version"]) != (
            lock["model"]["name"], lock["model"]["digest"], lock["engine_version"]):
        raise ValueError("Protocol runtime differs from the model lock.")
    path = guide_path(protocol)
    if statement_model.read_preservation(path) is None:
        raise ValueError("Preservation guidance is required.")
    if protocol["source_sha256"].get(protocol["preservation"]["path"]) != protocol["preservation"]["sha256"]:
        raise ValueError("Preservation guide must be a frozen source.")
    expected = [(t, m, s) for t in TASKS for s in SEEDS for m in MODES]
    cohorts = protocol["cohorts"]
    if [(c["task"], c["mode"], c["seed"]) for c in cohorts] != expected:
        raise ValueError("Require all eighteen pairs in the fixed execution order.")
    config = model.load_config(required=True)
    if config["budgets"] != {"cheap": 2048, "think": 8192}:
        raise ValueError("Output caps differ from the original experiment.")
    if protocol["model_settings"] != config:
        raise ValueError("Registered model configuration differs.")
    if protocol["search_limits"] != {
            "max_attempts": 5000, "max_facts": 128, "max_rounds": 20, "timeout": 10}:
        raise ValueError("Registered search limits differ.")
    ids = set()
    references = {c["reference_run_id"] for c in cohorts}
    if len(references) != 18:
        raise ValueError("Require eighteen distinct historical request references.")
    for c in cohorts:
        if type(c["seed"]) is not int or set(c["run_ids"]) != set(POLICIES):
            raise ValueError("Unexpected seed or cohort routes.")
        parity = (TASKS.index(c["task"]) + SEEDS.index(c["seed"]) + MODES.index(c["mode"])) % 2
        if c["arm_order"] != list(POLICIES[::1 if parity == 0 else -1]):
            raise ValueError("Arm order must follow the preregistered balanced parity.")
        for rid in c["run_ids"].values():
            proof_check.safe_run_id(rid)
            proof_check.safe_run_id(rid + "-proof-check")
            if rid in ids or rid in references:
                raise ValueError("New run IDs must be unique and distinct from references.")
            ids.add(rid)
    verify_references(protocol)
    output_cap = 2 * sum(config["budgets"][c["mode"]] for c in cohorts)
    if (protocol["max_new_model_calls"], protocol["max_new_output_tokens"], output_cap) != (
            36, 184320, 184320):
        raise ValueError("Require exactly 36 single calls / 184320 maximum output tokens.")
    plans = protocol["planned_requests"]
    if len(plans) != 36 or {x["run_id"] for x in plans} != ids:
        raise ValueError("Every new request must be preregistered exactly once.")
    return 36, output_cap


def prepare_pair(cohort, preservation_path):
    """Construct requests offline: only seed and the fixed appendix may change."""
    task, mode, seed = cohort["task"], cohort["mode"], cohort["seed"]
    old_path = ROOT / reference_path(cohort)
    old = json.loads(old_path.read_text())
    if old["options"]["seed"] != seed - 3:
        raise ValueError("Historical reference seed must equal the new seed minus three.")
    config, task_text, guide, schema, base = statement_model.prepare(mode, seed, task, "v2")
    baseline, allowance = statement_model.make_request(
        model.model_name(config), config, base, mode, seed)
    expected = copy.deepcopy(old)
    expected["options"]["seed"] = seed
    if baseline != expected:
        raise ValueError("New baseline must differ from its historical request only in seed.")
    nc, nt, ng, ns, guided_base = statement_model.prepare(
        mode, seed, task, "v2", preservation_file=preservation_path)
    appendix = statement_model.read_preservation(preservation_path)
    if (nc, nt, ng, ns) != (config, task_text, guide, schema):
        raise ValueError("Guidance changes a task, schema, guide or model setting.")
    if guided_base != base + statement_model.PRESERVATION_HEADER + appendix.decode("utf-8"):
        raise ValueError("The common appendix must be the only unrendered prompt change.")
    guided, guided_allowance = statement_model.make_request(
        model.model_name(nc), nc, guided_base, mode, seed)
    if {k: v for k, v in guided.items() if k != "prompt"} != {
            k: v for k, v in baseline.items() if k != "prompt"}:
        raise ValueError("Guidance changed a non-prompt request field.")
    if guided["prompt"] != statement_model.render(statement_model.SYSTEM, guided_base, mode):
        raise ValueError("Guidance changed system text or chat framing.")
    requests = dict(zip(POLICIES, (baseline, guided)))
    plans = [{"run_id": cohort["run_ids"][policy],
              "reference_request_sha256": proof_check.sha256(old_path),
              "request_canonical_sha256": canonical_hash(request),
              "prompt_sha256": statement_model.digest(request["prompt"].encode())}
             for policy, request in requests.items()]
    return requests, plans, allowance + guided_allowance


def preflight_requests(protocol):
    verify_references(protocol)
    path = guide_path(protocol)
    planned = {x["run_id"]: x for x in protocol["planned_requests"]}
    requests = {}
    for cohort in protocol["cohorts"]:
        pair, observed, _ = prepare_pair(cohort, path)
        for record in observed:
            if record != planned[record["run_id"]]:
                raise ValueError("Actual planned request differs from registration.")
        for policy, request in pair.items():
            requests[cohort["run_ids"][policy]] = request
    return requests


def ensure_new_ids_unused(protocol):
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison exists; never overwrite actual calls.")
    for cohort in protocol["cohorts"]:
        for rid in cohort["run_ids"].values():
            for directory in ("runs/statements", "runs/statement_pipeline", "runs/plans", "runs/proofs"):
                for suffix in ("", "-proof", "-check", "-proof-check"):
                    if (ROOT / directory / (rid + suffix)).exists():
                        raise FileExistsError("New artifact already exists: " + rid + suffix)
    return out


def as_single(cohort, policy):
    result = copy.deepcopy(cohort)
    result["run_ids"] = {"one_shot": cohort["run_ids"][policy]}
    return result


def label_row(row, cohort, policy):
    row.update(route=policy, historical_outcome_reused=False, incurred_this_study=True,
               paired_baseline_generation_id=cohort["run_ids"]["one_shot"],
               reference_request_run_id=cohort["reference_run_id"],
               preservation_guidance_supplied=policy == "preservation_guide")
    return row


def generation_row(cohort, policy, meta):
    return label_row(transfer.generation_row(as_single(cohort, policy), "one_shot", meta), cohort, policy)


def evaluate(cohort, policy, meta):
    return label_row(transfer.evaluate(as_single(cohort, policy), "one_shot", meta), cohort, policy)


def verify_actual_request(cohort, policy, meta, request, protocol):
    guided = policy == "preservation_guide"
    rid = cohort["run_ids"][policy]
    if (meta.get("run_id"), meta.get("task_id"), meta.get("mode"), meta.get("seed")) != (
            rid, cohort["task"], cohort["mode"], cohort["seed"]):
        raise ValueError("Actual generation identity differs.")
    if (meta.get("model_calls") != 1 or len(meta.get("calls", [])) != 1
            or meta.get("max_model_calls") != 1 or meta.get("grammar") is not False
            or meta.get("max_repairs") != 0 or meta.get("translation_examples_supplied") is not False
            or meta.get("preservation_guidance_supplied") is not guided
            or meta.get("preservation_sha256") != (protocol["preservation"]["sha256"] if guided else None)):
        raise ValueError("Generation changed registered assistance or call count.")
    source = ROOT / "runs/statements" / rid
    if guided:
        if proof_check.sha256(source / "preservation.txt") != protocol["preservation"]["sha256"]:
            raise ValueError("Saved guidance bytes differ from registration.")
    elif (source / "preservation.txt").exists():
        raise ValueError("Baseline unexpectedly has a guidance snapshot.")
    call = meta["calls"][0]
    if call["round"] != 0 or call["stage"] != "free" or call["request_file"] != "call-01/request.json":
        raise ValueError("Unexpected formatter, repair, or request path.")
    actual = json.loads((source / call["request_file"]).read_text())
    if actual != request or call["options"] != request["options"]:
        raise ValueError("Actual request differs from registration.")
    if (call["prompt_sha256"] != statement_model.digest(request["prompt"].encode())
            or (source / "call-01/prompt.txt").read_text() != request["prompt"]):
        raise ValueError("Actual rendered prompt differs from registration.")


def summarize(records):
    result = comparison.aggregate(records)
    result["totals_scope"] = "All rows are new single-call generations, counted once."
    result["by_task"] = [
        {"task": t, **comparison.aggregate([r for r in records if r["task"] == t])}
        for t in TASKS if any(r["task"] == t for r in records)]
    result["new_inference_spend"] = accounting.new_spend(records)
    result["new_inference_by_mode"] = [
        {"mode": m, **accounting.new_spend([r for r in records if r["mode"] == m])}
        for m in MODES]
    return result


def interrupted_row(cohort, policy, meta, error=None, failure_status=None):
    row = generation_row(cohort, policy, meta)
    row.update(status=failure_status or (meta["status"] if error is None else "REQUEST_AUDIT_FAILED"),
               structure_valid=meta["status"] == "STRUCTURE_VALID", faithful=False,
               faithfulness_evaluated=False, lean_verified=False, verification_seconds=0,
               verification_reused=False, interruption_error=error or meta.get("error"))
    return row


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    comparison.verify_sources(protocol)
    validate_protocol(protocol)
    requests = preflight_requests(protocol)
    out = ensure_new_ids_unused(protocol)
    engine = model.server_start()
    info = model.model_info(protocol["model_name"])
    if (engine.get("version"), info.get("digest")) != (
            protocol["engine_version"], protocol["model_digest"]):
        raise ValueError("Actual model/runtime differs from registration.")
    out.mkdir(parents=True, exist_ok=False)
    ledger = {
        "schema_version": 1, "run_id": protocol["run_id"], "status": "RUNNING",
        "classification": "Known-task new-seed development replication; both arms freshly generated.",
        "protocol_sha256": proof_check.sha256(protocol_path),
        "source_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
            capture_output=True, text=True, check=True).stdout.strip(),
        "started_utc": model.utc_now(), "model_digest": info["digest"],
        "engine_version": engine["version"], "records": [],
        "cost_scope": "Both one-shot arms are new. Charge every input/output token, including thinking and failures, once.",
    }
    started = time.monotonic()

    def save():
        ledger.update(summarize(ledger["records"]))
        model.save_json(out / "ledger.json", ledger)

    save()
    try:
        for cohort in protocol["cohorts"]:
            for policy in cohort["arm_order"]:
                comparison.verify_sources(protocol)
                verify_references(protocol)
                ledger.update(active_cohort=cohort, active_policy=policy)
                save()
                print("START " + json.dumps({"cohort": cohort, "policy": policy}), flush=True)
                meta = statement_model.generate(
                    cohort["mode"], cohort["seed"], cohort["run_ids"][policy],
                    grammar=False, max_repairs=0, timeout=protocol["per_call_timeout_seconds"],
                    task=cohort["task"], language_version="v2",
                    preservation_file=guide_path(protocol) if policy == "preservation_guide" else None)
                if meta["status"] in ("INFRASTRUCTURE_ERROR", "GENERATION_FAILED"):
                    ledger["records"].append(interrupted_row(cohort, policy, meta))
                    save()
                    raise RuntimeError(meta.get("error") or meta["status"])
                try:
                    verify_actual_request(cohort, policy, meta, requests[cohort["run_ids"][policy]], protocol)
                except Exception as exc:
                    ledger["records"].append(interrupted_row(cohort, policy, meta, str(exc)))
                    save()
                    raise
                try:
                    row = evaluate(cohort, policy, meta)
                except Exception as exc:
                    ledger["records"].append(interrupted_row(cohort, policy, meta, str(exc), "PIPELINE_ERROR"))
                    save()
                    raise
                ledger["records"].append(row)
                save()
                print("RESULT " + json.dumps(row), flush=True)
                if row["status"] == "INFRASTRUCTURE_ERROR":
                    raise RuntimeError("Verification pipeline returned an infrastructure error: " + row["pipeline_run_id"])
        ledger["status"] = "COMPLETED"
        return ledger
    except Exception as exc:
        ledger.update(status="INTERRUPTED", error=str(exc),
            error_note="Raw artifacts retain all incurred calls. Reconcile any unfinished call before reporting; never silently rerun used IDs.")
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

#!/usr/bin/env python3
"""Execute a frozen, bounded local-model workflow comparison without training."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import subprocess
import time

import local_model as model
import proof_model
import proof_check
import statement_model
import statement_pipeline

ROOT = proof_check.ROOT
ROUTES = ("direct", "hint", "translate", "grammar")
GUIDANCE_ROUTES = ("api_hint", "examples")
DIRECT_ROUTES = ("direct", "hint", "api_hint")


def aggregate(records):
    """Include every attempt; never replace unknown usage with zero."""
    grouped = defaultdict(list)
    for row in records:
        grouped[(row["route"], row["mode"])].append(row)

    def counts(rows):
        result = {"trajectories": len(rows), "accepted": sum(bool(r.get("accepted")) for r in rows)}
        for key in ("model_calls", "input_tokens", "output_tokens"):
            known = [r[key] for r in rows if type(r.get(key)) is int]
            result["known_" + key] = sum(
                r[key] if type(r.get(key)) is int else
                r.get("known_" + key, 0) for r in rows)
            result[key] = sum(known) if len(known) == len(rows) else None
        result["usage_known"] = all(r.get("usage_known", False) for r in rows)
        result["generation_wall_seconds"] = sum(r.get("generation_wall_seconds") or 0 for r in rows)
        result["verification_seconds"] = sum(r.get("verification_seconds") or 0 for r in rows)
        return result

    return {"totals": counts(records),
            "by_route_mode": [{"route": route, "mode": mode, **counts(rows)}
                              for (route, mode), rows in sorted(grouped.items())]}


def validate_protocol(protocol):
    if protocol.get("task") not in ("matching_projections", "weak_duality"):
        raise ValueError("Unsupported comparison task.")
    proof_check.safe_run_id(protocol["run_id"])
    trials = protocol["trials"]
    if not isinstance(trials, list) or not trials:
        raise ValueError("Protocol requires trials.")
    if protocol.get("audit_policy", "strict_v1") not in ("strict_v1", "unused_symbols_v2"):
        raise ValueError("Unsupported audit policy.")
    for route, key in (("api_hint", "api_hint_file"), ("examples", "examples_file")):
        if any(t.get("route") == route for t in trials):
            relative = protocol.get(key)
            if not isinstance(relative, str) or relative not in protocol.get("source_sha256", {}):
                raise ValueError("Assistance file must be frozen: " + key)
            if Path(relative).is_absolute() or ".." in Path(relative).parts:
                raise ValueError("Assistance path must stay inside the lab.")
    seen, calls, tokens = set(), 0, 0
    config = model.load_config(required=True)
    for trial in trials:
        proof_check.safe_run_id(trial["run_id"])
        proof_check.safe_run_id(trial["run_id"] + "-proof-check")
        if trial["run_id"] in seen:
            raise ValueError("Duplicate trajectory ID.")
        seen.add(trial["run_id"])
        if trial["route"] not in ROUTES + GUIDANCE_ROUTES or trial["mode"] not in ("cheap", "think") or type(trial["seed"]) is not int:
            raise ValueError("Unsupported trajectory settings.")
        calls += 2 if trial["route"] == "grammar" else 1
        tokens += config["budgets"][trial["mode"]] + (statement_model.FORMAT_BUDGET if trial["route"] == "grammar" else 0)
    if calls != protocol["max_model_calls"] or tokens != protocol["max_output_tokens"]:
        raise ValueError("Registered bounds differ from the actual trajectory budgets.")
    return calls, tokens


def verify_sources(protocol):
    for name, digest in protocol["source_sha256"].items():
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or proof_check.sha256(ROOT / rel) != digest:
            raise ValueError("Frozen source changed: " + name)


def direct_trial(protocol, trial):
    run_id = trial["run_id"]
    hint_key = {"hint": "hint_file", "api_hint": "api_hint_file"}.get(trial["route"])
    hint = ROOT / protocol[hint_key] if hint_key else None
    generated = proof_model.generate(protocol["task"], trial["mode"], trial["seed"],
                                     run_id, protocol["per_call_timeout_seconds"], hint_file=hint)
    out = ROOT / "runs/proofs" / run_id
    metadata_path = out / "metadata.json"
    meta = json.loads(metadata_path.read_text())
    usage = meta.get("usage") or {}
    known = all(type(usage.get(k)) is int and usage[k] >= 0 for k in ("prompt_eval_count", "eval_count"))
    row = {**trial, "task": protocol["task"], "status": "GENERATION_FAILED",
           "generation_status": meta["status"], "accepted": False, "model_calls": 1,
           "input_tokens": usage.get("prompt_eval_count") if type(usage.get("prompt_eval_count")) is int and usage["prompt_eval_count"] >= 0 else None,
           "output_tokens": usage.get("eval_count") if type(usage.get("eval_count")) is int and usage["eval_count"] >= 0 else None,
           "usage_known": known, "generation_wall_seconds": meta["total_wall_seconds"],
           "generation_metadata_sha256": proof_check.sha256(metadata_path),
           "raw_prompt_sha256": meta["raw_prompt_sha256"], "generation_error": meta.get("error"),
           "reference_proof_supplied": meta["reference_proof_supplied"],
           "hint_supplied": hint is not None,
           "assistance": "math_plus_lean_api_v1" if trial["route"] == "api_hint" else trial["route"],
           "hint_sha256": meta.get("assistance", {}).get("hint_sha256")}
    if generated:
        candidate = out / "candidate.leanproof"
        if proof_check.sha256(candidate) != meta["proof_sha256"]:
            raise ValueError("Direct candidate differs from the actual generation.")
        checked = proof_check.check(protocol["task"], candidate, run_id + "-check")
        if checked.get("proof_sha256") != meta["proof_sha256"]:
            raise ValueError("Direct checker consumed a different proof.")
        row.update(status=checked["status"], accepted=checked["status"] == "ACCEPTED",
                   candidate_sha256=meta["proof_sha256"], verification_seconds=checked["wall_seconds"],
                   proof_run_id=run_id + "-check",
                   proof_report_sha256=proof_check.sha256(ROOT / "runs/proofs" / (run_id + "-check") / "report.json"))
    return row


def translation_trial(protocol, trial):
    meta = statement_model.generate(trial["mode"], trial["seed"], trial["run_id"],
                                    grammar=trial["route"] == "grammar", max_repairs=0,
                                    timeout=protocol["per_call_timeout_seconds"],
                                    task=protocol["task"], language_version=protocol["language_version"],
                                    examples_file=(ROOT / protocol["examples_file"] if trial["route"] == "examples" else None))
    checked = statement_pipeline.run(trial["run_id"], trial["run_id"] + "-proof",
                                     task=protocol["task"], audit_policy=protocol.get("audit_policy", "strict_v1"))
    usage = meta["usage"]
    return {**trial, "task": protocol["task"], "status": checked["status"],
            "generation_status": meta["status"], "accepted": checked["end_to_end_success"],
            "model_calls": meta["model_calls"], "input_tokens": usage["prompt_eval_count"],
            "output_tokens": usage["eval_count"], "usage_known": meta["usage_known"],
            "known_input_tokens": meta["known_usage"]["prompt_eval_count"],
            "known_output_tokens": meta["known_usage"]["eval_count"],
            "generation_wall_seconds": meta["total_wall_seconds"],
            "verification_seconds": checked.get("verification_seconds"),
            "structure_valid": meta["status"] == "STRUCTURE_VALID", "faithful": checked["faithful"],
            "faithfulness_evaluated": "faithfulness_sha256" in checked,
            "faithfulness_reason": checked.get("faithfulness_reason"),
            "structural_error": meta.get("error"), "search": checked.get("search"),
            "plan_nodes": checked.get("plan_nodes"), "candidate_sha256": meta.get("candidate_sha256"),
            "plan_sha256": checked.get("plan_sha256"), "repair_rounds_used": len(meta["rounds"]) - 1,
            "generation_metadata_sha256": proof_check.sha256(ROOT / "runs/statements" / trial["run_id"] / "metadata.json"),
            "pipeline_report_sha256": proof_check.sha256(ROOT / "runs/statement_pipeline" / (trial["run_id"] + "-proof") / "report.json"),
            "reference_proof_supplied": False, "hint_supplied": False,
            "audit_policy": protocol.get("audit_policy", "strict_v1"),
            "examples_supplied": meta.get("translation_examples_supplied", False),
            "examples_sha256": meta.get("examples_sha256"),
            "removed_symbols": checked.get("removed_symbols"),
            "normalized_statement_sha256": checked.get("normalized_statement_sha256")}


def run(protocol_path):
    protocol_path = Path(protocol_path)
    protocol = json.loads(protocol_path.read_text())
    validate_protocol(protocol)
    verify_sources(protocol)
    out = ROOT / "runs/comparisons" / protocol["run_id"]
    if out.exists():
        raise FileExistsError("Comparison already exists; do not overwrite or repeat calls.")
    for trial in protocol["trials"]:
        rid = trial["run_id"]
        for directory in ("runs/proofs", "runs/statements", "runs/statement_pipeline", "runs/plans"):
            for suffix in ("", "-check", "-proof", "-proof-check"):
                if (ROOT / directory / (rid + suffix)).exists():
                    raise FileExistsError("Trajectory artifact already exists: " + rid + suffix)
    engine = model.server_start()
    lock = json.loads((ROOT / "configs/model-lock.json").read_text())
    info = model.model_info(model.model_name(model.load_config(required=True)))
    if engine.get("version") != lock["engine_version"] or info.get("digest") != lock["model"]["digest"]:
        raise ValueError("Runtime identity differs from the frozen model lock.")
    out.mkdir(parents=True, exist_ok=False)
    ledger = {"schema_version": 1, "protocol_sha256": proof_check.sha256(protocol_path),
              "run_id": protocol["run_id"], "task": protocol["task"],
              "started_utc": model.utc_now(), "status": "RUNNING", "records": [],
              "source_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                                             capture_output=True, text=True, check=True).stdout.strip(),
              "engine_version": engine["version"], "model_digest": info["digest"]}
    started = time.monotonic()
    try:
        for trial in protocol["trials"]:
            verify_sources(protocol)
            ledger["active_trial"] = trial
            model.save_json(out / "ledger.json", ledger)
            print("START " + json.dumps(trial), flush=True)
            try:
                row = (direct_trial(protocol, trial) if trial["route"] in DIRECT_ROUTES
                       else translation_trial(protocol, trial))
            except Exception as exc:
                # A completed generation may already have paid costs. Preserve
                # them before recording an infrastructure failure.
                base = "runs/proofs" if trial["route"] in DIRECT_ROUTES else "runs/statements"
                meta_path = ROOT / base / trial["run_id"] / "metadata.json"
                meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
                usage = meta.get("usage") or {}
                row = {**trial, "task": protocol["task"], "status": "INFRASTRUCTURE_ERROR",
                       "accepted": False, "error": str(exc),
                       "model_calls": (1 if meta.get("usage") is not None else None) if base == "runs/proofs"
                                      else meta.get("model_calls"),
                       "input_tokens": usage.get("prompt_eval_count"), "output_tokens": usage.get("eval_count"),
                       "known_input_tokens": meta.get("known_usage", {}).get("prompt_eval_count", 0),
                       "known_output_tokens": meta.get("known_usage", {}).get("eval_count", 0),
                       "usage_known": all(type(usage.get(k)) is int and usage[k] >= 0 for k in ("prompt_eval_count", "eval_count")),
                       "generation_wall_seconds": meta.get("total_wall_seconds")}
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
                                         "ledger": str(out / "ledger.json")}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--protocol", type=Path, required=True)
    args = parser.parse_args()
    run(args.protocol)


if __name__ == "__main__":
    main()

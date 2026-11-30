#!/usr/bin/env python3
"""Bind a real model translation to faithfulness audit, proof search and Lean."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

import lean_export
import matching_search
import statement_lang
from statement_normalize import erase_unused_symbols
from local_model import save_json, utc_now
from proof_check import ROOT, read_regular_bounded, safe_run_id, sha256

TASK_IDS = ("weak_duality", "matching_projections") + statement_lang.TRANSFER_TASKS

SOURCE_FILES = (
    "scripts/statement_pipeline.py", "scripts/statement_lang.py", "scripts/statement_normalize.py",
    "scripts/statement_model.py", "scripts/matching_search.py",
    "scripts/proof_plan.py", "scripts/plan_check.py", "scripts/lean_export.py",
    "scripts/proof_check.py", "scripts/lean_env.py", "proofs/tasks.json",
    "statements/weak_duality.txt", "statements/weak_duality.reference.json",
    "statements/schema_v1.json", "statements/schema_v2.json",
    "statements/matching_projections.txt", "statements/matching_projections.reference.json",
    "prompts/statement_language_v2.txt", "lean/MatchingProofs/Basic.lean",
    "lean/ProofAudit.lean", "lean/lake-manifest.json",
) + tuple("statements/" + task + suffix
          for task in statement_lang.TRANSFER_TASKS for suffix in (".txt", ".reference.json"))


def _read_json(path):
    return json.loads(read_regular_bounded(path, 1024 * 1024))


def _bind_candidate(source, metadata):
    """Check the stored candidate against its completed final model call."""
    if metadata.get("status") != "STRUCTURE_VALID":
        raise ValueError("Generation did not pass structural validation.")
    calls, rounds = metadata.get("calls"), metadata.get("rounds")
    if (not isinstance(calls, list) or not calls or
            metadata.get("model_calls") != len(calls) or not rounds):
        raise ValueError("Missing attributable model calls.")
    if metadata.get("candidate_file") != "candidate.json":
        raise ValueError("Unexpected candidate artifact name.")
    candidate = read_regular_bounded(source / "candidate.json", 16384)
    digest = hashlib.sha256(candidate).hexdigest()
    if digest != metadata.get("candidate_sha256"):
        raise ValueError("Candidate digest differs from generation record.")
    final_round = rounds[-1]
    if (final_round.get("candidate_sha256") != digest or
            final_round.get("status") != "STRUCTURE_VALID"):
        raise ValueError("Candidate is not bound to the successful final round.")
    final_call = calls[-1]
    if final_call.get("call_id") not in final_round.get("call_ids", []):
        raise ValueError("Final model call does not belong to the final round.")
    # Read only a recorded relative artifact within this run.
    rel = Path(final_call.get("response_file", ""))
    if not rel.parts or rel.is_absolute() or ".." in rel.parts:
        raise ValueError("Invalid final response path.")
    response_path = source / rel
    if sha256(response_path) != final_call.get("response_sha256"):
        raise ValueError("Final response digest differs from generation record.")
    response = _read_json(response_path)
    if response.get("done") is not True or response.get("done_reason") == "length":
        raise ValueError("Final model response is incomplete.")
    # The same minimal fence removal as the producer; no mathematical repair.
    from statement_model import extract_statement
    if extract_statement(response.get("response", "")).encode("utf-8") != candidate:
        raise ValueError("Stored candidate differs from the actual model response.")
    return candidate


def run(generation_run_id, run_id, verify=True, task=None, audit_policy="strict_v1"):
    """Audit first, then solve only the supported faithful model statement."""
    if audit_policy not in ("strict_v1", "unused_symbols_v2"):
        raise ValueError("Unknown faithfulness audit policy.")
    safe_run_id(generation_run_id)
    safe_run_id(run_id)
    safe_run_id(run_id + "-check")
    source = ROOT / "runs/statements" / generation_run_id
    out = ROOT / "runs/statement_pipeline" / run_id
    for path in (out, ROOT / "runs/plans" / run_id,
                 ROOT / "runs/proofs" / (run_id + "-check")):
        if path.exists():
            raise FileExistsError("Run artifact already exists: " + str(path))
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    report = {
        "schema_version": 1, "run_id": run_id, "generation_run_id": generation_run_id,
        "created_utc": utc_now(), "status": "running",
        "condition": "model_statement_translation_then_symbolic_search",
        "audit_policy": audit_policy,
        "new_model_calls": 0, "new_input_tokens": 0, "new_output_tokens": 0,
        "cost_scope": "Attributed original generation costs; this backend makes no new model calls.",
        "faithful": False, "search_performed": False, "lean_verified": False,
        "end_to_end_success": False, "model_calls": None, "usage": None,
        "usage_known": False, "reference_assistance_in_model_prompt": False,
        "faithfulness_policy": "Task-specific conservative canonical agreement; no semantic-equivalence oracle.",
    }
    phase = "provenance"
    try:
        report["source_sha256"] = {f: sha256(ROOT / f) for f in SOURCE_FILES}
        report["source_commit"] = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True,
            capture_output=True, check=True).stdout.strip()
        report["source_git_status"] = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all", "--", *SOURCE_FILES],
            cwd=ROOT, text=True, capture_output=True, check=True).stdout.splitlines()
        phase = "generation_record"
        metadata_bytes = read_regular_bounded(source / "metadata.json", 1024 * 1024)
        (out / "generation_metadata.json").write_bytes(metadata_bytes)
        report["generation_metadata_sha256"] = hashlib.sha256(metadata_bytes).hexdigest()
        metadata = json.loads(metadata_bytes)
        report.update(generation_status=metadata.get("status"),
                      mode=metadata.get("mode"), seed=metadata.get("seed"),
                      grammar=metadata.get("grammar"), model_calls=metadata.get("model_calls"),
                      usage=metadata.get("usage"), usage_known=metadata.get("usage_known", False),
                      known_usage=metadata.get("known_usage"),
                      unknown_usage_calls=metadata.get("unknown_usage_calls"),
                      generation_wall_seconds=metadata.get("total_wall_seconds"))
        generation_task = metadata.get("task_id", "weak_duality")
        if generation_task not in TASK_IDS:
            raise ValueError("Unsupported generation task.")
        if task is not None and task != generation_task:
            raise ValueError("Requested task differs from the model generation record.")
        task = generation_task
        language_version = metadata.get("language_version", "v1")
        report.update(task_id=task, language_version=language_version)
        if metadata.get("status") != "STRUCTURE_VALID":
            report["status"] = "TRANSLATION_REJECTED"
            return report
        phase = "model_lineage"
        candidate = _bind_candidate(source, metadata)
        candidate_path = out / "statement.json"
        candidate_path.write_bytes(candidate)
        report["statement_sha256"] = sha256(candidate_path)
        phase = "statement_structure"
        statement = statement_lang.load_statement(candidate_path)
        if language_version not in ("v1", "v2") or statement["schema_version"] != int(language_version[1:]):
            raise ValueError("Candidate language version differs from the generation contract.")
        if task != "weak_duality" and language_version != "v2":
            raise ValueError("This task requires statement language v2.")
        interpreted_statement = statement
        report["removed_symbols"] = []
        if audit_policy == "unused_symbols_v2":
            phase = "normalization"
            normalized = erase_unused_symbols(statement)
            interpreted_statement = normalized["statement"]
            expected = {**statement, "symbols": [symbol for symbol in statement["symbols"]
                        if symbol["name"] not in normalized["removed_symbols"]]}
            if interpreted_statement != expected:
                raise ValueError("Normalizer changed more than unused symbol declarations.")
            save_json(out / "normalized_statement.json", interpreted_statement)
            report["normalized_statement_sha256"] = sha256(out / "normalized_statement.json")
            report["removed_symbols"] = normalized["removed_symbols"]
            save_json(out / "normalization.json", {
                "policy": audit_policy, "original_statement_sha256": report["statement_sha256"],
                "normalized_statement_sha256": report["normalized_statement_sha256"],
                "removed_declarations": [symbol for symbol in statement["symbols"]
                                         if symbol["name"] in normalized["removed_symbols"]],
                "logical_clauses_unchanged": (
                    interpreted_statement["assumptions"] == statement["assumptions"]
                    and interpreted_statement["goal"] == statement["goal"]),
            })
        phase = "faithfulness"
        audit = statement_lang.audit_statement(interpreted_statement, task=task)
        audit.update(policy=audit_policy, removed_symbols=report["removed_symbols"])
        save_json(out / "faithfulness.json", audit)
        report["faithfulness_sha256"] = sha256(out / "faithfulness.json")
        report["faithfulness_reason"] = audit["reason"]
        report["faithful"] = audit["faithful"]
        # Persist the offline translation judgement before any search outcome.
        save_json(out / "report.json", report)
        if not audit["faithful"]:
            report["status"] = "FAITHFULNESS_REJECTED"
            return report
        phase = "statement_compilation"
        context, goal = statement_lang.compile_search_context(interpreted_statement, task=task)
        save_json(out / "compiled_context.json", {
            "source_statement_sha256": report["statement_sha256"],
            "normalized_statement_sha256": report.get("normalized_statement_sha256"),
            "roots": {k: repr(v) for k, v in context.items()}, "goal": repr(goal),
            "renaming": audit["renaming"],
        })
        report["compiled_context_sha256"] = sha256(out / "compiled_context.json")
        phase = "search"
        report["search_performed"] = True
        result = matching_search.search(task=task, context=context, goal=goal)
        report["search"] = {k: v for k, v in result.items() if k != "plan"}
        report["status"] = result["status"]
        if result["status"] != "FOUND":
            return report
        plan_path = out / "plan.json"
        save_json(plan_path, result["plan"])
        report["plan_sha256"] = sha256(plan_path)
        phase = "plan_check_export_lean"
        checked = lean_export.run(plan_path, run_id, verify=verify)
        if checked.get("plan_sha256") != report["plan_sha256"]:
            raise RuntimeError("Exporter input differs from the discovered plan.")
        report.update(verification_status=checked["status"], status=checked["status"],
                      lean_verified=checked.get("lean_verified", False),
                      verification_seconds=checked.get("steps", {}).get("verification_seconds"),
                      plan_nodes=checked.get("nodes"),
                      plan_run_id=run_id)
        report["end_to_end_success"] = bool(
            report["faithful"] and report["lean_verified"] and checked["status"] == "ACCEPTED")
        return report
    except (ValueError, OSError) as exc:
        report.update(status=("LINEAGE_REJECTED" if phase == "model_lineage"
                              else "STRUCTURE_REJECTED" if phase == "statement_structure"
                              else "INFRASTRUCTURE_ERROR"),
                      phase=phase, error=str(exc))
        return report
    except Exception as exc:
        report.update(status="INFRASTRUCTURE_ERROR", phase=phase, error=str(exc))
        raise
    finally:
        report.update(finished_utc=utc_now(), backend_wall_seconds=time.monotonic() - started)
        save_json(out / "report.json", report)
        print(json.dumps({"run_id": run_id, "status": report["status"],
                          "end_to_end_success": report["end_to_end_success"],
                          "report": str(out / "report.json")}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", choices=TASK_IDS)
    parser.add_argument("--audit-policy", choices=("strict_v1", "unused_symbols_v2"), default="strict_v1")
    parser.add_argument("--generation-run-id", required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    result = run(args.generation_run_id, args.run_id, task=args.task, audit_policy=args.audit_policy)
    return 0 if result["end_to_end_success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

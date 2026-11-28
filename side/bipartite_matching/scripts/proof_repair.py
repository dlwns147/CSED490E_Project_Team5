#!/usr/bin/env python3
"""Bounded compiler-feedback repair of an existing, checked model proof."""
import argparse
import hashlib
import json
from pathlib import Path

import proof_check
import proof_model
from proof_check import ROOT, sha256, safe_run_id, task_by_id

BODY_LIMIT = 1800
DIAGNOSTIC_LIMIT = 900
MAX_REPAIRS = 3


def read_json(path):
    return json.loads(Path(path).read_text())


def save_json(path, value):
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def clipped(text, limit):
    data = text.encode("utf-8")
    if len(data) <= limit:
        return text, False
    marker = "\n[truncated UTF-8 prefix]"
    return data[:max(0, limit - len(marker.encode()))].decode("utf-8", errors="ignore") + marker, True


def validate_checked(task_id, generation_id, checker_id):
    """Bind the prior body and diagnostic to this exact current task/checker."""
    for run_id in (generation_id, checker_id):
        safe_run_id(run_id)
    generation = ROOT / "runs/proofs" / generation_id
    checked = ROOT / "runs/proofs" / checker_id
    metadata = read_json(generation / "metadata.json")
    report = read_json(checked / "report.json")
    task = task_by_id(task_id)
    if metadata["task"] != task or report["task"] != task:
        raise ValueError("Previous artifacts belong to a different fixed task.")
    body = (generation / "candidate.leanproof").read_bytes()
    body_hash = hashlib.sha256(body).hexdigest()
    if metadata.get("proof_sha256") != body_hash or report.get("proof_sha256") != body_hash:
        raise ValueError("Candidate/checker proof hash mismatch.")
    if (checked / "candidate.leanproof").read_bytes() != body:
        raise ValueError("Checked candidate bytes differ from the generation.")
    fingerprints = {
        "manifest_sha256": ROOT / "proofs/tasks.json",
        "basic_source_sha256": ROOT / "lean/MatchingProofs/Basic.lean",
        "basic_olean_sha256": ROOT / "lean/.lake/build/lib/MatchingProofs/Basic.olean",
        "audit_source_sha256": ROOT / "lean/ProofAudit.lean",
        "lake_manifest_sha256": ROOT / "lean/lake-manifest.json",
        "checker_source_sha256": ROOT / "scripts/proof_check.py",
    }
    if any(report.get(key) != sha256(path) for key, path in fingerprints.items()):
        raise ValueError("Previous checker sources or trusted artifacts changed.")
    if report["status"] == "INFRASTRUCTURE_ERROR":
        raise ValueError("Infrastructure failures are not proof-repair feedback.")
    return metadata, report, body.decode("utf-8")


def feedback_text(body, report, round_number, previous_generation_failed):
    """Provide actual failing-stage output; clipping never invents Lean errors."""
    diagnostics = ""
    stage = "checker"
    for name in ("audit", "compile", "parse"):
        step = report.get("steps", {}).get(name)
        if step and step["returncode"] != 0:
            stage = name
            diagnostics = step.get("stdout", "") + step.get("stderr", "")
            break
    if not diagnostics:
        diagnostics = report.get("reason", report["status"])
    proof_excerpt, body_truncated = clipped(body, BODY_LIMIT)
    note = ("Most recent generation produced no new candidate; this is the last checked proof.\n"
            if previous_generation_failed else "")
    line_note = "Compiler wrapper line 4 is proof-body line 1.\n" if stage == "compile" else ""
    prefix = (
        f"Repair {round_number} of at most 3. Return a replacement proof for the same declaration and hint.\n"
        + note + "Last checked proof body:\n" + proof_excerpt +
        "\nVerifier status: " + report["status"] + " (stage: " + stage + ")\n" +
        line_note + "Verifier diagnostics:\n"
    )
    available = proof_model.MAX_FEEDBACK_BYTES - len(prefix.encode("utf-8"))
    if available < 64:
        raise ValueError("Insufficient room for verifier diagnostics.")
    diagnostic_limit = min(DIAGNOSTIC_LIMIT, available)
    error_excerpt, diagnostic_truncated = clipped(diagnostics, diagnostic_limit)
    text = prefix + error_excerpt
    if len(text.encode("utf-8")) > proof_model.MAX_FEEDBACK_BYTES:
        raise ValueError("Feedback exceeds its predeclared byte budget.")
    return text, {
        "diagnostic_stage": stage, "body_truncated": body_truncated,
        "diagnostic_limit_bytes": diagnostic_limit,
        "diagnostic_truncated": diagnostic_truncated,
        "full_body_sha256": hashlib.sha256(body.encode()).hexdigest(),
        "full_diagnostic_sha256": hashlib.sha256(diagnostics.encode()).hexdigest(),
        "feedback_sha256": hashlib.sha256(text.encode()).hexdigest(),
        "previous_generation_failed": previous_generation_failed,
    }


def costs(generations, checks):
    """Keep unknown usage explicit rather than inventing zero-token calls."""
    def valid(value):
        return isinstance(value, int) and not isinstance(value, bool) and value >= 0
    def count(metadata, key):
        value = (metadata.get("usage") or {}).get(key)
        return value if valid(value) else 0
    missing = sum(not valid((m.get("usage") or {}).get("eval_count"))
                  or not valid((m.get("usage") or {}).get("prompt_eval_count"))
                  for m in generations)
    return {
        "generation_attempts": len(generations),
        "known_input_tokens": sum(count(m, "prompt_eval_count") for m in generations),
        "known_output_tokens": sum(count(m, "eval_count") for m in generations),
        "generations_with_unavailable_usage": missing,
        "token_totals_complete": missing == 0,
        "generation_request_wall_seconds": sum(m.get("wall_seconds", 0) for m in generations),
        "generation_pipeline_wall_seconds": sum(m.get("total_wall_seconds", 0) for m in generations),
        "checker_wall_seconds": sum(c["wall_seconds"] for c in checks),
    }


def run_repair(task_id, mode, initial_generation, initial_check, hint_file,
               run_prefix, max_repairs=3, seed=0, timeout=1800):
    if not 1 <= max_repairs <= MAX_REPAIRS:
        raise ValueError("max-repairs must be between 1 and 3.")
    safe_run_id(run_prefix)
    for number in range(1, max_repairs + 1):
        safe_run_id(f"{run_prefix}-r{number}-check")
    initial_meta, initial_report, _ = validate_checked(task_id, initial_generation, initial_check)
    hint = proof_model.read_hint(hint_file)
    config = proof_model.model.load_config(required=True)
    lock = read_json(ROOT / "configs/model-lock.json")["model"]
    if hint is None or hint["sha256"] != initial_meta["assistance"]["hint_sha256"]:
        raise ValueError("The repair must keep the original hint unchanged.")
    initial_hint = ROOT / "runs/proofs" / initial_generation / "hint.txt"
    if initial_hint.read_bytes() != hint["bytes"]:
        raise ValueError("Initial hint snapshot differs from current hint.")
    if initial_meta["mode"] != mode or initial_meta["seed"] != seed:
        raise ValueError("Mode and seed must match the initial hinted generation.")
    if config != initial_meta["config"] or lock["digest"] != initial_meta["model"]["digest"]:
        raise ValueError("Repair model settings differ from the initial generation.")
    out = ROOT / "runs/proofs" / run_prefix
    out.mkdir(parents=True, exist_ok=False)
    ledger = {
        "schema_version": 1, "task_id": task_id, "mode": mode, "seed": seed,
        "initial_generation_run_id": initial_generation, "initial_check_run_id": initial_check,
        "max_repairs": max_repairs, "hint_sha256": hint["sha256"],
        "controller_source_sha256": sha256(Path(__file__)),
        "generator_source_sha256": sha256(Path(proof_model.__file__)),
        "feedback_limits": {"body_utf8_bytes": BODY_LIMIT,
                            "diagnostic_utf8_bytes": DIAGNOSTIC_LIMIT,
                            "total_utf8_bytes": proof_model.MAX_FEEDBACK_BYTES},
        "rounds": [], "status": "running",
    }
    generated, checked = [], []
    source_generation, source_check = initial_generation, initial_check
    previous_failed = False
    try:
        if initial_report["status"] == "ACCEPTED":
            ledger.update(status="ACCEPTED", accepted_generation_run_id=initial_generation)
        else:
            for number in range(1, max_repairs + 1):
                _, prior_check, body = validate_checked(task_id, source_generation, source_check)
                text, lineage = feedback_text(body, prior_check, number, previous_failed)
                feedback_path = out / f"feedback-r{number}.txt"
                feedback_path.write_text(text)
                generation_id, check_id = f"{run_prefix}-r{number}", f"{run_prefix}-r{number}-check"
                row = {"round": number, "generation_run_id": generation_id,
                       "feedback_source_generation_run_id": source_generation,
                       "feedback_source_check_run_id": source_check, **lineage}
                ledger["rounds"].append(row)
                save_json(out / "report.json", ledger)
                if proof_model.model.load_config(required=True) != config:
                    raise ValueError("Model configuration changed during repair.")
                if read_json(ROOT / "configs/model-lock.json")["model"]["digest"] != lock["digest"]:
                    raise ValueError("Model identity changed during repair.")
                if sha256(Path(proof_model.__file__)) != ledger["generator_source_sha256"]:
                    raise ValueError("Generator source changed during repair.")
                if sha256(Path(__file__)) != ledger["controller_source_sha256"]:
                    raise ValueError("Controller source changed during repair.")
                success = proof_model.generate(task_id, mode, seed, generation_id, timeout,
                                               hint_file=hint_file, feedback_file=feedback_path)
                metadata = read_json(ROOT / "runs/proofs" / generation_id / "metadata.json")
                generated.append(metadata)
                row.update(generation_status=metadata["status"], usage=metadata.get("usage"),
                           generation_request_wall_seconds=metadata["wall_seconds"],
                           generation_pipeline_wall_seconds=metadata["total_wall_seconds"])
                if (metadata["config"] != config or metadata["model"]["digest"] != lock["digest"]
                        or metadata["mode"] != mode or metadata["seed"] != seed
                        or metadata["task"] != initial_meta["task"]):
                    raise ValueError("Generated request differs from the frozen repair condition.")
                if metadata["assistance"]["hint_sha256"] != ledger["hint_sha256"]:
                    raise ValueError("Hint changed during repair.")
                if metadata["assistance"]["feedback_sha256"] != row["feedback_sha256"]:
                    raise ValueError("Generated request feedback differs from lineage.")
                if success:
                    candidate = ROOT / "runs/proofs" / generation_id / "candidate.leanproof"
                    try:
                        result = proof_check.check(task_id, candidate, check_id)
                    except Exception:
                        failed_report = ROOT / "runs/proofs" / check_id / "report.json"
                        if failed_report.is_file():
                            failed = read_json(failed_report)
                            checked.append(failed)
                            row.update(check_run_id=check_id, checker_status=failed["status"],
                                       checker_wall_seconds=failed["wall_seconds"])
                        raise
                    checked.append(result)
                    row.update(check_run_id=check_id, checker_status=result["status"],
                               checker_wall_seconds=result["wall_seconds"])
                    source_generation, source_check = generation_id, check_id
                    previous_failed = False
                    if result["status"] == "ACCEPTED":
                        ledger.update(status="ACCEPTED", accepted_generation_run_id=generation_id)
                        break
                else:
                    row.update(check_run_id=None, checker_status="NOT_RUN_NO_CANDIDATE",
                               checker_wall_seconds=0.0)
                    previous_failed = True
                ledger["incremental_cost"] = costs(generated, checked)
                ledger["cumulative_cost"] = costs([initial_meta, *generated], [initial_report, *checked])
                save_json(out / "report.json", ledger)
            if ledger["status"] == "running":
                ledger["status"] = "REPAIR_BUDGET_EXHAUSTED"
        return ledger
    except Exception as exc:
        ledger.update(status="INFRASTRUCTURE_ERROR", error=str(exc))
        raise
    finally:
        ledger["incremental_cost"] = costs(generated, checked)
        ledger["cumulative_cost"] = costs([initial_meta, *generated], [initial_report, *checked])
        ledger["last_checked_generation_run_id"] = source_generation
        ledger["last_check_run_id"] = source_check
        save_json(out / "report.json", ledger)
        print(json.dumps({"repair_run": run_prefix, "status": ledger["status"],
                          "rounds": len(ledger["rounds"]),
                          "incremental_cost": ledger["incremental_cost"],
                          "cumulative_cost": ledger["cumulative_cost"]}), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--task", required=True)
    p.add_argument("--mode", choices=["cheap", "think"], required=True)
    p.add_argument("--initial-generation", required=True)
    p.add_argument("--initial-check", required=True)
    p.add_argument("--hint-file", type=Path, required=True)
    p.add_argument("--run-prefix", required=True)
    p.add_argument("--max-repairs", type=int, default=3)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--timeout", type=float, default=1800)
    a = p.parse_args()
    result = run_repair(a.task, a.mode, a.initial_generation, a.initial_check,
                        a.hint_file, a.run_prefix, a.max_repairs, a.seed, a.timeout)
    return 0 if result["status"] == "ACCEPTED" else 1


if __name__ == "__main__":
    raise SystemExit(main())

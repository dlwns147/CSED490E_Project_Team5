#!/usr/bin/env python3
"""Export a checked symbolic plan to Lean; optionally run the existing kernel gate."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import time

from lean_env import ROOT
from proof_plan import PlanError, Term, load_plan, task_context
from plan_check import validate_plan
import proof_check

# Deliberate adapter pins: only these exact binders and hypothesis types are supported.
DECLARATION = (
    "theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] "
    "{E M : Finset (L × R)} {CL : Finset L} {CR : Finset R} "
    "(hM : MatchingProofs.IsMatching E M) (hC : MatchingProofs.IsCover E CL CR) : "
    "M.card ≤ CL.card + CR.card"
)
PROJECTION_DECLARATION = (
    "theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] "
    "{E M : Finset (L × R)} (hM : MatchingProofs.IsMatching E M) : "
    "(M.image Prod.fst).card = M.card ∧ (M.image Prod.snd).card = M.card"
)
DECLARATIONS = {"weak_duality": DECLARATION,
                "matching_projections": PROJECTION_DECLARATION,
                "submatching_projections": "theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] {E M N : Finset (L × R)} (hM : MatchingProofs.IsMatching E M) (hNM : N ⊆ M) : (N.image Prod.fst).card = N.card ∧ (N.image Prod.snd).card = N.card",
                "submatching_cover_bound": "theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] {E N M : Finset (L × R)} {CL : Finset L} {CR : Finset R} (hN : MatchingProofs.IsMatching E N) (hMN : M ⊆ N) (hC : MatchingProofs.IsCover E CL CR) : M.card ≤ CL.card + CR.card",
                "expanded_left_cover_bound": "theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] {E M : Finset (L × R)} {CL DL : Finset L} {CR : Finset R} (hM : MatchingProofs.IsMatching E M) (hC : MatchingProofs.IsCover E CL CR) (hL : CL ⊆ DL) : M.card ≤ DL.card + CR.card"}


class Renderer:
    def __init__(self):
        self.aliases = {}

    def term(self, t):
        if t in self.aliases:
            return self.aliases[t]
        if t.op == "symbol":
            return t.args[0]  # Only the fixed ROOTS can construct symbols.
        if t.op == "filter":
            s, side, target, positive = t.args
            membership = "∈" if positive else "∉"
            projection = "1" if side == "left" else "2"
            return f"({self.term(s)}.filter (fun e => e.{projection} {membership} {self.term(target)}))"
        if t.op == "image":
            side, s = t.args
            return f"({self.term(s)}.image {self.projection(side)})"
        if t.op == "card":
            return f"({self.term(t.args[0])}).card"
        if t.op == "add":
            return f"({self.term(t.args[0])} + {self.term(t.args[1])})"
        raise PlanError("Unsupported term in exporter.")

    @staticmethod
    def projection(side):
        return "Prod.fst" if side == "left" else "Prod.snd"

    def fact(self, f):
        if f.kind == "and":
            return f"({self.fact(f.args[0])}) ∧ ({self.fact(f.args[1])})"
        if f.kind == "matching":
            return "MatchingProofs.IsMatching " + " ".join(self.term(t) for t in f.args)
        if f.kind == "cover":
            return "MatchingProofs.IsCover " + " ".join(self.term(t) for t in f.args)
        if f.kind == "injective":
            side, s = f.args
            return f"Set.InjOn {self.projection(side)} (↑{self.term(s)} : Set (L × R))"
        if f.kind in ("subset", "le", "eq"):
            symbol = {"subset": "⊆", "le": "≤", "eq": "="}[f.kind]
            return f"{self.term(f.args[0])} {symbol} {self.term(f.args[1])}"
        raise PlanError("Unsupported conclusion in exporter.")


def export_lean(plan):
    checked = validate_plan(plan)
    names = {name: name for name in task_context(checked.plan.task)}
    render = Renderer()
    lines = ["by"]
    for i, node in enumerate(checked.plan.nodes):
        name = f"p{i}"
        p = node.fields
        value = checked.values[node.id]
        ref = lambda key: names[p[key]]
        val = lambda key: checked.values[p[key]]
        if node.rule == "filter":
            lines.append(f"  let {name} := {render.term(value)}")
            render.aliases[value] = name
            names[node.id] = name
            continue
        lines.append(f"  have {name} : {render.fact(value)} := by")
        rule = node.rule
        if rule == "matching_subset":
            body = [f"exact {ref('matching')}.1"]
        elif rule == "matching_injective":
            path = "2.1" if p["side"] == "left" else "2.2"
            body = [f"exact {ref('matching')}.{path}"]
        elif rule == "image_card":
            body = [f"exact Finset.card_image_of_injOn {ref('injective')}"]
        elif rule == "and_intro":
            body = [f"exact And.intro {ref('left')} {ref('right')}"]
        elif rule == "filter_subset":
            body = ["intro e he", "exact (Finset.mem_filter.mp he).1"]
        elif rule == "subset_trans":
            body = ["intro e he", f"exact {ref('second')} ({ref('first')} he)"]
        elif rule == "restrict_injective":
            body = ["intro e he f hf hef",
                    f"exact {ref('injective')} ({ref('subset')} he) ({ref('subset')} hf) hef"]
        elif rule == "filter_image":
            body = ["intro v hv",
                    "rcases Finset.mem_image.mp hv with ⟨e, he, rfl⟩",
                    "exact (Finset.mem_filter.mp he).2"]
        elif rule == "cover_image":
            body = ["intro v hv", "rcases Finset.mem_image.mp hv with ⟨e, he, rfl⟩",
                    "have hn := (Finset.mem_filter.mp he).2",
                    f"rcases {ref('cover')} e ({ref('subset')} he) with hl | hr"]
            if val("set").args[1] == "left":
                body += ["· exact False.elim (hn hl)", "· exact hr"]
            else:
                body += ["· exact hl", "· exact False.elim (hn hr)"]
        elif rule == "card_bound":
            body = [f"rw [← Finset.card_image_of_injOn {ref('injective')}]",
                    f"exact Finset.card_le_card {ref('image_subset')}"]
        elif rule == "partition_card":
            source, side, target, _ = val("positive").args
            projection = "1" if side == "left" else "2"
            body = ["exact (Finset.filter_card_add_filter_neg_card_eq_card",
                    f"  (s := {render.term(source)}) "
                    f"(fun e : L × R => e.{projection} ∈ {render.term(target)})).symm"]
        elif rule == "add_bounds":
            body = [f"exact Nat.add_le_add {ref('left')} {ref('right')}"]
        elif rule == "rewrite_card":
            x, y = val("equality").args
            _, z = val("bound").args
            body = ["calc",
                    f"  {render.term(x)} = {render.term(y)} := {ref('equality')}",
                    f"  _ ≤ {render.term(z)} := {ref('bound')}"]
        elif rule == "commute_bound":
            lhs, rhs = val("bound").args
            body = ["calc", f"  {render.term(lhs)} ≤ {render.term(rhs)} := {ref('bound')}",
                    f"  _ = {render.term(value.args[1])} := Nat.add_comm _ _"]
        else:
            raise PlanError("Validated rule has no exporter: " + rule)
        lines.extend("    " + line for line in body)
        names[node.id] = name
    lines.append("  exact " + names[checked.plan.result])
    return "\n".join(lines) + "\n"


def run(plan_path, run_id, verify=False):
    proof_check.safe_run_id(run_id)
    # Check the complete supported adapter registry before creating artifacts.
    # A target change requires an explicit exporter review, not a plan rejection.
    for task_id, declaration in DECLARATIONS.items():
        if proof_check.task_by_id(task_id)["declaration"] != declaration:
            raise PlanError("Frozen declaration changed; review and version the plan adapter.")
    check_id = run_id + "-check"
    proof_check.safe_run_id(check_id)
    if verify and (ROOT / "runs/proofs" / check_id).exists():
        raise FileExistsError("Verification run already exists: " + check_id)
    out = ROOT / "runs/plans" / run_id
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    report = {
        "schema_version": 1, "run_id": run_id, "task": None,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "running", "condition": "supplied_structured_plan",
        "plan_authorship": "not_inferred_from_input",
        "model_calls": 0, "input_tokens": 0, "output_tokens": 0,
        "search_performed": False, "lean_verified": False, "steps": {},
    }
    phase = "input"
    try:
        # Preserve the bounded input byte-for-byte before validation.
        data = proof_check.read_regular_bounded(plan_path, 65536)
        phase = "provenance"
        snapshot = out / "plan.json"
        snapshot.write_bytes(data)
        report["plan_sha256"] = hashlib.sha256(data).hexdigest()
        files = ["scripts/proof_plan.py", "scripts/plan_check.py", "scripts/lean_export.py",
                 "scripts/proof_check.py", "proofs/tasks.json", "lean/MatchingProofs/Basic.lean",
                 "lean/ProofAudit.lean", "lean/lake-manifest.json"]
        report["source_sha256"] = {f: proof_check.sha256(ROOT / f) for f in files}
        report["source_commit"] = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
            text=True, check=True).stdout.strip()
        report["tracked_changes"] = subprocess.run(
            ["git", "diff", "--name-only", "HEAD", "--", *files], cwd=ROOT,
            capture_output=True, text=True, check=True).stdout.splitlines()
        report["source_git_status"] = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all", "--", *files],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        phase = "plan_validation"
        before = time.monotonic()
        plan = load_plan(snapshot)
        task = proof_check.task_by_id(plan.task)
        if task["declaration"] != DECLARATIONS[plan.task]:
            raise PlanError("Frozen declaration changed; review and version the plan adapter.")
        report["task"] = plan.task
        checked = validate_plan(plan)
        report["steps"]["plan_validation_seconds"] = time.monotonic() - before
        report["nodes"] = len(checked.plan.nodes)
        before = time.monotonic()
        phase = "export"
        body = export_lean(plan)
        report["steps"]["export_seconds"] = time.monotonic() - before
        candidate = out / "candidate.leanproof"
        candidate.write_text(body, encoding="utf-8")
        report["candidate_sha256"] = proof_check.sha256(candidate)
        report["status"] = "EXPORTED"
        if verify:
            phase = "verification"
            report["verification_run_id"] = check_id
            verification = proof_check.check(plan.task, candidate, check_id)
            report["verification_status"] = verification["status"]
            report["steps"]["verification_seconds"] = verification["wall_seconds"]
            report["lean_verified"] = verification["status"] == "ACCEPTED"
            report["status"] = verification["status"]
        return report
    except Exception as exc:
        if phase == "input" and isinstance(exc, (ValueError, OSError)):
            report.update(status="INPUT_REJECTED", error=str(exc))
            return report
        if phase == "plan_validation" and isinstance(exc, PlanError):
            report.update(status="PLAN_REJECTED", error=str(exc))
            return report
        report.update(status="INFRASTRUCTURE_ERROR", phase=phase, error=str(exc))
        raise
    finally:
        report["wall_seconds"] = time.monotonic() - started
        (out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "report": str(out / "report.json")}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--check", action="store_true",
                        help="Run the existing isolated Lean and kernel-audit gate.")
    args = parser.parse_args()
    try:
        result = run(args.plan, args.run_id, args.check)
        return 0 if result["status"] in ("EXPORTED", "ACCEPTED") else 1
    except (PlanError, OSError) as exc:
        parser.exit(2, str(exc) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())

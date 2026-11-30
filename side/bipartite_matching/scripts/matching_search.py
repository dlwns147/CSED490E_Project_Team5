#!/usr/bin/env python3
"""Bounded deterministic forward chaining in the existing matching-plan rule language.

This searches declared finite task vocabularies, not arbitrary mathematics:
weak duality uses four membership filters and atomic cardinality-bound addition;
matching projections use injectivity, image cardinality, and conjunction.
FOUND means a Python-valid plan was found. Lean verification is separate.
"""
import argparse
from datetime import datetime, timezone
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import subprocess
import time

from proof_plan import (ROOTS, GOAL, MAX_NODES, Term, Fact, Node, Plan,
                        PlanError, check_expression_size, to_dict, task_context, task_goal, SUPPORTED_TASKS)
from plan_check import RULES, derive, validate_plan
import lean_export
from proof_check import ROOT, safe_run_id, sha256

# Keep the original weak-duality search vocabulary and iteration order fixed.
# Projection search enumerates reusable inference rules, not a stored proof.
SEARCH_RULES = {
    "weak_duality": tuple(rule for rule in RULES if rule not in ("image_card", "and_intro")),
    "matching_projections": ("matching_injective", "image_card", "and_intro"),
    "submatching_projections": ("matching_injective", "restrict_injective", "image_card", "and_intro"),
    "submatching_cover_bound": tuple(rule for rule in RULES if rule not in ("image_card", "and_intro")),
    "expanded_left_cover_bound": tuple(rule for rule in RULES if rule not in ("image_card", "and_intro")),
}


def _pools(values):
    facts = {}
    filters = []
    for name, value in values.items():
        if isinstance(value, Fact):
            facts.setdefault(value.kind, []).append(name)
        elif isinstance(value, Term) and value.op == "filter":
            filters.append(name)
    return facts, filters


def _bindings(rule, values, side_order):
    """Enumerate typed candidate bindings; derive checks the actual rule contract."""
    facts, filters = _pools(values)
    kind = lambda name: facts.get(name, [])
    if rule == "filter":
        for side in side_order:
            for positive in (True, False):
                yield {"source": "M", "side": side,
                       "target": "CL" if side == "left" else "CR",
                       "positive": positive}
        return
    if rule == "matching_subset":
        choices = {"matching": kind("matching")}
    elif rule == "matching_injective":
        choices = {"matching": kind("matching"), "side": side_order}
    elif rule in ("filter_subset", "filter_image"):
        choices = {"set": filters}
    elif rule == "subset_trans":
        choices = {"first": kind("subset"), "second": kind("subset")}
    elif rule == "restrict_injective":
        choices = {"injective": kind("injective"), "subset": kind("subset")}
    elif rule == "cover_image":
        choices = {"set": filters, "cover": kind("cover"), "subset": kind("subset")}
    elif rule == "card_bound":
        choices = {"injective": kind("injective"), "image_subset": kind("subset")}
    elif rule == "partition_card":
        choices = {"positive": filters, "negative": filters}
    elif rule == "add_bounds":
        atomic = [name for name in kind("le")
                  if all(isinstance(t, Term) and t.op == "card"
                         for t in values[name].args)]
        choices = {"left": atomic, "right": atomic}
    elif rule == "rewrite_card":
        choices = {"equality": kind("eq"), "bound": kind("le")}
    elif rule == "commute_bound":
        choices = {"bound": [name for name in kind("le")
                             if values[name].args[1].op == "add"]}
    elif rule == "image_card":
        choices = {"injective": kind("injective")}
    elif rule == "and_intro":
        # Restrict this finite search vocabulary to pairs of atomic equalities;
        # the checker itself implements ordinary conjunction introduction.
        atomic = [name for name in kind("eq")
                  if all(isinstance(t, Term) and t.op == "card"
                         for t in values[name].args)]
        choices = {"left": atomic, "right": atomic}
    else:
        raise RuntimeError("Search has no binding generator for rule: " + rule)
    keys = tuple(choices)
    for row in product(*(choices[key] for key in keys)):
        yield dict(zip(keys, row))


def _extract(nodes, final_id, task="weak_duality"):
    """Keep only the discovered goal's ancestors, preserving discovery order."""
    by_id = {node.id: node for node in nodes}
    roots = task_context(task)
    needed = set()

    def visit(name):
        if name in roots or name in needed:
            return
        node = by_id[name]
        needed.add(name)
        for key, typ in RULES[node.rule].items():
            if typ == "ref":
                visit(node.fields[key])

    visit(final_id)
    plan = Plan(tuple(node for node in nodes if node.id in needed), final_id, task=task)
    validate_plan(plan)
    return to_dict(plan)


def _validate_arguments(side_order, max_attempts, max_facts, max_rounds, timeout, disabled_rules):
    if not isinstance(side_order, (tuple, list)) or tuple(side_order) not in (
            ("left", "right"), ("right", "left")):
        raise ValueError("side_order must contain left and right exactly once.")
    for name, value in (("max_attempts", max_attempts), ("max_facts", max_facts),
                        ("max_rounds", max_rounds)):
        if type(value) is not int or value <= 0:
            raise ValueError(name + " must be a positive integer.")
    if max_facts > MAX_NODES:
        raise ValueError("max_facts may not exceed the 128-node plan bound.")
    if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not math.isfinite(timeout) or timeout <= 0:
        raise ValueError("timeout must be a positive finite number of seconds.")
    if isinstance(disabled_rules, str):
        raise ValueError("disabled_rules must be a collection of rule names.")
    if any(rule not in RULES for rule in disabled_rules):
        raise ValueError("Unknown disabled rule.")


def search(side_order=("left", "right"), max_attempts=5000, max_facts=128,
           max_rounds=20, timeout=10, disabled_rules=(), context=None, goal=None,
           task="weak_duality"):
    """Search a supplied normalized statement context, or the CPU-only default.

    Supplied contexts must use the frozen backend's exact roots and goal; no
    additional premise or different theorem can enter the fixed Lean exporter.
    The statement frontend constructs these roots from audited model data.
    max_facts caps newly admitted conclusions, including set definitions and
    excluding the fixed task roots. This function returns a candidate derivation;
    only a successful final Lean audit verifies the formal proof.
    """
    _validate_arguments(side_order, max_attempts, max_facts, max_rounds, timeout, disabled_rules)
    roots, frozen_goal = task_context(task), task_goal(task)
    if (context is None) != (goal is None):
        raise ValueError("Provide both context and goal, or neither.")
    if context is not None:
        if not isinstance(context, dict) or context != roots:
            raise ValueError("Context is incompatible with the frozen " + task + " backend.")
        if not isinstance(goal, Fact) or goal != frozen_goal:
            raise ValueError("Goal is incompatible with the frozen " + task + " backend.")
    target = frozen_goal if goal is None else goal
    started = time.monotonic()
    disabled = set(disabled_rules)
    values = dict(roots if context is None else context)
    known = set(values.values())
    nodes, attempted = [], set()
    metrics = {"attempts": 0, "accepted_facts": 0, "rejected_bindings": 0,
               "duplicate_conclusions": 0, "rounds": 0}

    def finish(status, reason, plan=None):
        return {"status": status, "reason": reason, "plan": plan,
                "lean_verified": False, "model_calls": 0,
                "input_tokens": 0, "output_tokens": 0,
                **metrics, "wall_seconds": time.monotonic() - started,
                "plan_nodes": len(plan["nodes"]) if plan is not None else 0}

    for round_no in range(1, max_rounds + 1):
        metrics["rounds"] = round_no
        snapshot = dict(values)
        changed = False
        for rule in SEARCH_RULES[task]:
            if rule in disabled:
                continue
            for params in _bindings(rule, snapshot, tuple(side_order)):
                if time.monotonic() - started >= timeout:
                    return finish("BUDGET_EXHAUSTED", "wall_time")
                binding = (rule, tuple(sorted(params.items())))
                if binding in attempted:
                    continue
                if metrics["attempts"] >= max_attempts:
                    return finish("BUDGET_EXHAUSTED", "attempts")
                if len(nodes) >= max_facts:
                    return finish("BUDGET_EXHAUSTED", "facts")
                attempted.add(binding)
                metrics["attempts"] += 1
                args = {key: snapshot[value] if RULES[rule][key] == "ref" else value
                        for key, value in params.items()}
                try:
                    value = derive(rule, args)
                    check_expression_size(value)
                except PlanError:
                    metrics["rejected_bindings"] += 1
                    continue
                if value in known:
                    metrics["duplicate_conclusions"] += 1
                    continue
                name = "n" + str(len(nodes))
                node = Node(name, rule, tuple(sorted(params.items())))
                nodes.append(node)
                values[name] = value
                known.add(value)
                metrics["accepted_facts"] = len(nodes)
                changed = True
                if value == target:
                    plan = _extract(nodes, name, task=task)
                    return finish("FOUND", "exact_goal_derived", plan)
        if not changed:
            return finish("SATURATED", "no_new_conclusions")
    return finish("BUDGET_EXHAUSTED", "rounds")


def run(run_id, verify=False, **options):
    safe_run_id(run_id)
    safe_run_id(run_id + "-check")
    for path in (ROOT / "runs/search" / run_id, ROOT / "runs/plans" / run_id,
                 ROOT / "runs/proofs" / (run_id + "-check")):
        if path.exists():
            raise FileExistsError("Run artifact already exists: " + str(path))
    out = ROOT / "runs/search" / run_id
    out.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    report = {"schema_version": 1, "run_id": run_id, "task": options.get("task", "weak_duality"),
              "created_utc": datetime.now(timezone.utc).isoformat(),
              "condition": "deterministic_bounded_forward_search",
              "status": "running", "lean_verified": False,
              "model_calls": 0, "input_tokens": 0, "output_tokens": 0,
              "search_space": ("Four filters on M; atomic-cardinality add_bounds; original 13 rules."
                               if options.get("task", "weak_duality") in (
                                   "weak_duality", "submatching_cover_bound", "expanded_left_cover_bound") else
                               "Endpoint injectivity, restriction, image cardinality, and atomic equality conjunctions."
                               if options.get("task") == "submatching_projections" else
                               "Endpoint injectivity, image cardinality, and atomic equality conjunctions."),
              "accepted_facts_scope": "New conclusions including set definitions, excluding fixed roots.",
              "budgets_and_options": {"side_order": ["left", "right"], "max_attempts": 5000,
                                     "max_facts": 128, "max_rounds": 20, "timeout": 10,
                                     "disabled_rules": [], **options}}
    try:
        files = ("scripts/matching_search.py", "scripts/proof_plan.py", "scripts/plan_check.py",
                 "scripts/lean_export.py", "scripts/proof_check.py", "scripts/lean_env.py",
                 "proofs/tasks.json", "lean/MatchingProofs/Basic.lean",
                 "lean/ProofAudit.lean", "lean/lake-manifest.json")
        report["source_sha256"] = {name: sha256(ROOT / name) for name in files}
        report["source_commit"] = subprocess.run(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
            text=True, check=True).stdout.strip()
        report["source_git_status"] = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=all", "--", *files],
            cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        result = search(**options)
        report["search"] = {key: val for key, val in result.items() if key != "plan"}
        report["status"] = result["status"]
        if result["status"] == "FOUND":
            plan_path = out / "plan.json"
            plan_path.write_text(json.dumps(result["plan"], indent=2) + "\n", encoding="utf-8")
            report["plan_sha256"] = sha256(plan_path)
            if verify:
                report["plan_run_id"] = run_id
                checked = lean_export.run(plan_path, run_id, verify=True)
                if checked.get("plan_sha256") != report["plan_sha256"]:
                    raise RuntimeError("Exporter plan differs from search output.")
                report["verification_status"] = checked["status"]
                report["lean_verified"] = checked.get("lean_verified", False)
                report["status"] = checked["status"]
        return report
    except Exception as exc:
        report.update(status="INFRASTRUCTURE_ERROR", error=str(exc))
        raise
    finally:
        report["wall_seconds"] = time.monotonic() - started
        (out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": report["status"], "report": str(out / "report.json")}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--task", choices=SUPPORTED_TASKS, default="weak_duality")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--side-order", nargs=2, choices=("left", "right"), default=("left", "right"))
    parser.add_argument("--max-attempts", type=int, default=5000)
    parser.add_argument("--max-facts", type=int, default=128)
    parser.add_argument("--max-rounds", type=int, default=20)
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--disabled-rule", action="append", choices=tuple(RULES), default=[])
    args = parser.parse_args()
    options = dict(side_order=tuple(args.side_order), max_attempts=args.max_attempts,
                   max_facts=args.max_facts, max_rounds=args.max_rounds,
                   timeout=args.timeout, disabled_rules=tuple(args.disabled_rule))
    try:
        _validate_arguments(**options)
        result = run(args.run_id, verify=args.check, task=args.task, **options)
        return 0 if result["status"] == ("ACCEPTED" if args.check else "FOUND") else 1
    except (ValueError, OSError) as exc:
        parser.exit(2, str(exc) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())

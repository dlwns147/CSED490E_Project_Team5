#!/usr/bin/env python3
"""CPU-only controls for bounded proof search; no model or Lean process is invoked."""
import builtins
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import matching_search
from proof_plan import parse_plan
from plan_check import validate_plan


class MatchingSearchTests(unittest.TestCase):
    def test_finds_python_valid_exact_goal_within_default_budgets(self):
        result = matching_search.search()
        self.assertEqual(result["status"], "FOUND")
        self.assertFalse(result["lean_verified"])
        self.assertLessEqual(result["attempts"], 5000)
        self.assertLessEqual(result["accepted_facts"], 128)
        self.assertLessEqual(result["rounds"], 20)
        validate_plan(parse_plan(result["plan"]))
        self.assertLessEqual(result["plan_nodes"], result["accepted_facts"])

    def test_reverse_side_order_also_finds_a_valid_plan(self):
        result = matching_search.search(side_order=("right", "left"))
        self.assertEqual(result["status"], "FOUND")
        validate_plan(parse_plan(result["plan"]))

    def test_disabled_cover_rule_saturates_without_claiming_a_proof(self):
        result = matching_search.search(disabled_rules=("cover_image",))
        self.assertEqual(result["status"], "SATURATED")
        self.assertIsNone(result["plan"])
        self.assertFalse(result["lean_verified"])

    def test_search_does_not_read_any_files_or_reference_plans(self):
        with patch.object(builtins, "open", side_effect=AssertionError("Unexpected file read")), \
             patch.object(Path, "open", side_effect=AssertionError("Unexpected path read")):
            result = matching_search.search()
        self.assertEqual(result["status"], "FOUND")

    def test_attempt_budget_stops_before_extra_binding(self):
        result = matching_search.search(max_attempts=1)
        self.assertEqual(result["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(result["reason"], "attempts")
        self.assertEqual(result["attempts"], 1)
        self.assertIsNone(result["plan"])

    def test_fact_budget_is_enforced(self):
        result = matching_search.search(max_facts=1)
        self.assertEqual(result["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(result["reason"], "facts")
        self.assertEqual(result["accepted_facts"], 1)

    def test_round_budget_is_enforced(self):
        result = matching_search.search(max_rounds=1)
        self.assertEqual(result["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(result["reason"], "rounds")
        self.assertEqual(result["rounds"], 1)

    def test_wall_budget_is_enforced(self):
        with patch.object(matching_search.time, "monotonic", side_effect=(0, 2, 2)):
            result = matching_search.search(timeout=1)
        self.assertEqual(result["status"], "BUDGET_EXHAUSTED")
        self.assertEqual(result["reason"], "wall_time")
        self.assertEqual(result["attempts"], 0)

    def test_deterministic_plan_hash_and_counts(self):
        a, b = matching_search.search(), matching_search.search()
        def digest(result):
            return hashlib.sha256(json.dumps(result["plan"], sort_keys=True).encode()).hexdigest()
        self.assertEqual(digest(a), digest(b))
        for key in ("status", "attempts", "accepted_facts", "rejected_bindings",
                    "duplicate_conclusions", "rounds"):
            self.assertEqual(a[key], b[key], key)

    def test_only_ancestors_are_exported(self):
        result = matching_search.search()
        nodes = result["plan"]["nodes"]
        needed = {result["plan"]["result"]}
        for node in reversed(nodes):
            self.assertIn(node["id"], needed)
            for key, typ in matching_search.RULES[node["rule"]].items():
                if typ == "ref":
                    needed.add(node[key])

    def test_invalid_budgets_and_options_are_rejected(self):
        cases = [{"max_attempts": 0}, {"max_attempts": True}, {"max_attempts": 1.5},
                 {"max_facts": 0}, {"max_facts": 129}, {"max_rounds": -1},
                 {"timeout": 0}, {"timeout": float("inf")}, {"timeout": float("nan")},
                 {"timeout": True}, {"side_order": ("left", "left")},
                 {"side_order": ("left",)}, {"disabled_rules": ("unknown",)},
                 {"disabled_rules": "cover_image"}]
        for options in cases:
            with self.subTest(options=options), self.assertRaises(ValueError):
                matching_search.search(**options)

    def test_all_rule_names_have_a_binding_generator(self):
        for rule in matching_search.RULES:
            with self.subTest(rule=rule):
                list(matching_search._bindings(rule, matching_search.ROOTS, ("left", "right")))


if __name__ == "__main__":
    unittest.main()

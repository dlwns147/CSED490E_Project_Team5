"""Task-specific input checks and generic endpoint-cardinality inference controls."""
import builtins
import copy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import lean_export
import matching_search
from plan_check import derive, validate_plan
from proof_check import task_by_id
from proof_plan import (Fact, PlanError, Term, card, image, parse_plan,
                        task_context, task_goal, to_dict)


class ProjectionBackendTests(unittest.TestCase):
    def plan(self):
        return matching_search.search(task="matching_projections")["plan"]

    def test_exact_five_node_projection_derivation(self):
        result = matching_search.search(task="matching_projections")
        self.assertEqual(result["status"], "FOUND")
        self.assertEqual(result["plan_nodes"], 5)
        self.assertEqual(result["attempts"], 6)
        self.assertEqual(result["rounds"], 3)
        checked = validate_plan(parse_plan(result["plan"]))
        self.assertEqual(checked.values[checked.plan.result], task_goal("matching_projections"))
        self.assertEqual(checked.plan.task, "matching_projections")
        self.assertFalse(result["lean_verified"])

    def test_reverse_enumeration_finds_same_exact_target(self):
        result = matching_search.search(task="matching_projections", side_order=("right", "left"))
        self.assertEqual(result["status"], "FOUND")
        validate_plan(parse_plan(result["plan"]))

    def test_task_context_is_fresh_and_has_no_cover_premise(self):
        a = task_context("matching_projections")
        b = task_context("matching_projections")
        self.assertIsNot(a, b)
        self.assertEqual(set(a), {"E", "M", "hM"})
        self.assertEqual(a, b)
        a.pop("hM")
        self.assertIn("hM", b)

    def test_supplied_context_is_used_and_missing_assumption_rejected(self):
        context = task_context("matching_projections")
        goal = task_goal("matching_projections")
        self.assertEqual(matching_search.search(task="matching_projections",
                         context=context, goal=goal)["status"], "FOUND")
        context.pop("hM")
        with self.assertRaises(ValueError):
            matching_search.search(task="matching_projections", context=context, goal=goal)

    def test_wrong_goal_or_extra_assumption_rejected(self):
        context = task_context("matching_projections")
        wrong = Fact("eq", (card(image("left", context["E"])), card(context["M"])))
        with self.assertRaises(ValueError):
            matching_search.search(task="matching_projections", context=context, goal=wrong)
        context["extra"] = task_goal("matching_projections")
        with self.assertRaises(ValueError):
            matching_search.search(task="matching_projections", context=context,
                                   goal=task_goal("matching_projections"))

    def test_image_card_is_generic_but_requires_injectivity(self):
        subset = Term("symbol", "edges", ("S",))
        for side in ("left", "right"):
            output = derive("image_card", {"injective": Fact("injective", (side, subset))})
            self.assertEqual(output, Fact("eq", (card(image(side, subset)), card(subset))))
        with self.assertRaises(PlanError):
            derive("image_card", {"injective": Fact("matching", (subset, subset))})
        with self.assertRaises(PlanError):
            derive("image_card", {"injective": Fact("injective", ("unknown", subset))})

    def test_conjunction_needs_proved_facts(self):
        context = task_context("matching_projections")
        with self.assertRaises(PlanError):
            derive("and_intro", {"left": context["E"], "right": context["M"]})

    def test_missing_right_projection_cannot_prove_both(self):
        raw = self.plan()
        raw["nodes"][-1]["right"] = raw["nodes"][-1]["left"]
        with self.assertRaisesRegex(PlanError, "Final fact"):
            validate_plan(parse_plan(raw))

    def test_wrong_injectivity_premise_cannot_prove_image_equality(self):
        raw = self.plan()
        next(n for n in raw["nodes"] if n["rule"] == "image_card")["injective"] = "hM"
        with self.assertRaisesRegex(PlanError, "injective fact"):
            validate_plan(parse_plan(raw))

    def test_unknown_or_swapped_task_is_rejected(self):
        raw = self.plan()
        raw["task"] = "arbitrary_task"
        with self.assertRaises(PlanError):
            parse_plan(raw)
        raw["task"] = "weak_duality"
        with self.assertRaisesRegex(PlanError, "Final fact"):
            validate_plan(parse_plan(raw))

    def test_disabled_required_rule_saturates(self):
        for rule in ("matching_injective", "image_card", "and_intro"):
            with self.subTest(rule=rule):
                result = matching_search.search(task="matching_projections", disabled_rules=(rule,))
                self.assertEqual(result["status"], "SATURATED")
                self.assertIsNone(result["plan"])
                self.assertFalse(result["lean_verified"])

    def test_search_reads_no_reference_or_plan_file(self):
        with patch.object(builtins, "open", side_effect=AssertionError("Unexpected read")), \
             patch.object(Path, "open", side_effect=AssertionError("Unexpected read")):
            result = matching_search.search(task="matching_projections")
        self.assertEqual(result["status"], "FOUND")

    def test_frozen_lean_declarations_match_existing_tasks(self):
        for task, declaration in lean_export.DECLARATIONS.items():
            self.assertEqual(task_by_id(task)["declaration"], declaration)

    def test_export_is_rulewise_without_reference_name(self):
        body = lean_export.export_lean(parse_plan(self.plan()))
        self.assertEqual(body.count("Finset.card_image_of_injOn"), 2)
        self.assertIn("And.intro", body)
        self.assertNotIn("Reference", body)
        self.assertNotIn("matching_projections", body)

    def test_original_weak_search_counts_and_plan_unchanged(self):
        result = matching_search.search()
        self.assertEqual((result["attempts"], result["accepted_facts"],
                          result["rejected_bindings"], result["duplicate_conclusions"],
                          result["rounds"], result["plan_nodes"]),
                         (550, 52, 496, 2, 7, 17))
        self.assertEqual(result["plan"]["task"], "weak_duality")
        validate_plan(parse_plan(result["plan"]))


if __name__ == "__main__":
    unittest.main()

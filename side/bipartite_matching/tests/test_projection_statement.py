"""V2 statement guards and offline faithfulness controls; no model or Lean."""
import builtins
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_lang as lang
from proof_plan import Term, Fact, card, image

REFERENCE = json.loads((ROOT / "statements/matching_projections.reference.json").read_text())
WEAK = json.loads((ROOT / "statements/weak_duality.reference.json").read_text())


def example():
    return deepcopy(REFERENCE)


def alpha_variant():
    raw = example()
    names = {"E": "Graph", "M": "Chosen"}
    for symbol in raw["symbols"]:
        symbol["name"] = names[symbol["name"]]
    raw["symbols"].reverse()
    assumption = raw["assumptions"][0]
    assumption["edges"], assumption["matching"] = names["E"], names["M"]
    for goal in raw["goal"]["all"]:
        goal["left"][0]["set"] = names["M"]
        goal["right"] = [names["M"]]
        goal["left"], goal["right"] = goal["right"], goal["left"]
    raw["goal"]["all"].reverse()
    return raw


class ProjectionStatementTests(unittest.TestCase):
    def test_reference_is_structurally_valid_and_faithful(self):
        raw = lang.load_statement(ROOT / "statements/matching_projections.reference.json")
        self.assertEqual(raw, REFERENCE)
        audit = lang.audit_statement(raw, task="matching_projections")
        self.assertTrue(audit["faithful"], audit)
        self.assertEqual(audit["canonical"], REFERENCE)

    def test_alpha_renaming_order_and_equality_symmetry(self):
        raw = alpha_variant()
        audit = lang.audit_statement(raw, task="matching_projections")
        self.assertTrue(audit["faithful"], audit)
        self.assertEqual(audit["canonical"], REFERENCE)
        self.assertEqual(audit["renaming"], {"Graph": "E", "Chosen": "M"})

    def test_parse_forms_preserve_data_and_do_not_mutate(self):
        raw = example()
        before = deepcopy(raw)
        for form in (raw, json.dumps(raw), json.dumps(raw).encode()):
            self.assertEqual(lang.parse_statement(form), raw)
        self.assertEqual(raw, before)

    def test_compiler_constructs_fresh_objects_from_candidate(self):
        raw = alpha_variant()
        with patch.object(builtins, "open", side_effect=AssertionError("File read")), \
             patch.object(Path, "open", side_effect=AssertionError("Path read")):
            context, goal = lang.compile_search_context(raw, task="matching_projections")
        self.assertEqual(set(context), {"E", "M", "hM"})
        self.assertEqual(context["E"], Term("symbol", "edges", ("E",)))
        self.assertIs(context["hM"].args[0], context["E"])
        self.assertIs(context["hM"].args[1], context["M"])
        self.assertEqual(goal, Fact("and", tuple(
            Fact("eq", (card(image(side, context["M"])), card(context["M"])))
            for side in ("left", "right"))))
        second_context, second_goal = lang.compile_search_context(raw, task="matching_projections")
        self.assertEqual(context, second_context)
        self.assertIsNot(context["M"], second_context["M"])
        self.assertIsNot(goal, second_goal)

    def test_structural_guard_does_not_force_answer(self):
        raw = {"schema_version": 2, "symbols": [{"name": "A", "type": "edges"}],
               "assumptions": [],
               "goal": {"relation": "ge", "left": ["A"],
                        "right": [{"image": "left", "set": "A"}]}}
        self.assertEqual(lang.parse_statement(raw), raw)
        self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])

    def test_wrong_projection_set_is_structural_but_unfaithful(self):
        for where in ("left", "right"):
            raw = example()
            if where == "left":
                raw["goal"]["all"][0]["left"][0]["set"] = "E"
            else:
                raw["goal"]["all"][0]["right"] = ["E"]
            lang.parse_statement(raw)
            self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])
            with self.assertRaises(lang.StatementError):
                lang.compile_search_context(raw, task="matching_projections")

    def test_duplicate_side_missing_conjunct_and_extra_conjunct_are_unfaithful(self):
        cases = []
        raw = example()
        raw["goal"]["all"][1]["left"][0]["image"] = "left"
        cases.append(raw)
        raw = example()
        raw["goal"] = raw["goal"]["all"][0]
        cases.append(raw)
        raw = example()
        raw["goal"]["all"].append(deepcopy(raw["goal"]["all"][0]))
        cases.append(raw)
        for raw in cases:
            with self.subTest(goal=raw["goal"]):
                lang.parse_statement(raw)
                self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])

    def test_weakened_or_stronger_comparisons_are_not_the_task(self):
        for relation in ("le", "ge"):
            raw = example()
            raw["goal"]["all"][0]["relation"] = relation
            lang.parse_statement(raw)
            self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])
        raw = example()
        raw["goal"]["all"][0]["right"].append("M")
        lang.parse_statement(raw)
        self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])

    def test_missing_extra_and_stronger_assumptions_are_unfaithful(self):
        cases = []
        raw = example()
        raw["assumptions"] = []
        cases.append(raw)
        raw = example()
        raw["assumptions"].append({"predicate": "subset", "small": "M", "large": "E"})
        cases.append(raw)
        raw = example()
        raw["assumptions"].append({"predicate": "card_le", "left": ["E"], "right": ["M"]})
        cases.append(raw)
        raw = example()
        raw["assumptions"][0]["edges"] = "M"
        cases.append(raw)
        raw = example()
        raw["symbols"].append({"name": "Unused", "type": "left"})
        cases.append(raw)
        for raw in cases:
            with self.subTest(raw=raw):
                lang.parse_statement(raw)
                self.assertFalse(lang.audit_statement(raw, task="matching_projections")["faithful"])

    def test_image_requires_edge_sort_declared_set_and_exact_fields(self):
        mutations = [
            {"image": "left", "set": "Unknown"},
            {"image": "middle", "set": "M"},
            {"image": "left", "set": {"image": "right", "set": "M"}},
            {"image": "left", "set": "M", "code": "anything"},
            {"image": "left"},
        ]
        for expr in mutations:
            raw = example()
            raw["goal"]["all"][0]["left"] = [expr]
            with self.subTest(expr=expr), self.assertRaises(lang.StatementError):
                lang.parse_statement(raw)
        raw = example()
        raw["symbols"].append({"name": "Vertices", "type": "left"})
        raw["goal"]["all"][0]["left"][0]["set"] = "Vertices"
        with self.assertRaisesRegex(lang.StatementError, "type edges"):
            lang.parse_statement(raw)

    def test_conjunction_and_sums_have_finite_bounds(self):
        cases = []
        for count in (0, 1, 5):
            raw = example()
            raw["goal"]["all"] = [deepcopy(raw["goal"]["all"][0])] * count
            cases.append(raw)
        raw = example()
        raw["goal"]["all"][0] = deepcopy(raw["goal"])
        cases.append(raw)
        for count in (0, 5):
            raw = example()
            raw["goal"]["all"][0]["right"] = ["M"] * count
            cases.append(raw)
        for raw in cases:
            with self.subTest(raw=raw), self.assertRaises(lang.StatementError):
                lang.parse_statement(raw)

    def test_explicit_conjunct_as_bound_premise_is_rejected(self):
        raw = example()
        part = raw["goal"]["all"][0]
        part["relation"] = "le"
        raw["assumptions"].append({"predicate": "card_le",
                                  "left": deepcopy(part["left"]), "right": deepcopy(part["right"])})
        with self.assertRaisesRegex(lang.StatementError, "already explicit"):
            lang.parse_statement(raw)

    def test_equality_already_assumed_in_both_directions_is_rejected(self):
        raw = example()
        part = raw["goal"]["all"][0]
        for left, right in ((part["left"], part["right"]), (part["right"], part["left"])):
            raw["assumptions"].append({"predicate": "card_le", "left": left, "right": right})
        with self.assertRaisesRegex(lang.StatementError, "already explicit"):
            lang.parse_statement(raw)

    def test_duplicate_keys_bytes_and_safe_names_still_checked(self):
        duplicate = json.dumps(example()).replace('"image": "left"', '"image": "left", "image": "right"')
        with self.assertRaisesRegex(lang.StatementError, "Duplicate"):
            lang.parse_statement(duplicate)
        for raw in (" " * (lang.MAX_STATEMENT_BYTES + 1), b"\xff"):
            with self.assertRaises(lang.StatementError):
                lang.parse_statement(raw)
        raw = example()
        raw["symbols"][0]["name"] = "x;exit"
        with self.assertRaises(lang.StatementError):
            lang.parse_statement(raw)

    def test_weak_duality_v1_and_v2_remain_compatible(self):
        old = deepcopy(WEAK)
        newer = deepcopy(WEAK)
        newer["schema_version"] = 2
        self.assertEqual(lang.parse_statement(old), old)
        self.assertEqual(lang.parse_statement(newer), newer)
        self.assertTrue(lang.audit_weak_duality(old)["faithful"])
        self.assertTrue(lang.audit_weak_duality(newer)["faithful"])
        self.assertEqual(lang.compile_search_context(old), lang.compile_search_context(newer))
        self.assertFalse(lang.audit_statement(newer, task="matching_projections")["faithful"])

    def test_v1_does_not_gain_images_or_conjunctions(self):
        raw = example()
        raw["schema_version"] = 1
        with self.assertRaises(lang.StatementError):
            lang.parse_statement(raw)
        raw["goal"] = raw["goal"]["all"][0]
        with self.assertRaises(lang.StatementError):
            lang.parse_statement(raw)

    def test_weak_audit_rejects_v2_complex_goal_without_exception(self):
        raw = deepcopy(WEAK)
        raw["schema_version"] = 2
        raw["goal"]["left"] = [{"image": "left", "set": "M"}]
        lang.parse_statement(raw)
        self.assertFalse(lang.audit_statement(raw, task="weak_duality")["faithful"])
        raw["goal"] = {"all": [deepcopy(raw["goal"]), deepcopy(raw["goal"])]}
        lang.parse_statement(raw)
        self.assertFalse(lang.audit_statement(raw, task="weak_duality")["faithful"])

    def test_unknown_task_is_rejected(self):
        with self.assertRaisesRegex(lang.StatementError, "Unsupported"):
            lang.audit_statement(example(), task="unknown")
        with self.assertRaisesRegex(lang.StatementError, "Unsupported"):
            lang.compile_search_context(example(), task="unknown")


if __name__ == "__main__":
    unittest.main()

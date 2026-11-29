#!/usr/bin/env python3
"""CPU-only statement/semantic-audit/search tests; no model or Lean invocation."""
import builtins
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import matching_search
from plan_check import validate_plan
from proof_plan import ROOTS, GOAL, Fact, parse_plan
from statement_lang import (MAX_STATEMENT_BYTES, StatementError, parse_statement,
                            load_statement, audit_weak_duality, compile_search_context)


def example():
    return {
        "schema_version": 1,
        "symbols": [{"name": "E", "type": "edges"}, {"name": "M", "type": "edges"},
                    {"name": "CL", "type": "left"}, {"name": "CR", "type": "right"}],
        "assumptions": [
            {"predicate": "matching", "edges": "E", "matching": "M"},
            {"predicate": "cover", "edges": "E", "left": "CL", "right": "CR"}],
        "goal": {"relation": "le", "left": ["M"], "right": ["CL", "CR"]}}


def alpha_variant():
    raw = example()
    names = {"E": "Graph", "M": "Chosen", "CL": "LeftCover", "CR": "RightCover"}
    for symbol in raw["symbols"]:
        symbol["name"] = names[symbol["name"]]
    for assumption in raw["assumptions"]:
        for key in assumption:
            if key != "predicate":
                assumption[key] = names[assumption[key]]
    for side in ("left", "right"):
        raw["goal"][side] = [names[name] for name in raw["goal"][side]]
    raw["symbols"].reverse()
    raw["assumptions"].reverse()
    raw["goal"]["right"].reverse()
    return raw


class StatementLanguageTests(unittest.TestCase):
    def test_audited_reference_is_structurally_valid_and_faithful(self):
        raw = load_statement(ROOT / "statements/weak_duality.reference.json")
        self.assertEqual(raw, example())
        self.assertTrue(audit_weak_duality(raw)["faithful"])

    def test_parse_supports_json_text_bytes_and_dict_without_mutation(self):
        raw = example()
        before = deepcopy(raw)
        for value in (raw, json.dumps(raw), json.dumps(raw).encode()):
            self.assertEqual(parse_statement(value), raw)
        self.assertEqual(raw, before)

    def test_alpha_renaming_order_and_sum_commutation_are_accepted(self):
        raw = alpha_variant()
        audit = audit_weak_duality(raw)
        self.assertTrue(audit["faithful"], audit)
        self.assertEqual(audit["canonical"], example())
        self.assertEqual(audit["renaming"],
                         {"Graph": "E", "Chosen": "M", "LeftCover": "CL", "RightCover": "CR"})

    def test_structural_guard_and_audit_do_not_read_reference_files(self):
        raw = example()
        with patch.object(builtins, "open", side_effect=AssertionError("Unexpected file read")), \
             patch.object(Path, "open", side_effect=AssertionError("Unexpected path read")):
            self.assertEqual(parse_statement(raw), raw)
            self.assertTrue(audit_weak_duality(raw)["faithful"])
            context, goal = compile_search_context(raw)
        self.assertEqual(context, ROOTS)
        self.assertEqual(goal, GOAL)

    def test_general_grammar_permits_wrong_goals_for_separate_audit(self):
        cases = []
        for relation in ("eq", "ge"):
            raw = example()
            raw["goal"]["relation"] = relation
            cases.append(raw)
        for left, right in ((["E"], ["CL", "CR"]), (["M"], ["CL"]),
                            (["M"], ["CL", "CR", "CR"]), (["CL", "CR"], ["M"])):
            raw = example()
            raw["goal"] = {"relation": "le", "left": left, "right": right}
            cases.append(raw)
        for raw in cases:
            with self.subTest(goal=raw["goal"]):
                parse_statement(raw)
                self.assertFalse(audit_weak_duality(raw)["faithful"])
                with self.assertRaises(StatementError):
                    compile_search_context(raw)

    def test_missing_or_extra_assumptions_are_structural_but_not_faithful(self):
        cases = []
        for count in (0, 1):
            raw = example()
            raw["assumptions"] = raw["assumptions"][:count]
            cases.append(raw)
        for assumption in (
                {"predicate": "subset", "small": "M", "large": "E"},
                {"predicate": "card_le", "left": ["M"], "right": ["CL"]}):
            raw = example()
            raw["assumptions"].append(assumption)
            cases.append(raw)
        for raw in cases:
            with self.subTest(assumptions=raw["assumptions"]):
                parse_statement(raw)
                self.assertFalse(audit_weak_duality(raw)["faithful"])
                with self.assertRaises(StatementError):
                    compile_search_context(raw)

    def test_different_graphs_or_identical_graph_and_matching_are_unfaithful(self):
        for predicate in ("cover", "matching"):
            raw = example()
            next(a for a in raw["assumptions"] if a["predicate"] == predicate)["edges"] = "M"
            parse_statement(raw)
            self.assertFalse(audit_weak_duality(raw)["faithful"])

    def test_explicit_goal_as_premise_is_rejected_without_reference_feedback(self):
        for relation in ("le", "ge"):
            raw = example()
            raw["goal"] = {"relation": relation, "left": ["E"], "right": ["CL", "CR"]}
            assumption = {"predicate": "card_le", "left": ["E"], "right": ["CR", "CL"]}
            if relation == "ge":
                assumption["left"], assumption["right"] = assumption["right"], assumption["left"]
            raw["assumptions"].append(assumption)
            with self.assertRaisesRegex(StatementError, "already an explicit"):
                parse_statement(raw)

    def test_duplicate_json_keys_rejected_even_nested(self):
        text = json.dumps(example()).replace('"schema_version": 1', '"schema_version": 1, "schema_version": 1')
        with self.assertRaisesRegex(StatementError, "Duplicate JSON key"):
            parse_statement(text)
        text = json.dumps(example()).replace('"relation": "le"', '"relation": "le", "relation": "eq"')
        with self.assertRaisesRegex(StatementError, "Duplicate JSON key"):
            parse_statement(text)

    def test_limits_bad_json_and_unsafe_identifiers(self):
        bad_inputs = [b"\xff", "{", "[]", " " * (MAX_STATEMENT_BYTES + 1), True]
        for name in ("", "_x", "x;exit", "x.y", "x\ny", "x" * 49, "\u03b1"):
            raw = example()
            raw["symbols"][0]["name"] = name
            bad_inputs.append(raw)
        for raw in bad_inputs:
            with self.subTest(raw=str(raw)[:90]), self.assertRaises(StatementError):
                parse_statement(raw)

    def test_exact_fields_version_duplicate_names_and_reference_sorts(self):
        cases = []
        raw = example()
        raw["proof"] = "anything"
        cases.append(raw)
        raw = example()
        raw["schema_version"] = True
        cases.append(raw)
        raw = example()
        raw["symbols"][1]["name"] = "E"
        cases.append(raw)
        raw = example()
        raw["assumptions"][0]["matching"] = "CL"
        cases.append(raw)
        raw = example()
        raw["goal"]["left"] = ["unknown"]
        cases.append(raw)
        raw = example()
        raw["assumptions"].append({"predicate": "subset", "small": "CL", "large": "CR"})
        cases.append(raw)
        raw = example()
        raw["goal"]["right"] = []
        cases.append(raw)
        raw = example()
        raw["goal"]["right"] = ["CL"] * 5
        cases.append(raw)
        raw = example()
        raw["assumptions"] = raw["assumptions"] * 5
        cases.append(raw)
        raw = example()
        raw["symbols"].extend({"name": "Extra" + str(i), "type": "left"} for i in range(5))
        cases.append(raw)
        for raw in cases:
            with self.subTest(raw=raw), self.assertRaises(StatementError):
                parse_statement(raw)

    def test_one_symbol_unrelated_statement_is_allowed_by_structural_grammar(self):
        raw = {"schema_version": 1, "symbols": [{"name": "A", "type": "left"}],
               "assumptions": [], "goal": {"relation": "eq", "left": ["A"], "right": ["A"]}}
        self.assertEqual(parse_statement(raw), raw)
        self.assertFalse(audit_weak_duality(raw)["faithful"])

    def test_compiler_constructs_fresh_roots_from_normalized_model_data(self):
        context, goal = compile_search_context(alpha_variant())
        self.assertEqual(context, ROOTS)
        self.assertEqual(goal, GOAL)
        for name in ROOTS:
            self.assertIsNot(context[name], ROOTS[name])
        self.assertIs(context["hM"].args[0], context["E"])
        self.assertIs(context["hC"].args[2], context["CR"])

    def test_search_consumes_compiled_roots_and_produces_python_valid_plan(self):
        context, goal = compile_search_context(alpha_variant())
        original_bindings = matching_search._bindings
        observed = []
        def inspect_bindings(rule, values, side_order):
            observed.append(values["M"] is context["M"])
            return original_bindings(rule, values, side_order)
        with patch.object(matching_search, "_bindings", side_effect=inspect_bindings):
            result = matching_search.search(context=context, goal=goal)
        self.assertTrue(observed)
        self.assertTrue(all(observed))
        self.assertEqual(result["status"], "FOUND")
        self.assertFalse(result["lean_verified"])
        self.assertEqual(result["model_calls"], 0)
        validate_plan(parse_plan(result["plan"]))
        default = matching_search.search()
        self.assertEqual(result["plan"], default["plan"])
        for field in ("attempts", "accepted_facts", "rejected_bindings",
                      "duplicate_conclusions", "rounds"):
            self.assertEqual(result[field], default[field])

    def test_search_rejects_extra_or_changed_premises_and_wrong_goal(self):
        context, goal = compile_search_context(example())
        extra = dict(context, hShortcut=goal)
        wrong = dict(context, hC=Fact("cover", (context["M"], context["CL"], context["CR"])))
        for kwargs in ({"context": context}, {"goal": goal},
                       {"context": extra, "goal": goal}, {"context": wrong, "goal": goal},
                       {"context": context, "goal": Fact("eq", goal.args)}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                matching_search.search(**kwargs)


if __name__ == "__main__":
    unittest.main()

"""Controls for explicit unused-universal-symbol normalization; no model/Lean."""
import builtins
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from statement_lang import StatementError, audit_statement, parse_statement
from statement_normalize import erase_unused_symbols


def example():
    return {
        "schema_version": 2,
        "symbols": [{"name": "E", "type": "edges"}, {"name": "M", "type": "edges"}],
        "assumptions": [{"predicate": "matching", "edges": "E", "matching": "M"}],
        "goal": {"all": [
            {"relation": "eq", "left": [{"image": side, "set": "M"}], "right": ["M"]}
            for side in ("left", "right")]},
    }


def with_unused():
    raw = example()
    raw["symbols"].extend([
        {"name": "UnusedLeft", "type": "left"},
        {"name": "UnusedRight", "type": "right"},
        {"name": "UnusedEdges", "type": "edges"}])
    return raw


class StatementNormalizeTests(unittest.TestCase):
    def test_unused_symbols_all_sorts_are_removed_without_changing_logic(self):
        raw = with_unused()
        before = deepcopy(raw)
        clauses = json.dumps({"assumptions": raw["assumptions"], "goal": raw["goal"]})
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["UnusedLeft", "UnusedRight", "UnusedEdges"])
        self.assertEqual(result["statement"], example())
        self.assertEqual(raw, before)
        self.assertEqual(clauses, json.dumps({
            "assumptions": result["statement"]["assumptions"],
            "goal": result["statement"]["goal"]}))
        self.assertIsNot(result["statement"]["goal"], raw["goal"])
        self.assertIsNot(result["statement"]["assumptions"], raw["assumptions"])

    def test_strict_audit_rejects_before_but_accepts_explicitly_normalized_statement(self):
        raw = with_unused()
        self.assertFalse(audit_statement(raw, task="matching_projections")["faithful"])
        result = erase_unused_symbols(raw)
        self.assertTrue(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_used_only_in_matching_assumption_is_retained(self):
        raw = example()
        # E is absent from every goal, but the matching hypothesis uses it.
        result = erase_unused_symbols(raw)
        self.assertIn("E", [symbol["name"] for symbol in result["statement"]["symbols"]])
        self.assertEqual(result["removed_symbols"], [])

    def test_used_only_in_subset_assumption_is_retained(self):
        raw = with_unused()
        raw["assumptions"].append({"predicate": "subset", "small": "UnusedEdges", "large": "E"})
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["UnusedLeft", "UnusedRight"])
        self.assertEqual(result["statement"]["assumptions"], raw["assumptions"])
        self.assertFalse(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_cardinality_assumption_retains_string_and_image_references(self):
        raw = with_unused()
        raw["assumptions"].append({
            "predicate": "card_le", "left": ["UnusedLeft", {"image": "left", "set": "UnusedEdges"}],
            "right": ["UnusedRight"]})
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], [])
        self.assertEqual(result["statement"], raw)

    def test_unsolicited_cover_and_its_referenced_symbols_are_preserved(self):
        raw = with_unused()
        raw["assumptions"].append({
            "predicate": "cover", "edges": "E", "left": "UnusedLeft", "right": "UnusedRight"})
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["UnusedEdges"])
        self.assertEqual(result["statement"]["assumptions"], raw["assumptions"])
        self.assertFalse(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_goal_string_reference_is_retained_and_wrong_goal_not_repaired(self):
        raw = with_unused()
        raw["goal"]["all"][0]["right"] = ["UnusedLeft"]
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["UnusedRight", "UnusedEdges"])
        self.assertEqual(result["statement"]["goal"], raw["goal"])
        self.assertFalse(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_goal_image_reference_is_retained_and_wrong_projection_not_repaired(self):
        raw = with_unused()
        raw["goal"]["all"][1]["left"][0]["set"] = "UnusedEdges"
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["UnusedLeft", "UnusedRight"])
        self.assertEqual(result["statement"]["goal"], raw["goal"])
        self.assertFalse(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_wrong_relation_is_untouched_and_still_rejected(self):
        raw = with_unused()
        raw["goal"]["all"][0]["relation"] = "le"
        result = erase_unused_symbols(raw)
        self.assertEqual(result["statement"]["goal"], raw["goal"])
        self.assertFalse(audit_statement(result["statement"], task="matching_projections")["faithful"])

    def test_normalization_is_idempotent(self):
        first = erase_unused_symbols(with_unused())
        second = erase_unused_symbols(first["statement"])
        self.assertEqual(second["statement"], first["statement"])
        self.assertEqual(second["removed_symbols"], [])

    def test_v1_comparison_and_assumption_slots_supported(self):
        raw = {"schema_version": 1,
               "symbols": [{"name": "A", "type": "left"}, {"name": "B", "type": "left"},
                           {"name": "C", "type": "right"}],
               "assumptions": [{"predicate": "subset", "small": "A", "large": "B"}],
               "goal": {"relation": "le", "left": ["A"], "right": ["B"]}}
        result = erase_unused_symbols(raw)
        self.assertEqual(result["removed_symbols"], ["C"])
        self.assertEqual(result["statement"]["schema_version"], 1)
        self.assertEqual(result["statement"]["assumptions"], raw["assumptions"])
        parse_statement(result["statement"])

    def test_invalid_input_rejected_before_normalization(self):
        raw = with_unused()
        raw["symbols"].append({"name": "UnusedLeft", "type": "left"})
        with self.assertRaises(StatementError):
            erase_unused_symbols(raw)
        duplicate_json = json.dumps(example()).replace('"schema_version": 2',
                                                       '"schema_version": 2, "schema_version": 2')
        with self.assertRaises(StatementError):
            erase_unused_symbols(duplicate_json)
        raw = with_unused()
        raw["schema_version"] = 99
        with self.assertRaises(StatementError):
            erase_unused_symbols(raw)

    def test_no_reference_files_or_task_audit_are_consulted(self):
        raw = with_unused()
        with patch.object(builtins, "open", side_effect=AssertionError("Unexpected file read")), \
             patch.object(Path, "open", side_effect=AssertionError("Unexpected path read")):
            result = erase_unused_symbols(raw)
        self.assertEqual(result["statement"], example())


if __name__ == "__main__":
    unittest.main()

"""Accounting and frozen-budget controls; no model or Lean calls."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_method_comparison as comparison


class ComparisonTests(unittest.TestCase):
    def test_all_failed_attempts_are_included(self):
        rows = [
            dict(route="direct", mode="cheap", accepted=False, model_calls=1,
                 input_tokens=10, output_tokens=20, usage_known=True),
            dict(route="direct", mode="cheap", accepted=True, model_calls=1,
                 input_tokens=30, output_tokens=40, usage_known=True)]
        result = comparison.aggregate(rows)
        self.assertEqual(result["totals"]["accepted"], 1)
        self.assertEqual(result["totals"]["input_tokens"], 40)
        self.assertEqual(result["totals"]["output_tokens"], 60)
        self.assertEqual(result["totals"]["model_calls"], 2)

    def test_missing_usage_is_unknown_with_known_partial_retained(self):
        rows = [
            dict(route="grammar", mode="think", accepted=False, model_calls=2,
                 input_tokens=10, output_tokens=20, usage_known=True),
            dict(route="grammar", mode="think", accepted=False, model_calls=1,
                 input_tokens=None, output_tokens=None, known_input_tokens=5,
                 known_output_tokens=7, usage_known=False)]
        total = comparison.aggregate(rows)["totals"]
        self.assertIsNone(total["output_tokens"])
        self.assertEqual(total["known_output_tokens"], 27)
        self.assertEqual(total["model_calls"], 3)
        self.assertFalse(total["usage_known"])

    def test_design_bounds_and_duplicate_ids(self):
        trials = [dict(route=route, mode=mode, seed=seed,
                       run_id=f"unit-{route}-{mode}-{seed}")
                  for route in comparison.ROUTES for mode in ("cheap", "think") for seed in range(3)]
        protocol = dict(task="matching_projections", run_id="unit-comparison", trials=trials,
                        max_model_calls=30, max_output_tokens=129024)
        with patch.object(comparison.model, "load_config",
                          return_value={"budgets": {"cheap": 2048, "think": 8192}}):
            self.assertEqual(comparison.validate_protocol(protocol), (30, 129024))
            protocol["trials"].append(trials[0])
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                comparison.validate_protocol(protocol)


if __name__ == "__main__":
    unittest.main()

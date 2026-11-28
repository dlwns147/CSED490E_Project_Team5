#!/usr/bin/env python3
"""Opt-in real Lean controls for the structured-plan pipeline (no model calls).

Run explicitly: python -m unittest discover -s tests -p 'test_plan_integration.py' -v
PLAN_CONTROL_PREFIX may select a fresh run prefix; artifacts are never overwritten.
"""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lean_export
import proof_check


class PlanIntegrationTests(unittest.TestCase):
    def test_human_plans_and_rejection_controls(self):
        prefix = os.environ.get(
            "PLAN_CONTROL_PREFIX",
            "wd-plan-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:6])
        proof_check.safe_run_id(prefix)
        out = ROOT / "runs/plans" / (prefix + "-controls")
        out.mkdir(parents=True, exist_ok=False)
        summary = {"condition": "human_authored_plan_infrastructure_control",
                   "model_calls": 0, "input_tokens": 0, "output_tokens": 0,
                   "run_prefix": prefix, "controls": {}}
        try:
            for label, filename in (
                    ("left", "weak_duality.json"),
                    ("right", "weak_duality_right_first.json")):
                result = lean_export.run(ROOT / "proofs/plans" / filename,
                                         prefix + "-" + label, verify=True)
                summary["controls"][label] = result
                with self.subTest(control=label):
                    self.assertEqual(result["status"], "ACCEPTED")
                    self.assertTrue(result["lean_verified"])
                    checked = json.loads((ROOT / "runs/proofs" /
                                          result["verification_run_id"] / "report.json").read_text())
                    self.assertEqual(set(checked["steps"]), {"parse", "compile", "audit"})
                    self.assertIn('"type_matches":true', checked["steps"]["audit"]["stdout"])
                    self.assertIn('"kernel_replayed":true', checked["steps"]["audit"]["stdout"])

            # Invalid symbolic plan must fail before any Lean proof is emitted.
            bad = json.loads((ROOT / "proofs/plans/weak_duality.json").read_text())
            for node in bad["nodes"]:
                if node["rule"] == "cover_image":
                    del node["cover"]
            invalid = out / "missing_cover.json"
            invalid.write_text(json.dumps(bad, indent=2) + "\n")
            result = lean_export.run(invalid, prefix + "-missing-cover", verify=True)
            summary["controls"]["missing_cover"] = result
            with self.subTest(control="missing_cover"):
                self.assertEqual(result["status"], "PLAN_REJECTED")
                self.assertNotIn("verification_run_id", result)
                self.assertFalse((ROOT / "runs/plans" / (prefix + "-missing-cover") /
                                  "candidate.leanproof").exists())

            # Simulate an exporter defect after plan validation. Lean must reject it.
            original = ROOT / "runs/plans" / (prefix + "-left") / "candidate.leanproof"
            lines = original.read_text().splitlines()
            self.assertTrue(lines[-1].startswith("  exact "))
            lines[-1] = "  exact hM"
            mutant = out / "wrong_final_term.leanproof"
            mutant.write_text("\n".join(lines) + "\n")
            result = proof_check.check("weak_duality", mutant, prefix + "-bad-export-check")
            summary["controls"]["bad_export"] = result
            with self.subTest(control="bad_export"):
                self.assertEqual(result["status"], "ELABORATION_FAILED")
                self.assertEqual(result["steps"]["parse"]["returncode"], 0)
                self.assertNotIn("audit", result["steps"])
        finally:
            (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
            print("Plan integration summary: " + str(out / "summary.json"), flush=True)


if __name__ == "__main__":
    unittest.main()

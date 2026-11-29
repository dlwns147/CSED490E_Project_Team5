"""Opt-in real Lean controls for the projection backend; zero model calls."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import matching_search
import proof_check
from local_model import save_json


class ProjectionIntegrationTests(unittest.TestCase):
    def test_projection_and_weak_regression_with_corrupt_export_control(self):
        prefix = os.environ.get("PROJECTION_CONTROL_PREFIX", "mp-backend-" +
            datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:6])
        proof_check.safe_run_id(prefix)
        out = ROOT / "runs/projection_controls" / prefix
        out.mkdir(parents=True, exist_ok=False)
        summary = {"condition": "backend_infrastructure_control", "model_calls": 0,
                   "input_tokens": 0, "output_tokens": 0, "run_prefix": prefix,
                   "controls": {}}
        try:
            for task, suffix in (("matching_projections", "-projection"), ("weak_duality", "-weak")):
                run_id = prefix + suffix
                result = matching_search.run(run_id, verify=True, task=task)
                summary["controls"][task] = result
                self.assertEqual(result["status"], "ACCEPTED")
                self.assertTrue(result["lean_verified"])
                report = json.loads((ROOT / "runs/proofs" / (run_id + "-check") /
                                     "report.json").read_text())
                self.assertEqual(report["task"]["id"], task)
                self.assertEqual(set(report["steps"]), {"parse", "compile", "audit"})
                self.assertIn('"type_matches":true', report["steps"]["audit"]["stdout"])
                self.assertIn('"kernel_replayed":true', report["steps"]["audit"]["stdout"])

            source = ROOT / "runs/plans" / (prefix + "-projection") / "candidate.leanproof"
            lines = source.read_text().splitlines()
            self.assertTrue(lines[-1].startswith("  exact "))
            lines[-1] = "  exact hM"
            bad = out / "corrupt_export.leanproof"
            bad.write_text("\n".join(lines) + "\n")
            rejected = proof_check.check("matching_projections", bad, prefix + "-corrupt")
            summary["controls"]["corrupt_export"] = rejected
            self.assertEqual(rejected["status"], "ELABORATION_FAILED")
            self.assertNotIn("audit", rejected["steps"])
        finally:
            save_json(out / "summary.json", summary)
            print("Projection integration controls: " + str(out / "summary.json"), flush=True)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Preserve failures that occur before Lean can inspect a generated proof."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import proof_check


class EarlyFailureAccountingTests(unittest.TestCase):
    def check_input(self, content, label):
        run_id = "accounting-" + uuid.uuid4().hex[:12] + "-" + label
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "proof"
            source.write_bytes(content)
            report = proof_check.check("empty_matching", source, run_id)
        persisted = json.loads((proof_check.ROOT / "runs/proofs" / run_id / "report.json").read_text())
        self.assertEqual(report["status"], persisted["status"])
        self.assertGreaterEqual(persisted["wall_seconds"], 0)
        return report

    def test_non_utf8_is_a_recorded_input_failure(self):
        self.assertEqual(self.check_input(b"by\n  \xff", "encoding")["status"], "INPUT_REJECTED")

    def test_oversized_proof_is_a_recorded_input_failure(self):
        self.assertEqual(self.check_input(b"x" * (proof_check.MAX_PROOF_BYTES + 1),
                                         "oversized")["status"], "INPUT_REJECTED")

    def test_missing_prerequisite_has_an_infrastructure_report(self):
        run_id = "accounting-" + uuid.uuid4().hex[:12] + "-infra"
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "proof"
            source.write_text("by trivial")
            with patch.object(proof_check, "sha256", side_effect=FileNotFoundError("missing prerequisite")):
                with self.assertRaises(FileNotFoundError):
                    proof_check.check("empty_matching", source, run_id)
        report = json.loads((proof_check.ROOT / "runs/proofs" / run_id / "report.json").read_text())
        self.assertEqual(report["status"], "INFRASTRUCTURE_ERROR")
        self.assertIn("missing prerequisite", report["error"])


if __name__ == "__main__":
    unittest.main()

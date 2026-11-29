#!/usr/bin/env python3
"""Trusted-human API hint controls; never used to accept model candidates.

Run with the pinned Lean installation available:
    .venv/bin/python -m unittest discover -s tests -p test_api_hint_control.py -v

The exact fenced Lean examples in the hint are compiled with Basic-only imports.
These are generic API/syntax examples, not target-proof or model-success controls.
"""
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lean_env

HINT = ROOT / "prompts/matching_projections_api_hint_v1.txt"
BASE_HINT = ROOT / "prompts/matching_projections_hint.txt"


class ApiHintControlTests(unittest.TestCase):
    def test_preserves_exact_previous_math_hint_prefix(self):
        self.assertTrue(HINT.read_bytes().startswith(BASE_HINT.read_bytes()))

    def test_exact_generic_examples_compile_under_pinned_basic_import(self):
        blocks = re.findall(r"\x60{3}lean\n(.*?)\x60{3}", HINT.read_text(), flags=re.DOTALL)
        self.assertTrue(blocks, "No generic Lean examples found in the hint")
        source = "import MatchingProofs.Basic\n\n" + "\n\n".join(blocks)
        with tempfile.TemporaryDirectory(prefix="api-hint-control-") as directory:
            path = Path(directory) / "GenericHintExamples.lean"
            path.write_text(source)
            result = lean_env.run(
                "lake", ["env", "lean", str(path)],
                capture_output=True, text=True, timeout=60,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("sorry", result.stdout.lower() + result.stderr.lower())


if __name__ == "__main__":
    unittest.main()

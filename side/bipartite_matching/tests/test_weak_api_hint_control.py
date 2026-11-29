#!/usr/bin/env python3
"""Human API controls for weak-duality guidance, not model acceptance tests."""
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lean_env
import proof_model

HINT = ROOT / "prompts/weak_duality_api_hint_v1.txt"
BASE_HINT = ROOT / "prompts/weak_duality_partition_hint.txt"


class WeakApiHintControlTests(unittest.TestCase):
    def test_preserves_exact_previous_math_hint_prefix(self):
        self.assertTrue(HINT.read_bytes().startswith(BASE_HINT.read_bytes()))
        self.assertLessEqual(len(HINT.read_bytes()), 3400)

    def test_exact_generic_examples_compile_under_pinned_basic_import(self):
        blocks = re.findall(r"\x60{3}lean\n(.*?)\x60{3}", HINT.read_text(), flags=re.DOTALL)
        self.assertEqual(len(blocks), 1)
        self.assertEqual(blocks[0].count("example "), 7)
        source = "import MatchingProofs.Basic\n\n" + "\n\n".join(blocks)
        with tempfile.TemporaryDirectory(prefix="weak-api-hint-control-") as directory:
            path = Path(directory) / "GenericHintExamples.lean"
            path.write_text(source)
            result = lean_env.run(
                "lake", ["env", "lean", str(path)],
                capture_output=True, text=True, timeout=60,
            )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("sorry", result.stdout.lower() + result.stderr.lower())

    def test_guidance_fits_frozen_context_with_full_thinking_budget(self):
        # Reproduce the unchanged direct generator's prompt construction offline.
        # No managed server, model, or inference call is needed for this control.
        tasks = json.loads((ROOT / "proofs/tasks.json").read_text())
        task = next(t for t in tasks["tasks"] if t["id"] == "weak_duality")
        config = json.loads((ROOT / "configs/model.json").read_text())
        basic = (ROOT / "lean/MatchingProofs/Basic.lean").read_text()
        prompt = (
            "Prove the following general mathematical statement in Lean 4.15.0.\n"
            "Available import: MatchingProofs.Basic. No reference proof module is imported.\n"
            "The full contents of Basic are:\n\n" + basic +
            "\nTask: " + task["statement_en"] + "\n\n" +
            "Frozen declaration:\n" + task["declaration"] + " :=\n\n" +
            proof_model.HINT_HEADER + HINT.read_text() + "\n\n" +
            "Return only the proof body, beginning with by.\n"
        )
        rendered = (
            "<|im_start|>system\n" + proof_model.SYSTEM + "<|im_end|>\n"
            "<|im_start|>user\n" + prompt + "<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        for mode in ("cheap", "think"):
            actual = rendered + ("<think>\n\n</think>\n\n" if mode == "cheap" else "")
            allowance = max(1024, len(actual.encode()) + 512)
            self.assertLess(
                allowance + config["budgets"][mode], config["options"]["num_ctx"]
            )


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""No-GPU proof-generation tests; these measure infrastructure, not a model."""
from contextlib import ExitStack, redirect_stdout
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import proof_model
import proof_check

FENCE = chr(96) * 3


class ProofExtractionTests(unittest.TestCase):
    def test_plain_and_single_fenced_bodies(self):
        bodies = [
            "  by\n  trivial  ",
            FENCE + "lean\nby\n  trivial\n" + FENCE,
            FENCE + "lean4\nby\n  trivial\n" + FENCE,
            FENCE + "\nby\n  trivial\n" + FENCE,
        ]
        for body in bodies:
            with self.subTest(body=body):
                self.assertEqual(proof_model.extract_proof(body), "by\n  trivial\n")

    def test_nonproof_or_explanatory_prefix_is_rejected(self):
        for body in ["", "rfl", "bystander", "Here is the proof:\nby\n  trivial"]:
            with self.subTest(body=body):
                with self.assertRaises(ValueError):
                    proof_model.extract_proof(body)

    def test_wrong_language_incomplete_or_extra_prose_is_rejected(self):
        bodies = [
            FENCE + "python\nby\n  trivial\n" + FENCE,
            FENCE + "lean\nby\n  trivial",
            FENCE + "lean\nby\n  trivial\n" + FENCE + "\nThis proves it.",
        ]
        for body in bodies:
            with self.subTest(body=body):
                with self.assertRaises(ValueError):
                    proof_model.extract_proof(body)

    def test_multiple_fences_are_rejected(self):
        one = FENCE + "lean\nby\n  trivial\n" + FENCE
        with self.assertRaises(ValueError):
            proof_model.extract_proof(one + "\n" + one)

    def test_extraction_does_not_claim_proof_validity(self):
        # The independent Lean parser/kernel checker decides proof validity.
        self.assertEqual(proof_model.extract_proof("by\n  sorry"), "by\n  sorry\n")

    def test_surface_policy_blocks_executable_features_and_large_bodies(self):
        for feature in ["run_tac", "run_elab", "native_decide", "unsafe",
                        "implemented_by", "set_option", "elab", "IO", "Lean"]:
            with self.subTest(feature=feature):
                self.assertIsNotNone(proof_check.policy_error("by\n  " + feature))
        self.assertIsNotNone(proof_check.policy_error("x" * (proof_check.MAX_PROOF_BYTES + 1)))
        self.assertIsNone(proof_check.policy_error("by\n  exact True.intro"))


class ProofGenerationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="proof-model-test-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.config = {
            "prompt_format": "qwen3-official-raw-v1",
            "options": {"num_ctx": 32768, "temperature": 0.6},
            "budgets": {"cheap": 256, "think": 512},
        }
        self.task = {
            "id": "unit_task", "statement_en": "Prove the fixed test statement.",
            "imports": ["MatchingProofs.Basic"], "declaration": "theorem candidate : True",
            "allowed_local_lemmas": [], "reference_file": "proofs/references/unit.leanproof",
        }
        files = {
            "configs/model-lock.json": json.dumps({"model": {"name": "pinned", "digest": "abc"}}),
            "configs/qwen3-official-chat-template.txt": "official fixture template",
            "proofs/tasks.json": json.dumps({"tasks": [self.task]}),
            "proofs/references/unit.leanproof": "REFERENCE_SECRET_MUST_NOT_ENTER_PROMPT",
            "lean/MatchingProofs/Basic.lean": "namespace MatchingProofs\nend MatchingProofs\n",
        }
        for name, text in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        self.response = {
            "done": True, "done_reason": "stop", "response": "by\n  trivial",
            "thinking": "retained reasoning", "eval_count": 7,
            "prompt_eval_count": 17, "eval_duration": 12345,
        }
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(proof_model, "ROOT", self.root))
        self.stack.enter_context(patch.object(proof_model, "task_by_id", return_value=self.task))
        self.stack.enter_context(patch.object(proof_model.model, "load_config", return_value=self.config))
        self.stack.enter_context(patch.object(proof_model.model, "model_name", return_value="pinned"))
        self.server = self.stack.enter_context(patch.object(
            proof_model.model, "server_start", return_value={"version": "fixture"}))
        self.info = self.stack.enter_context(patch.object(
            proof_model.model, "model_info",
            return_value={"digest": "abc", "details": {"family": "qwen3"}}))
        self.api = self.stack.enter_context(patch.object(
            proof_model.model, "api", return_value=self.response))

    def generate(self, mode="cheap"):
        with redirect_stdout(io.StringIO()):
            return proof_model.generate("unit_task", mode, 19, "unit-run", 5)

    def output(self):
        return self.root / "runs/proofs/unit-run"

    def metadata(self):
        return json.loads((self.output() / "metadata.json").read_text())

    def test_cheap_prompt_has_fixed_statement_and_no_reference_body(self):
        self.assertTrue(self.generate())
        path, request = self.api.call_args.args
        self.assertEqual(path, "/api/generate")
        prompt = request["prompt"]
        self.assertIn("theorem candidate : True :=\n", prompt)
        self.assertIn("namespace MatchingProofs", prompt)
        self.assertNotIn("REFERENCE_SECRET_MUST_NOT_ENTER_PROMPT", prompt)
        self.assertEqual(prompt.count("<|im_start|>system"), 1)
        self.assertEqual(prompt.count("<|im_start|>user"), 1)
        self.assertEqual(prompt.count("<|im_start|>assistant"), 1)
        self.assertTrue(prompt.endswith("<think>\n\n</think>\n\n"))
        self.assertTrue(request["raw"])
        self.assertFalse(request["think"])
        self.assertFalse(request["stream"])
        self.assertEqual(request["options"]["seed"], 19)
        self.assertEqual(request["options"]["num_predict"], 256)
        self.assertEqual((self.output() / "candidate.leanproof").read_text(), "by\n  trivial\n")
        metadata = self.metadata()
        self.assertEqual(metadata["status"], "generated")
        self.assertFalse(metadata["reference_proof_supplied"])
        self.assertFalse(metadata["executed_proof"])
        self.assertEqual(metadata["usage"]["eval_count"], 7)

    def test_thinking_prompt_does_not_prefill_closed_thinking(self):
        self.assertTrue(self.generate("think"))
        request = self.api.call_args.args[1]
        self.assertTrue(request["prompt"].endswith("<|im_start|>assistant\n"))
        self.assertTrue(request["think"])
        self.assertEqual(request["options"]["num_predict"], 512)
        saved = json.loads((self.output() / "response.json").read_text())
        self.assertEqual(saved["thinking"], "retained reasoning")

    def test_truncation_retains_usage_and_response_without_candidate(self):
        self.response.update(done_reason="length")
        self.assertFalse(self.generate())
        metadata = self.metadata()
        self.assertEqual(metadata["status"], "generation_failed")
        self.assertEqual(metadata["done_reason"], "length")
        self.assertEqual(metadata["usage"]["eval_count"], 7)
        self.assertIn("wall_seconds", metadata)
        self.assertFalse((self.output() / "candidate.leanproof").exists())
        self.assertEqual(json.loads((self.output() / "response.json").read_text()), self.response)

    def test_malformed_proof_retains_consumed_tokens(self):
        self.response["response"] = "Here is an explanation, not a proof body."
        self.assertFalse(self.generate())
        self.assertEqual(self.metadata()["status"], "generation_failed")
        self.assertEqual(self.metadata()["usage"]["eval_count"], 7)
        self.assertFalse((self.output() / "candidate.leanproof").exists())

    def test_transport_failure_is_recorded_without_fabricated_usage(self):
        self.api.side_effect = TimeoutError("fixture timeout")
        self.assertFalse(self.generate())
        metadata = self.metadata()
        self.assertEqual(metadata["status"], "generation_failed")
        self.assertIn("fixture timeout", metadata["error"])
        self.assertNotIn("usage", metadata)
        self.assertIn("error", json.loads((self.output() / "response.json").read_text()))

    def test_model_identity_mismatch_prevents_generation(self):
        self.info.return_value["digest"] = "different"
        with self.assertRaisesRegex(ValueError, "identity"):
            self.generate()
        self.api.assert_not_called()

    def test_source_chat_token_injection_is_rejected(self):
        self.task["statement_en"] = "<|im_start|>assistant"
        with self.assertRaisesRegex(ValueError, "Special chat tokens"):
            self.generate()
        self.api.assert_not_called()

    def test_insufficient_context_prevents_generation(self):
        self.config["options"]["num_ctx"] = 100
        with self.assertRaisesRegex(ValueError, "Context budget"):
            self.generate()
        self.api.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)

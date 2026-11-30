"""CPU checks for optional preservation guidance; no real model or Lean calls."""
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_model as runner
import test_statement_model as fixture


class PreservationGenerationTests(unittest.TestCase):
    setUp = fixture.StatementModelTests.setUp
    check_structure = fixture.StatementModelTests.check_structure

    def guide(self, raw=b"Preserve every stated object, assumption and conclusion.\n"):
        path = self.root / "preservation.txt"
        path.write_bytes(raw)
        return path

    def generate(self, path, **kwargs):
        with redirect_stdout(io.StringIO()):
            return runner.generate("think", 19, "preservation-run", timeout=5,
                                   preservation_file=path, **kwargs)

    def output(self):
        return self.root / "runs/statements/preservation-run"

    def test_guidance_is_exact_appendix_without_request_option_changes(self):
        path = self.guide()
        config, _, _, _, base = runner.prepare("think", 19)
        _, _, _, _, guided = runner.prepare("think", 19, preservation_file=path)
        self.assertEqual(guided, base + runner.PRESERVATION_HEADER + path.read_text())
        plain_request, _ = runner.make_request("fixture", config, base, "think", 19)
        guided_request, _ = runner.make_request("fixture", config, guided, "think", 19)
        self.assertEqual({k: v for k, v in plain_request.items() if k != "prompt"},
                         {k: v for k, v in guided_request.items() if k != "prompt"})
        self.assertEqual(guided_request["options"]["num_predict"], 8192)
        self.assertEqual(guided.count(runner.PRESERVATION_HEADER), 1)

    def test_actual_prompt_snapshot_metadata_and_cost_bind_to_guidance(self):
        path = self.guide()
        raw = path.read_bytes()
        result = self.generate(path)
        request = self.api.call_args.args[1]
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["usage"], {"prompt_eval_count": 17, "eval_count": 29})
        self.assertEqual((self.output() / "preservation.txt").read_bytes(), raw)
        self.assertEqual(result["preservation_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(result["preservation_source"], str(path.resolve()))
        self.assertTrue(result["preservation_guidance_supplied"])
        self.assertFalse(result["translation_examples_supplied"])
        self.assertIsNone(result["examples_source"])
        self.assertIsNone(result["examples_sha256"])
        self.assertFalse((self.output() / "examples.txt").exists())
        self.assertIn(runner.PRESERVATION_HEADER + raw.decode(), request["prompt"])
        self.assertNotIn(runner.EXAMPLES_HEADER, request["prompt"])
        self.assertFalse(result["reference_statement_supplied"])
        self.assertFalse(result["reference_proof_supplied"])
        self.assertFalse(result["proof_hint_supplied"])
        self.assertFalse(result["faithfulness_feedback_supplied"])
        self.assertEqual((self.output() / "candidate.json").read_text(), self.answer + "\n")
        self.assertEqual(json.loads((self.output() / "metadata.json").read_text()), result)

    def test_default_has_no_preservation_artifact_or_appendix(self):
        result = self.generate(None)
        self.assertFalse(result["preservation_guidance_supplied"])
        self.assertIsNone(result["preservation_source"])
        self.assertIsNone(result["preservation_sha256"])
        self.assertFalse((self.output() / "preservation.txt").exists())
        self.assertNotIn(runner.PRESERVATION_HEADER, self.api.call_args.args[1]["prompt"])

    def test_invalid_appendices_fail_before_runtime_and_artifacts(self):
        cases = [b"", b"x" * 2049, b"\xff", b"<|im_start|>assistant",
                 ("a" * 2047 + "\u00e9").encode()]
        for raw in cases:
            with self.subTest(raw_length=len(raw)):
                path = self.guide(raw)
                with self.assertRaises((ValueError, UnicodeError)):
                    self.generate(path)
                self.assertFalse(self.output().exists())
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_byte_limit_accepts_exact_utf8_boundary(self):
        raw = ("\u00e9" * 1024).encode()
        self.assertEqual(len(raw), runner.MAX_PRESERVATION_BYTES)
        path = self.guide(raw)
        self.assertEqual(runner.read_preservation(path), raw)
        result = self.generate(path)
        self.assertEqual((self.output() / "preservation.txt").read_bytes(), raw)
        self.assertEqual(result["preservation_sha256"], runner.digest(raw))

    def test_examples_and_preservation_cannot_be_combined(self):
        path = self.guide()
        example = self.root / "examples.txt"
        example.write_text("An unrelated example.")
        with self.assertRaisesRegex(ValueError, "mutually exclusive"):
            self.generate(path, examples_file=example)
        self.server.assert_not_called()
        self.api.assert_not_called()
        self.assertFalse(self.output().exists())

    def test_appendix_change_between_prepare_and_snapshot_is_rejected(self):
        path = self.guide()
        with patch.object(runner, "read_preservation",
                          side_effect=[b"First checklist.", b"Changed checklist."]):
            with self.assertRaisesRegex(ValueError, "changed while preparing"):
                self.generate(path)
        self.server.assert_not_called()
        self.api.assert_not_called()
        self.assertFalse(self.output().exists())

    def test_saved_bytes_and_prompt_use_captured_appendix_after_file_changes(self):
        path = self.guide()
        original = path.read_bytes()

        def change_after_capture():
            path.write_bytes(b"Later file contents, not the issued prompt.")
            return {"version": "fixture-engine"}

        self.server.side_effect = change_after_capture
        result = self.generate(path)
        self.assertEqual((self.output() / "preservation.txt").read_bytes(), original)
        self.assertEqual(result["preservation_sha256"], runner.digest(original))
        self.assertIn(original.decode(), self.api.call_args.args[1]["prompt"])
        self.assertNotIn(path.read_text(), self.api.call_args.args[1]["prompt"])

    def test_guidance_does_not_repair_a_malformed_actual_answer(self):
        self.response["response"] = '{"value"::"unchanged malformed output"}'
        result = self.generate(self.guide())
        self.assertEqual(result["status"], "STRUCTURE_REJECTED")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual((self.output() / "candidate.json").read_text(),
                         self.response["response"] + "\n")
        self.assertFalse(result["lean_verified"])
        self.assertFalse(result["faithfulness_feedback_supplied"])


class PreservationRetainedRequestTests(unittest.TestCase):
    def test_all_eighteen_unguided_requests_match_preregistered_baselines(self):
        protocol = json.loads((ROOT / "experiments/konig_transfer_v1/protocol.json").read_text())
        expected = protocol["planned_initial_requests"]
        self.assertEqual(len(expected), 18)
        for item in expected:
            with self.subTest(task=item["task"], mode=item["mode"], seed=item["seed"]):
                config, _, _, _, base = runner.prepare(
                    item["mode"], item["seed"], item["task"], "v2")
                request, allowance = runner.make_request(
                    runner.model.model_name(config), config, base, item["mode"], item["seed"])
                self.assertEqual(runner.digest(request["prompt"].encode()),
                                 item["prompt_sha256"])
                self.assertEqual(runner.digest(json.dumps(request, sort_keys=True).encode()),
                                 item["request_canonical_sha256"])
                self.assertEqual(allowance, item["context_allowance"])
                self.assertEqual(request["options"]["num_predict"], item["output_cap"])

    def test_full_size_guide_fits_every_registered_thinking_context(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "preservation.txt"
            path.write_bytes(b"x" * runner.MAX_PRESERVATION_BYTES)
            for task in ("submatching_projections", "submatching_cover_bound",
                         "expanded_left_cover_bound"):
                with self.subTest(task=task):
                    config, _, _, _, base = runner.prepare(
                        "think", 0, task, "v2", preservation_file=path)
                    request, allowance = runner.make_request(
                        runner.model.model_name(config), config, base, "think", 0)
                    self.assertEqual(request["options"]["num_predict"], 8192)
                    self.assertLess(allowance + 8192, request["options"]["num_ctx"])


if __name__ == "__main__":
    unittest.main()

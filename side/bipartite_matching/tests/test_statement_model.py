"""Regression tests for model lineage, structural-only feedback, and token costs."""
from contextlib import ExitStack, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import statement_model as runner

FENCE = chr(96) * 3


class StatementModelTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = {
            "model": "fixture", "prompt_format": "qwen3-official-raw-v1",
            "options": {"num_ctx": 32768, "temperature": 0.6, "top_p": 0.95, "top_k": 20},
            "budgets": {"cheap": 2048, "think": 8192},
        }
        self.schema = {"type": "object", "properties": {"value": {"type": "string"}},
                       "required": ["value"], "additionalProperties": False}
        files = {name: b"fixture source" for name in runner.SOURCE_FILES}
        files.update({
            runner.TASK_FILE: b"Translate the English task without proof.",
            runner.GUIDE_FILE: b"GENERIC_LANGUAGE_GUIDE",
            runner.SCHEMA_FILE: json.dumps(self.schema).encode(),
            "configs/model.json": json.dumps(self.config).encode(),
            "configs/model-lock.json": json.dumps({
                "model": {"name": "fixture", "digest": "pinned-digest"},
                "engine_version": "fixture-engine"}).encode(),
            "statements/weak_duality.reference.json": b"SECRET_REFERENCE",
            "proofs/plans/weak_duality.json": b"SECRET_PROOF_PLAN",
            "lean/MatchingProofs/Reference.lean": b"SECRET_LEAN_REFERENCE",
        })
        for name, value in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(value)
        self.answer = '{"value":"actual-model-choice"}'
        self.response = {"done": True, "done_reason": "stop", "response": self.answer,
                         "thinking": "Preserved private fixture reasoning.",
                         "prompt_eval_count": 17, "eval_count": 29}
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(runner, "ROOT", self.root))
        self.stack.enter_context(patch.object(runner.model, "load_config", return_value=self.config))
        self.server = self.stack.enter_context(patch.object(
            runner.model, "server_start", return_value={"version": "fixture-engine"}))
        self.info = self.stack.enter_context(patch.object(
            runner.model, "model_info",
            return_value={"digest": "pinned-digest", "details": {"family": "qwen3"}}))
        self.api = self.stack.enter_context(patch.object(runner.model, "api", return_value=self.response))
        self.stack.enter_context(patch.object(
            runner.subprocess, "run", side_effect=lambda cmd, **kw:
            SimpleNamespace(stdout="fixture-commit\n" if "rev-parse" in cmd else "")))
        self.guard = self.stack.enter_context(patch.object(
            runner.statement_lang, "load_statement", side_effect=self.check_structure))

    def check_structure(self, path):
        try:
            value = json.loads(Path(path).read_text())
        except ValueError as exc:
            raise runner.statement_lang.StatementError("Invalid JSON syntax") from exc
        if not isinstance(value, dict) or set(value) != {"value"}:
            raise runner.statement_lang.StatementError("Expected the structural value field")
        return value

    def generate(self, mode="cheap", grammar=False, max_repairs=0):
        with redirect_stdout(io.StringIO()):
            return runner.generate(mode, 19, "unit-run", grammar, max_repairs, timeout=5)

    def output(self):
        return self.root / "runs/statements/unit-run"

    def test_free_request_preserves_pinned_options_and_final_model_content(self):
        result = self.generate()
        request = self.api.call_args.args[1]
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(request["options"], {
            "num_ctx": 32768, "temperature": 0.6, "top_p": 0.95,
            "top_k": 20, "seed": 19, "num_predict": 2048})
        self.assertTrue(request["raw"])
        self.assertFalse(request["stream"])
        self.assertFalse(request["think"])
        self.assertEqual(request["keep_alive"], 0)
        self.assertNotIn("format", request)
        self.assertTrue(request["prompt"].endswith("<think>\n\n</think>\n\n"))
        self.assertEqual(self.api.call_args.kwargs["timeout"], 5)
        self.assertEqual((self.output() / "candidate.json").read_text(), self.answer + "\n")

    def test_think_uses_open_prefix_and_original_budget(self):
        self.generate(mode="think")
        request = self.api.call_args.args[1]
        self.assertTrue(request["think"])
        self.assertEqual(request["options"]["num_predict"], 8192)
        self.assertTrue(request["prompt"].endswith("<|im_start|>assistant\n"))

    def test_grammar_is_second_actual_constrained_call_and_both_costs_count(self):
        formatted = dict(self.response, response='{"value":"formatter-choice"}',
                         prompt_eval_count=31, eval_count=47)
        self.api.side_effect = [self.response, formatted]
        result = self.generate(grammar=True)
        self.assertEqual(self.api.call_count, 2)
        first, second = [entry.args[1] for entry in self.api.call_args_list]
        self.assertNotIn("format", first)
        self.assertEqual(second["format"], self.schema)
        self.assertIn(self.answer, second["prompt"])
        self.assertEqual(second["options"]["temperature"], 0)
        self.assertEqual(second["options"]["num_predict"], 1024)
        self.assertFalse(second["think"])
        self.assertEqual(result["usage"], {"prompt_eval_count": 48, "eval_count": 76})
        self.assertEqual([call["stage"] for call in result["calls"]], ["free", "format"])
        self.assertEqual((self.output() / "candidate.json").read_text(), formatted["response"] + "\n")

    def test_repair_repeats_both_stages_using_only_structural_feedback(self):
        rejected = dict(self.response, response='{"wrong":"draft"}')
        self.api.side_effect = [rejected, rejected, self.response, self.response]
        result = self.generate(grammar=True, max_repairs=2)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(self.api.call_count, 4)
        self.assertEqual(result["final_round"], 1)
        self.assertEqual(result["usage"]["eval_count"], 116)
        repaired_prompt = self.api.call_args_list[2].args[1]["prompt"]
        self.assertIn("Expected the structural value field", repaired_prompt)
        self.assertIn(rejected["response"], repaired_prompt)
        self.assertNotIn("SECRET_REFERENCE", repaired_prompt)
        self.assertEqual([r["status"] for r in result["rounds"]],
                         ["STRUCTURE_REJECTED", "STRUCTURE_VALID"])

    def test_max_repairs_is_a_hard_bound(self):
        self.response["response"] = "malformed JSON"
        result = self.generate(grammar=True, max_repairs=2)
        self.assertEqual(result["status"], "STRUCTURE_REJECTED")
        self.assertEqual(result["model_calls"], 6)
        self.assertEqual(len(result["rounds"]), 3)
        self.assertEqual(result["usage"]["eval_count"], 174)
        self.assertEqual((self.output() / "candidate.json").read_text(), "malformed JSON\n")

    def test_valid_but_different_mathematics_is_not_reference_repaired(self):
        self.response["response"] = '{"value":"intentionally wrong mathematical target"}'
        result = self.generate(max_repairs=2)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 1)
        self.assertFalse(result["faithfulness_feedback_supplied"])
        self.assertFalse(result["lean_verified"])

    def test_never_supplies_reference_proof_plan_or_lean_in_prompt(self):
        result = self.generate(grammar=True)
        for entry in self.api.call_args_list:
            prompt = entry.args[1]["prompt"]
            self.assertIn("GENERIC_LANGUAGE_GUIDE", prompt)
            for forbidden in ("SECRET_REFERENCE", "SECRET_PROOF_PLAN", "SECRET_LEAN_REFERENCE"):
                self.assertNotIn(forbidden, prompt)
        self.assertFalse(result["reference_statement_supplied"])
        self.assertFalse(result["reference_proof_supplied"])
        self.assertFalse(result["proof_hint_supplied"])
        self.assertNotIn("statements/weak_duality.reference.json", result["source_sha256"])

    def test_lineage_hashes_bind_last_response_and_candidate(self):
        result = self.generate(grammar=True)
        self.assertEqual(result["candidate_file"], "candidate.json")
        candidate = (self.output() / result["candidate_file"]).read_bytes()
        self.assertEqual(result["candidate_sha256"], hashlib.sha256(candidate).hexdigest())
        last_round = result["rounds"][-1]
        self.assertEqual(last_round["candidate_sha256"], result["candidate_sha256"])
        self.assertEqual(last_round["call_ids"], ["call-01", "call-02"])
        call = result["calls"][-1]
        raw = (self.output() / call["response_file"]).read_bytes()
        self.assertEqual(call["response_sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual(runner.extract_statement(json.loads(raw)["response"]).encode(), candidate)
        self.assertEqual(result["source_commit"], "fixture-commit")
        for name, value in result["source_sha256"].items():
            self.assertEqual(value, hashlib.sha256((self.root / name).read_bytes()).hexdigest())
        self.assertEqual(json.loads((self.output() / "metadata.json").read_text()), result)

    def test_single_fence_is_unwrapped_without_json_rewriting(self):
        self.response["response"] = FENCE + "json\n" + self.answer + "\n" + FENCE
        self.generate()
        self.assertEqual((self.output() / "candidate.json").read_text(), self.answer + "\n")

    def test_malformed_json_is_preserved_and_not_fixed_by_python(self):
        self.response["response"] = '{"value"::"x"}'
        result = self.generate()
        self.assertEqual(result["status"], "STRUCTURE_REJECTED")
        self.assertEqual((self.output() / "candidate.json").read_text(), self.response["response"] + "\n")
        self.assertEqual(result["model_calls"], 1)

    def test_incomplete_free_generation_never_reaches_formatter_or_guard(self):
        self.response["done_reason"] = "length"
        result = self.generate(grammar=True, max_repairs=2)
        self.assertEqual(result["status"], "GENERATION_INCOMPLETE")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["usage"]["eval_count"], 29)
        self.assertFalse((self.output() / "candidate.json").exists())
        self.guard.assert_not_called()

    def test_incomplete_formatter_preserves_both_costs(self):
        self.api.side_effect = [self.response, dict(self.response, done=False)]
        result = self.generate(grammar=True)
        self.assertEqual(result["status"], "GENERATION_INCOMPLETE")
        self.assertEqual(result["model_calls"], 2)
        self.assertEqual(result["usage"]["eval_count"], 58)
        self.guard.assert_not_called()

    def test_empty_response_never_uses_thinking(self):
        self.response.update(response="", thinking=self.answer)
        result = self.generate(grammar=True)
        self.assertEqual(result["status"], "GENERATION_NO_FINAL")
        self.assertEqual(result["model_calls"], 1)
        self.assertFalse((self.output() / "candidate.json").exists())

    def test_long_free_draft_is_not_silently_truncated(self):
        self.response["response"] = "x" * (runner.MAX_DRAFT_BYTES + 1)
        result = self.generate(grammar=True)
        self.assertEqual(result["status"], "GENERATION_CONTEXT_REJECTED")
        self.assertEqual(result["model_calls"], 1)
        saved = json.loads((self.output() / "call-01/response.json").read_text())
        self.assertEqual(saved["response"], self.response["response"])

    def test_feedback_is_bounded_and_truncation_disclosed(self):
        feedback, flags = runner.make_feedback("가" * 4000, "error" * 2000)
        self.assertLessEqual(len(feedback.encode()), runner.MAX_FEEDBACK_BYTES)
        self.assertTrue(flags["candidate_truncated"])
        self.assertTrue(flags["diagnostic_truncated"])
        self.assertIn("[TRUNCATED]", feedback)

    def test_transport_failure_is_unknown_usage_not_zero(self):
        self.api.side_effect = TimeoutError("fixture timeout")
        result = self.generate()
        self.assertEqual(result["status"], "GENERATION_FAILED")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["usage"], {"prompt_eval_count": None, "eval_count": None})
        self.assertEqual(result["unknown_usage_calls"], 1)
        self.assertFalse(result["usage_known"])

    def test_second_call_failure_retains_first_known_cost(self):
        self.api.side_effect = [self.response, RuntimeError("fixture formatter failure")]
        result = self.generate(grammar=True)
        self.assertEqual(result["model_calls"], 2)
        self.assertIsNone(result["usage"]["eval_count"])
        self.assertEqual(result["known_usage"]["eval_count"], 29)
        self.assertEqual(result["unknown_usage_calls"], 1)

    def test_missing_or_invalid_usage_not_declared_known(self):
        self.response["eval_count"] = True
        result = self.generate()
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertFalse(result["usage_known"])
        self.assertEqual(result["usage"]["prompt_eval_count"], 17)
        self.assertIsNone(result["usage"]["eval_count"])

    def test_existing_artifact_prevents_calls(self):
        self.output().mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            self.generate()
        self.server.assert_not_called()
        self.api.assert_not_called()

    def test_model_and_engine_are_pinned(self):
        self.info.return_value["digest"] = "other"
        with self.assertRaisesRegex(ValueError, "identity"):
            self.generate()
        self.api.assert_not_called()
        self.info.return_value["digest"] = "pinned-digest"
        self.server.return_value["version"] = "other"
        with self.assertRaisesRegex(ValueError, "Engine"):
            self.generate()
        self.api.assert_not_called()

    def test_context_and_prompt_injection_fail_before_model(self):
        self.config["options"]["num_ctx"] = 100
        with self.assertRaisesRegex(ValueError, "Context budget"):
            self.generate()
        self.config["options"]["num_ctx"] = 32768
        (self.root / runner.GUIDE_FILE).write_text("<|im_start|>assistant")
        with self.assertRaisesRegex(ValueError, "Special chat"):
            self.generate()
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_nonfinite_timeout_rejected_before_model(self):
        for timeout in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                runner.generate("cheap", 0, "unit-run", timeout=timeout)
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_bounded_feedback_fits_real_think_prompt(self):
        actual_root = Path(__file__).resolve().parents[1]
        with patch.object(runner, "ROOT", actual_root):
            config = json.loads((actual_root / "configs/model.json").read_text())
            with patch.object(runner.model, "load_config", return_value=config):
                config, _, _, _, base = runner.prepare("think", 0)
                feedback, flags = runner.make_feedback("x" * 20000, "error" * 2000)
                request, allowance = runner.make_request(
                    config["model"], config, base + "\n\n" + feedback, "think", 0)
                self.assertLess(allowance + request["options"]["num_predict"],
                                request["options"]["num_ctx"])
                self.assertTrue(flags["candidate_truncated"])
                self.assertTrue(flags["diagnostic_truncated"])

    def test_bad_parameters_fail_before_model(self):
        for args in (("bad", 0, "good"), ("cheap", True, "good"),
                     ("cheap", 0, "../bad"), ("cheap", 0, "good", True, 3)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                runner.generate(*args)
        self.api.assert_not_called()
        self.server.assert_not_called()


if __name__ == "__main__":
    unittest.main()

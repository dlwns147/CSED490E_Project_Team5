"""CPU-only controls for bounded structural-error continuation.

Inference, runtime startup and Git are mocked. Real v2 parsing and the unchanged
pipeline candidate binder are used; no model, server, or Lean is executed.
"""
from contextlib import ExitStack, redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB / "scripts"))
import statement_model as sm
import statement_repair as repair
import statement_pipeline as pipeline
import statement_lang
import run_statement_repair_comparison as repair_comparison


class StatementRepairTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in sm.source_files("weak_duality", "v2"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((LAB / name).read_bytes())
        (self.root / "scripts/statement_repair.py").write_bytes(
            (LAB / "scripts/statement_repair.py").read_bytes())
        for name in ("statements/weak_duality.reference.json",
                     "proofs/plans/weak_duality.json",
                     "lean/MatchingProofs/Reference.lean"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("SECRET_REFERENCE_MUST_NOT_BE_READ")
        self.config = json.loads((self.root / "configs/model.json").read_text())
        self.lock = json.loads((self.root / "configs/model-lock.json").read_text())
        self.valid = {
            "schema_version": 2,
            "symbols": [{"name": "E", "type": "edges"}, {"name": "M", "type": "edges"},
                        {"name": "CL", "type": "left"}, {"name": "CR", "type": "right"}],
            "assumptions": [{"predicate": "matching", "edges": "E", "matching": "M"},
                            {"predicate": "cover", "edges": "E", "left": "CL", "right": "CR"}],
            "goal": {"relation": "le", "left": ["M"], "right": ["CL", "CR"]},
        }
        self.invalid = deepcopy(self.valid)
        self.invalid["goal"] = {"predicate": "card_le", "left": ["M"], "right": ["CL", "CR"]}
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(sm, "ROOT", self.root))
        self.stack.enter_context(patch.object(repair, "ROOT", self.root))
        self.stack.enter_context(patch.object(sm.model, "load_config", return_value=self.config))
        self.server = self.stack.enter_context(patch.object(
            sm.model, "server_start", return_value={"version": self.lock["engine_version"]}))
        self.info = self.stack.enter_context(patch.object(
            sm.model, "model_info",
            return_value={"digest": self.lock["model"]["digest"],
                          "details": {"family": "qwen3"}}))
        self.api = self.stack.enter_context(patch.object(sm.model, "api"))
        self.stack.enter_context(patch.object(
            sm.subprocess, "run", side_effect=lambda cmd, **kw:
            SimpleNamespace(stdout="fixture-commit\n" if "rev-parse" in cmd else "")))

    def response(self, value=None, input_tokens=31, output_tokens=47, **changes):
        answer = json.dumps(self.valid if value is None else value)
        return {"done": True, "done_reason": "stop", "response": answer,
                "thinking": "Fixture reasoning retained in the response artifact.",
                "prompt_eval_count": input_tokens, "eval_count": output_tokens, **changes}

    def baseline(self, mode="cheap", valid=False, answer=None):
        self.api.return_value = self.response(
            self.valid if valid else self.invalid, input_tokens=17, output_tokens=29,
            **({"response": answer} if answer is not None else {}))
        with redirect_stdout(io.StringIO()):
            result = sm.generate(mode, 2, "initial", timeout=5,
                                 task="weak_duality", language_version="v2")
        self.initial_metadata = deepcopy(result)
        self.initial_path = self.root / "runs/statements/initial"
        self.initial_snapshot = {
            str(f.relative_to(self.initial_path)): f.read_bytes()
            for f in self.initial_path.rglob("*") if f.is_file()
        }
        self.api.reset_mock()
        self.api.side_effect = None
        self.api.return_value = self.response()
        self.server.reset_mock()
        self.info.reset_mock()
        return result

    def continuation(self, max_repairs=3, run_id="continued", timeout=5):
        with redirect_stdout(io.StringIO()):
            return repair.continue_generation("initial", run_id,
                                              max_repairs=max_repairs, timeout=timeout)

    def output(self):
        return self.root / "runs/statements/continued"

    def assert_original_unchanged(self):
        after = {str(f.relative_to(self.initial_path)): f.read_bytes()
                 for f in self.initial_path.rglob("*") if f.is_file()}
        self.assertEqual(after, self.initial_snapshot)

    def test_one_repair_uses_actual_error_preserves_settings_and_binds_final_response(self):
        initial = self.baseline(mode="think")
        result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 2)
        self.assertEqual(result["incremental_model_calls"], 1)
        self.assertEqual(result["usage"], {"prompt_eval_count": 48, "eval_count": 76})
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 31, "eval_count": 47})
        request = self.api.call_args.args[1]
        self.assertEqual(request["options"], {
            **self.config["options"], "seed": 2, "num_predict": 8192})
        self.assertTrue(request["think"])
        self.assertNotIn("format", request)
        self.assertIn(initial["error"], request["prompt"])
        self.assertIn(json.dumps(self.invalid), request["prompt"])
        self.assertNotIn(sm.EXAMPLES_HEADER, request["prompt"])
        self.assertNotIn("SECRET_REFERENCE_MUST_NOT_BE_READ", request["prompt"])
        self.assertFalse(result["translation_examples_supplied"])
        self.assertFalse(result["faithfulness_feedback_supplied"])
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(self.valid)).encode())
        row = repair_comparison.row_from_metadata({"mode": "think", "seed": 2}, result)
        self.assertEqual((row["model_calls"], row["incremental_model_calls"]), (2, 1))
        self.assertEqual((row["output_tokens"], row["incremental_output_tokens"]), (76, 47))
        self.assert_original_unchanged()

    def test_three_new_repairs_is_a_hard_bound_with_initial_cost_counted_once(self):
        self.baseline()
        self.api.return_value = self.response(self.invalid)
        result = self.continuation(max_repairs=3)
        self.assertEqual(self.api.call_count, 3)
        self.assertEqual(result["status"], "STRUCTURE_REJECTED")
        self.assertEqual(result["model_calls"], 4)
        self.assertEqual(result["incremental_model_calls"], 3)
        self.assertEqual(result["usage"], {"prompt_eval_count": 110, "eval_count": 170})
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 93, "eval_count": 141})
        self.assertEqual(len(result["calls"]), 4)
        self.assertEqual(len(result["rounds"]), 4)
        self.assert_original_unchanged()

    def test_stop_at_structurally_valid_but_wrong_statement_without_semantic_feedback(self):
        self.baseline()
        wrong = deepcopy(self.valid)
        wrong["assumptions"][0]["edges"] = "M"
        self.api.side_effect = [self.response(wrong), self.response()]
        with patch.object(statement_lang, "audit_statement",
                          side_effect=AssertionError("Offline audit must not run in repair")):
            result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertFalse(statement_lang.audit_statement(wrong, task="weak_duality")["faithful"])
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(wrong)).encode())

    def test_initially_structure_valid_uses_zero_new_calls_and_keeps_bindable_lineage(self):
        initial = self.baseline(valid=True)
        result = self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()
        self.info.assert_not_called()
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["incremental_model_calls"], 0)
        self.assertEqual(result["usage"], initial["usage"])
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 0, "eval_count": 0})
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         (self.initial_path / "candidate.json").read_bytes())
        self.assert_original_unchanged()

    def test_token_limited_repair_stops_and_preserves_all_paid_tokens(self):
        self.baseline(mode="think")
        self.api.return_value = self.response(
            output_tokens=8192, response="", done_reason="length")
        result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "GENERATION_INCOMPLETE")
        self.assertEqual(result["usage"]["eval_count"], 29 + 8192)
        self.assertEqual(result["incremental_usage"]["eval_count"], 8192)
        with self.assertRaises(ValueError):
            pipeline._bind_candidate(self.output(), result)

    def test_transport_failure_is_unknown_with_initial_known_cost_retained(self):
        self.baseline()
        self.api.side_effect = TimeoutError("Fixture transport failure")
        result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "GENERATION_FAILED")
        self.assertEqual(result["model_calls"], 2)
        self.assertEqual(result["incremental_model_calls"], 1)
        self.assertIsNone(result["usage"]["eval_count"])
        self.assertIsNone(result["incremental_usage"]["eval_count"])
        self.assertEqual(result["known_usage"]["eval_count"], 29)
        self.assertEqual(result["incremental_known_usage"]["eval_count"], 0)
        self.assertFalse(result["usage_known"])
        self.assertFalse(result["incremental_usage_known"])

    def test_earlier_failed_repair_costs_and_last_actual_error_are_retained(self):
        self.baseline()
        next_invalid = deepcopy(self.valid)
        del next_invalid["assumptions"][0]["matching"]
        self.api.side_effect = [self.response(next_invalid), self.response(output_tokens=53)]
        result = self.continuation()
        self.assertEqual(self.api.call_count, 2)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["usage"], {"prompt_eval_count": 79, "eval_count": 129})
        second = self.api.call_args_list[1].args[1]["prompt"]
        self.assertIn(json.dumps(next_invalid), second)
        self.assertIn("Assumption requires exactly: edges, matching, predicate.", second)
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(self.valid)).encode())

    def test_initial_artifact_tampering_is_rejected_before_new_model_process(self):
        self.baseline()
        edits = {
            "candidate.json": lambda raw: raw + b"tampered",
            "call-01/request.json": lambda raw: json.dumps({
                **json.loads(raw), "options": {
                    **json.loads(raw)["options"], "seed": 999}}).encode(),
            "call-01/response.json": lambda raw: json.dumps({
                **json.loads(raw), "response": json.dumps(self.valid)}).encode(),
            "metadata.json": lambda raw: json.dumps({
                **json.loads(raw), "usage": {"prompt_eval_count": 1, "eval_count": 1}}).encode(),
        }
        for relative, edit in edits.items():
            with self.subTest(relative=relative):
                path = self.initial_path / relative
                original = path.read_bytes()
                path.write_bytes(edit(original))
                with self.assertRaises((ValueError, RuntimeError)):
                    self.continuation()
                path.write_bytes(original)
                self.api.assert_not_called()
                self.server.assert_not_called()
        self.assert_original_unchanged()

    def test_changed_live_task_or_config_is_rejected_before_new_model_process(self):
        self.baseline()
        guide = self.root / "prompts/statement_language_v2.txt"
        original = guide.read_bytes()
        guide.write_bytes(original + b"\nChanged guidance")
        with self.assertRaises((ValueError, RuntimeError)):
            self.continuation()
        guide.write_bytes(original)
        self.config["options"]["temperature"] = 0.7
        with self.assertRaises((ValueError, RuntimeError)):
            self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_invalid_bounds_and_existing_run_reject_without_model(self):
        self.baseline()
        for value in (-1, 4, True, 1.5):
            with self.subTest(max_repairs=value), self.assertRaises(ValueError):
                self.continuation(max_repairs=value)
        for timeout in (0, float("nan"), float("inf")):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                self.continuation(timeout=timeout)
        self.output().mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_feedback_clipping_is_disclosed_and_fits_real_thinking_context(self):
        self.baseline(mode="think", answer="x" * 3000)
        result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        request = self.api.call_args.args[1]
        self.assertIn("[TRUNCATED]", request["prompt"])
        feedback_files = [self.output() / r["feedback_file"]
                          for r in result["rounds"] if "feedback_file" in r]
        self.assertTrue(feedback_files)
        self.assertTrue(any("[TRUNCATED]" in f.read_text() for f in feedback_files))
        encoded_metadata = json.dumps(result)
        self.assertIn('"candidate_truncated": true', encoded_metadata)
        self.assertLess(len(request["prompt"].encode()) + 512 + 8192,
                        request["options"]["num_ctx"])
        self.assert_original_unchanged()


class StatementRepairComparisonTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = json.loads((LAB / "configs/model.json").read_text())
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(repair_comparison, "ROOT", self.root))
        self.stack.enter_context(patch.object(
            repair_comparison.model, "load_config", return_value=self.config))
        self.preflight = self.stack.enter_context(patch.object(
            repair_comparison.statement_repair, "validate_initial",
            side_effect=lambda initial: {"metadata": json.loads(
                (self.root / "runs/statements" / initial / "metadata.json").read_text())}))
        self.protocol = {
            "run_id": "repair-comparison-fixture", "task": "weak_duality",
            "language_version": "v2", "audit_policy": "unused_symbols_v2",
            "max_repairs": 3, "max_new_model_calls": 15,
            "max_new_output_tokens": 67584, "trials": [],
        }
        for mode in ("cheap", "think"):
            for seed in (0, 1, 2):
                initial = f"initial-{mode}-{seed}"
                eligible = (mode, seed) != ("think", 2)
                self.protocol["trials"].append({
                    "run_id": f"repair-{mode}-{seed}", "initial_generation_id": initial,
                    "mode": mode, "seed": seed, "repair_eligible": eligible,
                })
                path = self.root / "runs/statements" / initial / "metadata.json"
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps({
                    "task_id": "weak_duality", "language_version": "v2",
                    "mode": mode, "seed": seed, "model_calls": 1, "grammar": False,
                    "max_repairs": 0, "translation_examples_supplied": False,
                    "status": "STRUCTURE_REJECTED" if eligible else "STRUCTURE_VALID",
                }))

    def row(self, mode="cheap", calls=2, new_calls=1, input_tokens=48,
            output_tokens=76, new_input=31, new_output=47, accepted=True):
        return {
            "route": "structural_repair", "mode": mode, "accepted": accepted,
            "model_calls": calls, "input_tokens": input_tokens, "output_tokens": output_tokens,
            "usage_known": True, "incremental_model_calls": new_calls,
            "incremental_input_tokens": new_input, "incremental_output_tokens": new_output,
            "incremental_usage_known": True,
        }

    def test_aggregate_separates_cumulative_from_new_calls_and_costs(self):
        rows = [
            self.row(),
            self.row(mode="think", calls=1, new_calls=0, input_tokens=17,
                     output_tokens=29, new_input=0, new_output=0, accepted=False),
            self.row(mode="think", calls=4, new_calls=3, input_tokens=110,
                     output_tokens=170, new_input=93, new_output=141),
        ]
        result = repair_comparison.aggregate(rows)
        self.assertEqual(result["totals"]["trajectories"], 3)
        self.assertEqual(result["totals"]["accepted"], 2)
        self.assertEqual(result["totals"]["model_calls"], 7)
        self.assertEqual(result["totals"]["input_tokens"], 175)
        self.assertEqual(result["totals"]["output_tokens"], 275)
        self.assertEqual(result["incremental_totals"]["model_calls"], 4)
        self.assertEqual(result["incremental_totals"]["input_tokens"], 124)
        self.assertEqual(result["incremental_totals"]["output_tokens"], 188)
        by_mode = {row["mode"]: row for row in result["incremental_by_mode"]}
        self.assertEqual(by_mode["cheap"]["output_tokens"], 47)
        self.assertEqual(by_mode["think"]["output_tokens"], 141)
        self.assertTrue(result["incremental_totals"]["usage_known"])

    def test_aggregate_preserves_unknown_usage_and_known_partial_cost(self):
        partial = self.row(mode="think", calls=3, new_calls=2, accepted=False,
                           input_tokens=None, output_tokens=None,
                           new_input=None, new_output=None)
        partial.update(usage_known=False, incremental_usage_known=False,
                       known_input_tokens=48, known_output_tokens=76,
                       known_incremental_input_tokens=31,
                       known_incremental_output_tokens=47)
        result = repair_comparison.aggregate([self.row(), partial])
        self.assertEqual(result["totals"]["model_calls"], 5)
        self.assertEqual(result["incremental_totals"]["model_calls"], 3)
        self.assertIsNone(result["totals"]["input_tokens"])
        self.assertIsNone(result["totals"]["output_tokens"])
        self.assertEqual(result["totals"]["known_output_tokens"], 152)
        self.assertFalse(result["totals"]["usage_known"])
        self.assertIsNone(result["incremental_totals"]["input_tokens"])
        self.assertIsNone(result["incremental_totals"]["output_tokens"])
        self.assertEqual(result["incremental_totals"]["known_input_tokens"], 62)
        self.assertEqual(result["incremental_totals"]["known_output_tokens"], 94)
        self.assertFalse(result["incremental_totals"]["usage_known"])

    def test_protocol_registers_all_six_initials_but_only_five_repair_trajectories(self):
        self.assertEqual(repair_comparison.validate_protocol(self.protocol), (15, 67584))
        self.assertEqual(len(self.protocol["trials"]), 6)
        self.assertFalse(self.protocol["trials"][-1]["repair_eligible"])
        self.assertEqual([c.args[0] for c in self.preflight.call_args_list],
                         [t["initial_generation_id"] for t in self.protocol["trials"]])

    def test_protocol_rejects_duplicate_mode_seed_even_with_distinct_initial_ids(self):
        self.protocol["trials"][1]["seed"] = 0
        path = self.root / "runs/statements/initial-cheap-1/metadata.json"
        meta = json.loads(path.read_text())
        meta["seed"] = 0
        path.write_text(json.dumps(meta))
        with self.assertRaisesRegex(ValueError, "Missing paired"):
            repair_comparison.validate_protocol(self.protocol)

    def test_protocol_rejects_duplicates_semantic_eligibility_and_wrong_bounds(self):
        mutations = [
            lambda p: p["trials"][1].update(initial_generation_id="initial-cheap-0"),
            lambda p: p["trials"][1].update(run_id="repair-cheap-0"),
            lambda p: p["trials"].pop(),
            lambda p: p["trials"][-1].update(repair_eligible=True),
            lambda p: p.update(max_new_model_calls=18),
            lambda p: p.update(max_new_output_tokens=67585),
            lambda p: p.update(max_repairs=4),
        ]
        for number, mutate in enumerate(mutations):
            protocol = deepcopy(self.protocol)
            mutate(protocol)
            with self.subTest(case=number), self.assertRaises(ValueError):
                repair_comparison.validate_protocol(protocol)


if __name__ == "__main__":
    unittest.main()

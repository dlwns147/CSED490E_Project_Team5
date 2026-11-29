"""CPU-only controls for fresh, feedback-free statement resampling.

Reuse the existing frozen-baseline fixture, mock inference/runtime startup, and
exercise real v2 parsing and unchanged final-response binding. No real model
process, Lean invocation, or external service is used.
"""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
import unittest
from unittest.mock import patch

import test_statement_repair as fixtures

sm = fixtures.sm
pipeline = fixtures.pipeline
statement_lang = fixtures.statement_lang
import statement_resample as resample
import run_statement_resample_comparison as resample_comparison


class StatementResampleTests(unittest.TestCase):
    response = fixtures.StatementRepairTests.response
    baseline = fixtures.StatementRepairTests.baseline
    output = fixtures.StatementRepairTests.output
    assert_original_unchanged = fixtures.StatementRepairTests.assert_original_unchanged

    def setUp(self):
        fixtures.StatementRepairTests.setUp(self)
        self.stack.enter_context(patch.object(resample, "ROOT", self.root))
        (self.root / "scripts/statement_resample.py").write_bytes(
            (fixtures.LAB / "scripts/statement_resample.py").read_bytes())

    def continuation(self, max_resamples=3, run_id="continued", timeout=5):
        with redirect_stdout(io.StringIO()):
            return resample.continue_generation(
                "initial", run_id, max_resamples=max_resamples, timeout=timeout)

    def original_request(self):
        return json.loads((self.initial_path / "call-01/request.json").read_text())

    def test_fresh_request_is_exact_original_except_sampling_seed_and_binds_response(self):
        initial = self.baseline(mode="think")
        result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        request = self.api.call_args.args[1]
        expected = self.original_request()
        expected["options"]["seed"] = 1021
        self.assertEqual(request, expected)
        self.assertNotIn(initial["error"], request["prompt"])
        self.assertNotIn(json.dumps(self.invalid), request["prompt"])
        self.assertNotIn("SECRET_REFERENCE_MUST_NOT_BE_READ", request["prompt"])
        self.assertNotIn(sm.EXAMPLES_HEADER, request["prompt"])
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["seed"], 2)
        self.assertEqual(result["rounds"][1]["sampling_seed"], 1021)
        self.assertEqual(result["calls"][1]["sampling_seed"], 1021)
        self.assertEqual(result["calls"][1]["stage"], "resample")
        self.assertEqual(result["usage"], {"prompt_eval_count": 48, "eval_count": 76})
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 31, "eval_count": 47})
        self.assertFalse(result["translation_examples_supplied"])
        self.assertFalse(result["faithfulness_feedback_supplied"])
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(self.valid)).encode())
        self.assert_original_unchanged()

    def test_three_new_samples_use_distinct_seeds_and_preserve_initial_cost_once(self):
        self.baseline()
        self.api.return_value = self.response(self.invalid)
        with patch.object(sm, "make_feedback",
                          side_effect=AssertionError("Fresh samples must never build feedback")):
            result = self.continuation()
        self.assertEqual(self.api.call_count, 3)
        self.assertEqual(result["status"], "STRUCTURE_REJECTED")
        self.assertEqual(result["stop_reason"], "RESAMPLE_BUDGET_EXHAUSTED")
        self.assertEqual(result["model_calls"], 4)
        self.assertEqual(result["incremental_model_calls"], 3)
        self.assertEqual(result["usage"], {"prompt_eval_count": 110, "eval_count": 170})
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 93, "eval_count": 141})
        original = self.original_request()
        seeds = []
        for item in self.api.call_args_list:
            request = item.args[1]
            seeds.append(request["options"]["seed"])
            expected = deepcopy(original)
            expected["options"]["seed"] = seeds[-1]
            self.assertEqual(request, expected)
        self.assertEqual(seeds, [1021, 1022, 1023])
        self.assertFalse(list(self.output().glob("*feedback*")))
        for row in result["rounds"][1:]:
            self.assertNotIn("feedback_file", row)
            self.assertNotIn("structural_feedback", row)
        self.assert_original_unchanged()

    def test_stop_at_first_valid_even_if_wrong_without_offline_audit_or_feedback(self):
        self.baseline()
        wrong = deepcopy(self.valid)
        wrong["assumptions"][0]["edges"] = "M"
        self.api.side_effect = [self.response(wrong), self.response()]
        with patch.object(statement_lang, "audit_statement",
                          side_effect=AssertionError("Semantic audit cannot select more samples")):
            result = self.continuation()
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["stop_reason"], "STRUCTURE_VALID")
        self.assertFalse(statement_lang.audit_statement(wrong, task="weak_duality")["faithful"])
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(wrong)).encode())

    def test_initially_valid_statement_has_zero_new_calls_and_same_candidate(self):
        initial = self.baseline(valid=True)
        result = self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()
        self.info.assert_not_called()
        self.assertEqual(result["stop_reason"], "INITIAL_STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["incremental_model_calls"], 0)
        self.assertEqual(result["usage"], initial["usage"])
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 0, "eval_count": 0})
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         (self.initial_path / "candidate.json").read_bytes())
        self.assert_original_unchanged()

    def test_second_sample_keeps_base_prompt_and_accounts_for_first_failure(self):
        self.baseline()
        next_invalid = deepcopy(self.valid)
        del next_invalid["assumptions"][0]["matching"]
        self.api.side_effect = [self.response(next_invalid), self.response(output_tokens=53)]
        result = self.continuation()
        self.assertEqual(self.api.call_count, 2)
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["usage"], {"prompt_eval_count": 79, "eval_count": 129})
        request = self.api.call_args_list[1].args[1]
        expected = self.original_request()
        expected["options"]["seed"] = 1022
        self.assertEqual(request, expected)
        self.assertNotIn(json.dumps(next_invalid), request["prompt"])
        self.assertNotIn("Assumption requires exactly:", request["prompt"])
        self.assertEqual(pipeline._bind_candidate(self.output(), result),
                         sm.extract_statement(json.dumps(self.valid)).encode())

    def test_incomplete_or_no_final_stops_and_retains_tokens_without_thinking_extraction(self):
        self.baseline(mode="think")
        cases = [
            ("length", self.response(output_tokens=8192, response="", done_reason="length"),
             "GENERATION_INCOMPLETE", 8192),
            ("no-final", self.response(output_tokens=400, response=""),
             "GENERATION_NO_FINAL", 400),
        ]
        for name, response, status, output in cases:
            with self.subTest(case=name):
                self.api.reset_mock()
                self.api.return_value = response
                result = self.continuation(run_id=name)
                self.assertEqual(self.api.call_count, 1)
                self.assertEqual(result["status"], status)
                self.assertEqual(result["usage"]["eval_count"], 29 + output)
                self.assertEqual(result["incremental_usage"]["eval_count"], output)
                with self.assertRaises(ValueError):
                    pipeline._bind_candidate(self.root / "runs/statements" / name, result)
        self.assert_original_unchanged()

    def test_transport_failure_retains_known_initial_cost_and_unknown_new_usage(self):
        self.baseline()
        self.api.side_effect = TimeoutError("Fixture transport timeout")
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

    def test_changed_initial_request_is_rejected_before_model_start(self):
        self.baseline()
        path = self.initial_path / "call-01/request.json"
        original = path.read_bytes()
        request = json.loads(original)
        request["options"]["seed"] = 99
        path.write_text(json.dumps(request))
        with self.assertRaises(ValueError):
            self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()
        path.write_bytes(original)
        self.assert_original_unchanged()

    def test_invalid_bounds_or_existing_run_do_not_start_model(self):
        self.baseline()
        for bound in (-1, 0, 4, True, 1.5):
            with self.subTest(bound=bound), self.assertRaises(ValueError):
                self.continuation(max_resamples=bound)
        for timeout in (0, float("nan"), float("inf")):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                self.continuation(timeout=timeout)
        self.output().mkdir(parents=True)
        with self.assertRaises(FileExistsError):
            self.continuation()
        self.api.assert_not_called()
        self.server.assert_not_called()

    def test_preregistered_sampling_seed_schedule_is_distinct_and_validated(self):
        seeds = [resample.sampling_seed(seed, number)
                 for seed in (0, 1, 2) for number in (1, 2, 3)]
        self.assertEqual(seeds, [1001, 1002, 1003, 1011, 1012, 1013, 1021, 1022, 1023])
        self.assertEqual(len(set(seeds)), 9)
        for seed, number in [(-1, 1), (3, 1), (True, 1), (1.0, 1),
                             (0, 0), (0, 4), (0, True), (0, 1.5)]:
            with self.subTest(seed=seed, number=number), self.assertRaises(ValueError):
                resample.sampling_seed(seed, number)


class StatementResampleComparisonTests(unittest.TestCase):
    """Reuse fixture methods without inheriting controller tests twice."""
    setUp = StatementResampleTests.setUp
    response = StatementResampleTests.response
    baseline = StatementResampleTests.baseline
    output = StatementResampleTests.output
    assert_original_unchanged = StatementResampleTests.assert_original_unchanged
    continuation = StatementResampleTests.continuation
    original_request = StatementResampleTests.original_request

    def test_historical_prefix_excludes_later_success_and_its_cost(self):
        self.baseline()
        self.api.side_effect = [self.response(self.invalid), self.response(output_tokens=53)]
        meta = self.continuation()
        row = resample_comparison.row_from_metadata({"mode": "cheap", "seed": 2}, meta)
        row.update(status="ACCEPTED", accepted=True, structure_valid=True,
                   faithful=True, pipeline_report_sha256="later-report", search={"status": "FOUND"})
        before = deepcopy(meta)
        prefix = resample_comparison.historical_prefix(meta, row, 1)
        self.assertFalse(prefix["accepted"])
        self.assertFalse(prefix["faithful"])
        self.assertFalse(prefix["structure_valid"])
        self.assertEqual(prefix["status"], "TRANSLATION_REJECTED")
        self.assertEqual(prefix["model_calls"], 2)
        self.assertEqual(prefix["incremental_model_calls"], 1)
        self.assertEqual((prefix["input_tokens"], prefix["output_tokens"]), (48, 76))
        self.assertEqual((prefix["incremental_input_tokens"], prefix["incremental_output_tokens"]), (31, 47))
        self.assertEqual(prefix["actual_fresh_seeds"], [1021])
        self.assertEqual(prefix["candidate_sha256"], meta["rounds"][1]["candidate_sha256"])
        self.assertIsNone(prefix["pipeline_report_sha256"])
        self.assertIsNone(prefix["search"])
        self.assertEqual(meta, before)

    def test_historical_zero_call_prefix_contains_only_initial_cost(self):
        self.baseline()
        meta = self.continuation()
        row = resample_comparison.row_from_metadata({"mode": "cheap", "seed": 2}, meta)
        row.update(status="ACCEPTED", accepted=True)
        prefix = resample_comparison.historical_prefix(meta, row, 0)
        self.assertFalse(prefix["accepted"])
        self.assertEqual(prefix["model_calls"], 1)
        self.assertEqual(prefix["incremental_model_calls"], 0)
        self.assertEqual((prefix["input_tokens"], prefix["output_tokens"]), (17, 29))
        self.assertEqual((prefix["incremental_input_tokens"], prefix["incremental_output_tokens"]), (0, 0))
        self.assertEqual(prefix["actual_fresh_seeds"], [])

    def test_stopped_trajectory_fitting_historical_cap_keeps_observed_outcome_and_cost(self):
        self.baseline()
        meta = self.continuation()
        row = resample_comparison.row_from_metadata({"mode": "cheap", "seed": 2}, meta)
        row.update(status="ACCEPTED", accepted=True, faithful=True,
                   pipeline_report_sha256="actual-report", search={"status": "FOUND"})
        prefix = resample_comparison.historical_prefix(meta, row, 1)
        for key, value in row.items():
            if key != "route":
                self.assertEqual(prefix[key], value)
        self.assertEqual(prefix["route"], "fresh_historical_call_cap")
        self.assertEqual(prefix["historical_call_cap"], 1)

    def test_prefix_rejects_invalid_cap_and_nonfailure_truncation(self):
        self.baseline()
        self.api.side_effect = [self.response(self.invalid), self.response()]
        meta = self.continuation()
        row = resample_comparison.row_from_metadata({"mode": "cheap", "seed": 2}, meta)
        for cap in (-1, 4, True, 1.5):
            with self.subTest(cap=cap), self.assertRaises(ValueError):
                resample_comparison.historical_prefix(meta, row, cap)
        meta["rounds"][1]["status"] = "STRUCTURE_VALID"
        with self.assertRaises(ValueError):
            resample_comparison.historical_prefix(meta, row, 1)


class StatementResampleProtocolTests(unittest.TestCase):
    def setUp(self):
        fixtures.StatementRepairComparisonTests.setUp(self)
        self.stack.enter_context(patch.object(resample_comparison, "ROOT", self.root))
        self.protocol.pop("max_repairs")
        self.protocol["max_resamples"] = 3
        self.protocol["historical_repair_results"] = "experiments/prior-repair/results.json"
        history = []
        for trial in self.protocol["trials"]:
            trial["resample_eligible"] = trial.pop("repair_eligible")
            trial["fresh_seeds"] = [resample.sampling_seed(trial["seed"], n) for n in (1, 2, 3)]
            trial["historical_call_cap"] = (
                3 if (trial["mode"], trial["seed"]) == ("cheap", 0)
                else 1 if trial["resample_eligible"] else 0)
            history.append({key: trial[key] for key in
                            ("initial_generation_id", "mode", "seed")})
            history[-1]["incremental_model_calls"] = trial["historical_call_cap"]
        path = self.root / self.protocol["historical_repair_results"]
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"records": history}))

    def test_protocol_preflights_all_six_and_matches_budget_and_prior_call_allowances(self):
        self.assertEqual(resample_comparison.validate_protocol(self.protocol), (15, 67584))
        self.assertEqual([c.args[0] for c in self.preflight.call_args_list],
                         [t["initial_generation_id"] for t in self.protocol["trials"]])
        self.assertEqual(sum(t["historical_call_cap"] for t in self.protocol["trials"]), 7)

    def test_protocol_rejects_changed_seeds_history_eligibility_or_budget(self):
        mutations = [
            lambda p: p["trials"][0]["fresh_seeds"].__setitem__(0, 42),
            lambda p: p["trials"][0].__setitem__("historical_call_cap", 1),
            lambda p: p["trials"][0].__setitem__("resample_eligible", False),
            lambda p: p.__setitem__("max_new_model_calls", 14),
            lambda p: p.__setitem__("max_new_output_tokens", 67583),
            lambda p: p.__setitem__("max_resamples", 2),
            lambda p: p["trials"].pop(),
            lambda p: p["trials"][1].__setitem__("initial_generation_id", p["trials"][0]["initial_generation_id"]),
            lambda p: p["trials"][1].__setitem__("run_id", p["trials"][0]["run_id"]),
        ]
        for number, mutate in enumerate(mutations):
            protocol = deepcopy(self.protocol)
            mutate(protocol)
            with self.subTest(case=number), self.assertRaises(ValueError):
                resample_comparison.validate_protocol(protocol)


if __name__ == "__main__":
    unittest.main()

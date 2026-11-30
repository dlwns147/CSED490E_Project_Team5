"""CPU-only controls for explicit seed schedules in structural repair.

The existing fixture mocks inference and server startup. These controls inspect
the real recorded request/candidate artifacts and preserve the initial snapshot.
"""
from contextlib import redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_statement_repair as fixtures

repair = fixtures.repair
sm = fixtures.sm
pipeline = fixtures.pipeline


class StatementRepairSeedTests(unittest.TestCase):
    setUp = fixtures.StatementRepairTests.setUp
    response = fixtures.StatementRepairTests.response
    baseline = fixtures.StatementRepairTests.baseline
    assert_original_unchanged = fixtures.StatementRepairTests.assert_original_unchanged

    def continued(self, *, repair_seeds=None, max_repairs=3, run_id="continued"):
        with redirect_stdout(io.StringIO()):
            return repair.continue_generation(
                "initial", run_id, max_repairs=max_repairs, timeout=5,
                repair_seeds=repair_seeds)

    def test_explicit_schedule_controls_actual_requests_and_preserves_feedback_lineage(self):
        initial = self.baseline(mode="think")
        changed_error = deepcopy(self.valid)
        del changed_error["assumptions"][0]["matching"]
        self.api.side_effect = [
            self.response(changed_error),
            self.response(self.invalid, output_tokens=51),
            self.response(output_tokens=53),
        ]
        result = self.continued(repair_seeds=[1021, 1022, 1023])
        requests = [call.args[1] for call in self.api.call_args_list]
        self.assertEqual([r["options"]["seed"] for r in requests], [1021, 1022, 1023])
        for request in requests:
            self.assertEqual(
                {k: v for k, v in request["options"].items() if k != "seed"},
                {**self.config["options"], "num_predict": 8192})
            self.assertTrue(request["think"])
            self.assertNotIn("format", request)
            self.assertNotIn("SECRET_REFERENCE_MUST_NOT_BE_READ", request["prompt"])
            self.assertNotIn(sm.EXAMPLES_HEADER, request["prompt"])
        self.assertIn(initial["error"], requests[0]["prompt"])
        self.assertIn(json.dumps(self.invalid), requests[0]["prompt"])
        self.assertIn(json.dumps(changed_error), requests[1]["prompt"])
        self.assertIn("Assumption requires exactly: edges, matching, predicate.",
                      requests[1]["prompt"])
        self.assertIn(json.dumps(self.invalid), requests[2]["prompt"])
        self.assertEqual(result["repair_seed_schedule"], [1021, 1022, 1023])
        self.assertEqual(result["repair_seed_policy"], "explicit_per_round")
        self.assertEqual(result["seed"], 2)
        self.assertEqual(result["calls"][0]["options"]["seed"], 2)
        self.assertTrue(result["calls"][0]["reused_initial"])
        self.assertFalse(result["calls"][0]["charged_this_run"])
        self.assertEqual([r["repair_seed"] for r in result["rounds"][1:]],
                         [1021, 1022, 1023])
        self.assertEqual([c["repair_seed"] for c in result["calls"][1:]],
                         [1021, 1022, 1023])
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual((result["model_calls"], result["incremental_model_calls"]), (4, 3))
        self.assertEqual(result["usage"], {"prompt_eval_count": 110, "eval_count": 180})
        self.assertEqual(result["incremental_usage"], {"prompt_eval_count": 93, "eval_count": 151})
        out = self.root / "runs/statements/continued"
        self.assertEqual(pipeline._bind_candidate(out, result),
                         sm.extract_statement(json.dumps(self.valid)).encode())
        for index, request in enumerate(requests, 2):
            self.assertEqual(json.loads((out / f"call-{index:02d}/request.json").read_text()),
                             request)
        self.assert_original_unchanged()

    def test_default_keeps_initial_seed_and_matches_explicit_repeated_seed_requests(self):
        self.baseline()
        self.api.return_value = self.response(self.invalid)
        default = self.continued(run_id="default")
        default_requests = [deepcopy(call.args[1]) for call in self.api.call_args_list]
        self.api.reset_mock()
        explicit = self.continued(run_id="explicit", repair_seeds=[2, 2, 2])
        explicit_requests = [call.args[1] for call in self.api.call_args_list]
        self.assertEqual(default_requests, explicit_requests)
        self.assertEqual([r["options"]["seed"] for r in default_requests], [2, 2, 2])
        self.assertEqual(default["repair_seed_schedule"], [2, 2, 2])
        self.assertEqual(default["repair_seed_policy"], "initial_seed_each_round")
        self.assertEqual(explicit["repair_seed_policy"], "explicit_per_round")
        self.assertEqual(default["usage"], explicit["usage"])
        self.assertEqual(default["candidate_sha256"], explicit["candidate_sha256"])
        self.assertEqual(default["stop_reason"], "REPAIR_BUDGET_EXHAUSTED")
        self.assert_original_unchanged()

    def test_schedule_rejected_before_new_artifacts_or_model_start(self):
        self.baseline()
        bad_schedules = (
            [], [1021], [1021, 1022], [1021, 1022, 1023, 1024],
            [True, 1022, 1023], [1021, -1, 1023], [1021, 2.5, 1023],
            [1021, "1022", 1023], "1021 1022 1023", 1021,
            {"first": 1021}, iter([1021, 1022, 1023]),
        )
        for schedule in bad_schedules:
            with self.subTest(schedule=repr(schedule)):
                with self.assertRaisesRegex(ValueError, "repair_seeds"):
                    self.continued(repair_seeds=schedule)
                self.assertFalse((self.root / "runs/statements/continued").exists())
        self.api.assert_not_called()
        self.server.assert_not_called()
        self.info.assert_not_called()
        self.assert_original_unchanged()

    def test_tuple_schedule_and_shorter_bound_are_supported_without_extra_calls(self):
        self.baseline()
        self.api.side_effect = [self.response(self.invalid), self.response()]
        result = self.continued(max_repairs=2, repair_seeds=(1021, 1022))
        self.assertEqual(self.api.call_count, 2)
        self.assertEqual(result["repair_seed_schedule"], [1021, 1022])
        self.assertEqual(result["max_model_calls"], 3)
        self.assertEqual([c.args[1]["options"]["seed"] for c in self.api.call_args_list],
                         [1021, 1022])
        self.assert_original_unchanged()

    def test_structurally_valid_wrong_output_still_stops_without_semantic_feedback(self):
        self.baseline()
        wrong = deepcopy(self.valid)
        wrong["assumptions"][0]["edges"] = "M"
        self.api.side_effect = [self.response(wrong), self.response()]
        with patch.object(fixtures.statement_lang, "audit_statement",
                          side_effect=AssertionError("No semantic feedback in repair")):
            result = self.continued(repair_seeds=[1021, 1022, 1023])
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["stop_reason"], "STRUCTURE_VALID")
        self.assertEqual(result["calls"][-1]["options"]["seed"], 1021)
        self.assertFalse(fixtures.statement_lang.audit_statement(
            wrong, task="weak_duality")["faithful"])
        self.assertFalse(result["faithfulness_feedback_supplied"])
        self.assertEqual(result["repair_seed_schedule"], [1021, 1022, 1023])
        self.assert_original_unchanged()

    def test_valid_initial_with_explicit_schedule_reuses_without_inference(self):
        initial = self.baseline(valid=True)
        result = self.continued(repair_seeds=[1021, 1022, 1023])
        self.api.assert_not_called()
        self.server.assert_not_called()
        self.info.assert_not_called()
        self.assertEqual(result["stop_reason"], "INITIAL_STRUCTURE_VALID")
        self.assertEqual(result["usage"], initial["usage"])
        self.assertEqual(result["incremental_model_calls"], 0)
        self.assertEqual(result["repair_seed_schedule"], [1021, 1022, 1023])
        self.assertEqual(len(result["rounds"]), 1)
        self.assert_original_unchanged()

    def test_seed_schedule_is_copied_before_runtime_can_mutate_callers_list(self):
        self.baseline()
        seeds = [1021, 1022, 1023]
        engine = deepcopy(self.server.return_value)
        def start():
            seeds[:] = [99, 98, 97]
            return engine
        self.server.side_effect = start
        self.api.return_value = self.response(self.invalid)
        result = self.continued(repair_seeds=seeds)
        self.assertEqual(seeds, [99, 98, 97])
        self.assertEqual(result["repair_seed_schedule"], [1021, 1022, 1023])
        self.assertEqual([c.args[1]["options"]["seed"] for c in self.api.call_args_list],
                         [1021, 1022, 1023])
        self.assert_original_unchanged()

    def test_token_limited_seeded_call_stops_and_counts_output_budget(self):
        self.baseline(mode="think")
        self.api.return_value = self.response(output_tokens=8192, response="",
                                             done_reason="length")
        result = self.continued(repair_seeds=[1021, 1022, 1023])
        self.assertEqual(self.api.call_count, 1)
        self.assertEqual(result["status"], "GENERATION_INCOMPLETE")
        self.assertEqual(result["usage"]["eval_count"], 8221)
        self.assertEqual(result["incremental_usage"]["eval_count"], 8192)
        self.assertEqual(result["calls"][-1]["repair_seed"], 1021)
        self.assert_original_unchanged()


if __name__ == "__main__":
    unittest.main()

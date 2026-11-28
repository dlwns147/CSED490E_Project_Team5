#!/usr/bin/env python3
"""No-GPU controls for bounded repair, lineage, feedback, and cumulative cost."""
from contextlib import ExitStack, redirect_stdout
import copy
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import proof_repair


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


class FeedbackAndCostTests(unittest.TestCase):
    def test_feedback_uses_actual_failing_stage_not_successful_parse_output(self):
        report = {"status": "ELABORATION_FAILED", "steps": {
            "parse": {"returncode": 0, "stdout": "PARSE-SUCCESS-NOT-FEEDBACK", "stderr": ""},
            "compile": {"returncode": 1, "stdout": "actual stdout\n", "stderr": "actual stderr\n"},
        }}
        text, info = proof_repair.feedback_text("by\n  exact h\n", report, 2, False)
        self.assertEqual(info["diagnostic_stage"], "compile")
        self.assertIn("actual stdout\nactual stderr\n", text)
        self.assertNotIn("PARSE-SUCCESS-NOT-FEEDBACK", text)
        self.assertEqual(info["full_diagnostic_sha256"],
                         digest_bytes(b"actual stdout\nactual stderr\n"))
        self.assertIn("Compiler wrapper line 4 is proof-body line 1.", text)

    def test_audit_failure_uses_audit_diagnostic(self):
        report = {"status": "KERNEL_AUDIT_REJECTED", "steps": {
            "parse": {"returncode": 0, "stdout": "parse ok", "stderr": ""},
            "compile": {"returncode": 0, "stdout": "compile ok", "stderr": ""},
            "audit": {"returncode": 1, "stdout": "", "stderr": "disallowed axiom"},
        }}
        text, info = proof_repair.feedback_text("by\n  sorry\n", report, 1, False)
        self.assertEqual(info["diagnostic_stage"], "audit")
        self.assertIn("disallowed axiom", text)
        self.assertNotIn("compile ok", text)

    def test_policy_feedback_is_not_invented_as_a_lean_error(self):
        report = {"status": "POLICY_REJECTED", "reason": "Unsupported proof feature: run_tac", "steps": {}}
        text, info = proof_repair.feedback_text("by\n run_tac\n", report, 1, False)
        self.assertEqual(info["diagnostic_stage"], "checker")
        self.assertIn(report["reason"], text)

    def test_long_utf8_feedback_stays_within_budget_with_failure_notice(self):
        body = "by\n" + "é😀" * 1500
        errors = "type error ↦ " * 1500
        report = {"status": "ELABORATION_FAILED", "steps": {
            "compile": {"returncode": 1, "stdout": errors, "stderr": ""}
        }}
        text, info = proof_repair.feedback_text(body, report, 3, True)
        self.assertLessEqual(len(text.encode("utf-8")), 3000)
        self.assertEqual(text.encode("utf-8").decode("utf-8"), text)
        self.assertTrue(info["body_truncated"])
        self.assertTrue(info["diagnostic_truncated"])
        self.assertTrue(info["previous_generation_failed"])
        self.assertIn("Most recent generation produced no new candidate", text)
        self.assertIn("[truncated UTF-8 prefix]", text)
        self.assertEqual(info["full_body_sha256"], digest_bytes(body.encode()))
        self.assertEqual(info["full_diagnostic_sha256"], digest_bytes(errors.encode()))
        self.assertEqual(info["feedback_sha256"], digest_bytes(text.encode()))

    def test_round_number_changes_fallback_request(self):
        report = {"status": "PARSE_REJECTED", "steps": {
            "parse": {"returncode": 1, "stdout": "", "stderr": "expected token"}
        }}
        second, _ = proof_repair.feedback_text("by x", report, 2, True)
        third, _ = proof_repair.feedback_text("by x", report, 3, True)
        self.assertNotEqual(second, third)
        self.assertIn("Repair 2", second)
        self.assertIn("Repair 3", third)

    def test_unknown_usage_remains_incomplete_without_crashing_or_inventing_tokens(self):
        generations = [
            {"usage": {"prompt_eval_count": None, "eval_count": 5}},
            {"usage": {"prompt_eval_count": 7, "eval_count": "unknown"}},
            {},
            {"usage": None},
            {"usage": {"prompt_eval_count": True, "eval_count": -2}},
        ]
        result = proof_repair.costs(generations, [])
        self.assertEqual(result["generation_attempts"], 5)
        self.assertEqual(result["known_input_tokens"], 7)
        self.assertEqual(result["known_output_tokens"], 5)
        self.assertEqual(result["generations_with_unavailable_usage"], 5)
        self.assertFalse(result["token_totals_complete"])


class RepairControllerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="proof-repair-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.task = {"id": "unit", "declaration": "theorem candidate : True",
                     "imports": ["MatchingProofs.Basic"], "allowed_local_lemmas": []}
        self.config = {"model": "fixture", "options": {"num_ctx": 16384},
                       "budgets": {"cheap": 2048, "think": 8192}}
        self.hint_bytes = b"Partition the matching into two groups.\n"
        self.hint = self.root / "hint.txt"
        self.hint.write_bytes(self.hint_bytes)
        self.fingerprint_paths = {
            "manifest_sha256": "proofs/tasks.json",
            "basic_source_sha256": "lean/MatchingProofs/Basic.lean",
            "basic_olean_sha256": "lean/.lake/build/lib/MatchingProofs/Basic.olean",
            "audit_source_sha256": "lean/ProofAudit.lean",
            "lake_manifest_sha256": "lean/lake-manifest.json",
            "checker_source_sha256": "scripts/proof_check.py",
        }
        for relative in self.fingerprint_paths.values():
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("trusted fixture " + relative)
        lock = self.root / "configs/model-lock.json"
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text(json.dumps({"model": {"name": "fixture", "digest": "fixed-digest"}}))
        self.initial_body = "by\n  exact initial_candidate\n"
        self.initial_meta = {
            "task": self.task, "mode": "cheap", "seed": 0, "config": self.config,
            "model": {"digest": "fixed-digest"},
            "assistance": {"hint_sha256": digest_bytes(self.hint_bytes)},
            "status": "generated", "proof_sha256": digest_bytes(self.initial_body.encode()),
            "usage": {"prompt_eval_count": 100, "eval_count": 50},
            "wall_seconds": 2.0, "total_wall_seconds": 2.1,
        }
        initial = self.root / "runs/proofs/initial"
        initial.mkdir(parents=True)
        self.write_json(initial / "metadata.json", self.initial_meta)
        (initial / "candidate.leanproof").write_text(self.initial_body)
        (initial / "hint.txt").write_bytes(self.hint_bytes)
        self.initial_report = self.make_report(self.initial_body, "PARSE_REJECTED", "initial")
        self.initial_report["wall_seconds"] = 0.5
        self.save_check("initial-check", self.initial_body, self.initial_report)
        self.generation_outcomes = [True, True, True]
        self.check_outcomes = ["PARSE_REJECTED", "PARSE_REJECTED", "PARSE_REJECTED"]
        self.generated_ids = []
        self.feedbacks = []
        self.generation_override = {}
        self.check_raise = False
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(proof_repair, "ROOT", self.root))
        self.stack.enter_context(patch.object(proof_repair, "task_by_id", return_value=self.task))
        self.config_mock = self.stack.enter_context(patch.object(
            proof_repair.proof_model.model, "load_config", return_value=self.config))
        self.generate_mock = self.stack.enter_context(patch.object(
            proof_repair.proof_model, "generate", side_effect=self.fake_generate))
        self.check_mock = self.stack.enter_context(patch.object(
            proof_repair.proof_check, "check", side_effect=self.fake_check))

    @staticmethod
    def write_json(path, data):
        Path(path).write_text(json.dumps(data))

    def make_report(self, body, status, label):
        report = {"task": copy.deepcopy(self.task), "status": status,
                  "proof_sha256": digest_bytes(body.encode()), "wall_seconds": 0.25}
        report.update({name: proof_repair.sha256(self.root / relative)
                       for name, relative in self.fingerprint_paths.items()})
        if status == "ELABORATION_FAILED":
            report["steps"] = {
                "parse": {"returncode": 0, "stdout": "parse succeeded", "stderr": ""},
                "compile": {"returncode": 1, "stdout": "compile-error-" + label, "stderr": ""},
            }
        else:
            report["steps"] = {"parse": {
                "returncode": 0 if status == "ACCEPTED" else 1,
                "stdout": "", "stderr": "parse-error-" + label,
            }}
        return report

    def save_check(self, run_id, body, report):
        out = self.root / "runs/proofs" / run_id
        out.mkdir(parents=True, exist_ok=True)
        self.write_json(out / "report.json", report)
        (out / "candidate.leanproof").write_text(body)

    def fake_generate(self, task_id, mode, seed, run_id, timeout, hint_file=None, feedback_file=None):
        number = len(self.generated_ids)
        success = self.generation_outcomes[number]
        self.generated_ids.append(run_id)
        self.feedbacks.append(Path(feedback_file).read_text())
        out = self.root / "runs/proofs" / run_id
        out.mkdir(parents=True)
        body = f"by\n  exact candidate_round_{number + 1}\n"
        metadata = copy.deepcopy(self.initial_meta)
        metadata.update(
            status="generated" if success else "generation_failed",
            mode=mode, seed=seed,
            usage={"prompt_eval_count": 10, "eval_count": 20},
            wall_seconds=1.0, total_wall_seconds=1.1,
            proof_sha256=digest_bytes(body.encode()),
        )
        metadata["assistance"] = {
            "hint_sha256": proof_repair.sha256(hint_file),
            "feedback_sha256": proof_repair.sha256(feedback_file),
        }
        metadata.update(copy.deepcopy(self.generation_override))
        self.write_json(out / "metadata.json", metadata)
        if success:
            (out / "candidate.leanproof").write_text(body)
        return success

    def fake_check(self, task_id, source, run_id):
        # Mock.call_count already includes this invocation.
        index = self.check_mock.call_count - 1
        status = self.check_outcomes[index]
        body = Path(source).read_text()
        report = self.make_report(body, status, Path(source).parent.name)
        if self.check_raise:
            report["status"] = "INFRASTRUCTURE_ERROR"
        self.save_check(run_id, body, report)
        if self.check_raise:
            raise RuntimeError("fixture checker infrastructure failure")
        return report

    def run_controller(self, **kwargs):
        with redirect_stdout(io.StringIO()):
            return proof_repair.run_repair(
                "unit", "cheap", "initial", "initial-check", self.hint,
                "repair", **kwargs)

    def persisted(self):
        return json.loads((self.root / "runs/proofs/repair/report.json").read_text())

    def test_three_failed_repairs_stop_at_cap_and_count_initial_once(self):
        result = self.run_controller()
        self.assertEqual(result["status"], "REPAIR_BUDGET_EXHAUSTED")
        self.assertEqual(self.generate_mock.call_count, 3)
        self.assertEqual(self.check_mock.call_count, 3)
        self.assertEqual(result["incremental_cost"]["generation_attempts"], 3)
        self.assertEqual(result["cumulative_cost"]["generation_attempts"], 4)
        self.assertEqual(result["incremental_cost"]["known_output_tokens"], 60)
        self.assertEqual(result["cumulative_cost"]["known_output_tokens"], 110)
        self.assertEqual(result["cumulative_cost"]["known_input_tokens"], 130)
        self.assertAlmostEqual(result["cumulative_cost"]["checker_wall_seconds"], 1.25)
        self.assertEqual(self.persisted(), result)

    def test_accepted_repair_stops_before_remaining_calls(self):
        self.check_outcomes = ["ELABORATION_FAILED", "ACCEPTED", "PARSE_REJECTED"]
        result = self.run_controller()
        self.assertEqual(result["status"], "ACCEPTED")
        self.assertEqual(self.generate_mock.call_count, 2)
        self.assertEqual(self.check_mock.call_count, 2)
        self.assertEqual(result["accepted_generation_run_id"], "repair-r2")
        self.assertIn("candidate_round_1", self.feedbacks[1])
        self.assertIn("compile-error-repair-r1", self.feedbacks[1])
        self.assertNotIn("initial_candidate", self.feedbacks[1])
        self.assertEqual(result["rounds"][1]["feedback_source_generation_run_id"], "repair-r1")
        self.assertEqual(result["rounds"][1]["feedback_source_check_run_id"], "repair-r1-check")
        self.assertEqual(result["cumulative_cost"]["generation_attempts"], 3)

    def test_initial_acceptance_requires_no_new_model_or_check_call(self):
        self.initial_report["status"] = "ACCEPTED"
        self.save_check("initial-check", self.initial_body, self.initial_report)
        result = self.run_controller()
        self.assertEqual(result["status"], "ACCEPTED")
        self.generate_mock.assert_not_called()
        self.check_mock.assert_not_called()
        self.assertEqual(result["incremental_cost"]["generation_attempts"], 0)
        self.assertEqual(result["cumulative_cost"]["known_output_tokens"], 50)

    def test_no_candidate_keeps_last_checked_lineage_and_counts_failed_tokens(self):
        self.generation_outcomes = [False, True, False]
        result = self.run_controller()
        self.assertEqual(self.generate_mock.call_count, 3)
        self.assertEqual(self.check_mock.call_count, 1)
        self.assertIn("initial_candidate", self.feedbacks[0])
        self.assertIn("initial_candidate", self.feedbacks[1])
        self.assertIn("Most recent generation produced no new candidate", self.feedbacks[1])
        self.assertIn("candidate_round_2", self.feedbacks[2])
        self.assertNotIn("initial_candidate", self.feedbacks[2])
        rows = result["rounds"]
        self.assertEqual([r["feedback_source_generation_run_id"] for r in rows],
                         ["initial", "initial", "repair-r2"])
        self.assertEqual([r["feedback_source_check_run_id"] for r in rows],
                         ["initial-check", "initial-check", "repair-r2-check"])
        self.assertEqual(result["last_checked_generation_run_id"], "repair-r2")
        self.assertEqual(result["last_check_run_id"], "repair-r2-check")
        self.assertEqual(rows[0]["checker_status"], "NOT_RUN_NO_CANDIDATE")
        self.assertEqual(result["cumulative_cost"]["known_output_tokens"], 110)
        self.assertAlmostEqual(result["cumulative_cost"]["checker_wall_seconds"], 0.75)

    def test_mismatched_proof_hash_prevents_inference(self):
        self.initial_meta["proof_sha256"] = "wrong"
        self.write_json(self.root / "runs/proofs/initial/metadata.json", self.initial_meta)
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            self.run_controller()
        self.generate_mock.assert_not_called()

    def test_mismatched_checked_bytes_prevents_inference(self):
        (self.root / "runs/proofs/initial-check/candidate.leanproof").write_text("different body")
        with self.assertRaisesRegex(ValueError, "bytes differ"):
            self.run_controller()
        self.generate_mock.assert_not_called()

    def test_mismatched_declaration_prevents_inference(self):
        self.initial_report["task"] = dict(self.task, declaration="theorem candidate : False")
        self.write_json(self.root / "runs/proofs/initial-check/report.json", self.initial_report)
        with self.assertRaisesRegex(ValueError, "different fixed task"):
            self.run_controller()
        self.generate_mock.assert_not_called()

    def test_changed_trusted_source_prevents_inference(self):
        (self.root / "lean/MatchingProofs/Basic.lean").write_text("changed")
        with self.assertRaisesRegex(ValueError, "trusted artifacts changed"):
            self.run_controller()
        self.generate_mock.assert_not_called()

    def test_changed_hint_prevents_inference(self):
        self.hint.write_text("Different proof strategy.")
        with self.assertRaisesRegex(ValueError, "original hint unchanged"):
            self.run_controller()
        self.generate_mock.assert_not_called()

    def test_generation_condition_mismatch_is_recorded_and_not_checked(self):
        self.generation_override = {"config": {"changed": True}}
        with self.assertRaisesRegex(ValueError, "frozen repair condition"):
            self.run_controller()
        self.assertEqual(self.generate_mock.call_count, 1)
        self.check_mock.assert_not_called()
        result = self.persisted()
        self.assertEqual(result["status"], "INFRASTRUCTURE_ERROR")
        self.assertEqual(result["incremental_cost"]["known_output_tokens"], 20)
        self.assertEqual(result["cumulative_cost"]["known_output_tokens"], 70)

    def test_midrun_configuration_change_prevents_next_generation(self):
        self.config_mock.side_effect = [self.config, self.config, {"changed": True}]
        with self.assertRaisesRegex(ValueError, "configuration changed"):
            self.run_controller()
        self.assertEqual(self.generate_mock.call_count, 1)
        self.assertEqual(self.persisted()["incremental_cost"]["known_output_tokens"], 20)

    def test_checker_exception_retains_its_recorded_time(self):
        self.check_raise = True
        with self.assertRaisesRegex(RuntimeError, "checker infrastructure"):
            self.run_controller()
        result = self.persisted()
        self.assertEqual(result["status"], "INFRASTRUCTURE_ERROR")
        self.assertEqual(result["rounds"][0]["checker_status"], "INFRASTRUCTURE_ERROR")
        self.assertEqual(result["incremental_cost"]["known_output_tokens"], 20)
        self.assertAlmostEqual(result["incremental_cost"]["checker_wall_seconds"], 0.25)

    def test_excessive_round_limit_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "between 1 and 3"):
            self.run_controller(max_repairs=4)
        self.generate_mock.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)

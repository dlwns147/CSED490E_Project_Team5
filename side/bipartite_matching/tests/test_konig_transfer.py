"""Prospective transfer controls: actual statements, semantic mutations and pipeline lineage.

CPU only. No model server, model generation or Lean process is used.
"""
import builtins
from contextlib import redirect_stdout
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

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import lean_export
import matching_search
import proof_plan
import statement_lang as lang
import statement_model as model
import statement_normalize
import statement_pipeline as pipeline
from plan_check import validate_plan
from proof_check import task_by_id

TASKS = ("submatching_projections", "submatching_cover_bound", "expanded_left_cover_bound")
REFERENCES = {task: json.loads((ROOT / "statements" / (task + ".reference.json")).read_text())
              for task in TASKS}


def renamed_variant(task):
    raw = deepcopy(REFERENCES[task])
    mapping = {symbol["name"]: "Object" + str(index)
               for index, symbol in enumerate(raw["symbols"])}

    def rename(value):
        if isinstance(value, str):
            return mapping.get(value, value)
        if isinstance(value, list):
            return [rename(item) for item in value]
        if isinstance(value, dict):
            return {key: rename(item) for key, item in value.items()}
        return value

    raw = rename(raw)
    raw["symbols"].reverse()
    raw["assumptions"].reverse()
    comparisons = raw["goal"].get("all", [raw["goal"]])
    for comparison in comparisons:
        comparison["left"].reverse()
        comparison["right"].reverse()
        comparison["left"], comparison["right"] = comparison["right"], comparison["left"]
        if comparison["relation"] == "le":
            comparison["relation"] = "ge"
    comparisons.reverse()
    return raw


def subset_clause(raw):
    return next(clause for clause in raw["assumptions"] if clause["predicate"] == "subset")


class TransferStatementTests(unittest.TestCase):
    def assert_rejected(self, task, raw):
        # These are legal statements of different mathematics, not schema failures.
        lang.parse_statement(raw)
        self.assertFalse(lang.audit_statement(raw, task=task)["faithful"], (task, raw))
        with self.assertRaises(lang.StatementError):
            lang.compile_search_context(raw, task=task)

    def test_references_and_alpha_order_orientation_variants_are_faithful(self):
        for task in TASKS:
            for raw in (deepcopy(REFERENCES[task]), renamed_variant(task)):
                with self.subTest(task=task):
                    before = deepcopy(raw)
                    audit = lang.audit_statement(raw, task=task)
                    self.assertTrue(audit["faithful"], audit)
                    self.assertEqual(audit["canonical"], REFERENCES[task])
                    self.assertEqual(raw, before)

    def test_compiler_uses_actual_candidate_without_reading_reference_files(self):
        for task in TASKS:
            expected_context, expected_goal = proof_plan.task_context(task), proof_plan.task_goal(task)
            with self.subTest(task=task), \
                 patch.object(builtins, "open", side_effect=AssertionError("Unexpected file read")), \
                 patch.object(Path, "open", side_effect=AssertionError("Unexpected reference read")), \
                 patch.object(proof_plan, "task_context", side_effect=AssertionError("Reference context fallback")):
                context, goal = lang.compile_search_context(renamed_variant(task), task=task)
            self.assertEqual(context, expected_context)
            self.assertEqual(goal, expected_goal)
            second_context, second_goal = lang.compile_search_context(REFERENCES[task], task=task)
            self.assertIsNot(context["M"], second_context["M"])
            self.assertIsNot(goal, second_goal)
            for value in context.values():
                if isinstance(value, proof_plan.Fact):
                    for term in value.args:
                        self.assertTrue(any(term is item for item in context.values()
                                            if isinstance(item, proof_plan.Term)))

    def test_missing_and_duplicate_premises_are_rejected(self):
        for task in TASKS:
            for index in range(len(REFERENCES[task]["assumptions"])):
                raw = deepcopy(REFERENCES[task])
                raw["assumptions"].pop(index)
                with self.subTest(task=task, missing=index):
                    self.assert_rejected(task, raw)
            raw = deepcopy(REFERENCES[task])
            raw["assumptions"].append(deepcopy(raw["assumptions"][0]))
            self.assert_rejected(task, raw)

    def test_reversed_subset_and_self_matching_are_rejected(self):
        for task in TASKS:
            raw = deepcopy(REFERENCES[task])
            subset = subset_clause(raw)
            subset["small"], subset["large"] = subset["large"], subset["small"]
            with self.subTest(task=task, mutation="reversed subset"):
                self.assert_rejected(task, raw)
            raw = deepcopy(REFERENCES[task])
            matching = next(a for a in raw["assumptions"] if a["predicate"] == "matching")
            matching["edges"] = matching["matching"]
            with self.subTest(task=task, mutation="self matching"):
                self.assert_rejected(task, raw)

    def test_cover_must_use_same_graph_and_original_selected_vertices(self):
        for task in TASKS[1:]:
            raw = deepcopy(REFERENCES[task])
            cover = next(a for a in raw["assumptions"] if a["predicate"] == "cover")
            cover["edges"] = "M"
            self.assert_rejected(task, raw)
        raw = deepcopy(REFERENCES["expanded_left_cover_bound"])
        next(a for a in raw["assumptions"] if a["predicate"] == "cover")["left"] = "DL"
        self.assert_rejected("expanded_left_cover_bound", raw)

    def test_changed_target_even_when_true_does_not_replace_requested_theorem(self):
        raw = deepcopy(REFERENCES["submatching_projections"])
        for part in raw["goal"]["all"]:
            part["left"][0]["set"] = "M"
            part["right"] = ["M"]
        self.assert_rejected("submatching_projections", raw)
        raw = deepcopy(REFERENCES["submatching_cover_bound"])
        raw["goal"]["left"] = ["N"]
        self.assert_rejected("submatching_cover_bound", raw)
        raw = deepcopy(REFERENCES["expanded_left_cover_bound"])
        raw["goal"]["right"] = ["CL", "CR"]
        self.assert_rejected("expanded_left_cover_bound", raw)

    def test_goal_multiplicity_and_exact_relation_are_preserved(self):
        for task in TASKS:
            raw = deepcopy(REFERENCES[task])
            part = raw["goal"].get("all", [raw["goal"]])[0]
            part["right"].append(deepcopy(part["right"][0]))
            self.assert_rejected(task, raw)
            raw = deepcopy(REFERENCES[task])
            part = raw["goal"].get("all", [raw["goal"]])[0]
            part["relation"] = "le" if part["relation"] == "eq" else "eq"
            self.assert_rejected(task, raw)
        raw = deepcopy(REFERENCES["submatching_projections"])
        raw["goal"]["all"][1] = deepcopy(raw["goal"]["all"][0])
        self.assert_rejected("submatching_projections", raw)

    def test_structural_guard_is_not_a_task_oracle(self):
        for task in TASKS:
            raw = deepcopy(REFERENCES[task])
            raw["assumptions"] = []
            with patch.object(lang, "audit_transfer_statement", side_effect=AssertionError("Audit in guard")):
                self.assertEqual(lang.parse_statement(raw), raw)
            self.assertFalse(lang.audit_statement(raw, task=task)["faithful"])

    def test_unused_declarations_only_normalization_does_not_fix_wrong_premises(self):
        for task in TASKS:
            raw = deepcopy(REFERENCES[task])
            raw["symbols"].append({"name": "Unused", "type": "left"})
            self.assertFalse(lang.audit_statement(raw, task=task)["faithful"])
            normalized = statement_normalize.erase_unused_symbols(raw)
            self.assertEqual(normalized["removed_symbols"], ["Unused"])
            self.assertTrue(lang.audit_statement(normalized["statement"], task=task)["faithful"])
            subset = subset_clause(raw)
            subset["small"], subset["large"] = subset["large"], subset["small"]
            normalized = statement_normalize.erase_unused_symbols(raw)
            self.assertFalse(lang.audit_statement(normalized["statement"], task=task)["faithful"])

    def test_new_tasks_require_v2_and_prompt_sources_exclude_references(self):
        for task in TASKS:
            files = model.input_files(task)
            self.assertEqual(files, ("statements/" + task + ".txt",
                                    "prompts/statement_language_v2.txt",
                                    "statements/schema_v2.json", "v2"))
            with self.assertRaises(ValueError):
                model.input_files(task, "v1")
            sources = model.source_files(task, "v2")
            self.assertFalse(any(".reference." in name or name.startswith("proofs/") for name in sources))
            config, text, guide, schema, prompt = model.prepare("cheap", 0, task, "v2")
            self.assertIn(text, prompt)
            self.assertEqual(guide, (ROOT / "prompts/statement_language_v2.txt").read_text())
            self.assertNotIn(model.EXAMPLES_HEADER, prompt)
            self.assertNotIn(json.dumps(REFERENCES[task], sort_keys=True), prompt)

    def test_old_tasks_still_compile_to_their_original_backend_contracts(self):
        for task in ("weak_duality", "matching_projections"):
            raw = json.loads((ROOT / "statements" / (task + ".reference.json")).read_text())
            self.assertTrue(lang.audit_statement(raw, task=task)["faithful"])
            context, goal = lang.compile_search_context(raw, task=task)
            self.assertEqual(context, proof_plan.task_context(task))
            self.assertEqual(goal, proof_plan.task_goal(task))
        for task in TASKS:
            self.assertFalse(lang.audit_statement(REFERENCES[task], task="weak_duality")["faithful"])


class TransferBackendTests(unittest.TestCase):
    def test_each_actual_compiled_statement_yields_a_checked_certificate_with_fixed_limits(self):
        for task in TASKS:
            with self.subTest(task=task):
                context, goal = lang.compile_search_context(renamed_variant(task), task=task)
                result = matching_search.search(task=task, context=context, goal=goal,
                                                max_attempts=5000, max_facts=128,
                                                max_rounds=20, timeout=10)
                self.assertEqual(result["status"], "FOUND", result)
                self.assertLessEqual(result["attempts"], 5000)
                self.assertLessEqual(result["accepted_facts"], 128)
                self.assertLessEqual(result["rounds"], 20)
                checked = validate_plan(proof_plan.parse_plan(result["plan"]))
                self.assertEqual(checked.values[checked.plan.result], goal)
                self.assertFalse(result["lean_verified"])
                proof = lean_export.export_lean(checked.plan)
                self.assertTrue(proof.startswith("by"))
                self.assertNotIn("sorry", proof)
                self.assertNotIn("MatchingProofs.Reference", proof)
                self.assertEqual(task_by_id(task)["declaration"], lean_export.DECLARATIONS[task])

    def test_missing_or_wrong_compiled_fact_cannot_enter_frozen_backend(self):
        for task in TASKS:
            context, goal = lang.compile_search_context(REFERENCES[task], task=task)
            bad = dict(context)
            premise = next(name for name, value in bad.items()
                           if isinstance(value, proof_plan.Fact) and value.kind == "subset")
            bad.pop(premise)
            with self.subTest(task=task), self.assertRaisesRegex(ValueError, "Context"):
                matching_search.search(task=task, context=bad, goal=goal)
            with self.assertRaisesRegex(ValueError, "Goal"):
                matching_search.search(task=task, context=context,
                                       goal=proof_plan.Fact("le", (proof_plan.card(context["M"]),
                                                                  proof_plan.card(context["M"]))))


class TransferPipelineTests(unittest.TestCase):
    def fixture(self, root, task, statement):
        source = root / "runs/statements/model"
        source.mkdir(parents=True)
        text = json.dumps(statement) + "\n"
        candidate = source / "candidate.json"
        candidate.write_text(text)
        response = source / "response.json"
        response.write_text(json.dumps({"done": True, "done_reason": "stop", "response": text,
                                        "prompt_eval_count": 101, "eval_count": 77}))
        digest = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
        metadata = {"task_id": task, "language_version": "v2", "status": "STRUCTURE_VALID",
                    "candidate_file": "candidate.json", "candidate_sha256": digest(candidate),
                    "model_calls": 1, "mode": "cheap", "seed": 0, "grammar": False,
                    "calls": [{"call_id": "call-01", "response_file": "response.json",
                               "response_sha256": digest(response)}],
                    "rounds": [{"status": "STRUCTURE_VALID", "call_ids": ["call-01"],
                                "candidate_sha256": digest(candidate)}],
                    "usage": {"prompt_eval_count": 101, "eval_count": 77}, "usage_known": True}
        (source / "metadata.json").write_text(json.dumps(metadata))

    def execute(self, root, task):
        with patch.object(pipeline, "ROOT", root), patch.object(pipeline, "SOURCE_FILES", ()), \
             patch.object(pipeline.subprocess, "run", return_value=SimpleNamespace(stdout="fixture")), \
             redirect_stdout(io.StringIO()):
            return pipeline.run("model", "pipeline", verify=False, task=task,
                                audit_policy="unused_symbols_v2")

    def test_actual_response_is_audited_before_search_and_never_counted_as_lean_without_check(self):
        real_search = matching_search.search
        for task in TASKS:
            with self.subTest(task=task), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                self.fixture(root, task, renamed_variant(task))

                def search(**options):
                    audit = json.loads((root / "runs/statement_pipeline/pipeline/faithfulness.json").read_text())
                    self.assertTrue(audit["faithful"])
                    self.assertEqual(options["task"], task)
                    self.assertEqual(options["context"], proof_plan.task_context(task))
                    return real_search(**options)

                def export(plan_path, run_id, verify):
                    self.assertFalse(verify)
                    self.assertEqual(json.loads(plan_path.read_text())["task"], task)
                    return {"status": "EXPORTED", "lean_verified": False,
                            "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(),
                            "nodes": len(json.loads(plan_path.read_text())["nodes"])}

                with patch.object(pipeline.matching_search, "search", side_effect=search), \
                     patch.object(pipeline.lean_export, "run", side_effect=export):
                    result = self.execute(root, task)
                self.assertEqual(result["status"], "EXPORTED")
                self.assertTrue(result["faithful"])
                self.assertFalse(result["end_to_end_success"])
                self.assertEqual(result["usage"], {"prompt_eval_count": 101, "eval_count": 77})

    def test_semantically_wrong_actual_output_is_not_replaced_by_reference(self):
        for task in TASKS:
            with self.subTest(task=task), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                raw = deepcopy(REFERENCES[task])
                subset = subset_clause(raw)
                subset["small"], subset["large"] = subset["large"], subset["small"]
                self.fixture(root, task, raw)
                with patch.object(pipeline.matching_search, "search") as search, \
                     patch.object(pipeline.lean_export, "run") as export:
                    result = self.execute(root, task)
                search.assert_not_called()
                export.assert_not_called()
                self.assertEqual(result["status"], "FAITHFULNESS_REJECTED")
                self.assertEqual(result["usage"]["eval_count"], 77)

    def test_final_candidate_cannot_be_swapped_after_recording_actual_response(self):
        for task in TASKS:
            with self.subTest(task=task), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                wrong = deepcopy(REFERENCES[task])
                wrong["assumptions"] = []
                self.fixture(root, task, wrong)
                candidate = root / "runs/statements/model/candidate.json"
                candidate.write_text(json.dumps(REFERENCES[task]) + "\n")
                with patch.object(pipeline.matching_search, "search") as search:
                    result = self.execute(root, task)
                search.assert_not_called()
                self.assertEqual(result["status"], "LINEAGE_REJECTED")


class TransferComparisonAccountingTests(unittest.TestCase):
    def protocol(self):
        import run_konig_transfer as runner
        cohorts = []
        for index, task in enumerate(TASKS):
            for seed in (0, 1, 2):
                for mode in ("cheap", "think"):
                    cohorts.append({
                        "task": task, "mode": mode, "seed": seed,
                        "run_ids": {policy: f"test-t{index}-{mode}-s{seed}-{policy}"
                                    for policy in runner.POLICIES},
                        "fresh_seeds": [1000 + 10 * seed + number for number in (1, 2, 3)],
                        "repair_seeds": [seed] * 3,
                    })
        return {
            "run_id": "test-transfer", "tasks": list(TASKS),
            "policies": list(runner.POLICIES), "language_version": "v2",
            "audit_policy": "unused_symbols_v2", "max_new_calls_per_continuation": 3,
            "cohorts": cohorts, "max_unique_model_calls": 126,
            "max_unique_output_tokens": 645120,
        }

    def row(self, cohort, policy, extra_calls=0):
        initial = policy == "one_shot"
        return {
            "task": cohort["task"], "mode": cohort["mode"], "seed": cohort["seed"],
            "route": policy, "run_id": cohort["run_ids"][policy],
            "generation_run_id": cohort["run_ids"]["one_shot"],
            "status": "FAITHFULNESS_REJECTED", "accepted": False,
            "generation_status": "STRUCTURE_VALID", "structure_valid": True,
            "faithful": False, "lean_verified": False, "model_calls": 1 + extra_calls,
            "input_tokens": 10 + 6 * extra_calls, "output_tokens": 20 + 8 * extra_calls,
            "known_input_tokens": 10 + 6 * extra_calls,
            "known_output_tokens": 20 + 8 * extra_calls, "usage_known": True,
            "incremental_model_calls": 1 if initial else extra_calls,
            "known_incremental_model_calls": 1 if initial else extra_calls,
            "incremental_input_tokens": 10 if initial else 6 * extra_calls,
            "incremental_output_tokens": 20 if initial else 8 * extra_calls,
            "known_incremental_input_tokens": 10 if initial else 6 * extra_calls,
            "known_incremental_output_tokens": 20 if initial else 8 * extra_calls,
            "incremental_usage_known": True, "verification_seconds": 4,
            "generation_wall_seconds": 2 + 3 * extra_calls,
            "incremental_model_wall_seconds": 2 if initial else 3 * extra_calls,
            "pipeline_run_id": cohort["run_ids"]["one_shot"] + "-proof",
            "pipeline_report_sha256": "frozen-report",
        }

    def test_shared_initials_count_once_in_unique_spend_not_once_per_policy(self):
        import run_konig_transfer as runner
        records = [self.row(cohort, policy) for cohort in self.protocol()["cohorts"]
                   for policy in runner.POLICIES]
        result = runner.summarize(records)
        self.assertEqual(result["totals"]["model_calls"], 54)  # Policy accounting deliberately overlaps.
        unique = result["unique_inference_spend"]["totals"]
        self.assertEqual(unique["model_calls"], 18)
        self.assertEqual((unique["input_tokens"], unique["output_tokens"]), (180, 360))
        self.assertEqual(len(result["by_task"]), 3)
        self.assertEqual(unique["generation_wall_seconds"], 36)

    def test_all_new_calls_count_once_alongside_shared_initials(self):
        import run_konig_transfer as runner
        records = [self.row(cohort, policy, extra_calls={"one_shot": 0, "structural_repair": 1,
                                                       "fresh_resample": 2}[policy])
                   for cohort in self.protocol()["cohorts"] for policy in runner.POLICIES]
        unique = runner.summarize(records)["unique_inference_spend"]["totals"]
        self.assertEqual(unique["model_calls"], 72)
        self.assertEqual(unique["input_tokens"], 18 * (10 + 6 + 12))
        self.assertEqual(unique["output_tokens"], 18 * (20 + 8 + 16))
        self.assertEqual(unique["generation_wall_seconds"], 18 * (2 + 3 + 6))

    def test_unknown_initial_usage_remains_unknown_when_terminal_result_reused(self):
        import run_konig_transfer as runner
        cohort = self.protocol()["cohorts"][0]
        baseline = self.row(cohort, "one_shot")
        baseline.update(input_tokens=None, output_tokens=None, usage_known=False,
                        incremental_input_tokens=None, incremental_output_tokens=None,
                        incremental_usage_known=False)
        records = [baseline] + [runner.reuse_terminal(cohort, policy, baseline)
                                for policy in runner.POLICIES[1:]]
        unique = runner.summarize(records)["unique_inference_spend"]["totals"]
        self.assertFalse(unique["usage_known"])
        self.assertIsNone(unique["input_tokens"])
        self.assertIsNone(unique["output_tokens"])
        self.assertEqual(unique["known_input_tokens"], 10)
        self.assertEqual(unique["known_output_tokens"], 20)

    def test_terminal_reuse_preserves_success_or_failure_and_cost_without_new_calls(self):
        import run_konig_transfer as runner
        cohort = self.protocol()["cohorts"][0]
        for status, accepted in (("ACCEPTED", True), ("FAITHFULNESS_REJECTED", False),
                                 ("TRANSLATION_REJECTED", False)):
            baseline = self.row(cohort, "one_shot")
            baseline.update(status=status, accepted=accepted, faithful=accepted, lean_verified=accepted)
            before = deepcopy(baseline)
            for policy in runner.POLICIES[1:]:
                with self.subTest(status=status, policy=policy):
                    reused = runner.reuse_terminal(cohort, policy, baseline)
                    for key in ("status", "accepted", "faithful", "lean_verified", "model_calls",
                                "input_tokens", "output_tokens", "pipeline_run_id", "pipeline_report_sha256"):
                        self.assertEqual(reused[key], baseline[key])
                    self.assertEqual(reused["run_id"], cohort["run_ids"][policy])
                    self.assertEqual(reused["incremental_model_calls"], 0)
                    self.assertEqual(reused["incremental_input_tokens"], 0)
                    self.assertEqual(reused["incremental_output_tokens"], 0)
                    self.assertEqual(reused["verification_seconds"], 0)
                    self.assertEqual(reused["incremental_model_wall_seconds"], 0)
                    self.assertTrue(reused["verification_reused"])
            self.assertEqual(baseline, before)

    def test_protocol_registers_complete_18_cohort_grid_and_fixed_worst_case_budget(self):
        import run_konig_transfer as runner
        self.assertEqual(runner.validate_protocol(self.protocol()), (126, 645120))

    def test_protocol_rejects_duplicates_missing_coverage_changed_seeds_or_budgets(self):
        import run_konig_transfer as runner
        cases = []
        bad = self.protocol()
        bad["cohorts"].pop()
        cases.append(bad)
        bad = self.protocol()
        bad["cohorts"][1]["run_ids"]["one_shot"] = bad["cohorts"][0]["run_ids"]["one_shot"]
        cases.append(bad)
        bad = self.protocol()
        first, second = bad["cohorts"][:2]
        second.update(task=first["task"], mode=first["mode"], seed=first["seed"])
        cases.append(bad)
        for field in ("fresh_seeds", "repair_seeds"):
            bad = self.protocol()
            bad["cohorts"][0][field][0] += 1
            cases.append(bad)
        bad = self.protocol()
        bad["cohorts"][0]["seed"] = True
        cases.append(bad)
        for field in ("max_unique_model_calls", "max_unique_output_tokens"):
            bad = self.protocol()
            bad[field] += 1
            cases.append(bad)
        for index, bad in enumerate(cases):
            with self.subTest(case=index), self.assertRaises(ValueError):
                runner.validate_protocol(bad)


if __name__ == "__main__":
    unittest.main()

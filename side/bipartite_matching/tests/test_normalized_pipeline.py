"""Posthoc normalization integration controls; no model or Lean processes."""
from contextlib import redirect_stdout
import copy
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
import matching_search
import statement_pipeline as pipeline
import test_projection_pipeline as fixtures


class NormalizedPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "runs/statements/projection-model"
        self.source.mkdir(parents=True)

    def fixture(self, statement=None, **changes):
        return fixtures.ProjectionPipelineTests.fixture(self, statement, **changes)

    @staticmethod
    def redundant_statement():
        statement = copy.deepcopy(fixtures.PROJECTION)
        statement["symbols"] += [
            {"name": "left_endpoints", "type": "left"},
            {"name": "right_endpoints", "type": "right"},
        ]
        return statement

    def execute(self, run_id, policy=None):
        options = {} if policy is None else {"audit_policy": policy}
        with patch.object(pipeline, "ROOT", self.root), \
             patch.object(pipeline, "SOURCE_FILES", ()), \
             patch.object(pipeline.subprocess, "run", return_value=SimpleNamespace(stdout="fixture")), \
             redirect_stdout(io.StringIO()):
            return pipeline.run("projection-model", run_id, verify=False,
                                task="matching_projections", **options)

    def fake_export(self, plan_path, run_id, verify):
        self.assertFalse(verify)
        plan = json.loads(plan_path.read_text())
        self.assertEqual(plan["task"], "matching_projections")
        self.assertEqual(len(plan["nodes"]), 5)
        return {"status": "EXPORTED", "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(),
                "lean_verified": False, "nodes": len(plan["nodes"])}

    def test_explicit_policy_replays_same_raw_candidate_and_retains_strict_result(self):
        statement = self.redundant_statement()
        self.fixture(statement)
        original_bytes = {name: (self.source / name).read_bytes()
                          for name in ("candidate.json", "response.json", "metadata.json")}
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            strict = self.execute("strict-replay")
        self.assertEqual(strict["audit_policy"], "strict_v1")
        self.assertEqual(strict["status"], "FAITHFULNESS_REJECTED")
        search.assert_not_called()
        export.assert_not_called()
        strict_path = self.root / "runs/statement_pipeline/strict-replay/report.json"
        strict_bytes = strict_path.read_bytes()
        real_search = matching_search.search

        def observed_search(**options):
            self.assertEqual(options["task"], "matching_projections")
            self.assertEqual(set(options["context"]), {"E", "M", "hM"})
            self.assertEqual(options["goal"].kind, "and")
            audit_path = self.root / "runs/statement_pipeline/normalized-replay/faithfulness.json"
            audit = json.loads(audit_path.read_text())
            self.assertEqual(audit["policy"], "unused_symbols_v2")
            self.assertTrue(audit["faithful"])
            return real_search(**options)

        with patch.object(pipeline.matching_search, "search", side_effect=observed_search), \
             patch.object(pipeline.lean_export, "run", side_effect=self.fake_export):
            result = self.execute("normalized-replay", "unused_symbols_v2")
        self.assertEqual(result["status"], "EXPORTED")
        self.assertTrue(result["faithful"])
        self.assertFalse(result["end_to_end_success"])
        self.assertEqual(result["plan_nodes"], 5)
        out = self.root / "runs/statement_pipeline/normalized-replay"
        self.assertEqual((out / "statement.json").read_bytes(), original_bytes["candidate.json"])
        normalized = json.loads((out / "normalized_statement.json").read_text())
        self.assertEqual(normalized["symbols"], fixtures.PROJECTION["symbols"])
        self.assertEqual(normalized["assumptions"], statement["assumptions"])
        self.assertEqual(normalized["goal"], statement["goal"])
        self.assertEqual(result["removed_symbols"], ["left_endpoints", "right_endpoints"])
        normalization = json.loads((out / "normalization.json").read_text())
        self.assertTrue(normalization["logical_clauses_unchanged"])
        self.assertEqual(normalization["original_statement_sha256"],
                         hashlib.sha256(original_bytes["candidate.json"]).hexdigest())
        self.assertEqual(normalization["normalized_statement_sha256"],
                         hashlib.sha256((out / "normalized_statement.json").read_bytes()).hexdigest())
        for name, value in original_bytes.items():
            self.assertEqual((self.source / name).read_bytes(), value)
        self.assertEqual(strict_path.read_bytes(), strict_bytes)

    def test_replay_reports_no_new_calls_but_attributes_original_cost(self):
        self.fixture(self.redundant_statement())
        with patch.object(pipeline.lean_export, "run", side_effect=self.fake_export):
            result = self.execute("cost-replay", "unused_symbols_v2")
        self.assertEqual(result["model_calls"], 1)
        self.assertEqual(result["usage"], {"prompt_eval_count": 101, "eval_count": 77})
        self.assertTrue(result["usage_known"])
        self.assertEqual(result["new_model_calls"], 0)
        self.assertEqual(result["new_input_tokens"], 0)
        self.assertEqual(result["new_output_tokens"], 0)

    def test_raw_candidate_tampering_stops_before_normalization(self):
        self.fixture(self.redundant_statement())
        (self.source / "candidate.json").write_text(json.dumps(fixtures.PROJECTION) + "\n")
        with patch.object(pipeline, "erase_unused_symbols") as normalize, \
             patch.object(pipeline.matching_search, "search") as search:
            result = self.execute("tampered-replay", "unused_symbols_v2")
        self.assertEqual(result["status"], "LINEAGE_REJECTED")
        normalize.assert_not_called()
        search.assert_not_called()
        self.assertEqual(result["usage"]["eval_count"], 77)

    def test_extra_cover_assumption_and_its_symbols_are_not_erased(self):
        wrong = self.redundant_statement()
        wrong["assumptions"].append({
            "predicate": "cover", "edges": "E", "left": "left_endpoints", "right": "right_endpoints"})
        self.fixture(wrong)
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            result = self.execute("cover-replay", "unused_symbols_v2")
        self.assertEqual(result["status"], "FAITHFULNESS_REJECTED")
        self.assertEqual(result["removed_symbols"], [])
        search.assert_not_called()
        export.assert_not_called()
        out = self.root / "runs/statement_pipeline/cover-replay/normalized_statement.json"
        self.assertEqual(json.loads(out.read_text()), wrong)

    def test_faulty_normalizer_cannot_rewrite_a_goal_into_the_reference(self):
        wrong = self.redundant_statement()
        for comparison in wrong["goal"]["all"]:
            comparison["right"] = copy.deepcopy(comparison["left"])
        self.fixture(wrong)
        substituted = {"statement": copy.deepcopy(fixtures.PROJECTION),
                       "removed_symbols": ["left_endpoints", "right_endpoints"]}
        with patch.object(pipeline, "erase_unused_symbols", return_value=substituted), \
             patch.object(pipeline.statement_lang, "audit_statement") as audit, \
             patch.object(pipeline.matching_search, "search") as search:
            result = self.execute("faulty-normalizer", "unused_symbols_v2")
        self.assertEqual(result["status"], "INFRASTRUCTURE_ERROR")
        self.assertEqual(result["phase"], "normalization")
        self.assertIn("Normalizer changed", result["error"])
        self.assertFalse(result["end_to_end_success"])
        self.assertEqual(result["usage"]["eval_count"], 77)
        audit.assert_not_called()
        search.assert_not_called()

    def test_tautologies_remain_rejected_after_unused_binders_are_removed(self):
        wrong = self.redundant_statement()
        for comparison in wrong["goal"]["all"]:
            comparison["right"] = copy.deepcopy(comparison["left"])
        self.fixture(wrong)
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            result = self.execute("tautology-replay", "unused_symbols_v2")
        self.assertEqual(result["status"], "FAITHFULNESS_REJECTED")
        self.assertEqual(result["removed_symbols"], ["left_endpoints", "right_endpoints"])
        search.assert_not_called()
        export.assert_not_called()
        out = self.root / "runs/statement_pipeline/tautology-replay/normalized_statement.json"
        normalized = json.loads(out.read_text())
        self.assertEqual(normalized["goal"], wrong["goal"])
        self.assertEqual(normalized["assumptions"], wrong["assumptions"])
        self.assertFalse(result["end_to_end_success"])


if __name__ == "__main__":
    unittest.main()

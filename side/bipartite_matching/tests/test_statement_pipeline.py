"""Lineage and faithfulness integration controls, with no model or Lean process."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_pipeline as pipeline
import matching_search

REFERENCE = json.loads((ROOT / "statements/weak_duality.reference.json").read_text())


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "runs/statements/model-test"
        self.source.mkdir(parents=True)

    def fixture(self, statement=None):
        text = json.dumps(REFERENCE if statement is None else statement) + "\n"
        candidate = self.source / "candidate.json"
        candidate.write_text(text)
        response = self.source / "call-0.response.json"
        response.write_text(json.dumps({"done": True, "done_reason": "stop",
                                      "response": text, "prompt_eval_count": 100, "eval_count": 80}))
        digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        metadata = {
            "run_id": "model-test", "status": "STRUCTURE_VALID",
            "candidate_file": "candidate.json", "candidate_sha256": digest(candidate),
            "model_calls": 1, "mode": "cheap", "seed": 0, "grammar": False,
            "calls": [{"call_id": "call-0", "response_file": response.name,
                       "response_sha256": digest(response)}],
            "rounds": [{"status": "STRUCTURE_VALID", "call_ids": ["call-0"],
                        "candidate_sha256": digest(candidate)}],
            "usage": {"prompt_eval_count": 100, "eval_count": 80}, "usage_known": True,
        }
        (self.source / "metadata.json").write_text(json.dumps(metadata))
        return metadata

    def execute(self, verify=True):
        with patch.object(pipeline, "ROOT", self.root), \
             patch.object(pipeline, "SOURCE_FILES", ()), \
             patch.object(pipeline.subprocess, "run", return_value=SimpleNamespace(stdout="test")):
            return pipeline.run("model-test", "pipeline-test", verify=verify)

    def test_lineage_binds_actual_response(self):
        meta = self.fixture()
        result = pipeline._bind_candidate(self.source, meta)
        self.assertEqual(result, (self.source / "candidate.json").read_bytes())

    def test_candidate_tampering_rejected(self):
        meta = self.fixture()
        (self.source / "candidate.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "digest"):
            pipeline._bind_candidate(self.source, meta)

    def test_both_candidate_hashes_cannot_hide_response_mismatch(self):
        meta = self.fixture()
        (self.source / "candidate.json").write_text("{}\n")
        digest = hashlib.sha256(b"{}\n").hexdigest()
        meta["candidate_sha256"] = digest
        meta["rounds"][-1]["candidate_sha256"] = digest
        with self.assertRaisesRegex(ValueError, "actual model response"):
            pipeline._bind_candidate(self.source, meta)

    def test_incomplete_final_response_rejected(self):
        meta = self.fixture()
        path = self.source / meta["calls"][-1]["response_file"]
        path.write_text(json.dumps({"done": True, "done_reason": "length", "response": "{}"}))
        meta["calls"][-1]["response_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaisesRegex(ValueError, "incomplete"):
            pipeline._bind_candidate(self.source, meta)

    def test_translation_failure_has_no_search_or_reference_fallback(self):
        meta = self.fixture()
        meta.update(status="STRUCTURE_REJECTED", model_calls=3)
        (self.source / "metadata.json").write_text(json.dumps(meta))
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            report = self.execute()
        search.assert_not_called()
        export.assert_not_called()
        self.assertEqual(report["status"], "TRANSLATION_REJECTED")
        self.assertFalse(report["end_to_end_success"])
        self.assertEqual(report["model_calls"], 3)

    def test_wrong_goal_is_rejected_before_search(self):
        wrong = copy.deepcopy(REFERENCE)
        wrong["goal"]["relation"] = "ge"
        self.fixture(wrong)
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            report = self.execute()
        search.assert_not_called()
        export.assert_not_called()
        self.assertEqual(report["status"], "FAITHFULNESS_REJECTED")
        self.assertFalse(report["end_to_end_success"])
        self.assertFalse(report["faithful"])

    def test_supplied_context_reaches_search_after_audit_is_saved(self):
        self.fixture()
        real_search = matching_search.search

        def checked_search(**options):
            self.assertEqual(set(options), {"context", "goal", "task"})
            self.assertEqual(options["task"], "weak_duality")
            audit_path = self.root / "runs/statement_pipeline/pipeline-test/faithfulness.json"
            self.assertTrue(json.loads(audit_path.read_text())["faithful"])
            return real_search(**options)

        def fake_export(path, run_id, verify):
            self.assertFalse(verify)
            return {"plan_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                    "status": "EXPORTED", "lean_verified": False, "nodes": 17}

        with patch.object(pipeline.matching_search, "search", side_effect=checked_search), \
             patch.object(pipeline.lean_export, "run", side_effect=fake_export):
            report = self.execute(verify=False)
        self.assertTrue(report["faithful"])
        self.assertTrue(report["search_performed"])
        self.assertEqual(report["status"], "EXPORTED")
        self.assertFalse(report["end_to_end_success"])
        self.assertEqual(report["usage"]["eval_count"], 80)

    def test_exporter_cannot_substitute_another_plan(self):
        self.fixture()
        with patch.object(pipeline.lean_export, "run",
                          return_value={"plan_sha256": "wrong", "status": "ACCEPTED",
                                        "lean_verified": True}):
            with self.assertRaisesRegex(RuntimeError, "differs"):
                self.execute()


if __name__ == "__main__":
    unittest.main()

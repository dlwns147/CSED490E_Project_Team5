"""Mocked multi-task lineage controls; no model server or Lean process is invoked."""
from contextlib import ExitStack, redirect_stdout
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
import statement_model as model_runner
import statement_pipeline as pipeline

PROJECTION = {
    "schema_version": 2,
    "symbols": [{"name": "E", "type": "edges"}, {"name": "M", "type": "edges"}],
    "assumptions": [{"predicate": "matching", "edges": "E", "matching": "M"}],
    "goal": {"all": [
        {"relation": "eq", "left": [{"image": "left", "set": "M"}], "right": ["M"]},
        {"relation": "eq", "left": [{"image": "right", "set": "M"}], "right": ["M"]},
    ]},
}


class ProjectionModelTaskTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.config = {
            "model": "fixture", "prompt_format": "qwen3-official-raw-v1",
            "options": {"num_ctx": 32768, "temperature": 0.6, "top_p": 0.95, "top_k": 20},
            "budgets": {"cheap": 2048, "think": 8192},
        }
        self.schema = {"type": "object", "properties": {"schema_version": {"const": 2}}}
        names = set(model_runner.source_files()) | set(model_runner.source_files("matching_projections"))
        files = {name: b"fixture source" for name in names}
        files.update({
            "statements/weak_duality.txt": b"WEAK_TASK_ONLY",
            "statements/matching_projections.txt": b"PROJECTION_ENGLISH_TASK_ONLY",
            "prompts/statement_language_v1.txt": b"GENERIC_V1_GUIDE",
            "prompts/statement_language_v2.txt": b"GENERIC_V2_GUIDE",
            "statements/schema_v1.json": b'{"type":"object","properties":{"schema_version":{"const":1}}}',
            "statements/schema_v2.json": json.dumps(self.schema).encode(),
            "configs/model.json": json.dumps(self.config).encode(),
            "configs/model-lock.json": json.dumps({
                "model": {"name": "fixture", "digest": "fixture-digest"},
                "engine_version": "fixture-version",
            }).encode(),
            "statements/matching_projections.reference.json": b"SECRET_REFERENCE_ANSWER",
            "proofs/references/matching_projections.leanproof": b"SECRET_PROOF",
        })
        for name, data in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.stack.enter_context(patch.object(model_runner, "ROOT", self.root))
        self.stack.enter_context(patch.object(model_runner.model, "load_config", return_value=self.config))
        self.server = self.stack.enter_context(patch.object(
            model_runner.model, "server_start", return_value={"version": "fixture-version"}))
        self.stack.enter_context(patch.object(
            model_runner.model, "model_info",
            return_value={"digest": "fixture-digest", "details": {"family": "qwen3"}}))
        self.api = self.stack.enter_context(patch.object(
            model_runner.model, "api",
            return_value={"done": True, "done_reason": "stop",
                          "response": json.dumps(PROJECTION), "prompt_eval_count": 101, "eval_count": 77}))
        self.stack.enter_context(patch.object(
            model_runner.subprocess, "run",
            side_effect=lambda cmd, **kw: SimpleNamespace(stdout="fixture-commit" if "rev-parse" in cmd else "")))

    def test_projection_default_selects_v2_and_only_selected_task_sources(self):
        with redirect_stdout(io.StringIO()):
            result = model_runner.generate("cheap", 1, "projection-fixture", task="matching_projections")
        self.assertEqual(result["task_id"], "matching_projections")
        self.assertEqual(result["language_version"], "v2")
        self.assertEqual(result["status"], "STRUCTURE_VALID")
        self.assertEqual(result["model_calls"], 1)
        prompt = self.api.call_args.args[1]["prompt"]
        self.assertIn("PROJECTION_ENGLISH_TASK_ONLY", prompt)
        self.assertIn("GENERIC_V2_GUIDE", prompt)
        for excluded in ("WEAK_TASK_ONLY", "GENERIC_V1_GUIDE", "SECRET_REFERENCE_ANSWER", "SECRET_PROOF"):
            self.assertNotIn(excluded, prompt)
        sources = result["source_sha256"]
        self.assertIn("statements/matching_projections.txt", sources)
        self.assertIn("statements/schema_v2.json", sources)
        self.assertIn("prompts/statement_language_v2.txt", sources)
        for excluded in ("statements/weak_duality.txt", "statements/schema_v1.json",
                         "statements/matching_projections.reference.json"):
            self.assertNotIn(excluded, sources)
        for name, digest in sources.items():
            self.assertEqual(digest, hashlib.sha256((self.root / name).read_bytes()).hexdigest())

    def test_projection_formatter_receives_actual_v2_schema_and_both_costs_count(self):
        with redirect_stdout(io.StringIO()):
            result = model_runner.generate(
                "think", 2, "projection-fixture", grammar=True, task="matching_projections")
        self.assertEqual(self.api.call_count, 2)
        self.assertEqual(self.api.call_args_list[-1].args[1]["format"], self.schema)
        self.assertIn(json.dumps(PROJECTION), self.api.call_args_list[-1].args[1]["prompt"])
        self.assertEqual(result["usage"], {"prompt_eval_count": 202, "eval_count": 154})
        self.assertEqual(result["language_version"], "v2")

    def test_projection_cannot_select_v1_before_model_call(self):
        with self.assertRaisesRegex(ValueError, "language"):
            model_runner.generate(
                "cheap", 0, "projection-fixture", task="matching_projections", language_version="v1")
        self.server.assert_not_called()
        self.api.assert_not_called()

    def test_legacy_default_and_explicit_v1_requests_remain_identical(self):
        default = model_runner.prepare("cheap", 4)
        explicit = model_runner.prepare("cheap", 4, task="weak_duality", language_version="v1")
        self.assertEqual(default, explicit)
        default_request = model_runner.make_request(self.config["model"], default[0], default[-1], "cheap", 4)
        explicit_request = model_runner.make_request(self.config["model"], explicit[0], explicit[-1], "cheap", 4)
        self.assertEqual(default_request, explicit_request)
        self.assertNotIn("GENERIC_V2_GUIDE", default_request[0]["prompt"])

    def test_weak_task_can_explicitly_use_shared_v2_language(self):
        prepared = model_runner.prepare("cheap", 0, task="weak_duality", language_version="v2")
        self.assertIn("WEAK_TASK_ONLY", prepared[-1])
        self.assertIn("GENERIC_V2_GUIDE", prepared[-1])
        self.assertNotIn("PROJECTION_ENGLISH_TASK_ONLY", prepared[-1])


class ProjectionPipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "runs/statements/projection-model"
        self.source.mkdir(parents=True)

    def fixture(self, statement=None, **metadata_changes):
        text = json.dumps(PROJECTION if statement is None else statement) + "\n"
        candidate_path = self.source / "candidate.json"
        candidate_path.write_text(text)
        response_path = self.source / "response.json"
        response_path.write_text(json.dumps({
            "done": True, "done_reason": "stop", "response": text,
            "prompt_eval_count": 101, "eval_count": 77,
        }))
        digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        metadata = {
            "run_id": "projection-model", "task_id": "matching_projections", "language_version": "v2",
            "status": "STRUCTURE_VALID", "candidate_file": "candidate.json",
            "candidate_sha256": digest(candidate_path), "model_calls": 1,
            "mode": "cheap", "seed": 0, "grammar": False,
            "calls": [{"call_id": "call-01", "response_file": response_path.name,
                       "response_sha256": digest(response_path)}],
            "rounds": [{"status": "STRUCTURE_VALID", "call_ids": ["call-01"],
                        "candidate_sha256": digest(candidate_path)}],
            "usage": {"prompt_eval_count": 101, "eval_count": 77}, "usage_known": True,
        }
        metadata.update(metadata_changes)
        (self.source / "metadata.json").write_text(json.dumps(metadata))
        return metadata

    def execute(self, task=None):
        with patch.object(pipeline, "ROOT", self.root), \
             patch.object(pipeline, "SOURCE_FILES", ()), \
             patch.object(pipeline.subprocess, "run", return_value=SimpleNamespace(stdout="fixture")), \
             redirect_stdout(io.StringIO()):
            return pipeline.run("projection-model", "projection-pipeline", verify=False, task=task)

    def test_actual_projection_context_and_plan_reach_selected_backend(self):
        self.fixture()
        real_search = matching_search.search

        def search(**options):
            self.assertEqual(options["task"], "matching_projections")
            self.assertEqual(set(options["context"]), {"E", "M", "hM"})
            self.assertEqual(options["goal"].kind, "and")
            audit_path = self.root / "runs/statement_pipeline/projection-pipeline/faithfulness.json"
            self.assertTrue(json.loads(audit_path.read_text())["faithful"])
            return real_search(**options)

        def export(plan_path, run_id, verify):
            self.assertFalse(verify)
            plan = json.loads(plan_path.read_text())
            self.assertEqual(plan["task"], "matching_projections")
            self.assertEqual(len(plan["nodes"]), 5)
            return {"status": "EXPORTED", "plan_sha256": hashlib.sha256(plan_path.read_bytes()).hexdigest(),
                    "lean_verified": False, "nodes": len(plan["nodes"])}

        with patch.object(pipeline.matching_search, "search", side_effect=search), \
             patch.object(pipeline.lean_export, "run", side_effect=export):
            report = self.execute()
        self.assertEqual(report["task_id"], "matching_projections")
        self.assertEqual(report["status"], "EXPORTED")
        self.assertTrue(report["faithful"])
        self.assertFalse(report["end_to_end_success"])
        self.assertEqual(report["usage"]["eval_count"], 77)

    def test_requested_task_mismatch_stops_before_search_and_preserves_paid_usage(self):
        self.fixture()
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            report = self.execute(task="weak_duality")
        search.assert_not_called()
        export.assert_not_called()
        self.assertIn("differs", report["error"])
        self.assertFalse(report["end_to_end_success"])
        self.assertEqual(report["model_calls"], 1)
        self.assertEqual(report["usage"], {"prompt_eval_count": 101, "eval_count": 77})

    def test_schema_version_mismatch_stops_before_faithfulness_and_search(self):
        self.fixture(language_version="v1")
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.statement_lang, "audit_statement") as audit:
            report = self.execute()
        search.assert_not_called()
        audit.assert_not_called()
        self.assertEqual(report["status"], "STRUCTURE_REJECTED")
        self.assertIn("version", report["error"])
        self.assertEqual(report["model_calls"], 1)

    def test_only_one_projection_conclusion_never_reaches_search(self):
        wrong = copy.deepcopy(PROJECTION)
        wrong["goal"] = wrong["goal"]["all"][0]
        self.fixture(wrong)
        with patch.object(pipeline.matching_search, "search") as search, \
             patch.object(pipeline.lean_export, "run") as export:
            report = self.execute()
        search.assert_not_called()
        export.assert_not_called()
        self.assertEqual(report["status"], "FAITHFULNESS_REJECTED")
        self.assertFalse(report["faithful"])

    def test_changed_symbol_in_actual_response_is_not_reference_replaced(self):
        wrong = copy.deepcopy(PROJECTION)
        wrong["goal"]["all"][1]["left"][0]["set"] = "E"
        self.fixture(wrong)
        with patch.object(pipeline.matching_search, "search") as search:
            report = self.execute(task="matching_projections")
        search.assert_not_called()
        self.assertEqual(report["status"], "FAITHFULNESS_REJECTED")


if __name__ == "__main__":
    unittest.main()

"""CPU-only controls for matched preservation-guidance requests and spending."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_konig_preservation as runner


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class PreservationRunnerTests(unittest.TestCase):
    def fixture(self, root):
        (root / "configs").mkdir()
        lock = {"model": {"name": "qwen-fixture", "digest": "fixture-digest"},
                "engine_version": "fixture-engine"}
        (root / "configs/model-lock.json").write_text(json.dumps(lock))
        guide = root / "preservation.txt"
        guide.write_text("Preserve every supplied object, assumption, and conclusion.")
        config = {"budgets": {"cheap": 2048, "think": 8192}}
        rows, cohorts, plans = [], [], []
        for task in runner.TASKS:
            for seed in (0, 1, 2):
                for mode in ("cheap", "think"):
                    prefix = task + "-" + mode + "-" + str(seed)
                    baseline_id = prefix + "-base"
                    new_id = prefix + "-guide"
                    cohorts.append({"task": task, "mode": mode, "seed": seed,
                                    "run_ids": {"one_shot": baseline_id, runner.NEW_POLICY: new_id}})
                    plans.append({"run_id": new_id, "baseline_request_sha256": "old",
                                  "guided_request_canonical_sha256": "new",
                                  "guided_prompt_sha256": "prompt"})
                    for route in runner.transfer.POLICIES:
                        rows.append({"task": task, "mode": mode, "seed": seed,
                            "route": route, "run_id": baseline_id if route == "one_shot" else prefix + "-" + route,
                            "generation_run_id": baseline_id, "status": "FAITHFULNESS_REJECTED",
                            "generation_status": "STRUCTURE_VALID", "accepted": False,
                            "model_calls": 1, "input_tokens": 10, "output_tokens": 20,
                            "incremental_model_calls": 1, "incremental_input_tokens": 10,
                            "incremental_output_tokens": 20, "incremental_usage_known": True,
                            "incremental_model_wall_seconds": 2, "generation_wall_seconds": 2,
                            "usage_known": True, "verification_seconds": 0})
        protocol = {"run_id": "fixture-preservation", "tasks": list(runner.TASKS),
                    "policies": list(runner.POLICIES), "language_version": "v2",
                    "audit_policy": "unused_symbols_v2", "model_name": lock["model"]["name"],
                    "model_digest": lock["model"]["digest"], "engine_version": lock["engine_version"],
                    "max_new_model_calls": 18, "max_new_output_tokens": 92160,
                    "per_call_timeout_seconds": 1800,
                    "preservation": {"path": "preservation.txt", "sha256": sha(guide)},
                    "source_sha256": {"preservation.txt": sha(guide)},
                    "cohorts": cohorts, "planned_requests": plans}
        history = {"run_id": "konig-transfer-v1", "records": rows,
                   "unique_inference_spend": {"model_calls": 55, "total_tokens": 147633}}
        return protocol, history, config

    def test_exact_grid_and_budget_validate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); protocol, history, config = self.fixture(root)
            with patch.object(runner, "ROOT", root), patch.object(runner.model, "load_config", return_value=config):
                self.assertEqual(runner.validate_protocol(protocol, history), (18, 92160))

    def test_changed_order_seed_cap_assistance_and_missing_plan_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); protocol, history, config = self.fixture(root)
            variants = []
            q = copy.deepcopy(protocol); q["cohorts"][0], q["cohorts"][1] = q["cohorts"][1], q["cohorts"][0]; variants.append(q)
            q = copy.deepcopy(protocol); q["cohorts"][0]["seed"] = False; variants.append(q)
            q = copy.deepcopy(protocol); q["max_new_model_calls"] = 19; variants.append(q)
            q = copy.deepcopy(protocol); q["max_new_output_tokens"] += 1; variants.append(q)
            q = copy.deepcopy(protocol); q["audit_policy"] = "other"; variants.append(q)
            q = copy.deepcopy(protocol); q["planned_requests"].pop(); variants.append(q)
            q = copy.deepcopy(protocol); q["source_sha256"] = {}; variants.append(q)
            with patch.object(runner, "ROOT", root), patch.object(runner.model, "load_config", return_value=config):
                for q in variants:
                    with self.subTest(variant=variants.index(q)), self.assertRaises(ValueError):
                        runner.validate_protocol(q, history)

    def test_duplicate_or_wrong_baseline_id_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); protocol, history, config = self.fixture(root)
            for mutation in ("duplicate", "baseline"):
                q = copy.deepcopy(protocol)
                if mutation == "duplicate":
                    q["cohorts"][1]["run_ids"][runner.NEW_POLICY] = q["cohorts"][0]["run_ids"][runner.NEW_POLICY]
                else:
                    q["cohorts"][0]["run_ids"]["one_shot"] = "unrelated-base"
                with patch.object(runner, "ROOT", root), patch.object(runner.model, "load_config", return_value=config), self.assertRaises(ValueError):
                    runner.validate_protocol(q, history)

    def matched_fixture(self, root):
        cohort = {"task": runner.TASKS[0], "mode": "think", "seed": 1,
                  "run_ids": {"one_shot": "retained-base", runner.NEW_POLICY: "guided-new"}}
        guide = root / "preservation.txt"; guide.write_text("Preserve all premises.")
        config = {"options": {"num_ctx": 16384}, "budgets": {"think": 8192}}
        base = "Original task and unchanged schema."
        def prepare(mode, seed, task, version, preservation_file=None):
            prompt = base
            if preservation_file:
                prompt += runner.statement_model.PRESERVATION_HEADER + Path(preservation_file).read_text()
            return config, "task", "guide", {"type": "object"}, prompt
        def request(name, config_arg, prompt, mode, seed):
            return {"model": name, "prompt": runner.statement_model.render(runner.statement_model.SYSTEM, prompt, mode),
                    "raw": True, "stream": False, "think": True, "keep_alive": 0,
                    "options": {"seed": seed, "num_predict": 8192, "num_ctx": 16384}}, 1024
        baseline = request("qwen-fixture", config, base, "think", 1)[0]
        q = root / "runs/statements/retained-base/call-01"; q.mkdir(parents=True)
        (q / "request.json").write_text(json.dumps(baseline))
        return cohort, guide, prepare, request, baseline, q

    def test_only_common_appendix_changes_matched_request(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); cohort, guide, prepare, make_request, old, q = self.matched_fixture(root)
            with patch.object(runner, "ROOT", root), patch.object(runner.statement_model, "prepare", side_effect=prepare), \
                 patch.object(runner.statement_model, "make_request", side_effect=make_request), \
                 patch.object(runner.model, "model_name", return_value="qwen-fixture"):
                new, plan, allowance = runner.prepare_matched_request(cohort, guide)
            self.assertEqual({k:v for k,v in old.items() if k != "prompt"},
                             {k:v for k,v in new.items() if k != "prompt"})
            self.assertIn(guide.read_text(), new["prompt"])
            self.assertEqual(plan["baseline_request_sha256"], sha(q / "request.json"))
            self.assertEqual(plan["guided_request_canonical_sha256"], runner.canonical_hash(new))
            self.assertEqual(allowance, 1024)

    def test_baseline_drift_rejected_without_running_model(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); cohort, guide, prepare, make_request, old, q = self.matched_fixture(root)
            old["options"]["seed"] = 7
            (q / "request.json").write_text(json.dumps(old))
            with patch.object(runner, "ROOT", root), patch.object(runner.statement_model, "prepare", side_effect=prepare), \
                 patch.object(runner.statement_model, "make_request", side_effect=make_request), \
                 patch.object(runner.model, "model_name", return_value="qwen-fixture"), \
                 patch.object(runner.model, "server_start") as start, self.assertRaisesRegex(ValueError, "retained baseline"):
                runner.prepare_matched_request(cohort, guide)
            start.assert_not_called()

    def test_hidden_change_to_guided_seed_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); cohort, guide, prepare, make_request, old, q = self.matched_fixture(root)
            def altered(*args):
                req, allowance = make_request(*args)
                if guide.read_text() in args[2]:
                    req["options"]["seed"] = 9
                return req, allowance
            with patch.object(runner, "ROOT", root), patch.object(runner.statement_model, "prepare", side_effect=prepare), \
                 patch.object(runner.statement_model, "make_request", side_effect=altered), \
                 patch.object(runner.model, "model_name", return_value="qwen-fixture"), self.assertRaisesRegex(ValueError, "non-prompt"):
                runner.prepare_matched_request(cohort, guide)

    def test_frozen_request_plan_rejects_hash_change(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); protocol, history, config = self.fixture(root)
            observed = dict(protocol["planned_requests"][0]); observed["guided_prompt_sha256"] = "tampered"
            with patch.object(runner, "ROOT", root), \
                 patch.object(runner, "prepare_matched_request", return_value=({}, observed, 1024)), \
                 self.assertRaisesRegex(ValueError, "registration"):
                runner.preflight_requests(protocol)

    def test_new_usage_excludes_all_retained_baseline_cost(self):
        with tempfile.TemporaryDirectory() as temp:
            protocol, history, config = self.fixture(Path(temp))
            rows = [runner.retained.retained_row(r) for r in runner.baseline_rows(history)]
            new = copy.deepcopy(history["records"][0])
            new.update(route=runner.NEW_POLICY, input_tokens=40, output_tokens=50,
                       incremental_input_tokens=40, incremental_output_tokens=50,
                       incremental_model_calls=1, incremental_model_wall_seconds=3)
            rows.append(new)
            summary = runner.summarize(rows)
            self.assertEqual(summary["new_inference_spend"]["total_tokens"], 90)
            self.assertEqual(summary["new_inference_spend"]["model_calls"], 1)
            self.assertEqual(summary["totals"]["trajectories"], 19)
            self.assertEqual(summary["new_inference_spend"]["model_wall_seconds"], 3)

    def test_one_shot_adapter_preserves_new_generation_identity(self):
        c = {"task": "fixture", "mode": "think", "seed": 1,
             "run_ids": {"one_shot": "old", runner.NEW_POLICY: "new"}}
        adapted = runner.as_new_one_shot(c)
        self.assertEqual(adapted["run_ids"], {"one_shot": "new"})
        self.assertEqual(c["run_ids"]["one_shot"], "old")
        row = runner.label_new_row({"initial_generation_id": "new"}, c)
        self.assertEqual(row["route"], runner.NEW_POLICY)
        self.assertEqual(row["paired_baseline_generation_id"], "old")
        self.assertEqual(row["initial_generation_id"], "new")

    def test_existing_artifact_prevents_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); protocol, _, _=self.fixture(root)
            rid=protocol["cohorts"][0]["run_ids"][runner.NEW_POLICY]
            (root/"runs/proofs"/(rid+"-proof-check")).mkdir(parents=True)
            with patch.object(runner,"ROOT",root),self.assertRaises(FileExistsError):
                runner.ensure_new_ids_unused(protocol)

    def test_actual_request_and_saved_guide_are_checked(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); cohort,guide,prepare,make_request,old,q=self.matched_fixture(root)
            req=make_request("qwen-fixture",{}, "guided", "think",1)[0]
            d=root/"runs/statements/guided-new";call=d/"call-01";call.mkdir(parents=True)
            (d/"preservation.txt").write_bytes(guide.read_bytes())
            (call/"request.json").write_text(json.dumps(req))
            (call/"prompt.txt").write_text(req["prompt"])
            meta={"run_id":"guided-new","task_id":cohort["task"],"mode":"think","seed":1,
                  "model_calls":1,"max_model_calls":1,"grammar":False,"max_repairs":0,
                  "translation_examples_supplied":False,"preservation_guidance_supplied":True,
                  "preservation_sha256":sha(guide),
                  "calls":[{"round":0,"stage":"free","request_file":"call-01/request.json",
                            "options":req["options"],"prompt_sha256":runner.statement_model.digest(req["prompt"].encode())}]}
            proto={"preservation":{"sha256":sha(guide)}}
            with patch.object(runner,"ROOT",root):
                runner.verify_actual_request(cohort,meta,req,proto)
                (d/"preservation.txt").write_text("different")
                with self.assertRaisesRegex(ValueError,"guidance bytes"):
                    runner.verify_actual_request(cohort,meta,req,proto)

    def test_infrastructure_failure_preserves_cost_and_stops(self):
        for failure in ("INFRASTRUCTURE_ERROR","GENERATION_FAILED"):
            with self.subTest(status=failure),tempfile.TemporaryDirectory() as temp:
                root=Path(temp);proto,hist,config=self.fixture(root)
                path=root/"protocol.json";path.write_text(json.dumps(proto));out=root/"run"
                failed=copy.deepcopy(hist["records"][0])
                failed.update(route=runner.NEW_POLICY,status=failure,
                    incremental_input_tokens=17,incremental_output_tokens=31,
                    incremental_model_calls=1)
                with patch.object(runner.comparison,"verify_sources"), \
                     patch.object(runner.retained,"load_historical",return_value=hist), \
                     patch.object(runner,"validate_protocol"), \
                     patch.object(runner,"preflight_requests",return_value={}), \
                     patch.object(runner,"ensure_new_ids_unused",return_value=out), \
                     patch.object(runner,"guide_path",return_value=root/"preservation.txt"), \
                     patch.object(runner.model,"server_start",return_value={"version":proto["engine_version"]}), \
                     patch.object(runner.model,"model_info",return_value={"digest":proto["model_digest"]}), \
                     patch.object(runner.statement_model,"generate",return_value={"status":failure,"error":"outage"}) as generate, \
                     patch.object(runner,"interrupted_row",return_value=failed), \
                     patch.object(runner,"evaluate") as evaluate, \
                     self.assertRaisesRegex(RuntimeError,"outage"):
                    runner.run(path)
                ledger=json.loads((out/"ledger.json").read_text())
                self.assertEqual(ledger["status"],"INTERRUPTED")
                self.assertEqual(len(ledger["records"]),19)
                self.assertEqual(ledger["new_inference_spend"]["total_tokens"],48)
                self.assertEqual(generate.call_count,1)
                evaluate.assert_not_called()


    def test_pipeline_exception_preserves_incurred_inference(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);proto,hist,config=self.fixture(root)
            path=root/"protocol.json";path.write_text(json.dumps(proto));out=root/"run"
            rid=proto["cohorts"][0]["run_ids"][runner.NEW_POLICY]
            charged=copy.deepcopy(hist["records"][0])
            charged.update(route=runner.NEW_POLICY,incremental_input_tokens=19,
                           incremental_output_tokens=37,incremental_model_calls=1)
            with patch.object(runner.comparison,"verify_sources"), \
                 patch.object(runner.retained,"load_historical",return_value=hist), \
                 patch.object(runner,"validate_protocol"), \
                 patch.object(runner,"preflight_requests",return_value={rid:{}}), \
                 patch.object(runner,"ensure_new_ids_unused",return_value=out), \
                 patch.object(runner,"guide_path",return_value=root/"preservation.txt"), \
                 patch.object(runner.model,"server_start",return_value={"version":proto["engine_version"]}), \
                 patch.object(runner.model,"model_info",return_value={"digest":proto["model_digest"]}), \
                 patch.object(runner.statement_model,"generate",return_value={"status":"STRUCTURE_VALID"}), \
                 patch.object(runner,"verify_actual_request"), \
                 patch.object(runner,"generation_row",return_value=charged), \
                 patch.object(runner,"evaluate",side_effect=RuntimeError("pipeline outage")), \
                 self.assertRaisesRegex(RuntimeError,"pipeline outage"):
                runner.run(path)
            ledger=json.loads((out/"ledger.json").read_text())
            self.assertEqual(ledger["status"],"INTERRUPTED")
            self.assertEqual(ledger["records"][-1]["status"],"PIPELINE_ERROR")
            self.assertEqual(ledger["new_inference_spend"]["total_tokens"],56)

    def test_returned_pipeline_error_preserves_row_cost_and_stops(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);proto,hist,config=self.fixture(root)
            path=root/"protocol.json";path.write_text(json.dumps(proto));out=root/"run"
            rid=proto["cohorts"][0]["run_ids"][runner.NEW_POLICY]
            evaluated=copy.deepcopy(hist["records"][0])
            evaluated.update(route=runner.NEW_POLICY,status="INFRASTRUCTURE_ERROR",
                generation_status="STRUCTURE_VALID",pipeline_run_id=rid+"-proof",
                input_tokens=23,output_tokens=41,incremental_input_tokens=23,
                incremental_output_tokens=41,incremental_model_calls=1,
                faithfulness_evaluated=False,lean_verified=False)
            with patch.object(runner.comparison,"verify_sources"), \
                 patch.object(runner.retained,"load_historical",return_value=hist), \
                 patch.object(runner,"validate_protocol"), \
                 patch.object(runner,"preflight_requests",return_value={rid:{}}), \
                 patch.object(runner,"ensure_new_ids_unused",return_value=out), \
                 patch.object(runner,"guide_path",return_value=root/"preservation.txt"), \
                 patch.object(runner.model,"server_start",return_value={"version":proto["engine_version"]}), \
                 patch.object(runner.model,"model_info",return_value={"digest":proto["model_digest"]}), \
                 patch.object(runner.statement_model,"generate",return_value={"status":"STRUCTURE_VALID"}) as generate, \
                 patch.object(runner,"verify_actual_request") as verify, \
                 patch.object(runner,"evaluate",return_value=evaluated) as evaluate, \
                 self.assertRaisesRegex(RuntimeError,"returned an infrastructure error"):
                runner.run(path)
            ledger=json.loads((out/"ledger.json").read_text())
            self.assertEqual(ledger["status"],"INTERRUPTED")
            self.assertEqual(len(ledger["records"]),19)
            self.assertEqual(ledger["records"][-1],evaluated)
            self.assertEqual(ledger["new_inference_spend"]["model_calls"],1)
            self.assertEqual(ledger["new_inference_spend"]["input_tokens"],23)
            self.assertEqual(ledger["new_inference_spend"]["output_tokens"],41)
            self.assertEqual(ledger["new_inference_spend"]["total_tokens"],64)
            self.assertEqual(generate.call_count,1)
            self.assertEqual(verify.call_count,1)
            self.assertEqual(evaluate.call_count,1)

if __name__ == "__main__":
    unittest.main()

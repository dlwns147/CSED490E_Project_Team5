"""CPU-only controls for paired fresh generation, frozen requests and accounting."""
import contextlib
import copy
import io
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_konig_preservation_replication as runner


class ReplicationTests(unittest.TestCase):
    def fixture(self, root):
        config = {"model": "fixture-model", "budgets": {"cheap": 2048, "think": 8192}}
        guide = root / "prompts/preservation.txt"
        guide.parent.mkdir(parents=True)
        guide.write_text("Preserve roles, assumptions and conclusion.")
        lock = root / "configs/model-lock.json"
        lock.parent.mkdir()
        lock.write_text(json.dumps({"model": {"name": "fixture-model", "digest": "fixture-digest"},
                                    "engine_version": "fixture-engine"}))

        def prepare(mode, seed, task, version, preservation_file=None):
            base = "task=" + task + ";mode=" + mode
            if preservation_file:
                base += runner.statement_model.PRESERVATION_HEADER + Path(preservation_file).read_text()
            return config, task, "fixed guide", {"type": "object"}, base

        def make_request(name, conf, base, mode, seed):
            return {"model": name, "raw": True, "stream": False, "keep_alive": 0,
                    "prompt": runner.statement_model.render(runner.statement_model.SYSTEM, base, mode),
                    "options": {"seed": seed, "num_predict": conf["budgets"][mode]}}, 1000

        protocol = {
            "run_id": "fixture-replication", "tasks": list(runner.TASKS),
            "policies": list(runner.POLICIES), "seeds": list(runner.SEEDS),
            "language_version": "v2", "audit_policy": "unused_symbols_v2",
            "per_call_timeout_seconds": 1800, "model_name": "fixture-model",
            "model_digest": "fixture-digest", "engine_version": "fixture-engine",
            "model_settings": config, "search_limits": {"max_attempts": 5000,
                "max_facts": 128, "max_rounds": 20, "timeout": 10},
            "preservation": {"path": str(guide.relative_to(root)),
                             "sha256": runner.proof_check.sha256(guide)},
            "source_sha256": {str(guide.relative_to(root)): runner.proof_check.sha256(guide)},
            "max_new_model_calls": 36, "max_new_output_tokens": 184320,
            "cohorts": [], "planned_requests": [], "reference_request_sha256": {}}
        for ti, task in enumerate(runner.TASKS):
            for si, seed in enumerate(runner.SEEDS):
                for mi, mode in enumerate(runner.MODES):
                    ref = f"old-{ti}-{mode}-s{seed - 3}"
                    cohort = {"task": task, "seed": seed, "mode": mode, "reference_run_id": ref,
                              "arm_order": list(runner.POLICIES[::1 if (ti+si+mi)%2 == 0 else -1]),
                              "run_ids": {p: f"new-{ti}-{mode}-s{seed}-{p.replace('_','-')}"
                                          for p in runner.POLICIES}}
                    path = root / runner.reference_path(cohort)
                    path.parent.mkdir(parents=True)
                    base = prepare(mode, seed-3, task, "v2")[-1]
                    path.write_text(json.dumps(make_request(config["model"], config, base, mode, seed-3)[0]))
                    protocol["reference_request_sha256"][str(path.relative_to(root))] = runner.proof_check.sha256(path)
                    protocol["cohorts"].append(cohort)
        return protocol, config, guide, prepare, make_request

    @contextlib.contextmanager
    def fixture_patches(self, root, config, prepare, make_request):
        with patch.object(runner, "ROOT", root), \
             patch.object(runner.model, "load_config", return_value=config), \
             patch.object(runner.model, "model_name", return_value=config["model"]), \
             patch.object(runner.statement_model, "prepare", side_effect=prepare), \
             patch.object(runner.statement_model, "make_request", side_effect=make_request):
            yield

    def register(self, protocol, guide):
        requests = {}
        for cohort in protocol["cohorts"]:
            pair, plans, _ = runner.prepare_pair(cohort, guide)
            protocol["planned_requests"].extend(plans)
            requests.update({cohort["run_ids"][p]: q for p, q in pair.items()})
        return requests

    def row(self, cohort, policy, accepted=False):
        row = {"task": cohort["task"], "mode": cohort["mode"], "seed": cohort["seed"],
               "run_id": cohort["run_ids"][policy], "initial_generation_id": cohort["run_ids"][policy],
               "pipeline_run_id": cohort["run_ids"][policy]+"-proof",
               "accepted": accepted, "status": "ACCEPTED" if accepted else "TRANSLATION_REJECTED",
               "usage_known": True, "incremental_usage_known": True,
               "incremental_model_wall_seconds": 0.1}
        for key, value in (("model_calls", 1), ("input_tokens", 11), ("output_tokens", 29)):
            row[key] = row["incremental_"+key] = row["known_"+key] = row["known_incremental_"+key] = value
        return runner.label_row(row, cohort, policy)

    def test_complete_balanced_registration_and_new_cost_allowance(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); proto, config, guide, prepare, make = self.fixture(root)
            with self.fixture_patches(root, config, prepare, make):
                requests = self.register(proto, guide)
                self.assertEqual(runner.validate_protocol(proto), (36, 184320))
                self.assertEqual(runner.preflight_requests(proto), requests)
            self.assertEqual(len(requests), 36)
            self.assertEqual(sum(c["arm_order"][0] == "one_shot" for c in proto["cohorts"]), 9)

    def test_only_seed_and_fixed_appendix_change(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); proto, config, guide, prepare, make = self.fixture(root)
            c = proto["cohorts"][0]
            old = json.loads((root / runner.reference_path(c)).read_text())
            with self.fixture_patches(root, config, prepare, make):
                pair, plans, allowance = runner.prepare_pair(c, guide)
            expected = copy.deepcopy(old); expected["options"]["seed"] = c["seed"]
            self.assertEqual(pair["one_shot"], expected)
            self.assertEqual({k:v for k,v in pair["one_shot"].items() if k != "prompt"},
                             {k:v for k,v in pair["preservation_guide"].items() if k != "prompt"})
            self.assertIn(guide.read_text(), pair["preservation_guide"]["prompt"])
            self.assertEqual(allowance, 2000)
            self.assertEqual({p["run_id"] for p in plans}, set(c["run_ids"].values()))

    def test_protocol_drift_and_unbalanced_order_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); proto, config, guide, prepare, make = self.fixture(root)
            with self.fixture_patches(root, config, prepare, make):
                self.register(proto, guide)
                changes = [
                    lambda p: p.update(seeds=[0,1,2]),
                    lambda p: p.update(max_new_model_calls=35),
                    lambda p: p.update(max_new_output_tokens=184321),
                    lambda p: p.update(audit_policy="strict_v1"),
                    lambda p: p["cohorts"][0].update(arm_order=["preservation_guide","one_shot"]),
                    lambda p: p["cohorts"].reverse(),
                    lambda p: p["planned_requests"].pop(),
                    lambda p: p.update(source_sha256={}),
                    lambda p: p["model_settings"].update(model="changed"),
                    lambda p: p["search_limits"].update(max_facts=129),
                    lambda p: p["reference_request_sha256"].pop(next(iter(p["reference_request_sha256"]))),
                    lambda p: p["cohorts"][1]["run_ids"].update(one_shot=p["cohorts"][0]["run_ids"]["one_shot"])]
                for i, mutate in enumerate(changes):
                    q = copy.deepcopy(proto); mutate(q)
                    with self.subTest(index=i), self.assertRaises(ValueError):
                        runner.validate_protocol(q)

    def test_reference_and_baseline_drift_rejected_without_runtime(self):
        for change in ("reference-seed", "prompt", "model"):
            with self.subTest(change=change), tempfile.TemporaryDirectory() as temp:
                root=Path(temp); proto, config, guide, prepare, make=self.fixture(root); c=proto["cohorts"][0]
                path=root/runner.reference_path(c); req=json.loads(path.read_text())
                if change == "reference-seed": req["options"]["seed"]=9
                else: req[change] += " changed"
                path.write_text(json.dumps(req))
                with self.fixture_patches(root,config,prepare,make), \
                     patch.object(runner.model,"server_start") as start, self.assertRaises(ValueError):
                    runner.prepare_pair(c,guide)
                start.assert_not_called()

    def test_guided_nonprompt_drift_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); proto,config,guide,prepare,make=self.fixture(root)
            def altered(*args):
                request,allowance=make(*args)
                if guide.read_text() in args[2]: request["options"]["seed"]=44
                return request,allowance
            with self.fixture_patches(root,config,prepare,altered), self.assertRaisesRegex(ValueError,"non-prompt"):
                runner.prepare_pair(proto["cohorts"][0],guide)

    def test_changed_request_registration_and_reference_hash_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); proto,config,guide,prepare,make=self.fixture(root)
            with self.fixture_patches(root,config,prepare,make):
                self.register(proto,guide)
                q=copy.deepcopy(proto);q["planned_requests"][0]["prompt_sha256"]="tampered"
                with self.assertRaisesRegex(ValueError,"registration"): runner.preflight_requests(q)
                q=copy.deepcopy(proto);q["reference_request_sha256"][next(iter(q["reference_request_sha256"]))]="tampered"
                with self.assertRaisesRegex(ValueError,"reference request changed"): runner.preflight_requests(q)

    def test_either_arm_existing_artifact_prevents_overwrite(self):
        for policy in runner.POLICIES:
            with self.subTest(policy=policy),tempfile.TemporaryDirectory() as temp:
                root=Path(temp);proto,*_=self.fixture(root)
                rid=proto["cohorts"][0]["run_ids"][policy]
                (root/"runs/proofs"/(rid+"-proof-check")).mkdir(parents=True)
                with patch.object(runner,"ROOT",root),self.assertRaises(FileExistsError):
                    runner.ensure_new_ids_unused(proto)

    def test_actual_request_guidance_identity_and_call_count_audited(self):
        for policy in runner.POLICIES:
            with self.subTest(policy=policy),tempfile.TemporaryDirectory() as temp:
                root=Path(temp);proto,config,guide,prepare,make=self.fixture(root);c=proto["cohorts"][0]
                with self.fixture_patches(root,config,prepare,make):
                    pair,_,_=runner.prepare_pair(c,guide)
                    request=pair[policy];rid=c["run_ids"][policy]
                    d=root/"runs/statements"/rid;call=d/"call-01";call.mkdir(parents=True)
                    (call/"request.json").write_text(json.dumps(request));(call/"prompt.txt").write_text(request["prompt"])
                    guided=policy=="preservation_guide"
                    if guided:(d/"preservation.txt").write_bytes(guide.read_bytes())
                    meta={"run_id":rid,"task_id":c["task"],"mode":c["mode"],"seed":c["seed"],
                          "model_calls":1,"max_model_calls":1,"grammar":False,"max_repairs":0,
                          "translation_examples_supplied":False,"preservation_guidance_supplied":guided,
                          "preservation_sha256":proto["preservation"]["sha256"] if guided else None,
                          "calls":[{"round":0,"stage":"free","request_file":"call-01/request.json",
                                    "options":request["options"],"prompt_sha256":runner.statement_model.digest(request["prompt"].encode())}]}
                    runner.verify_actual_request(c,policy,meta,request,proto)
                    altered=copy.deepcopy(meta);altered["run_id"]="unrelated"
                    with self.assertRaisesRegex(ValueError,"identity"):
                        runner.verify_actual_request(c,policy,altered,request,proto)
                    altered=copy.deepcopy(meta);altered["model_calls"]=2
                    with self.assertRaisesRegex(ValueError,"call count"):
                        runner.verify_actual_request(c,policy,altered,request,proto)
                    (d/"preservation.txt").write_text("tampered")
                    with self.assertRaises(ValueError):
                        runner.verify_actual_request(c,policy,meta,request,proto)

    def test_both_arms_charged_and_unknown_usage_never_zeroed(self):
        with tempfile.TemporaryDirectory() as temp:
            proto,*_=self.fixture(Path(temp));c=proto["cohorts"][0]
            rows=[self.row(c,p) for p in runner.POLICIES]
            summary=runner.summarize(rows)
            self.assertEqual(summary["new_inference_spend"]["model_calls"],2)
            self.assertEqual(summary["new_inference_spend"]["total_tokens"],80)
            self.assertTrue(all(r["incurred_this_study"] and not r["historical_outcome_reused"] for r in rows))
            rows[1].update(input_tokens=None,incremental_input_tokens=None,
                           incremental_usage_known=False,usage_known=False)
            summary=runner.summarize(rows)
            self.assertIsNone(summary["new_inference_spend"]["total_tokens"])
            self.assertEqual(summary["new_inference_spend"]["known_total_tokens"],80)

    def run_fixture(self, root, failure=None):
        proto,config,guide,prepare,make=self.fixture(root)
        with self.fixture_patches(root,config,prepare,make):
            requests=self.register(proto,guide)
        path=root/"protocol.json";path.write_text(json.dumps(proto));out=root/"run"
        generated=[];evaluated=[];audited=[]
        def generate(mode,seed,rid,**kwargs):
            generated.append((mode,seed,rid,kwargs))
            return {"status":failure if failure in ("GENERATION_FAILED","INFRASTRUCTURE_ERROR") else "STRUCTURE_REJECTED"}
        def audit(*args):
            audited.append(args)
            if failure=="REQUEST_AUDIT_FAILED":raise ValueError("audit outage")
        def evaluate(c,p,meta):
            evaluated.append((c,p))
            if failure=="PIPELINE_ERROR":raise RuntimeError("pipeline outage")
            row=self.row(c,p)
            if failure=="RETURNED_INFRA":row["status"]="INFRASTRUCTURE_ERROR"
            return row
        with contextlib.ExitStack() as stack:
            for target,name,value in [
                (runner,"ROOT",root),(runner.subprocess,"run",lambda *a,**kw:SimpleNamespace(stdout="fixture-commit")),
                (runner.comparison,"verify_sources",lambda p:None),
                (runner,"validate_protocol",lambda p:None),(runner,"verify_references",lambda p:None),
                (runner,"preflight_requests",lambda p:requests),(runner,"ensure_new_ids_unused",lambda p:out),
                (runner,"guide_path",lambda p:guide),(runner.model,"server_start",lambda:{"version":proto["engine_version"]}),
                (runner.model,"model_info",lambda name:{"digest":proto["model_digest"]}),
                (runner.statement_model,"generate",generate),(runner,"verify_actual_request",audit),
                (runner,"evaluate",evaluate),(runner,"generation_row",lambda c,p,m:self.row(c,p))]:
                stack.enter_context(patch.object(target,name,value))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            if failure:
                with self.assertRaises((RuntimeError,ValueError)):runner.run(path)
            else:runner.run(path)
        return proto,json.loads((out/"ledger.json").read_text()),generated,evaluated,audited

    def test_complete_run_executes_both_fresh_arms_in_frozen_order(self):
        with tempfile.TemporaryDirectory() as temp:
            proto,ledger,generated,evaluated,audited=self.run_fixture(Path(temp))
            expected=[c["run_ids"][p] for c in proto["cohorts"] for p in c["arm_order"]]
            self.assertEqual([g[2] for g in generated],expected)
            self.assertEqual(len(evaluated),36);self.assertEqual(len(audited),36)
            self.assertEqual(ledger["status"],"COMPLETED")
            self.assertEqual(ledger["new_inference_spend"]["model_calls"],36)
            self.assertEqual(ledger["new_inference_spend"]["total_tokens"],1440)
            for row in ledger["records"]:
                self.assertEqual(row["initial_generation_id"],row["run_id"])
            for _,_,rid,kwargs in generated:
                self.assertEqual(kwargs["preservation_file"] is not None,rid.endswith("preservation-guide"))

    def test_failures_save_exact_cost_before_stopping(self):
        for failure in ("GENERATION_FAILED","INFRASTRUCTURE_ERROR","REQUEST_AUDIT_FAILED",
                        "PIPELINE_ERROR","RETURNED_INFRA"):
            with self.subTest(failure=failure),tempfile.TemporaryDirectory() as temp:
                proto,ledger,generated,evaluated,audited=self.run_fixture(Path(temp),failure)
                self.assertEqual(ledger["status"],"INTERRUPTED")
                self.assertEqual(len(ledger["records"]),1)
                self.assertEqual(len(generated),1)
                self.assertEqual(ledger["new_inference_spend"]["model_calls"],1)
                self.assertEqual(ledger["new_inference_spend"]["input_tokens"],11)
                self.assertEqual(ledger["new_inference_spend"]["output_tokens"],29)
                self.assertEqual(ledger["new_inference_spend"]["total_tokens"],40)
                expected="INFRASTRUCTURE_ERROR" if failure=="RETURNED_INFRA" else failure
                self.assertEqual(ledger["records"][0]["status"],expected)


if __name__ == "__main__":
    unittest.main()

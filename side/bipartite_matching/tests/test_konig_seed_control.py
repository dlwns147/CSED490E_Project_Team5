"""CPU controls for retained evidence, registered seeds and new-cost accounting."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import run_konig_seed_control as runner


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class SeedControlTests(unittest.TestCase):
    def fixture(self):
        lock = json.loads((runner.ROOT / "configs/model-lock.json").read_text())
        records, cohorts = [], []
        for task in runner.TASKS:
            for seed in (0, 1, 2):
                for mode in ("cheap", "think"):
                    prefix = f"fixture-{task}-{mode}-{seed}"
                    initial_id = prefix + "-base"
                    eligible = ((task == "submatching_projections" and mode == "think" and seed == 0)
                                or (task == "submatching_cover_bound" and
                                    (mode == "cheap" or seed in (0, 1)))
                                or (task == "expanded_left_cover_bound" and mode == "cheap"))
                    cohorts.append({"task": task, "mode": mode, "seed": seed,
                                    "run_ids": {"one_shot": initial_id, runner.NEW_POLICY: prefix + "-matched"},
                                    "repair_seeds": [1000 + 10 * seed + n for n in (1, 2, 3)]})
                    for route in runner.transfer.POLICIES:
                        row = dict(task=task, mode=mode, seed=seed, route=route,
                                   run_id=initial_id if route == "one_shot" else prefix + "-" + route,
                                   generation_run_id=initial_id, initial_generation_id=initial_id,
                                   generation_status="STRUCTURE_REJECTED" if eligible else "STRUCTURE_VALID",
                                   status="TRANSLATION_REJECTED" if eligible else "FAITHFULNESS_REJECTED",
                                   accepted=False, model_calls=1, known_model_calls=1,
                                   input_tokens=10, output_tokens=20, known_input_tokens=10,
                                   known_output_tokens=20, usage_known=True,
                                   incremental_model_calls=1, known_incremental_model_calls=1,
                                   incremental_input_tokens=10, incremental_output_tokens=20,
                                   known_incremental_input_tokens=10, known_incremental_output_tokens=20,
                                   incremental_usage_known=True, incremental_model_wall_seconds=2,
                                   generation_wall_seconds=2, verification_seconds=3,
                                   verification_reused=False, actual_call_seeds=[seed],
                                   faithful=False, lean_verified=False, pipeline_run_id=initial_id + "-proof")
                        records.append(row)
        historical = {"run_id": "konig-transfer-v1", "status": "COMPLETED", "records": records,
                      "unique_inference_spend": {"model_calls": 18, "input_tokens": 180,
                                                "output_tokens": 360, "total_tokens": 540}}
        protocol = dict(run_id="seed-control-fixture", tasks=list(runner.TASKS),
                        policies=list(runner.POLICIES), language_version="v2", audit_policy="unused_symbols_v2",
                        max_new_calls_per_continuation=3, max_new_model_calls=27,
                        max_new_output_tokens=110592, per_call_timeout_seconds=1800,
                        model_digest=lock["model"]["digest"], engine_version=lock["engine_version"],
                        model_name=lock["model"]["name"], cohorts=cohorts, source_sha256={})
        return protocol, historical

    def test_complete_registered_grid_has_nine_eligible_and_exact_new_budget(self):
        p, h = self.fixture()
        self.assertEqual(runner.validate_protocol(p, h), (27, 110592))

    def test_changed_seeds_duplicates_identity_and_allowances_rejected(self):
        p, h = self.fixture()
        variants = []
        for key in ("max_new_model_calls", "max_new_output_tokens", "per_call_timeout_seconds"):
            bad = copy.deepcopy(p); bad[key] += 1; variants.append(bad)
        for key in ("model_name", "model_digest", "engine_version"):
            bad = copy.deepcopy(p); bad[key] = "different"; variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"].pop(); variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"][1] = copy.deepcopy(bad["cohorts"][0]); variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"][0]["repair_seeds"] = [0, 0, 0]; variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"][0]["repair_seeds"][0] = True; variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"][0]["seed"] = False; variants.append(bad)
        bad = copy.deepcopy(p); bad["cohorts"][0]["run_ids"]["one_shot"] = "another"; variants.append(bad)
        bad = copy.deepcopy(p)
        bad["cohorts"][1]["run_ids"][runner.NEW_POLICY] = bad["cohorts"][0]["run_ids"][runner.NEW_POLICY]
        variants.append(bad)
        for i, bad in enumerate(variants):
            with self.subTest(case=i), self.assertRaises(ValueError):
                runner.validate_protocol(bad, h)

    def test_changed_retained_fresh_seed_invalidates_pairing(self):
        p, h = self.fixture()
        row = next(r for r in h["records"] if r["route"] == "fresh_resample")
        row["model_calls"] = 2
        row["actual_call_seeds"].append(999)
        with self.assertRaisesRegex(ValueError, "Historical fresh"):
            runner.validate_protocol(p, h)

    def test_historical_grid_rejects_duplicate_rows_even_at_same_length(self):
        _, h = self.fixture()
        h["records"][1] = copy.deepcopy(h["records"][0])
        with self.assertRaises(ValueError):
            runner.historical_index(h)

    def test_retained_policy_costs_unchanged_but_new_spend_is_zero(self):
        _, h = self.fixture()
        before = copy.deepcopy(h["records"])
        rows = [runner.retained_row(r) for r in h["records"]]
        self.assertEqual(h["records"], before)
        for old, new in zip(before, rows):
            for key in ("accepted", "status", "input_tokens", "output_tokens", "model_calls"):
                self.assertEqual(new[key], old[key])
            self.assertTrue(new["verification_reused"])
            self.assertEqual(new["verification_seconds"], 0)
        summary = runner.summarize(rows)
        self.assertEqual(summary["totals"]["input_tokens"], 540)
        self.assertEqual(summary["new_inference_spend"]["total_tokens"], 0)
        self.assertEqual(summary["new_inference_spend"]["model_calls"], 0)

    def test_new_spend_counts_continuations_only_not_shared_initials(self):
        _, h = self.fixture()
        rows = [runner.retained_row(r) for r in h["records"]]
        new = copy.deepcopy(h["records"][0])
        new.update(route=runner.NEW_POLICY, model_calls=3, input_tokens=35, output_tokens=70,
                   incremental_model_calls=2, incremental_input_tokens=25, incremental_output_tokens=50,
                   incremental_model_wall_seconds=4)
        rows.append(new)
        spent = runner.summarize(rows)["new_inference_spend"]
        self.assertEqual((spent["model_calls"], spent["input_tokens"], spent["output_tokens"]), (2, 25, 50))
        self.assertEqual(spent["model_wall_seconds"], 4)

    def test_unknown_new_usage_stays_unknown_with_known_partial(self):
        _, h = self.fixture()
        row = runner.retained_row(h["records"][0])
        row.update(incremental_input_tokens=None, incremental_output_tokens=None,
                   known_incremental_input_tokens=7, known_incremental_output_tokens=11,
                   incremental_usage_known=False)
        spent = runner.new_spend([row])
        self.assertFalse(spent["usage_known"])
        self.assertIsNone(spent["total_tokens"])
        self.assertEqual(spent["known_total_tokens"], 18)

    def test_terminal_reuse_preserves_actual_proof_without_new_cost(self):
        p, h = self.fixture()
        initial = h["records"][0]
        initial.update(status="ACCEPTED", accepted=True, faithful=True, lean_verified=True)
        row = runner.transfer.reuse_terminal(p["cohorts"][0], runner.NEW_POLICY, initial)
        self.assertTrue(row["accepted"])
        self.assertEqual(row["pipeline_run_id"], initial["pipeline_run_id"])
        self.assertEqual(runner.new_spend([row])["total_tokens"], 0)

    def test_paths_cannot_escape_lab(self):
        for name in ("../outside", "/tmp/outside"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                runner.relative_file(name)

    def test_existing_partial_artifact_prevents_any_run(self):
        p, _ = self.fixture()
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            q = root / "runs/proofs" / (p["cohorts"][0]["run_ids"][runner.NEW_POLICY] + "-proof-check")
            q.mkdir(parents=True)
            with patch.object(runner, "ROOT", root), self.assertRaises(FileExistsError):
                runner.ensure_new_ids_unused(p)

    def raw_call_fixture(self, root):
        source = Path("runs/statements/fixture")
        d = root / source / "call-01"; d.mkdir(parents=True)
        request = {"prompt": "exact prompt", "options": {"seed": 1001}}
        response = {"done": True, "prompt_eval_count": 15, "eval_count": 25}
        (d / "request.json").write_text(json.dumps(request))
        (d / "response.json").write_text(json.dumps(response))
        (d / "prompt.txt").write_text(request["prompt"])
        call = dict(call_id="call-01", request_sha256=sha(d/"request.json"),
                    response_sha256=sha(d/"response.json"), prompt_sha256=sha(d/"prompt.txt"),
                    options=request["options"], input_tokens=15, output_tokens=25)
        return source, call

    def test_raw_call_usage_and_options_reconciled(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); source, call = self.raw_call_fixture(root)
            with patch.object(runner, "ROOT", root):
                self.assertEqual(runner.reconcile_call(source, call), (15, 25))
                for field, value in (("input_tokens", 16), ("output_tokens", 26), ("options", {"seed": 0})):
                    altered = copy.deepcopy(call); altered[field] = value
                    with self.subTest(field=field), self.assertRaises(ValueError):
                        runner.reconcile_call(source, altered)

    def test_raw_response_tampering_is_rejected_even_with_unchanged_usage(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); source, call = self.raw_call_fixture(root)
            f = root / source / "call-01/response.json"
            data = json.loads(f.read_text()); data["response"] = "replacement"; f.write_text(json.dumps(data))
            with patch.object(runner, "ROOT", root), self.assertRaisesRegex(ValueError, "hash mismatch"):
                runner.reconcile_call(source, call)

    def test_returned_infrastructure_failure_records_cost_and_stops(self):
        p, h = self.fixture()
        # Make the first cohort eligible for this orchestration-only control.
        for row in h["records"][:3]:
            row["generation_status"] = "STRUCTURE_REJECTED"
        for failure in ("INFRASTRUCTURE_ERROR", "GENERATION_FAILED"):
            with self.subTest(status=failure), tempfile.TemporaryDirectory() as temp:
                root = Path(temp); protocol_path = root/"protocol.json"
                protocol_path.write_text(json.dumps(p)); out=root/"result"
                failed_row=copy.deepcopy(h["records"][0])
                failed_row.update(route=runner.NEW_POLICY,status=failure,generation_status=failure,
                                  incremental_model_calls=1,incremental_input_tokens=17,incremental_output_tokens=31)
                with patch.object(runner.comparison, "verify_sources"), \
                     patch.object(runner, "load_historical", return_value=h), \
                     patch.object(runner, "validate_protocol"), patch.object(runner, "preflight_initials"), \
                     patch.object(runner, "ensure_new_ids_unused", return_value=out), \
                     patch.object(runner.model, "server_start", return_value={"version":p["engine_version"]}), \
                     patch.object(runner.model, "model_info", return_value={"digest":p["model_digest"]}), \
                     patch.object(runner.statement_repair, "continue_generation",
                                  return_value={"status":failure,"error":"fixture outage"}) as generate, \
                     patch.object(runner.transfer, "generation_row", return_value=failed_row), \
                     patch.object(runner.transfer, "evaluate") as evaluate, \
                     self.assertRaisesRegex(RuntimeError, "fixture outage"):
                    runner.run(protocol_path)
                saved=json.loads((out/"ledger.json").read_text())
                self.assertEqual(saved["status"],"INTERRUPTED")
                self.assertEqual(len(saved["records"]),55)
                self.assertEqual(saved["new_inference_spend"]["total_tokens"],48)
                self.assertEqual(generate.call_count,1)
                evaluate.assert_not_called()


if __name__ == "__main__":
    unittest.main()

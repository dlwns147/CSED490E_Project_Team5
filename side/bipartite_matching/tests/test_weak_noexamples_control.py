"""CPU-only controls for the weak-duality v2 no-examples comparison.

These tests use tracked inputs and mock inference/checking when exercising route
plumbing. They never call a model, start a server, run Lean, or read ignored
historical trial artifacts.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_method_comparison as comparison
import statement_model as statement

EXAMPLES = ROOT / "prompts/statement_examples_v1.txt"
EXAMPLES_SHA256 = "541c2d35d05460051ff6a4893700fab51b8742ecc752ac10319c1ddb3ffae2c5"


def protocol_fixture():
    return {
        "run_id": "unit-weak-noexamples",
        "task": "weak_duality",
        "language_version": "v2",
        "audit_policy": "unused_symbols_v2",
        "per_call_timeout_seconds": 1800,
        "max_repairs": 0,
        "trials": [
            {"route": "translate", "mode": mode, "seed": seed,
             "run_id": f"unit-weak-noexamples-{mode}-s{seed}"}
            for seed in range(3) for mode in ("cheap", "think")
        ],
        "max_model_calls": 6,
        "max_output_tokens": 30720,
    }


class WeakNoExamplesTests(unittest.TestCase):
    def test_comparator_examples_remain_exactly_the_registered_bytes(self):
        raw = EXAMPLES.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), EXAMPLES_SHA256)
        prior = json.loads((ROOT / "experiments/weak_duality_guidance_v1/protocol.json").read_text())
        self.assertEqual(prior["source_sha256"][prior["examples_file"]], EXAMPLES_SHA256)

    def test_all_six_requests_change_only_by_removing_exact_examples_appendix(self):
        appendix = statement.EXAMPLES_HEADER + EXAMPLES.read_bytes().decode("utf-8")
        task_text = (ROOT / "statements/weak_duality.txt").read_text()
        guide_text = (ROOT / "prompts/statement_language_v2.txt").read_text()
        schema_object = json.loads((ROOT / "statements/schema_v2.json").read_text())
        for mode, cap in (("cheap", 2048), ("think", 8192)):
            for seed in range(3):
                with self.subTest(mode=mode, seed=seed):
                    plain = statement.prepare(mode, seed, "weak_duality", "v2")
                    explicit_none = statement.prepare(
                        mode, seed, "weak_duality", "v2", examples_file=None)
                    guided = statement.prepare(
                        mode, seed, "weak_duality", "v2", examples_file=EXAMPLES)
                    self.assertEqual(plain, explicit_none)
                    self.assertEqual(plain[:-1], guided[:-1])
                    config, task, guide, schema, prompt = plain
                    self.assertEqual((task, guide, schema),
                                     (task_text, guide_text, schema_object))
                    self.assertEqual(guided[-1], prompt + appendix)
                    self.assertNotIn(statement.EXAMPLES_HEADER, prompt)
                    name = statement.model.model_name(config)
                    request, allowance = statement.make_request(name, config, prompt, mode, seed)
                    assisted, _ = statement.make_request(name, config, guided[-1], mode, seed)
                    self.assertEqual(assisted["prompt"].count(appendix), 1)
                    self.assertEqual(request, {
                        **assisted,
                        "prompt": assisted["prompt"].replace(appendix, "", 1),
                    })
                    self.assertEqual(request["options"], {
                        **config["options"], "seed": seed, "num_predict": cap,
                    })
                    self.assertEqual(request["options"]["num_ctx"], 16384)
                    self.assertLess(allowance + cap, 16384)
                    self.assertEqual(request["think"], mode == "think")
                    self.assertTrue(request["raw"])
                    self.assertFalse(request["stream"])
                    self.assertEqual(request["keep_alive"], 0)
                    self.assertNotIn("format", request)

    def test_noexamples_preparation_reads_only_task_guide_schema(self):
        allowed = {
            ROOT / "statements/weak_duality.txt",
            ROOT / "prompts/statement_language_v2.txt",
            ROOT / "statements/schema_v2.json",
        }
        reads = []
        original = Path.read_bytes
        config = statement.model.load_config(required=True)

        def restricted_read(path, *args, **kwargs):
            self.assertIn(path, allowed)
            reads.append(path)
            return original(path, *args, **kwargs)

        with patch.object(statement.model, "load_config", return_value=config), \
                patch.object(Path, "read_bytes", new=restricted_read), \
                patch.object(statement.model, "server_start", side_effect=AssertionError("No server")), \
                patch.object(statement.model, "api", side_effect=AssertionError("No inference")):
            prepared = statement.prepare("think", 2, "weak_duality", "v2", examples_file=None)
            statement.make_request(statement.model.model_name(config), config, prepared[-1], "think", 2)
        self.assertEqual(set(reads), allowed)
        self.assertNotIn(EXAMPLES, reads)

    def test_six_call_budget_requires_no_assistance_file(self):
        protocol = protocol_fixture()
        for key in ("hint_file", "api_hint_file", "examples_file"):
            self.assertNotIn(key, protocol)
        self.assertEqual(comparison.validate_protocol(protocol), (6, 30720))
        for key, wrong in (("max_model_calls", 7), ("max_output_tokens", 30719)):
            with self.subTest(key=key):
                changed = deepcopy(protocol)
                changed[key] = wrong
                with self.assertRaisesRegex(ValueError, "Registered bounds"):
                    comparison.validate_protocol(changed)

    def test_translate_route_passes_no_examples_and_keeps_v2_audit_and_costs(self):
        protocol = protocol_fixture()
        trial = protocol["trials"][-1]
        run_id = trial["run_id"]
        metadata = {
            "status": "STRUCTURE_REJECTED",
            "model_calls": 1, "rounds": [{}],
            "usage": {"prompt_eval_count": 17, "eval_count": 29},
            "known_usage": {"prompt_eval_count": 17, "eval_count": 29},
            "usage_known": True, "total_wall_seconds": 0.1,
            "error": "Fixture structural rejection",
            "translation_examples_supplied": False,
            "examples_source": None, "examples_sha256": None,
        }
        checked = {
            "status": "TRANSLATION_REJECTED", "end_to_end_success": False,
            "faithful": False, "new_model_calls": 0,
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            generation = root / "runs/statements" / run_id / "metadata.json"
            pipeline_report = root / "runs/statement_pipeline" / (run_id + "-proof") / "report.json"
            for path, value in ((generation, metadata), (pipeline_report, checked)):
                path.parent.mkdir(parents=True)
                path.write_text(json.dumps(value))
            with patch.object(comparison, "ROOT", root), \
                    patch.object(comparison.statement_model, "generate", return_value=metadata) as generate, \
                    patch.object(comparison.statement_pipeline, "run", return_value=checked) as pipeline:
                row = comparison.translation_trial(protocol, trial)
        generate.assert_called_once_with(
            "think", 2, run_id, grammar=False, max_repairs=0, timeout=1800,
            task="weak_duality", language_version="v2", examples_file=None)
        pipeline.assert_called_once_with(
            run_id, run_id + "-proof", task="weak_duality", audit_policy="unused_symbols_v2")
        self.assertFalse(row["examples_supplied"])
        self.assertIsNone(row["examples_sha256"])
        self.assertFalse(row["hint_supplied"])
        self.assertEqual(row["audit_policy"], "unused_symbols_v2")
        self.assertEqual((row["model_calls"], row["input_tokens"], row["output_tokens"]), (1, 17, 29))
        self.assertFalse(row["accepted"])
        self.assertEqual(row["repair_rounds_used"], 0)


if __name__ == "__main__":
    unittest.main()

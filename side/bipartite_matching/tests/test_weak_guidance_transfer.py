"""Frozen-example transfer controls for weak_duality; no model calls.

Default invocation runs CPU tests only. --human-control explicitly exercises
the unchanged final Lean gate with a human-authored v2 statement, never claiming
model success.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import matching_search
import statement_lang
import statement_model
import statement_normalize
from plan_check import validate_plan
from proof_plan import parse_plan, task_context, task_goal

EXAMPLES = ROOT / "prompts/statement_examples_v1.txt"
EXAMPLES_SHA256 = "541c2d35d05460051ff6a4893700fab51b8742ecc752ac10319c1ddb3ffae2c5"


def human_statement():
    """Independent human control; never supplied to the model."""
    return {
        "schema_version": 2,
        "symbols": [
            {"name": "RightCover", "type": "right"},
            {"name": "Chosen", "type": "edges"},
            {"name": "Graph", "type": "edges"},
            {"name": "LeftCover", "type": "left"},
        ],
        "assumptions": [
            {"predicate": "cover", "edges": "Graph", "left": "LeftCover",
             "right": "RightCover"},
            {"predicate": "matching", "edges": "Graph", "matching": "Chosen"},
        ],
        "goal": {"relation": "le", "left": ["Chosen"],
                 "right": ["LeftCover", "RightCover"]},
    }


class WeakGuidanceTransferTests(unittest.TestCase):
    def test_examples_are_byte_identical_to_registered_projection_examples(self):
        raw = EXAMPLES.read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), EXAMPLES_SHA256)
        prior = json.loads((ROOT / "experiments/matching_projections_guidance_v1/protocol.json").read_text())
        self.assertEqual(prior["source_sha256"]["prompts/statement_examples_v1.txt"],
                         EXAMPLES_SHA256)

    def test_both_modes_use_exact_task_and_examples_inside_existing_context(self):
        raw = EXAMPLES.read_bytes()
        task_text = (ROOT / "statements/weak_duality.txt").read_text()
        expected = {"cheap": 2048, "think": 8192}
        for mode, cap in expected.items():
            with self.subTest(mode=mode):
                config, task, guide, schema, base = statement_model.prepare(
                    mode, 0, "weak_duality", "v2")
                guided = statement_model.prepare(
                    mode, 0, "weak_duality", "v2", examples_file=EXAMPLES)
                self.assertEqual(guided[:-1], (config, task, guide, schema))
                self.assertEqual(task, task_text)
                self.assertEqual(guided[-1], base + statement_model.EXAMPLES_HEADER + raw.decode())
                request, allowance = statement_model.make_request(
                    statement_model.model.model_name(config), config, guided[-1], mode, 0)
                self.assertEqual(request["options"]["num_predict"], cap)
                self.assertEqual(request["options"]["num_ctx"], 16384)
                self.assertLess(allowance + cap, 16384)
                self.assertNotIn("format", request)
                self.assertEqual(request["think"], mode == "think")

    def test_prompt_preparation_never_reads_reference_or_proof_artifacts(self):
        read_paths = []
        original = Path.read_bytes
        allowed = {
            ROOT / "statements/weak_duality.txt",
            ROOT / "prompts/statement_language_v2.txt",
            ROOT / "statements/schema_v2.json",
            EXAMPLES,
        }
        config = statement_model.model.load_config(required=True)
        def restricted_read(path, *args, **kwargs):
            read_paths.append(path)
            self.assertIn(path, allowed)
            return original(path, *args, **kwargs)
        with patch.object(statement_model.model, "load_config", return_value=config), \
                patch.object(Path, "read_bytes", new=restricted_read):
            statement_model.prepare("think", 0, "weak_duality", "v2", examples_file=EXAMPLES)
        self.assertEqual(set(read_paths), allowed)

    def test_v2_actual_human_statement_compiles_to_exact_search_task(self):
        raw = human_statement()
        parsed = statement_lang.parse_statement(json.dumps(raw))
        normalized = statement_normalize.erase_unused_symbols(parsed)
        self.assertEqual(normalized["statement"], raw)
        self.assertEqual(normalized["removed_symbols"], [])
        self.assertTrue(statement_lang.audit_statement(raw, "weak_duality")["faithful"])
        context, goal = statement_lang.compile_search_context(raw, "weak_duality")
        self.assertEqual(context, task_context("weak_duality"))
        self.assertEqual(goal, task_goal("weak_duality"))
        found = matching_search.search(task="weak_duality", context=context, goal=goal)
        self.assertEqual(found["status"], "FOUND")
        self.assertEqual(found["plan_nodes"], 17)
        self.assertEqual(found["model_calls"], 0)
        validate_plan(parse_plan(found["plan"]))

    def test_normalization_removes_only_unused_binder_before_same_weak_audit(self):
        raw = human_statement()
        raw["symbols"].append({"name": "Unused", "type": "left"})
        before = deepcopy(raw)
        self.assertFalse(statement_lang.audit_statement(raw, "weak_duality")["faithful"])
        normalized = statement_normalize.erase_unused_symbols(raw)
        self.assertEqual(raw, before)
        self.assertEqual(normalized["removed_symbols"], ["Unused"])
        self.assertEqual(normalized["statement"], human_statement())
        self.assertTrue(statement_lang.audit_statement(
            normalized["statement"], "weak_duality")["faithful"])

    def test_wrong_bound_or_missing_cover_cannot_reach_search(self):
        wrong_goal = human_statement()
        wrong_goal["goal"]["right"] = ["LeftCover"]
        missing_cover = human_statement()
        missing_cover["assumptions"] = missing_cover["assumptions"][1:]
        for raw in (wrong_goal, missing_cover):
            with self.subTest(raw=raw):
                statement_lang.parse_statement(raw)
                normalized = statement_normalize.erase_unused_symbols(raw)["statement"]
                self.assertFalse(statement_lang.audit_statement(
                    normalized, "weak_duality")["faithful"])
                with self.assertRaises(statement_lang.StatementError):
                    statement_lang.compile_search_context(normalized, "weak_duality")


def run_human_control():
    import lean_export
    from local_model import save_json
    from proof_check import sha256
    run_id = "wd-guidance-v1-human"
    out = ROOT / "runs/statement_controls" / run_id
    out.mkdir(parents=True, exist_ok=False)
    raw = human_statement()
    save_json(out / "human_statement.json", raw)
    normalized = statement_normalize.erase_unused_symbols(raw)
    save_json(out / "normalization.json", normalized)
    audit = statement_lang.audit_statement(normalized["statement"], "weak_duality")
    assert audit["faithful"]
    save_json(out / "faithfulness.json", audit)
    context, goal = statement_lang.compile_search_context(normalized["statement"], "weak_duality")
    found = matching_search.search(task="weak_duality", context=context, goal=goal)
    assert found["status"] == "FOUND"
    plan_path = out / "plan.json"
    save_json(plan_path, found["plan"])
    checked = lean_export.run(plan_path, run_id, verify=True)
    proof_path = ROOT / "runs/proofs" / (run_id + "-check") / "report.json"
    proof = json.loads(proof_path.read_text())
    summary = {
        "condition": "human_v2_statement_transfer_control",
        "run_id": run_id, "task": "weak_duality", "audit_policy": "unused_symbols_v2",
        "model_calls": 0, "input_tokens": 0, "output_tokens": 0,
        "model_success": False, "reference_supplied_to_model": False,
        "statement_authorship": "human control, not model output",
        "human_statement_sha256": sha256(out / "human_statement.json"),
        "control_source_sha256": sha256(Path(__file__)),
        "unchanged_examples_sha256": sha256(EXAMPLES),
        "removed_symbols": normalized["removed_symbols"],
        "search": {k: v for k, v in found.items() if k != "plan"},
        "verification": checked, "proof_report_sha256": sha256(proof_path),
    }
    save_json(out / "summary.json", summary)
    assert checked["status"] == "ACCEPTED" and checked["lean_verified"]
    assert checked["plan_sha256"] == sha256(plan_path)
    assert proof["task"]["id"] == "weak_duality"
    assert set(proof["steps"]) == {"parse", "compile", "audit"}
    assert '"type_matches":true' in proof["steps"]["audit"]["stdout"]
    assert '"kernel_replayed":true' in proof["steps"]["audit"]["stdout"]
    print(json.dumps({"summary": str(out / "summary.json"),
                      "summary_sha256": sha256(out / "summary.json"),
                      "status": checked["status"], "model_calls": 0}))


if __name__ == "__main__":
    if sys.argv[1:] == ["--human-control"]:
        run_human_control()
    else:
        unittest.main()

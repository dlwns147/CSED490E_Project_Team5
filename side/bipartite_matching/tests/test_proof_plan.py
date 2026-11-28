#!/usr/bin/env python3
"""Controls for typed symbolic plans; Lean acceptance is checked separately."""
import copy
from contextlib import contextmanager, redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from proof_plan import (GOAL, MAX_NODES, MAX_PLAN_BYTES, PlanError, load_plan,
                        parse_plan)
from plan_check import validate_plan
import lean_export
from lean_export import export_lean

PLAN_PATH = ROOT / "proofs/plans/weak_duality.json"


def mirror_plan(raw):
    """Use the right-cover partition, then commute the final cover-size sum."""
    mirrored = copy.deepcopy(raw)
    for node in mirrored["nodes"]:
        if node["rule"] in ("filter", "matching_injective"):
            node["side"] = {"left": "right", "right": "left"}[node["side"]]
        if node["rule"] == "filter":
            node["target"] = {"CL": "CR", "CR": "CL"}[node["target"]]
    mirrored["nodes"].append({
        "id": "restore_cover_order",
        "rule": "commute_bound",
        "bound": mirrored["result"],
    })
    mirrored["result"] = "restore_cover_order"
    return mirrored


class ProofPlanTests(unittest.TestCase):
    def setUp(self):
        self.raw = json.loads(PLAN_PATH.read_text(encoding="utf-8"))

    def node(self, rule, index=0):
        return [n for n in self.raw["nodes"] if n["rule"] == rule][index]

    def reject(self, raw=...):
        with self.assertRaises(PlanError):
            validate_plan(parse_plan(self.raw if raw is ... else raw))

    def test_human_plan_derives_exact_frozen_goal(self):
        checked = validate_plan(load_plan(PLAN_PATH))
        self.assertEqual(checked.values[checked.plan.result], GOAL)

    def test_mirrored_partition_is_a_valid_different_derivation(self):
        original = export_lean(parse_plan(self.raw))
        mirrored = parse_plan(mirror_plan(self.raw))
        checked = validate_plan(mirrored)
        self.assertEqual(checked.values[checked.plan.result], GOAL)
        self.assertNotEqual(export_lean(mirrored), original)

    def test_mirrored_partition_needs_cover_sum_reordering(self):
        raw = mirror_plan(self.raw)
        raw["result"] = raw["nodes"].pop()["bound"]
        self.reject(raw)

    def test_export_is_deterministic_and_has_no_placeholder(self):
        plan = parse_plan(self.raw)
        source = export_lean(plan)
        self.assertEqual(source, export_lean(plan))
        self.assertTrue(source.startswith("by\n"))
        self.assertNotRegex(source, r"\b(sorry|admit|axiom|native_decide)\b")
        self.assertNotIn("Reference", source)

    def test_consistent_node_renaming_does_not_change_export(self):
        raw = copy.deepcopy(self.raw)
        renaming = {n["id"]: "renamed" + str(i)
                    for i, n in enumerate(raw["nodes"])}
        for node in raw["nodes"]:
            for key, value in tuple(node.items()):
                if isinstance(value, str):
                    node[key] = renaming.get(value, value)
        raw["result"] = renaming[raw["result"]]
        self.assertEqual(export_lean(parse_plan(raw)),
                         export_lean(parse_plan(self.raw)))

    def test_missing_cover_premise(self):
        del self.node("cover_image")["cover"]
        self.reject()

    def test_wrong_kind_of_cover_premise(self):
        self.node("cover_image")["cover"] = "hM"
        self.reject()

    def test_cover_requires_inclusion_in_graph_not_only_matching(self):
        image = self.node("cover_image")
        image["subset"] = self.node("filter_subset", 1)["id"]
        self.reject()

    def test_cover_requires_the_same_filtered_set(self):
        self.node("cover_image")["set"] = self.node("filter", 0)["id"]
        self.reject()

    def test_projection_and_endpoint_type_must_agree(self):
        self.node("filter")["side"] = "right"
        self.reject()

    def test_cardinality_requires_matching_projection(self):
        self.node("matching_injective", 0)["side"] = "right"
        self.reject()

    def test_partition_requires_complementary_predicates(self):
        self.node("filter", 1)["positive"] = True
        self.reject()

    def test_partition_requires_same_source(self):
        self.node("filter", 1)["source"] = "E"
        self.reject()

    def test_partition_cannot_repeat_one_filter(self):
        partition = self.node("partition_card")
        partition["negative"] = partition["positive"]
        self.reject()

    def test_positive_membership_rule_cannot_use_negative_filter(self):
        self.node("filter_image")["set"] = self.node("filter", 1)["id"]
        self.reject()

    def test_subset_composition_requires_matching_middle_set(self):
        chain = self.node("subset_trans")
        chain["first"], chain["second"] = chain["second"], chain["first"]
        self.reject()

    def test_injectivity_restriction_requires_matching_domain(self):
        self.node("restrict_injective", 0)["subset"] = \
            self.node("subset_trans")["id"]
        self.reject()

    def test_cardinality_bound_requires_same_injectivity_domain(self):
        self.node("card_bound", 0)["injective"] = \
            self.node("restrict_injective", 1)["id"]
        self.reject()

    def test_cannot_add_arbitrary_assumption_rule(self):
        self.raw["nodes"].append({
            "id": "invented",
            "rule": "assume",
            "proposition": "goal",
        })
        self.raw["result"] = "invented"
        self.reject()

    def test_cannot_replace_task_or_add_target_declaration(self):
        for key, value in (("task", "empty_matching"),
                           ("declaration", "changed"),
                           ("assumptions", ["goal"])):
            with self.subTest(key=key):
                raw = copy.deepcopy(self.raw)
                raw[key] = value
                self.reject(raw)

    def test_unknown_self_and_forward_references(self):
        for source in ("missing", self.node("filter")["id"],
                       self.node("filter", 1)["id"]):
            with self.subTest(source=source):
                raw = copy.deepcopy(self.raw)
                raw["nodes"][0]["source"] = source
                self.reject(raw)

    def test_removed_referenced_node(self):
        name = self.node("matching_subset")["id"]
        self.raw["nodes"] = [n for n in self.raw["nodes"] if n["id"] != name]
        self.reject()

    def test_duplicate_or_reserved_node_names(self):
        for name in ("M", "hM", self.raw["nodes"][0]["id"]):
            with self.subTest(name=name):
                raw = copy.deepcopy(self.raw)
                raw["nodes"][1]["id"] = name
                self.reject(raw)

    def test_unknown_parameters_and_rules_fail_closed(self):
        for key, value in (("rule", "invented_rule"),
                           ("lean", "sorry"),
                           ("claimed_conclusion", "goal")):
            with self.subTest(key=key):
                raw = copy.deepcopy(self.raw)
                raw["nodes"][0][key] = value
                self.reject(raw)

    def test_lean_syntax_cannot_enter_identifiers_or_parameters(self):
        for key in ("id", "rule", "source", "target"):
            with self.subTest(key=key):
                raw = copy.deepcopy(self.raw)
                raw["nodes"][0][key] = "x\n  exact False.elim (by sorry)"
                self.reject(raw)

    def test_literal_types_are_strict(self):
        for value in (1, 0, "true", None, []):
            with self.subTest(positive=value):
                raw = copy.deepcopy(self.raw)
                raw["nodes"][0]["positive"] = value
                self.reject(raw)
        for value in (True, "1", 2):
            with self.subTest(schema_version=value):
                raw = copy.deepcopy(self.raw)
                raw["schema_version"] = value
                self.reject(raw)

    def test_boolean_cannot_be_used_as_premise_reference(self):
        self.node("matching_subset")["matching"] = True
        self.reject()

    def test_final_conclusion_must_equal_exact_goal(self):
        for name in ("hM", "M", self.node("card_bound")["id"], "missing"):
            with self.subTest(result=name):
                raw = copy.deepcopy(self.raw)
                raw["result"] = name
                self.reject(raw)

    def test_export_revalidates_instead_of_trusting_parsed_plan(self):
        self.raw["result"] = self.node("card_bound")["id"]
        parsed = parse_plan(self.raw)
        with self.assertRaises(PlanError):
            export_lean(parsed)

    def test_empty_and_oversized_node_lists(self):
        self.reject({**self.raw, "nodes": []})
        nodes = [{"id": "n" + str(i), "rule": "matching_subset",
                  "matching": "hM"} for i in range(MAX_NODES + 1)]
        self.reject({**self.raw, "nodes": nodes})

    def test_duplicate_json_keys_at_root_and_node_are_rejected(self):
        text = json.dumps(self.raw)
        duplicate_root = '{"schema_version": 1,' + text[1:]
        first_id = json.dumps(self.raw["nodes"][0]["id"])
        duplicate_node = text.replace('"id": ' + first_id,
                                      '"id": "other", "id": ' + first_id, 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "plan.json"
            for label, data in (("root", duplicate_root),
                                ("node", duplicate_node)):
                with self.subTest(label=label):
                    path.write_text(data, encoding="utf-8")
                    with self.assertRaises(PlanError):
                        load_plan(path)

    def test_loading_rejects_oversized_non_utf8_and_invalid_json(self):
        payloads = (b" " * (MAX_PLAN_BYTES + 1), b"\xff", b"{")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "plan.json"
            for data in payloads:
                with self.subTest(size=len(data)):
                    path.write_bytes(data)
                    with self.assertRaises(PlanError):
                        load_plan(path)

    def test_expanded_arithmetic_size_is_bounded(self):
        # A small DAG can describe an exponentially large arithmetic expression.
        previous = self.node("card_bound")["id"]
        for i in range(16):
            name = "double" + str(i)
            self.raw["nodes"].append({
                "id": name, "rule": "add_bounds",
                "left": previous, "right": previous,
            })
            previous = name
        self.reject()

    def test_symbolic_expression_depth_is_bounded(self):
        previous = "M"
        for i in range(40):
            name = "nested" + str(i)
            self.raw["nodes"].append({
                "id": name, "rule": "filter", "source": previous,
                "side": "left", "target": "CL", "positive": True,
            })
            previous = name
        self.reject()

    def test_malformed_json_shapes_fail_as_plan_errors(self):
        for raw in (None, True, 1, "text", [], {}, {"nodes": []}):
            with self.subTest(raw=raw):
                self.reject(raw)
        for nodes in (None, {}, [None], [1], [{}], [["id", "rule"]]):
            with self.subTest(nodes=nodes):
                self.reject({**self.raw, "nodes": nodes})


class PlanRunnerTests(unittest.TestCase):
    @contextmanager
    def runner_workspace(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in (
                "scripts/proof_plan.py", "scripts/plan_check.py",
                "scripts/lean_export.py", "scripts/proof_check.py",
                "proofs/tasks.json", "lean/MatchingProofs/Basic.lean",
                "lean/ProofAudit.lean", "lean/lake-manifest.json",
            ):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes((ROOT / name).read_bytes())

            def git_result(args, **kwargs):
                return SimpleNamespace(stdout=("a" * 40 + "\n")
                                       if "rev-parse" in args else "")
            with patch.object(lean_export, "ROOT", root), \
                 patch.object(lean_export.subprocess, "run",
                              side_effect=git_result), redirect_stdout(io.StringIO()):
                yield root

    def test_export_only_saves_exact_input_and_does_not_claim_lean_acceptance(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export.proof_check, "check") as check:
            result = lean_export.run(PLAN_PATH, "export-control")
            check.assert_not_called()
            out = root / "runs/plans/export-control"
            self.assertEqual(result["status"], "EXPORTED")
            self.assertFalse(result["lean_verified"])
            self.assertEqual(result["model_calls"], 0)
            self.assertEqual(result["input_tokens"], 0)
            self.assertEqual(result["output_tokens"], 0)
            self.assertEqual((out / "plan.json").read_bytes(),
                             PLAN_PATH.read_bytes())
            self.assertEqual(result["candidate_sha256"],
                             hashlib.sha256(
                                 (out / "candidate.leanproof").read_bytes()
                             ).hexdigest())
            self.assertEqual(json.loads((out / "report.json").read_text()),
                             result)

    def test_plan_rejection_is_recorded_before_export(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export.proof_check, "check") as check:
            path = root / "invalid.json"
            path.write_text('{"task":"weak_duality"}', encoding="utf-8")
            result = lean_export.run(path, "bad-control", verify=True)
            out = root / "runs/plans/bad-control"
            self.assertEqual(result["status"], "PLAN_REJECTED")
            self.assertFalse(result["lean_verified"])
            self.assertEqual((out / "plan.json").read_bytes(), path.read_bytes())
            self.assertFalse((out / "candidate.leanproof").exists())
            self.assertEqual(json.loads((out / "report.json").read_text())["status"],
                             "PLAN_REJECTED")
            check.assert_not_called()

    def test_duplicate_run_preserves_existing_artifacts(self):
        with self.runner_workspace() as root:
            lean_export.run(PLAN_PATH, "once")
            out = root / "runs/plans/once"
            before = {p.name: p.read_bytes() for p in out.iterdir()}
            with self.assertRaises(FileExistsError):
                lean_export.run(PLAN_PATH, "once")
            self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()},
                             before)

    def test_declaration_drift_requires_explicit_adapter_review(self):
        with self.runner_workspace() as root:
            task = lean_export.proof_check.task_by_id("weak_duality")
            task = {**task, "declaration": task["declaration"] + " "}
            with patch.object(lean_export.proof_check, "task_by_id",
                              return_value=task):
                with self.assertRaises(PlanError):
                    lean_export.run(PLAN_PATH, "changed-target")
            self.assertFalse((root / "runs/plans/changed-target").exists())

    def test_mocked_verifier_outcome_is_propagated_and_bound_to_candidate(self):
        # This checks orchestration only; it is not a Lean integration success.
        for status in ("ACCEPTED", "ELABORATION_FAILED"):
            with self.subTest(status=status), self.runner_workspace() as root, \
                 patch.object(lean_export.proof_check, "check", return_value={
                     "status": status, "wall_seconds": 0.25,
                 }) as check:
                result = lean_export.run(PLAN_PATH, "verified", verify=True)
                candidate = root / "runs/plans/verified/candidate.leanproof"
                check.assert_called_once_with(
                    "weak_duality", candidate, "verified-check")
                self.assertEqual(result["status"], status)
                self.assertEqual(result["verification_status"], status)
                self.assertEqual(result["lean_verified"], status == "ACCEPTED")
                self.assertEqual(result["steps"]["verification_seconds"], 0.25)


    def test_oversized_input_is_recorded_without_export_or_verification(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export.proof_check, "check") as check:
            path = root / "oversized.json"
            path.write_bytes(b" " * (MAX_PLAN_BYTES + 1))
            result = lean_export.run(path, "large-input", verify=True)
            out = root / "runs/plans/large-input"
            self.assertEqual(result["status"], "INPUT_REJECTED")
            self.assertFalse((out / "candidate.leanproof").exists())
            self.assertFalse(result["lean_verified"])
            check.assert_not_called()

    def test_missing_fingerprint_prerequisite_is_infrastructure_failure(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export.proof_check, "sha256",
                          side_effect=FileNotFoundError("missing trusted source")):
            with self.assertRaises(FileNotFoundError):
                lean_export.run(PLAN_PATH, "missing-source")
            out = root / "runs/plans/missing-source"
            report = json.loads((out / "report.json").read_text())
            self.assertEqual(report["status"], "INFRASTRUCTURE_ERROR")
            self.assertFalse(report["lean_verified"])

    def test_exporter_error_is_not_misclassified_as_bad_plan(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export, "export_lean",
                          side_effect=PlanError("export template unavailable")):
            with self.assertRaises(PlanError):
                lean_export.run(PLAN_PATH, "export-error")
            out = root / "runs/plans/export-error"
            report = json.loads((out / "report.json").read_text())
            self.assertEqual(report["status"], "INFRASTRUCTURE_ERROR")
            self.assertEqual(report["phase"], "export")

    def test_verifier_exception_keeps_failure_report_and_run_binding(self):
        with self.runner_workspace() as root, \
             patch.object(lean_export.proof_check, "check",
                          side_effect=RuntimeError("audit unavailable")):
            with self.assertRaises(RuntimeError):
                lean_export.run(PLAN_PATH, "audit-error", verify=True)
            out = root / "runs/plans/audit-error"
            report = json.loads((out / "report.json").read_text())
            self.assertEqual(report["status"], "INFRASTRUCTURE_ERROR")
            self.assertEqual(report["phase"], "verification")
            self.assertEqual(report["verification_run_id"], "audit-error-check")
            self.assertFalse(report["lean_verified"])


if __name__ == "__main__":
    unittest.main()

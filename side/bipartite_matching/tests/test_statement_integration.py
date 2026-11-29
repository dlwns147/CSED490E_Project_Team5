"""Opt-in real Lean control for the statement-to-search adapter; no model calls."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import unittest
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_lang
import matching_search
import lean_export
from proof_check import safe_run_id, sha256
from local_model import save_json


class StatementIntegrationTests(unittest.TestCase):
    def test_human_reference_statement_through_search_and_lean(self):
        run_id = os.environ.get("STATEMENT_CONTROL_ID", "stmt-control-" +
            datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S") + "-" + uuid.uuid4().hex[:6])
        safe_run_id(run_id)
        out = ROOT / "runs/statement_controls" / run_id
        out.mkdir(parents=True, exist_ok=False)
        task = os.environ.get("STATEMENT_CONTROL_TASK", "weak_duality")
        self.assertIn(task, ("weak_duality", "matching_projections"))
        source = ROOT / "statements" / (task + ".reference.json")
        statement = statement_lang.load_statement(source)
        audit = statement_lang.audit_statement(statement, task=task)
        self.assertTrue(audit["faithful"])
        save_json(out / "faithfulness.json", audit)
        context, goal = statement_lang.compile_search_context(statement, task=task)
        result = matching_search.search(task=task, context=context, goal=goal)
        self.assertEqual(result["status"], "FOUND")
        plan_path = out / "plan.json"
        save_json(plan_path, result["plan"])
        checked = lean_export.run(plan_path, run_id, verify=True)
        summary = {
            "condition": "human_reference_statement_control", "run_id": run_id, "task": task,
            "model_calls": 0, "input_tokens": 0, "output_tokens": 0,
            "reference_statement_sha256": sha256(source),
            "search": {k: v for k, v in result.items() if k != "plan"},
            "verification": checked, "model_success": False,
        }
        save_json(out / "summary.json", summary)
        self.assertEqual(checked["status"], "ACCEPTED")
        self.assertTrue(checked["lean_verified"])
        self.assertEqual(checked["plan_sha256"], sha256(plan_path))
        proof = json.loads((ROOT / "runs/proofs" / (run_id + "-check") / "report.json").read_text())
        self.assertEqual(proof["task"]["id"], task)
        self.assertEqual(set(proof["steps"]), {"parse", "compile", "audit"})
        self.assertIn('"type_matches":true', proof["steps"]["audit"]["stdout"])
        self.assertIn('"kernel_replayed":true', proof["steps"]["audit"]["stdout"])
        print("Statement control report: " + str(out / "summary.json"), flush=True)


if __name__ == "__main__":
    unittest.main()

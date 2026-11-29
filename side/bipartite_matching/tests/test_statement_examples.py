"""CPU checks for the actual few-shot statement translations; no model or Lean."""
import json
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import statement_lang
import statement_model

EXAMPLES = ROOT / "prompts/statement_examples_v1.txt"
FENCE = chr(96) * 3


class StatementExamplesTests(unittest.TestCase):
    def setUp(self):
        self.text = EXAMPLES.read_text(encoding="utf-8")
        self.blocks = re.findall(
            re.escape(FENCE) + r"json\n(.*?)\n" + re.escape(FENCE),
            self.text, re.S)

    def test_complete_examples_are_structurally_valid_v2_statements(self):
        self.assertEqual(len(self.blocks), 2)
        for block in self.blocks:
            with self.subTest(block=block):
                value = statement_lang.parse_statement(block)
                self.assertEqual(value, json.loads(block))
                self.assertEqual(value["schema_version"], 2)

    def test_declared_sets_and_givens_match_the_english_examples(self):
        first, second = map(statement_lang.parse_statement, self.blocks)
        self.assertEqual(first["symbols"], [
            {"name": "A", "type": "edges"}, {"name": "B", "type": "edges"}])
        self.assertEqual(first["assumptions"], [
            {"predicate": "subset", "small": "A", "large": "B"}])
        self.assertEqual(first["goal"], {
            "relation": "le", "left": [{"image": "left", "set": "A"}],
            "right": ["B"]})
        self.assertEqual(second["symbols"], [
            {"name": "U", "type": "left"}, {"name": "V", "type": "right"}])
        self.assertEqual(second["assumptions"], [])
        self.assertEqual(second["goal"], {"all": [
            {"relation": "le", "left": ["U"], "right": ["U", "V"]},
            {"relation": "le", "left": ["V"], "right": ["U", "V"]}]})

    def test_no_task_answer_or_proof_is_used_as_a_demonstration(self):
        for forbidden in ("matching_projections", "weak_duality", "Reference.lean",
                          '"predicate":"matching"', '"predicate":"cover"',
                          "Finset.card_image", "proof_plan"):
            self.assertNotIn(forbidden, self.text)
        for block in self.blocks:
            value = statement_lang.parse_statement(block)
            for task in ("weak_duality", "matching_projections"):
                self.assertFalse(statement_lang.audit_statement(value, task)["faithful"])

    def test_actual_prompt_fits_frozen_context_with_full_thinking_budget(self):
        # The conservative production check reserves UTF-8 bytes plus overhead,
        # even though most prompt bytes tokenize more compactly.
        config = {
            "model": "fixture", "prompt_format": "qwen3-official-raw-v1",
            "options": {"num_ctx": 16384, "temperature": 0.6,
                        "top_p": 0.95, "top_k": 20},
            "budgets": {"cheap": 2048, "think": 8192}}
        self.assertLessEqual(len(self.text.encode("utf-8")), 1500)
        with patch.object(statement_model.model, "load_config", return_value=config):
            actual, _, _, _, prompt = statement_model.prepare(
                "think", 0, "matching_projections", "v2",
                examples_file=str(EXAMPLES))
        self.assertTrue(prompt.endswith(self.text))
        self.assertEqual(prompt.count(self.text), 1)
        request, allowance = statement_model.make_request(
            "fixture", actual, prompt, "think", 0)
        self.assertEqual(request["options"]["num_predict"], 8192)
        self.assertLess(allowance + 8192, request["options"]["num_ctx"])


if __name__ == "__main__":
    unittest.main()

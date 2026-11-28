#!/usr/bin/env python3
"""Integration controls for the proof experiment, not model performance results."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import proof_check


class ProofAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.run_prefix = "audit-test-" + uuid.uuid4().hex[:10]
        cls.task = proof_check.task_by_id("empty_matching")
        cls.reference = (proof_check.ROOT / cls.task["reference_file"]).read_text()

    def run_id(self, label):
        return self.run_prefix + "-" + label

    def check_body(self, body, label):
        with tempfile.TemporaryDirectory(prefix="proof-control-") as directory:
            source = Path(directory) / "body.leanproof"
            source.write_text(body)
            return proof_check.check("empty_matching", source, self.run_id(label))

    def raw_compile_and_audit(self, source, label):
        """Bypass surface filtering to test the independent kernel audit itself.

        Deliberately malformed declarations are compiled only inside bubblewrap.
        The audit runs in a fresh sandbox and reads module data without importing
        candidate extensions. The report preserves this control's evidence.
        """
        out = proof_check.ROOT / "runs/proofs" / self.run_id(label)
        out.mkdir(parents=True, exist_ok=False)
        (out / "Candidate.lean").write_text(source)
        with tempfile.TemporaryDirectory(prefix="proof-control-raw-") as directory:
            base = Path(directory)
            runner, inputs, work, audit_work = [
                base / name for name in ("runner", "input", "compile", "audit")]
            for path in (runner, inputs, work, audit_work):
                path.mkdir()
            (runner / "ProofAudit.lean").write_bytes(
                (proof_check.PROJECT / "ProofAudit.lean").read_bytes())
            (runner / "Candidate.lean").write_text(source)
            (inputs / "declaration.txt").write_text(self.task["declaration"])
            compiled = proof_check.sandbox(work, runner, inputs, [
                "/lean/bin/lean", "-j1", "--root=/runner", "-o",
                "/work/Candidate.olean", "/runner/Candidate.lean"])
            self.assertEqual(compiled["returncode"], 0, compiled)
            artifact = proof_check.read_regular_bounded(
                work / "Candidate.olean", proof_check.MAX_OLEAN_BYTES)
            (inputs / "Candidate.olean").write_bytes(artifact)
            audited = proof_check.sandbox(audit_work, runner, inputs, [
                "/lean/bin/lean", "-j1", "--run", "/runner/ProofAudit.lean",
                "audit", "/input/Candidate.olean", "/input/declaration.txt"])
        report = {"purpose": "infrastructure negative control",
                  "compile": compiled, "audit": audited}
        (out / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        return audited

    def test_correct_reference_passes(self):
        report = self.check_body(self.reference, "reference")
        self.assertEqual(report["status"], "ACCEPTED", report)

    def test_incomplete_proofs_fail_axiom_audit(self):
        for tactic in ("sorry", "admit"):
            with self.subTest(tactic=tactic):
                report = self.check_body("by\n  " + tactic + "\n", tactic)
                self.assertEqual(report["status"], "KERNEL_AUDIT_REJECTED", report)
                self.assertIn("sorryAx", report["steps"]["audit"]["stderr"])

    def test_incorrect_proof_fails_elaboration(self):
        report = self.check_body("by\n  exact True.intro\n", "wrong-proof")
        self.assertEqual(report["status"], "ELABORATION_FAILED", report)

    def test_appended_commands_fail_full_term_parser(self):
        for index, command in enumerate((
                "axiom cheat : False", "theorem candidate : True := by trivial")):
            with self.subTest(command=command):
                report = self.check_body(self.reference + "\n" + command + "\n",
                                         "appended-" + str(index))
                self.assertEqual(report["status"], "PARSE_REJECTED", report)

    def test_unclosed_comment_cannot_hide_wrapper(self):
        report = self.check_body(self.reference + "\n/-", "unclosed-comment")
        self.assertEqual(report["status"], "PARSE_REJECTED", report)

    def test_executable_elaboration_is_outside_experiment_policy(self):
        for feature in ("run_tac", "run_elab", "native_decide", "set_option"):
            with self.subTest(feature=feature):
                report = self.check_body("by\n  " + feature + "\n", "policy-" + feature)
                self.assertEqual(report["status"], "POLICY_REJECTED", report)

    def test_reference_lemma_is_not_available(self):
        report = self.check_body(
            "by\n  exact MatchingProofs.Reference.empty_matching E\n",
            "hidden-reference")
        self.assertEqual(report["status"], "ELABORATION_FAILED", report)
        self.assertIn("unknown", report["steps"]["compile"]["stdout"].lower())

    def test_hall_theorem_is_not_available(self):
        report = self.check_body(
            "by\n  exact Finset.all_card_le_biUnion_card_iff_existsInjective'\n",
            "hall-unavailable")
        self.assertEqual(report["status"], "ELABORATION_FAILED", report)
        self.assertIn("unknown", report["steps"]["compile"]["stdout"].lower())

    def test_changed_goal_is_rejected_independently(self):
        declaration = self.task["declaration"].replace(
            ": MatchingProofs.IsMatching E ∅", ": True")
        audited = self.raw_compile_and_audit(
            "import MatchingProofs.Basic\n" + declaration + " := by trivial\n",
            "changed-goal")
        self.assertNotEqual(audited["returncode"], 0)
        self.assertIn("does not match", audited["stderr"])

    def test_even_unused_custom_axioms_are_rejected(self):
        audited = self.raw_compile_and_audit(
            "import MatchingProofs.Basic\naxiom cheat : False\n" +
            self.task["declaration"] + " :=\n" + self.reference,
            "custom-axiom")
        self.assertNotEqual(audited["returncode"], 0)
        self.assertIn("introduces an axiom: cheat", audited["stderr"])

    def test_extra_import_is_rejected_independently(self):
        audited = self.raw_compile_and_audit(
            "import MatchingProofs.Basic\nimport Lean\n" +
            self.task["declaration"] + " :=\n" + self.reference,
            "extra-import")
        self.assertNotEqual(audited["returncode"], 0)
        self.assertIn("Unexpected candidate import: Lean", audited["stderr"])

    def test_kernel_replay_rejects_a_forged_proof(self):
        # This candidate compiles because it deliberately disables the initial
        # kernel check and assigns True.intro to an unrelated matching goal.
        # The fresh audit must reject it even though its recorded type is exact.
        audited = self.raw_compile_and_audit(
            "import MatchingProofs.Basic\n"
            "set_option debug.skipKernelTC true\n" +
            self.task["declaration"] +
            " := by\n"
            "  run_tac do\n"
            "    let goal ← Lean.Elab.Tactic.getMainGoal\n"
            "    goal.assign (Lean.mkConst ``True.intro)\n",
            "forged-kernel-proof")
        self.assertNotEqual(audited["returncode"], 0)
        self.assertIn("(kernel) declaration type mismatch", audited["stderr"])

    def test_private_paths_and_reference_are_not_mounted(self):
        with tempfile.TemporaryDirectory(prefix="proof-mount-control-") as directory:
            base = Path(directory)
            work, runner, inputs = [base / name for name in ("work", "runner", "input")]
            for path in (work, runner, inputs):
                path.mkdir()
            probe = (
                "from pathlib import Path; "
                "assert not Path('/home/maz2r').exists(); "
                "assert not Path('/trusted/MatchingProofs/Reference.olean').exists(); "
                "assert not Path('/work/proofs/references').exists(); "
                "print('isolated')"
            )
            result = proof_check.sandbox(
                work, runner, inputs, ["/usr/bin/python3", "-c", probe])
            self.assertEqual(result["returncode"], 0, result)
            self.assertEqual(result["stdout"].strip(), "isolated")


if __name__ == "__main__":
    unittest.main()

E-0192 fix round 1 is complete (CPU only, 0 GPU-hours). Both blocking issues are addressed; the full report is in experiments/E-0192/exec_report.md under "Fix round 1". `precheck --report` returns OK.

1. **Size gate is now enforced.** The development size gate failed for both comparisons, so the three lower-bound decision rows (suppression_lcb_pp, forecast_skill_lcb, matched_acceptance_gain_lcb_pp) are now null in metrics.json and decide nothing. Their values are kept as clearly labelled descriptive_* metrics. The decision results are the two upper bounds:
   - matched gain upper bound: −3.7 pp;
   - suppression upper bound: +39.4 pp.

   The held-out stage was rerun under the same name; all numbers are identical.
2. **Blind audit done, by an LLM reviewer (not a human).** Fresh Claude sessions graded the 93 changed-submission proofs (73 problems) and audited the 73 problem statements. They saw only the shuffled texts. They did not see the arm, the judge verdict, the keys or the hypothesis.
   - Agreement with the strict judge: 78.2% (68 of 87 proofs both graded), Cohen kappa 0.47.
   - The reviewer was stricter: it accepted 15 proofs, the judge 32.
   - Statements: 6 of 73 flagged, mostly answer-only phrasing. None needs an external reference. The pool has no reference solutions.
   - Matched gain upper bound by label set:

| Labels on the changed proofs | Gain upper bound |
|---|---|
| Strict judge | −3.9 pp |
| LLM reviewer | +1.1 pp |
| Each judge/reviewer disagreement resolved for the restart | **+4.6 pp** |
| That, plus grade failures and the 6 flagged statements resolved for the restart | +10.3 pp |

   Plainly: plausible adverse label changes do move the upper bound past +3. The decision rows stay on the strict-judge labels; the audit results are reported as sensitivity.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0192/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "matched baseline when the restart costs more than the costliest anchor (22.3% of draws; not at the point estimate)", registered: "measured hull at equal mean cost, no extrapolation", ran: "best anchor at lower cost (free disposal); gain is then an upper bound", affects_decision: false}
  - {what: "blind changed-submission, specification and reference audit by an LLM reviewer", registered: "blind validity sensitivity on changed submissions; audit specifications and references", ran: "fresh blinded Claude sessions graded the 93 changed proofs and 73 statements (not a human reviewer); agreement 78.2%, kappa 0.47; gain UCB +1.1 pp under its labels, +4.6 pp under the most adverse plausible disagreement resolution; decision rows stay on strict-judge labels", affects_decision: false}
  - {what: "size gate failed: lower-bound decision rows suppression_lcb_pp, forecast_skill_lcb, matched_acceptance_gain_lcb_pp reported as null (imprecise); values kept as descriptive_* metrics", registered: "limit inference to justified upper bounds if below MDE", ran: "as registered", affects_decision: false}
  - {what: "specification choices not in the prereg", registered: "family-adjusted piecewise hazard, pooled attempt/length-bin acceptance", ran: "families <10 problems pooled as other (11 families); hazard bins 0/8/16/24/32/48/64/96k; grader failures counted as not accepted", affects_decision: false}
  - {what: "smoke size", registered: "1-2 units", ran: "development problems only, internal 70/70 split, 40 draws (held-out unscored until after the size gate)", affects_decision: false}
  - {what: "one truncated jobs.jsonl row (smoke 20261205-140556, cut by a /home1 read-only event); row text kept in results/logs_txt/jobs_jsonl_truncated_row_140556_smoke.txt and the smoke rerun under the same name", registered: "-", ran: "-", affects_decision: false}
changed_files_outside_experiment: []
summary: "Gate enforced: lower-bound rows null; decision upper bounds suppression_ucb +39.4 pp, matched gain UCB -3.7 pp (strict judge). Blind LLM audit of 93 changed proofs: 78.2% agreement (kappa 0.47); gain UCB +1.1 pp under its labels, +4.6 pp (past +3) under the most adverse plausible disagreement resolution. 0 GPU-h."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** Fix round 1 of E-0192 (shared difficulty and restart recovery):
- The failed development size gate is now enforced. Only upper bounds decide: the restart's gain over uninterrupted single attempts at equal mean cost has an upper bound of −3.7 points under the strict judge. The lower-bound mechanism results are kept as descriptive numbers only.
- A blind review of the changed proofs by a fresh language-model session was added.

**What was run.**
- The held-out analysis was rerun with the gate rule. Its numbers are unchanged.
- 93 proofs whose submission differs between the restart and the baseline (73 held-out problems) were shuffled and stripped of arm, verdict and hypothesis. They were graded by six fresh Claude sessions under the same strict rubric, and a seventh session checked the 73 problem statements.
- The matched-cost gain was recomputed under the reviewer's labels and under adverse label changes.

**Result.**
- The reviewer agreed with the strict judge on 78.2% of 87 jointly graded proofs (kappa 0.47) and accepted fewer proofs: 15 against 32.
- Gain upper bound under each label set:
  - strict judge: −3.9 points (registered value −3.7);
  - reviewer's labels: +1.1 points;
  - every disagreement resolved in the restart's favour: +4.6 points, past the +3 threshold;
  - adding grader failures and the 6 flagged statements: +10.3 points.
- Suppression upper bound: +39.4 points.

**Checks.**
- Known-answer tests pass and the smoke check passes.
- The engine precheck passes.
- One job log row cut by a temporary read-only file system was set aside, and that job was rerun under the same name.

**Caveats.**
- The reviewer is a language model of the same family as the executor, not a human.
- The pool has no reference solutions.
- Plausible adverse relabelling crosses the +3-point threshold, so the archival upper bound depends on which grader is trusted.
~~~

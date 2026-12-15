E-0113 (the first-reminder restart screen) passes this bounded re-audit: the previous blocking grading defect is repaired in full answers and retained prefixes. The corrected results still support a negative exploratory screen on the stored Euler bank, without supporting a population-level claim change. [OBS:experiment/code/e0113_screen.py:299-320] [OBS:experiment/results/corrected/analysis.json]

### Repair verification

The corrected grader normalizes positive exponent signs before regrading. Both boundary and length-prefix grading receive this same grader, so the correction is not restricted to final answers. The retained pe776 record shows corrected grading of both its final answer and reminder-boundary answer. [OBS:experiment/code/e0113_screen.py:61-71] [OBS:experiment/results/corrected/attempts_recon.jsonl:72]

The fixture, strict-analysis and corrected-analysis reruns have successful job records and corresponding logs in the original experiment’s `results/jobs/` directory. Corrected metrics agree with the analysis artifact and execution log; reconstruction reports one intended grading difference and no token or submission mismatches. These are read-only consistency checks, not newly executed measurements. [OBS:experiment/results/jobs.jsonl] [OBS:experiment/results/corrected/recon_checks.json] [OBS:experiment/results/corrected/metrics.json]

For 170 Euler problems with three stored attempts each, the corrected reminder policy versus termination-triggered RESTART has:

- Utility difference **−38.7148 U**, with a 95% problem-bootstrap interval of **[−49.8409, −28.4614]**.
- Accuracy difference **−2.75 percentage points**, with interval **[−4.31, −1.37]**.
- Additional input-plus-output cost of **71,939 tokens per problem**, with interval **[52,144, 94,071]**. [OBS:experiment/results/corrected/analysis.json]

The minimum detectable effect remains **15.34 U**, above the prespecified useful effect of **2 U**. This limits small-effect detection; it does not make the observed large negative contrast inconclusive. The result remains exploratory because the policy was motivated by the same bank. [OBS:experiment/results/corrected/analysis.json] [OBS:experiment/prereg.md] [INFER]

### Remaining findings

The previous nonblocking limitations remain: incomplete retry fixtures, incomplete disagreement evidence, omitted failed-job expenditure in the narrative, and no supplied repository diff verifying scope. The repair also leaves stale strict-grading language and an unlabeled strict-score figure. These require reporting and evidence-retention fixes, but do not overturn the repaired negative screen. [OBS:experiment/audit_codex.md] [OBS:experiment/exec_report.md:63] [OBS:experiment/results/figures.yaml] [INFER]

```verdict
pass: true
blocking: []
nonblocking:
  - "experiment/exec_report.md:53 and exec_stdout.md report corrected utility as -38.72, whereas corrected/analysis.json stores -38.714798, which rounds to -38.71. Correct the displayed rounding."
  - "experiment/exec_report.md:63 retains the superseded assertion that positive exponent signs violate the stated format. Replace that sentence with the resolved equivalence rule. Label the existing figure and primary metrics explicitly as strict-score artifacts, or present corrected artifacts as primary."
  - "experiment/code/e0113_screen.py:226-229 still omits charged retries before versus after stopping, while lines 41-42 discard failed-request costs. Add those fixtures and reject unknown incurred costs before reuse; the current bank reports no affected requests."
  - "experiment/code/e0113_screen.py:420-423 retains correctness-disagreement sampling, truncated answers and no selected length-prefix text or problem specification. Retain complete selected-answer evidence and per-row adjudications."
  - "experiment/exec_report.md does not fully account for initial failed jobs and repair-run expenditure recorded in results/jobs.jsonl. Update the execution accounting."
  - "The executor reports no changes outside the experiment, but no before-and-after repository diff was supplied to verify that assertion."
prereg_deviations:
  - "The grading repair adds positive-exponent normalization after the initial audit; strict and corrected results are retained separately."
  - "The retry fixture covers an excluded failed request before the boundary rather than the registered before-versus-after retry cases."
  - "The disagreement sample uses correctness differences rather than policy-answer differences, and required specification and selected-prefix evidence remains incomplete."
```
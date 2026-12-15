E-0132 (CONFFLOOR) ran on CPU only (0 GPU-h) on the 510 E-0107 Euler attempts with E-0129 corrected labels (261 correct, 51.18%). All seven pre-run sanity tests passed. Gates failed for P1 (29 problems, below 31, and MDE 0.215), P2 (iid shift 0.042 below MDE 0.083) and P4 (MDE 0.205), so those are descriptive; the within-cell correlation P3 passed its gate. Full report: experiments/E-0132/exec_report.md.

Key numbers (rate that the right member is higher unless stated; Bonferroni-adjusted 95% intervals over 4 endpoints):
- P1 wrong-higher rate, content-only final-message log-probability: 0.517 [0.379, 0.655] (29 problems; gate failed). Legacy (with structural tokens): 0.724 [0.552, 0.879]; whole trace 0.431.
- P2 lowest-group shift: -0.017 [-0.086, 0.052] (gate failed); D_full 0.621, D_eq 0.638, iid-block prediction +0.042.
- P3 within-cell rho: 0.033 [-0.044, 0.093] (141 cells; gate passed): the C-0089 win row (upper bound of |rho| < 0.30) is met, the kill row is not.
- P4 early right-higher (floored F1; F2 identical): 0.433 [0.267, 0.600] (30 landmark problems; gate failed).
- Terminal right-higher (F1; F2 identical): 0.733 [0.550, 0.883] landmark, 0.658 [0.421, 0.868] on submitted pairs. Neither the win (lower bound >= 0.60) nor the kill (upper bound < 0.60) row is met.

Deviations and choices: the final message is the last final-channel message anywhere in the attempt (submitted attempts end with a tool call, so the last-request reading would give no pairs); failed-gate endpoints carry an uninformative interval in metrics.json instead of null (real values in the raw_* metrics and analysis.json); the one-item job ran an earlier revision of the script; the structural-share decomposition was not computed exactly.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0132/results
sanity_test_passed: true
infeasible: false
deviations: ["final message = last final-channel message in the attempt (the last-request reading has no submitted attempts)", "metrics for gate-failed endpoints P1, P2, P4 are an uninformative interval (0/1, -1/1) instead of null; raw values in raw_* metrics", "one-item job ran an earlier script revision; full run includes pe153", "exact structural-share decomposition of the legacy shift not computed", "full job used --mem=12G"]
changed_files_outside_experiment: []
summary: "Sanity 7/7 passed; gates failed for P1, P2, P4, passed for P3; P3 rho 0.033 [-0.044,0.093]; P4 early 0.433 [0.267,0.600]; terminal 0.733 [0.550,0.883]; P1 content wrong-higher 0.517 [0.379,0.655]; no other win or kill row met"
```

~~~brief
**What changed.** E-0132 (CONFFLOOR) ran: with corrected labels and floored confidence, content-only final-message log-probability separates right from wrong at 0.517 [0.379, 0.655], and the within-cell correlation between calls and confidence is 0.033 [-0.044, 0.093].
**What was run.** A CPU-only pass over the 510 logged E-0107 Euler attempts (corrected labels, 261 correct): within-problem pairs compared on final-message log-probability (with and without structural tokens), lowest-group confidence (full versus equal length), early and terminal floored top-5 confidence, and the calls-confidence correlation within problem and correctness cells.
**Result.** Terminal confidence picks the right member 0.733 [0.550, 0.883] (30 problems; predicted lower bound at least 0.60, not met). Early confidence 0.433 [0.267, 0.600] (predicted upper bound below 0.5, not met). Lowest-group shift -0.017 [-0.086, 0.052] against an iid-block prediction of +0.042. The calls-confidence correlation is inside the +-0.30 margin, so the C-0089 win row is met. Floors F1 and F2 give identical rates.
**Checks.** All seven sanity tests passed (E-0123 rates reproduced, floor fixtures, planted coverage 98%, order-statistic fixture, planted correlation, 10 of 10 final-channel matches, join for 510 of 510). Gates failed for P1 (29 problems, MDE 0.215), P2 and P4 (MDE 0.205), so those are descriptive and carry an uninformative interval in metrics.json. Deviation: the final message is the last final-channel message anywhere in the attempt.
**Caveats.** One bank, three non-independent seeds, 19 to 30 problems per pair set; planted correlation recovery was 0.598 for a true 0.5, near the tolerance edge; the exact structural-share decomposition was not computed.
~~~

E-0113 (first-reminder restart admission screen, a replay of the E-0107 Euler bank: 170 problems x 3 gpt-oss-120b seeds, CPU only) was rerun after audit round 0. The blocking issue was that the strict grade rejected pe776 answers written with a '+' exponent sign (e+33), which the statement does not forbid. Corrected grading now accepts e+NN as eNN on every graded text: full finals and all boundary and length prefixes. 2 of 510 bank finals carry a '+' exponent, and 1 changes grade. The decision does not change. Every number below is from `experiments/E-0113/results/analysis.json` (strict) or `experiments/E-0113/results/corrected/analysis.json` (corrected).

- reminder_restart minus restart, U_all: strict -38.62 U [-49.84, -28.30]; corrected -38.72 U [-49.84, -28.46].
- Accuracy: strict -2.65 pp [-4.12, -1.27]; corrected -2.75 pp [-4.31, -1.37].
- reminder_restart minus length_restart, U_all: strict -75.94 U; corrected -76.04 U.
- MDE_U: 15.35 strict, 15.34 corrected.
- All 9 fixtures passed again, with 0 reconstruction mismatches. The corrected run's single regrade difference is the intended pe776 flip.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0113/results
sanity_test_passed: true
infeasible: false
deviations: ["audit round 0: added corrected grading (e+NN accepted as eNN) applied to all finals and prefixes; strict (results/) and corrected (results/corrected/) both reported; metrics.json keeps strict", "disagreement review covers 30 of 99 disagreements (prereg cap 'up to 30')", "ONE-RESTART chord not reported because reminder_restart cost lies outside the [ONE, RESTART] cost range"]
changed_files_outside_experiment: []
summary: "reminder_restart minus restart U_all strict -38.62 [-49.84,-28.30], corrected -38.72 [-49.84,-28.46]; acc -2.65/-2.75 pp; win (>2) not met, kill (<0) met; MDE_U 15.35; fixtures 9/9"
```

~~~brief
**What changed.** The audit's grading repair for pe776 (an exponent written as e+33) changes one answer's grade but not the result. Restarting at the first reminder still scores about 38.7 utility units below the restart baseline (95% interval -49.8 to -28.5).
**What was run.** A replay of the existing E-0107 Euler bank (170 problems, 3 gpt-oss-120b attempts each, seeds 151-153), with no new model calls. It compares restarting at the first "answer not submitted" reminder against restarting only when an attempt ends without submitting, a token-length threshold policy and a single attempt. It now runs under both the strict grader and a corrected grader that accepts a plus sign in the exponent.
**Result.** Predicted more than +2 utility units over restart. Observed -38.6 under strict grading and -38.7 under corrected grading. Accuracy drops by 2.65 and 2.75 percentage points, and total tokens rise by about 72 thousand per problem. The length-threshold policy beats the reminder policy by about 76 units. The minimum detectable effect is 15.3 units.
**Checks.** The 9 known-answer fixtures pass. The rebuilt attempts match the logged bank exactly. 2 of 510 final answers carry a plus exponent and 1 changes grade under the correction.
**Caveats.** The result is exploratory, since the policy was motivated by this bank. The three seeds are not independent problems. Input tokens dominate the cost.
~~~

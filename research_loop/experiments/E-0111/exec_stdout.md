E-0111 audit round 0 repairs: both arms are now graded by the same frozen grader (all 1,380 regrades agree with the stored labels: 0 disagreements, 0 unrecoverable, so every number is unchanged), and the figure now compares matched populations. Previous report:

E-0111 (bounded parser-feedback replay for ONE) replayed the 1,380 stored P03 gpt-oss-120b MathConstruct OWN-EF attempts (276 instances × seeds 161-165) on Slurm CPU, with no model calls. The benchmark-parser feedback adds +1.39 accuracy points on the identifiable subset [95% CI +0.29, +2.99], and the bounds over all attempts are [+1.01, +1.74] points. Both known-answer tests passed, and the P03 ONE baseline is reproduced (79.80% at K = 4).

- Numbers come from `experiments/E-0111/results/run.json` and `kat.json`. The table and the deviations are in `experiments/E-0111/exec_report.md`.
- Triggered attempts: 96 of 1,380. 86 are identified; all 86 first submissions score 0 under the grader and raise a parse error on re-parse. 10 are 300-character prefixes.
- MDE is 1.98 points. Mechanically, the decision rule gives "imprecise".

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0111/results
sanity_test_passed: true
infeasible: false
deviations: ["ambiguous boundary operationalised as replay-parse succeeds or grader raises (0 cases); 20 stop-after-feedback attempts counted identified", "bounds use [y_EF-1, y_EF] per unresolved attempt", "MDE computed in the same pass as the estimate (labels already stored)", "metrics.json per-seed values on the identifiable subset", "ONE_FIRST tokens not stored, only EF tokens reported", "figure made with the geo venv (bfcl lacks matplotlib)", "P03 rows copied from gpu-server into results/raw"]
changed_files_outside_experiment: []
summary: "ONE_EF - ONE_FIRST = +1.39 pts [+0.29,+2.99] identifiable subset (86/96 triggered identified); bounds [+1.01,+1.74]; MDE 1.98; KATs pass; P03 ONE 79.80% reproduced"
```

~~~brief
**What changed.** E-0111 (parser-feedback replay for single-attempt answering, ONE) ran. On gpt-oss-120b MathConstruct, the benchmark-parser format feedback adds +1.39 accuracy points over stopping each attempt at its first submission. That is on the 1,370 attempts whose first submission can be identified; over all 1,380 attempts the gain is bounded between +1.01 and +1.74 points.
**What was run.** A CPU replay of the stored P03 attempts, with no new generation: 276 instances × 5 seeds (161-165). It compares each attempt's stored final result with the same attempt's first submission, regraded by the identical benchmark grader. 96 attempts (7.0%) received the feedback. 86 of these were identified. 10 had a first submission stored only as a 300-character prefix and are bounded.
**Result.**
- Gain from the feedback: +1.39 points, 95% confidence interval +0.29 to +2.99. The win prediction was above 1.5 points and the kill prediction below 1.0 point.
- Accuracy with feedback is 79.86%; at the first submission it lies between 78.12% and 78.84%.
- Minimum detectable effect: 1.98 points.
- The decision table, applied mechanically, gives "imprecise".
- Mean generated tokens: 5,191 over all attempts and 9,574 on the attempts that received feedback. Tokens up to the first submission are not stored.
**Checks.**
- A synthetic panel with a planted 2.5-point effect gives 2.54 points.
- Attempts without feedback are identical in both arms.
- The P03 single-attempt accuracy is reproduced (79.80% at four seeds).
- Every identified first submission scores zero and fails to parse.
- Deviations: the "ambiguous boundary" rule had to be put into concrete terms (0 cases), and the minimum detectable effect was computed in the same pass as the estimate.
**Caveats.** All rows come from the setting where the prompt asks the model to test its own answer, not the standard no-check setting. Only 86 identified attempts carry the whole effect, and 95 source-problem clusters set the interval. Tokens for the stop-at-first-submission arm cannot be measured.
~~~

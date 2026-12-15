E-0109 (submission-objective restart vs one measured rival) stopped at its preregistered power and runtime gate, so no generation ran. The preparation ran on CPU from the E-0107 bank (gpt-oss-120b, 170 Euler problems x 3 seeds, 85 development / 85 evaluation problems). All 9 synthetic fixtures passed. The label-free rule (fewest predicted tokens per submission) picked the 38k cutoff, which is the same policy as the frozen rival RESTART. RESTART was chosen over ONE on development utility, 44.43 vs 43.81. The gate failed. Details are in experiments/E-0109/exec_report.md and results/prep.json.

- Development estimates (ktok per submission): 8k 22.78, 16k 19.09, 24k 16.99, 38k 16.41. 38k was selected in 1,983 of 2,000 resamples.
- Selected policy vs RESTART on development: token ratio 1.00 (a win needs <= 0.90). The accuracy and utility differences are 0 because the two policies are identical.
- Minimum detectable effects at n = 85 with 2 replicates: accuracy 0.063 (distance to boundary 0.02), utility 6.47 (distance 2.0), token contrast 1.67 ktok (distance 1.43). None is decidable.
- Projected runtime is 2.22 GPU-h, above the 2.0 cap.
- GPU-h used: 0.0, from two CPU jobs. The first run had a wrong hand-computed fixture constant (7,000 instead of 6,750). It was fixed and the script was rerun.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0109/results
sanity_test_passed: true
infeasible: true
deviations: ["Rival candidates limited to ONE and RESTART; PHP, short-m@k and online DeepConf have no records on the E-0107 development sessions, so they are ineligible", "s_D for the 2-replicate design = between-problem SD of development mean contrasts + within-problem variance/2 (estimator not fixed by prereg)", "fixture constant (pooled plug-in 7000 -> 6750) corrected and prep rerun once", "no metrics.json: the gate failed before any evaluation data"]
changed_files_outside_experiment: []
summary: "Gate INFEASIBLE/UNDERPOWERED before generation: the label-free selection picked the 38k cutoff, identical to the frozen rival RESTART (dev token ratio 1.00); MDEs at n=85 (acc 0.063, U 6.47, tok 1.67k) exceed the distances to the boundaries; projected 2.22 GPU-h > 2.0 cap; fixtures 9/9 pass."
```

~~~brief
**What changed.** E-0109 (two-attempt restart that stops at the first submission, cutoff chosen to minimise predicted tokens per submission) cannot differ from its rival. On development data the rule picks the full 38,000-token cutoff, and that is exactly the termination-triggered restart policy (RESTART) it was to be compared against.
**What was run.** CPU-only preparation on the earlier logged Euler bank (gpt-oss-120b, 170 problems, 3 seeds each), split into 85 development and 85 evaluation problems. It tested 9 synthetic fixtures, estimated each cutoff (8k, 16k, 24k, 38k tokens) by replaying ordered pairs of sessions, chose the rival by development utility (utility = 100 x accuracy - 0.5 x thousand generated tokens), and computed minimum detectable effects and a runtime projection. No new generation was run.
**Result.** Tokens per submission: 22.8k at 8k, 19.1k at 16k, 17.0k at 24k, 16.4k at 38k. 38k was chosen in 1,983 of 2,000 resamples. The rival is RESTART (utility 44.43; single attempt 43.81). Predicted token ratio is 1.00 against the required 0.90 or less; accuracy and utility differences are 0. Minimum detectable effects with 85 problems: accuracy 6.3 points, utility 6.5 units, token contrast 1.67k. All are larger than their distances to the decision boundaries. Projected cost is 2.22 GPU-hours against a 2.0 cap.
**Checks.** All 9 fixtures pass; the first run had a wrong hand-computed expected value (7,000 instead of 6,750), which was fixed and rerun. The replay at 38k matches the direct records for all 510 attempts. Single attempt and RESTART were the only possible rivals: the other candidates have no records on these sessions.
**Caveats.** The cutoff estimates come from replay and depend on the cap-invariance assumption (claim C-0167). The runtime projection uses earlier high-concurrency throughput and may be optimistic. Nothing was measured on the evaluation half.
~~~

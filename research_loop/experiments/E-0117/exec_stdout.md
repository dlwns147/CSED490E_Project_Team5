E-0117 audit round 0 repair (shuffle donor pool keeps donor problems and excludes the recipient; regenerated, unchanged at 0.00). Original result: ran on CPU (0 GPU-h): the printed-value reader never recovers the answer of a never-submitting Euler attempt (0 of 77 candidates), so ONE_PF equals ONE exactly and the kill row is met. Details: experiments/E-0117/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0117/results
sanity_test_passed: true
infeasible: false
deviations: ["0 reader hits, so the hit adjudication was empty; 30 misses adjudicated", "planted synthetic bank not run separately (with 0 hits the accounting is trivially exact)", "first fixture run failed the scientific-notation case; regex fixed before the full run", "run by the main session (executor agents paused by the usage limit)"]
changed_files_outside_experiment: []
summary: "125 never-submitters, 77 with an R1 printed-integer candidate, 0 hits (R2 and numeric grading also 0); dU ONE_PF - ONE = 0.00 [0,0] (kill < +0.25 met); baselines reproduced (ONE 50.98%, RESTART 53.92%); last printed values are intermediate results"
```

~~~brief
**What changed.** Using the last number an unfinished attempt's own code printed as its answer recovers nothing: on 125 gpt-oss-120b Euler attempts that never submitted, none of the 77 printed numbers was the right answer.
**What was run.** A replay of the 510 logged Euler attempts with no model calls: for each attempt that never submitted, the last integer printed by its code (under a rule fixed before looking at answers) was graded instead of the usual text fallback.
**Result.** 0 correct out of 77, so accuracy and utility are exactly unchanged (the idea's stop condition was a gain below 0.25 utility). The printed numbers are intermediate results such as small-case tests and partial counts.
**Checks.** The earlier one-attempt and restart accuracies were reproduced exactly; all format fixtures pass; 30 of the misses were read by hand and none is an answer.
**Caveats.** This kills only this specific reader on this bank; attempts that never submit are mostly ones that never reached the final computation.
~~~

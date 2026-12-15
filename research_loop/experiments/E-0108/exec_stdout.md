E-0108 is infeasible as written: the CPU known-answer test 3 (screen coverage) fails, so no GPU run was started. Details and the exact fix options are in experiments/E-0108/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0108/results
sanity_test_passed: false
infeasible: true
deviations: []
changed_files_outside_experiment: []
summary: "Known-answer test 3 fails: with n=40 the 10-cell simultaneous-bound kill rule fires at zero gain in 5% of replications (needs >=80%); about n=160 is needed at s_D 9, or a single preregistered cell (n 33-56), or a calibration-only first round. Manifest frozen; tests 1-2 pass; no GPU used."
```

~~~brief
**What changed.** The proof-restart screening pilot E-0108 cannot decide anything at 40 problems, so it was stopped before any GPU time was spent.
**What was run.** Only the CPU preparation: a frozen 40-problem manifest drawn from 600 unseen olympiad problems, and three planted-answer tests of the analysis.
**Result.** Two tests pass. The third shows that the planned "discontinue" rule, which takes the best of 10 restart settings, would fire on a truly useless method only 5% of the time at 40 problems (the design required 80%); about 160 problems are needed at the expected noise.
**Checks.** The kill rule never fired wrongly on a genuinely useful method (0% at a +4 utility gain).
**Caveats.** The noise level is the design's own guess; options to fix it are a 160-problem first round, a single pre-chosen restart setting, or a calibration-only first round.
~~~

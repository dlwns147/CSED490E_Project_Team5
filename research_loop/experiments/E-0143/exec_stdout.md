E-0143 (PROBE-SKIP CPU screen) ran on the 30 stored problems (0 GPU-h): the medium-effort probe length does not identify cap-bound problems, the cross-fitted rule never skips, and the certificate is just the probe cost, -3.24 utility units (90 percent upper bound -2.87), so the kill row is met. All four known-answer tests passed; precheck OK. Details: experiments/E-0143/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0143/results
sanity_test_passed: true
infeasible: false
deviations:
  - "crossfit_L_ub90 per-unit rows repeat the single bootstrap bound on 30 problems so the engine mean equals the bound"
  - "paired worst-case contrast equals the primary difference (L_probe minus L_prompt per problem)"
changed_files_outside_experiment: []
summary: "PROBE-SKIP cross-fitted L -3.24 U (ub90 -2.87), never skips; statement route L 0.0; diff -3.24; only 5 of 30 problems cap-bound, probe AUC 0.40; kill row met"
```

~~~brief
**What changed.** E-0143 (skipping the high-effort attempt on problems a medium-effort probe predicts will hit the 48k cap) was screened on the 30 stored problems: the probe's length does not predict cap-bound problems, so nothing can be skipped safely and the policy only pays the probe.
**What was run.** CPU only, 0 GPU-hours: leave-one-problem-out threshold fitting with a 2,000-resample problem bootstrap, for the probe length and for statement length, plus four known-answer tests.
**Result.** Cross-fitted certificate for probe-skip: -3.24 utility units (predicted at least +2.0); one-sided 90 percent upper bound -2.87 (kill threshold below 2.0, met); difference to statement routing -3.24 (predicted at least +1.0), since statement routing also never skips (0.0). Only 5 of 30 problems have no completion; probe AUC for them is 0.40 (replicate attempt 0.51). Tokens per problem: medium 6.48 thousand, one high-effort attempt 33.80 thousand, probe-skip policy 40.28 thousand (nothing saved), statement route 33.80 thousand. No completions lost because nothing was skipped. Label-based reading (provisional): 12.27 for one high attempt, 9.03 for probe-skip.
**Checks.** Medium T confirmed as generated tokens (equals token count in all 60 rows; mean 6.28 thousand). Planted recovery 1.56 vs 2.18 analytic; null banks fail 200 of 200; never-skip replay 33.80; duplicate-ID test passed.
**Caveats.** Only 5 cap-bound problems and 30 problems in total, so the screen is weak (planned minimum detectable effect 7.7 to 12.8); the certificate is a worst case that treats every skipped completion as lost; census labels are provisional.
~~~

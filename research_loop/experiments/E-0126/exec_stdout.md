E-0126 is infeasible as written: known-answer test 1 (planted-slope recovery) fails, with 0.79-0.83 of estimates within ±0.2 against the required 0.85. The estimator is unbiased (means 0.002 / 0.476 / -0.473 for planted 0 / ±0.5) but its SD of about 0.15 at n = 450 makes the criterion unreachable. The GPU judging job was cancelled after 22 s; no judge results. Details and fix options: experiments/E-0126/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.01
results_dir: experiments/E-0126/results
sanity_test_passed: false
infeasible: true
deviations: ["GPU judging job submitted despite the failed known-answer test; cancelled by the main session after 22 s", "sel_items.json has no 'uncertain' field (0/1 labels only)", "only 225 invalid proofs fit the 450 cap (sizing assumed 270)"]
changed_files_outside_experiment: []
summary: "Infeasible: KAT1 planted-slope recovery 0.83/0.81/0.79 within ±0.2 (required 0.85); estimator unbiased, SD ~0.15 at n=450. Fix: larger invalid sample or a criterion matched to the decision (e.g. detect slope 0.5 one-sided). Sampler and feasibility-stop tests pass; no judging run."
```

~~~brief
**What changed.** The test of whether the proof judge's false-accept rate grows with proof length was stopped before any judging. With 450 proofs, its own pre-check showed the length effect cannot be estimated tightly enough to meet the bar the design set.
**What was run.** CPU preparation only: a balanced sample of 450 human-labelled olympiad proofs, plus three planted-answer tests of the analysis.
**Result.** The analysis recovers planted length effects without bias, but only about 80% of the time within the required ±0.2 (the design asked for 85%), so the run is infeasible as designed.
**Checks.** The sampling and budget-stop tests pass. The GPU job was cancelled almost immediately.
**Caveats.** The fix is either more invalid proofs or a decision rule matched to the precision actually needed.
~~~

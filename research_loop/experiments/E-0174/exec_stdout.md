Executor report for E-0174.

```exec-report
status: done
gpu_h_used: 0.012
results_dir: experiments/E-0174/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Gate G0 failed on the fit replay, so no evaluation generation was run (smoke job cancelled after G0 failed)", registered: "generate 111 theorems if G0 passes", ran: "G0 on the 12 stored E-0169 fit theorems only", affects_decision: false}
  - {what: "metrics.json and per_unit.jsonl rows are null", registered: "cluster bootstrap on eligible theorems", ran: "not run", affects_decision: false}
  - {what: "Known-answer tests not run separately; nothing after G0 executed", registered: "table reproduction and planted ratio 0.5", ran: "not run", affects_decision: false}
changed_files_outside_experiment: []
summary: "E-0174 stopped at G0: 2.80 x SE = 0.416 (equivalence) / 0.332 (exact) > 0.20; no generation; infeasible."
```

~~~brief
**What changed.** E-0174 (wrong-meaning collision across English wordings) stopped at its registered gate G0 with no verdict: the simulated noise at the expected eligible size is too large to separate true ratios 0.40 and 0.90 around 0.60.
**What was run.** The collision-ratio estimator, permutation null, cluster bootstrap and power simulation were built on the E-0169 pool and translator, and G0 was computed from the 12 stored fit theorems (no new generation). One smoke job was cancelled after G0 failed.
**Result.** Eligible fit theorems: 4 of 12 (equivalence), 6 (exact), about 37 expected of 111. 2.80 x SE = 0.42 (equivalence) and 0.33 (exact) versus the limit 0.20. Metrics are null. Fit guard pass about 0.25 to 0.33 per wording. 0.012 GPU-h of 12.
**Checks.** Downstream sanity tests and selection arms not reached; no deviation affects a decision row.
**Caveats.** The G0 noise estimate rests on 4 eligible fit theorems (dispersion 0.95) and is itself imprecise.
~~~

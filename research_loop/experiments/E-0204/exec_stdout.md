```exec-report
status: blocked
gpu_h_used: 0.15
results_dir: experiments/E-0204/results
sanity_test_passed: false
smoke_passed: false
infeasible: false
deviations: []
changed_files_outside_experiment: []
summary: "Cancelled by the PI as a duplicate of E-0206 (same question; E-0206 reuses the E-0171 split and teacher traces). No registered job run."
```

~~~brief
**What changed.** Nothing new is known: E-0204 was cancelled by the PI as a duplicate of E-0206 (same question, and E-0206 reuses the E-0171 split and teacher traces).
**What was run.** No registered experiment job. Only preparation and smoke work happened before the cancellation: manifest (120 train, 150 test structures), training and analysis code, the three fixtures (all pass on a stand-in log), a scoring smoke on synthetic records (planted +0.10 gap recovered), and two 4-minute generation smoke jobs (about 0.15 GPU-h); their raw outputs were deleted.
**Result.** None.
**Checks.** Not applicable.
**Caveats.** The code in experiments/E-0204/code (DPO training with a two-pass exact gradient, strict veto fixtures, analysis) can be reused for E-0206.
~~~

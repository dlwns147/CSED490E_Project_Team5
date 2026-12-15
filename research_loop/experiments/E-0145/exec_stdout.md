E-0145 (FINUP-5) is infeasible at gate G8, found on CPU before any GPU job (0.0 GPU-h). Details: `experiments/E-0145/exec_report.md`, `results/is_power.json`, `results/is_gates.json`.

K2 (planted tilt 0.95 recovered exactly) passes. G8, the power of the full decision rule, fails at 256 traces and again at 512 traces: P(win-class | true shift 0.95) is 0.31 (256) and 0.33 (512) against the required 0.8. The cause is structural: the win class needs a point estimate of at least 0.95, so with the truth at 0.95 the win probability is capped near one half. Other G8 parts pass (kill-class power 0.93 / 0.99 against 0.7; false-win at shift 0.36 about 0.001 against 0.05).

Fix: make the win rule and the power requirement consistent, for example win = one-sided 80% lower bound of the shift at least 0.5 (simulated power about 0.98 at 0.95; false-win at 0.36 must be rechecked), or evaluate power at 0.95 plus 1.28 standard errors. Nothing else was run.

```exec-report
status: failed
gpu_h_used: 0.0
results_dir: experiments/E-0145/results
sanity_test_passed: false
infeasible: true
deviations: ["G8 failed at 256 and 512 traces (P(win|delta 0.95) 0.31 / 0.33 vs 0.8): win class needs point estimate >= 0.95, capping power near 0.5; run stopped per the prereg rule", "no GPU work, fin_is.py / fin_dose.py not written", "metrics.json empty groups and per_unit.jsonl null"]
changed_files_outside_experiment: []
summary: "G8 power gate fails structurally (win class requires delta_hat >= 0.95 so power at delta 0.95 is about 0.4); K2 passes; stopped on CPU, 0 GPU-h."
```

~~~brief
**What changed.** E-0145 (FINUP-5, the KL-dosed redesign) cannot be run as registered: its own power check shows the decision rule can almost never declare a win at the decision size.
**What was run.** CPU only: the planted-tilt known-answer test and the power simulation of the full decision rule on the finish structure of the 64 stored base traces, at 256 and at 512 traces.
**Result.** The planted tilt of 0.95 is recovered exactly. The probability of a win-class verdict when the true shift is exactly 0.95 is 0.31 at 256 traces and 0.33 at 512 traces (required 0.8), because the rule demands an estimate of at least 0.95, which can happen only about half the time even without noise. The noise itself is small: standard error 0.11 to 0.18 logits at 256 traces, kill-class power 0.93 to 0.99, false-win rate at a true shift of 0.36 about 0.001.
**Checks.** No GPU time was used; the evaluator and dosing code were not built because the gate that precedes them failed.
**Caveats.** Simply dropping the point-estimate condition is not enough (it would call a true 0.36 a win in over half of simulations); the fix needs a lower-bound threshold such as 0.5 and a recheck of the false-win rate.
~~~

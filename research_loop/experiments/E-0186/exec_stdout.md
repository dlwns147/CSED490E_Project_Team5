Executor report for E-0186.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0186/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "F3 fixture rejected by the guard (goal equals a premise) and replaced by the nearest expressible fixture before any arm data was read", registered: "swap logged", ran: "F3 with goal |M|+|E| >= |E|+|E|", affects_decision: false}
  - {what: "metrics log2_rate_ratio_lower95_lowpA, log2_rate_ratio_upper95_lowpA, room_above_gen_5s_theorems, optimistic_gain_bound_theorems and log2_rate_ratio_slope_vs_log2_pA are single derived numbers (one bootstrap bound or a theorem-level mean over 5 subsets), so they have fewer per-unit rows than the Size of 20 seeds; the 160 candidate-level log2 ratios are in per_unit.jsonl", registered: "one value per derived quantity", ran: "same", affects_decision: false}
  - {what: "Seeds raised from 20 to 60 by the registered pilot rule (planning MDE above 0.7)", registered: "pilot rule", ran: "60 seeds", affects_decision: false}
  - {what: "Exact-solver recovery at the three budgets uses the single stage-A 60 s run time to first witness, not separate capped runs", registered: "solver run once per candidate", ran: "one run", affects_decision: false}
changed_files_outside_experiment: []
summary: "Room above generator at 5 s = 1.08 < 3 (kill row met); low-p_A log2 ratio 1.18 [0.44, 2.04] straddles 1; slope 0.28; bound 10.2."
```

~~~brief
**What changed.** E-0186 (CPU only) shows that on the E-0177 panel the existing generator, given 5 CPU seconds per candidate, already captures almost all of the possible faithful-selection gain, so a better witness source has under 3 theorems of room; the registered room kill row is met and C-0327 is killed in its scope.
**What was run.** All 160 exact-refutable candidates (of 280, identical verdicts to E-0184) with 60 seeds per randomized arm under one end-to-end CPU timer and a 5 s cap: the reseeded generator versus the premise-first constructor, plus the exact solver once; then a theorem-level mapping with a repaired optimistic bound (faithful ties).
**Result.** Optimistic bound 10.2 of 111 theorems; generator at 5 s gains 9.1, leaving 1.08. Low-p_A mean log2 rate ratio (premise-first over generator) 1.18 [0.44, 2.04] over 48 candidates in 15 clusters (neither ratio row met); slope 0.28 [0.01, 0.55], not the predicted -1. Recovery at 0.5 s on low-p_A units: generator 0.69, premise-first 0.76.
**Checks.** All hard gates passed (independent evaluator 0 disagreements in 560,000 evaluations; fixtures; fit references); one fixture swap logged; one witness against a faithful-graded class hand-read and regraded.
**Caveats.** The ratio rows are imprecise (interval straddles 1); 12 candidates unresolved at 60 s; results are for this template-built panel and the 3x3 universe only.
~~~

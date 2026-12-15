Executor report for E-0189 (fix round 1; re-hand-off after the template pause, nothing rerun; results and exec_report copied back from attempts/attempt-1).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0189/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "No qualified independent human reviewer: pass 1 is Claude (the executor), pass 2 is a fresh blinded LLM session; neither is claimed as qualified or independent of the run beyond blinding", registered: "qualified reviewer independent of the edit", ran: "two LLM adjudications; four eligibility rules (a)-(d) reported; no rule moves the upper bound past 88 (max 58)", affects_decision: false}
  - {what: "Single-deletion check is character-level (edited text = original minus one contiguous span); 129 of 129 pass", registered: "verify the single deletion", ran: "character-level test", affects_decision: false}
  - {what: "Pass-1 statement review covered only the 15 proof-eligible pairs; pass 2 reviewed all 32", registered: "statement review of the shared header", ran: "as stated", affects_decision: false}
  - {what: "Lean header compile check on the 15 pass-1 proof-eligible headers only", registered: "Lean check of headers", ran: "15 of 15 compile", affects_decision: false}
changed_files_outside_experiment: []
summary: "Pass 1: 12 of 32 eligible, one-sided 95% upper confidence bound 58 families vs target 88 (lower 29); pass 2: 9 (47); both: 9 (47); either: 12 (58); kappa 0.73; no rule crosses 88."
```

~~~brief
**What changed.** E-0189 was re-adjudicated: a second blinded LLM pass agrees with the first (item kappa 0.73, pair-eligibility kappa 0.79) and no eligibility rule moves the one-sided 95% upper confidence bound past 88 families.
**What was run.** Recovered and hash-verified the sealed item keys, rewrote the finalizer to compute from blind labels through the keys, added a fresh-session independent LLM pass on the same frozen 32 pairs (prompt and outputs stored), and corrected the bound wording.
**Result.** Eligible of 32 / one-sided lower / upper bound (frame 113): pass 1 12 / 29 / 58; pass 2 9 / 20 / 47; both agree 9 / 20 / 47; either 12 / 29 / 58; target 88.
**Checks.** All 128 blinded items hash-match the frozen texts; smoke passed; 0 GPU-h.
**Caveats.** No qualified human reviewer exists; both passes are LLM adjudications (pass 1 not independent of the run); pairs remain recognizable from the shared problem text.
~~~

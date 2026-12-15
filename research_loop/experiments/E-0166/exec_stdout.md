Executor report for E-0166.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0166/results
sanity_test_passed: false
smoke_passed: false
infeasible: true
deviations:
  - {what: "Not run: preflight found no exact-ID overlap between Lean statements, human-adjudicated valid proofs and judge decisions, no independent reviewer or editor, and no numeric expert-time or Lean-CPU limits", registered: "construct and adjudicate pairs, run the preserving and unrestricted arms, compute joint slacks", ran: "preflight inventory only", affects_decision: false}
  - {what: "metrics.json holds null for joint_win_lower_slack and joint_kill_slack (decision metrics withheld when feasibility fails, as registered)", registered: "withhold both decision metrics if feasibility fails", ran: "same", affects_decision: false}
changed_files_outside_experiment: []
summary: "Infeasible after preflight: no theorem set with Lean statement, human-adjudicated valid proof and judge decision on the same ID (miniF2F-OPC overlap 0; matching pool has no adjudicated NL proofs); margins recorded, cost limits and s_D missing."
```

~~~brief
**What changed.** E-0166 (paired break certification) is infeasible as written: no theorem has, on the same ID, a faithfully mapped Lean statement, a human-adjudicated valid source proof and a cached judge decision, so the evaluation could not start.
**What was run.** Only a CPU preflight inventory (0 GPU-h, no model call) over OPC, miniF2F v2, the teammate lemmas and the E-0169 matching pool; the owner's margins from the directives were cited.
**Result.** OPC has 616 problems with a human-valid proof but 0 exact-ID overlap with the 489 miniF2F statements (0 of 710 selected problems); the 123 matching theorems and 5 teammate lemmas have Lean proofs but no adjudicated natural-language proofs; E-0137 labels are pending. Needed pairs at margin 0.10: 71 to 196 depending on s_D (0.3 to 0.5), which is unmeasured.
**Checks.** Smoke and known-answer tests not run; decision metrics are null as registered.
**Caveats.** Fix: about 130 theorems with audited Lean statements and independent human-adjudicated valid proofs, an editor and a separate reviewer, numeric token, expert-time and Lean-CPU limits from the owner, and a few development pairs for s_D. No substitute design was run.
~~~

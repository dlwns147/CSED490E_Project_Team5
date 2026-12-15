Executor report for E-0177 (audit fix round 1).

```exec-report
status: done
gpu_h_used: 3.223
results_dir: experiments/E-0177/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "Fit-split descriptive numbers come from E-0169's stored 16 original draws (same seeds as draws 0-15), not newly generated 32", registered: "12 fit theorems reported descriptively", ran: "stored draws", affects_decision: false}
  - {what: "Equivalence grading without Lean uses finite-model equivalence (method finite-model) per the no-Lean registration", registered: "no Lean", ran: "finite-model equivalence", affects_decision: false}
  - {what: "metrics.json: Y_ci_low_keys_merged and V32 use the merged treatment, the as-is rows use exact keys", registered: "as named in predictions", ran: "same", affects_decision: false}
changed_files_outside_experiment: []
summary: "After audit fix 1 (answer-time reference-free classes, full signatures): same status. Stage 1 (3,552 draws) ran, G0 passed (29 clusters); Y 0.40 [0.28,0.55] exact / 0.34 [0.23,0.47] equivalence, V32-V8 +0.02/+0.04 (CI includes 0); no registered row met; imprecise."
```

~~~brief
**What changed.** The E-0177 vote analysis was corrected after the audit (no new generation): merged classes now use the full finite-model signature and are formed without the reference; no registered row changed status.
**What was run.** The stored 3,552 draws were re-analysed with answer-time classes (full signature pair under a consistent renaming), the winning class graded against the reference only afterwards, a merge audit (21 multi-key classes, none mixing faithful and unfaithful; the eight largest read by hand), and a regenerated figure with labelled cohorts.
**Result.** Before to after: Y answer-time 0.338 [0.225, 0.473] to 0.354 [0.243, 0.484]; exact-key Y unchanged 0.404 [0.275, 0.550]; V(32) lower end 0.414 to 0.396 (kill needs above 0.7); paired V(32)-V(8) answer-time 0.037 [-0.024, 0.099] (lower end -0.019 to -0.024).
**Checks.** Known-answer tests rerun and pass; precheck run. Deviations as before, none decision-affecting.
**Caveats.** Equivalence is finite-model evidence only (no Lean, as registered); the merge audit read the eight largest of 21 merged classes by hand.
~~~

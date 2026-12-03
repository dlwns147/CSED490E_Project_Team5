Read-only re-audit completed. No experiments, graders, models, or new labeling were run. The round-1 blockers are resolved for the corrected, narrowed claims below; I found no new blocking problem. Stored annotation counts were checked, not independently relabeled.

```verdict E-0005
pass: true
blocking: []
nonblocking:
  - "Full raw not readable; the reported cross-tab reconciles internally: 27 flips = 23 PHP-right + 4 PHP-wrong, and 56 recorded repairs = 23 artifact + 33 remaining."
  - "poc/or_regrade_reconcile.py silently intersects populations and lacks duplicate and base_correct-consistency assertions."
  - "poc/or_regrade.py retains stale upper-bound terminology; the correction supersedes it, and remaining repairs are not independently validated corrected PHP successes."
prereg_deviations:
  - "No pre-run registration; post-hoc grading corrections, imputation, and arithmetic reconciliation."
licensed_claim: "The reported reconciliation resolves the arithmetic discrepancy, but corrected PHP final-answer accuracy and corrected-hint performance remain unidentified."
```

```verdict E-0010
pass: true
blocking: []
nonblocking:
  - "The corrected 1/11 statement-and-checker-valid family count excludes BMO appropriately; stored solved_valid statuses still denote checker acceptance."
  - "The eight-worker limit is solver wall time, excluding model construction, rather than aggregate CPU time."
  - "Unsupported representations and particular encoding timeouts do not establish limits of constraint compilation generally."
prereg_deviations:
  - "BMO encoding changed after checker feedback."
  - "Six families were unsupported rather than the five anticipated."
  - "Solver elapsed-time limits replaced the registered CPU-time wording."
  - "Post-hoc correction removes BMO from the dual-validity success count."
licensed_claim: "The implemented pipeline achieved the recorded statement-and-checker-valid result on one of eleven families and failed the six-family continuation gate."
```

```verdict E-0012
pass: true
blocking: []
nonblocking:
  - "predict_zero_count_refit now simulates training counts and refits each model; reported intervals contain both observed counts, supporting H1 failure."
  - "poc/theory_fit.py:73-81 inaccurately describes shared-p_i all-n simulation: the implementation draws an independent aggregate count from refitted parameters, so it is a marginal predictive construction rather than a joint simulation of overlapping training and evaluation seeds."
  - "BOOT=refit is required; the default still uses fixed-parameter intervals."
  - "Raw not readable; optimizer convergence is unchecked, duplicate/incomplete-panel handling remains weak, the size parser differs from registration, and k* remains unreported."
prereg_deviations:
  - "Post-hoc replacement of fixed-parameter intervals with 400-replicate refit intervals."
  - "Expanded/truncated sentence parser replaces last-find-sentence extraction."
  - "H1 requires ZIBB coverage on both datasets; registered optimal-budget reporting remains absent."
licensed_claim: "Under the reported refit-based predictive intervals, neither family distinguishes ZIBB from BB by the H1 rule, without establishing absence or presence of a zero-success atom."
```

```verdict E-0019
pass: true
blocking: []
nonblocking:
  - "vec() now excludes execution-status entries, resolving the registered invalid-vector violation; missing token counts now fail explicitly."
  - "Raw not readable; corrected rates and intervals could not be independently checked against attempt rows."
  - "Prompt remains confounded with seed set and prior seed-4 knowledge, and realized token use differs."
  - "The plurality-gain interval includes zero; the directional result does not establish a disagreement mechanism."
prereg_deviations:
  - "Prelaunch amendment fixed scoring conventions and exploratory status."
  - "Post-hoc rescoring repairs the original error-vector exclusion violation."
licensed_claim: "The corrected report meets the exploratory directional rule on the selected 55 sequences, with higher agreement and a smaller point-estimated plurality gain under REF."
```

```verdict E-0023
pass: true
blocking: []
nonblocking:
  - "Relabeling separates the endpoints consistently; all 40 multi-hole IDs match the frozen sample, with 29 standalone FALSE, 8 context-not-entailed, and 1 context UNKNOWN."
  - "host/PROOF.md:841-843 should identify standalone falsification as a post-hoc alternative endpoint, not a second registered verdict; the contextual result is not falsified."
  - "Some scope judgments are inferred from truncated attempts; numerical root scans are not exact completeness certificates, and claimed blinding remains independently unverified."
  - "Binomial intervals ignore clustering; 'clustered by attempt' and first-false-step repair recommendations exceed the reported obligation counts and do not demonstrate causal dependence or repair effectiveness."
prereg_deviations:
  - "Post-hoc relabeling adds separate standalone-truth, earlier-false-in-scope, and contextual-entailment fields."
  - "Standalone falsification, pooled single/multi comparisons, and dominant-attempt exclusion are supplemental analyses."
licensed_claim: "The revised annotations do not meet the registered contextual falsification threshold, while the separately reported standalone endpoint labels 29 of 40 selected multi-hole obligations false."
```
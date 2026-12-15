E-0194 (grader-artifact audit, thread T23) ran: z3 compared each of the 25 wrong translations that E-0187 proved true with its reference, in both directions. Result: 2 of 25 are equivalent, 13 are separated by a certified witness and 10 are unresolved (9 because the point names differ, 1 solver timeout). Both planted fixtures came out as designed. Neither the win row (at least 5 equivalent) nor the kill row (equivalent plus unresolved at most 4; observed 12) is met. Full report: experiments/E-0194/exec_report.md. Numbers come from results/metrics.json and results/summary.json. The smoke check passed before the full run. Plain precheck lists only the CLI's generic `smoke_passed` line, which this report's block sets to true.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0194/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - what: per_unit.jsonl scaling
    registered: "counts in metrics.json"
    ran: "per-unit value = indicator x N so the unit mean equals the count"
    affects_decision: false
  - what: fixture texts
    registered: "planted split-conjunction restatement and swapped point role"
    ran: "FXE1 / FXS1 written by the executor on theorem G01 (texts in results/units.jsonl)"
    affects_decision: false
changed_files_outside_experiment: []
summary: "z3 equivalence audit of the 25 proved-true wrong translations: 2 equivalent, 13 separated by certified witnesses, 10 unresolved (9 point-name mismatch, 1 timeout); fixtures 2/2; win (>=5) and kill (eq+unres <=4) rows both not met; 366 solver CPU-s, 0 GPU, 0 tokens"
```

~~~brief
**What changed.** E-0194 (an equivalence audit of the 25 wrong geometry translations that E-0187 proved true) found that only 2 are equivalent to their reference statement. 13 are certainly different statements, and 10 could not be decided.
**What was run.** For each case, the z3 solver searched for a configuration of points with three properties in turn: one that satisfies the reference's hypotheses but not the candidate's, one with the reverse, and one that satisfies both but where the two conclusions differ. A case counts as equivalent if no such configuration exists on either of the two solver routes, and as separated if one is found and checked exactly. Two planted test cases (one restatement, one with a swapped point role) checked the pipeline. It used 366 CPU-seconds, no GPU and no model tokens.
**Result.** Equivalent: 2 of 25; the win needed 5 or more. Separated: 13 (7 by the reference-without-candidate query, 5 by the reverse query, 1 by both). Unresolved: 10. Equivalent plus unresolved is 12; the kill needed 4 or fewer. Both planted cases came out right.
**Checks.** The smoke run on one target and both planted cases passed before the full run. The planted restatement came out equivalent and the planted role swap came out separated.
**Caveats.** 9 of the 10 unresolved cases are copies of the prompt's example, which use point names that differ from the reference, so the registered name-for-name mapping cannot compare them. The other one (G37-00cc699b6d) timed out on the conclusion query. The 2 equivalent cases (G04) keep the reference hypotheses but conclude something that holds with no hypotheses at all. The conclusion query cannot tell two different conclusions apart when both are true. One deterministic run.
~~~

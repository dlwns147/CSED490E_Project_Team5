Executor report for E-0175.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0175/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Not run: depends on E-0174's eligible set, which does not exist because E-0174 stopped at G0", registered: "scaffold arm on common eligible theorems", ran: "nothing", affects_decision: false}
  - {what: "metrics.json and per_unit.jsonl rows are null", registered: "D with cluster bootstrap", ran: "not run", affects_decision: false}
changed_files_outside_experiment: []
summary: "E-0175 not run: depends on E-0174 eligible set; E-0174 stopped at G0; infeasible."
```

~~~brief
**What changed.** E-0175 (symbol scaffold versus wording) was not run: it needs E-0174's eligible theorems and draws, and E-0174 stopped at its gate G0 before generating any.
**What was run.** Nothing beyond reading E-0174's gate result; no scaffold variants built; 0 GPU-h.
**Result.** No D estimate; on the fit replay only 4 of 12 theorems have at least 2 wrong guard-passed draws in two wordings.
**Checks.** Not applicable; deviations leave every registered row unchanged.
**Caveats.** A redesigned E-0174 with a larger eligible pool would be needed first, then E-0175's own G0 and variant neutrality audit.
~~~

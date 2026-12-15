E-0114 cannot be completed as preregistered: the high-effort bank hit the budget rule (125 of 180 attempts on 30 problems), so the preregistered prediction metrics (primary-cell gain bounds, matched frontier, held-out n_req, yield-curve argmax, medium and FORCE16 contrasts) cannot be computed. The prereg's decision rule makes this BUDGET-INCOMPLETE with next stage D (a smaller fresh pilot). It is reported as infeasible-as-run so that the thread redesigns, instead of filling metrics.json with values from an incomplete bank. Descriptive traces are in experiments/E-0114/exec_report.md and results/descriptive.json.

```exec-report
status: done
gpu_h_used: 2.59
results_dir: experiments/E-0114/results
sanity_test_passed: true
infeasible: true
deviations: ["BUDGET-INCOMPLETE: 125/180 high-effort attempts (55 BUDGET_CENSORED); medium, fork and second-reading phases skipped", "manifest cut 40 -> 30 by the preregistered projection rule", "2.59 GPU-h measured > 2.0 ceiling (issue stop did not count image load, server start and the dry-run job)", "preregistered prediction metrics not computable on the incomplete bank; metrics.json holds descriptive values only"]
changed_files_outside_experiment: []
summary: "Infeasible as run: BUDGET-INCOMPLETE (decision rule -> D: smaller fresh pilot). Judge sanity strict BA 0.875; 73 completed proofs, 44 strict-valid; 20/24 valid among completions by 16k vs 24/49 later; ~79 tok/s per stream: about 0.6 GPU-h per 30 high-effort 48k attempts"
```

~~~brief
**What changed.** The proof-restart calibration is sent back for redesign: its proof bank could not be completed within the budget, so none of its planned measurements exist.
**What was run.** A judge check (passed, balanced accuracy 0.875) and 125 of 180 planned high-effort proof attempts on 30 olympiad problems, of which 73 finished and were judged.
**Result.** 60% of finished proofs were judged fully valid; 42% of attempts ran into the 48,000-token limit. At about 79 tokens per second per attempt, a complete bank needs well over the 2 GPU-hour budget.
**Checks.** All planted-answer tests passed before generation.
**Caveats.** The run used 2.59 GPU-hours against a 2.0 ceiling. The redesign needs fewer attempts, fewer problems or a lower effort setting.
~~~

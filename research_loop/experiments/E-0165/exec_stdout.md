Executor report for E-0165.

```exec-report
status: done
gpu_h_used: 0.539
results_dir: experiments/E-0165/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "Underpowered stop: calibration s_D = 0, so the registered gate stops the evaluation", registered: "evaluate 80 theorems if the gate passes", ran: "calibration only (12 theorems)", affects_decision: false}
  - {what: "paired_diff_ci_low / paired_diff_ci_high and faithful rates are null (not measured); per_unit.jsonl has null eval rows", registered: "bootstrap over 80 theorems", ran: "not run", affects_decision: false}
  - {what: "Search is the generalised closure of the teammate's rules with a final linear-arithmetic step closed by omega; teammate bubblewrap sandbox / kernel replay not used; same budgets", registered: "copy of the teammate's bounded search and Lean export", ran: "code/fp/prover.py + leanrun.py (regression: reproduces the five frozen tasks)", affects_decision: false}
  - {what: "Implication certificates for the strength order are checked by a Python rule checker, not replayed in Lean; equal-signature statements stay separate classes", registered: "certify component implications / Lean equivalence", ran: "python certificate", affects_decision: false}
  - {what: "Slurm GPU profile gpu24 (RTX 3090) used for all sampling, one profile for the experiment, per PI", registered: "gpu", ran: "gpu24", affects_decision: false}
changed_files_outside_experiment: []
summary: "Pool admitted (103>=92); calibration 12 theorems: 0 faithful guard-passing translations in either arm, s_D = 0 -> underpowered, no verdict, evaluation not run."
```

~~~brief
**What changed.** E-0165 (paraphrase sampling versus original-wording resampling at equal tokens) could not be evaluated: no faithful guard-passing statement appeared in either arm on the 12 calibration theorems, so the power gate stopped it as underpowered, with no verdict.
**What was run.** The same 92-theorem pool as E-0164 (same manifest hash). For each calibration theorem: 32 original-wording draws, 4 Qwen3-4B paraphrases (mechanical preservation audit, 48 of 48 accepted), 10 draws per paraphrase slot, then a token-matched round-robin paraphrase arm, a mixture arm and the first attempt, all through guard, search and Lean.
**Result.** Guard passed on 67 of 864 translation draws (7.8%); 12 distinct statements, 9 false, 3 Lean-proved but unfaithful, 0 faithful. Faithful, Lean-proved selection 0.00 in every arm (paraphrase 30.0 draws and about 46,100 tokens per theorem; original resample 32 draws and about 49,100 tokens). s_D = 0, so evaluation was not run. 0.54 GPU-h of the 4 GPU-h cap, profile gpu24.
**Checks.** Known-answer test passed (planted q_j and f_j reproduce 1 - prod (1 - q_j f_j)^k_j within the simulation interval; round robin stops at the first draw over budget; selection tie rule); smoke passed. Deviations as listed in the report (all with no decision effect, nothing evaluated).
**Caveats.** The stop comes from the model's guard failures, not from wording; paraphrases were near copies of the original; the arXiv:2410.20936 comparison is not applicable here and was not run.
~~~

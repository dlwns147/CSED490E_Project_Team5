Executor report for E-0164.

```exec-report
status: done
gpu_h_used: 0.449
results_dir: experiments/E-0164/results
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
**What changed.** E-0164 (strength-order selector versus proof-filtered plurality) could not be evaluated: Qwen3-4B produced no faithful guard-passing formal statement in any of the 12 calibration theorems, so the registered power gate stopped it as underpowered, with no verdict.
**What was run.** A 92-theorem pool (80 evaluation + 12 calibration) was built and admitted once for both E-0164 and E-0165 (103 of 344 candidates passed guard, finite-model, necessity, bounded search and Lean checks). The 12 calibration theorems got 32 original-wording draws each (384 draws, Qwen3-4B, teammate prompt, 2048 tokens), then guard, class assignment, search, Lean and both selectors.
**Result.** Guard passed on 22 of 384 draws (5.7%); 6 distinct statements, 4 false, 2 Lean-proved but unfaithful, 0 faithful. Faithful-selection rate 0.00 for strength order, proof-filtered plurality, unfiltered plurality and first attempt; about 49,000 tokens per theorem for the 32-draw arms, 1,525 for the first attempt. s_D = 0 and h = 0, so evaluation was not run (prereg: s_D = 0 is underpowered). 0.45 GPU-h of the 3 GPU-h cap, profile gpu24.
**Checks.** Known-answer test passed (planted faithful, stronger-hypothesis and weaker-conclusion variants: order keeps only the faithful one, two incomparable statements both survive, false statement disproved, wrong Lean proof rejected); smoke passed. Deviations: generalised search with final omega step, Python (not Lean) implication certificates, no bubblewrap sandbox; none changes a decision row because nothing was evaluated.
**Caveats.** The stop is driven by the model's guard failure modes (wrong field names, images of non-edge sets, undeclared symbols), not by the selectors; the arXiv:2410.20936 baseline was not reproduced (gap); the model was a bf16 HF build, not the teammate's q4_K_M build.
~~~

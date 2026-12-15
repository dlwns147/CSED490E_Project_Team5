# E-0145 exec report: INFEASIBLE at gate G8 (CPU only, 0.0 GPU-h)

**Summary.** Before any GPU job I ran K2 (planted tilt) and G8 (power of the full decision rule) on CPU (`code/fin_is_power.py`, results in `results/is_power.json`, job log `results/logs_txt/g8.txt`). K2 passes. G8 fails as registered at 256 traces and again at 512 traces, so by the prereg's own rule ("if G8 fails, extend to 512 traces; if it still fails, the run is infeasible") nothing else was run. The reason is structural, not a matter of sample size: the win class requires a point estimate delta_hat >= 0.95, so when the true shift equals 0.95 the win probability cannot exceed about one half however small the noise is.

## Results (simulation: F structure of the 64 base probe traces, 16 problems in 13 families, mean finish rate 0.375; weights tilt x log-normal noise at the stated KL kappa; 1000 replicates per cell; SE = max of trace-level and family-level bootstrap)
| cell | 256 traces | 512 traces | required |
|---|---|---|---|
| P(win-class), true delta 0.95, worst of kappa 0.3 / 0.6 | 0.314 (kappa 0.3: 0.399) | 0.333 (kappa 0.3: 0.418) | >= 0.8 |
| P(kill-class), eta 0.02 (delta 0.23 / 0.32), worst of kappa | 0.926 | 0.988 | >= 0.7 |
| P(win-class), true delta 0.36, worst of kappa | 0.001 | 0.001 | <= 0.05 |
Mean SE of delta_hat: 0.11 (kappa 0.3) and 0.18 (kappa 0.6) at 256 traces; 0.08 / 0.12 at 512. Mean ESS 155 / 109 of 256 (ESS >= 40 holds). Mean delta_hat at true 0.95: 0.92 / 0.87, so the estimator is nearly unbiased. Without the point-estimate condition (only 80% lower bound > 0 and real - shuffled lower bound > 0) the win probability at 0.95 is 0.99-1.00, but the same variant would call a true 0.36 a win in 61-96% of replicates, so removing the condition is not a fix by itself.
K2: reweighting the 64 stored traces by exp(0.95 F) per problem recovers delta_hat = 0.950 (interval degenerate because the transformation is exact), pass.

## What was not run
No GPU work: no new base traces, no K1, K3, K3b (numerics), K4 (stop-bias end-to-end), K5, no adapter reweighting, no dosing. The evaluator `fin_is.py`, the dosing script `fin_dose.py` and the analysis script were not written, because the gate that must precede them failed. `results/is_gates.json` records K2 pass, G8 fail and the rest as not run. `metrics.json` has empty groups and `per_unit.jsonl` has null values.

## Fix (exact)
Change the win rule or the power requirement so that they are consistent: the power requirement must be evaluated at a true shift above the point threshold, or the point threshold must sit below the decision size. For example (to be rechecked with `fin_is_power.py`): win class W = one-sided 80% lower bound of delta >= 0.5 (instead of delta_hat >= 0.95 plus lower bound > 0), real - shuffled lower bound > 0; the simulated noise (SE 0.11-0.18 at 256 traces) then gives power near 0.98 at delta 0.95, and the false-win rate at delta 0.36 must be checked (it is about 5% at kappa 0.6 by a normal approximation). Alternatively require P(win | delta = 0.95 + 1.28 SE) >= 0.8. The kill class and the dose design are unaffected (kill power 0.93 at 256 traces already). Everything else in the design (KL-dosed arms, reweighting identity, K1-K5) is untouched by this issue.

## Deviations
Only the early stop. No files outside the experiment directory were changed; no job other than the CPU gate was submitted (0.0 GPU-h).

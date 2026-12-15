Fix round 1 (logic) for E-0151 (calibration cost of sequential certification). The audit found that the two-look baseline's final look was planned for 80% power on the final look alone, although the evaluated rule certifies at either look. I re-planned it with the full two-look rule on the same independent planning draws (seed 9001, 4,000 runs) and reran all cells. The planned final look did not change (n=173), so every number in the previous report is unchanged.

## Change
experiments/E-0151/code/sim.py, function `planned`: for the two-look procedure (each test at delta/2) power is now the probability of passing at look 1 (n=72) OR at the candidate final n, and the smallest final n >= 72 with that power >= 0.8 is chosen. Result: final n=173, full-rule pilot power 0.893 (final-look-alone power was 0.8875; no smaller n reaches 0.8 under the full rule). The single-test procedure is unchanged (n=124, power 0.823). Smoke (200 runs) then full rerun (10,000 runs per cell) via `rloop job --exp E-0151 --gpus 0`, jobs 20261204-215932_3ec876_e0151fixsmoke and 20261204-215936_5462ea_e0151fixfull, rc 0, 0.0 GPU-h.

## Results (design point, 10,000 runs; results/summary.json, metrics.json, per_unit.jsonl)
Betting mean n 159.8 (certify 0.717) vs two-look 147.7 (certify 0.892): ratio 1.082, paired difference +12.16 problems (SE 0.87), certify difference -0.175. Single planned n: 124.0, certify 0.822. Win rows not met; kill row met. Secondary cells (betting/two-look ratio): loss0 0.609, loss0.025 1.503, saving0.1 1.486, saving0.4 1.220, boundary 1.684. Known answers pass: boundary certification betting 0.0495, fixed 0.0466, two-look 0.0369 (limit 0.057); exact loss test first passes at n=59. Other details and caveats as in the original report (experiments/E-0151/exec_report.md, unchanged apart from this fix; simulated population, one plug-in betting strategy, no model attempts so no finish rates or tokens beyond simulated ones).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0151/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "betting hyper-parameters and reading of 'scaled by 38k'", registered: "unspecified", ran: "plug-in aGRAPA betting, range 38k, variance floor 1e-3", affects_decision: false}
changed_files_outside_experiment: []
summary: "Two-look planner fixed to use the full two-look rule; final n stays 173; betting 159.8 vs two-look 147.7 problems (ratio 1.082), certify 0.717 vs 0.892; unchanged verdict; 0 GPU-h"
```

~~~brief
**What changed.** The audit fix for E-0151 (calibration cost of sequential certification) changed nothing in the numbers: betting still needs 159.8 calibration problems against 147.7 for two-look.
**What was run.** The two-look baseline's final sample size was re-planned for 80% power under the full two-look rule (pass at either look) instead of the final look alone, and the simulation was rerun with 10,000 runs per cell.
**Result.** The final look stays at 173 problems (power 0.893). Ratio 1.082 against the predicted at most 0.85; certification probability 0.717 vs 0.892.
**Checks.** Boundary certification at most 5% for all procedures; exact loss test first passes at 59 problems with zero losses. No new deviations.
**Caveats.** Simulated population, one betting strategy, no real Euler traces.
~~~

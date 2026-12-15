# E-0133 (OWNADJ-3) exec report

E-0133 asks whether the strict judge's precision on its 45 accepted completed own proofs is at most 0.844 (K >= 7 PI-confirmed invalid). The prereg's own planted-operating-characteristics gate (test 2) was run before any labelling and FAILED, so the run is INFEASIBLE by design: no proof was labelled, no K and no adequacy bound exist, and nothing is falsified. Test 1 (join) and the Step-2 coverage check passed.

## Commands (repo `host/rloop`, via `rloop job --exp E-0133 --gpus 0`, srun on cpu partitions, job names `nlp_ownadj_*`)
- `ownadj.py dump --n 1 --out results/one_item` : one-item check; produces blind_items.json (item_id, problem, proof_text) and a key file (chmod 000) with the expected fields.
- `ownadj.py gate` : writes `results/gate.json`.
- `gate_diag.py` : diagnostic only, `results/gate_diag.json`.
Code: `experiments/E-0133/code/ownadj.py` (subcommands gate, dump, flags, score; dump/flags/score are written but not run), `code/gate_diag.py`. Environment: bfcl venv (numpy, scipy). 0 GPU-h. No judge call.

## Results (all from results/gate.json)
Test 1 join: 73 bank rows, 73 judge rows, all unique; repaired parser 45 accepted / 28 rejected (old parser 44). PASS.
Step-2 hypergeometric 90% bound coverage on planted data (N=20,30; m=1,3,6; 2000 reps): 0.92 to 1.00, all >= 0.90. PASS.

Test 2, P(SHORTFALL) (K >= 7 within the 14-item capped procedure), 400 reps per cell, 1 simulation seed:
| cell | observed | required | met |
|---|---|---|---|
| prec 0.79, det 0.9, false-flag 0.0 | 0.703 | >= 0.80 | no |
| prec 0.79, det 0.9, false-flag 0.2 | 0.588 | >= 0.80 | no |
| prec 0.79, det 0.7, false-flag 0.0 | 0.453 | >= 0.40 | yes |
| prec 0.79, det 0.7, false-flag 0.2 | 0.370 | >= 0.40 | no |
| prec 0.93, det 0.9 / 0.7, both false-flag | 0.0275, 0.010, 0.0075, 0.0 | <= 0.08 | yes |
(prec 0.86 cells, not required: 0.085 to 0.265.)
Gate verdict: failed -> INFEASIBLE.

## Assumptions I had to fix (not in prereg)
Undecidable probability for flagged truly-invalid proofs = 0.05; random review order; real accepted-per-problem cluster sizes; beta-binomial ICC 0.1. 

## Diagnostic (gate_diag.json; not used for the verdict)
The failure is not caused by these assumptions. With no clustering, no undecidable outcomes and no review cap, P(SHORTFALL) at prec 0.79, det 0.9, false-flag 0 is 0.757 (< 0.80); with false-flag 0.2 it is 0.743. Analytically, even a perfect labeller facing independent invalid counts, P(Binomial(45, 0.21) >= 7) = 0.862 and with detection 0.9 it is 0.772, so the required 0.80 is unreachable at K >= 7; the prereg's hand value of about 0.95 does not reproduce. Same binomial calculation at K >= 6: 0.877 (det 0.9), 0.666 (det 0.7), and under the null (prec 0.93) 0.062 (det 0.9) and 0.022 (det 0.7), i.e. a threshold of 6 would meet the 0.80/0.40/0.08 targets before clustering and false flags (not simulated through the capped procedure).

## Deviations
None from the prereg procedure: per its rule the gate failure ends the run before labelling. results/metrics.json lists both predicted metrics with empty value lists (not measured). The `/tmp/oa1` one-item path lives on the compute node, so the one-item check was repeated into `results/one_item`.

Fix that would make it feasible: lower the SHORTFALL threshold to K >= 6 (precision <= 0.867) and/or enlarge the sample (add E-0124/E-0125 accepted proofs), then re-simulate the gate including clustering and false flags before labelling.

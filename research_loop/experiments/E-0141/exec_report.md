# E-0141 TURN-STOP exec report (Stage 0 only: P0 gate failed, screening rejection, 0 GPU-h)

Stage 0 replayed turn caps on the stored E-0107 Euler bank (510 attempts, 170 problems, seeds 151-153, E-0129 corrected labels, E-0139 per-request prompt lengths and overlap split). The hazard-priced cap fitted out of fold (10 problem folds) changes utility over the uncapped attempt by -0.177 U [-0.531, 0.000] at kappa = 0.0275, below the +1.0 U P0 bar, so the prereg stops before any generation. This is a screening rejection (a resource decision), not a falsification. The power gate would have passed (S = 3 seeds, MDE 0.50 U), so P0 alone stops the run. 0 GPU-h; no lane, no fresh seeds were used.

## Commands
`rloop job --exp E-0141 --gpus 0 --name nlp_e0141_{one_item,dev,stage0} -- srun ... bfcl-python`: (1) `E-0139/code/acct_replay.py --problems pe112 ...` (the prereg's one-item command; rebuilt prefill equals recorded: 3,493 / 6,867 / 1,689 tokens for the three pe112 attempts); (2) `code/turnstop_replay.py dev --problems pe112` (real cap function + the four known-answer tests); (3) `code/turnstop_replay.py stage0` (full). The dev and stage0 jobs failed once each (known-answer tests 3 and 4 were wrongly built, fixed in the test fixtures, not in the method), then passed; jobs.jsonl lists every run. Folds: sorted problem index mod 10. U = 100 acc - 0.5 (G_ktok + kappa R_ktok), R = all prompt tokens sent (E-0139 prefill), reported with overlap and non-overlap parts.

## Known-answer tests (results/tests.json)
1. cap(infinity) = ONE: 51.18% accuracy, 10.298 generated ktok, 201.08 re-sent ktok (overlap 199.63, non-overlap 1.45): pass.
2. Synthetic 10-request attempt: wrong with no cost at J=0, wrong with R = sum of first 9 prompt lengths at J=9, correct at J=10, unchanged at J=11: pass.
3. Planted hazard step (conditional hazard 0.5 at requests 0-4, costly generation): J* = 5, one crossing: pass. Note: the centered 3-request moving average leaks hazard/3 into request 5, so the planted test needs a cost above that.
4. Transport retry charged (R and G as expected) without advancing J: pass.
5. `/metrics` scrape: not run (Stage 1 only).

## Results (E-0107, fold-held-out, 95% problem-clustered intervals, 10,000 resamples)
| kappa | HAZARD - ONE | CAL - ONE | HAZARD - CAL | accuracy loss of HAZARD (points) |
|---|---|---|---|---|
| 0 | -0.193 [-0.580, 0.000] | -0.389 [-1.168, 0.000] | +0.196 [0.000, 0.588] | 0.196 [0, 0.588] |
| 0.0275 (primary) | -0.177 [-0.531, 0.000] | -0.372 [-1.115, 0.000] | +0.195 [0.000, 0.584] | 0.196 [0, 0.588] |
| 0.0475 | -0.165 [-0.495, 0.000] | -0.359 [-1.076, 0.000] | +0.194 [0.000, 0.581] | 0.196 [0, 0.588] |
| 0.1 | -1.035 [-2.456, -0.064] | -0.954 [-2.322, -0.058] | -0.081 [-0.224, -0.005] | 1.373 [0.196, 2.941] |
At kappa = 0.0275: ONE 51.18% acc, 10.298 gen ktok, 201.08 re-sent ktok, U 43.26; HAZARD 50.98%, 10.293, 199.89 (overlap 198.44, non-overlap 1.45), U 43.09; CAL 50.78%, 10.293, 199.80, U 42.89. Fold caps: hazard J* = 106 requests in 9 folds and 83 in one fold (calibrated 106 / 82): the caps cut almost nothing, 0.6% of re-sent input. The marginal-value curve crosses zero 6 to 13 times per fold (multiple crossings). Longest quartile of attempts holds 70.3% of re-sent input, yet late submissions still pay more than their cost at these prices. Variance: var_between 0 (clipped; raw estimate negative), var_within 15.96; S_chosen = 3; MDE 0.50 U at 3 seeds (0.30 at 8); HAZARD vs CAL MDE 0.55 U at 3 seeds. Bootstrap intervals have a zero endpoint because a problem's cap effect is nonzero only in rare problems.

## Deviations and choices
- Stopped at Stage 0 (P0 fail). No lane script, dry run, seeds or fresh bank.
- metrics.json: the Stage 0 key `dU_k0275_foldheldout` (group STAGE0_HAZARD_minus_ONE) holds the real value -0.177, which meets the registered Stage 0 stop row (a resource decision). The fresh-attempt keys were not measured; the precheck requires them, so they hold no-information sentinels (point and lo95 = -1000, hi95 and accuracy_loss_points = +1000, accuracy_loss_lo95 = -1000) that satisfy no win and no kill row; `stage1_executed` = 0.
- Definitions chosen by me: fold assignment, centered 3-request moving average, hazard counts correct submissions at request j over attempts reaching j, calibrated cap ties to smallest J, submission request = last request starting before the final submission event, unsubmitted attempts keep their (wrong) label and are only truncated in cost, variance components by one-way ANOVA clipped at 0. Bootstrap does not refit caps.
Files: results/stage0.json, tests.json, folds.json, attempts.jsonl, metrics.json, turnstop_one_item.json, jobs.jsonl, logs_txt/.

## Fix round (per_unit.jsonl)
`results/per_unit.jsonl` is now written by `turnstop_replay.py stage0` (job nlp_e0141_stage0, rerun under the same name; 3,060 rows): per held-out problem (170 units) the rows `dU_k0275_foldheldout` for STAGE0_HAZARD_minus_ONE, STAGE0_CAL_minus_ONE and STAGE0_HAZARD_minus_CAL, and per arm (ONE, HAZARD, CAL) correct, gen_ktok, R_ktok, overlap_ktok, nonoverlap_ktok. The mean of the 170 HAZARD_minus_ONE rows is -0.176902, equal to the Stage 0 decision quantity in metrics.json. The six fresh-attempt keys (dU_k0275_point / lo95 / hi95, accuracy_loss_points / lo95 for HAZARD_minus_ONE, dU_k0275_lo95 for HAZARD_minus_CAL) were not measured: they have no per-unit rows, and metrics.json holds only the no-information sentinels (needed because the precheck also demands the keys). Consequence: `precheck` still lists exactly these six keys as lacking per-unit values; it cannot pass unless it accepts unmeasured fresh keys (or the engine drops them for a Stage 0 stop).

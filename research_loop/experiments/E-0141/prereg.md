# Preregistration — TURN-STOP: hazard-priced turn cap vs. uncapped attempt and calibrated turn cap on Euler

- Type: poc (two stages; Stage 1 runs only if Stage 0 passes P0 and the power gate)
- Target claims: C-0246 (also gives workload telemetry relevant to C-0161)
- Part / setting: Part A, standard no-check setting. Labels are used offline only. This is a cap-calibration pilot; it does not by itself support a method claim.
- Code change: small. (1) New `code/turnstop_replay.py` reusing the per-request rows and cost columns of `E-0139/code/acct_replay.py` and the loaders and problem-clustered bootstrap of `E-0136/code/rg1_replay.py`. (2) A copy of `E-0107/code/e0107_lane.sh` with new seeds, its own output directory, and a prefix-cache counter scrape from `/metrics` before and after the run phase. (3) A copy of `E-0107/code/e0107_bank.py` with only the output path changed.
- Depends on: none
- Inputs:
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/` (`bank_attempts.jsonl` 510 rows, `bank_http.jsonl`, `bank_events.jsonl`, `detok.jsonl`)
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0129/results/attempts_final.jsonl` (corrected labels for E-0107)
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0139/results/requests.jsonl` (per-request rows with `key, stry, j, prompt_len, prefill_usage, nonovl, ovl, is_reminder_request`)
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0139/code/acct_replay.py`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0136/code/rg1_replay.py`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0132/results/rows.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/code/e0107_bank.py` and `e0107_lane.sh`
  - `~/SJ/POSTECH/nlp/poc/start_server.sh`, `tir_submit.py`, `e0103_core.py`, `llm.py`
  - The model at `/SSD/huggingface/openai/gpt-oss-120b` on gpu-server
- Start from: `E-0139/code/acct_replay.py --full`, which rebuilds each attempt's requests with prompt lengths. **Replay contract:** E-0139 indices are zero-based within each `(key, stry)` chain and carry no per-request generated tokens or submission flag. `turnstop_replay.py` adds generated tokens per request from `bank_http.jsonl` usage rows and the submission request from `bank_events.jsonl`. J is the number of completed logical generation requests, so J=0 keeps none and request index j (zero-based) is kept iff j < J. Transport retries are charged but do not consume the cap. If an attempt has not submitted within its first J requests it is marked wrong.
- One-item command: `~/venvs/bfcl/bin/python ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0139/code/acct_replay.py --problems pe112 --bank ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results --labels ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0129/results/attempts_final.jsonl --conf ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0132/results/rows.jsonl --out /tmp/turnstop_one_item.json`. This checks that the loaders reproduce the per-request rows for one problem. The executor then runs the new `turnstop_replay.py dev --problems pe112` with the same absolute paths, which exercises the real cap function.
- Expected fields: per attempt `key, J, submit_j, correct, gen_ktok, R_ktok, R_by_j[]`; per fold and κ `J_hazard, J_cal, marginal_value_by_j[], n_crossings`; Stage 0 summary `dU_foldheldout, var_between, var_within, sD_by_S, S_chosen, mde`; Stage 1 summary `acc, gen_ktok, R_ktok, U` per arm plus `prefix_cache_hits, prefix_cache_queries` (telemetry).
- Question (one sentence): Does a turn cap J* set by a frozen hazard-cost model raise utility over an uncapped single attempt by at least 1.0 unit at the uniform-price endpoint κ = 0.0275, and is it noninferior (margin 0.3 units) to an empirically optimized fixed turn cap?
- Size:
  - **Decision informed:** whether the cap is worth confirming (cap calibration passes), stopped (below +1.0 U in Stage 0, or upper bound below +0.5 U on fresh attempts), or unresolved. The smallest effect that changes it is +1.0 U over ONE and a 0.3 U noninferiority margin against the calibrated cap. Cap calibration is not a method claim; a method claim needs a prediction tuning cannot reproduce (see Decision rule).
  - **Independent units:** the 170 Euler problems. Caps are fitted in 10 fixed problem folds, and each problem is scored with a cap fitted on the other folds.
  - **Noise model:** per-problem paired difference D_is = μ_i + ε_is. With S seeds, s_D(S)² = var_between + var_within/S, both estimated on E-0107 (3 seeds per problem) by one-way variance components. MDE = 2.80·s_D/√170 = 0.215·s_D, so a 1.0 U threshold needs s_D ≤ 4.66 U.
  - **Prior noise evidence:** the one measured paired noise is 7.78 accuracy points for restart policies sharing attempts (C-0189); the earlier planning s_D was three times too small (C-0208), so s_D is estimated, not assumed.
  - **Seed rule, fixed before generation:** S is the smallest value in {3, …, 8} with 2.80·s_D(S)/√170 ≤ 1.0 U for the HAZARD-versus-ONE contrast. If none exists, Stage 1 is not run and the result is "imprecise: underpowered at budget", not falsified.
  - **Noninferiority sizing:** if the MDE of HAZARD minus CAL at the chosen S exceeds 0.3 U, that contrast is descriptive and reported as imprecise.
  - **Scope:** the result generalizes across new attempts on the 170 Euler problems, not to unseen problems.

## Machine-readable predictions
The executor writes these metrics into `results/metrics.json` under the group names shown. Contrasts are cap minus ONE (or minus CAL-TURNCAP), in utility units unless stated.

```predictions
- claim: C-0246
  role: kill
  metric: dU_k0275_foldheldout
  group: STAGE0_HAZARD_minus_ONE
  direction: below
  threshold: 1.0
  why: "Stage 0 stop rule: if the problem-fold-held-out gain of the hazard cap over the uncapped attempt at kappa 0.0275 on E-0107 is below +1.0 utility unit, the idea is stopped before any generation (a resource decision; claim status unchanged)."
- claim: C-0246
  role: win
  metric: dU_k0275_point
  group: HAZARD_minus_ONE
  direction: above
  threshold: 1.0
  why: "On fresh attempts the hazard cap beats the uncapped single attempt by at least 1.0 utility unit at the frozen uniform price kappa = 0.0275."
- claim: C-0246
  role: win
  metric: dU_k0275_lo95
  group: HAZARD_minus_ONE
  direction: above
  threshold: 0.0
  why: "The problem-clustered 95% lower bound of that gain must exceed zero."
- claim: C-0246
  role: win
  metric: accuracy_loss_points
  group: HAZARD_minus_ONE
  direction: below
  threshold: 1.0
  why: "The utility gain must not be bought with more than 1 point of accuracy."
- claim: C-0246
  role: win
  metric: dU_k0275_lo95
  group: HAZARD_minus_CAL
  direction: above
  threshold: -0.3
  why: "Noninferiority to the calibrated fixed turn cap: lower 95% bound above -0.3 units. Passing shows useful cap calibration, not a distinct mechanism."
- claim: C-0246
  role: kill
  metric: dU_k0275_hi95
  group: HAZARD_minus_ONE
  direction: below
  threshold: 0.5
  why: "If even the upper 95% bound of the gain over the uncapped attempt is below +0.5 units, the idea is falsified at the frozen price."
- claim: C-0246
  role: kill
  metric: accuracy_loss_lo95
  group: HAZARD_minus_ONE
  direction: above
  threshold: 1.0
  why: "If the lower 95% bound of the accuracy loss exceeds 1 point, the cap sacrifices accuracy and the idea is dead."
```

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Cap saves utility (C-0246) | Fold-held-out gain ≥ +1.0 U (with zero generated savings and zero accuracy loss this needs about 36% of re-sent input removed); on fresh attempts beats ONE by ≥ +1.0 U with accuracy loss ≤ 1 point | Gain below +1.0 U in Stage 0, or upper bound below +0.5 U on fresh attempts |
| Hazard rule equals empirical tuning | Hazard cap and CAL-TURNCAP within 0.3 U (expected algebraically under single crossing) | Hazard cap more than 0.3 U below CAL-TURNCAP, or several zero-crossings |
| Price artefact | Gain only at κ ≥ 0.05 | Gain at or above +0.5 U at κ = 0.0275 |
| Generated-only accounting (κ = 0) | Gain between −1.0 and +0.3 U; reported, not a win criterion | Gain above +0.3 U |

## Design
- **Identity:** ΔU = −L + 0.5·ΔG + 0.5·κ·ΔR (L accuracy loss in points; ΔG, ΔR savings in ktok). The 36% example assumes ΔG = 0 and L = 0. The cap-utility curve satisfies U(J) − U(J−1) = S_j{100h_c(j) − c_j}.
- **Manipulated variable:** the turn cap. Arms: ONE (uncapped), HAZARD-CAP (J* = argmax over J of the cumulative marginal value, with the first-negative J as a secondary reading), CAL-TURNCAP (fixed turn cap maximizing U on training folds under accuracy loss ≤ 1 point, at the same price and folds).
- **Stage 0 (CPU, E-0107 with E-0129 labels):**
  1. In each of 10 problem folds, estimate on the training folds the survival S_j, the correct-submission hazard h_c(j) (3-request moving average, not forced monotone), mean generated tokens ḡ_j and mean prompt length L̄_j.
  2. Compute the marginal value S_j{100·ĥ_c(j) − c_j}, with c_j = 0.5(ḡ_j + 0.0275·L̄_j)/1000 at the uniform-price endpoint, and record its sign pattern and number of crossings. Freeze J*(0.0275) per fold, ties to the smallest J, before any generation.
  3. Fit CAL-TURNCAP by grid over J on the same training folds.
  4. Report fold-held-out ΔU of both caps against ONE, the share of re-sent input held by the longest quartile of attempts, var_between, var_within, S_chosen and the MDEs. Apply the point gate (P0) and the power gate.
- **Stage 1 (GPU, fresh attempts on the same 170 problems):**
  - Uncapped fresh bank: 170 problems × S new seeds from 161, by unmodified `tir_submit.solve` at E-0107 settings (38k cap, TIR_CTX 65000, TIR_MAXCALLS 200, PAR 48, 1 gpu-server GPU).
  - Each problem is scored with its fold-held-out cap by the replay contract above.
  - Scrape prefix-cache counters before and after the run phase as workload telemetry only.
- **Controlled:** model, solver md5s, prompts and caps (as E-0107), problems, and the E-0139 cost columns. The primary price is the uniform-price endpoint κ = 0.0275, frozen before generation. The sweep κ ∈ {0, 0.0275, 0.0475, 0.1} and E-0139's overlap and non-overlap scenarios are sensitivity only.
- **Strongest simple baselines:** ONE, and CAL-TURNCAP, with the same tuning budget, folds and price.
- **Grader audit (evaluation first):** hand-check every correct-and-truncated attempt and a random 20 of the fresh bank's grader decisions against gold, before reading any contrast.
- **Statistics:** paired, problem-clustered bootstrap with 10,000 resamples. Report accuracy, generated ktok, re-sent ktok, generated-only U and U at each κ.
- **Known-answer tests, before any metric:**
  1. `cap(attempt, ∞)` reproduces ONE exactly: 51.18% accuracy, 10.30 generated ktok and 201.08 prefill ktok (E-0139).
  2. The real cap function, on a synthetic attempt with 10 requests that submits correctly at request 10: scored wrong at J=0 (no cost), wrong at J=9 with R equal to the sum of its first 9 prompt lengths, correct at J=10 (submission exactly at J), and unchanged at J=11.
  3. A planted hazard step (correct submissions only at j ≤ 5) yields J* = 5 at κ > 0 and a single crossing.
  4. A synthetic attempt with a transport retry charges the retry's tokens and does not advance J.
  5. The `/metrics` scrape returns non-empty prefix-cache counters in the dry phase. If not, the counters are recorded as unavailable and the κ sweep is reported alone.

## Metrics
- **Primary:** `dU_k0275_point`, `dU_k0275_lo95`, `dU_k0275_hi95` and `accuracy_loss_points`, for HAZARD_minus_ONE; `dU_k0275_lo95` and `dU_k0275_hi95` for HAZARD_minus_CAL.
- **Secondary:** generated-only U, generated ktok, re-sent ktok, the sign pattern and crossing count of the marginal value, and the κ sweep.

## Decision rule
The only gate before generation is the Stage 0 point threshold (+1.0 U) plus the power gate. Pilot outcomes never change claim status automatically.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 held-out gain < +1.0 U | Not even the held-out replay clears the bar | none; resource decision | A, then thread STOP |
| Power gate fails (no S ≤ 8 reaches MDE ≤ 1.0 U) | Imprecise: underpowered at budget, not falsified | none | A, then STOP |
| All ONE win rows met, no kill row met, HAZARD_minus_CAL lo95 > −0.3 | Useful, noninferior cap calibration at the stated price. Not a method claim. | none (pilot) | P: either MathConstruct transfer of an Euler-fitted hazard shape (the prediction tuning cannot reproduce) or stop |
| ONE win rows met, HAZARD_minus_CAL hi95 < −0.3 | The hazard cap is demonstrably worse than empirical tuning; the calibrated cap is the useful result | none; note on C-0246 | A, then STOP |
| ONE win rows met, HAZARD_minus_CAL interval overlaps −0.3 | Imprecise on noninferiority | none | A |
| A kill row on fresh attempts met | Falsified at the frozen uniform price | propose refuted | A, then STOP |
| None of these | Imprecise | none | A, then STOP |

## Budget
- Stage 0: 0 GPU-h, under 1 CPU-hour.
- Stage 1: about 0.95 GPU-h per seed (E-0107 used 2.87 GPU-h for 3 seeds including dry, detok and replay). S in [3, 8] gives 2.9–7.7 GPU-h, with a hard ceiling of 8 GPU-h.
- Cleanup: the lane script stops the server and its children and removes its caches, as in E-0107.

## Pseudocode
```
reqs = load(E-0139 requests) joined with E-0107 bank_http usage and bank_events submit; lab = load(E-0129)
per attempt: ordered logical requests -> L_j, g_j, submit_j, correct (retries charged, not counted in J)
cap(a, J): if submit_j(a) < J: unchanged else correct=0, G=sum g[:J], R=sum L[:J]
for fold f in 10 problem folds:
  fit S_j, hc_j (3-request moving average, non-monotone), gbar_j, Lbar_j on other folds
  mv_j = S_j*(100*hc_j - 0.5*(gbar_j + 0.0275*Lbar_j)/1000); record sign pattern and crossings
  J_haz[f] = argmax_J cumsum(mv)[:J]   (ties: smallest J)
  J_cal[f] = argmax_J U on training folds s.t. acc loss <= 1 point
known-answer tests 1-4; dU for HAZARD and CAL on held-out folds; variance components -> S, MDE
if dU_foldheldout < 1.0 or no S<=8 reaches MDE<=1.0: stop
Stage1: lane(seeds 161..160+S) with /metrics scrape (telemetry)
evaluate ONE, HAZARD-CAP, CAL-TURNCAP on fresh attempts; grader audit
paired problem-clustered bootstrap (10,000) -> win and kill rows, kappa sweep
```

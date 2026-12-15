# E-0115 exec report — RESTART-k accounting and feasibility screen on the E-0107 Euler bank

E-0115 is a CPU-only replay of the 510 logged gpt-oss-120b Euler attempts from E-0107 (170 problems x seeds 151-153, 38k cap, standard no-check tool loop). It asks what changes if attempt 1 is stopped and restarted at its k-th unsubmitted final message instead of at termination (the 4th message, i.e. RESTART). All sanity tests passed. RESTART-2 is +0.18 U_gen against RESTART, 95% CI [-0.47, +0.92], below the +0.5 advance threshold. RESTART-1 is -5.23 U [-6.84, -3.77].

## Question
On the 510 logged attempts, what does restarting at the second unsubmitted final message (RESTART2) change in accuracy, generated tokens and utility against termination-triggered RESTART, term by term?

## What was run
- `code/e0115_restartk.py`: rebuilds each attempt's final solver try from `bank_http.jsonl` (token ids, usage, finish/stop reason) and `detok.jsonl` text, using `tir_submit.solve`'s rules. A message is a non-length response that does not end in the tool-call token. At the k-th message the stop state is: final-channel text, unsubmitted, generated tokens = the runner's `used` through that response, and prefill = prompt tokens of every successful request issued through it. It is graded with the E-0107 grader (`tir_native.task("euler")`). The policy is `capped_restart(stop_k(a1), full(a2))`. The estimator takes all 6 ordered seed pairs per problem, then the mean over 170 problems, with 20,000 problem-clustered bootstrap resamples (seed 0). `mde.json` is written before any contrast.
- `code/e0115_fixtures.py`: a synthetic bank in the same log format, run through the same `main`.
- `code/e0115_figs.py`: makes the figures.
- Commands, run from the rloop root through `rloop job --exp E-0115 --gpus 0 -- srun ... -q nogpu` on the bfcl venv (geo venv for the figures). Logs are in `results/jobs/` and `results/logs_txt/`:
  - `e0115_restartk.py experiments/E-0107/results experiments/E-0115/results [onecheck]`
  - `e0115_fixtures.py experiments/E-0115/results/fixtures`
  - `e0115_figs.py experiments/E-0115/results`

## Sanity / known-answer tests (all pass)
- One-item check (pe153, 3 seeds): all fields produced (`results/onecheck/`).
- (a) Rebuild: for all 510 attempts, the rebuilt generated tokens equal `out_tokens` and the message count equals `unsubmitted_messages`. At k=4 (124 attempts reach 4 messages), final text, correctness, tokens, prefill and last response match. Per ordered pair, RESTART4 equals RESTART on correct, tokens, prefill and source: 0 mismatches (`analysis.json: sanity_a`). Exactly 0 failed HTTP requests and 0 earlier solver tries exist in the bank, so the retry and earlier-try charging paths were not exercised on real data.
- (b) Fixtures pass: an earlier box followed by an unboxed message, empty final text, and two unsuccessful attempts (`results/fixtures/fixtures.json`).
- (c) Synthetic bank with planted tails and no late corrects: recovered 1.833333 U against the analytic 1.833333 U (within 0.05 U).
- (d) The identity terms sum to the direct contrast: gap 1.4e-16 U at k=2 and 2.7e-15 U at k=1; the maximum gap over the bootstrap is 1.2e-15 U.
- (e) Hazard fixtures pass: label permutation leaves the hazards unchanged, and a late submission lands in the 36-38k bin.
- (f) 30-item adjudication of fallback-sourced RESTART2 answers by Claude: 30/30 agree with the grader (all were wrong: placeholders, refusals or different values). All 30 sampled were `a2_last`; only 1 ordered pair is `a1_last` (`results/adjudication.json`).

## Results (`results/analysis.json`, `results/mde.json`, `results/metrics.json`; 170 problems, 3 seeds, all ordered pairs)
| Policy | Accuracy % | Generated ktok/problem | U_gen | U (input coefficient 0.5) | U (input coefficient 1) |
|---|---|---|---|---|---|
| ONE | 50.98 | 10.30 | 45.83 | -4.44 | -54.71 |
| RESTART (k=4) | 53.92 | 14.17 | 46.83 | -23.86 | -94.55 |
| RESTART3 | 54.51 | 14.58 | 47.22 | -23.25 | -93.71 |
| RESTART2 | 54.51 | 14.98 | 47.02 | -23.67 | -94.35 |
| RESTART1 | 51.27 | 19.34 | 41.60 | -45.78 | -133.17 |

The baseline reproduces the prereg's numbers (53.92%, 14.17k, U 46.83).

| Contrast vs RESTART | Predicted | Observed (95% CI) |
|---|---|---|
| U_gen, RESTART2 (win) | >= +0.5 with lower bound > 0 | +0.18 [-0.47, +0.92] |
| U_gen, RESTART2 (kill) | <= -0.5 | +0.18 (not met) |
| accuracy points, RESTART2 (kill) | < -1.0 | +0.59 [-0.10, +1.37] |
| generated ktok, RESTART2 | — | +0.81 [+0.42, +1.23] |
| U_gen, RESTART1 (C-0181) | <= -2.0 | -5.23 [-6.84, -3.77] |
| U_gen, RESTART3 | — | +0.39 [-0.05, +0.94] |
| U with input coefficient 0.5 / 1, RESTART2 | — | +0.19 [-3.10, +3.20] / +0.20 [-6.21, +6.07] |

- MDE (written first): s_D = 4.59 U, SE = 0.35 U, MDE = 2.80·SE = 0.99 U. The projected fresh-bank MDE assumes the same 170-problem pool and 3 seeds, so it equals 0.99 U. This is above the observed +0.18 U gain.
- Identity at k=2 (point estimates, CIs in `analysis.json`):
  - Never-submitters (N): w_N = 0.245 of pairs, T_N = 1.24 ktok tail saved, δ_N = 0 points. N term = +0.153 U.
  - Late submitters (L): w_L = 0.090, original accuracy 10.9%, restart accuracy 17.4%, the fresh attempt costs K_L = 12.90 ktok, tail saved T_L = 0.54 ktok. L term = +0.031 U, CI [-0.62, +0.76].
  - Total = +0.183 U.
- k=1: the L term is -5.54 U (w_L = 0.61, the fresh attempt costs 9.98 ktok, accuracy 56.8% vs 61.2%).
- Stop states: 171 attempts reach message 2. Of those, 46 later submitted (5 correct), and 1 stop-time final text is correct.
- C-0186 conditional logit of submitted correctness on reminder count: β = -1.43 per reminder, bootstrap 95% CI [-13.9, -0.47] over 1,000 resamples; 12% of resamples have |β| > 10 (separation). Only 20 of 156 problems are informative, and 13 of those have reminder variation. Pooled counts: 71/76, 184/263, 4/25 and 1/21 correct at 0-3 reminders; 0/125 never-submitters correct.
- Hazard: the 2,000-token full-trajectory risk sets are in `analysis.json: hazard_2k`, for example 77/510 submissions in the 0-2k bin and 18/150 in the 14-16k bin.
- GPU-hour reconciliation: E-0107's 14 job rows measured 2.88 GPU-h in total; this run used 0.
- Decision rule outcome: `imprecise_hold`, because the point estimate is below +0.5, the interval spans 0 and the MDE of 0.99 U exceeds the gain. The k=1 contrast is <= -2.0, so C-0181's restart form fails on this bank.

## Audit round 0 repair: pe776 seed-151 grading
- **The discrepancy.** pe776 seed 151 submitted `\boxed{9.627509725002e+33}`. The gold is `9.627509725002e33`, so the answer is the same value written with `e+`. The E-0107 grader marks it wrong, a false negative. The same string is also the attempt's message-1 stop-time final.
- **Fix.** `code/e0115_restartk.py` gained a sensitivity switch, `E0115_GRADEFIX=1`. It regrades any final whose grader result is wrong and that contains a `digit e+ digit` exponent, after rewriting `e+` to `e`. Across all 510 attempt finals and all stop-time finals, this changes exactly one string, the pe776 one (`results/gradefix/analysis.json: grade_fix_changed`).
- **Rerun.** Both variants were rerun from scratch on the Slurm nogpu queue (logs `full_fix0`, `full_fix1`). The registered-grader rerun reproduces every number above exactly. Sanity (a) and the identity (gap 1.4e-16) pass in both.
- **Effect on absolute accuracy (corrected vs registered grader).**
  - RESTART: 54.12% vs 53.92%.
  - ONE: 51.18% vs 50.98%.
  - RESTART2: 54.71% vs 54.51%.
  - RESTART1: 51.37% vs 51.27%.
- **Effect on the message-1 restart comparison.** Under the registered grader, pe776 contributes a spurious +16.7 accuracy points (+15.7 U) to RESTART1 − RESTART. Restarting seed 151 at its first message replaces the grader-wrong answer with another seed's graded-right one. With the corrected grader that problem's accuracy difference is 0 and its utility difference is −1.0.
  - RESTART1 − RESTART becomes −5.33 U [−6.91, −3.88] (was −5.23 [−6.84, −3.77]).
  - Accuracy becomes −2.75 points (was −2.65).
  - The C-0181 outcome (≤ −2.0) is unchanged.
- **Effect on RESTART2.** No pe776 attempt reaches a second message, so RESTART2 and RESTART3 contrasts, the MDE (0.99 U) and the decision (imprecise, hold) are identical under both graders.
- **Which numbers are primary.** `results/metrics.json` and the tables above keep the registered grader. The corrected variant is in `results/gradefix/`.

## Deviations
- Prefill counts only successful requests with usage, the same convention as E-0107's RESTART. No failed requests or earlier tries exist in this bank, so this changes no number.
- The projected fresh-bank MDE uses the same pool size and seed count as the bank, because the prereg names no other size.
- metrics.json gives one value per attempt-1 seed (151/152/153). Their mean equals the all-pairs estimate.
- Added the `E0115_GRADEFIX` sensitivity (audit repair; the registered grader remains primary).
- The C-0186 bootstrap uses 1,000 resamples (each needs an exact conditional-likelihood refit) instead of 20,000.

## Files
`results/analysis.json`, `mde.json`, `metrics.json`, `per_problem_contrasts.csv`, `attempt_traces.jsonl`, `adjudication_sample.jsonl`, `adjudication.json`, `fixtures/`, `onecheck/`, `figures/`, `jobs/`, `logs_txt/`.

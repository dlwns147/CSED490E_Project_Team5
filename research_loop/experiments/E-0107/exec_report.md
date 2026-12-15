# E-0107 execution report — T05 Pilot 2: fresh logged Euler bank (noise model for the C-0146 contrast, submission-hazard clocks, input-token charging)

**Summary.** We ran gpt-oss-120b with the unmodified solver at a 38k-token cap on all 170 Euler problems × 3 fresh seeds (151–153): 510 attempts, fully logged. The 510 attempts score 51.0% accuracy at 10.3k generated tokens each.

**Main contrast.** C-0146 cuts the first attempt at 16k tokens and restarts; RESTART restarts only when the first attempt ends without submitting (both on the same attempt pairs).
- C-0146 is **worse on both axes**: −1.37 accuracy points [−2.55, −0.29] and +0.76k tokens [+0.33, +1.24].
- In utility, ΔU = −1.75 [−3.00, −0.61].
- A 5-fold cross-fitted cutoff always picked 24k and still gives ΔU −0.91 [−1.87, −0.13].

**Noise and power.**
- The K = 3 minimum detectable effect (MDE) is 1.67 points.
- The projected K = 6 MDE interval is [0.73, 1.78] points, which is below 2.0.
- The decision-rule row reached is "ΔU interval entirely below 1.0 → not admitted (park C-0146's accuracy contrast)".

**Submission clock.** The per-call submission model predicts held-out submissions far better than the per-token-exposure model: Δ log-likelihood +140 [+101, +182].

**Unprompted vs reminded submissions** (prompt = the solver's "Your answer was not submitted" reminder after an unsubmitted final message).
- Only 76 of 385 submissions came before any reminder; those 76 are 93.4% correct.
- The 309 submissions made after at least one reminder are 61.2% correct.

**Input tokens.** Prefill tokens (201k per attempt) are about 20× the generated tokens. Charging them flips the sign of both frontier gaps.

**Cost.** 2.87 GPU-h on gpu-server GPU 0 (ceiling 4.5).




## Audit round 3 repair (gold provenance)
| Blocking issue | Repair | Result |
|---|---|---|
| Gold validation was circular (generated attempts matching the key) | `code/e0107_gold_provenance.py` → `results/gold_provenance.json`: each of the 170 answer-key entries (`nlp_data/compute/euler_dev.json`, `euler_test.json`) is compared with an independent public source, the community answer list github.com/lucky-bai/projecteuler-solutions (copy `nlp_data/euler_dl/Solutions.md`); MathArena's Project Euler set was also read but withholds answers, so it is not a source. The adjudication file's gold field now cites this provenance; the generated-attempt check is dropped. Decision impact of unresolved gold is bounded by recomputing the contrast with every disagreement on an unresolved problem set to its best and worst case for C-0146. | 170 / 170 keys equal the independent list (0 conflicts, 0 unresolved), so the bound is degenerate: C-0146(16k) − RESTART ΔU −1.75 [−3.00, −0.61] in all three cases |

## Audit round 2 repairs
| Blocking issue | Repair | Result |
|---|---|---|
| Selected-cutoff bootstrap put copies of one resampled problem into different folds | `code/e0107_cutoff_ci.py`: folds are formed over original problems; every copy of a resampled problem shares one fold; 5-fold selection refit in each of 2,000 resamples | ΔU vs RESTART −0.91, 95% [−3.01, −0.16] (24k chosen in all 5 point-estimate folds) |
| Audit overwrote the second seed and kept no adjudications | `code/e0107_grader_audit.py` keeps `first_seed`, `second_seed`, both attempts' answers and tokens, the 16k replay state and final text, gold and the problem's format text; `results/grader_audit_adjudication.json` records the executor's review of all 30 sampled disagreement pairs: extraction (graded answer = submitted s verbatim), gold (reproduced verbatim by 1–2 of 3 independent attempts in every pair), specification (answer in the format the problem states), replay answer (all 30 first attempts' 16k replays end by length, unsubmitted, at 16,000 tokens) | 0 extraction errors, 0 gold errors, 0 specification errors, 0 replay inconsistencies; 22 pairs RESTART-right (cut discarded a correct late submission), 8 C-0146-right (cut discarded a wrong one) |

## Audit round 1 repairs (fix 2; analysis rerun 2026-12-03, Slurm CPU, `analysis.json`; round-0 analysis kept as `analysis_round0.json`)
| Blocking issue | Repair | Result |
|---|---|---|
| Hazard sensitivity continued after unsubmitted final messages | Registered recode implemented: the first unsubmitted final message is a completion event (outcome 1) that ends the sequence | Sensitivity: 8,508 opportunities, 510 events; Δ(per-call − per-token) +738.7 [+677.4, +811.6]; β(log call index) +0.70 [+0.58, +0.83] |
| Intervals conditioned on fitted procedures; no paired slope interval | Hazard Δ intervals now refit every model with cross-fitting inside each of 200 problem-clustered resamples (duplicates relabelled); the cross-fitted cutoff re-runs the 5-fold selection inside each of 2,000 resamples; the two slopes are bootstrapped on the same resamples | Primary Δ +140.0 [+108.2, +180.0] (refit); cutoff ΔU vs RESTART −0.91 [−2.40, −0.16] (selection refit); slope difference −4.02, paired 95% [−8.39, −0.86] |
| Policy-disagreement audit of extraction, gold and specification | `code/e0107_grader_audit.py` → `results/grader_audit.json`, `grader_audit_sample.jsonl` (30 sampled disagreement pairs). All 510 attempts regraded from the stored final text: 0 mismatches with stored labels. One attempt (pe776 seed 151, 2.9k tokens) is graded wrong only for exponent format (`9.627509725002e+33` vs gold `9.627509725002e33`); it is untouched by any cutoff, so it is identical in both policies and cannot move the contrast. 24 extracted answers are not numbers ("?", "Answer not computed") and are correctly wrong. Gold answers of 3 problems are in scientific notation (pe714, pe776, pe964) and match the problems' stated output format. All 32 ordered disagreement pairs between C-0146 and RESTART arise from first attempts that submit only after 16k tokens: 22 are RESTART-right (the cut removed a correct late submission), 9 C-0146-right (the cut removed a wrong late submission), 1 neither-source | — |

The main contrast is unchanged: C-0146(16k) − RESTART Δacc −1.37 [−2.55, −0.29] points, Δktok +0.76 [+0.33, +1.24], ΔU −1.75 [−3.00, −0.61]; decision row "not admitted".

## What was run
| Step | Where | Command | Result |
|---|---|---|---|
| E-0103 replay fixtures (truncation replay ≡ direct capped run) | Slurm CPU | `rloop job --exp E-0107 -- srun … poc/e0103_fixtures.py results/fixtures_e0103` | KA1 500/500, all pass |
| Analysis fixtures | Slurm CPU | `rloop job … e0107_analyze.py results fixtures` | all pass |
| Lane: dry run (10 attempts, one forced transport failure, schema check) → 510-attempt bank → /detokenize → replay | gpu-server GPU 0, one vLLM server (TP 1, frac 0.92, max-model-len 65536, max-logprobs 5) | `tools/gpu-server_job.sh E-0107 lane_g0 "bash …/e0107_lane.sh 0"` | dry run passed; bank 510/510 in 7,439 s; replay 2,550 rows, 0 errors |
| Analysis | Slurm CPU | `rloop job … e0107_analyze.py results` | `results/analysis.json` |

- **Solver and loggers.** The solver is `tir_submit.solve`, unmodified. Logging uses E-0103's passive loggers (`poc/e0103_core.py`). Solver and logger md5 values are in `bank_config.json`. Concurrency was 48 attempts.
- **Per-call fields.** Call index, tokens per call, tool call vs final message, and reminders are derived from the http log (`req` index, `usage`, `stop_reason`/last token <|call|>) and from submission events.
- **Dry-run schema check** (`dry_schema.json`): 10/10 attempts; no missing request or response fields; the forced ConnectError was logged once and followed by the client's retry; prefill was charged.

## Results (170 problems × 3 seeds; problem-clustered bootstrap, 20,000 resamples)
**Descriptive.**
- Accuracy 51.0%; generated tokens 10.3k per attempt; prefill 201k per attempt.
- 75.5% of attempts submitted. Submitted attempts are 67.5% correct; unsubmitted attempts are 0% correct (125 attempts).
- Finish: 385 submitted, 124 stopped after the 4th unsubmitted message, 1 hit the cap.

**Reach probability** (share of attempts still running unsubmitted at the cutoff τ):

| τ | 8k | 12k | 16k | 24k |
|---|---|---|---|---|
| Reach probability | 0.565 | 0.390 | 0.220 | 0.055 |

The prereg predicted a 16k reach probability in [0.12, 0.30]; observed 0.220.

**Policies at τ = 16k** (all-pairs means over attempt pairs; U = 100·acc − 0.5·ktok, generated tokens only):

| Policy | Accuracy | Generated ktok | Prefill ktok | U |
|---|---|---|---|---|
| ONE (38k) | 0.510 | 10.30 | 201.1 | 45.83 |
| ONE capped at 16k | 0.457 | 9.09 | 132.8 | 41.14 |
| RESTART (termination-triggered) | 0.539 | 14.17 | 282.8 | 46.83 |
| C-0146 (16k cutoff → restart) | 0.525 | 14.93 | 263.2 | 45.08 |
| ASC-2 (two samples always) | 0.511 | 20.60 | 402.2 | 40.78 |

- C-0146 − RESTART: Δacc −1.37 points [−2.55, −0.29]; Δktok +0.76 [+0.33, +1.24]; ΔU −1.75 [−3.00, −0.61].
- **Matched-cost chord ONE→RESTART:** not defined at C-0146's token cost, because C-0146 uses more tokens than RESTART.
- **Input-token charging** (U with c × prefill added to tokens, at c = 0 / 0.5 / 1):
  - C-0146 − RESTART: −1.75 / +3.15 / +8.04;
  - RESTART − ONE: +1.00 / −19.42 / −39.84;
  - both signs flip.

**Noise model** (accuracy points; K = 3, every attempt pair shares an attempt):
- **Identified quantities.** τ² + ζ₁ = 37.7 and ζ₂ − ζ₁ = 68.7; their sum is the variance of a single pair contrast across problems.
- **Measured precision.** SD of the per-problem contrast D̄ = 7.78; MDE at K = 3 = 1.67.
- **K = 6 projection.** Variance bounds [27.2, 42.3]; bootstrap MDE projection interval **[0.73, 1.78]**.

Against the prereg predictions: s_D at K = 6 was predicted in [0.07, 0.14] and the bounds give 0.052–0.065; the MDE was predicted in [1.5, 3.0] and the projection gives [0.73, 1.78]. The noise is smaller than predicted.

U-scale noise: MDE 1.74 at K = 3; projected [0.79, 1.85].

**5-fold cross-fitted cutoff:** 24k chosen in every fold; ΔU vs RESTART −0.91 [−1.87, −0.13].

**Hazard** (opportunities = completed requests of the final solver try; ridge λ = 1; fit on two seeds, scored on the third):

| Recode | Opportunities | Submits | Held-out LL: per-call / per-token / per-call + call index | Δ(per-call − per-token) | β (log call index) |
|---|---|---|---|---|---|
| Primary (first unsubmitted final message = terminal failure) | 8,508 | 76 | −395.4 / −535.4 / −387.8 | +140.0 [+101.0, +182.1] | −0.47 [−0.64, −0.31] |
| Sensitivity (it is an ordinary opportunity) | 10,053 | 385 | −1,521.6 / −2,372.0 / −1,491.6 | +850.4 [+786.0, +914.0] | +0.47 [+0.36, +0.61] |

The prereg predicted that the β interval contains 0. It excludes 0 under both recodes, with opposite signs.

**Submissions and reminders.** The solver appends a reminder after each unsubmitted final message and stops after the 4th.

| Reminders before the submission | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Submitted attempts | 76 | 263 | 25 | 21 |

- Correct: 93.4% with no reminder vs 61.2% after any reminder.
- All 124 stopped unsubmitted attempts used 4 messages.

**C-0145.** Of 125 non-submitting attempts, 71 (56.8%) end below 16k by stop, call limit or error; the prediction was "more than half".

**Within-problem token slope** (conditional logit over problems with a mixed outcome; log-odds of correct per 8k generated tokens):

| Version | Slope | SE | Problems |
|---|---|---|---|
| Full attempt | −0.44 [−1.27, +0.17] | 0.37 | 33 |
| Recoded (first unsubmitted final message = failure, tokens up to that request) | −4.46 [−8.83, −1.61] | 1.99 | 36 |

The difference is −4.02, larger than the 0.20 band.

**Replay.** All 2,550 (attempt, τ) rows are "conditionally replayable", with 0 replay errors.

**Decision.** The K = 6 MDE interval is ≤ 2.0, but the ΔU interval lies entirely below 1.0. The decision-rule row reached is "**not admitted**: park C-0146's accuracy contrast; report the tokens-only frontier from directly observed arms". E-0106 detected no cap-associated change, so the replay arms keep the label "conditional on C-0167".

## Deviations
1. **Noise components.** At K = 3 every attempt pair shares an attempt, so τ² and ζ₁ are not separately identified. The analysis reports the identified sums (τ² + ζ₁, ζ₂ − ζ₁) and bounds 0 ≤ ζ₁ ≤ min(τ² + ζ₁, ζ₂ − ζ₁). The K = 6 MDE is an interval: the bootstrap range of both bounds. A planted-structure fixture recovers the sums within 15% and the true K = 6 variance lies inside the bounds.
2. **ASC-2 definition.** Two attempts are always run; the answer is the first attempt's when both submitted the same answer, else the second attempt's last answer. It is a reference point only.
3. **Input tokens under a cap.** The tokens charged are the prompt tokens of the requests the capped run issues (the first n_requests of the logged attempt).
4. **GPU.** gpu-server GPU 0 was used instead of GPUs 2–5, which other users held.
5. **Lane record.** The job row for the lane shows rc 255 because the local ssh session dropped at 7,904 s. The lane ran to completion in the container; every phase exited 0. The row was corrected to gpus 1 and gpu_h 2.872, taken from the lane's own start/end events (original in `jobs.jsonl.pre_fix`).
6. **Raw files moved.** The large raw logs (bank http, logprobs, events, detok, replay: 389 MB) were moved to `nlp_data/rloop_raw/E-0107/` and symlinked from `results/`, so the experiment folder stays small. Plain-text copies of the lane, phase and server logs are in `results/logs_txt/`, because the engine drops `.log` files from audit bundles.
7. **Clean-up.** The gpu-server copy of the results was removed. The server was stopped and its caches deleted; GPU 0 is back to 3 MiB.

## Files
- Code: `code/e0107_bank.py`, `code/e0107_lane.sh`, `code/e0107_analyze.py`.
- Results (`results/`):
  - `bank_attempts.jsonl` (per attempt: correct, submitted, tokens, prefill, calls, reminders);
  - symlinked raw logs;
  - `replay.jsonl`;
  - `analysis.json`, `metrics.json`;
  - `fixtures_e0107.json`, `fixtures_e0103/`;
  - `dry_schema.json`;
  - `logs_txt/`;
  - `jobs.jsonl`.

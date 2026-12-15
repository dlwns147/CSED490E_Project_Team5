# Preregistration — CONFFLOOR: token-level confidence signals within Euler pairs on the E-0107 bank, with declared floors for missing top-5 entries

- Type: discriminative (pilot tier; CPU only; descriptive on one bank; no automatic claim-status change; any status proposal comes from the audited analysis stage)
- Part: A (answering), standard no-check setting; evaluation of generation-side confidence signals. No method is run and no cost is charged to a policy.
- Target claims: C-0083 (final-message confidence reversed within Euler pairs), C-0084 (lowest-group confidence penalizes longer traces), C-0089 (call count and confidence are separate outcome-linked signals). Also informs C-0053 (confident shortcut mode), C-0207 (late-reminder struggle mode), C-0090 (structural tokens inflate legacy final-message confidence), C-0223 (stored top-5 lists are incomplete) and C-0100 (the Part A frontier).
- Code change: small (one new CPU script reusing the pair construction, bootstrap and planted-effect simulation of E-0123 and the grader wrapper of E-0115).
- Depends on: E-0129 (the lossless regrade of the 510 E-0107 labels; this run needs its corrected per-attempt labels)
- Inputs (the executor confirms each by directory listing first):
  - `host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 attempts: 170 problems × seeds 151–153; fields `key`, `id`, `seed`, `correct`, `pred`, `final`, `finish`, `out_tokens`, `calls`, `unsubmitted_messages`, `submitted`)
  - `host/rloop/experiments/E-0107/results/bank_logprobs.jsonl` (per request: `key`, `stry`, `req`, `retry`, `chosen` sampled-token log-probabilities, `top` candidate lists; a symlink into `nlp_data/rloop_raw/E-0107/`)
  - `host/rloop/experiments/E-0107/results/detok.jsonl` (token text rebuilt from token ids, used to locate the final channel and the structural tokens; a symlink into `nlp_data/rloop_raw/E-0107/`)
  - `host/rloop/experiments/E-0123/code/e0123_modes.py` and `host/rloop/experiments/E-0123/results/rows.jsonl` (pair construction, bootstrap, simulation; the reproduction targets)
  - `host/rloop/experiments/E-0115/code/e0115_restartk.py` (grader wrapper)
  - the per-attempt corrected-label file in E-0129's results directory (fields `key`, `label_lossless`; the executor lists that directory to find the file name, and stops as infeasible if it is absent)
- Start from: `host/rloop/experiments/E-0123/code/e0123_modes.py` (functions `load_rows`, `pairs`, `cmp_rate`, `boot`, `sim_cover`). Change: replace `top5_mean` with a floored version (F1 and F2), add final-channel token extraction, the lowest-group computation, the within-cell correlation and the in-run gates.
- One-item command (from the repository root; `$EXP` is the engine-assigned experiment directory; problem pe153 as in E-0123): `python $EXP/code/conffloor.py host/rloop/experiments/E-0107/results $EXP/results/onecheck onecheck --labels <E-0129 per-attempt label file>`
- Expected fields: per attempt `key`, `id`, `seed`, `label` (E-0129 corrected), `label_recorded`, `calls`, `stage` (reminder count), `out_tokens`, `n_final_tokens`, `lp_final_legacy`, `lp_final_content`, `lp_whole`, `conf_prefix2048_F1`, `conf_prefix2048_F2`, `conf_term_F1`, `conf_term_F2`, `lgc_full_F1`, `n_blocks`, `short_list_tokens` (count of tokens with fewer than 5 stored entries); per pair `pair_id`, `set` (all | landmark | submitted), `lgc_equal`, `n_min`.
- Question (one sentence): On the 510 fully logged E-0107 Euler attempts with corrected labels, do final-message confidence, lowest-group confidence and early or terminal DeepConf confidence (with declared floors for missing entries) pick the right member of a one-right-one-wrong pair at a rate that exceeds a restart trigger's break-even of about 0.64, and are call count and confidence conditionally uncorrelated given problem and correctness?

## Machine-readable predictions
Rates are problem-weighted (mean over pairs within a problem, then over problems with at least one pair; ties count 0.5), with a 10,000-resample problem-clustered bootstrap (seed 0) and Bonferroni adjustment over the 4 primary endpoints (two-sided α = 0.05/4). Metrics for an endpoint whose in-run gate fails are written as null, which gives HOLD for that endpoint.
```predictions
- claim: C-0083
  role: win
  metric: wrong_higher_rate_content_lo_adj
  group: P1_final_message
  direction: above
  threshold: 0.5
  why: "the adjusted lower bound of the rate at which the wrong member has the higher content-only final-message log-probability exceeds 0.5, so the reversal holds beyond structural tokens"
- claim: C-0083
  role: kill
  metric: wrong_higher_rate_content_hi_adj
  group: P1_final_message
  direction: below
  threshold: 0.5
  why: "the adjusted upper bound of that rate is below 0.5 with the gate passed, so there is no content-only reversal"
- claim: C-0084
  role: win
  metric: lgc_shift_lo_adj
  group: P2_lowest_group
  direction: above
  threshold: 0.0
  why: "cutting both members to the same token count lowers the right-member win rate by a positive amount, as the order-statistic model predicts"
- claim: C-0084
  role: kill
  metric: lgc_shift_hi_adj
  group: P2_lowest_group
  direction: below
  threshold: 0.0
  why: "the equal-length cut does not lower the right-member win rate, so length does not drive the lowest-group rate"
- claim: C-0089
  role: win
  metric: abs_rho_within_hi_adj
  group: P3_within_cell
  direction: below
  threshold: 0.30
  why: "the within-cell calls-confidence correlation is inside the equivalence margin, so no shared latent state is needed for the marginal association"
- claim: C-0089
  role: kill
  metric: abs_rho_within_lo_adj
  group: P3_within_cell
  direction: above
  threshold: 0.30
  why: "a within-cell correlation reproducibly outside the margin indicates residual shared structure"
- claim: C-0053
  role: win
  metric: early_right_higher_hi_adj_F1
  group: P4_early_confidence
  direction: below
  threshold: 0.5
  why: "wrong attempts are more confident early (floored statistic, landmark pairs), as the shortcut reading predicts"
- claim: C-0053
  role: kill
  metric: early_right_higher_lo_adj_F1
  group: P4_early_confidence
  direction: above
  threshold: 0.5
  why: "the right member is more confident early, so the shortcut reading has no support from this signal"
- claim: C-0207
  role: win
  metric: term_right_higher_lo_adj_F1
  group: S1_terminal_confidence
  direction: above
  threshold: 0.60
  why: "terminal confidence picks the right member above the 0.60 planning rate under the floored statistic"
- claim: C-0207
  role: kill
  metric: term_right_higher_hi_adj_F1
  group: S1_terminal_confidence
  direction: below
  threshold: 0.60
  why: "terminal confidence stays below the planning rate under the floored statistic"
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0083: content-only final-message confidence is higher for the wrong member | wrong-higher rate w with Bonferroni lower bound above 0.5; legacy w exceeds content-only w by the exact structural shift | w upper bound at or below 0.5 (expected, from the terminal 0.726 right-higher rate; speculation) |
| C-0084: lowest-group confidence is length-penalized by the minimum | mean shift D_full − D_eq in (0, iid-block value], adjusted lower bound above 0 | shift interval wholly at or below 0 |
| C-0089: calls and confidence are conditionally uncorrelated | marginal signs (right: more calls; wrong: more confident) and 90% interval of ρ_w inside ±0.30 | ρ_w interval wholly outside ±0.30, or a marginal sign reversed |
| C-0053 / C-0207 via floored DeepConf | early right-higher rate below 0.5 (shortcut) or terminal right-higher rate at least 0.60 (struggle) | early rate above 0.5 and terminal rate below 0.60 |

## Design
- **Manipulated variable.** The statistic only: the floor for missing top-5 entries (F1, F2), the token set (legacy versus content-only final message; full versus equal-length lowest-group window). No generation.
- **Controlled variables.** The 510 stored attempts, the E-0129 corrected labels (primary; recorded labels reported in parallel), the E-0123 pair construction and the problem-clustered bootstrap.
- **Strongest simple baselines.**
  - Chance (0.5).
  - The reminder rule (fewer reminders is right; 0.846 on 16 differing pairs in E-0123, imprecise).
  - The shorter-attempt rule (about 0.5 on Euler per the project record).
  - A confidence signal must beat these, or add information beyond them in the reminder-matched and length-matched cuts, to matter.
- **Model / data.** The E-0107 bank: gpt-oss-120b, Euler, standard no-check tool loop, 38,000-token cap, 170 problems × 3 seeds.
- **Definitions (frozen before any confidence outcome is read).**
  - Floored top-5 token confidence: the five largest stored candidate values, with missing entries filled with the token's smallest stored value (F1) or −30 nats (F2). The confidence is minus the mean of those five. The six-entry lists (sampled token appended) use the largest five.
  - Early window: the first 2,048 generated tokens, for attempts with at least 2,048 tokens. Terminal window: the last min(2,048, n) tokens. Landmark pairs: both members have at least 2,048 tokens.
  - Final message: the tokens after the final-channel `<|message|>` marker of the last request, located from `detok.jsonl`. Legacy: the mean sampled-token log-probability over the first ≤64 tokens including structural tokens (harmony markers, the `\boxed{` and `}` wrapper). Content-only: the same window with structural tokens removed. Whole-trace: the mean over all generated tokens of the attempt.
  - Lowest-group confidence: the minimum over all sliding 1,024-token windows of the window-mean floored token confidence (F1). Equal-length version: both members cut to their shorter member's token count n_min (pairs with n_min ≥ 1024 and unequal token counts). Block count m = ⌊n/1024⌋ for the order-statistic prediction.
  - Pairs: one-right-one-wrong pairs on corrected labels, for all attempts with a final message (set `all`), landmark pairs, and submitted pairs.
- **Endpoints (primary family of 4, Bonferroni).**
  - P1: wrong-higher rate for content-only final-message log-probability, on set `all` (legacy and whole-trace reported alongside).
  - P2: shift = mean over eligible pairs of (D_full − D_eq).
  - P3: ρ_w, the pooled within-(problem × correctness)-cell Pearson correlation of calls and content-only confidence, on cells with at least 2 attempts and non-constant calls.
  - P4: early right-higher rate on landmark pairs (F1 primary; F2 reported, and the sign and which side of 0.5 the interval falls must agree for a win or kill to count).
- **Secondary.**
  - Terminal right-higher rate (F1, F2).
  - The paired early-minus-terminal difference on landmark pairs.
  - The same rates in pairs with equal reminder counts and in pairs whose token counts are within a factor of 1.5.
  - The legacy-minus-content shift against the exact structural-share decomposition (C-0090).
  - Rates under recorded labels.
- **Pre-run gates (computed from the bank and labels only, before any confidence outcome is read).**
  - G0: counts of eligible pairs and problems per set; P1 needs at least 31 problems.
  - G1: for each rate endpoint, MDE = 2.80 × the bootstrap SD of the rate, from the planted-null simulation on the actual pair structure. It must be ≤ 0.20, the registered detectable effect. The planning value from E-0123 is about 0.18 at 31 problems. This MDE is below the 0.20 effect already seen (terminal 0.726) and above the 0.14 effect that the break-even r > 0.64 requires. A confirmation at that threshold is therefore labelled imprecise by design; the decidable question is exclusion (adjusted upper bound below 0.64).
  - G2: for P2, the iid-block predicted shift (from window counts and corrected labels) must be at least the shift's MDE.
  - G3: for P3, SE(ρ_w) ≤ 0.15, the largest value at which a margin of 0.30 can be established.
  - A failed gate makes that endpoint descriptive only (null metrics, HOLD), never a test.
- **Seeds and items.** A fixed-bank census: 170 problems, 3 seeds per problem. The seeds continue the same sessions, so they are not independent replications, and every result describes this bank only. The decision informed: whether any confidence-triggered or confidence-selected Euler policy deserves a fresh-generation test (about 2 GPU-h), and whether the online DeepConf baseline can use floored confidence. The smallest effect that would change it is a right-higher rate of at least 0.64 for the lower adjusted bound to approach.
- **Known-answer and sanity tests (all must pass before outcomes are read; failure means infeasible).**
  1. With recorded labels and the substitute statistic (variable-length mean), the run reproduces E-0123's landmark early rate 0.419 and terminal rate 0.726 within 0.001.
  2. Floor fixtures: lists of 3, 4, 5 and 6 entries give the hand-computed values for F1 and F2.
  3. Planted pair effect: with confidence N(0,1) + β·correct, β = 0.5, the interval covers the true rate in at least 94% of 200 simulations, and covers 0.5 under β = 0 in at least 94%.
  4. Order-statistic fixture: iid synthetic traces with unequal block counts and no correctness effect give a full-trace lowest-group win rate within 0.02 of m_w/(m_r+m_w), and an equal-length rate of 0.5 ± 0.02.
  5. Planted within-cell correlation of 0.5 is recovered within ±0.1, and a planted 0 gives an interval inside ±0.30.
  6. Final-channel extraction: on 10 randomly drawn attempts, the decoded final-channel text equals the stored `final` string for at least 9.
  7. The log-probability records join to `out_tokens` for all 510 attempts, and one-attempt accuracy under the E-0129 corrected labels is reported next to 50.98% (260 of 510).

## Metrics
- Primary (diagnostic): the four endpoints P1 to P4 with Bonferroni-adjusted intervals and detectable effects; the gate values G0 to G3.
- Secondary: terminal rate, early-minus-terminal difference, reminder-matched and length-matched cuts, legacy-minus-content shift, rates under recorded labels, and the count and top-1 log-probability profile of the 11,031 short top-5 lists.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| A sanity test or G0 fails | infeasible as designed (not falsified) | none | D, redesign |
| P4 F1 and F2 both have adjusted upper bound below 0.64, and terminal below 0.60 | confidence cannot pay for a restart on Euler on this bank (exclusion within its power) | A may propose C-0207 confidence part refuted and C-0053 confidence part unsupported | A, then drop confidence triggers and return to the C-0100 frontier comparison |
| Terminal lower adjusted bound ≥ 0.60 and still ≥ 0.55 in the reminder-matched cut | a terminal-confidence selector may add information beyond reminders | none now; A may propose C-0207 support | P, a fresh logged GPU pilot (about 2 GPU-h) |
| Terminal rate high but not above 0.5 within equal reminders | the signal re-encodes the reminder loop | none | A, park the confidence line |
| P1 upper bound ≤ 0.5 (gate passed) | no content-only reversal (C-0083 falsified on this bank) | A may propose C-0083 refuted | A |
| P1 lower bound > 0.5 and legacy w − content w equals the structural shift | reversal holds beyond structure | A may propose C-0083 supported | A, then a fresh bank before any method use |
| P2 interval wholly above 0 and at most the iid value | length drives lowest-group (C-0084 supported on this bank) | A may propose C-0084 supported | A |
| P3 interval inside ±0.30 and marginal signs as predicted | no shared latent state needed (C-0089 supported on this bank) | A may propose C-0089 supported | A |
| Any endpoint's interval is wide and crosses a decision boundary | imprecise (neither) | none | A, report and stop confidence work on this bank |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1.5 h CPU (one pass over 5.25M tokens, the 10,000-resample bootstraps, the 200-run simulations)

## Pseudocode
```
check inputs exist; stop INFEASIBLE if any missing or E-0129 labels absent
A = load(bank_attempts); LP = load(bank_logprobs); T = load(detok)
labels = E0129.label_lossless; keep recorded labels alongside
run sanity tests 1-7; stop INFEASIBLE if any fails
for a in A:
  tops = concat(LP[a].top over requests in (stry, req, retry) order); chosen = concat(LP[a].chosen)
  conf_F = -mean(top5(tops, floor=F)) per token for F in (F1, F2)
  prefix/terminal windows; lgc_full = min over sliding 1024 windows of mean conf_F1
  final = tokens after final-channel marker of last request; legacy = mean(chosen[final][:64]);
  content = mean(chosen[final minus structural][:64]); whole = mean(chosen)
pairs = one-right-one-wrong by problem on corrected labels (sets all, landmark, submitted)
compute gates G0-G3 from pair structure and the planted-null bootstrap; mark failing endpoints descriptive
P1 = wrong-higher rate (content-only); P2 = mean(D_full - D_eq); P3 = within-cell rho; P4 = early right-higher (F1, F2)
bootstrap 10000 problem-clustered resamples, Bonferroni over 4; add secondary cuts
write metrics.json, analysis.json, rows.jsonl
```

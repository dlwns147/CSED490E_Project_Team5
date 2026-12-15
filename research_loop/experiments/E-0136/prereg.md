# Preregistration — RG1: reminder-gated second attempt versus termination-triggered RESTART on a fresh Euler bank

- Type: poc (pilot tier; first test of C-0237 against its measured rival), with a discriminating payoff test of C-0238 and a contrast for C-0047 on the same attempts
- Target claims: C-0237, C-0238, C-0047
- Part / setting: Part A, standard no-check setting (no checker, no self-test, no model judging; the grader is used offline only)
- Code change: small. A new replay script `rg1_replay.py` combines the policy replay of E-0115 (`e0115_restartk.py`), the lossless comparator of E-0129 (`evalfull_post.py`) and the end-of-attempt confidence of E-0132 (`conffloor.py`, floor F1). The lane is a copy of the E-0107 lane with an explicit phase argument and new seeds.
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 stored attempts with unsubmitted_messages, submitted, out_tokens, prefill_tokens, pred)
  - `host/rloop/experiments/E-0129/results/attempts_final.jsonl` (corrected labels)
  - `host/rloop/experiments/E-0132/results/rows.jsonl` (per-attempt conf_term_F1)
  - `host/rloop/experiments/E-0107/results/bank_logprobs.jsonl` (a link into nlp_data/rloop_raw; the executor checks the target is readable first)
  - `host/rloop/experiments/E-0107/code/e0107_lane.sh` and `e0107_bank.py` (present), and `poc/start_server.sh`
  - `host/rloop/experiments/E-0115/code/e0115_restartk.py` and the E-0115 results holding the measured panel baselines
  - `host/rloop/experiments/E-0132/code/conffloor.py` together with the HTTP token records it reads, the gpt-oss tokenizer and the E-0115 loader (the executor lists each by path before running)
  - the problem and gold-answer sources and the grader implementation used by E-0129
  - the gpt-oss-120b weights at /SSD/huggingface/openai/gpt-oss-120b on gpu-server
- Start from: `host/rloop/experiments/E-0107/code/e0107_lane.sh`. Copy it as `rg1_lane.sh` with a first argument `phase` in {dry, run, detok, replay} that runs only that phase, unique server, log and cache names derived from the experiment id and phase, seeds `161,162,163` (more only if the frozen sizing rule says so), and everything else unchanged (cap 38,000, TIR_CTX 65000, max-logprobs 5).
- One-item command: `bash host/rloop/experiments/<this>/code/rg1_lane.sh dry <gpu>` (10 attempts, E-0107 schema check, no other phase). For the replay: `python host/rloop/experiments/<this>/code/rg1_replay.py --bank host/rloop/experiments/E-0107/results --labels host/rloop/experiments/E-0129/results/attempts_final.jsonl --conf host/rloop/experiments/E-0132/results/rows.jsonl --problems pe16 --out /tmp/rg1_one.json`
- Expected fields: per attempt `unsubmitted_messages`, `submitted`, `out_tokens`, `prefill_tokens`, `pred`, `label_lossless`, `conf_term_F1`. Per problem and ordered seed pair, for each policy: `correct`, `gen_ktok`, `prefill_ktok`. The retained dry-run log is kept as provenance.
- Question (one sentence): On a fresh 170-problem Euler bank, does buying a fresh second attempt whenever attempt 1 needed a reminder, and keeping the attempt with fewer reminders, beat termination-triggered RESTART by at least +1 utility unit, or is even the perfect-selector payoff of this gate non-positive?

## Machine-readable predictions
```predictions
- claim: C-0237
  role: win
  metric: dU_RG1_minus_RESTART_lo95
  group: RG1
  direction: above
  threshold: 1.0
  why: "RG1 beats its measured rival RESTART by more than the useful-effect threshold of +1 utility unit with a problem-clustered interval"
- claim: C-0237
  role: win
  metric: frontier_margin_lo95
  group: RG1
  direction: above
  threshold: 0.0
  why: "RG1 is not below the upper envelope of the frozen baseline panel and its cost-matched mixtures, RESTART included"
- claim: C-0237
  role: kill
  metric: dU_RG1_minus_RESTART_hi95
  group: RG1
  direction: below
  threshold: 1.0
  why: "if even the upper end is under +1 utility unit the reminder gate is not worth a method"
- claim: C-0238
  role: win
  metric: oracle_payoff_BG_hi95
  group: G
  direction: below
  threshold: 0.0
  why: "even a perfect selector cannot make buying a second attempt after a reminder pay"
- claim: C-0238
  role: kill
  metric: oracle_payoff_BG_lo95
  group: G
  direction: above
  threshold: 0.0
  why: "the perfect-selector payoff is clearly positive, so the gate has rescue value that a selector could capture"
- claim: C-0047
  role: kill
  metric: dU_RG1_minus_ONE_lo95
  group: RG1
  direction: above
  threshold: 2.0
  why: "an attempt-1-information gate reaching +2 utility units over a single attempt is C-0047's own falsifier"
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0237 RG1 works | RG1 − RESTART lower 95% bound > +1 U and not below the panel frontier | upper bound < +1 U (KILL); otherwise HOLD |
| C-0238 no oracle rescue value | B_G upper bound < 0 | B_G lower bound > 0 |
| C-0047 timing | RG1 − ONE upper bound < +2 U | RG1 − ONE lower bound > +2 U |
| Accounting (C-0161, reported only) | ranking flips between κ = 0 and κ ≥ 0.02 | same ranking at all κ |

## Design
- **Manipulated variable:** the answering policy, replayed on the same attempts.
  - Arms: RG1, RESTART (rival), ONE, ORACLE-G (the RG1 gate with a perfect selector, diagnostic only), CONF-2 and ALL2-RG (always buy, RG1's selector, which isolates the value of the gate).
  - The frozen frontier panel adds the measured Part A baselines available on this bank, plus cost-matched mixtures over all panel points with RESTART included.
- **Controlled variables:** model, tool loop, 38,000 cap, prompt, no hints. Attempts are independent fresh sessions, with the same lossless grader and the same token accounting for every arm.
- **Accounting frozen before generation:** the headline is generated-token utility U = 100·acc − 0.5·gen_ktok, labelled as generated-only. Prefill-charged utility at κ ∈ {0.02, 0.1, 0.5} is reported beside it. Token counts are a cost proxy, not measured serving FLOPs, and are labelled as such.
- **Strongest simple baseline:** RESTART (E-0115), RG1 restricted to the never-submitted cell.
- **Model / data:** gpt-oss-120b on the 170 Euler problems. Stage 0 uses the stored E-0107 bank (seeds 151–153). Stage 1 uses fresh seeds.
- **Seeds and sizing (frozen before fresh outcomes):**
  - The 170 problems are the independent units. Policies are averaged over ordered seed pairs, which are not independent replications.
  - Decision: promote at lower bound > +1 U, kill at upper bound < +1 U. The plausible effect from equation (1) is between −1 and +2 U.
  - Stage 0 computes the per-problem paired utility contrast on E-0107 (accuracy and cost together, so the accuracy–cost covariance is included). It gives s_D and the MDE = 2.80·s_D/√170.
  - For more seeds, Stage 0 splits the contrast variance into a between-problem part σ_b² (persistent, not reduced by seeds) and a within-problem seed part σ_w². The variance at n seeds is σ_b² + σ_w²/n_eff, with n_eff counted from distinct seeds, not from overlapping pairs.
  - The seed count n ∈ {3, 6} is chosen as the smallest with projected MDE ≤ 1.0 U. If neither qualifies, the experiment is infeasible as designed and returns to D. The choice is written to `policy_freeze.json` before any fresh generation.
- **Known-answer and sanity tests (deterministic, before any fresh outcome is read):**
  1. Replay reproduces E-0115 on E-0107: ONE 51.18% and RESTART 54.12%, with the recorded generated tokens.
  2. Synthetic fixtures with hand-specified attempts, costs, selected outputs and rescue probabilities. Each policy's exact output and cost, and each policy difference, must match the analytic value.
  3. The random-selection gain inside the gate is checked against ½(d01 − d10).
  4. A planted rescue is placed only in second attempts that RG1 selects. RG1 − RESTART and B_G must rise by the planted amount.
  5. The policy definitions and panel are hashed into `policy_freeze.json` before the Stage 1 lane starts.
  6. The 10-attempt dry run passes the E-0107 schema check.

## Metrics
- **Primary:** dU_RG1_minus_RESTART (generated-token utility, problem-clustered bootstrap 95% interval, 10,000 resamples); the oracle payoff B_G (2) with the same weights; dU_RG1_minus_ONE; frontier_margin.
- **Secondary:**
  - accuracy and mean generated thousand-tokens for every arm (Pareto view);
  - B_G by reminder count (so a profitable subset of the gate is visible);
  - d01, d10, s01, s10 and the gated K₂ mean;
  - ORACLE-G − RESTART and ALL2-RG − RG1;
  - prefill-charged utility at κ ∈ {0.02, 0.1, 0.5};
  - finish reasons, truncation counts and the reminder-cell precision gradient (the descriptive check of C-0207).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0: development RG1 − RESTART < +1.0 U | screening rejection, a resource decision and not falsification | none (stays hypothesized); report B_G descriptively | A, then P on the accounting question |
| Stage 0: projected MDE > 1.0 U even at 6 seeds | underpowered, infeasible as designed | none | D |
| Fresh: RG1 − RESTART lower bound > +1 and RG1 not below the frontier | provisional promotion | C-0237 nominated for a confirm-tier prereg (including MathConstruct); no truth status change | A |
| Fresh: RG1 − RESTART lower bound > +1 but RG1 below the frontier | pairwise win only | restricted-panel result noted | A |
| Fresh: RG1 − RESTART upper bound < +1 | the frozen RG1 fails | KILL candidate for C-0237 | A, then P |
| Fresh: neither bound beyond +1 | imprecise | HOLD | A |
| B_G upper bound < 0 | this frozen gate has no oracle rescue value | C-0238 supported candidate; closes only this gate | A |
| B_G lower bound > 0 while RG1 fails | the selector is the bottleneck | C-0238 refuted candidate; C-0047 reframed as selection-limited | A |
| RG1 − ONE lower bound > +2.0 | C-0047's falsifier fires | C-0047 refuted candidate | A |
| Any κ ≥ 0.02 reverses the RG1 / RESTART / ONE ranking | accounting decides the frontier | C-0161 note and a note to the PI | A |

## Budget
- **Max GPU-hours:** 6.5. Stage 0 is CPU only (under 10 minutes). Stage 1 is about 3 GPU-hours for 3 seeds, from E-0107's 2.872 GPU-hours for the same bank size. It is about 6 for 6 seeds, run as a parallel lane with unique names. [OBS:host/rloop/experiments/E-0107/results/jobs.jsonl]
- **Max wall-clock:** 5 hours.

## Pseudocode
```
# Stage 0 (CPU, E-0107 bank, corrected labels)
freeze policies {ONE, RESTART, RG1, ORACLE-G, CONF-2, ALL2-RG} and the baseline panel; hash
run sanity tests 1-4; abort on failure
for problem i, ordered seed pair (a,b): y_pol, gen_ktok_pol, prefill_ktok_pol
dev = mean_i mean_pairs (U_RG1 - U_RESTART); s_D = sd_i(per-problem contrast)
estimate sigma_b^2, sigma_w^2; MDE_n = 2.8*sqrt(sigma_b^2 + sigma_w^2/n)/sqrt(170)
if dev < 1.0: write stage-0 metrics, stop (screening rejection)
choose n = smallest of {3,6} with MDE_n <= 1.0, else stop (infeasible); write policy_freeze.json
# Stage 1 (fresh)
rg1_lane.sh dry -> schema check; rg1_lane.sh run -> detok
grade with the E-0129 lossless comparator; compute conf_term_F1 with conffloor.py
replay all policies over ordered seed pairs; problem-clustered bootstrap (10,000)
write metrics.json: dU_RG1_minus_RESTART_{lo95,hi95}, dU_RG1_minus_ONE_lo95,
  oracle_payoff_BG_{lo95,hi95}, frontier_margin_lo95, components, kappa table, Pareto table
cleanup: stop server, remove caches (lane script)
```

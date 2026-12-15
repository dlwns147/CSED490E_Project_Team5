# Preregistration — RESTART-k accounting and feasibility screen on the E-0107 Euler bank

- Type: poc (pilot tier, CPU only; a retrospective screen, no claim-status change)
- Target claims: C-0190 (primary), C-0181 (k = 1 point); secondary: C-0186, C-0113, C-0114, C-0153, C-0161
- Code change: small (one new analysis script reusing `capped_restart` and the bootstrap from `e0107_analyze.py`; a new full-trajectory risk-set builder for the hazard)
- Depends on: none
- Inputs (existence checked in the earlier draft; the grader callable is confirmed first):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 attempt rows)
  - `.../E-0107/results/bank_http.jsonl` (per-request token_ids, usage, finish_reason; includes earlier tries and retries)
  - `.../E-0107/results/bank_events.jsonl` (submission and solver events)
  - `.../E-0107/results/detok.jsonl` (detokenized responses)
  - `.../E-0107/code/e0107_analyze.py` and `.../E-0107/code/e0107_bank.py` (the grading callable returned by `problems()`)
  - `~/SJ/POSTECH/nlp/poc/tir_submit.py` (runner's selection rules)
- Question: On the 510 logged attempts, what does restarting at the second unsubmitted final message change in accuracy, generated tokens and utility against termination-triggered RESTART, term by term, and is a fresh test worth its cost?

```predictions
- claim: C-0190
  role: win
  metric: U_gen
  group: RESTART2
  vs: RESTART
  direction: above
  threshold: 0.5
  why: "RESTART-2 gains at least half a utility unit on generated-token charging, with a problem-clustered lower bound above 0, and the projected fresh-bank MDE is below the gain"
- claim: C-0190
  role: kill
  metric: U_gen
  group: RESTART2
  vs: RESTART
  direction: below
  threshold: -0.5
  why: "if the extra restarts of late submitters cost more than the tail saves, the generated-token form is not worth a fresh bank"
- claim: C-0190
  role: kill
  metric: accuracy_points
  group: RESTART2
  vs: RESTART
  direction: below
  threshold: -1.0
  why: "the idea must not buy tokens with more than one accuracy point"
- claim: C-0181
  metric: U_gen
  group: RESTART1
  vs: RESTART
  direction: below
  threshold: -2.0
  why: "the decomposition predicts the first-reminder restart loses at least 2 utility units; shown, not used for the C-0190 verdict"
```

## Design
- **Manipulated variable:** k ∈ {1, 2, 3, 4}. At the k-th unsubmitted final message attempt 1 stops. Charged are its generated tokens through that response and the prompt tokens of all requests issued, including earlier tries and retries. The terminal state (final-channel text, submission state, answer precedence) is rebuilt from `token_ids` and the stored events with the runner's rules. Attempt 2 is another seed's full attempt on the same problem; the estimator averages each unordered seed pair over both orders, then over problems.
- **Controlled:** same 170 problems, attempts, grader, selection rules, 20,000 problem-clustered bootstrap resamples (seed 0).
- **Baseline:** RESTART on the same attempts (53.92%, 14.17k tokens, U 46.83). ONE is shown (50.98%, 10.30k tokens).
- **Replay validity:** the stop is at a message boundary, so the policy does not rely on cap invariance (C-0167).
- **Power:** expected SE about 0.6 U, MDE ≈ 2.80 × s_D/√170 ≈ 1.7 U, above the plausible effect of 1.5 U or less. The direct contrast is expected to be imprecise, so this screen cannot promote or falsify the claim. The script computes s_D first and writes `mde_U` before any contrast is printed. It then computes a projected fresh-bank MDE from the same s_D, with problems as the cluster unit.
- **Sanity tests:**
  - (a) the k=4 replay matches RESTART per attempt on selected answer, source, correctness, tokens and prefill;
  - (b) fixtures: an earlier box followed by an unboxed message, empty final text, two unsuccessful attempts;
  - (c) a synthetic bank with 10k planted tail tokens and no late corrects recovers the analytic ΔU within 0.05 U;
  - (d) the identity's terms sum to the direct ΔU within 0.01 U;
  - (e) a label-permutation hazard fixture leaves hazards unchanged to 1e-9, and a late-submission fixture lands in the right bin;
  - (f) a 30-item adjudication of fallback-sourced answers.

## Metrics
- **Primary:** U_gen = 100·accuracy − 0.5·(generated ktok per problem) for RESTART2 − RESTART, with the paired interval; accuracy difference in points; token difference. Per-attempt traces carry finish reasons and failure kinds.
- **Decomposition:** w_N, w_L, T_N, T_L, K_L, q_L, p_L, δ_N, bootstrapped jointly with the contrast.
- **Secondary:** the k = 1…4 curve; input-charged U at coefficients 0.5 and 1 with the same conditional accounting; per-seed summaries; the C-0186 logit; the hazard; GPU-hour reconciliation.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Gain ≥ +0.5, lower bound > 0, accuracy loss ≤ 1 point, projected fresh-bank MDE below the gain | Advance | none (pilot) | Fresh Euler confirmation sized by the screen's s_D |
| Interval spans 0 or projected MDE exceeds the gain | Imprecise | none | HOLD; consider input-charged form after the PI's cost decision |
| Point ≤ −0.5 or accuracy loss > 1 point | Not worth fresh generation | none | P: new ideas for C-0100 |
| k=4 ≠ RESTART, identity gap > 0.01 U, or fixtures fail | Pipeline bug | none | Void, fix, rerun |
| k = 1 contrast ≤ −2.0 U | C-0181's restart form fails on this bank | none | Review at the next gate |

## Budget
0 GPU-hours. At most 2 hours of CPU wall-clock (the HTTP log is 86 MB).

## Pseudocode
```
A = load(bank_attempts); H = group(bank_http by attempt, all tries, sorted by t0); E = submissions(bank_events)
for each attempt: walk requests in order, track runner state (final text, submitted, answer precedence);
    mark message boundaries where the reply is not a tool call, not length-truncated, not submitted
for k in 1..4: stopped[k] = runner terminal state at message k if reached and unsubmitted, else full attempt row
assert RESTART-4 == RESTART per attempt (answer, source, correct, tokens, prefill)
D = RESTART_k - RESTART per problem (all-pairs); write mde_U from s_D first
bootstrap 20,000 problem-clustered: contrast and all identity terms jointly; assert identity == direct
secondary: C-0186 logit; full-trajectory 2,000-token hazard with fixtures; input-charged U at 0.5 and 1
write results/metrics.json (groups RESTART, RESTART1, RESTART2, RESTART3, ONE)
```

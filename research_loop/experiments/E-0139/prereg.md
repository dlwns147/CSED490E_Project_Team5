# Preregistration — ACCOUNTING-SENSITIVITY: overlapping vs non-overlapping re-sent input on the E-0107 Euler bank

- Type: diagnostic (supporting task under C-0161), pilot tier, 0 GPU
- Target claims: C-0161 (cost component of C-0048)
- Part / setting: Part A, standard no-check setting (replay of stored attempts; grader labels used offline only)
- Code change: small. New script `code/acct_replay.py` in this experiment's directory. It reuses the loaders and policies of `E-0136/code/rg1_replay.py` and the prompt reconstruction of `E-0106/code/e0106_cap.py:225-230`, and adds a per-request overlap split and the cost model above.
- Working directory: `~/SJ/POSTECH/nlp` (the `host/` tree lives there, not in the engine workspace). Paths below are relative to it.
- Depends on: none
- Inputs (each listed on disk at iteration 199):
  - `host/rloop/experiments/E-0107/results/bank_http.jsonl` (87.6 MB; 10,053 records carry `token_ids`)
  - `host/rloop/experiments/E-0107/results/bank_events.jsonl`, `bank_attempts.jsonl`, `detok.jsonl`
  - `host/rloop/experiments/E-0129/results/attempts_final.jsonl` (corrected labels, 510 rows)
  - `host/rloop/experiments/E-0132/results/rows.jsonl` (RG1 tie-break confidence)
  - `host/rloop/experiments/E-0136/code/rg1_replay.py` and `E-0136/results/stage0.json` (reproduction targets)
  - `host/rloop/experiments/E-0115/code/e0115_restartk.py` (`traces()` marks requests after an unsubmitted final message)
  - `host/rloop/experiments/E-0106/code/e0106_cap.py` (prompt reconstruction and sha check)
  - `host/rloop/experiments/E-0107/results/server_vllm.log` (prefix caching enabled; context only)
- Start from: `E-0136/code/rg1_replay.py`, which builds ONE, RESTART, RG1, CONF-2 and ALL2-RG per problem and ordered seed pair with generated and prefill costs. Add per-attempt `ovl_ktok` and `nonovl_ktok` and evaluate cost scenarios. Keep its 10,000-resample problem-clustered bootstrap.
- One-item command: `cd ~/SJ/POSTECH/nlp && python $EXP/code/acct_replay.py --bank host/rloop/experiments/E-0107/results --labels host/rloop/experiments/E-0129/results/attempts_final.jsonl --conf host/rloop/experiments/E-0132/results/rows.jsonl --problems pe112 --out $EXP/results/acct_one.json` (`$EXP` = the experiment directory the engine assigns).
- Expected fields:
  - per request: `key, stry, j, prompt_len, prefill_usage, lcp_prev_prompt_plus_completion, nonovl, ovl, is_reminder_request, sha_ok, is_completion_request`
  - per attempt: `gen_ktok, prefill_ktok, nonovl_ktok, ovl_ktok, earlier_try_prefill_ktok`
  - per problem and policy: `correct, gen_ktok, nonovl_ktok, ovl_ktok`
- Question (one sentence): Of the ~201 thousand re-sent input tokens per E-0107 Euler attempt, how much overlaps with the previous request's context, is non-overlap concentrated at solver reminders, and how do RESTART-versus-ONE utility contrasts move under declared cache-hit and price scenarios?
- Size: 170 independent problem clusters x 3 stored seeds (510 attempts, ordered pairs as in E-0136). The decision quantities are deterministic re-pricings of fixed attempts, so their noise is between-problem variation in non-overlap; I expect a bootstrap SD of the non-overlap fraction under 0.01 and of the contrast shift under 0.1 U (expected, not validated). The policy contrast RESTART − ONE has MDE 1.74 U (s_D = 8.12, n = 170), above its observed +1.00 U, so it is reported as imprecise unless its interval excludes 0.

## Hypotheses under test & predictions
This is a diagnostic, so there are no win or kill rows and no claim is promoted. Expectations from the context-growth model, to be reported not tested:

| Quantity | Expected | Reported alternative |
|---|---|---|
| Non-overlap fraction, ΣN / Σprefill | about 0.005–0.02 [INFER] | any value, with interval |
| Share of non-overlap in reminder requests | near their request share, ~0.09 [INFER] | any value, with interval |
| Break-even κ_c* (κ_u = 1, h = 1) of RESTART vs ONE | about 0.025 at κ_u = 0 [INFER] | interval, with count of replicates with no positive crossing |

## Design
- **Manipulated variable:** the cost model only; attempts and labels are fixed.
  - M0: generated tokens only (reproduces E-0136).
  - M_full(κ): G + κ·prefill, κ ∈ {0.02, 0.1, 0.5} (reproduces E-0136's κ columns).
  - M_scen(κ_u, κ_c, h): K = G + κ_u·N + {κ_u(1−h) + κ_c·h}·R, with κ_u ∈ {0.25, 1.0}, κ_c ∈ {0, 0.01, 0.025, 0.05, 0.1}, h ∈ {0, 0.5, 0.9, 1.0}. The model assumes no reuse beyond the preceding-request chain, and h is declared, not measured.
- **Overlap definition.**
  - For each attempt key and try `stry`, sort completion requests by `t0`.
  - Rebuild `ids_j` from `prompt_keep` + `prompt_suffix` as in E-0106 and check it against `prompt_sha`.
  - With C_{j−1} = ids_{j−1} ⊕ token_ids_{j−1}: N_j = len(ids_j) − LCP(ids_j, C_{j−1}); N_j = len(ids_j) for a try's first request; R_j = prefill_j − N_j.
  - Requests with no `token_ids`, non-200 status or non-completion type are charged wholly as non-overlap (conservative), reconciled against recorded usage, and counted.
  - The tokens that fail reconstruction are reported as a share of total prefill tokens, with an upper-bound scenario in which all of them were overlap.
  - Outputs are named "overlap" and "non-overlap", never "cached" or "uncached". vLLM caches whole blocks, so a token-level overlap overstates block hits.
  - A *reminder request* is the request following a completion that `e0115_restartk.is_message` marks as an unsubmitted final message.
- **Controlled variables:** the same 510 attempts, E-0129 labels, policies frozen in E-0136 (`policy_freeze.json` hash), ordered seed pairs and the 10,000-resample problem-clustered bootstrap.
- **Strongest simple baseline:** M0 and M_full, with ONE as the policy rival to RESTART, both measured on this bank.
- **Known-answer sanity tests (all must pass before any metric is read):**
  1. Reconstruction matches `prompt_sha` and `len(ids_j) == usage.prompt_tokens` on ≥ 99% of completion requests, **and** the failing requests carry ≤ 2% of total prefill tokens. Failure means infeasible, not a result.
  2. A synthetic attempt with three requests, where request 3 has a planted 500-token prefix break, gives N = 500 plus the appended suffix exactly. An intact chain gives N = appended tokens only.
  3. M0 reproduces E-0136 to 0.01 U: RESTART − ONE = +1.00 and RG1 − RESTART = −1.46. M_full(0.1) reproduces arm utilities 35.97 (ONE), 32.89 (RESTART) and 25.63 (RG1).
  4. With κ_u = κ_c = κ, M_scen equals M_full(κ) for every h.

## Metrics
- **Primary** (all with 95% problem-clustered bootstrap intervals):
  - non-overlap fraction ΣN / Σprefill;
  - reminder share of non-overlap;
  - utility contrast RESTART − ONE under each declared scenario, and its shift from M0;
  - κ_c* (κ_u = 1) of RESTART − ONE per h, plus the fraction of replicates with no positive crossing.
- **Secondary:** the same for RG1 − RESTART; accuracy and each token component per arm; earlier-try prefill share; per-request non-overlap histogram by request index and reminder status; count and token mass of conservatively charged requests.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Non-overlap fraction upper bound < 0.05, scenario shifts within ±0.5 U | Under the declared assumptions, input cost mostly depends on the cache-hit and price assumptions; serving cost is unidentified | none; C-0161 notes updated with scenarios | A, then the PI sees the scenario table (no pricing verdict) |
| Non-overlap fraction lower bound > 0.20 | Input is substantially non-overlapping, so generated-only accounting omits real cost | none (C-0048 cost component gets an observation) | P: locate the breaks by request index and reminder status before proposing anything |
| Intervals straddle thresholds | Imprecise | none | A: report; no rerun (deterministic data) |
| Sanity test 1 fails | Infeasible: logs cannot identify overlap | none | D: capture vLLM prefix-cache counters in the next live run |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1 hour of CPU (one pass over 87.6 MB of request logs plus 10,000-resample bootstraps)

## Pseudocode
```
A = load(E-0107 bank_attempts); L = load(E-0129 labels); T = e0115.traces(bank, keys)
H = completion requests of bank_http grouped by (key, stry), sorted by t0
for (key, stry), reqs in H:
    prev_prompt, prev_comp = None, None
    for j, h in enumerate(reqs):
        ids = (prev_prompt[:h.prompt_keep] if prev_prompt else []) + h.prompt_suffix
        h.sha_ok = sha(ids) == h.prompt_sha and len(ids) == h.usage.prompt_tokens
        if h.status != 200 or h.token_ids is None: h.nonovl = h.usage.prompt_tokens or len(ids)
        elif prev_prompt is None: h.nonovl = len(ids)
        else: h.nonovl = len(ids) - LCP(ids, prev_prompt + prev_comp)
        h.ovl = h.usage.prompt_tokens - h.nonovl
        h.is_reminder = (j-1) in {m.resp_n for m in T[key].msgs} and stry == T[key].stry
        prev_prompt, prev_comp = ids, (h.token_ids or [])
assert sanity_1..4 pass
per attempt: gen, prefill, nonovl, ovl (all tries charged, as E-0115 prefill_total)
policies = rg1_replay.policies(A, L, conf)
for model in [M0, M_full(k), M_scen(ku, kc, h)]:
    per-problem U per arm; paired contrasts; 10,000 problem-clustered bootstrap
nonovl_fraction, reminder_share, shifts, kappa_c_star (root per replicate or none) -> metrics.json
```

# Preregistration — Pilot 1: cap-association probes and fixed-history logprob comparison (gpt-oss-120b, vLLM)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; instrument validation only; no claim status can change)
- Target claims: C-0168 (first-token logprobs and reproducibility do not depend on the cap), C-0167 (distributional cap-invariance, local probes only), C-0160 (conditional replay), C-0164 (same-seed non-reproduction); informs C-0146 (cutoff-restart policy) and C-0144.
- Code change: small (a first-request and fixed-history probe script with streaming abort, and a divergence-index function; the solver itself is not touched)
- Depends on: none
- Question (one sentence): does the value of max_tokens change the early token distribution or the reproducibility of an otherwise identical request, beyond the variability already seen between two identical requests?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Local cap-invariance (C-0168, probes of C-0167): max_tokens does not enter the computation of the first-token probabilities | Mean absolute first-token top-5 logprob difference, cap pairs minus same-cap repeats, inside ±0.01 nats; divergence hazard ratio, cap pairs versus identical pairs, inside [0.67, 1.5]; stored shared-prefix logprob difference below 0.01 nats | Cap-pair minus same-cap-repeat difference above 0.02 nats, or hazard-ratio lower bound above 1.5 |
| Seed honoured and batch numerics flip occasional samples (C-0164, descriptive) | Solo identical repeats reproduce on at least 22 of 24 | Solo repeats differ on more than 2 of 24 (cause left unresolved) |

```predictions
setting: no_check
tier: pilot
kind: instrument_validation
model: gpt-oss-120b (reasoning medium, S0 prompt, tensor-parallel 1, temperature 1.0, top-p 0.95)
stored_logprob_mean_abs_diff_max: 0.01
stored_logprob_mean_signed_diff_abs_max: 0.003
fixed_history_cap_minus_repeat_mean_abs_logprob_diff_interval: [-0.01, 0.01]
fixed_history_n: 240
cap_vs_identical_pair_hazard_ratio_interval: [0.67, 1.5]
minimum_detectable_hazard_ratio: 1.4
solo_identical_repeat_reproduces_min: 22
solo_n: 24
claim_promotion: none
```

## Design
- **Manipulated variable:** max_tokens of one request, in {38,000 (A), 38,000 repeated (A′), 8,000 (B), 1,000 (B2)}. Same prompt and same per-request seed within a problem-seed.
- **Controlled variables:**
  - The prompt is built by the unmodified solver code.
  - Seed is `seed·1000 + crc32(id) % 997`. Seeds 161–163 are checked to be unused in `results/`.
  - Server settings equal E-0103's. Requests ask for `logprobs=5` with token ids returned.
  - Concurrency is 16 requests (the E-0103 load).
  - **Request order and arm order within each batch window are randomized with a recorded permutation.**
- **Step 0 (CPU, free, on stored E-0103 files `d8_logprobs.jsonl`, `d38_logprobs.jsonl`, `d38_http.jsonl`):**
  - (a) Chosen-token logprob differences between the 8k and 38k streams at positions before the first divergence (seed 141, 15 problems, about 1,350 positions); problem-clustered bootstrap for mean absolute and signed difference. This also supplies the noise s for sizing Step 3.
  - (b) Inspect the 1,407 positions with fewer than 5 top-logprob entries for duplicated string keys (explains E-0103 issue I3 or not).
  - (c) Check whether the stored `prompt_suffix` of later requests holds the complete prompt token ids (prompt_len equals suffix length) so later-call histories can be reused; if not, histories come from Step 3's own logged solver calls (see below).
- **Step 1 (solo, batch size 1, idle server, descriptive controls):** 24 problem-seeds (16 Euler + 8 MathConstruct, SHA-256 order of `T05-89|id`). For each: request A twice sequentially (same seed), and once with seed + 1000. Report the identical rate for the same-seed pair and the divergence index for the changed-seed pair. No identification claim is made about the cause.
- **Step 2 (concurrent bank, descriptive reproducibility):** 60 problems (40 Euler + 20 MathConstruct) × 3 seeds = 180 problem-seeds. For each, issue A, A′, B and B2 concurrently within the same batch window, in randomized order. Pair types are repeat (A, A′) and cap (A, B), (A, B2). D (first differing generated-token index) is censored at the shorter response length and, for B2, at 1,000. Fit a Cox hazard of divergence with pair type as covariate, cluster-robust by problem-seed.
- **Step 3 (fixed-history probe):** 240 fixed histories, four per each of the 60 Step 2 problems: the initial prompt and three later-solver-call prompts, taken from stored E-0103 prompts when Step 0(c) allows, otherwise rebuilt from Step 2's logged calls. Each history is sent as a streamed request, aborted after 64 generated tokens, with max_tokens in {1,000, 8,000, 38,000} and two repeats per cap (6 requests), in randomized order, concurrent at 16. The statistic per history is the mean absolute difference of the first-token top-5 log-probabilities (on the union of token ids) between cap pairs, minus the same measure between the two same-cap repeats, averaged over cap levels.
  - Sizing: n = 240 histories. The MDE is 2.80·s/√240 with s from Step 0(a); if that exceeds 0.02 nats before generation, n is raised to 480 histories (still under 0.1 GPU-h of tokens). The result is reported with its MDE and is never read as proof of distributional equality.
- **Strongest simple baseline:** the same-cap repeat (A, A′ for divergence; the two same-cap repeats for the logprob statistic). It controls everything except max_tokens.
- **Seeds / independent items:** 180 problem-seeds in Step 2 (about 2 × 180 divergence events), giving an assumed SE(log HR) ≈ 0.12 after a clustering allowance [SPEC, not measured], so MDE = 2.80 × 0.12 = 0.34, i.e. a hazard ratio of about 1.4. The 1.5 margin lies above that, so a null is interpretable at that margin only for coupling, not for the marginal law. 24 problem-seeds in Step 1; 240 histories in Step 3.
- **Decision informed:** whether replay arms in any bank can be used with the label "conditional on C-0167" or must be replaced by directly observed costs, and what direct subset arm the full-bank preregistration needs.
- **Known-answer / sanity test:**
  - KA-a: a synthetic divergence generator with planted hazard ratio 2 is recovered, with a 95% interval excluding 1, in at least 90% of 200 simulations; with ratio 1 the interval contains 1 in 90–98% of simulations.
  - KA-b: identical logprob arrays give difference 0, and arrays shifted by +0.05 nats on one cap arm are flagged by the Step 3 statistic.
  - KA-c: reuse E-0103's divergence-index test (streams first differing at 500 return 500; identical streams return "censored").
  - KA-d: the randomization recorder reproduces the same permutation from its seed.

## Metrics
- **Primary:** Step 3 statistic with problem-clustered 95% interval and its MDE; hazard ratio of divergence, cap pairs versus repeat pairs, with 95% cluster-robust interval.
- **Secondary:** stored-logprob mean absolute and signed difference (Step 0a); solo same-seed reproduction rate and changed-seed divergence; D distribution (median, quartiles) by pair type; E-0103 issue I3 string-collapse count; throughput.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Step 3 interval inside ±0.01 nats and hazard-ratio interval inside [0.67, 1.5] | No cap-associated change in reproducibility or first-token probabilities detected at the stated size; this is not evidence of equal marginal laws | none (pilot); notes on C-0167 and C-0168 | Pilot 2's replay arms stay labelled "conditional on C-0167"; the full-bank preregistration adds a directly executed 16k subset arm to bound replay bias in reach probability and tokens |
| Step 3 difference above 0.02 nats, or hazard-ratio lower bound above 1.5 | Cap-associated change detected | none (pilot); report for the confirm tier | Replay arms dropped; costs and accuracy only from directly observed arms; park the C-0146 accuracy contrast (direct MDE ≈ 3.9 points) |
| Either interval crosses its margin | Imprecise | none | One extension to 360 problem-seeds and 480 histories (about 1 GPU-h more, inside the ceiling) |
| Solo same-seed repeats differ on more than 2 of 24 | Not reproducible even solo: cause (shared seed versus non-batch nondeterminism) unresolved | none | Note on C-0164; continue; no replay verdict is derived from it |
| Server cannot be started, or ceiling reached | Infeasible or incomplete, not falsified | none | Report completed parts |

## Budget
- Max GPU-hours: 2.0 in aggregate, including server startup and the optional extension (about 1.1 expected: ≈ 0.94M generated tokens at ≈ 485 tokens/s ≈ 0.54 h, Step 3 ≈ 0.1 h, solo steps ≈ 0.15 h, server load ≈ 0.25 h).
- Max wall-clock: 3 hours.

## Pseudocode
```text
CPU step 0: load stored d8/d38 logprobs and http prompts; positions < first divergence;
            report mean|dlp|, mean dlp, s (clustered bootstrap); inspect short top-5 rows; check prompt_suffix completeness
GPU (idle server): for ps in 24 solo problem-seeds: req(A,seed) twice; req(A,seed+1000); record token ids
GPU (load 16, random order): for ps in 180 problem-seeds: issue A, A', B(8k), B2(1k) concurrently; record ids + logprobs
GPU (load 16, random order): for h in 240 histories: for cap in {1k,8k,38k}: 2 streamed requests aborted at 64 tokens; record top-5 logprobs
D = first index where ids differ (censor at min length; B2 at 1000)
fit Cox(pair_type), cluster = problem-seed; step-3 statistic with problem-clustered bootstrap and MDE
write artifacts; stop server; delete lane caches
```

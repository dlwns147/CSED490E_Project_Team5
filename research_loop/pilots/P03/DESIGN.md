# P03 — measured-baseline frontier on fresh gpt-oss-120b samples with logprobs (pilot tier; no claim changes)

**Why.** Part A compares RESTART (our no-check policy) with recent baselines on the accuracy–tokens trade-off. Stored rows have no logprobs, so the
confidence baselines (DeepConf, arXiv:2508.15260) were never measured, and short-m@k (arXiv:2505.17813) was never run as its own arm. This pilot
generates fresh samples once and computes every arm on the same samples (re-indexed), so all arms are paired by problem.

**Generation.** gpt-oss-120b, reasoning medium, vLLM tensor-parallel 1 on gpu-server GPUs 6–7, temperature 1.0, top-p 0.95, 64k context, 200-call limit.
Harness unchanged: Euler / Euler-T = tir_submit.solve arm S0 (as E-0100); MathConstruct (mcong, 276 instances) = tir_submit_fmt.solve OWN-EF (as E-0101).
The only change: a passive wrapper adds `logprobs=5` (raw-distribution logprobs; sampling unchanged) and records per request the generated token ids,
the sampled token's logprob and C_i = −mean(top-5 logprobs). Fresh seeds 161–168 (never used; attempt seed = s·1000 + crc32(id) mod 997, + call index).
Problem count sized from a 5-problem probe so the total stays ≤ 12 GPU-hours; K samples per problem (target K = 8, else K = 6).

**Arms** (cost = generated tokens charged as in E-0100/E-0101; tool output not charged; accuracy with problem-clustered bootstrap, MathConstruct clustered
by source problem; every arm averaged over the K cyclic rotations of the sample order):
- ONE: the first sample.
- RESTART: frozen from E-0100 / E-0101 — Euler t = 38000, m = 2; MathConstruct t = 12099, m = 3. Stop at the first attempt that finished
  'submitted' within t; cost = Σ min(tokens, t); no completion = wrong.
- short-m@k (k ∈ {2, 4}, m = 1): k samples run in parallel; the first to finish (fewest generated tokens among 'submitted' samples) is returned;
  cost = k × that sample's length (every sample is stopped then); if none submits, the shortest sample's answer at cost Σ tokens.
- ASC-2 (adaptive self-consistency): two samples; stop if their answers agree, else a third and majority (ties: latest non-empty), as in E-0100.
- DeepConf-online (paper's Algorithm 2, scaled to our budget): N_init warm-up traces per problem (N_init = K/2), threshold s = the (100−η)-th
  percentile of the warm-ups' lowest group confidence (group = sliding window of 2048 generated tokens; η = 10 → DeepConf-low, η = 90 →
  DeepConf-high); further traces (up to budget K) stop as soon as their running group confidence falls below s (cost = tokens up to that point);
  stop generating when the confidence-weighted vote's top answer has share ≥ τ = 0.95; final answer = confidence-weighted majority over the kept traces
  filtered to the top η% by lowest-group confidence. Also DeepConf-offline@K (no early stop) for reference.
- PHP (Progressive-Hint Prompting, 2304.09797), Euler only if budget remains: base = the first sample; re-solve with "(Hint: The answer is near to …)",
  at most 2 hinted rounds, stop at two consecutive equal answers (PHP-EUL rule), every generated token charged.

**Reported.** Per family: accuracy [95% CI], mean generated tokens, Pareto-optimal arms; per-attempt confidence distributions of right vs wrong
submitted attempts (mean C, lowest group C, tail C); where DeepConf stops (token index distribution, fraction of right traces cut); length–correctness
relation; finish-state breakdown. No claim changes; a confirm-tier test only for an arm that beats a measured baseline here.

**Known limits.** The paper's DeepConf uses N_init = 16 and budgets up to 512; here N_init ≤ 4 and K ≤ 8, so the threshold is noisier (stated). Group
confidence is over generated tokens only (tool output excluded); windows run across tool turns. Logprobs come from the raw distribution (vLLM
default), not the temperature/top-p processed one.

## Amendments after the Codex pre-flight (preflight_codex.md, verdict NO-GO; all blocking items addressed before the main launch, 2026-12-03T00:16Z)
- Generator v2 (poc/p03_gen2.py, output results/x44/p03v2/): top-logprob keys are token ids (`return_tokens_as_token_ids`), so distinct tokens with the
  same text no longer merge; per-request alignment ids = logprobs = confidences = usage is checked (`lp_aligned`) and a gate (poc/p03_check.py) must pass
  on 2 problems before the bulk run; every try of an attempt is kept (failed-try tokens reported); the normalised answer `a_norm` is stored before
  truncation; sidecar first, attempt row second; loaders take the last record per (id, seed) and skip a torn line. The 5-problem v1 probe rows
  (results/x44/p03/) are NOT used.
- short-1@k cost = Σ_i min(T_i, L) with L the winner's length (as already coded; the "k × L" in the text above was wrong). Eligibility: a sample
  "finishes" only if it ended 'submitted'. Order is by generated tokens (a replay adaptation; not wall-clock completion with tool turns).
- DeepConf-online: no extra final top-η filter. Vote population = warm-ups with LGC ≥ s plus later traces never cut; weights = LGC; tie → earliest
  answer; empty answers excluded; no answer → wrong; warm-ups and cut prefixes are charged. At this budget DeepConf-low keeps ~1 warm-up and stops
  at once — that is what the method does at N_init = K/2; reported as such, not as the paper's regime.
- ASC-2 is E-0100's comparator rule: two samples; if they agree stop; else a third, answer = the majority when two of three agree, else the latest
  non-empty answer.
- Lane v2 (poc/p03_lane2.sh): server start bounded to 20 min (a server left by a timed-out start is stopped by exact PID), commands SIGKILLed 120 s after
  the deadline, the EXIT trap also stops the server.
- Budget (Codex): K = 4 across all 446 instances first (seeds 161–164; GPU 6 Euler, GPU 7 MathConstruct, 3 h deadline each), extend to K = 6 only
  with measured headroom; PHP dropped first if short.

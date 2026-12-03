# Pilot ideas — Claude side (independent; written 2026-12-03 without reading any Codex file)

Read: CHARTER §1/§3a–c, claims.jsonl (to C-0081), graveyard G-0001…G-0012, PREREG_DIFF E-0035/E-0040/E-0042/E-0045/E-0047, RESEARCH.md.
Setting for every idea: STANDARD NO-CHECK (no checker, no self-built test). Metric: accuracy and charged ktok, then U = 100·acc − 0.5·ktok.
Shared notation: p = per-attempt correctness of a problem, r = within-discordant-pair accuracy of a selector, c = cost of the extra attempt in U, q_w = probability that two wrong attempts give the same answer (wrong-collision).

Literature checked (web search, 12-03):
- Adaptive-Consistency (arXiv:2305.11860). Dirichlet/Beta stopping on answer counts.
- Optimal Bayesian stopping for adaptive sampling (arXiv:2602.05395). Sequential test with a prior.
- Reliability-aware adaptive self-consistency (arXiv:2601.02970).
- Intuitor, "Learning to Reason without External Rewards" (arXiv:2505.19590). Self-certainty reward.
- PRISM (arXiv:2601.04700). Argues that internal-confidence rewards inflate confidence.
- TTRL (arXiv:2504.16084). Already in the ledger.
- Tool-verification TTRL (arXiv:2603.02203). Already in the ledger.

Anything else cited below is marked "unverified".

---

## A1 (Part A). Prefix-probe purchase gate: buy the second attempt only where a cheap prefix says p is mid-range

1. **Method.** Generate a short prefix (first k ≈ 1.5k tokens, no answer) of a second attempt. A frozen, label-free statistic of prefix-vs-attempt-1 divergence estimates p(1−p) for the problem. The full second attempt is bought, and the E-0047 shorter-answer selector used, only when the estimate exceeds a threshold cross-fitted on folds.
2. **Observation / gap.**
   - Observation:
     - E-0040 / C-0046: the value of a second attempt is 100·p(1−p)(2r−1) − c, so the money is in mid-p problems.
     - E-0047: the token gate on attempt-1 length chose never to buy on Euler and OR (τ = ∞), so attempt-1 length does not locate mid-p.
     - C-0047, the open question of a pre-payment gate.
   - Gap: Adaptive-Consistency (2305.11860) and Bayesian stopping (2602.05395) decide on **completed answer counts**. That means at least two full attempts, which E-0035/E-0047 show costs more than one attempt on Euler. None of them gates on a **partial** second trace. Also unverified: no stopping rule using prefix divergence that I could find.
3. **Model.**
   - Gain = E_p[1{ĝ>τ}·(100·p(1−p)(2r−1) − c)] − c_probe, where ĝ estimates g = p(1−p).
   - If corr(ĝ, g) = ρ_g, the captured fraction of the oracle-gated gain is roughly ρ_g·σ_g·φ(z)/… (Gaussian selection).
   - Euler: c ≈ 4.5 U, c_probe ≈ 0.75 U, r = 0.66 ("finished normally"). The gate pays iff ρ_g ≳ 0.35.
   - Prediction: Euler +1 to +2 points for about +3k tokens over ONE, which beats GATE-NC's never-buy. OR stays about 0.
4. **Pilot (b).**
   - Setup: gpt-oss-120b, Euler 170 × seeds 5/6, prefix-only generations (max_tokens 1.5k). About 1 GPU-h. Full second attempts reuse the stored rows.
   - Arms: ONE, ASC-2, PHP, PROV2, CONF-TAIL, GATE-NC, PROBE-GATE.
   - Stop condition: all 340 prefixes done. ρ_g is estimated against the stored 6-seed p̂.
5. **Kill.** ρ_g < 0.2 (CI upper bound < 0.35), or PROBE-GATE − ONE accuracy-per-ktok ≤ ALWAYS-2's.

## A2 (Part A). Representation-decorrelated agreement: lower the wrong-collision rate q_w instead of improving a selector

1. **Method.** Attempt 2 is forced into a different solution representation from attempt 1:
   - closed-form or analytic when attempt 1 used brute-force code;
   - code when attempt 1 was analytic;
   - an LP dual / alternative formulation on OR.

   Stop at agreement; otherwise take attempt 1 or a third attempt.
2. **Observation / gap.**
   - Observation: E-0035 shows Euler ASC-2 below ONE (41.8 vs 46.2 U), "agreement on Euler is costly and often wrong". E-0042 shows most headroom is silent failure, i.e. wrong answers that look normal and agree.
   - Gap: the closest work is diverse-prompt self-consistency (DiVeRSe, arXiv:2206.02336, unverified id) and "Diversity of Thoughts" (unverified). They raise accuracy by diversity but do not model or measure **q_w** as the target quantity, nor the agreement-precision law below.
3. **Model.**
   - P(right | agree) = p₁p₂ / (p₁p₂ + (1−p₁)(1−p₂)·q_w).
   - Same-representation runs share bugs, so q_w is high.
   - Prediction: halving q_w on Euler raises agreement precision from the stored value (computable from rows) by about 10–15 points. Then ASC-2-DECOR beats ASC-2 by ≥ 2 points at equal tokens, approaching PHP accuracy at less cost.
   - Secondary prediction: p₂ falls a little, by the representation penalty. The net effect follows the formula.
4. **Pilot (b).**
   - Setup: gpt-oss-120b. Euler 170 + OR random 500, 1 decorrelated attempt each, about 2 GPU-h.
   - Arms: ONE, ASC-2, PHP, PROV2, CONF-TAIL, ASC-2-DECOR.
   - Measured quantities: q_w, p₂ and agreement precision against stored same-representation pairs.
   - Stop: all rows done.
5. **Kill.** Measured q_w(decor) ≥ 0.8·q_w(same), or the p₂ drop cancels the gain (predicted precision gain < 3 points).

## A3 (Part A). Cross-trace likelihood selector: score each candidate by the frozen model's log-probability of its answer when reading the *other* trace

1. **Method.**
   - For a discordant pair (a₁, a₂) with traces T₁, T₂, compute ℓ_ij = log P_θ(a_i | problem, T_j truncated before its own answer, "final answer:").
   - Pick the answer with larger ℓ_i,¬i − ℓ_¬i,¬i: the answer the other trace finds plausible.
   - Cost is prefill only (prompt_logprobs), no decoding.
2. **Observation / gap.**
   - Observation: E-0040 shows every stored trace signal has r ≤ 0.66 and loses when ungated. E-0042 records "logits are not stored". C-0032 lists DeepConf CONF-TAIL as a baseline, which is single-trace confidence.
   - Gap: DeepConf (arXiv:2508.15260, unverified id) and Intuitor self-certainty (2505.19590) use **own-trace** confidence. PRISM (2601.04700) reports that own-trace confidence is inflated. Cross-trace conditional likelihood removes that self-inflation term.
3. **Model.**
   - Signal detection: ℓ = μ·Y + bias_self + ε. Own-trace scores carry bias_self, which is correlated with fluency, not correctness. Cross-trace differences cancel it.
   - r = Φ(d′/√2) with d′ = μ/σ_ε.
   - Prediction: r_cross ≥ 0.70 on Euler (vs 0.53 for length), at about 0.3k prefill-equivalent tokens.
   - Combined with A1 or the E-0047 gate, by the E-0040 formula: +1.5 to +3 U over GATE-NC on Euler.
4. **Pilot (b).** gpt-oss-20b and 120b, prefill-only scoring of the stored discordant pairs (Euler 387, OR 448, MathConstruct subsample 500), well under 1 GPU-h.
   - First a stored-rows r estimate, a pure measurement.
   - Then the policy arm vs ONE, ASC-2, PHP, PROV2, CONF-TAIL, GATE-NC.
   - Stop: all pairs scored.
5. **Kill.** r_cross simultaneous CI includes 0.55 on all three families, or r_cross ≤ r(own-trace CONF-TAIL).

## A4 (Part A). Sequential purchase as a Bayesian bandit over a fitted beta-binomial difficulty prior (stopping on evidence beyond counts)

1. **Method.**
   - Treat answers per problem as draws from a Dirichlet-process answer distribution with a beta-binomial difficulty prior fitted per family (empirical Bayes, stored rows).
   - The value-of-information rule buys attempt k+1 iff E[ΔU | counts, trace features] > c_k.
   - Trace features (finish status, shorter, provenance) enter through a likelihood ratio learned on discordant pairs.
2. **Observation / gap.**
   - Observation: E-0012 shows the beta-binomial fits (ZIBB not needed). E-0040 gives r per signal. E-0035 headroom is +7 to +14 U.
   - Gap: 2602.05395 does prior-informed Bayesian stopping on counts. 2601.02970 adds response confidence. Neither prices **tokens per attempt** with a fitted heterogeneous-cost VOI, and neither uses a difficulty prior fitted to the family (verified by abstract only). This is the most incremental of the eight. It is kept because it gives the theoretical frontier that A1–A3 plug into.
3. **Model.**
   - VOI_k = 100·E[max posterior after k+1] − 100·E[max posterior now] − c.
   - Predicted frontier, computed offline: Euler ≥ +1 U over ONE, MathConstruct ≥ GATE-NC +0.5 U.
4. **Pilot (a).** Stored rows only, cross-fitted on 5 folds, 0 GPU.
   - Arms: ONE, ASC-2, PHP, PROV2, CONF-TAIL, GATE-NC, Adaptive-Consistency (re-implemented).
   - Stop: one pass.
5. **Kill.** No family beats GATE-NC or Adaptive-Consistency by a paired CI excluding 0.

## B1 (Part B). Covariance-optimal label-free reward: train only where the replicator covariance with correctness is provably positive

1. **Method.**
   - GRPO with reward R = peer-rank under the best stored no-check signal (shorter / finished normally / cross-trace ℓ from A3).
   - Applied only on problems whose sample discordance 2p̂(1−p̂) passes a gate; the agreement reward is set to zero elsewhere.
2. **Observation / gap.**
   - C-0081: first-order Δacc ∝ Cov(R, Y) = p(1−p)(r−½) for peer-rank.
   - C-0077: the correctness signal vanishes at the p extremes.
   - C-0072: a majority reward has a negative covariance on wrong-mode problems.
   - Gap: TTRL (2504.16084) uses majority on all problems. Intuitor (2505.19590) uses self-certainty everywhere. Neither selects rewards or problems by a covariance criterion.
3. **Model.**
   - Δacc ≈ η·E_i[p_i(1−p_i)(2r−1)·‖∇‖²] − η·E_{wrong-mode}[q_m(1−p)] for TTRL.
   - Prediction:
     - B1 ≥ TTRL on Euler / MathConstruct held-out by ≥ 2 points;
     - B1 ≈ 30–60% of the RLVR gold gain (ratio ≈ (2r−1) ≈ 0.3);
     - tokens do not grow (the shorter-biased reward cuts about 10%).
3b. **Stored-row screen first.** Compute S(R)/S(GOLD) for every candidate reward (C-0081) before training.
4. **Pilot (c).**
   - Setup: Qwen3-8B, GRPO, train pool = OR 1,500 + MathConstruct 150, held-out = Euler 170 + remaining. 8 samples/prompt, 150 steps, about 40 GPU-h on Slurm. Pilot first at 10 GPU-h, 50 steps.
   - Arms: untrained, RLVR gold, TTRL majority, B1.
   - Stop: 50 steps, or held-out accuracy drops by > 3 points.
5. **Kill.** The screen ratio S(B1)/S(GOLD) < 0.1, or at 50 steps B1 ≤ TTRL with the CI upper bound < 1 point.

## B2 (Part B). Collision-corrected majority reward: discount agreement by a posterior that the mode is right

1. **Method.** Replace TTRL's 1[A = mode] with 1[A = mode]·π(mode right | counts, q̂_w). The posterior comes from the fitted beta-binomial plus wrong-collision model, so modes that typically arise from correlated wrong answers get little reward.
2. **Observation / gap.**
   - Observation: Euler agreement is often wrong (E-0035). C-0072 / C-0076 predict wrong-mode and degenerate growth.
   - Gap: 2603.02203 corrects with an external tool (a secondary setting). Here the correction is a purely statistical posterior. No such posterior-weighted TTRL was found (unverified beyond searches).
3. **Model.**
   - Replicator: the wrong mode grows iff q_d > Σ q_b² (C-0076).
   - With weight π the growth condition becomes π_d·q_d > Σ π_b q_b². Mode-wrong classes with low π then shrink.
   - Prediction: the TTRL wrong-mode rate on held-out falls by ≥ 30% relative, and accuracy is ≥ TTRL +1.5 points.
4. **Pilot.**
   - (a) A stored-row covariance screen (C-0081 ratio, 0 GPU).
   - (c) Then Qwen3-8B, the same harness as B1, about 10 GPU-h.
   - Arms: untrained, RLVR, TTRL, B2. Stop at 50 steps.
5. **Kill.** The covariance ratio of B2 is not above TTRL's in the stored screen, or the wrong-mode share is unchanged after training.

## B3 (Part B). Invariance reward across answer-preserving or answer-transforming instance views

1. **Method.** For each training problem, the model generates a re-parametrised view in which the answer transforms in a known way (unit rescale, permuted indices, LP dual where the optimum equals the primal). Reward = consistency of the answers across views after applying the known map. No gold and no checker are involved: consistency is between the model's own answers.
2. **Observation / gap.**
   - The same-view majority suffers correlated wrong answers (high q_w, A2 premise).
   - Gap: co-rewarding / cross-view consistency rewards exist (Co-rewarding, arXiv:2508.00410, unverified id). They use paraphrase views where errors stay correlated. Answer-**transforming** views with an exact map lower q_w by construction, and that has not been modelled.
3. **Model.**
   - Reward precision = p_a·p_b / (p_a·p_b + (1−p_a)(1−p_b)·q_w^cross).
   - Covariance ∝ (precision − ½). Prediction: q_w^cross ≤ ½·q_w^same, so the covariance ratio S/S(GOLD) is about 2× TTRL's.
4. **Pilot.**
   - (b) Measure q_w^cross with gpt-oss-20b on OR 300 (about 1 GPU-h).
   - (c) Then Qwen3-8B GRPO, about 12 GPU-h, with the same arms as B1.
   - Stop at 50 steps.
5. **Kill.** q_w^cross ≥ 0.8·q_w^same, or the view-generation failure rate exceeds 40%.

## B4 (Part B). RL the purchase decision itself: train a "continue/submit" head on a label-free VOI reward

1. **Method.**
   - The model emits a commit/re-solve token after each attempt. The reward is agreement with a K = 8 leave-one-out pseudo-consensus weighted by B2's posterior, minus λ·tokens.
   - λ is set to the U price (0.5 per ktok).
   - The point is to learn the pre-payment gate (C-0047) inside the policy.
2. **Observation / gap.**
   - E-0047: hand gates on length never buy on Euler and OR.
   - Gap: learned-stopping / budget-aware RL works use gold rewards (e.g. L1 / length-controlled RL, unverified ids). No-check versions were not found.
3. **Model.**
   - The optimal policy buys iff 100·p(1−p)(2r−1) > c. A learned head approximates a Bayes estimate of p(1−p).
   - Prediction: on held-out the policy sits on or above the GATE-NC frontier, with Euler +1 point at ≤ +3k tokens.
4. **Pilot (c).** gpt-oss-20b LoRA on the commit token only, about 8 GPU-h.
   - Arms: untrained, RLVR-gated (gold reward), TTRL, B4, plus Part A baselines ONE / ASC-2 / PHP / GATE-NC.
   - Stop at 50 steps.
5. **Kill.** The learned head's AUROC for mid-p, against stored p̂, is ≤ 0.6.

---

## Ranking (expected information per GPU-hour)

1. **A3** cross-trace likelihood selector: under 1 GPU-h, directly tests r, which bounds every Part A gate.
2. **A4** Bayesian VOI frontier: 0 GPU; gives the frontier and the baselines that A1–A3 feed into.
3. **B1 stored screen + B2 stored screen** (C-0081 ratios): 0 GPU, ranks the Part B rewards before any training. Then a B1 pilot at about 10 GPU-h.
4. **A2** decorrelated agreement: about 2 GPU-h; measures q_w, which is also the premise of B3.
5. **A1** prefix-probe gate: about 1 GPU-h.
6. **B2** training pilot: about 10 GPU-h.
7. **B3** invariance reward: 1 GPU-h q_w measurement, then 12 GPU-h.
8. **B4** learned purchase head: about 8 GPU-h, most dependent on the others.

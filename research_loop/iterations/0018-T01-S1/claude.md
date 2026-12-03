# S1 diagnose — Thread T01 (Part B: label-free reinforcement learning (RL) for math computation, standard no-check setting)

## Summary

I looked at the open Part B hypotheses from the iteration-15 synthesis, C-0071 to C-0078, against what the stored rows can actually support. I propose three diagnostics, ranked by information per GPU-hour. The top one costs 0 GPU-hours. It computes one quantity, the within-problem covariance between a label-free reward and recorded correctness, Cov_i(R, Y). In the simplest policy-gradient model this covariance is exactly the first-order change in accuracy. That single number separates the termination, wrong-mode, degenerate-answer and difficulty hypotheses on rows we already have [INFER]. The second proposal (about 6 GPU-h) checks whether that covariance predicts the real gradient alignment in the model we would train, gpt-oss-20b. The third (about 14 GPU-h, feasibility unknown) measures how much results vary between independent training runs. No proposed run has produced data yet, so how much each will tell us is my reasoning, not a measurement.

**Setting and part.** All three proposals are Part B in the standard no-check setting (iii). Gold labels are used only for offline evaluation and for the RL-with-gold-reward (RLVR) baseline reward.

**Feasibility facts I checked this session:**
- `poc/discord.py`, the E-0040 script that measured within-pair signal accuracy, reads these per-attempt fields: `out_tokens`, `calls`, `finish`, `correct`/answer. It reads them from `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` (MathConstruct, OWN-EF recipe) and `tirsub3_S0_*_medium_s{s}.jsonl` (Euler / OR) [OBS:poc/discord.py].
- MathConstruct OWN-EF rows store no tool outputs (`outs`), so provenance cannot be measured there [OBS:poc/discord.py].
- None of these files is in the local `results/` folder. They exist only on the gpu-server NAS mirror, so every analysis has to run through `python -m rloop job` on gpu-server [OBS:results/ listing; context/code_pointers.md].

---

## Shared model (used by all three proposals)

**The reward-weighted (replicator) update.** Take one problem i. Treat its attempt distribution q as the policy, and say a training step reweights q in proportion to a frozen reward R(a). Then, in continuous time, the change in accuracy is

  dE_q[Y]/dt = Cov_q(R, Y).   (replicator identity)  [INFER]

**What this gives for each reward:**
- **Gold reward (R = Y):** Cov = p_i(1 − p_i). It is always ≥ 0.
- **Pairwise-ranking reward with within-pair accuracy r_i** (for example, "the shorter attempt wins"): Cov = p_i(1 − p_i)(2r_i − 1) to first order. This recovers C-0070's p(1−p)(2r−1) form as a statement about covariance, not about selection [INFER].
- **TTRL-style majority reward (R = 1{a = mode}):**
  - If the mode is correct: Cov = p_i(1 − p_i) > 0.
  - If the mode is wrong, with modal mass q_m: Cov = −p_i·q_m < 0. This is C-0072's predicted negative drift [INFER].

**How this differs from C-0071's model.** C-0071's calibrated binary-logit model predicts a per-problem movement ∝ [p(1−p)]²(2ρ−1). The replicator model predicts ∝ Cov. The two models rank problems differently by difficulty, so Proposal 2 can tell them apart [INFER].

**Population-level quantity.** The target is S(R) = Σ_i Cov_i(R, Y)/n. It can be estimated from stored attempts without any training. It is a first-order quantity only. It ignores cross-problem interference in shared parameters (C-0074, parked) and anything beyond the first update step [INFER].

---

## Proposal 1 (rank 1): Frozen reward–correctness covariance census on stored attempts (0 GPU-h, CPU only)

**Targets.**
- C-0073: termination state explains the shorter-attempt signal.
- C-0072: wrong-mode reinforcement under a majority reward.
- C-0076: malformed-answer collisions get rewarded.
- C-0077: difficulty extremes leave little signal.
- C-0075: label or accounting artifacts. Gives a bound only.
- Prerequisite for C-0078 (training power) and C-0071 (reward transfer).

**Rows.**
- MathConstruct: 276 problems × 12 OWN-EF seeds, clustered by source problem.
- Euler: 170 problems × S0 seeds 1–6.
- These are inference samples from one recipe. They are not independent training runs, and the population is the stored panel only (rule 16).
- **Caveat on the model:** I have not confirmed which model generated the OWN-EF rows. If it was gpt-oss-120b while training uses 20b, the census describes the 120b sampling distribution. Proposal 2 covers that gap.

**What is measured.** Everything is per problem, then averaged over problems with a problem-clustered bootstrap (B = 20,000).

1. **Ĉov_i(R, Y)** for four frozen rewards:
   - GOLD: R = Y.
   - MAJ: TTRL-style majority. Leave-one-out mode over the other attempts, with answer normalization frozen in advance.
   - SHORT: a within-problem rank reward, R = 1 − rank(out_tokens)/(K − 1).
   - SHORT|FIN: SHORT computed only within finish-concordant strata.
2. **The termination decomposition (C-0073).**
   - Measure the shorter-attempt correctness rate within discordant pairs where **both** attempts have `finish == "submitted"` and equal truncation status. Compare it with pairs that differ in finish state.
   - Also measure the same rate within pairs matched on `calls` (±1).
3. **The wrong-mode share (C-0072).**
   - The fraction of problems where the MAJ mode is wrong and p_i > 0.
   - Their summed negative contribution, Σ_{wrong-mode} Ĉov_i.
4. **The degenerate share (C-0076).** The fraction of MAJ reward mass that goes to the empty/None/unparsable answer class after normalization. Report it both with and without a rule that excludes malformed answers.
5. **The difficulty mass (C-0077).** The distribution of p̂_i(1 − p̂_i). Report the share of S(GOLD) that comes from problems with p̂ ∈ (0.1, 0.9).
6. **Traces (rule 13).** For each reward, its covariance with `out_tokens`. This is the predicted first-order length drift, Cov(R, tokens), so we know whether a reward buys accuracy by changing token counts (rule 10).
7. **Grader audit first (rule 14).** Before any number is read as a reward property, Claude hand-audits the 30 problems with the largest |Ĉov_i(MAJ) − Ĉov_i(GOLD)| for gold or checker defects. MathConstruct has known statement/checker mismatches (E-0004 moved verifier AUROC from 0.44 to 0.83). The flipped-label share then bounds the C-0075 correction on S, using the C-0075 formula 100·ΔE[e].

**Predictions under each hypothesis.**

| Quantity | C-0073 true (termination explains shortness) | C-0071 residual signal true | C-0072 wrong-mode matters | C-0076 degenerate collisions | C-0077 difficulty-limited |
|---|---|---|---|---|---|
| Shorter-correct rate in finish-concordant pairs (MathConstruct) | interval contains 0.5 | interval wholly > 0.5 | — | — | — |
| S(SHORT\|FIN) / S(GOLD) | ≈ 0 | > 0, interval excludes 0 | — | — | — |
| S(MAJ) / S(GOLD) | — | — | well below 1; negative contribution from wrong-mode problems ≥ ⅓ of the positive part | degenerate class receives non-trivial reward mass; drops when malformed answers are excluded | — |
| Share of S(GOLD) from p̂ ∈ (0.1, 0.9) | — | — | — | — | small; most problems have p̂(1−p̂) ≈ 0 |

Under the null, each column predicts something different from the others. This experiment has no cell where every hypothesis predicts the same outcome. The table's thresholds (such as "≥ ⅓") are descriptive. The prereg must fix the decision thresholds before any rows are read [INFER].

**Known-answer test.** Build synthetic panels with the same shape (276 clusters × 12 attempts). Plant:
- r = 0.5 in finish-concordant pairs and r = 0.8 in discordant pairs (pure termination);
- 20% wrong-mode problems with q_m = 0.6;
- a 10% malformed class.

Pass means the estimator recovers the planted S values and rates inside their simultaneous intervals in ≥ 184/200 replicates. This is the same criterion E-0040 used.

**Power.** For the C-0073 endpoint, MDE ≈ 2.80·s_D/√n_disc. E-0040's interval [0.545, 0.770] on about 110 discordant MathConstruct problems implies s_D/√n ≈ 0.056 [INFER from OBS:knowledge/claims.jsonl C-0054]. That gives an MDE of about 0.16 for the unconditional rate. The finish-concordant subset is smaller, so its MDE is larger. If that subset falls below about 60 problems, the C-0073 cell is declared *imprecise in advance*, not falsified (rule 15). Cheapest check: count finish-concordant discordant pairs. This needs no labels beyond the ones already used.

**Cost.** 0 GPU-h, under 1 CPU-hour on gpu-server.

**What each outcome changes.**
- **C-0073 survives** (the matched rate ≈ 0.5): the shorter-attempt reward is a termination proxy. Rewarding it would train early stopping, not better computation. C-0071 is then weakened for SHORT, and Part B's reward candidates shrink to agreement-type rewards.
- **C-0073 falsified:** SHORT|FIN becomes a live candidate reward.
- **The wrong-mode share is large:** C-0072 moves from hypothesis to observation. TTRL's expected first-order gain is bounded by S(MAJ).
- **Next stage:** S2/S3, with a reward chosen by measured S(R)/S(GOLD) instead of by within-pair r. It also gives the effect size that C-0078's power calculation needs.

---

## Proposal 2 (rank 2): Does the census predict real gradient alignment in gpt-oss-20b? (about 6 GPU-h)

**Targets.** C-0071 (the replicator model vs the [p(1−p)]² logit model), C-0074 (cross-problem interference, parked; measured incidentally), and the transfer from the 120b rows to 20b.

**Setup.**
- 80 MathConstruct problems, stratified by p̂ from Proposal 1.
- gpt-oss-20b, K = 16 on-policy samples per problem, at the same recipe and budget.
- For each reward R ∈ {GOLD, MAJ, SHORT|FIN}: compute the LoRA policy gradient g_R from the same initialization.
- Separately compute the correctness gradient g_Y on held-out attempts, using teacher-forced log-probs (no new sampling).
- Measure:
  - per-problem alignment a_i = g_Y,i · g_R;
  - aggregate alignment g_Y · g_R;
  - the cross-problem part, aggregate minus the sum of diagonal terms.

**Predictions.**

| | Replicator model | Logit model (C-0071) | C-0074 interference |
|---|---|---|---|
| a_i vs Ĉov_i | linear, slope > 0 | ∝ [p(1−p)]²(2ρ−1): falls off faster at extreme p | diagonal positive |
| Aggregate sign | same as S(R) | same | ≤ 0 even when S(R) > 0 |

**Sanity check.** With R = GOLD, a_i must be > 0 on ≥ 90% of problems where 0 < p̂ < 1. If it is not, the gradient pipeline is broken.

**MDE.** Fixed from Proposal 1's s_D before the run, with n = 80. If Proposal 1 shows S(R) is too small to detect at n = 80, this run is not done (rule 11).

**Cost.** About 4 GPU-h for sampling and about 2 GPU-h for gradients. Feasibility unknown: whether gpt-oss-20b LoRA backward fits on one gpu-server GPU. The cheapest check is a single-problem smoke job.

**Outcomes.**
- **Slope > 0 and the aggregate keeps its sign:** a short RL PoC is justified (S3), with a predicted effect.
- **Aggregate ≤ 0:** un-park C-0074, and RL with this reward is dead at first order.

---

## Proposal 3 (rank 3): Variance between independent training runs (about 14 GPU-h)

**Target.** C-0078 (training underpower). Stored inference seeds cannot estimate this variance.

**Setup.**
- Two arms, GOLD (RLVR) and MAJ (TTRL-style).
- Two independent seeds per arm.
- gpt-oss-20b LoRA, 50 steps on the same 80 problems.
- Evaluate every run on 200 held-out problems × 4 samples, recording accuracy and tokens.

**What is measured.** The between-run variance σ²_run of the paired endpoint, set against the per-problem variance.

**Predictions.**
- **C-0078 true:** 2.80·√(σ²_run/m + s_D²/n) exceeds the effect predicted from S(R).
- **C-0078 false:** it falls below that predicted effect.

**Sanity check.** At step 0, the untrained runs must match each other within sampling noise.

**Cost and timing.** About 14 GPU-h, close to the 16 GPU-h cap. Throughput has not been measured. Run this only after Proposals 1 and 2 show a predicted effect worth powering.

---

## Why the top proposal beats the others

- **It is the cheapest.** Proposal 1 costs 0 GPU-hours.
- **It separates every hypothesis.** It speaks to five of the six focus claims with outcomes that differ between them.
- **It feeds the other two.** It supplies the effect size that Proposals 2 and 3 need before their power gate (rule 11) can even be computed.
- **It avoids the past failure mode.** It reuses the E-0040 code path, fields and known-answer test, so it can be executed as written. Four earlier S1 iterations failed to lock for exactly this reason.
- **Its main risk is narrow.** The risk is infeasibility (a missing `finish` variety, or too few finish-concordant pairs), and that risk is declared in advance as "imprecise", not as a negative result.

**Parking lot.** The TTRL original paper is an unverified recollection (I believe it is arXiv:2504.16084). It must be located and verified before it is cited as the baseline.
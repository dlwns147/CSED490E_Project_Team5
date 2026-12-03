# S1 diagnose, iteration 10: proposals to tell C-0046 apart from C-0047, check C-0048 first, and fix the difficulty model in the no-check setting

**Summary.** I read the charter, directives, ledger, graveyard, the iteration-9 synthesis, and the E-0040, E-0042 and E-0045 records in `docs/prereg/PREREG_DIFF.md`. The open question that best separates the remaining hypotheses in the standard no-check setting is this: does information that exists *before* buying a second attempt pick out the problems where that attempt pays? C-0046 (the value of attempt 2 is 100·p(1−p)(2r−1) − c, an inverted U in difficulty p) and C-0047 (the useful information only arrives after paying) give opposite answers. All three proposals below use only stored rows and 0 GPU-h. Each produces a number that can kill one side. I am fairly confident about the design logic. I am not confident about power, because the per-problem variance on these exact estimands has not been computed. The cheapest check is a single stored-row pass, specified below, run before locking.

All proposals are in setting (iii), no check. None of them uses an external checker, a self-built test or a grader at decision time. Recorded labels are used only to score.

---

## Proposal 1 (top): a gate ladder that compares oracle difficulty with pre-payment information (targets C-0046, C-0047, C-0055)

### 1. Target
- **C-0046** (difficulty-band gate value): a gate that buys attempt 2 only where p(1−p) is large is worth at most G_band = E[(100·p(1−p)(2r−1) − c)₊]. Here p is the per-problem success probability, r the within-pair selector accuracy, and c the cost of the second attempt in U. U is utility: 100·accuracy − 0.5·thousands of tokens.
- **C-0047** (information arrives too late): A_early = E[(E[V | F1])₊] is small even though the K=2 hindsight headroom H₂ is large. Here V = 100(1−Y₁)Y₂ − c₂ is the value of buying attempt 2, and F1 is the information available after attempt 1.
- **C-0055** (the open accounting question about a submitted-status acquisition ceiling): this generalises its partition.

The E-0042 numbers (silent-failure share, OR 1.66–2.98 U interval) suggest these quantities sit near the 2 U decision line, so they need to be measured, not argued [OBS:PREREG_DIFF.md E-0042].

### 2. What is measured
All measurements are on stored panels: Euler (170 problems, S0 seeds 1–6), MathConstruct OWN-EF (276 instances, seeds 1–12) and OR (2,596 problems). Every ordered seed pair is used and averaged within the problem. I compute three nested ceilings over ONE (keep attempt 1), plus one achievable gate.

| Rung | Quantity | Information used |
|---|---|---|
| R0 | H₂ = E[V₊] | Full hindsight. Reproduces E-0035 as a sanity anchor. |
| R1 | G_p = E[(E[V \| p̂])₊] with leave-pair-out p̂ | Oracle difficulty: p̂ is estimated from the *other* seeds and shrunk with an empirical-Bayes beta-binomial fit. Unavailable at deployment; it is the C-0046 ceiling. |
| R2 | A_Z = Σ_z P(z)·(E[V \| z])₊, cross-fitted over 5 problem folds | A finite F1 partition frozen a priori: finish reason (normal/other) × own-code provenance (yes/no/not stored) × attempt-1 token tercile, plus DeepConf tail-confidence tercile where logprobs are stored (Euler CONF-E2 seeds only). |
| R3 | Same partition, sign rule fitted on training folds and applied on held-out folds | The achievable no-check gate. Lower bound on A_Z. |

Traces are reported for each cell: finish reasons, the truncation rate (E-0042 found 4/1,020 on Euler and 10 on MathConstruct), the code-cut rate at 3,000 characters, and token quantiles. Accuracy alone is not enough.

**The key derived quantity:** the C-0046 model predicts that the rescue mass P(Y₁=0, Y₂=1 | p̂) follows p(1−p), an inverted U. The conditional rate P(Y₂=1 | Y₁=0, p̂) should rise with p and stay about equal to p under conditional independence. Both are plotted with intervals. The registered test is a fitted quadratic coefficient on p̂, with its CI, not a visual reading.

### 3. Predictions

| Outcome | C-0046 true, F1 informative | C-0047 true | Difficulty gate dead (U-shaped p, C-0046 bound < 2) | C-0048 inflation dominates |
|---|---|---|---|---|
| G_p (R1) | ≥ 2 U | ≥ 2 U | < 2 U | ≥ 2 U recorded, < 2 U after the E-0042 audit corrections |
| A_Z (R2) | ≈ G_p (ratio ≥ 0.5) | ≪ G_p (ratio < 0.25, A_Z < 1 U) | < 2 U | shrinks with G_p |
| Rescue mass vs p̂ | inverted U, quadratic coefficient < 0 | inverted U | inverted U but small mass in the band | — |
| P(Y₂=1 \| Y₁=0, p̂) | ≈ p̂ | ≈ p̂ | ≈ p̂ | — |

The hypotheses predict different values in at least two rows, so the experiment discriminates. If rescue mass is monotone in p̂, or P(Y₂=1 | Y₁=0, p̂) is far above p̂, conditional independence fails. Both C-0046's bound and its G_band formula are then wrong, and the result says why [INFER].

### 4. Smallest setup
- Stored rows only.
- Loader conventions come from `poc/headroom.py` (E-0035, audited) and `poc/discord.py` (E-0040, audited), reused unchanged.
- New code: one script, `poc/gate_ladder.py`, run through `python -m rloop job` as required by the 12-02 directive.
- Comparators are fixed now: ONE (primary) and ASC-2 (secondary, triple-averaged as in iteration 9). PHP is reported on Euler only, where it is stored (E-0001/E-0026). No MathConstraint PHP is substituted for MathConstruct.
- Inference: 20,000 bootstrap resamples, clustered by problem (by source prefix on MathConstruct), with Holm correction across 3 families.

**Power gate, computed before locking.** MDE = 2.80·SE_cluster for A_Z − ONE on each family. E-0042's similar silent-checker estimand had MDE 1.62 U on Euler, 1.97 U on MathConstruct, and passed on OR [OBS:E-0042]. So I expect:
- OR adequately powered;
- Euler and MathConstruct borderline, with a 1 U resolution gate.

If MDE > 1.5 U on a family, that family is reported as descriptive only and the decision rests on the other families. MathConstruct's 12 seeds give 132 ordered pairs per instance, which should shrink the within-problem variance. Whether they shrink the cluster SE is **unknown — cheapest check:** compute SE_cluster on R0 (already reproducible, about 1 CPU-min).

### 5. Known-answer test
A synthetic population of 300 problems with p ~ Beta(0.3, 0.3) (U-shaped, the E-0012 plain beta-binomial form) and conditionally independent attempts:
- **(a) Difficulty partition:** plant an F1 cell that equals the true band p ∈ (0.3, 0.7). A_Z must recover the analytic G_band within its interval.
- **(b) Noise partition:** plant a pure-noise F1. A_Z after cross-fitting must contain 0, which checks that cross-fitting removes optimism.
- **(c) Shrinkage:** leave-pair-out p̂ with m = 4 (Euler) and m = 10 (MathConstruct) other seeds must recover G_p within ±0.5 U after shrinkage.

### 6. Cost
0 GPU-h, at most 2 CPU-h.

### 7. Ledger consequences
- **G_p < 2 on every powered family:** C-0046's difficulty band cannot pay in the no-check setting. Pre-payment gating is closed as a method direction (park C-0047's gate branch). Next is S2: the no-check method must change the selection, raising r, rather than the acquisition.
- **G_p ≥ 2 and A_Z/G_p < 0.25:** C-0047 is supported on stored F1 features. Next is S3: a hypothesis about a *new* pre-payment observable, for example a short partial-trace probe, priced by its tokens.
- **A_Z ≥ 2 with a cross-fitted R3 lower bound > 0:** this is the first no-check gate candidate. Next is S3 → S4: a prospective head-to-head against PHP, ASC-2, ONE and PROV2 / CONF-TAIL on fresh seeds.

---

## Proposal 2: a discordant vs concordant evaluation audit, contribution-weighted (targets C-0048)

### 1. Target
**C-0048** (recorded grades or costs are wrong, and hindsight selection preferentially picks the misgraded attempts). The evidence so far is targeted: in the E-0042 audit, 12 of the 30 largest OR contributions had defective or ill-posed gold, 4 of 30 on MathConstruct were valid constructions rejected for a missing `\begin{array}` wrapper, and 3 of 30 on Euler were correct answers rejected because the exponent carried a "+" (pe776) [OBS:E-0042 audit]. A targeted sample is not a rate, and Proposal 1's 2 U decisions are exactly the size this could move.

### 2. What is measured
- A blinded defect rate in a random sample of discordant pairs (one attempt graded right) and concordant pairs (both graded right, or both wrong).
- The **contribution-weighted correction** ΔU = 100·E[e_π − e_b] + 0.5·E[m_π − m_b], where e is the misgrading indicator and m is uncharged tokens, applied to H₂, G_p and A_Z.
- Same-normalised-answer discordant pairs: enumerated by a deterministic script.

### 3. Predictions

| | C-0048 true | C-0048 false |
|---|---|---|
| Discordant defect rate − concordant defect rate | > 0, with the CI excluding 0 on OR | ≤ 0 or CI containing 0 |
| Same-answer discordant pairs | > 0 | 0 |
| Corrected H₂ and G_p | fall by ≥ 1 U on at least one family | change < 0.5 U |
| Within-pair r_obs vs corrected r* | r_obs = 0.5 + (1−2δ)(r*−0.5): corrected r* is higher | r_obs ≈ r* |

### 4. Setup
- 40 discordant and 40 concordant pairs per family, chosen by SHA-256 of `audit-v1|family|problem` (seeded, not chosen by eye).
- Claude labels with the grade hidden; Codex reviews the labels only.
- 10 planted grader errors per family are mixed in.
- The script for same-answer pairs needs no labels.

### 5. Known-answer test
All 10 planted errors per family must be flagged; at most 1 miss is allowed per family. Reproducing the 3 known pe776 cases is a fixed positive control.

### 6. Cost
0 GPU-h, about 0.5 CPU-h, plus labelling time (240 pairs).

### 7. Ledger consequences
- C-0048 becomes supported or refuted with a rate.
- Proposal 1's rungs are recomputed under the corrected labels.
- If OR's corrected silent headroom falls below 2 U, OR is dropped as a method-evaluation family until the gold is repaired. This is consistent with charter §6: evaluation defects carry much of the signal.

---

## Proposal 3: is the difficulty distribution identifiable at 12 seeds? (targets C-0046's input; this is a graveyard G-0005 revival)

### 1. Target
- C-0046's G_band depends on the mass of the difficulty distribution near p ≈ 0 and p ≈ 1.
- G-0005 (the zero-inflated vs plain beta-binomial failure model) was buried because 3 seeds could not separate the two fits.
- Its revive_if condition reads: "≥ 12 seeds on a family let the refit bootstrap separate ZIBB from BB."
- MathConstruct OWN-EF has 12 stored seeds on 276 instances [OBS:prev/synthesis.md; claims C-0056], so the precondition for a revival test holds. I am **not** claiming separation; that is what this proposal measures.

### 2. What is measured
- The likelihood-ratio statistic of ZIBB vs BB under the registered refit bootstrap (`poc/theory_fit.py`, BOOT=refit), on MathConstruct with 12 seeds and on Euler with 6 seeds as a contrast.
- The implied G_band under each fit at the measured r (0.66 for "shorter" on MathConstruct, from E-0040) and the measured c.
- A conditional-independence test: the observed variance of the per-problem success count compared with the beta-binomial prediction across all 12 seeds (the C-0052 lineage concern; the attempts are independent seeds without lineage fields, per E-0042).

### 3. Predictions

| | ZIBB (unreachable mass) | Plain BB |
|---|---|---|
| Refit-bootstrap LR at 12 seeds | rejects BB | does not reject |
| G_band (MathConstruct) | lower: mass sits at p=0, where nothing can be rescued | higher |
| Effect on Proposal 1 | G_p should fall below the BB-based G_band | G_p ≈ BB G_band |

### 4–6. Setup, test and cost
- **Known-answer test:** data simulated from ZIBB with a 15% zero atom at 12 seeds must be rejected as BB in ≥ 80% of 200 simulations; data simulated from plain BB must be rejected in ≤ 5%.
- **Cost:** 0 GPU-h, at most 1 CPU-h.

### 7. Ledger consequences
- If the fits separate: G-0005 is revived with its revive_if met, C-0046's model is replaced by a ZIBB-based bound, and Proposal 1's R1 rung is cross-checked against the analytic value.
- If they do not separate at 12 seeds: G-0005 stays buried with a stronger reason, and future proposals stop citing "U-shaped difficulty" as a mechanism.

---

## Why the top proposal beats the others

Proposal 1 is the only one whose outcome decides what the no-check method PoC should be, which the 12-02 directive requires next:
- If pre-payment information can locate the problems where a second attempt pays, the method is a gate.
- If it cannot, gating is closed and the method has to change selection accuracy r.

Today the project cannot choose between those two method classes, and each wrong choice has already cost an iteration (E-0040 and E-0045). Proposal 1 reuses two audited loaders, costs 0 GPU-h and at most 2 CPU-h, and has a known-answer test that checks the cross-fitting optimism, the main way this kind of ceiling misleads.

Proposals 2 and 3 are cheaper per item but only correct Proposal 1's inputs: the labels (2) and the difficulty prior (3). I would run Proposal 2's script-only part (counting same-answer discordant pairs) in the same job as Proposal 1, because it needs no labelling and guards the 2 U boundary.

**Not known yet:** whether Euler and MathConstruct clear the 1.5 U MDE gate on A_Z. The cheapest check is computing SE_cluster for the R0 rung on the stored panels, which takes minutes, before locking.

**Parking lot (out of S1 scope):** the prospective no-check method PoC itself, which is deferred until Proposal 1 decides between a gating method and a selection method.
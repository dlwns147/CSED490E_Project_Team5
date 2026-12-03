# S1 — Diagnose, iteration 5 (Claude)

Focus: C-0034, C-0035, C-0029, C-0042. I propose no methods. All three designs are diagnostics. P1 and P2 use stored rows only and need 0 GPU-h.

## 0. What the record already implies (no new runs needed)

1. **The K=2 headroom is entirely "rescue" headroom.** For a prefix oracle against ONE, the identity is H₂ = E[(1−y₁)·y₂·(100 − 0.5·t₂/1000)]. So all of it comes from problems where attempt 1 is wrong and attempt 2 is right. [INFER from the definition in poc/headroom.py] The rescue mass is pass@2 − pass@1 = 7.6 / 2.9 / 6.7 points on Euler / OR / MathConstruct. [OBS:E-0035]
2. **Part of the K=3 "headroom" comes from a weak comparator.**
   - In E-0035's own tuples, ONE beats ASC-2 by +4.45 U on Euler (46.22 vs 41.77) and +3.47 U on MathConstruct (77.61 vs 74.14). On OR the two are equal (−0.12). [OBS:E-0035 results.md, descriptive point values without CIs]
   - Measured against the stronger fixed policy in the same class, the K=3 headroom is O₃ − ONE ≈ 9.85 / 4.01 / 8.84 U, not 14.30 / 3.89 / 12.32. [INFER]
   - C-0042's K=3 cells should be read with this in mind. ONE alone already captures part of what they show.
3. **Lemma (difficulty-only null).** Assume three things:
   - attempts (x_j, y_j) are i.i.d. given the problem;
   - each trace signal is independent of correctness given the problem (x ⟂ y | problem), so the signal carries only difficulty information;
   - the policy draws attempt 2 when a gate g(x₁) says so, then returns the attempt chosen by a selector s(x₁, x₂).

   Then P(y₁=0, y₂=1 | g=1, problem) = P(y₁=1, y₂=0 | g=1, problem) = p(1−p). Also, the probability that s picks attempt 2 does not depend on which attempt is right. So every such policy has correctness gain exactly 0 over ONE, and its utility is ≤ ONE. [INFER, proof in one line]
   - Consequence: any K=2 headroom that a policy can actually capture must come from **within-problem** information.
   - This fits the record's split: pooled AUROC of free signals is 0.77–0.80, but the within-pair rate is only 0.47–0.62. [OBS:docs/prereg/PREREG_DIFF.md l.1875–1886]
4. **Without a gate, selection cannot convert the headroom.** Take a static S₂ selector with within-pair accuracy r. Its gain over ONE is G(r) = 100·P₀₁·(2r−1) − c̄, where c̄ is the price of attempt 2.
   - The bar of +2.0 U needs r ≥ **0.979** (Euler), **0.952** (OR), **0.843** (MathConstruct). [INFER from E-0035 pass@k and U(ONE)]
   - Every selector measured so far is below these values:
     - free stored signals: ≤ 0.62;
     - tail confidence on Euler: 0.70–0.79;
     - paid code-running judge: 0.76. [OBS:PREREG_DIFF l.1902–1910]
   - The question that remains open is whether **gating** can lower the required r enough to reach the selectors we have. Nobody has measured this. P1 does.

---

## P1 (top). Rescue identification: gate asymmetry, the gated break-even r*, and measured selector r on the E-0035 populations

**1. Targets.**
- Discriminates C-0034 from C-0035 at K=2.
- Answers C-0029 in decision form: does provenance carry within-problem information beyond difficulty?
- Proposes **C-0043** (the lemma above, with its premise tested below).

**2. Model and measured quantities.**

Exact decomposition. Take any K=2 policy (g, s) and let C be the set of problems where it draws attempt 2. Then:

 Gain(g, s) = π_C · [100·(a·r₀₁ − b·(1 − r₁₀)) − c_C]

The terms are:
- π_C: the fraction of problems in C;
- a = P(y₁=0, y₂=1 | C), the rescue rate;
- b = P(y₁=1, y₂=0 | C), the harm rate;
- r₀₁ = P(s keeps attempt 2 | 01, C) and r₁₀ = P(s keeps attempt 1 | 10, C);
- c_C: the mean price of attempt 2 on C.

Measured per family, over all ordered seed pairs of the frozen E-0035 rows (Euler 170×6, OR 2,596×3, MathConstruct 276×12):

- (i) **Gate asymmetry** A_g = a − b. The lemma predicts A_g = 0 under the difficulty-only null.
- (ii) **Gate ceiling** Γ_f = max_g π_C·(100a − c_C). This assumes a perfect selector, so it is a bound, not a method.
- (iii) **Gated break-even** r*_f = min_g (2/π_C + c_C + 100b) / (100(a+b)). This is the symmetric-selector accuracy needed to reach +2.0 U.
- (iv) **Measured r₀₁ and r₁₀** on C for each frozen selector.

Frozen inputs:
- **Gate signals** (on attempt 1; the "suspect" direction is fixed a priori):
  - log out_tokens (longer = suspect);
  - provenance flag (final value not found in the session's tool output; definition from host/collab/data/provx.py, E-0017; outputs are truncated at 300 chars, so "not computed" is over-counted);
  - no submission / finish ≠ submitted;
  - tool calls;
  - tool timeout seen.
- **Gate thresholds:** training-fold quantile q ∈ {0.1,…,0.9}.
- **Selectors:** PROV2-style replace (keep attempt 2 unless it is also flagged); fewer tokens; submitted over not submitted; the oracle (for the ceiling only).
- **Cross-fit:** two folds split by crc32(problem id) parity. Gate selection is repeated inside every bootstrap replicate, as C-0034's notes require.
- **Inference:** percentile bootstrap, B = 20,000, clustered by problem (MathConstruct by source problem), simultaneous quantiles at 0.05/12.

Traces (rule 13):
- per-family finish-reason and zero-token counts (5 such rows on MathConstruct);
- the share of the gate that comes from truncation or no-submission.

U uses out_tokens exactly as E-0035 does. Tool and prefill tokens are not charged, as in E-0035, and this is stated as a limitation.

Secondary (descriptive, different population): rows that store tail confidence.
- tirdis2, Euler seeds 14–17;
- CONF-MC/JUDGE, MathConstruct seeds 5–8.

Cheapest preliminary check: read their row keys to see whether outputs are stored, i.e. whether provenance can be computed there.

**3. Predictions.**

| Quantity | Difficulty-only null (strong C-0034) | C-0034 (information exists but is insufficient) | C-0035 |
|---|---|---|---|
| A_g for the provenance / no-submission gate | CI covers 0 | LCL > 0 | LCL > 0 |
| Γ_f | may still exceed 2 (it uses an oracle selector) | any value | LCL > 2 |
| Measured r on C vs r*_f | r ≈ 0.5 ≪ r* | r > 0.5 but UCL(Gain) < 2.0 | Gain LCL > 0 with point ≥ 2.0 on ≥ 2 families |

Rough expectation [SPEC], based on E-0017 (not computed → 24% right vs 74%) and PROV2 ≈ +1.2 U (CONF-E2):
- On Euler, the PROV gate has π_C ≈ 0.35, a ≈ 0.2, b ≈ 0.03, which puts **r* near 0.7**. That is far below the static 0.98, and it sits exactly where tail confidence lies (0.70–0.79). So the outcome is genuinely uncertain.
- On OR, the rescue mass is small (2.9 points), so I expect r* to stay > 0.9.

**4. Smallest setup.**
- One script that reuses headroom.load()'s row reading, extended to carry the signal fields.
- No model calls.
- Runtime: minutes of CPU.

**5. Known-answer checks.** All must pass before run().
- **(a) Exact identity on real rows.** With gate x₁ := y₁ and the oracle selector, Gain must equal E[(1−y₁)(100y₂ − 0.5t₂/1000)], computed by an independent vectorised formula, to within 1e-9.
- **(b) Real-data null.**
  - The gate is a pure-difficulty signal built from *other* seeds: d_i = mean correctness over seeds outside the pair. On OR (3 seeds) this is a single seed.
  - Under exchangeability (C-0038), A_g must have a CI covering 0 and r a CI covering 0.5.
  - If this fails, the lemma's premise fails, and that is itself a finding against C-0038.
- **(c) Synthetic test.**
  - Plant a Thurstone selector with r = 0.75 and a gate asymmetry of 0.05.
  - The procedure must recover both jointly in ≥ 184 of 200 replicates.

**MDE (rule 11).**
- MDE ≈ 2.80·s_D/√n, with s_D taken from E-0035's per-problem H₂(i). That quantity has already been read and is conservative, since |Gain_i| is bounded by the oracle's range.
- Guesses [SPEC]: about 1.9 U on Euler, about 1.4 U on MathConstruct, about 0.25 U on OR.
- If the computed Euler MDE is > 2.0, the Euler cell is diagnostic-only. That decision is fixed in advance.

**6. Cost.** 0 GPU-h; under 1 CPU-h.

**7. Ledger and next stage.**

| Outcome | Change | Next |
|---|---|---|
| Null check (b) passes | C-0043 → supported (scoped to K=2, these populations) | — |
| UCL(Gain) < 2 for every frozen (g, s), with r*_f reported | C-0034 supported for (family, K=2, frozen free-signal family). r*_f is recorded as the quantitative gap: "within-problem selectors with r ≥ r*_f" | S2 (gap: which information sources reach r*) |
| Gain point ≥ 2, LCL > 0 on ≥ 2 families | C-0035 provisionally supported in-sample only (stored rows chose the gate) | S3 → S6, with a prospective lock on fresh seeds |
| A_g > 0 for the provenance gate | C-0029 answered positively, in decision terms | — |

---

## P2. Rule-14 audit of the rescue events behind E-0035's headroom

**1. Targets.** C-0042's recorded-label scope, which decides whether C-0033's correct-evaluation version holds. It also gates how P1's OR and MathConstruct cells are read.

**2. Measured quantity.**
- φ_f = the fraction of recorded discordant problems whose truth labels (from the statement, independent of gold and grader) are not truly discordant.
- φ′_f = the fraction of recorded concordant-wrong problems that hide a true rescue.
- From these, the corrected H₂ and H₃. This is a stratified estimate, because O₂ − ONE ≡ 0 on concordant problems.

Break-even φ*_f = 1 − 2.0/H₂ (assuming no hidden rescues):
- **OR 0.30**;
- MathConstruct 0.69;
- Euler 0.72.

Prior defect rates [OBS:E-0005, E-0006]: 20 of 40 sampled OR wrong answers were gold or grader defects. On MathConstruct, statement/checker mismatches were found (E-0004).

**3. Predictions.**

| Hypothesis | OR φ | Corrected H₂ (OR) |
|---|---|---|
| Headroom real | ≤ 0.15 | LCL > 2.0 |
| Headroom partly a grading artefact | ≥ 0.45 | UCL < 2.0, so OR leaves the identification question |

**4. Setup.**
- Before reading anything, fix a seeded manifest:
  - OR: 120 discordant, 40 concordant-wrong, 20 concordant-right problems;
  - MathConstruct: 30 discordant, 15 concordant-wrong (constructions checked with Claude-written code);
  - Euler: 20 discordant (control, expected φ ≈ 0).
- Labelling is blind: the labeller does not see the stored grade or gold, and attempt order is randomised.
- Claude does the labelling. Labelling is an experiment, so per rule 9 Claude does it, not Codex.

**5. Known-answer checks.**
- 10 planted pairs with known equivalence (for example 1/2 vs 0.5, unit variants), plus 10 of E-0006's already-labelled items, blinded.
- Pass requires ≥ 9/10 on each set. The E-0006 items test the labeller's consistency, not its accuracy.

**6. Cost.** 0 GPU-h; about 8 h of Claude labelling.

**7. Ledger and next stage.**
- New observation claim C-0044 (φ_f per family).
- If OR's UCL < 2.0: the OR cells of C-0042 are recorded as grader-dependent; C-0033's OR cell moves toward "no useful headroom"; P1's OR result becomes moot.
- Next stage: S2 or S3, together with P1.

---

## P3. When does within-problem information appear inside a trace? (GPU)

**1. Target.** The open question of which stopping classes can exist at all: stopping *within* an attempt, versus redrawing.
- The lemma implies that difficulty-only signals can pay only through the cost channel (abandoning a problem), while a restart needs within-problem information.
- Closest work: DeepConf's online mode already stops low-confidence traces during generation [FACT:arXiv:2508.15260]. It does not separate difficulty information from within-problem information over time, and it does not price that split under U.

**2. Measured quantity.**
- r(T): the within-pair tail-confidence rate at token T ∈ {1k, 2k, 4k, 8k, end}.
- The priced abort value: V(T) = 0.5/1000·E[(t − T)⁺·1{abort, wrong}] − 100·P(abort ∧ correct).

**3. Predictions.**

| Hypothesis | r(4k) | r(end) |
|---|---|---|
| H_early: the algorithm choice decides correctness (EUL-T600) | ≥ 0.65 | ≈ 0.75 |
| H_late: failures appear at the final answer (copying or fabrication) | ≈ 0.5 | 0.70–0.79 |

**4. Setup.**
- Euler 170 × 4 new seeds.
- LPSession extended to store per-512-token confidence and the token positions of tool calls.

**5. Known-answer checks.**
- The end-of-series value must reproduce the stored tail_conf summary exactly.
- A synthetic change point must be recovered.

**6. Power and cost.**
- About 60 mixed problems → MDE ≈ 0.11 in r [SPEC]. That is enough to separate the two rows above.
- About 6–8 GPU-h [SPEC], under the 16 GPU-h cap.

**7. Next stage.** The outcome would add C-0045 and steer S3 toward either in-trace stopping or between-attempt stopping.

---

## Why the top proposal beats the others

- **P1 needs 0 GPU and minutes of CPU, and it is the only one that decides the focus claims directly.**
  - The lemma turns the vague "which signals identify headroom" into two testable observables: gate asymmetry, and selector r measured against a derived r*.
  - It carries a real-data null that also tests C-0038.
  - The decisive number (gated r* ≈ 0.7 against r ≈ 0.70–0.79 on Euler) is genuinely uncertain, so the expected information gain is high.
- **P2 is equally cheap, but it is decisive mainly for OR**, the one family where φ* = 0.30 is within reach. It should run alongside P1 rather than before it, because Euler, P1's cleanest family, is not exposed to grading defects.
- **P3 costs GPU and asks about a stopping class that P1 has not yet shown to be needed.** Run it only if P1 finds Γ_f > 2 but available r < r*_f.

## Parking lot
- Abandon-only headroom: abort wrong attempts at T = 0. This lies outside the O_K definition, and the closest work, arXiv:2611.06372, was located in this session but its claims were not read.

Sources:
- [Give Up to Get More (arXiv:2611.06372)](https://arxiv.org/pdf/2611.06372)
- [Deep Think with Confidence (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260)
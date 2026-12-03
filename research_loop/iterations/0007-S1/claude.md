# S1 Diagnose, iteration 7: proposals

**Inputs read:** CHARTER, directives (the newest line is the operator's 12-02 E-0040 directive), STATE, claims (C-0001…C-0054), graveyard (G-0001…G-0011), refs and matrix, and PROCESS. As data I also read E-0035/E-0040 `results.md` and `prereg.md`, `poc/discord.py` (row loading), `poc/tir_submit.py` (what a stored row keeps) and PREREG_DIFF (PROV2, GATE-J, OWN-EF).

**Tension resolved up front.** The 12-02 directive asks for *methods* of two kinds: (a) checking signals with r near 1, and (b) pre-payment gates that find mid-p problems. S1 forbids proposing methods. I therefore propose diagnostics that **measure the parameters of the directive's C-0046-form model**. They decide, before any method is built, whether class (a) or (b) can clear 2.0 U on each family, and against which comparator. No method claims are made here.

---

## 0. The shared model and what the stored numbers already imply

**Single-attempt checker model.** This extends C-0046 from a pairwise selector to a per-attempt verdict.
- Attempt 1 of problem i is checked at cost c_v. If the verdict is *flag*, attempt 2 is bought at cost c₂ and replaces attempt 1.
- t = P(flag | wrong), f = P(flag | right), J = t − f.
- Assumptions: i.i.d. attempts given p_i, and a verdict that is independent of attempt 2 given (Y₁, p).

Under those assumptions:

  ΔU(CR₂ − ONE) = 100·E[p(1−p)]·J − c_v − c₂·E[flag]  `[INFER]`

For a binary verdict, the pairwise accuracy is r = ½ + J/2, so J = 2r − 1. This is the (2r−1) factor of C-0046 `[INFER]`.

**Plug-ins from audited E-0035.** Under i.i.d. attempts, pass@2 − pass@1 = E[p(1−p)]. The per-attempt cost is c₁ = pass@1 − U(ONE). Values are from `[OBS:E-0035]`; the arithmetic is `[INFER]`, with ±0.1 U rounding error.

| Family | E[p(1−p)] | c per attempt | Slack for c_v at J = 1 to reach 2.0 U | J* needed at c_v = 2 U (4 ktok) | MDE of a K=2 U contrast† |
|---|---|---|---|---|---|
| Euler | 0.076 | 5.28 U (10.6 ktok) | 3.0 U (≈ 6 ktok) | ≈ 0.86 | ≈ 2.2 U |
| OR | 0.029 | 0.62 U (1.2 ktok) | 0.8 U (≈ 1.6 ktok) | > 1 (infeasible) | ≈ 0.5 U |
| MathConstruct | 0.067 | 2.59 U (5.2 ktok) | 4.2 U (≈ 8 ktok) | ≈ 0.67 | ≈ 2.4 U |

† SE is backed out of E-0035's simultaneous K=2 intervals (z ≈ 2.64), and MDE = 2.80·SE. It is a proxy `[INFER]` and is recomputed from stored rows before any run.

**Three consequences** `[INFER]`:
1. On OR, no checker class can pay 2 U unless it is nearly perfect and costs at most about one attempt.
2. The LLM judge measured on MathConstruct has r ≈ 0.76, so J ≈ 0.52, which is below J* ≈ 0.67. This is consistent with JUDGE-MC2 at −1.70 U `[OBS:PREREG_DIFF.md, C-0032]`.
3. On Euler, the *visible* failure stratum already has a free, high-precision detector:
   - PROV2 flagged→wrong precision is 91–96%, and PROV2 − ONE is +1.93 U [+0.15, +3.81] (pre-loop and unaudited) `[OBS:docs/prereg/PREREG_DIFF.md:1511-1512]`.
   - So a checker's **marginal** value over the free gate lives only in the *silent* stratum (C-0049). No one has measured how much of E-0035's headroom sits there. That number decides class (a), and its counterpart decides class (b).

---

## Proposal 1 (top): STRAT-LEDGER, the headroom ledger by attempt-1 failure stratum (0 GPU-h)

**1. Targets.** C-0047 (versus its negation), C-0046 (its bound for difficulty gates), C-0049 (visible/silent, parked; measured here, not promoted), C-0035, and the directive's (a)/(b) feasibility question.

**2. What is measured.** Same rows and the same ordered-pair convention as E-0035 (`poc/headroom.py`).
- For an ordered pair (j, k): V = 100(1−Y_j)Y_k − c_k, with c_k = 0.5·ktok_k.
- *Visible* flag of attempt j, fixed now:
  - Euler/OR: not submitted, OR no parsed final, OR ¬PROV.
  - MathConstruct: not submitted. MathConstruct rows store no `outs`, so PROV is undefined there.
- Quantities:
  - **H = H_vis + H_sil**, where H_vis = E[1{vis_j}·V₊] and H_sil = E[1{¬vis_j, Y_j=0}·V₊]. This identity holds because V₊ = 0 whenever Y_j = 1.
  - **Checker sufficient statistics** (silent stratum, replace policy, marginal over the free visible gate):
    - S₁ = E[1{¬vis_j, Y_j=0}(100Y_k − c_k)]
    - S₀ = E[1{¬vis_j, Y_j=1}(100(1−Y_k) + c_k)]
    - π_u = P(¬vis_j)
    - Any checker's marginal value is then G_chk(t, f, c_v) = t·S₁ − f·S₀ − c_v·π_u `[INFER, linear given the stated independence]`. The whole (a) frontier is three stored-row numbers.
  - **A_early on a free F1 partition:** {vis} × {own-tokens tercile; terciles label-free and pooled within the family}, 6 cells. Computed with a terminal oracle; this is C-0047's own ceiling quantity.
    - Reported both as a plug-in (upper) and cross-fit: cells are chosen on the crc32-parity fold and evaluated on the other fold, then swapped.
  - **D_p, the difficulty-oracle ceiling** for (b): the same construction with the cell set to {vis} × band of leave-pair-out p̂ from the *other* seeds.
    - Euler: 4 other seeds. MathConstruct: 10 other seeds.
    - OR: only 3 seeds, so it is uninformative there and reported as such.
  - **C-0046 secondary:** G_band(1) = E[(100p(1−p) − c)₊] from the existing plain-BB fit of E-0012, computed *before* V is read, then compared with D_p.
  - **Traces:** per stratum, the token distribution, finish reasons, truncation at the 38k/16k caps, code-truncation (3,000 chars) and outs-truncation (300 chars). Per C-0050, ¬PROV mixes "unsupported" with "censored".

**3. Predictions.**

| Hypothesis | S₁ (ceiling of any silent checker over the free gate, c_v → 0) | A_early (free F1) | D_p (difficulty oracle) |
|---|---|---|---|
| C-0047 (information arrives after acquisition) | — | UCL < 2 on every family while H > 2 | — |
| ¬C-0047 | — | LCL > 2 on ≥ 1 family | — |
| C-0049 + same-model correlation (headroom is silent and only post-hoc visible) | Euler/MC: most of H sits in H_sil; LCL(S₁) > 2 | < 2 | — |
| Headroom is mostly visible but lost to correlated retries (C-0052-type) | UCL(S₁) < 2; H_vis large while the replace value of the free gate is ≈ PROV2's ~2 U | ≈ H_vis | — |
| C-0046 bound tight (mid-p identification is the lever) | — | < 2 | LCL(D_p) > 2, within ±2 U of the plug-in G_band(1) |
| C-0046 falsified (its own falsifier) | — | — | Stored-row D_p exceeds G_band by several U, with the excess in low-p̂ problems |

All four hypotheses predict different (S₁, A_early, D_p) sign patterns relative to 2.0 U, so the experiment discriminates.

**4. Smallest setup.** E-0040's row manifest, unchanged: Euler 170 × seeds 1–6, OR 2,596 × seeds {1,2,5}, MathConstruct 276 × OWN-EF 1–12. One new script, `poc/stratledger.py`, imports `discord.load()` and `headroom.py`'s pair convention. OEIS-REF and AIME are not covered because no ≥ 2-seed stored panel is in the E-0035 manifest. Whether one exists is unknown; the cheapest check is listing `results/` for OEIS-REF seed files.

**5. Known-answer tests.**
- (KA-0) The K=2 point estimates must reproduce audited E-0035 exactly (+7.14 / +2.85 / +6.45 U) and satisfy H_vis + H_sil = H to 1e-9. Otherwise the run stops and is reported as infeasible.
- (KA-1) A synthetic population with planted S₁ = 3.0, S₀ = 1.0, π_u = 0.6, A_early = 2.5 and D_p = 3.5 must be jointly covered in ≥ 184/200 replicates.

**6. Cost.** 0 GPU-h; ≤ 1 CPU-h.

**7. Ledger and next stage.**
- New observation **C-0055**: the per-family stratified decomposition (H_vis, H_sil, S₁, S₀, π_u).
- UCL(S₁) < 2 on a family: class (a) is excluded there for any checker against the free gate. Propose a graveyard entry with revive_if "a population with S₁ LCL > 2", and skip Proposal 2 on that family.
- C-0047: supported/refuted only via its stated falsifier on this partition; otherwise marked imprecise. D_p > 2 with A_early < 2 means difficulty identification is the bottleneck, and the next stage is **S3** (pre-payment difficulty predictors, (b)). D_p < 2 parks (b) on that family.
- LCL(S₁) > 2: S₁, S₀ and π_u fix J*(c_v) for Proposal 2. The next stage is **S1 → S7 (Proposal 2)**.

---

## Proposal 2: CHECK-J, the silent-stratum Youden index of a same-model execution checker (≈ 3–5 GPU-h, cap 8)

**1. Targets.** Directive (a), C-0046 (r, c_A), C-0049, and a new hypothesis **C-0056 (H_shared)**: a checker written by the same model on the same problem inherits the attempt's misconception, so J_sil ≤ 0.2.

**Closest work.**
- ALGO has an LLM write an exhaustive-search reference oracle and reports the oracles correct in about 88% of cases on code-contest problems `[FACT:arXiv:2305.14591]`.
- T3RL weights tool-verified rollouts in voting `[FACT:arXiv:2603.02203]`.

Neither reports a *priced* per-attempt J on the **silent** failures of fixed-instance numeric problems. This is a gap to verify in S2, not a novelty claim.

**What already exists here.** OWN-EF attempts already contain an own check (PREREG_DIFF:1928–1932). The residual MathConstruct wrongs have therefore *passed* a self-check, which makes H_shared especially sharp there.

**2. Measured.** One gpt-oss-120b call per stored attempt (medium effort, native tool, **8k output cap**). The cap is principled: by §0, a check costing more than about 6–8 ktok cannot pay on Euler or MathConstruct.
- **Input:** the statement, the attempt's final answer, and its last stored code cell (≤ 3,000 chars).
- **Task:** check the answer by execution (small-instance brute force against the attempt's method, or direct constraint checking), then output PASS or FAIL.
- **Primary:** J_sil = t_sil − f on ¬vis attempts. Secondary: J_vis, c_v (charged tokens), and the CR₂ value plugged into the stored pairs.
- **Traces:** checker finish reasons and truncation, whether it ran code, whether the brute force agreed with the attempt's own code at the small instance, code-truncation stratum, and "no verdict" (scored as no flag; fixed now).

**3. Predictions.**

| Hypothesis | J_sil | J_vis | Plugged-in CR₂ − free gate |
|---|---|---|---|
| H_ind (C-0046 with high r) | ≥ J*_sil from Proposal 1 (expected ≈ 0.7–0.9) | High | ≥ 2 U where Proposal 1 shows LCL(S₁) > 2 |
| H_shared (C-0056) | ≤ 0.2 | High (visible errors are easy) | ≈ 0 or negative (pays c_v·π_u for nothing) |
| H_cost | High | High | < 2 because median c_v > c*(J) from Proposal 1 |

**4. Setup.**
- Families: only those that pass Proposal 1's gate. My prior is Euler and MathConstruct, not OR (§0).
- Euler: 170 × seeds 1–3 (510 attempts). MathConstruct: 276 × seeds 1–2 (552 attempts).
- Stored attempts are reused; the checker is the only new generation.
- **Power (computed, not asserted):** with ≥ 80 silent wrongs per family and a design effect of about 2, MDE(J_sil) ≈ 0.2–0.25 `[INFER]`. That separates 0.2 from ≥ 0.67. Proposal 1 counts the silent wrongs at 0 GPU; if there are fewer than 80, seeds are added before the run, or the family is dropped.
- The U contrast stays descriptive because its MDE is ≈ 2.2–2.4 U (§0).

**5. Known-answer tests.**
- (i) 30 correct Euler attempts whose final answer is replaced by gold ± k must be flagged in ≥ 80% of cases.
- (ii) 30 gold-correct attempts must PASS in ≥ 80% of cases.
- (iii) A synthetic verdict table with planted (t, f) must be recovered in ≥ 184/200 replicates.
- **Rule 14:** Claude audits 30 checker–label disagreements, contribution-weighted (C-0048), before J is computed. This matters especially for MathConstruct, where 43 graded-right rows have an empty boxed answer `[OBS:E-0035]`.

**6. Cost.** About 1,120 calls at ≤ 8k tokens each, ≤ 9 Mtok output. Estimated 3–5 GPU-h on gpu-server GPUs 6–7 `[SPEC]`, capped at 8. A 50-call timing pilot runs first. GPU memory and sandbox cleanup are written into the job.

**7. Ledger and next stage.**
- J_sil CI ≤ 0.2: C-0056 supported, and same-model execution checking (a) is parked on that family.
- J_sil LCL ≥ J*_sil with c_v ≤ c*: C-0056 refuted, and C-0046 gets a measured r and c_A. The next stage is **S3/S5**, with ALGO as the closest work for the adversarial check.
- Otherwise: imprecise (rule 15).

---

## Proposal 3: DISCORD-STRAT, decomposing C-0054's "shorter is right" on MathConstruct (0 GPU-h)

**1. Targets.** C-0054, C-0049, C-0048, C-0051 and C-0035.

**2. Measured.** E-0040's TOK within-pair rate, recomputed on four restricted pair sets:
- (a) both members submitted (the silent stratum);
- (b) pairs that do not contain any of the 43 empty-boxed graded-right rows or the 5 zero-token rows;
- (c) within the same seed block versus across blocks (recording session or date);
- (d) a + b + c combined.

**3. Predictions.**

| Hypothesis | (a) both submitted | (b) empty-box excluded | (c) within block |
|---|---|---|---|
| C-0049 (visible only) | CI covers 0.5 | ≈ 0.66 | ≈ 0.66 |
| C-0048 (grading artifact) | ≈ 0.66 | → 0.5 | ≈ 0.66 |
| C-0051 (block or state) | ≈ 0.66 | ≈ 0.66 | → 0.5 |
| Genuine silent signal (C-0035 route) | ≈ 0.66 | ≈ 0.66 | ≈ 0.66 |

**4. Setup.** The `poc/discord.py` estimator, unchanged; only the pair filters are new. The cheapest pre-check is to read the `subs` field of the 43 rows.

**5. Known answer.** The unrestricted run must reproduce E-0040's 0.661 [0.545, 0.770] exactly.

**6. Cost.** 0 GPU-h; minutes of CPU.

**7. Ledger and next stage.** C-0054 gets a mechanism note. C-0049 is unparked or stays parked. C-0048 or C-0051 are supported or refuted on MathConstruct per their falsifiers. The next stage is S3 only if the signal survives (d).

---

## Prereg draft for Proposal 1 (E-next, discriminative, minimal)

- **Type and question.** Discriminative. *How much of E-0035's K=2 headroom sits in attempts that free trace signals cannot flag, and what can pre-payment free features or an oracle difficulty band recover?*
- **Row manifest.** As E-0040 (sha-locked files as listed in `discord.load`). **Code:** `poc/stratledger.py` (the docstring is the design; its sha256 is recorded at lock).
- **Comparators fixed a priori.** ONE (as E-0035); the free visible gate (replace on vis; no terminal oracle).
- **Primary cells (9).** {S₁, cross-fit A_early, cross-fit D_p} × {Euler, OR, MathConstruct}. D_p on OR is reported as uninformative.
- **Inference.** Percentile bootstrap clustered by problem (MathConstruct by source problem), B = 20,000, Bonferroni over the 9 cells (quantiles 0.05/18, 1 − 0.05/18). Selection and fitting are repeated inside every replicate.
- **Decision rule (δ_U = 2.0).** LCL > 2 means headroom is available. UCL < 2 means excluded. Anything else is imprecise. Infeasible (KA-0 fails) is reported separately.
- **Known-answer tests.** KA-0 (exact E-0035 reproduction plus the identity) and KA-1 (≥ 184/200 joint coverage). `run` refuses to execute until both pass.
- **Budget.** 0 GPU-h; ≤ 1 CPU-h.

---

## Why the top proposal beats the others

- **Proposal 1 costs nothing and decides the most.** Its three numbers (S₁, S₀, π_u) fully determine the economics of *every* class-(a) checker against the strongest free comparator. A_early and D_p decide class (b) and test C-0047 against its own ceiling. It also sets Proposal 2's J* and sample size, which satisfies rule 11's requirement that gates are computed before a run. Without it, Proposal 2 could spend GPU-hours on a family (OR is likely) where no checker can pay.
- **Proposal 2 is the only one that produces new information** (a measured J_sil and the H_shared test). It is worth running only on families that pass Proposal 1.
- **Proposal 3 is cheap but changes no method decision.** By C-0046, r = 0.66 on MathConstruct gives 100·0.067·0.32 − 2.59 ≈ −0.4 U at K=2 `[INFER]`. So it only cleans up the ledger.

## Parking lot
- OEIS-REF and AIME stored panels for the same ledger, if ≥ 2 seeds exist.
- Re-executing stored code (0 tokens) as a zero-cost checker. This is censored by the 3,000-char code limit (C-0050).

Sources (located this session):
- [ALGO, arXiv:2305.14591](https://arxiv.org/abs/2305.14591)
- [Tool Verification for Test-Time RL, arXiv:2603.02203](https://arxiv.org/abs/2603.02203)
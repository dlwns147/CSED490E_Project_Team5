# Phase B: blind review, iteration 7 (S1)

**What I checked:** CHARTER, directives, STATE, claims C-0032 to C-0054, graveyard and refs. I also checked the numbers against E-0035 and E-0040 `results.md`, `poc/headroom.py` and `poc/discord.py` (file patterns), PREREG_DIFF lines 1505–1515 and 1925–1934, and ALGO (arXiv:2305.14591, fetched in this session).

## One finding that affects both candidates

Any ceiling that assumes **free, perfect terminal selection** is bounded below by the value of always buying the second attempt: A_Z, A_early and D_p ≥ max(0, E[V]). Candidate A writes this inequality itself. Under the E-0035 ordered-pair convention, E[V] = 100·(pass@2 − pass@1) − c̄. Using E-0035's own descriptive numbers [OBS:E-0035] [INFER]:

| Family | E[V] point estimate |
|---|---|
| Euler | 7.6 − 5.28 ≈ **+2.3 U** |
| OR | ≈2.8–2.9 − 0.62 ≈ **+2.2 U** |
| MathConstruct | 6.7 − 2.59 ≈ **+4.1 U** |

So every such ceiling already has a point estimate above δ_U = 2.0 on all three families, for any partition, including the trivial one. On MathConstruct the margin is large. The outcome "ceiling < 2 while H₂ > 2", which is C-0047's own predicted signature, is already contradicted at the point estimate. At best it can come back imprecise on Euler and OR [INFER]. This also means C-0047 as formalised, with an oracle terminal selector, is nearly decided by numbers we already have. The synthesis should restate it with a realistic selector (r < 1) before anyone tests it.

---

## Candidate A

**Fatal flaws**
1. **Its one experiment cannot change the ledger.** By the bound above, A_Z ≥ (E[V])₊ ≈ 2.3 / 2.2 / 4.1 U. A's ledger-changing branch, U(A_Z) < 2 (a scoped negative for C-0047), is effectively unreachable. A two-cell partition on finish status can only raise A_Z above E[V]. The reachable branches are "A_Z > 2" and "imprecise". By A's own text, "A_Z > 2 alone does not refute broad C-0047", and both branches lead to "proceed to S2". The expected information gain is close to zero. A had the inequality but did not plug in the stored numbers.

**Evidence problems**
- "[OBS:STATE.yaml] The stored state instead says S3": this is false. `STATE.yaml` has `stage: S1`. Only the last `history` entry records an S1→S3 operator transition. The OBS tag misreads the file.
- The `headroom.py` and `discord.py` file patterns are correct.

**Fixable weaknesses**
- It ignores the newest directive (12-02, after E-0040). That directive asks for designs for (a) checking signals with r ≈ 1 and (b) pre-payment gates, each with a predicted U gain above 2.0. A gives class (a) one sentence ("checker-validity questions"). A diagnostic that parameterises (a) was required and feasible at 0 GPU-h.
- It states no MDE. "Numerical power is unknown" is honest, but rule 11 requires an MDE before the run, and E-0035's simultaneous intervals already give usable proxies (as Candidate B shows).
- Finish status alone is a weak information set. E-0040 gives FIN within-pair rates of 0.66 / 0.52 / 0.60, so a 2-cell partition adds little over E[V].

**Unique value (keep)**
- Conservative interval propagation through the positive-part kink: L(A_Z) = Σ max(0, L(m_z)), using simultaneous intervals for the m_z. This should be reused for any ceiling the synthesis keeps.
- The G_TOK reconciliation: plugging E-0040's unweighted mean r into C-0046 is invalid, because the correct weight is d_i·(r_i − ½). This is a correct and useful warning against misusing C-0054.
- Missing finish metadata is treated as infeasible, not as a failure.

---

## Candidate B

**Fatal flaws:** none for the top proposal. S₁ is a replace-policy value with no positive part, so the bound above does not apply to it and it is genuinely undecided. A rough check [INFER]: on Euler S₁ > 2 needs a silent share of first-attempt errors above about 0.40, on OR above about 0.72, and on MathConstruct above about 0.32. Nobody has measured these shares.

**Evidence problems**
- **ALGO is misattributed.** "Oracles correct in about 88% of cases on code-contest problems" is wrong. ALGO's abstract says 88%; the body gives 88.5% on 35 LeetCode problems and **72% on CodeContests** [FACT:arXiv:2305.14591]. The paper exists and the topic matches, so this is not fabrication, but the number has to be corrected.
- **The PROV2 citation is accurate but selective.** Precision of 91–96% and +1.93 [+0.15, +3.81] match PREREG_DIFF:1511–1512. The same record says that on the unseen seeds 2–3 the utility is +1.85 [−0.43, +4.31]. It also says the arms are independent samples, not paired. Calling the free visible gate a ~2 U comparator overstates its standing.
- The §0 arithmetic checks out against E-0035: E[p(1−p)] 0.076 / 0.029 / 0.067; c per attempt 5.28 / 0.62 / 2.59 U; slack 3.0 / 0.8 / 4.2 U; MDE proxies 2.2 / 0.5 / 2.4 U.
- The J* column mixes conventions. Euler's 0.86 assumes a symmetric checker. Under that convention MathConstruct gives about 0.71, not 0.67; the f = 0 convention gives about 0.65 there and about 0.79 for Euler. The convention should be stated.

**Fixable weaknesses**
1. **Six of the nine primary cells (A_early, D_p) carry little information, because of the bound above.** Both are ≥ E[V] > 2 at the point estimate. So the branches "D_p > 2 with A_early < 2 → S3" and "D_p < 2 parks (b)" are essentially unreachable. Fix: drop these cells from the Bonferroni family, or replace them with realistic-selector versions (r fixed a priori, e.g. TOK or FIN). The primary family would then shrink to S₁ (plus S₀ and π_u) on three families, which also tightens the intervals.
2. **Some predicted outcomes do not follow from the claims' models.** C-0049 says nothing about how much of H sits in H_sil, and the "same-model correlation" in that row is not measured by Proposal 1 at all. S₁, H_vis and H_sil are an exact accounting decomposition. They are valuable as gates, but the table should say so rather than present them as hypothesis tests.
3. **C-0056's threshold J_sil ≤ 0.2 is asserted, not derived** (rule 12). It needs a shared-misconception model. For example, J_sil = (1 − ρ)·J_ind, where ρ is the probability that the checker inherits the attempt's error. The model should then predict ρ from a measurable quantity, such as wrong-answer collision rates between seeds.
4. **Proposal 2 confounds "same model" with "shown the attempt's code".** The checker reads the last code cell, which anchors it on the attempt and inflates H_shared. The cheapest fix: a 50-call pilot that splits the checker into statement + answer only versus statement + answer + code, before the full run.
5. **The Proposal 2 timing estimate (3–5 GPU-h) is [SPEC].** The 50-call pilot is the right way to settle it, and the 8 GPU-h cap is consistent with CHARTER.

**Unique value (keep)**
- The §0 plug-in table. It shows from audited numbers that class (a) on OR cannot reach 2 U unless the checker is nearly perfect and costs at most about one attempt.
- The sufficient-statistic frontier G_chk(t, f, c_v) = t·S₁ − f·S₀ − c_v·π_u. Three stored-row numbers fix the economics of every silent-stratum checker, and they fix J* for any later GPU run (rule 11).
- KA-0: exact reproduction of E-0035's +7.14 / +2.85 / +6.45, plus the identity H = H_vis + H_sil.
- Proposal 3. It costs minutes, and its filters (43 graded-right rows with an empty boxed answer, 5 zero-token rows, within vs across seed blocks) are the right rule-14 audit of C-0054 before anything is built on "shorter is right".

---

## Head-to-head

B is more useful for the next step. Its S₁ / S₀ / π_u ledger is the only measurement in either candidate that is both undecided and decision-relevant: it decides at 0 GPU-h whether any class-(a) checker can pay 2 U on each family, and it sets the power gate for a later GPU run. A's only experiment has its ledger-changing outcome already ruled out by E-0035's descriptive numbers, and A does not address the directive's (a)/(b) request. Required repairs before the synthesis locks anything:
- drop or replace B's A_early and D_p cells;
- correct the ALGO figure;
- add A's kink-safe interval propagation to any ceiling that remains.

```verdict
preferred: B
fatal:
  A: ["only ledger-changing outcome (U(A_Z)<2) is pre-excluded: A_Z >= (E[V])_+ ~ +2.3/+2.2/+4.1 U from E-0035 descriptives, and A_Z>2 changes nothing by A's own rule"]
  B: []
fabrication_suspected:
  A: []
  B: []
```

Neither candidate shows fabrication. The only citation error is B's ALGO number, which it attaches to the wrong benchmark (88% is LeetCode; CodeContests is 72%). A's "[OBS:STATE.yaml] ... says S3" is a misread of the file, not a citation.
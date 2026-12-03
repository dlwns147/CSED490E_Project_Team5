I've reviewed both candidates. **I prefer B, but only after one repair:** its value of a second attempt is scored as if the system knew which attempt is correct, so its "achievable" gate (R3) is not achievable in the no-check setting. A has no fatal flaw. It is narrower: one family, one partition, and no quantitative prediction derived from C-0046.

What I checked: the ledger entries, graveyard entry G-0005, `prev/synthesis.md`, and the loader code in `poc/discord.py`.

# Blind review: S1 iteration 10, candidates A and B

## Summary
Both candidates ask the same question: does information available **before** buying a second attempt identify the problems where that attempt pays? This is the question that separates C-0046 from C-0047.
- **C-0046:** the value of a second attempt follows 100·p(1−p)(2r−1) − c in problem difficulty p.
- **C-0047:** the useful information only arrives after paying for the second attempt.

A gives one tightly scoped diagnostic on MathConstruct. Its terminal selector is fixed and needs no check: keep the shorter attempt. A has no fatal flaw, but it is narrow and does not derive its predictions from the C-0046 model.

B is broader and more useful for choosing the next method class. Its main proposal has one fatal modelling error, described under B below. It also treats numbers from E-0042, a run recorded as infeasible, as observations. I am fairly confident in both judgments; I checked the ledger, graveyard and loader code to support them.

---

## Candidate A: "first-attempt information vs terminal selection value"

**Fatal flaws.** None.
- A fixes a selector that needs no check: keep the attempt with fewer generated tokens, and keep the first on ties.
- It charges both attempts whenever a second attempt is bought, so D = 100·S(Y_b − Y_a) − 0.5·K_b is a quantity that could actually be achieved in the standard setting.
- Its accounting inequality max(0, E[D]) ≤ A_Z ≤ H_D is correct. Here A_Z is the value of buying only in first-attempt cells with positive mean, and H_D is the hindsight ceiling.
- The simultaneous-interval treatment of the positive-part sum handles the optimism of picking cells by their outcome.

**Evidence problems.**
- A's claim that the existing loader turns missing MathConstruct token counts into zero is correct. `poc/discord.py:101` reads `int(z.get("out_tokens") or 0)`. This is a real and useful catch, because zero-cost retries would make D look positive when it is not.
- A cites E-0040 numbers (0.661 within-pair accuracy; −3.50 U for buy-two-keep-shorter vs ONE) only as records of that run. I saw no fabrication.

**Fixable weaknesses.**
1. **No model-derived prediction (project rule 12).** The prediction table uses operational thresholds ("H_D > 2 but A_Z < 2"). It never derives from 100·p(1−p)(2r−1) − c what A_Z should be under C-0046. As a result, the experiment cannot contradict C-0046's functional form, only the 2 U decision line.
2. **One family, one coarse partition.** The partition is 2×2 cells (finished normally or not × first-attempt tokens above or below 7,536). The directive covers Euler and OR as well. A null result on four MathConstruct cells says little about C-0047 in general, and A admits this.
3. **No difficulty (oracle) rung.** Without a ceiling that knows p, a small A_Z cannot separate two explanations: "the information arrives too late" (C-0047) and "difficulty gating cannot pay at all" (C-0046's bound is below 2 U).
4. **The MDE is unknown.** A says so honestly, but it offers no cheap pre-computation. The fix is the same 1-CPU-minute clustered standard-error pass that B proposes.

**Unique value (keep in the synthesis).**
- The fixed selector that needs no check, scored by D (not by an oracle value).
- The missing-cost rule: a missing token count makes the endpoint unavailable, never a zero-cost retry.
- Known-answer control (2): identical negative cell means must give A_Z = 0 while H_D > 0.
- The requirement to confirm from the generating protocol that the MathConstruct stored rows contain no self-testing, because the tool outputs were not stored.

**Clarity.** A uses heavy notation and few words. "Finish equals submitted" is never explained as "the attempt ended normally by submitting an answer". The threshold 7,536 tokens comes from a recipe that is never described. The outcome table is clear.

---

## Candidate B: "a ladder of gate ceilings, an evaluation audit, and difficulty identifiability"

**Fatal flaws.**
1. **The value of the second attempt assumes the right attempt is always kept.** B defines V = 100(1−Y₁)Y₂ − c₂. This credits the second attempt whenever it is correct, so the selection between the two attempts is made with the labels. The consequences:
   - H₂, G_p and A_Z are all ceilings under hindsight selection.
   - Rung R3 is called "the achievable no-check gate", but it is not achievable. A deployed gate must still pick between the two attempts without labels, with within-pair accuracy r ≈ 0.5–0.66 (E-0040). B's own C-0046 formula carries the factor (2r−1), which V drops.
   - With r = 0.66, (2r−1) = 0.32, so B's "≥ 2 U" decisions overstate what a selector that needs no check can achieve by roughly a factor of three.
   - The ledger branch "A_Z ≥ 2 with a cross-fitted R3 lower bound > 0 → first no-check gate candidate → S4" would therefore send a method into the expensive prospective head-to-head stage on a quantity that cannot be achieved.
   - **Fix:** replace V with A's D, i.e. a fixed selector that needs no check and charges both attempts. Optionally keep V as an extra "oracle selection" rung.

**Evidence problems.**
- **E-0042 numbers are used as observations.** The 12-02 directive records E-0042 as *infeasible as run* and its numbers as "descriptive only". The previous synthesis says the same. B nevertheless tags these values as `[OBS: E-0042]` and uses them for planning:
  - MDE 1.62 U on Euler and 1.97 U on MathConstruct;
  - the OR interval 1.66–2.98 U;
  - the audit counts: 12 of 30 OR contributions with defective gold, 4 of 30 MathConstruct rejections for a missing `\begin{array}` wrapper, 3 of 30 Euler rejections on pe776;
  - truncation of 4 in 1,020 Euler attempts.
  
  These may be real records, but they cannot support B's power expectations or Proposal 2's motivation. At most they can be cited as unaudited, descriptive context.
- **Proposal 3 handles the graveyard rule carefully.** B quotes G-0005's revive_if text exactly ("≥ 12 seeds on a family let the refit bootstrap separate ZIBB from BB"). It also says clearly that it tests the condition rather than claiming the condition is met. G-0005 is the buried model that adds a zero-success component (zero-inflated beta-binomial, ZIBB) to a plain beta-binomial (BB). This handling is acceptable.
- I found no fabricated citations; B cites no external papers.

**Fixable weaknesses.**
1. **Circular row in the prediction table.** B predicts "P(Y₂=1 | Y₁=0, p̂) ≈ p̂" under every hypothesis, and p̂ is estimated from the same problem's other seeds. That row does not discriminate between hypotheses, and it largely restates the estimator. The rescue-mass "inverted U" row is the same under three of the four columns. Only the A_Z / G_p ratio discriminates; the table should say so.
2. **The partition is large.** Finish reason × provenance (3 levels) × token tercile × confidence tercile gives up to 54 cells, cross-fitted on 170 Euler problems. Many cells will be nearly empty, which inflates variance. Given the directive against oversized designs, B should freeze a smaller partition, or report the number of problems per cell before locking.
3. **The ASC-2 comparator.** It is called "triple-averaged as in iteration 9" without saying what that is.
4. **Proposal 2 involves a lot of labelling.** It needs 240 blinded pair labels plus 30 planted errors. The script-only count of discordant pairs with the same normalised answer is the cheap and valuable part. B already recommends running that part alongside Proposal 1.

**Unique value (keep in the synthesis).**
- The rung **R1, a difficulty-oracle ceiling G_p** that uses a leave-pair-out, empirical-Bayes-shrunk p̂. This is what lets the diagnostic separate C-0046 from C-0047, and A lacks it.
- Coverage of Euler, MathConstruct and OR, with per-cell trace reporting (finish reasons, truncation, the 3,000-character code cut, token quantiles).
- Fitting the sign rule on training folds and testing on held-out folds, plus a noise-partition known-answer test that must return 0.
- A concrete precomputation for the MDE: the clustered standard error on R0, about 1 CPU-minute.
- The misgrading model r_obs = 0.5 + (1−2δ)(r* − 0.5), where δ is the misgrading rate, and the script-only count of discordant pairs with the same normalised answer.
- Proposal 3 as a cheap, legitimate test of G-0005's revive_if condition.

**Clarity.** Generally good: it defines the IDs and has a plain summary. However, it says "silent-failure share" and "silent headroom" without defining them. It also cites "PREREG_DIFF.md E-0042" without saying that E-0042 is infeasible.

---

## Head-to-head
B is more useful for the next step. Its oracle-difficulty rung and its coverage of three families are what let the experiment choose between a gating method and a selection method. A's design cannot make that choice. However, B's value of the second attempt assumes the labels pick the attempt kept, so its "achievable" rung is not achievable without a check. The synthesis should therefore take B's ladder and replace V with A's fixed-selector difference D, which needs no check. It should also take A's missing-cost rule, and use E-0042 numbers only as unaudited context.

```verdict
preferred: B
fatal:
  A: []
  B: ["Second-attempt value V=100(1-Y1)Y2-c credits the correct attempt using labels, so rung R3 labelled 'achievable no-check gate' is a hindsight-selection quantity; the (2r-1) factor of its own C-0046 model is dropped, overstating gains by roughly 1/(2r-1)."]
fabrication_suspected:
  A: []
  B: []
```
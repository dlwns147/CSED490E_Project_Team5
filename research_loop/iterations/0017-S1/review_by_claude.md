# Phase B blind review: iteration 17, stage S1 (diagnose), main thread

## Summary

Both candidates propose the same core experiment: a zero-GPU diagnostic on the stored Euler attempt pairs (170 problems, seeds 1–6). It partitions first attempts into process failures and normal submissions and measures the partition ceiling A against the 2.0-utility-unit threshold. Neither candidate has a fatal flaw, and none of the numbers I checked against the bundle were fabricated. Candidate B is the more rigorous one. It finds a real logical error in the stop criterion that Candidate A adopts, and it adds a genuinely new tool: deterministic label-uncertainty bounds. Candidate A is broader, with three proposals including the MathConstruct information-timing test, and easier to read, but it carries no evidence tags at all. I prefer B, with moderate confidence.

## Candidate A

**Fatal flaws:** none.

**Evidence problems**
- A uses no `[FACT]`, `[OBS]`, `[INFER]` or `[SPEC]` tags anywhere, which breaks common rule 1. The numbers I checked are all correct:
  - the 6.8% detection rate in the rare-failure calibration (`experiment/results/ka.json`, configuration 3, "detect_LB>2": 0.068);
  - ONE (keep the first attempt) at 51.5% accuracy and 10.50k tokens (`prev/synthesis.md`);
  - Euler hindsight room of 55.5% at 10.9k tokens, and GATE-NC's +1.87 points for +1.88k tokens (`process/directives.md`, C-0058);
  - 276 MathConstruct instances × 12 seeds (C-0056, C-0057).

  So the problem is missing provenance labels, not invented numbers.
- Proposal 3's power figure has no derivation or tag. It claims 20 pairs per arm, a design effect of 1.3 and a 0.1 baseline defect rate detect δ ≈ 0.40 at 80% power. The figure is roughly plausible, but the reader cannot check it.
- Proposal 1 sets σ_total = 30 utility units at intraclass correlation 0.3 as a "declared assumption". Nothing in the bundle supports that value, and the gate depends on it.

**Fixable weaknesses**
- **The Stage-0 stop rule repeats a logical error.** The rule is: stop if planted-A detection < 0.80 or 3/q̂ > 100. As Candidate B argues, 3/q > 100 only says a particular planting is impossible under the payoff bound. It does not make A undefined, because the normal-cell contribution m_N still exists when failures are rare. A's stop would therefore drop the whole A endpoint even when A ≥ max(0, m_N) could still be informative. The R endpoint (the rescue-rate difference) can legitimately stop on rarity; the A endpoint should not.
- **Stage 0 overstates what a failure count can establish.** A says the count "settles the question that has blocked four iterations". But power also depends on payoff variance, how often the two attempts disagree on correctness, costs, and dependence within a problem. Those are B's points, and they are correct.
- **The audit is generous to A.** Its planning simulation "keeps the observed Z matrix", where Z is the failure flag, so it is not entirely label-free in spirit. That is acceptable, but A should state it.

**Unique value**
- Proposal 2, the C-0047 information-timing test on MathConstruct, should survive into the synthesis. C-0047 says information available before buying attempt 2 predicts poorly whether attempt 2 pays. The test uses one payoff D, partitions F1 ⊂ F2, the conditional-Jensen ordering, and Δ = A_F2 − A_F1. It also includes a cross-fitted F1 rule as a realizable lower bound against GATE-NC. Among the predictions on the table, it is the one most likely to change Part A's direction.
- A gives an explicit stop rule against endless redesign: "Retire the Euler partition line; don't redesign it again." That is valuable given four iterations of redesign.
- Proposal 3 is honest about power: the C-0048 audit can only detect a large enrichment on Euler.

**Clarity:** good overall. "ASC-2", "PHP", "OWN-EF" and "GATE-NC" are never defined. C-0073 is named without saying what it claims.

## Candidate B

**Fatal flaws:** none.

**Evidence problems**
- The 6.8% versus 96.6% figures match `ka.json`. B's claim that the existing baseline-reproduction check does not stop later computation is consistent with the script: `KA3` records a pass flag, and I saw no halt on it in the excerpt. B cites no papers, so there is no citation risk.
- B sometimes tags as `[OBS]` what is really a reading of the bundle, for example "E-0048 supplies … no evidence" sourced to `audit_codex.md`. That is minor.

**Fixable weaknesses**
- B offers only one proposal. The stage allowed up to 3 proposals ranked by information gain per cost. B dismisses the MathConstruct timing test because "its precision is also unknown". But the same is true of B's own Euler proposal, so the dismissal is weak.
- **The deliverable is a preparation step, not a test.** B explicitly gives no MDE and no decision rule that could change C-0059 this iteration. Every row of its outcome table except "bounds exclude 2.0" leads back to S1 redesign. That risks a fifth redesign loop, which A guards against.
- **The bounds may be vacuous.** Worst-case bounds of ±100·S per unresolved pair will almost certainly straddle 2.0 unless most labels are known. B should say that stored grades are used as labels by default, and that only audited disagreements widen the bounds. Otherwise the bounds add little.
- **Some text cannot be read by an outsider.** The writing is dense and LaTeX-heavy. "Rotations", "recorded discordance" and "sorted-key procedure" are never explained.

**Unique value**
- Four precise corrections to the E-0049 design, which must survive into the synthesis:
  - An empty failure cell does not make A undefined.
  - 3/q > 100 is a planting constraint, not an estimability criterion.
  - Replacing p with min(p+r, 1) plants E[min(r, 1−p)] < r, so the rescue simulation does not plant the contrast it claims.
  - A count of failures does not establish power.
- Deterministic label-uncertainty bounds on the finite-panel ceiling. They separate a validation problem from a precision problem, and that maps cleanly onto the three outcomes the project rules require us to keep apart: infeasible, falsified and imprecise.
- Repairs to the code: the baseline-reproduction failure must halt the run, and the algebra check must exercise the production functions instead of duplicating the formulas.
- The MDE warning: do not divide the bootstrap SE by √n twice, and do not present a cell-level MDE as the MDE of the nonlinear A.

## Head-to-head

B is more useful for the next step. Its corrections remove an invalid stop rule that A would bake into the next preregistration, and its bounds tool directly serves the rule that infeasible, falsified and imprecise outcomes stay separate. A contributes the better portfolio: the MathConstruct timing test and the "no more redesign" stop. The synthesis should therefore take B's Euler design and corrections, and add A's Proposal 2 as the ranked fallback, along with A's retire-the-line rule.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```
**Summary.** I checked the synthesis against both candidates (A and B), both reviews (R1 and R2), and the claim ledger. The synthesis is faithful. Every substantive item from A and B is either kept or dropped with a stated reason. The fatal flaws R1 raised are acted on. The registered endpoints match the ledger. I found only minor provenance and wording problems, and none of them is a validity failure. I am fairly confident in this verdict.

## 1. Dropped items
- **A's answer-collision test (P3)** is dropped. The reason is given: a cross-problem permutation null does not keep each problem's own wrong-answer distribution, so it cannot show dependence between attempts. This matches R1's fatal flaw and R2's objection.
- **A's three-cell partition** is replaced by the registered binary partition, and the conflict is turned into an action: any later three-cell analysis needs its own declared estimand.
- **A's GPU regeneration fallback** and **A's and B's endpoint for C-0061** (that the learned gate's minimum detectable effect is above 2.0 utility units) are deferred, with reasons. The synthesis correctly says that power for the failure partition cannot update C-0061. One small loss: A's note that an underpowered Euler endpoint should be redesigned with "more attempts per problem rather than more problems" disappears along with the C-0061 deferral. That is acceptable because the endpoint is deferred.
- **B's submitted-status partition** is deferred. The reason is recorded in the C-0057 note, which says the registration is kept small to avoid expanding it.
- The controls both reviews asked to keep are carried forward:
  - A's leave-pair-out difficulty estimate;
  - A's exact reproduction of the original single-attempt (ONE) row;
  - A's audit of concordant pairs as controls;
  - B's propagation of simultaneous intervals for the cell terms;
  - B's rule that missing metadata counts as unknown;
  - B's matched seed-5 comparison for Progressive-Hint Prompting (PHP).

## 2. Distortion or strengthening
None found. The historical figures (51.5% accuracy at 10.50k tokens for ONE, and 55.5% at 10.92k for hindsight purchasing) keep their qualifier: they come from recorded grades and tokens. The hypotheses' predictions match the `predictions` and `falsified_by` fields in `claims.jsonl`, and A's restriction that late information implies a zero rescue gap is removed. The synthesis keeps R1's correction that a "perfect selector" check only makes sense for the same selector, and R1's point that a matched execution state is needed for C-0051 (that confidence identifies stronger execution states rather than better attempts).

## 3. Conflicts
All four conflicts become resolving actions, not arguments:
- The binary endpoint is used now.
- The rescue contrast and the partition ceiling are reported together.
- The confidence panel is inspected before any regeneration.
- A revised null model is required before the collision test is reconsidered.

## 4. Review flags
R1's two fatal flaws in A (the invalid collision null and the substituted endpoints) are both addressed. The fixable gaps both reviews raised are filled with concrete values: an audit capped at 40 pairs, 500 calibration replicates with at least 90% coverage required, 2,000 bootstrap replicates, Bonferroni intervals, and an explicit warning not to divide the bootstrap standard error by √n a second time.

## 5. Machine-readable blocks
- `claims-jsonl` is valid and contains no status changes. No new claim id is created, so the next free id, C-0062, is not affected.
- I checked the planted ceilings in the calibration settings and they are correct:
  - 0.5·6 + max(−3, 0) = 3;
  - 0.05·60 = 3, with the normal cell contributing max(−5.7, 0) = 0.
- The S1 prereg is complete: hypotheses, design, metrics, known-answer checks, power, decision rule, budget and pseudocode are all present.

## 6. Readability (minor, not grounds for rejection)
- Section 4 tags `[OBS:check_feedback.md]` and refers to "the checker's scope objection." That file is not among the inputs or anywhere in the repository, so an outside reader cannot follow the reference. Next time it should be restated in one sentence, for example: "an earlier check objected that the audit size was unbounded."
- The brief uses "acquisition opportunity" and "rescue rates" without defining them. It also labels as **Result** a section that only describes the planned design. Neither overstates anything, and the brief correctly says that agreement between the models is not evidence.

## 7. Research overview
There is no `research-md` block, so this item does not apply.

```verdict
approved: true
issues: []
```
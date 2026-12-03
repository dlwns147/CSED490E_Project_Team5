I checked the synthesis against both candidates and both reviews, and I'm rejecting it. Its main design is a faithful merge, but three things need fixing before approval: one of its built-in test targets is wrong, it shrinks the label check without saying why, and it drops several of B's points without saying why.

## Faithfulness check, thread T02 (C-0060: the shorter-attempt selector, not the purchase decision, limits Euler acquisition opportunity)

### What is faithful
- **Merge with A as the base.** The synthesis builds on A's design and adds B's label-free census and purchase-cost model. This is the merge both reviews recommended.
- **B's fatal flaws are all removed, each with its reason.**
  - B's disagreement bound with the unjustified ½ factor is replaced by the corrected bound.
  - B's rule that marks C-0060 refuted without reading labels is dropped.
  - B's redefined shorter-attempt selector is kept only as a separately named sensitivity analysis.
  - B's invalid support and refutation rules are dropped.
  - B's self-contradictory test fixture is dropped.
- **Uncertainty is kept.**
  - The unaudited figures from seeds 16/17 are labelled unaudited.
  - The break-even rate of about 0.79 is kept as an illustration under B's assumptions, not as a measured threshold.
- **Disagreements become actions.** Each conflict has a resolving action and a cost.
- **No ledger changes.** No claim status changes, no new claim IDs, and no graveyard item is revived.

### Problems

1. **The known-answer test (one synthetic pair with a known result) has a wrong target.** The setup: one pair, both answers parsable, first wrong and shorter, second correct, zero costs, confidence prefers the correct attempt, both orientations averaged.
   - The cell payoffs work out to +50 for the confidence selector (CONF-TAIL) and −50 for the shorter selector (SHORT).
   - So A_CONF = 50 and A_SHORT = 0, which the synthesis states correctly.
   - But the prereg's "paired selector contrast", the difference in cell payoffs that the Q-split (Q = both answers parsable and different) must sum to, is 100, not 50. Only the difference between the two ceilings is 50.
   - Stating "contrast 50" without saying which quantity is meant recreates the ambiguity that got B's fixture dropped.

2. **The label check is narrower than B's, with no reason given.**
   - B audits every pair where the two selectors disagree in the answer-submitted cell, which it expects to be about 30 pairs.
   - The synthesis caps the sample at 4 pairs per stratum and 4 person-hours.
   - Review R1 had criticised B's audit as too narrow for the absolute ceilings. The synthesis narrows the disagreement coverage further and never says why.

3. **Several of B's items are dropped silently.** None appears in the Dropped table or anywhere else:
   - C-0079, the evidence that rare cells are hard to detect: a planted 3.0-unit ceiling in a 5% failure cell was found in only 6.8% of synthetic panels. B also proposed Bonferroni propagation of the clipped ceiling inside each bootstrap replicate.
   - B's side readings on C-0059 (first attempts that fail as a process are rescued more often) and C-0047 (information available before buying predicts poorly whether buying pays).
   - B's plan to read traces for each discordant pair in the submitted cell: tail confidence, tokens, call count and execution provenance.
   - B's parking-lot idea of a cheaper second attempt, which targets the purchase cost directly.

4. **The brief's "what would prove it wrong" is incomplete.**
   - It names only the confidence selector's upper bound falling below 2.0.
   - It leaves out the second way to contradict the joint prediction: the shorter selector's lower bound rising above 2.0.
   - Both the synthesis body and the prereg state that second case.

```verdict
approved: false
issues:
  - "Known-answer fixture: with the stated single pair averaged over both orientations, the cell payoffs are +50 (CONF-TAIL) and -50 (SHORT), so the linear paired selector contrast that the Q/non-Q decomposition must sum to is 100, while only the ceiling difference A_CONF - A_SHORT is 50. Replace 'contrast 50' with both quantities named explicitly (cell-payoff contrast 100, ceiling difference 50)."
  - "Evaluation validation caps the audit at 4 pairs per stratum, which is narrower than candidate B's audit of every selector-disagreement pair in the submitted cell (expected about 30) and contrary to review R1's point that audit coverage must be broader for absolute ceilings; either audit all selector-disagreement pairs plus a sample of shared-decision and no-answer-cell pairs, or state the reason for the cap in the Dropped table."
  - "Candidate B items dropped without a stated reason must be kept or listed in the Dropped table with a reason: the C-0079 evidence on rare-cell detectability (planted 3.0-unit ceiling detected in 6.8% of panels) and the Bonferroni propagation of the clipped ceiling within bootstrap replicates; the side readings on C-0059 and C-0047; per-discordant-pair trace reading (tail confidence, tokens, call count, execution provenance); and the parking-lot idea of a cheaper second attempt."
  - "Brief 'What would prove it wrong' omits the second registered contradiction stated in the synthesis body and prereg: a calibrated lower bound placing the shorter-attempt selector's ceiling above 2.0 utility units also contradicts C-0060's joint prediction."
```
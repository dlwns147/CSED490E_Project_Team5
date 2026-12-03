I checked the synthesis against both candidates and both reviews and found no real faithfulness or validity problem, so I'm approving it. Every substantive item is either kept or dropped with a stated reason, the fatal flaws the reviews found in candidate B are handled, and no claim's status is changed without evidence.

## 1. Dropped items
- **Candidate A's proposal** is kept in full: the confidence-versus-fallback split, using only the first-attempt snapshots, keeping generated length apart from charged cost, bounds for unresolved labels, and the sanity check that each ceiling lies between max(0, E[D]) and E[max(D, 0)].
- **Candidate B's Proposal 1** keeps its label-free inventory, its purchase-cost model, its historical numbers and its links to other threads. Its stopping rule was dropped, and the reason is given.
- **Candidate B's Proposal 2** (3–5 GPU-hours of fresh seeds) was dropped, with the reason from review R1: rerunning the unchanged script also runs later stages, and more seeds on the same problems do not add independent problems.
- **B's use of the stored seeds 1–6** and **B's change to the shorter-attempt selector** were dropped with stated reasons.
- **B's power gate** (MDE ≈ 2.80·s_D/√170, where MDE is the minimum detectable effect) was replaced by computing the MDE for each linear contrast before any confirmatory run, plus a separate calibration of the joint threshold. This follows R1's point that power must target the joint decision.
- **B's parking-lot idea**, a cheaper second attempt, is kept in the parking lot.

## 2. Distortion or misattribution
- B's break-even accuracy of about 0.79 is correctly shown as an illustrative calculation under an exchangeability assumption, not as a measured conditional prediction.
- The historical numbers (45.6% accuracy at 9.30k tokens, 50.6% at 18.61k, 53.5% at 18.61k; selection rates 0.70 vs 0.56 on 27 pairs and 0.79 on 24 pairs) match the reviews' checks against the local records. They are labelled as unaudited.
- C-0079, the rare-cell calibration result, is quoted correctly: 6.8% detection at failure probability 0.05 and 96.6% at 0.5, over 500 synthetic panels of 170 problems. It is framed as motivation for a calibration, not as power for this experiment.

## 3. Conflicts
All three conflicts are turned into actions to be measured with zero GPU-hours, rather than settled by argument:
- whether purchase cost erases the selector advantage;
- whether the answer fallback explains the advantage;
- whether the 0.79 break-even should be carried forward.

## 4. Review flags
- **R1 and R2 found a halved bound in B.** B's gap bound, 100·P(disagree)/2, has no justification for the factor ½. The synthesis replaces it with the corrected bound 100·P(selectors differ), tightened by requiring Y1≠Y2 (the two attempts differ in correctness). It also states that a small gap cannot refute C-0060.
- **B's changed shorter selector** is excluded from the target comparison.
- **B's decision table**, which used invalid support and refutation criteria, is replaced. Support now needs a lower bound above 2.0 for the confidence selector and an upper bound below 2.0 for the shorter selector. Refutation needs an upper bound below 2.0 for the confidence selector, or a lower bound above 2.0 for the shorter selector.
- **B's inconsistent 3.2-unit test case** is replaced. I recomputed the new test case 4: across both orientations, CONF-TAIL averages +50 utility units and SHORT averages −50. That gives a contrast of 100, ceilings of 50 and 0, and a ceiling difference of 50, all as stated.
- Neither review suspected fabrication.

## 5. Machine-readable blocks
- No claims are added, so the next free claim ID (C-0082) is correctly unused. No status is promoted.
- The preregistration is complete. It has hypotheses, a design, a baseline, data, seeds, a sanity check, metrics, an inference plan, a decision rule, a budget and pseudocode.
- Deferring a numerical MDE is stated openly. It is acceptable because this is a descriptive pilot that cannot change any claim status, and every confirmatory branch requires a separate power calibration first.

## 6. Readability
- IDs are explained at first use: C-0060, C-0059, C-0047, C-0061, C-0079, E-0048 and E-0049, and the baselines PROV2, PHP and ASC-2.
- Two minor points, neither enough to reject:
  - The brief says "utility units" without restating the definition U = 100·accuracy − 0.5·ktok (ktok = thousands of tokens). The PI knows this definition from the project rules.
  - The synthesis cites `check_feedback.md`, which is not among the files I was given. It appears to be feedback from an earlier check, and the item it supports (auditing every selector disagreement) is consistent with both reviews.

## 7. Research overview
The synthesis has no `research-md` block, so there is nothing to check here.

```verdict
approved: true
issues: []
```
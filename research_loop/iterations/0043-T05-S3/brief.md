**What changed.** We separated RESTART’s recorded recovery of unfinished attempts from the shorter-answer successor, and retained encouraging descriptive frontier comparisons without treating them as confirmation.

**Question.** C-0100 asks whether RESTART improves accuracy per token beyond measured baselines on Euler and MathConstruct without answer-time checks.

**Result.** E-0100, the fresh Euler comparison, records +2.65 accuracy percentage points over one attempt for +3.75 thousand generated tokens across 170 problems and six cyclic seed rotations. RESTART is descriptively about 1.8 points above a matched-cost mixture of one attempt and agreement stopping, without an interval. Superiority over the complete baseline frontier remains unknown.

**Why we think so.** The policy and scoring records were inspected, but this is not a new audit. The shorter-attempt cutoff is already described in a verified paper. Mechanism explanations remain reasoning or pilot evidence.

**What would prove it wrong.** A properly matched, fully charged comparison could eliminate the apparent frontier advantage; audited traces could also overturn its proposed explanation.

**Disagreements.** The models differ on mechanism ranking, whether the third-attempt forecast is usable even as a lower bound, and whether existing records suffice.

**Next.** Design one bounded submission-and-cost diagnostic after checking record sufficiency: zero GPU-hours if existing fresh records suffice. We do not know the cost of missing generation yet; a dry run is the cheapest way to establish it.

_Synthesis by codex, checked by claude._

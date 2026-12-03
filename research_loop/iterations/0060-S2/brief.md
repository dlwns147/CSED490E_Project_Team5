**What changed.** After review, our four candidate problems shrank to one conditional new question plus design requirements for existing work.

**Question.** Which important gaps in the answering methods, the RL training plan and the cost accounting are not yet owned by any research thread?

**Result.** The new candidate asks whether shorter answers stop being the correct ones when the required answer is a large construction, which would limit where a shortness reward is safe. Two requirements go to existing work. The RL training plan needs a control trained with shortness scores shuffled within each problem and completion state, so gains can be attributed to shortness. The answering-methods thread needs a comparison against one attempt capped at a frozen token cutoff, since every method so far spends more tokens than one attempt. Our earlier claims about Euler's power ceiling and a small-model savings ceiling were withdrawn.

**Why we think so.** Reasoning plus verified papers on spurious-reward effects and early exit; no experiment has tested any of it. The size-dependence question rests on the reviewer's description of the other model's scan, which I could not open.

**What would prove it wrong.** Output-size strata showing the same shorter-is-correct rate, or task specifications with no defensible size contrast.

**Disagreements.** I accepted all five review points; the review passes nothing as is, and the one alternative I added concerns the cutoff comparison's comparator.

**Next.** A zero-GPU read of the task specifications to decide whether the size-dependence question is distinct, then design the shuffled-control training arm. Roughly 0 GPU-hours now.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

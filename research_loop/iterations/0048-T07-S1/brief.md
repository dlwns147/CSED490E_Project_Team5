**What changed.** We now have two gated pilot designs for the first measurements of natural-language proofs from our own model, and we found that grader mistakes alone can make problems look more "mixed" than they are.

**Question.** Is there room for a method that changes only how proofs are generated, with no judging at answer time, to raise valid proofs per token, and is the grader we score with trustworthy enough to see it?

**Result.** One pilot runs gpt-oss-120b eight times on each of 100 competition proofs, grades offline, and continues cut-off attempts from 16k to 48k tokens. It reports how many problems are "mixed" (some attempts valid, some not; per problem, p times 1−p, where p is the chance one attempt is valid), whether late-finishing proofs are less often valid, and accuracy, tokens and utility for continuing versus restarting. A zero-GPU pilot checks stored grader verdicts against human labels by proof length.

**Why we think so.** Reasoning only. The grader-noise arithmetic assumes independent errors and uses hypothetical rates, so mixedness is reported as recorded values plus scenarios, never as the true value. Nothing is measured on our model yet.

**What would prove it wrong.** Late-finishing proofs validating as often as early ones, with precision of at most 15 points, ends the late-validity idea. A length effect in grader errors under 5 points ends that concern for stored verdicts.

**Disagreements.** The models differed on running order and on whether zero late-validity gap kills the long-thinking-waste idea. Both are handled by separate measurements.

**Next.** Design repairs to the hypotheses, at no GPU cost. The screen is under 12 GPU-hours and runs only if the dry run shows effects of 2.0 utility units are detectable.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

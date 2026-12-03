**What changed.** The natural-language proof thread now has nine competing explanations for where generation-side savings could come from, or why there might be none, instead of an open question with no mechanism.

**Question.** Why might a method that only changes how proofs are generated (stopping, restarting, budgets, training), with no judging at answer time, raise valid proofs per token, and what should we measure first?

**Result.** The explanations are: completions cut off by the token cap; an early route choice that locks in success or failure; errors that pile up step by step; wasted long thinking; harder problems simply producing longer attempts; few problems where some attempts succeed and others fail (which limits two-attempt reselection only); grading or cost-accounting artifacts; a grader that errs differently on long and short proofs; and wrong final answers.

**Why we think so.** Reasoning only, plus verified papers on other settings. There are no proof measurements on our own models.

**What would prove it wrong.** Each explanation has its own falsifier. For example, if our models have many mixed problems (average p(1−p) of at least 0.08), the "little room for reselection" explanation dies.

**Disagreements.** The reviewers differ on whether one model's restart criterion and capability ceiling are fatally flawed. Both are now restricted. Whether numerical thresholds can be set before calibration is unresolved.

**Next.** First, a zero-GPU audit of grader error by proof length on human-labelled proofs. Then a fresh screen of 8 attempts per problem on about 100 problems, graded offline with an adjudicated subsample. The budget target is about 4–8 GPU-hours, which is a guess; a 10-row dry run will measure it.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

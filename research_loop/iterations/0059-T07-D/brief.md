**What changed.** The first proof-generation experiment for Part P is fully designed again after a review. It now compares a "force the proof at 16,000 tokens" policy against measured baselines directly, instead of claiming to show when useful thinking happens.

**Question.** For gpt-oss-120b on hard competition proofs, with no checking at answer time, does forcing the proof once an attempt has thought for 16,000 tokens beat plain single attempts, token-matched caps, first-finished and restart policies on accuracy and tokens?

**Result.** One planned run: 100 Open Proof Corpus problems × 8 fresh attempts to 48,000 tokens, with each attempt still thinking at 16,000 tokens forked once into a forced proof. Cost, accuracy and utility are computed per problem for every policy. The review's seven findings were accepted: the utility formula is now exact, the cap stays at 16,000, one strict grading rubric is used for both automatic judges, and all checks run before the main generation.

**Why we think so.** Reasoning only, plus verified papers on forcing answers early for final-answer math. No proof from our own model has been graded yet.

**What would prove it wrong.** If the forced policy loses more accuracy than the tokens it saves are worth in utility, or a simple token cap does as well, the forced-proof idea is dropped as a method. The run does not decide the mechanism either way.

**Disagreements.** None remaining on the design. The reviewer found the mechanism reading, the accounting and the grading chain unsound, and those points were accepted. We differ only on the second judge: we use a second model with the same strict rubric instead of the Open Proof Corpus judge.

**Next.** A zero-GPU grader audit and a simulation check, then a 10-problem dry run, and the main run only if the computed detectable effect passes. At most 14 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

**What changed.** Nothing new is known about the model's behaviour yet. We found that the earlier test design would have discarded every stored attempt (it filtered on a finish label the code never writes), and we now know which confidence quantities stored data can and cannot supply.

**Question.** Can stored Euler attempts measure the claim C-0083: when two attempts at the same problem disagree on correctness, is the wrong one written with higher final-message confidence?

**Result.** We propose a zero-GPU check, at most 3 CPU-hours. It counts, with stated denominators, how many attempts carry the stored final-message confidence values, and it tests the analysis code on synthetic examples. Only if enough problems qualify (at least 20) does it compare the within-pair rate with and without the first stored value. The within-pair rate is how often the less confident attempt is the right one, out of pairs with exactly one right answer. The first stored value may be a formatting token that inflates confidence for short messages.

**Why we think so.** Code reading, checked by both reviewers. Nothing has been measured on stored rows, and in this session the input files could not be found.

**What would prove it wrong.** Stored rows in which the confidence values are missing for most pairs would make the claim untestable on these data. That would be "infeasible", not "false".

**Disagreements.** One reviewer wanted the comparison with and without the first value done now. The candidate and the other reviewer wanted it kept for later. It is included only as a description, because with about 50 problems it can detect only changes of roughly 39 percentage points or more.

**Next.** Run the check. If the files are missing, a small regeneration with full token logging (a few GPU-hours) is the only route.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

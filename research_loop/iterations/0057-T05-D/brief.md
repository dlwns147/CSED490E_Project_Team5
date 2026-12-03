**What changed.** The RESTART thread's two designs were rejected once and are now narrower: the Euler design no longer claims to identify why attempts get stuck, and both designs have a computed power check that can stop them before any large run.

**Question.** If a first attempt has not submitted an answer by 16,000 generated tokens, is it better to keep going or to start fresh, and does the earlier recorded gain of RESTART (start one fresh attempt if the first does not submit within 38,000 tokens) over keeping one attempt survive full token accounting and grading checks?

**Result.** Experiment 1 (Euler) re-samples continuations from the exact state of still-running attempts at message boundaries after 8,000 and 16,000 tokens. It compares the chance of submitting soon within each problem, and compares keeping an attempt against replacing it with a fresh one over the same extra 8,000 tokens, scored on accuracy minus a token penalty. Experiment 2 repeats the RESTART comparison on MathConstruct against keeping one attempt, ASC-2 (stop if two answers agree, else buy a third) and a keep-the-shorter-attempt rule.

**Why we think so.** Reasoning only. The recorded Euler gain (+2.65 accuracy points for +3.75 thousand tokens, experiment E-0100) is not audited. A verified paper on early wrong commitments in long reasoning motivates it but does not test it.

**What would prove it wrong.** The fresh-restart arm not beating continuation on utility, or the corrected gap including zero after audit.

**Disagreements.** The reviewer rejected the first draft on six points; this version adopts or adapts all of them. The reviewer has not yet re-checked it.

**Next.** A computed power check first, about 1 GPU-hour for Euler and 1.5 for MathConstruct. Full runs follow only if powered: about 10 GPU-hours (Euler) and 5 (MathConstruct).

_Written by claude, checked by codex — not approved by the review (codex); read with care._

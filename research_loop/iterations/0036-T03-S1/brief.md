**What changed.** The confidence-reversal question now has a power check that can actually be computed before any GPU is used, because the logger's stored per-token values allow a content-only proxy once the token positions are confirmed.

**Question.** On Project Euler, do wrong attempts really sound more confident in their final message, or is that an artefact of how the logger built its statistic?

**Result.** Both models propose one staged pilot, which is not yet queued:
1. A one-hour CPU replay of the logger confirms which stored positions are formatting tokens rather than answer text.
2. The stored paired attempts (seeds 14 to 17) give the variance and the number of usable problems.
3. A minimum detectable effect (the smallest difference the panel would reliably notice) is computed and compared with a material effect. The material effect is the rate change worth 2 utility points.
4. Only if both checks pass is a fresh, fully logged panel of 2 or 4 attempts per problem generated. Its cap is 16 GPU-hours of compute including a timing run, not wall-clock hours.

**Why we think so.** The logger facts are read from the code. Everything else is reasoning only.

**What would prove it wrong.** If wrong answers' content-only confidence is clearly higher than right answers', the artefact story is wrong. An inconclusive result refutes nothing.

**Disagreements.** The models differed on whether near-chance results could retire the shortcut hypothesis. The answer is no: pilots change no claims, and opposite effects can cancel. Whether power suffices is still unknown; step 2 answers it.

**Next.** Steps 1 and 2 (about two CPU-hours), then the gate.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

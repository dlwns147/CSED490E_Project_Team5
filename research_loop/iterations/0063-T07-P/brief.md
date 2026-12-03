**What changed.** The proof thread's first experiment is now a small restart-policy pilot computed from ordinary independent proof attempts, with no forking. After review, its claims say only what those attempts can actually show.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, does stopping long attempts at a token cutoff and starting fresh give better accuracy for the tokens spent than one long attempt?

**Result.** The lead candidate is C-0138: restart at a cutoff chosen on half the problems, then tested on the other half. It is compared with one 48,000-token attempt, a cost-matched mix of short and long attempts, a short-thinking-chain baseline and simply lowering reasoning effort (C-0140). Two more ideas run in parallel or later:
- a cascade that tries gpt-oss-20b first and falls back to gpt-oss-120b only if the small model does not finish (C-0141), in a separate arm;
- forcing the proof at 16,000 tokens (C-0139), deferred until the pilot has measured how many attempts it would affect.

**Why we think so.** Reasoning only. The formulas are exact for independent attempts. No proof from our own models has been graded yet.

**What would prove it wrong.** Restarting is out if its utility gain over one long attempt is clearly below 2 points. The budget policies stop mattering if lowering effort is just as good.

**Disagreements.** None remain. The review's corrections were all adopted.

**Next.** Design and dry-run the pilot: about 100 problems × 8 attempts plus medium-effort and gpt-oss-20b arms, graded offline. The planned cost is about 12 GPU-hours, after a dry run of under 1 GPU-hour.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

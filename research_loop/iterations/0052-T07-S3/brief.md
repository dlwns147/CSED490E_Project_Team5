**What changed.** The six candidate explanations for wasted tokens in our model's natural-language proofs were sharpened. Only one of them, that late-finishing proofs are less often valid (C-0120), can be decided by the planned first screen alone.

**Question.** Which mechanism could let a method that only changes generation, with no answer-time judging, produce more valid proofs per token? Which measurement separates the mechanisms most cheaply?

**Result.** The screen runs gpt-oss-120b eight times on each of 100 competition proofs. It continues attempts cut off at 16,000 tokens up to 48,000 and grades offline after a grader audit. It compares late and early finishers. It also reports yield (valid proofs per charged token) and, for continuing, restarting and first-finished-of-k against single attempts: accuracy, all charged tokens, active-parameter-weighted tokens and utility (100 × accuracy − 0.5 × thousands of tokens).

**Why we think so.** Reasoning only. No proofs from our model exist yet.

**What would prove it wrong.** If late and early finishers are equally valid (interval within ±8 points, detectable effect at most 15 points), C-0120 dies. Early route lock-in and yield gains from thinking caps would remain open.

**Disagreements.** Which late-versus-early endpoint to make primary, and whether the screen separates more than censoring. A zero-GPU simulation with planted mechanisms decides both.

**Next.** Design one pilot with a 10-problem dry run, at most 12 GPU-hours.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

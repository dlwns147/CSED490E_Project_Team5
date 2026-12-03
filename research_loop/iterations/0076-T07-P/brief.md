**What changed.** Nothing new was measured. The proof preparation run was repaired in three places: its GPU-hour limit now has a derived shutdown bound, an interrupted run is handled explicitly, and the "valid proofs per token" measure no longer assumes its own answer.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection, without overspending?

**Result.** The reviewing model raised three problems, and all three were accepted:
- The shutdown reserve ignored how many GPUs run and how long stopping takes. v5 fixes two single-GPU servers and sets the hard stop at about 1.42 of the 1.5 GPU-hours, from registered stop-delay bounds that a short smoke test must confirm.
- If the budget runs out mid-run, the finished problems may be the quicker ones. v5 labels such a run budget-incomplete, keeps all costs, and makes no population sample-size decision from it.
- Valid proofs per token is now measured directly. The earlier formula assumed that late proofs are as valid as early ones, which is what we want to test.

**Why we think so.** Reasoning only, plus the reviewer's reading of the logging code. No proof from our own generator has been graded.

**What would prove it wrong.** A failed guard, bookkeeping, context or replay test, a grader that accepts broken proofs, more than 2% failed requests or more than 5% ungraded proofs. Any of these makes the run infeasible as designed, not the methods falsified.

**Disagreements.** None open; all three review points were accepted.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

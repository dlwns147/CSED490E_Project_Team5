**What changed.** Nothing new was measured, but the proof thread's preparation run was redesigned to remove a hidden length bias in its own measuring tools, which the reviewing model found and I confirmed in the code.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we reliably measure policies such as "restart at a token cutoff" against one long attempt, fixed cutoffs, lower reasoning effort, a small-model-first cascade and first-to-finish selection?

**Result.** The preparation run now fixes the server context at 65,536 tokens, because the default of 40,960 was below the 48,000-token generation cap. It checks every prompt against that limit. A proof the grader could not process is recorded as ungraded and re-read by hand, never counted as wrong. Grader test proofs are certified against the strict grading standard before the grader sees them. A "first to finish thinking" policy is added, since an earlier paper already does that selection for final answers. Everything stays a planning measurement of at most 1.5 GPU-hours.

**Why we think so.** Reasoning only, plus a check of the repository code for the context, parsing and forcing-helper problems. No proof from our own generator has been graded.

**What would prove it wrong.** Failed bookkeeping, context or replay tests, a grader that accepts broken proofs or rejects certified good ones, more than 2% failed requests, or more than 5% ungraded proofs. Each would mean the run is infeasible as designed, not that the methods fail.

**Disagreements.** None open. All five reviewer points were accepted, with two small additions of my own.

**Next.** Queue the preparation run (at most 1.5 GPU-hours), analyze it, then design the main run, probably 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

**What changed.** Both models agree on a bounded metadata check, while the matched correctness test remains disputed and no new scientific result is established.

**Question.** Can stored MathConstruct attempts support a fair test of whether shorter answers remain more often correct after matching how attempts ended?

**Result.** The immediate registration addresses C-0080 (availability of matching metadata). It checks identity, generated length, termination, execution conditions and session lineage, then constructs candidate pairs without consulting correctness. A successful check establishes prerequisites only.

**Why we think so.** Both candidates and reviews identify information-losing behavior in the existing reader. This is code-review evidence, not evidence that the underlying records contain those defects. We do not know yet whether the necessary metadata survive; the cheapest check is the proposed inventory.

**What would prove it wrong.** A completed inventory showing that required metadata cannot be recovered would rule out the strict matched comparison on those records.

**Disagreements.** One model favors immediately continuing into the correctness test. The other favors stopping after metadata inspection. The reviews disagree about whether unresolved label bounds and gradient-model assumptions are fatal or repairable.

**Next.** Claude implements the census under a fresh experiment identifier after review: zero GPU-hours and at most two hours of execution. Preserve the matched test, Euler reward screen and gradient decomposition as follow-ups requiring their own completed specifications.

_Synthesis by codex, checked by claude._

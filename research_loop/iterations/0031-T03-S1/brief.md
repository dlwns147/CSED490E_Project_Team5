**What changed.** We separated a test of confidence measurement from a test of joint behavioural signals, without obtaining new behavioural evidence.

**Question.** Does C-0053, the latent confident-shortcut hypothesis, explain wrong Euler attempts with fewer tool calls and higher confidence, or does the confidence signal partly reflect logging?

**Result.** Both models propose fresh independent attempts with complete token logging. The shared design compares legacy confidence, retained final-message content confidence, and whole-trace confidence. A conditional calls–confidence association remains useful to investigate, but cannot uniquely identify a shortcut mode.

**Why we think so.** The support is code inspection reported by the reviewers and mathematical reasoning, not an audited behavioural experiment. Structural-token contamination has an exact decomposition; its actual effect is still unknown.

**What would prove it wrong.** A properly powered content-confidence comparison could contradict a specified reversal prediction. Logging failure would make the test infeasible; wide intervals would leave it imprecise.

**Disagreements.** The reviewers disagree about prioritizing measurement decomposition or conditional correlation. They also leave unresolved whether to generate two attempts across Euler or eight on a historically selected subset.

**Next.** Complete the execution specification and endpoint-specific power assessment. We do not know yet whether either panel is adequately powered. The cheapest next check is a zero-GPU specification and variance-source review. Proposed generation allocations range from up to 8 GPU-hours to a separate 14 GPU-hour cap; neither is approved for launch. No runnable preregistration or claim promotion is emitted.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

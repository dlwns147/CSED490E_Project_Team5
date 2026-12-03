**What changed.** We replaced an incomplete reward-screen registration with one bounded Qwen3-4B pilot and narrowed what the later diagnostics can establish.

**Question.** Can shorter MathConstruct attempts carry correctness information beyond simply finishing, before we spend compute on reinforcement learning?

**Result.** Generate eight fresh attempts on each of 64 development problems, with offline grading and complete token accounting. Compare termination-controlled shortness, finish-only, majority, and shuffled scores. Stop after calibration if capability, precision, instrumentation, or runtime is inadequate.

**Why we think so.** Historical shorter-attempt discrimination is recorded from an audited experiment on another model. The fresh-model mechanisms and power estimates remain reasoning and planning assumptions. Part B still has no fresh measurement of its own in this bundle.

**What would prove it wrong.** Precise negative residual alignment would undermine shortness as a correctness-aligned reward; poor precision would leave the question unresolved.

**Disagreements.** The models differ on panel size, model-scope bookkeeping, and later training controls. The existing Qwen3-8B claims cannot be decided by Qwen3-4B measurements.

**Next.** Submit this single pilot for approval and queue admission, with a hard ceiling of 4 GPU-hours. No experiment has been queued by this response; the previously blocked registration is replaced here. We do not know yet whether fresh alignment is detectable—the bounded calibration is the cheapest check. Continue S2 population and model-scope work while the experiment proceeds.

_Synthesis by codex, checked by claude._

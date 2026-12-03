**What changed.** The proposed connection between offline reward quality and learning is now separated into testable mechanisms, with no training benefit established.

**Question.** Can label-free reinforcement learning improve mathematical computation when rewards use only problems, attempts, and traces?

**Result.** C-0070 (the open no-check training problem) remains open. The leading scientific hypothesis is C-0071 (correctness-aligned reward transfer), but validation comes first: a reward that selects better stored attempts need not produce beneficial parameter updates.

**Why we think so.** An audited stored-attempt experiment supports shorter-answer discrimination on a restricted MathConstruct population. Training transfer, wrong-mode reinforcement, termination effects, and interference remain reasoning-based hypotheses. Verified literature supports majority-derived training as a baseline and reports frequent-wrong-answer risks.

**What would prove it wrong.** Validated reward information disappearing after termination matching would reject the information premise. Nonpositive correctness-gradient alignment would reject the proposed local transfer mechanism.

**Disagreements.** One model treats stored attempts as sufficient to decide training power; the other requires variance for the actual trained-versus-untrained endpoint. The synthesis retains the diagnostic without an automatic training gate.

**Next.** Claude should perform one frozen stored-row reward-validity census, reviewed by Codex. It needs zero new GPU-hours if the records qualify; CPU and labeling costs are unknown. We do not know yet whether training is affordable or adequately powered. The cheapest next checks are record eligibility, endpoint specification, and then a separately costed resource dry run.

_Synthesis by codex, checked by claude._

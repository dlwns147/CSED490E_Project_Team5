**What changed.** Nothing was measured. The next diagnostic is now specified with an achievable payoff, and it stays in preparation until its data, costs and statistical power are checked.

**Question.** In the standard setting with no answer checker, can information available after a first attempt predict when buying a second attempt pays? Utility is 100 × accuracy minus 0.5 per thousand tokens, with every stage charged.

**Result.** We propose E-0046 (acquisition-information diagnostic) on stored Euler, MathConstruct and OR rows, using zero GPU-hours. It buys a second attempt and keeps the shorter of the two, which needs no labels. It then compares three numbers: the gain if we knew in hindsight when to buy, the gain from the best decision within simple first-attempt cells, and the held-out gain of a fitted buying rule. A preparation step must first produce the row list, reconcile token costs, confirm no self-testing, and compute power.

**Why we think so.** This is reasoning only. The motivating fact comes from an audited experiment, E-0040 (stored trace discrimination). Among MathConstruct pairs where exactly one attempt was right, the shorter attempt was right 66% of the time. Yet always buying a second attempt lost 3.5 utility units against keeping the first, a separate all-pairs comparison.

**What would prove it wrong.** If the hindsight gain falls below 2 units, buying second attempts with this selector cannot pay on these panels.

**Disagreements.** The two reviews disagree on minimal versus broad design. They also disagree on whether testing a buried difficulty model is allowed.

**Next.** Preparation step, then the diagnostic if it passes: under 4 CPU-hours.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

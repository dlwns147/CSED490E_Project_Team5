**What changed.** Nothing has been measured yet. The plan narrowed from five hypotheses at once to one fully specified, zero-GPU test of the only label-free reward signal we have seen so far.

**Question.** On stored MathConstruct attempts, is the shorter of two attempts still correct more often than chance once the two are matched on how they ended (finish reason, truncation, execution conditions)? Or is the earlier signal explained by termination?

**Result.** E-0040 (the stored-attempt trace-discrimination experiment) found that the shorter attempt was correct 66% of the time against a 50% chance baseline. This was within pairs with exactly one correct attempt, on 276 problems × 12 stored inference seeds of one recipe. The seeds are not independent training runs. We registered a test that re-checks that rate on termination-matched pairs, with every label in the matched pool re-validated against the problem statement (up to 600 attempts), worst-case bounds for unchecked labels, and a new loader. The old loader silently overwrote duplicate rows and turned missing token counts into zero.

**Why we think so.** Reasoning only. The 66% figure comes from an audited experiment, but only under recorded labels and without termination matching.

**What would prove it wrong.** A validated matched interval lying wholly on one side of 50% refutes "termination explains shortness". An interval containing 50% is imprecise, not support.

**Disagreements.** One model wants to also measure a majority-vote reward (the label-free reward used by test-time reinforcement learning (TTRL), which rewards agreement with the most common answer) and reward–correctness covariance now. The other defers them. Both models treat the majority-vote reward as ill-defined on construction problems.

**Next.** We don't know yet whether the stored rows contain enough matched pairs, or whether the test has enough statistical power. The cheapest check is the field census plus the blind power gate: under 2 CPU-hours, 0 GPU-hours. Validation by Claude takes up to 12 hours on top.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

**What changed.** The "confident shortcut" idea was split in two: the tool-call half stays unresolved, and the confidence half shrinks to one narrow claim. That claim is that the final message of a wrong attempt is written with more confidence than that of the right one. Whole-trace confidence already favours the right attempt within Euler pairs.

**Question.** Within two attempts at the same Euler problem where exactly one is right, does the model's confidence in its final message point to the wrong one?

**Result.** We propose one zero-GPU diagnostic (E-0052) on stored Euler pairs from seeds 14/15 and 16/17: 24 and 27 one-right pairs, chance rate 0.5. It runs in steps:
- check that the stored final-message probabilities are complete and line up with the answer text;
- audit the grading;
- compute the smallest detectable effect;
- only if that is at most 0.20, measure how often lower final-message confidence picks the right attempt.

**Why we think so.** The support is stored observations only, without intervals. Pooled across 340 attempts, final-answer probabilities favour wrong attempts (area under the ROC curve 0.38–0.44, chance 0.5). Within pairs, tail confidence favours the right attempt (0.79 and 0.70). The window-minimum confidence, the lowest average confidence over any 1,024-token stretch, went 0.33 and then 0.59, so it is not stable. Why any reversal happens is unknown.

**What would prove it wrong.** A rate with its interval at or below 0.5, after both gates pass.

**Disagreements.** One model tests on a small joint panel and the other on the large earlier data; one reviewer favoured each. Whether longer traces mechanically lower the window minimum can only be described, not tested, without per-token data.

**Next.** About 6 CPU-hours, 0 GPU-hours. The test of the tool-call half on the earlier, larger data comes after.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

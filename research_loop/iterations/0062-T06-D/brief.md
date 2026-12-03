**What changed.** The two Part B pilot designs now rest on the real calibration data from the untrained-model screen, and we found that the key finishing-versus-forced-answering test may be too weak to run on 64 problems.

**Question.** When a small label-free update teaches Qwen3-4B to finish, or to finish short, on MathConstruct (constructive math problems), where do accuracy changes come from, and does it beat cutting the frozen model's thinking short?

**Result.** The training pilot now has three reward types (finish only, finish-short, and finish-short with the shortness ranking shuffled among finished attempts). It trains only on problems that give a learning signal. A step 0 and a simulated power check decide beforehand which arms are worth running. A cost ladder keeps it under 16 GPU-hours. The cheap frozen pilot continues capped attempts and adds the non-thinking baseline, each gated separately.

**Why we think so.** The accuracy decomposition is exact algebra. Calibration on 10 problems (80 attempts, not yet audited) shows only 32.5% of attempts finish and 57.5% hit the cap. All hypotheses remain reasoning only.

**What would prove it wrong.** Newly finishing answers being much more accurate than the frozen model's forced early answers, or precision moving against the frozen shortness–correctness relation when the update is local.

**Disagreements.** The reviewing model wanted the stratified shuffle to replace the full shuffle; we added it but kept the full shuffle as a separate, deferred experiment.

**Next.** Queue both pilots: up to 16 and 4 GPU-hours. If the simulated power is too low, the finish-only arm is cancelled before training.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

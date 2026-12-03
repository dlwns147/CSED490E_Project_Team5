**What changed.** The reader question is now a small validity check attached to the running Part B screen, after the review showed the earlier design could not separate reference leakage from format enforcement or grader artifacts.

**Question.** Do the label-free rewards in Part B's screen (finish-only, shortness, majority vote) depend on the reference solution's answer shape, and is any such dependence aligned with valid mathematics?

**Result.** The benchmark parser used for those rewards reads the reference solution's answer type and nesting, and the same parser sets the recorded correctness label. We propose a zero-GPU replay of E-0102 (fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts). It compares that parser with a reader built only from the public problem and format text. Label-free bounds limit how much each reward can change, and a manual audit against the public specification checks whether changes are valid. Multiplicity and degenerate-answer questions are deferred.

**Why we think so.** Code reading and algebra only. The 80 unaudited calibration rows give a weak hint that the effect is small.

**What would prove it wrong.** Three or more rows differ and an adjudicated reward-correlation shift of at least 0.005 appears (the reference matters), or the recorded and adjudicated results disagree (the grader is the problem).

**Disagreements.** None remaining on direction. We adopted the reviewer's seven fixes, two with changes of our own. No claim status changes.

**Next.** Stay in design. Claude must supply the frozen command, manifest, passing tests and a logged dry run; then about 1 CPU-hour plus a small audit, 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

**What changed.** The review showed that the earlier belief "the answer reader is probably already fair" rested on a wrong reading of the generator code, so that belief is now only a hypothesis about one reader comparison, and the design was tightened.

**Question.** Does the stop-when-two-answers-agree baseline (ASC-2) stop too rarely on MathConstruct because its text comparison splits identical answers, or are valid constructions genuinely different, or would a better reader only look better through false merges?

**Result.** One zero-GPU pilot that replays ASC-2 under three readers on the existing fresh attempts of E-0101 (the fresh MathConstruct restart run: 276 problems, 5 seeds). The better reader uses only the answer text, never the reference solution. The pilot now also counts answers accepted despite a format error, audits pairs that both readers keep apart for missed equivalences, and uses a token formula that counts both gained and lost stops.

**Why we think so.** Reasoning from reading code only; nothing has been measured. The generator also feeds format hints derived from the reference solution back to the model in every arm, so all results are labelled as conditional on that.

**What would prove it wrong.** A rise in stop rate whose lower limit is at least 5 points, or 10% or more of newly merged pairs being really different answers.

**Disagreements.** Both models agree the reader question matters. One point stays open: the reviewer wants runnable code and a dry run before admission, and this stage can only write text, so Claude must supply them first. Escalated.

**Next.** Claude supplies the dry run and manifest, then the replay runs (under 1 CPU-hour, 0 GPU-hours). If the reader turns out to be fair, close this thread.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

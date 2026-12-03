**What changed.** The check of whether Part B's label-free rewards depend on the reference answer shape is now two zero-GPU steps. The first builds and tests the tooling, and the second runs the comparison only after Codex approves the first. The review also exposed a wrong assumption: the shortness score cannot change between readers.

**Question.** Do the finish-only, shortness and majority-vote rewards in E-0102 (the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts) change when the benchmark parser is replaced by a reader built only from the public problem and format text? If so, does the change favour valid answers?

**Result.** Step one freezes the public-text schema, runs tests and replays 80 calibration rows. Step two compares the two readers on the full panel and gives lower and upper bounds on each reward's alignment with validity, since not every answer can be hand-checked.

**Why we think so.** Reasoning and source-code reading only. The replay has not yet run, because the command was not approved in this session.

**What would prove it wrong.** Three or more answers change status and a reward-validity shift of at least 0.005 appears, which would mean the reference shape matters.

**Disagreements.** None. All five review objections were accepted, one with a modified mechanism.

**Next.** Approve and queue step one (about 15 CPU-minutes), then step two (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

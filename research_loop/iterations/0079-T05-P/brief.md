**What changed.** The instrument check for the Euler/MathConstruct restart experiment is now purely descriptive. The unsupported audit bound and the power formula are dropped, and the cutoff rule is fixed as a hard token cap.

**Question.** Can logs of the existing solver, cut at a smaller token limit, stand in for runs at that limit? And how often does the real server reproduce the same tokens for the same seed?

**Result.**
- Only actual capped runs count as observed. Replayed outcomes are reported as conditional, and bounds without assumptions treat everything else as unknown.
- The earlier rough claim that shared random samples are needed is withdrawn. Whether the later comparison can detect a 1 to 2 point effect will be decided from fresh calibration runs, not from a formula.
- The two restart claims are rewritten to say the first attempt is hard-capped. A test case shows this rule differs from stopping at request boundaries.
- The check compares direct 8,000-token runs with the first 8,000 tokens of long runs, in default and batch-invariant serving.

**Why we think so.** Reasoning from the solver code and the vLLM documentation. Nothing has been run.

**What would prove it wrong.** A mock mismatch, a misclassified outcome, a missing request in the cost inventory, or a test case where the two cutoff rules coincide.

**Disagreements.** None open. The reviewer's three objections were all accepted.

**Next.** Instrument check: 15 problems, at most 1.5 GPU-hours. Then the full-experiment design review (about 12 to 14 GPU-hours), admitted only if calibrated detectable difference is at most 2 accuracy points.

_Written by claude, checked by codex._

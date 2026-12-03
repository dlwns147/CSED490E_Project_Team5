**What changed.** The reader question now has a runnable design, and reading the code showed that the current answer reader probably cannot extract answers whose braces are nested two levels deep, which the benchmark's own parser handles.

**Question.** On MathConstruct, is the stop-when-two-attempts-agree baseline (ASC-2) held back by how it compares answers, by valid constructions that really differ, or would a better reader only look better through artifacts?

**Result.** One pilot experiment, about 6.5 GPU-hours to generate fresh, fully logged attempts (5 seeds, 276 problems) and under 1 CPU-hour to analyse them. It replays ASC-2 and plurality voting under three readers: the current one, one that only fixes brace nesting, and one that uses the benchmark's own parser without running its validity checker. That separates "wrong extraction" from "wrong equality". It splits any accuracy change into real agreement and a different fallback attempt. It also audits the newly merged answer pairs by hand and checks whether wrong answers pile onto trivial objects (descriptive only).

**Why we think so.** Reasoning plus reading the code. No measurement has been made yet.

**What would prove it wrong.** A rise in stop rate whose upper limit is below 5 points kills the reader explanation. An audit finding that 10% or more of newly merged pairs are really different answers would mark any gain as an artifact.

**Disagreements.** The reviewing model rejected the first draft on ten points. We accepted seven, accepted one in modified form, and argued two in part: where the full-output logging and the dry run belong, and why a changed fallback is not automatically an artifact.

**Next.** Run the code tests and a 10-problem dry run, then the planning power check (the run stops if the detectable stop-rate change exceeds 8 points), then generate the panel. A pilot changes no claim status.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

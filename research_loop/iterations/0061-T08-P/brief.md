**What changed.** The answer-reader problem is now a corrected, testable question about one baseline. On MathConstruct, the stop-at-agreement baseline (ASC-2: take two attempts, stop if they agree, otherwise use a third) may be handicapped by how it compares answers. The model now matches the implemented fallback, and the work is attached to the Part A frontier thread's fresh panel.

**Question.** Is ASC-2 on MathConstruct weak because the reader is crude, because valid constructions really differ, or because of an artifact of a better reader?

**Result.** ASC-2 counts two answers as equal only if their boxed text is identical. Four competing explanations:
- a canonical reader would raise the stopping rate by at least 10 points (C-0133);
- valid constructions really differ, so stopping is rare but reliable when it happens (C-0134);
- any gain from a canonical reader comes from false merges or parsing changes (C-0135);
- wrong answers cluster on trivial or "impossible" answers, which would mislead a majority-vote training reward (C-0136).

The OR reader question is parked (C-0137).

**Why we think so.** Reasoning only, plus a reading of the code. No new measurement.

**What would prove it wrong.** A canonical reader that raises the stopping rate by less than 5 points (upper limit), or an audit showing that its merges are wrong.

**Disagreements.** None left. The reviewing model's seven corrections were all accepted.

**Next.** Design: a CPU replay on a 4-attempt gpt-oss-120b MathConstruct panel. It costs 0 GPU-hours if the Part A thread's fresh seeds qualify, otherwise about 2–4.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

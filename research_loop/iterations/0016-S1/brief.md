**What changed.** Nothing new about Euler. The stopped failure-partition diagnostic, E-0048, is now matched by a fully specified repair, E-0049 (proposed, not yet run), which checks separately whether each measurement can be informative before computing it.

**Question.** Can we test whether Euler first attempts that end in a process failure (timeout, truncation, code error, no parsable answer) are worth a fresh second attempt?

**Result.** E-0049 computes two quantities:
- the "partition ceiling", the best gain over keeping the first attempt available to an oracle that knows whether to retry after failures and after normal answers;
- the "rescue-rate difference", how much more often a retry is correct after a failure than after a wrong answer that was submitted normally.

A count of failures that reads no correctness labels, plus planning simulations, decides only whether each quantity is worth computing. They never change a claim. Whether real Euler data is informative remains unknown.

**Why we think so.** Reasoning only, plus synthetic calibration: in E-0048's simulations a real 3-unit ceiling was detected only 6.8% of the time when 5% of attempts fail.

**What would prove it wrong.** A ceiling upper limit below 2 utility units, or a rescue difference confined to ±5 percentage points.

**Disagreements.** One model preferred keeping the original design; the other wanted an early feasibility check. Both are kept, the check as preparation only.

**Next.** Run E-0049: 0 GPU-hours, at most 4 CPU-hours and 4 hours of auditing.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

**What changed.** The Part A restart experiment is now split into a small instrument check, ready to run, and a full experiment whose design waits for that check. The reviewer's eight objections are all accepted.

**Question.** Can a solver that generates in 2,000-token pieces stand in for runs stopped at a cutoff, with every request, retry and log-probability recorded and charged? And what would the full experiment cost?

**Result.** The reviewer found that my replay rule had the wrong order of events: the original solver ends on a length stop before it looks at a tool call, and it seeds requests differently. I rewrote the rule and test it against the unmodified solver using scripted server replies. Other fixes:
- The confidence-based baseline now always finishes two warm-up runs before any early stop.
- Grading is audited on the exact grader input.
- The question of whether a cutoff can matter is now a probability of reaching the first point where two policies differ.
- Accuracy must meet a calibrated one-point non-inferiority bound, or it stays descriptive.
- Two submission-rate diagnostics moved to new ids C-0152 and C-0153, since the earlier ids were taken.

**Why we think so.** The code order was checked in the source file and by the reviewer. The power argument is reasoning only.

**What would prove it wrong.** Any mismatch between replay and the unmodified solver, any uncharged request, or a projected cost above 14 GPU-hours.

**Disagreements.** None open. One minor point, interval-coverage testing, was handled by splitting it into its own simulation.

**Next.** Run the instrument check: 15 problems, under 1 GPU-hour. Then the reviewer checks its outputs before any roughly 12 GPU-hour bank.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

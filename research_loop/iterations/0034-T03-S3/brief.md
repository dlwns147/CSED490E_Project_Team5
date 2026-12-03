**What changed.** The confident-shortcut puzzle on Project Euler is now framed as eight competing explanations with explicit predictions, instead of one untested story.

**Question.** On Euler, why do tool-call counts and response length pick the correct attempt only about half the time (the audited E-0040 trace diagnostic), and is the stored final-message confidence really higher on wrong attempts (C-0083, never tested with enough power)?

**Result.** The leading alternatives to a hidden "shortcut mode" (C-0053) are:
- a logging artefact in the old confidence statistic, which includes formatting tokens and is rounded;
- a length artefact in minimum-window confidence;
- a selection effect from keeping only attempts that finished and submitted an answer;
- no information at all;
- different solution routes per problem;
- differences in execution state;
- separate call and confidence signals.

Grader errors are a prerequisite check.

**Why we think so.** Reasoning only. No explanation has experimental support.

**What would prove it wrong.**
- A content-only confidence reversal kills the pure-logging account. It does not kill a partial logging contribution.
- A precise equivalence result on the paired old-versus-content ranking contrast excludes a material logging effect on ranking.
- A near-zero call–confidence covariance cannot rule out a weak shortcut mixture unless strength bounds are fixed first.

**Disagreements.** One model thinks a five-attempt logging check could kill the logging explanation; the other does not. The two models also differ on how plausible the shortcut mode is.

**Next.** First read the logger code (CPU only). Then run one fresh, fully logged two-attempt Euler run that compares old versus content-only confidence, minimum-window strata, and the call rate with and without the finish filter. It is budgeted at up to about 8 GPU-hours, which is not a measured figure, and it can detect only large effects (about 22 percentage points in the worst case).

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

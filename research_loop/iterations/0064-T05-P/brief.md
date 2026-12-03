**What changed.** The restart line now rests on one fresh, fully logged bank of independent attempts instead of a fragile "resume from a saved state" instrument, and the corrected model separates attempts that are still running from attempts that ended without answering.

**Question.** Can abandoning a long Euler or MathConstruct attempt at a token cutoff and starting fresh beat one attempt and other measured baselines on the accuracy–tokens trade-off, with no answer-time check?

**Result.** A two-attempt restart model shows that a lower cutoff raises accuracy only if late answers are right less often than a fresh attempt (including its fallback answer). It saves tokens only while many attempts are still running. Two rival hypotheses: late answers are less precise (C-0144), or most failures are early stops without submitting, so the cutoff hardly matters (C-0145). The method candidate is a cutoff chosen by cross-fitting, with a fixed answer fallback (C-0146). It is tested against capped single attempts and against the existing restart rule with the same fallback.

**Why we think so.** Reasoning only, checked against the solver code. An earlier unaudited run (E-0100) put the existing restart rule about 1.8 accuracy points above the line between one attempt and ASC-2 (stop when two answers agree, otherwise buy a third). A verified 2026 paper found that continuing usually beats restarting on small models.

**What would prove it wrong.** Restart accuracy at a 16,000-token cutoff no higher than at the 38,000-token cap, or a flat curve across cutoffs.

**Disagreements.** None left: all eight review points were accepted.

**Next.** Design stage: one fresh Euler and MathConstruct attempt bank of about 10–14 GPU-hours, with a dry run that checks replay against direct runs.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

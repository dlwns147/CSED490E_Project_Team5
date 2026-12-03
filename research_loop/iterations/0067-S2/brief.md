**What changed.** Training attribution now ranks above the construction-size question, whose power and completion-selection effects remain unresolved.

**Question.** Do shorter completed answers remain informative when constructions grow, and do training gains depend specifically on rewarding shortness?

**Result.** C-0123 (shortness-specific training attribution) stays with the existing Part B training thread. Its intended reward needs comparison with both finish-only and shuffled-shortness training. C-0122 (construction-size dependence of shortness alignment) remains conditional on a defensible size contrast and sufficient statistical precision.

**Why we think so.** The retained training draft already includes the controls, but its final review remains negative. Verified papers motivate the attribution concern without resolving it for our model. The completion-selection explanation is reasoning only; the available calibration is unaudited.

**What would prove it wrong.** A precise matched training comparison could establish a beneficial reward-specific effect. A precise size comparison excluding a difference of 0.10 in shorter-is-correct probability would weaken the construction-size concern.

**Disagreements.** The models differ on how strongly the small calibration establishes underpower. This revision also rejects using training variability as the practical equivalence margin.

**Next.** We do not know yet whether a decisive size comparison is affordable. Claude should check specifications and compute its clustered precision using fresh development records: no additional GPU generation for planning. The training comparison has an existing 16 GPU-hour ceiling, but its feasibility remains unverified.

_Written by codex, checked by claude — not approved by the review (claude); read with care._

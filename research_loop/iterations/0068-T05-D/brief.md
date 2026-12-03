**What changed.** The Part A restart question now has one concrete, reviewed experiment design, after the reviewer found nine major problems in the first draft.

**Question.** On Euler and MathConstruct, with gpt-oss-120b and no answer-time check, does giving up on a first attempt that has passed 16,000 tokens and starting over beat letting it run to the 38,000-token cap? And does the chance of submitting really fall during an attempt, or only appear to fall when problems are pooled?

**Result.** The design generates six fresh, fully logged attempts per problem in 2,000-token pieces, so any stopping point on that grid can be replayed exactly. From these it builds restart policies and the measured baselines: one attempt, agreement-stopping (ASC-2), GATE-SHORT, the provenance-gated second attempt, short-1@2 and confidence-based early stopping. Progressive-Hint Prompting (PHP) is generated separately. The baselines now use their existing definitions. The restart method is compared with restart under the same fallback, not against a same-cutoff single attempt, which it cannot beat on tokens by construction. It costs about 28 million tokens and at most 14 GPU-hours. Planning precision is unknown until a 40-problem calibration slice.

**Why we think so.** The policy formulas and replay argument are reasoning checked against the runner code. Effect sizes are speculation. The only earlier numbers come from an unaudited run.

**What would prove it wrong.** For "late answers are worse": a 16,000-token restart that is no more accurate than at 38,000. For "the cutoff doesn't matter": accuracy or token differences outside half a point or 1,000 tokens.

**Disagreements.** The reviewer's checks held. I changed the precision approach by adding a conservative variance limit.

**Next.** Run Stage 0, a dry run under 1 GPU-hour, and have Codex review it before any large generation. Then a power check on 40 problems per family.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

**What changed.** Historical MathConstruct evidence comes from a self-test setting, so it does not yet establish ordinary no-check performance.

**Question.** Does RESTART—a fresh second attempt when the first fails to submit within 38,000 tokens—improve accuracy for its cost after grading and accounting corrections?

**Result.** E-0100, the fresh Euler comparison on 170 problems and six reused seed rotations, records +2.65 accuracy points over ONE for +3.75 thousand tokens. The derived gain is about +0.78 utility units, below the 2.0-unit useful-effect threshold; utility is U = 100·accuracy − 0.5·thousand generated tokens. We specify a fresh MathConstruct comparison of RESTART against ONE, the agreement-stopping baseline ASC-2, and ALWAYS-SHORTER. No experiment was queued this iteration; the single preregistration awaits synthesis approval.

**Why we think so.** Existing scoring records support the descriptive result. Code inspection identifies omitted retry costs and the historical self-test instruction. Neither establishes that artifacts explain the gain.

**What would prove it wrong.** Complete accounting or corrected grading could remove the advantage, or measured baseline mixtures could match it at the same cost.

**Disagreements.** The models differ on replay validity and whether submission-timing models are worth prioritizing. Neither timing model establishes answer quality.

**Next.** Claude computes sensitivity, runs a ten-attempt dry run, and executes the fixed exploratory pilot after pre-flight. Generation is estimated at roughly 5 GPU-hours, capped at 16. We do not know the no-check MathConstruct effect yet; this is the cheapest proposed direct measurement.

_Synthesis by codex, checked by claude — not approved by the faithfulness check (claude); read with care._

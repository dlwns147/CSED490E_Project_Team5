**What changed.** The plan to check whether Part B's "label-free" rewards depend on the reference answer shape now has stricter pass and fail rules and a comparator that changes only where the answer's type and nesting come from.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads answer type and nesting from the original problem's solution. Do those rewards change when type and nesting come only from the public problem and format text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run freezes a public-text schema, tests three readers, replays 80 stored rows and counts the problems where the public shape explicitly conflicts with the reference. A comparison then computes each reward's shift in alignment with hand-checked validity, with lower and upper bounds for unchecked answers. The reviewer's corrections are adopted: a "no effect" claim fails if any one component fails, and a direction is claimed only when both rewards exclude the opposite effect. A derived bound says two or fewer changed rows cannot move the finish or shortness reward by the 0.005 threshold.

**Why we think so.** Source-code reading and reasoning only. Nothing has been replayed, so there are no new numbers.

**What would prove it wrong.** For "no effect": three or more answers change status, or a reward-validity shift of at least 0.005 appears. For "comparator artefact": more than 20% of the differences remain when the comparator uses the benchmark's own reshaping code.

**Disagreements.** None open. All five review objections were accepted, one with an added check.

**Next.** Queue the preparation run (about 15 CPU-minutes), then the comparison after Codex checks the preparation and E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

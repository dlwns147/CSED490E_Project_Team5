**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes every problem the latest design review found. Nothing has been measured yet.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change when type and depth come only from the public problem text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run replays the parser on 80 stored rows without importing the existing scripts, which execute code on import. It builds a public-text description of each problem's answer shape, now with nesting depth counted the way the benchmark counts it. A single pair has depth 1 and a list of pairs has depth 2. It then counts, per problem, whether the public shape matches the reference, conflicts with it or is unspecified. If every problem matches, the reward difference is exactly zero. That would count as "no effect" holding and the "better" and "worse" predictions failing on this panel. Otherwise a comparison bounds each reward's shift in alignment with hand-checked validity.

**Why we think so.** Source-code reading and reasoning only. No experiment has run.

**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005. For "comparator sensitivity": more than 20% of the differences remain when the public reader uses the benchmark's own reshaping code.

**Disagreements.** None open. All five review objections were accepted.

**Next.** Queue the preparation run (about 15 CPU-minutes). Then run the comparison after Codex's pre-flight and once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

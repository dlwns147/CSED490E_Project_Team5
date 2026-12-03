**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape was tightened again after review. The check no longer implies that the training thread should switch readers. Nothing has been measured yet.

**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change if the shape comes only from the public problem text, and does any change favour or hurt valid answers?

**Result.** A zero-GPU preparation run replays the parser on 80 stored rows. It freezes the fixtures, the mapping from problem text to answer type, and the exact rules of a strict "validating" reader before any disagreement is inspected. It then counts problems by category. One concrete risk is known: when the stored solution is a set of integers, the benchmark parser expects depth 0 and rejects multi-element list answers. When the type is text or untyped, it joins them instead. A second run compares the readers once the main panel is graded.

**Why we think so.** Source-code reading and reasoning only.

**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005.

**Disagreements.** None open. All four review objections were accepted. The comparison alone cannot show which reader is right or whether training with it helps. The training thread receives both reward definitions to test in its own matched comparison.

**Next.** Admit the preparation run (about 15 CPU-minutes, 0 GPU-hours). Then run the comparison once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels).

_Written by claude, checked by codex._

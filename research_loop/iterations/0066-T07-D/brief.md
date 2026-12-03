**What changed.** The proof thread now has a small preparation run, not a 15 GPU-hour screen, as its next step, and the main screen is on hold until that run returns code, tests and a measured cost.

**Question.** For gpt-oss-120b writing hard competition proofs with nothing checking the answer, can we build and run a fair comparison of restarting at a token cutoff against one long attempt, a well-chosen fixed cutoff and lower reasoning effort, and will it be precise enough to give an answer?

**Result.** The reviewing model rejected the first design because the code and dry run did not exist yet. We accepted that. The preparation ticket builds the code, runs a 10-problem dry run with full logging, tests the proof grader on known-good and deliberately flawed proofs, and computes whether each required comparison can be resolved within 16 GPU-hours. We also dropped a flawed test and fixed an invalid bound for the forcing idea.

**Why we think so.** Reasoning only. No proof from this generator has been graded yet. The two papers we cite were checked in this session.

**What would prove it wrong.** The preparation ticket fails if the grader accepts flawed proofs or rejects good ones, if token accounting does not match, or if the main screen would need far more than 16 GPU-hours to detect a 2-point utility difference. A failure means the design was not executable or not precise enough, not that restarting is wrong.

**Disagreements.** None remaining; one reviewer point was adopted with a small addition (the forcing bound can be estimated per attempt).

**Next.** Run the preparation ticket (at most 1.5 GPU-hours), then write the main-screen preregistration from its measurements. The main screen would cost about 12–30 GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

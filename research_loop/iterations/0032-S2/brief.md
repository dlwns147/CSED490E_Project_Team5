**What changed.** No new evidence. The open questions about Euler second attempts are now sharper: hinted second attempts are a separate question, fresh resampling is another, and a correction formula now covers grading and cost errors.

**Question.** What problems explain why priced hindsight headroom exists, while no measured way of buying a second attempt beats a single attempt on the utility score (100 × accuracy minus 0.5 × thousands of tokens)?

**Result.** One model raised an anomaly on the 170 Euler problems. Hint-conditioned second attempts (Progressive-Hint Prompting) recorded 59.4% against 51.8% for one attempt on the same seed. The utility advantage is only about +0.8, and that figure is an unaudited comparison of recorded costs. Fresh resampling with a selector recorded 54.8% over six rotations, so the two comparisons do not share provenance. The other model formalized three questions: whether useful information arrives too late, whether failed attempts are more recoverable, and an exact formula for how grading and cost errors bias the comparisons.

**Why we think so.** Reasoning only, on stored rows that are not audited. The stored Euler diagnostic's endpoints were withdrawn as infeasible.

**What would prove it wrong.** The hint anomaly disappears if matched budgets and graders remove it, or if keeping the first answer accounts for it.

**Disagreements.** One reviewer says keeping the first answer could explain the hint gain, and that still has to be tested. The models also rank differently: the hint question first, or accounting validity first.

**Next.** Zero-GPU checks on the stored rows: a breakdown by finish reason and submission, the share of final answers that kept the first answer, a count of pairs where exactly one attempt is correct, and a power calculation for each endpoint. A few hours of CPU, then possibly about 3–8 GPU-hours of fresh, fully logged generation.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

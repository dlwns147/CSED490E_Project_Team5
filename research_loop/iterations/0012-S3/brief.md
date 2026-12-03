**What changed.** The unexplained Euler gap now has seven competing explanations that can coexist, and the measurement that would have leaked answer correctness into the buying decision has been repaired.

**Question.** In hindsight, buying a second attempt only when it pays gives 55.5% accuracy at 10.9 thousand tokens, against 51.5% at 10.5 thousand for one attempt. Why does the evaluated token-count gate fall back to one attempt? These figures use recorded grades and recorded tokens. They still need validation and full-cost reconciliation.

**Result.** The seven candidate explanations:
- useful information arrives only after buying;
- keeping the shorter answer is a poor selector;
- independent attempts rarely disagree usefully;
- process failures such as timeouts may be easier to rescue than submitted wrong answers;
- grading or cost errors inflate the gap;
- confidence signals may reflect execution state;
- 170 problems may be too few.

**Why we think so.** Reasoning only. The gate's failure comes from an audited experiment. Confidence-selector numbers come from unaudited early records.

**What would prove it wrong.** For each grouping of first attempts by observable features, a ceiling clearly above or below 2 utility points supports or rejects that explanation, but only for that grouping.

**Disagreements.** The two models differ on whether to start with the stored seeds 1–6 failure-kind grouping or with the confidence selector on seeds 16/17, and on whether auditing must come first.

**Next.** Check record eligibility, reconcile costs, and compute power for each endpoint. This needs no GPU time if the stored records qualify. CPU runtime is unverified.

_Synthesis by claude, checked by codex — not approved by the faithfulness check (codex); read with care._

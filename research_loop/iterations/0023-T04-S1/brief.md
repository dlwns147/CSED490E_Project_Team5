**What changed.** We narrowed the provenance question from replaying stored code to checking whether original paired logging evidence can identify historical information loss.

**Question.** Does C-0050 (stored prefixes hiding printed-answer support) occur in the historical Euler attempts, and could that affect how we interpret provenance?

**Result.** First run a bounded check for original longer responses and usable pre-cut provenance fields. Compare them with stored prefixes only when execution identity and matching rules are established. Missing evidence remains unknown.

**Why we think so.** The candidates and reviews report code that stores only the first 300 response characters. That supports the mechanism’s possibility, not its measured frequency. The proposed comparison and its safeguards are reasoning only; no new experiment was run.

**What would prove it wrong.** Complete authenticated coverage with no missed support would reject the storage-loss explanation for that finite panel. A failed matcher or linkage control would invalidate the comparison itself.

**Disagreements.** The models and reviews differ over whether replay controls can authenticate unseen historical output and whether an existing pre-cut provenance flag is directly comparable.

**Next.** Claude performs the zero-GPU evidence check, capped at one CPU-hour and two elapsed hours. We do not know yet whether suitable historical records exist; the bounded search is the cheapest check. If they are unavailable, separately design fresh paired logging. No claims are promoted.

_Synthesis by codex, checked by claude._

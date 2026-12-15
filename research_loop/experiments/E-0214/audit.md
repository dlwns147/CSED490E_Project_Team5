# Audit E-0214

## Recomputed verdict

**HOLD.** Across 91 eligible problems, the explicit-primal reward had the largest gain over within-view agreement, **0.04304**. It missed the win threshold by **0.00696**. Both the win threshold and the kill threshold lie inside their respective 95% intervals.

| Registered row | Value from per-unit data | Reference scorer 95% interval | Result |
|---|---:|---:|---|
| Win if `best_crossview_gain > 0.05` | 0.04304 | [−0.02564, 0.10714] | Unmet |
| Kill if `best_crossview_gain < 0.00` | 0.04304 | [−0.01832, 0.11081] | Unmet |

I recomputed the point estimate from the 91 decision-row values. Their counts were 13 at −½, 59 at zero, 2 at ⅓, 14 at ½, 1 at ¾, and 2 at 1. Their sum is 47/12, giving a mean of 47/1092. The intervals above come from the saved reference-scorer output. Its two rows use successive bootstrap draws, which explains the slightly different endpoints.

The preregistration’s paired problem-bootstrap rule independently gives **HOLD**. Neither gain reaches 0.05, both lower bounds cross zero, and both upper bounds exceed 0.05. The duality contrast also crosses zero.

| Paired contrast | Mean gain | 95% problem-bootstrap interval |
|---|---:|---:|
| Dual minus within-view | 0.03205 | [−0.03846, 0.10440] |
| Explicit primal minus within-view | 0.04304 | [−0.02106, 0.10897] |
| Dual minus explicit primal | −0.01099 | [−0.07143, 0.04945] |

## Validity

- **Coverage.** The pilot yielded 9 eligible problems out of 24, fixing the bank size at 240 before launch. All 3,120 expected samples were present across nine templates. Each arm had the same 91 eligible problems, exceeding the required 80. Of the remaining problems, 74 had five correct primal answers and 75 had five wrong answers.
- **Production scorer.** The successful finalizer ran `code/score.py bank` and then `scripts/score.py`. The bank scorer calls `run_nlopt.correct` against the HiGHS optimum. I checked the function and its file hash against the recorded provenance. An earlier finalization attempt failed on a missing `sizing.json`. The later stamped run completed with exit 0 and reported all 240 problems.
- **Leakage.** There was no fitting stage. The bank builder used separate random streams and a shared deduplication set keyed on LP form and coefficients across smoke, pilot, and bank. Generation sent only the selected view’s prompt. The pilot supplied the bank size, and only bank IDs contributed to the verdict.
- **Matched baseline and rival.** All three rewards scored the same five primal answers. Within-view agreement excluded the answer being scored and used the other four votes. The dual and registered explicit-primal rival each used four votes from the same LP under the amended 16,384-token cap. Missing answers never agreed, pairwise ties received half credit, and each eligible problem had equal weight.
- **Run records.** All eight completed bank shards and the finalizer have matching start epoch, end epoch, and exit code 0. All six successful pilot exits can be traced across the two ledgers and logs, including shard 3 in the older ledger and shard 2’s start in its log. The all-attempts gate is only partially verified. The older ledger records exit 5 for smoke run `164453_bbaaf5`, but its named log is absent. The cancelled Slurm submissions `1732953` and `1732954` lack independent scheduler terminal records in the packet. Their replacement gpu-server runs have matching stamps and supplied the two bank shards.
- **Lock.** The SHA-256 of `prereg.md` matches `prereg.lock` exactly: `9a513502a5ddf9adef06d098705609ea02653547f58fce8c24d3dd430770de06`.
- **Citations.** All three external citations resolve. ConsistRoll is the method name in the second paper, whose abstract confirms its joint correctness-and-consistency reward. [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) · [Consistency as Inductive Bias: Learning Cross-View Invariance for Robust Multimodal Reasoning](https://arxiv.org/abs/2606.29812) · [DuPO: Enabling Reliable LLM Self-Verification via Dual Preference Optimization](https://arxiv.org/abs/2508.14460)

## Code findings

- **The reference interval freezes the winning view.** `write_metrics` selects the view with the larger full-bank mean and writes that view’s per-problem gains as `best_crossview_gain`. This gives the correct point estimate. Its reference bootstrap then holds explicit primal fixed. Recomputing the maximum of the two paired means within each resample gives the recorded 95% interval **[−0.01099, 0.11538]**. Both thresholds remain inside it.
- **The primary agreement tolerance differs from the locked numeric specification.** `agree` uses the larger of 0.01 absolute and 0.001 relative tolerance. The scorer also evaluates the registered relative tolerance of 0.0001. All three mean wAUCs agree under the two rules to reported precision, leaving both point rows unmet.
- **Answer parsing has an edge case.** For an unrecognized boxed expression, `parse_value` takes the last numeric token. For example, a boxed `2^3` would score as 3. This can affect correctness, eligibility, and agreement. I found no demonstrated bank-level change from this path. Separately, all 30 sampled taxonomy labels are null, so the requested reading-versus-solving breakdown is missing.

```audit
pass: true
verdict: hold
interval: "Win row [-0.02564, 0.10714]; kill row [-0.01832, 0.11081]; paired maximum [-0.01099, 0.11538]."
blocking: []
nonblocking:
  - "The reference bootstrap freezes the winning view. The paired-maximum interval also yields HOLD."
  - "Primary agreement uses a looser tolerance. The registered-tolerance sensitivity gives the same point verdict."
  - "The failed smoke log and independent terminal records for two cancelled Slurm submissions could not be verified. All decision shards reconcile."
  - "The parser can misread unsupported boxed expressions. No effect on the observed verdict was established."
  - "All 30 requested error-taxonomy labels are missing."
```
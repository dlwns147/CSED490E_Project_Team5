## Retro: iteration 117

**Summary.** I read the signals, the changelog, the directives and the recent decisions (iterations 113–125). Over 117 iterations the loop has spent $255.9 and 358M input tokens, but only 5.5 of its 300 GPU-hours (1.8%). No audited experiment has yet moved a headline claim. Most of the cost went to designing and redesigning experiments, not to running them. I'm fairly confident in that diagnosis because the budget numbers are computed by the engine. One roadmap item, R4, has met its trigger.

### 1. What worked
- **Operator overrides on design-gate deadlock (directives, 12-03).** Pilot runs now pass the gate if they can run, have a budget and have a falsifier. This ended the run of rejections for threads T05, T07 and T08 between iterations 62 and 84.
- **Engine-side mechanical checks.** Upstream change bb376c1 checks a prereg's `Inputs` line before any model call and fails it as infeasible if inputs are missing. Change bccc22a makes the engine compute a PROMOTE / KILL / HOLD verdict from the prereg's win/kill rows. Both replace model judgment with computation, which is what project rule 11 asks for.
- **Honest closing of experiments.** E-0106 (a pilot testing whether the `max_tokens` cap changes outputs) was closed as "incomplete and imprecise" with its confidence intervals, not reported as a null result. This follows rule 15, which keeps infeasible, falsified and imprecise outcomes apart.

### 2. Waste
- **Tokens vs GPU.** 358M input tokens against 5.4M output tokens is a 67:1 ratio. With 1.8% of GPU budget used, the bottleneck is bundle reading and review rounds, not compute. The PI's directive says the same: "GPU use is the bottleneck, not ideas."
- **Stored-row diagnostics died late.** E-0050, E-0051 and E-0052 (stopped threads T01, T02, T04) failed because the metadata they needed was absent from the stored rows. A check that the inputs exist at P (proposal) would have caught this at no cost. bb376c1 now does that check.
- **A run that never ran.** E-0102 went through three audit failures that were really about an empty run: the exec bridge had crashed on router-inserted flags. Audits should have checked "were zero jobs executed?" first.
- **A degenerate design reached A (analysis).** In iteration 120, E-0109's selected treatment and its RESTART comparator were the same policy. The P/D (proposal/design) review should have caught this before any GPU time was spent.
- **The scout stays at S2.** In iteration 117, Codex voted `next: P` with two focus claims, but the owner rule kept `main` at S2 (problem finding). The scout keeps producing gaps while 10 threads are already active.

### 3. Failure patterns
- **Format repairs: 25.** That is about 0.2 per iteration, which is moderate but not free.
- **Fabrication flags.** 0.056 per review under earlier prompt versions. The current prompt version has too few decisions (2) to compare.
- **Self-review.** Synthesis in iterations 117 and 120 was `solo: true` with Codex as author. Iteration 120's synthesis was approved without a checker (`checked_by: null`). Under solo mode, the degenerate E-0109 design went through unreviewed.
- **Truncated thread titles.** T09 and T10 have titles cut mid-sentence ("Part A (computation, standard no-check, gpt-oss-120b; Euler,"). Any thread whose scope is unreadable invites duplicated work.

### 4. Directive conflicts
- The directive "each active thread keeps one pilot queued or running" conflicts with `solo_with_gates` review latency and with backpressure from `max_queued`. The queue is empty while `room: 6`, which suggests the pilot pipeline is starved upstream, at P.
- The FLOPs-proportional cost directive (active parameters × tokens) is not part of the U-metric rule (rule 10). Preregs can still pass with tokens only.

### 5. Proposed changes

| # | Problem (evidence) | Change | Type | Risk | Success metric |
|---|---|---|---|---|---|
| a | E-0109's treatment equalled its comparator (iteration 120) | Add to `D_design.md` and `gate_review.md`: "State in one line how treatment and comparator differ in generated tokens on one example; if identical, reject." | prompt-wording | Low | No A-stage "same policy" finding over the next 20 iterations |
| b | E-0102's empty run was audited 3 times | Add to `audit.md`: "First check job count > 0 and nonzero generated tokens; if not, classify the run as infeasible (engine/env) and do not count a fix round." | prompt-wording | Low | Audit fix rounds on zero-job runs = 0 |
| c | Scout stays at S2 while 10 threads are active (iteration 117) | Rule: `main` returns to S2 only when fewer than 3 threads have a queued or running pilot; otherwise it idles | gate/budget/rule | Could miss new gaps | Share of iterations with `main` at S2 falls; GPU-h per $ rises |
| d | 67:1 input/output token ratio | Budget rule: a call whose bundle is over 50 kB gets the slim bundle by default. Log `tokens_in` per stage in metrics | gate/budget/rule | Missing context | `tokens_in` per iteration down ≥30% with the same audit pass rate |
| e | FLOPs cost is missing from rule 10 | Rule 10: report U with both ktok and active-parameter ktok | gate/budget/rule | Low | All new preregs have both columns |
| f | Truncated T09/T10 titles | Engine/`decide.md`: the thread title must be one full sentence of 300 characters or fewer | prompt-wording | Low | No truncated titles |

### 6. Roadmap check
- **R1** (auto-apply retro wording diffs): **not met.** The changelog has no entries recording a retro proposal applied unchanged; every entry is an upstream adoption or an operator fix.
- **R2** (prompt replay): `prompt_versions = 17 ≥ 2`, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are both null. That is 2 decisions, not evidence that anything got worse. **Not met.**
- **R3** (pairwise tournament): `round2_rate = 0.0`, below the 0.3 trigger. I found no evidence that top-ranked candidates were repeatedly killed at S5. **Not met.**
- **R4** (metric charts): `metrics_lines = 1008`, below 2000, but `iterations = 117 ≥ 40`. **Met.**

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 117 >= 40"
```
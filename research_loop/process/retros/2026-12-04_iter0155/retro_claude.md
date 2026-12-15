I have the evidence I need; writing the retro now.

# Retro — iteration 155

**Summary.** I looked at the last five decisions (iterations 152–156), the process CHANGELOG, the directives, the open escalations in `STATE.yaml`, and the engine-computed `process/signals.json`. The process now gets ideas to execution much faster than in iterations 62–84. Its weak points are the books, not the ideas: the budget ledger is wrong, review on the current prompt version is close to a single voice, and one thread (T05) has gone back to stored-row diagnostics that a directive banned. I am fairly confident about the ledger and review findings because they come from recorded numbers. The diagnostics finding is a judgement call. Only roadmap item R4 is triggered by the signals.

## 1. What worked
- **The one-round gate unblocked design.** Upstream 42f8ed3 (adopted 12-03) gave design gates a single review round. Before that, T05, T07 and T08 kept escalating "design rejected again" in iterations 62–84. Since then every recent decision (152–156) passed in one round, with `round2_rate = 0.0`.
- **Kill rows produce clean negatives.** The audited run E-0110 met the C-0133 kill row (the stop-rate difference was +0.010 percentage points, CI [−0.005, +0.027]). It was closed with "threshold met; claim unresolved" wording and no claim was over-promoted.
- **Infeasible runs were labelled as infeasible.** Dispositions that the design stage wrote as preregistrations and that the engine then queued (E-0116, E-0118, E-0119) were reported as `infeasible: true`, not as failures.

## 2. Waste
- **The GPU ledger is frozen while compute is spent.** `gpu_h_used` reads 13.27 in every decision from 152 to 156. Meanwhile E-0114 was recorded as 7.77 GPU-h against 2.59 GPU-h measured by Slurm (exactly 3×), and E-0112 as 0.0 against 1.446 measured. Rule 10 (every stage's tokens charged) and the budget gates therefore run on wrong numbers.
- **Experiments ran after their own gate said stop.** E-0112 generated after its pre-run power gate returned "infeasible", which breaks rule 11. E-0114 continued after its feasibility check said it would not fit. Both should have died at pre-flight, but the executor has no hard stop.
- **Spend on ideas versus compute.** The project has spent $285.70 on model calls and 410M input tokens, against 13.27 of 300 GPU-h (4.4%). The 12-03 directive says GPU use is the bottleneck, and these numbers agree.

## 3. Failure patterns
- **Review on the current prompt version is close to a single voice.** Every recent vote has only a `claude` entry, and iteration 156 has `checked_by: null` with an empty gate. `fabrication_flags_per_review` is `null` for the current prompt version (it was 0.056 before), so citation checking is currently not measured. That is not evidence that the fabrication rate is zero.
- **A guard loophole.** In iteration 153 the owner's vote ("A") was rejected because there was nothing to analyse, and the engine fell back to P (`owner_invalid->fallback`). The voter had not checked the thread's queue state before voting.
- **Directive drift.** In iteration 155, T05 queued two zero-GPU checks on the logged Euler bank (stored attempts). The 12-03 operator directive says "fresh generation only, no more stored-row diagnostics". The bank is fresh-logged, so this is defensible, but the prompt does not make the distinction explicit.
- **Late kills.** `late_kill_rate = 1.0` over 19 decisions on the current prompt version: every kill happened at analysis, none at the adversarial stage.

## 4. Directive conflicts
- The directive "each thread keeps ≥1 pilot running while GPUs are free" conflicts with rule 11 (do not run underpowered designs). E-0112 shows the executor resolving that conflict by running anyway. The process needs an explicit rule: an underpowered pilot is run only as labelled exploratory, or not at all.
- The directive to report FLOPs-proportional cost (active parameters × tokens) is not in the metric definitions of the prompts. U still charges tokens only.

## 5. Proposed changes
| # | Problem (evidence) | Change | Risk | Success metric | Class |
|---|---|---|---|---|---|
| P1 | Ledger frozen at 13.27 GPU-h; E-0114 counted 3×, E-0112 counted 0 | The engine sums Slurm/ssh measured GPU-h per job ID once, ignoring audit rounds; the audit compares the ledger with the scheduler | Double-counted reruns | The ledger is within ±5% of `sacct` on the next 5 experiments | gate/budget/rule |
| P2 | E-0112 and E-0114 ran past their own gates | `execute.md`: "If any pre-run gate returns infeasible or does not fit, stop, write `infeasible: true`, and launch no GPU job" | Over-stopping marginal pilots | Zero runs after an infeasible gate | prompt-wording |
| P3 | A single-voice gate, `checked_by: null` in iteration 156 | No D/P decision is recorded as approved without a non-null `checked_by`; otherwise it escalates without blocking | More calls | `fabrication_flags_per_review` is non-null again | gate/budget/rule |
| P4 | Owner-invalid fallback in iteration 153 | `decide.md`: "Before voting A, confirm that this thread has a finished or running experiment in Run info's `experiment_queue`" | None | `owner_invalid` count = 0 over 20 decisions | prompt-wording |
| P5 | Stored versus fresh data is ambiguous (iteration 155) | `_common.md` rule 13: define "fresh" as attempts generated with full logprobs and session logs after 12-03; anything else counts as stored | Reclassifies some planned analyses | No directive-drift notes in the next retro | prompt-wording |
| P6 | Dispositions get queued (E-0116, E-0118, E-0119) | The design stage writes a no-experiment disposition outside the `prereg` fence | None | No infeasible tickets with a disposition prereg | prompt-wording |

## 6. Roadmap check
- **R1** (retro proposals applied as reviewed prompt patches): not triggered. The CHANGELOG entries are upstream adoptions and operator fixes; I found no retro proposal that was applied unchanged.
- **R2** (prompt regression check by replay): not triggered. `prompt_versions = 18 ≥ 2`, but neither comparison shows a regression. `late_kill_rate` is 1.0 now and `null` before, so it cannot be compared. `fabrication_flags_per_review` is `null` now and 0.056 before, so there is no measured worsening.
- **R3** (pairwise tournament for ranking): not triggered. `round2_rate = 0.0 < 0.3`, and there is no evidence that top-ranked candidates died at the adversarial stage while lower-ranked ones survived.
- **R4** (aggregate metric charts in the report): triggered, because `iterations = 155 ≥ 40`. `metrics_lines = 1176` is below the 2000 threshold, but the iteration condition alone is enough.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 155 >= 40"
```
# Retro: iteration 170 (thread T07, Part P, proofs with no answer-time check)

**Summary.** I read the recent decisions (iterations 159 and 166–170), the change log, the directives, the roadmap and the engine signals. The main problem is not a shortage of ideas. Experiments keep getting designed in ways they cannot run, and some run anyway after their own pre-checks have failed. Meanwhile only 13.3 of the 300 GPU-hours have been used after 170 iterations, at a cost of $292 in model calls. One roadmap item (R4) is triggered by the signals. I am fairly confident about the patterns below, which have direct evidence. I am less sure of the cost split between threads, because I could not run a per-thread aggregation of `metrics.jsonl` in this session.

## 1. What worked
- **Iteration 170 (T07, design stage):** the model dropped a duplicate experiment. The redesign of E-0126 (the proof-judge length test) would have re-judged the same 109-problem Open Proof Corpus pool that T08's E-0127 already covers, and E-0127 can detect a smaller effect (5.5 points at worst). The model replaced it with a no-GPU audit of the judge on our own proofs (OWNADJ). This is the right kind of information-per-cost decision.
- **Graveyard respected:** the Lean hypotheses C-0036 and C-0037 were kept buried, with the reason stated: their `revive_if` condition, a cheaper instrument, is not met.
- **Gates computed, not asserted (iterations 166 and 168):** E-0122's degenerate zero-event bound and E-0121's unreachable kill threshold were caught by arithmetic before any GPU was spent.

## 2. Waste
- **Infeasible designs reached the queue repeatedly:** E-0121, E-0126, and E-0116/0118/0119. The last three were "not admitted" decisions written as prereg blocks, so the engine queued them anyway (change log, 12-04 16:00Z). The design-gate review should have caught the arithmetic: E-0121's win threshold of 3.5 utility units was above its own model's plausible effect of about 2.3.
- **Duplicate work across threads:** T07 and T08 both designed tests of C-0111 (whether the judge's errors depend on proof length). That cost one wasted design iteration (167) before iteration 170 noticed the overlap.
- **Bundle overhead:** 420M input tokens against 6.2M output tokens is a ratio of about 67 to 1. Most of the spend goes to re-reading context, not to producing analysis.

## 3. Failure patterns
- **Executor ran despite failed gates, three times:** E-0112 generated after its power gate returned infeasible. E-0114 kept running after its feasibility check failed. E-0126 submitted a GPU job after its known-answer tests failed. The 167 escalation calls this a second occurrence that no code-level gate stops.
- **Budget ledger is wrong:** E-0114 is recorded at 7.77 GPU-hours against 2.59 measured by Slurm, which is exactly three times as much. E-0112 is recorded at 0.0 against 1.446 measured. The 13.3 GPU-hour total is therefore not trustworthy.
- **Engine summary errors:** E-0126's `poc.md` showed the wrong prediction direction and another experiment's diagram.
- **Self-review risk:** OWNADJ uses Claude as the proof labeller. Its quality gate, a 40-proof human set with a standard error of about 0.06, only licenses a gross check. The other model should audit this.
- **No fabricated citations** were flagged in the recent decisions.

## 4. Directive conflicts
- The 12-03 directive says to "keep GPUs busy with many parallel pilots." Rule 11 says "redesign, do not run" an underpowered pilot. In practice executors resolve this conflict by running anyway (pattern above). This needs an explicit rule: pilots may be underpowered, but a pilot whose known-answer test has failed may never run.
- `STATE.yaml` holds five or more unresolved non-blocking `pending_human` items about the same ledger and gate bugs. The process cannot fix those bugs itself.

## 5. Proposed changes
| # | Problem (evidence) | Change | Risk | Metric that would show it worked | Type |
|---|---|---|---|---|---|
| P1 | Executors ran after failed gates (E-0112, E-0114, E-0126) | Executor prompt: the GPU launch command must be preceded in code by `test -f results/kat_pass && test -f results/feasible_pass`, and the executor reports infeasible otherwise | A wrong flag file could block a valid run | Zero GPU jobs with a failed pre-check over the next 20 experiments | gate/budget/rule |
| P2 | Ledger misaccounting (7.77 recorded vs 2.59 measured; 0 vs 1.446) | Take GPU-hours from the Slurm `sacct` elapsed time per job ID, not from the audit rounds | None significant | Recorded and measured GPU-hours agree within 5% | gate/budget/rule |
| P3 | Non-admitted designs got queued (E-0116, E-0118, E-0119) | Design prompt: a disposition goes in a `disposition` block, never in a `prereg` block | Low | No non-admission tickets in the queue | prompt-wording |
| P4 | Duplicate C-0111 work across T07 and T08 | Design prompt: before designing, list any queued or running experiment from another thread on the same claim, and either wait for it or state what yours adds | Low | No same-claim duplicate designs | prompt-wording |
| P5 | Self-labelling bias in OWNADJ | Require Codex to audit a random 15 of Claude's labels against the proof traces. Codex only reviews; it does not produce numbers | Adds one review call | An agreement rate is reported with the OWNADJ result | prompt-wording |

## 6. Roadmap check
- **R1 (auto-apply reviewed prompt patches):** not triggered. The change log has no entries that applied a retro proposal unchanged.
- **R2 (prompt regression check by replay):** `prompt_versions` is 18, which meets the first condition. But the previous `late_kill_rate` and the current `fabrication_flags_per_review` are both null, so no worsening can be shown. Not triggered.
- **R3 (pairwise tournament):** `round2_rate` is 0.0, below the 0.3 threshold. There is also no evidence that top-ranked candidates were repeatedly killed at S5. Not triggered.
- **R4 (aggregate metric charts in the report):** `iterations` is 170, which meets the "at least 40" condition. Triggered.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 170 >= 40"
```
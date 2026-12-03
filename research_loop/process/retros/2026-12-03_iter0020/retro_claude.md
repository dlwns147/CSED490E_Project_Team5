# Retro, iteration 20

**Summary.** Over 20 iterations the loop spent about 104.6 M tokens and $93 (Claude calls only; Codex calls are not priced) and **0.0 GPU-hours out of a 300 GPU-h cap**. Almost all the experiments it ran or tried were diagnostics on stored rows. Several turned out to be infeasible as designed because the stored rows were cut to 300 characters and did not log retry tokens or token identities. The engine's guards worked, but one guard has a loophole: a synthesis rejected twice can still be applied. I am fairly confident about the waste pattern, because it shows up in the decision files and the budget. I am less sure about review-quality numbers, because I did not recompute self-preference from `process/metrics.jsonl`. No roadmap trigger is met.

## 1. What worked
- **The engine guards caught real errors.** F1, the append-only prereg lock registry, caught an operator overwrite of E-0050. F3, two-way title matching, caught two wrong paper titles of our own (OptiMind 2509.22979, CoCo-Prover 2610.09681).
- **Citation hygiene improved.** The fabrication-flag rate per review fell from 0.026 under earlier prompt versions (21 decisions) to 0.0 under the current one. The current version has only 2 decisions, so this is weak evidence.
- **Audits refused to promote claims from bad provenance.** E-0042 was recorded as infeasible after it could not be reproduced. E-0049 (a stored Euler diagnostic of whether a first-attempt failure picks out useful second attempts) was kept from promoting anything in iteration 20.
- **Some runs did measure a method.** E-0045 (a self-written checker) and E-0047 (GATE-NC, a token gate plus keeping the shorter attempt) produced trade-off numbers against PHP, ASC-2 and ONE. E-0047 gained 1.87 points for 1.88k more tokens on MathConstruct.

## 2. Waste
- **No GPU use despite many directives to use GPUs.** 0 of 300 GPU-h is used, while the directives say "throughput too low" and "prefer fresh generation" (12-03). Each diagnostic was cheap on its own, but each still cost a full two-model iteration, and none produced new generations.
- **Stored-row diagnostics died at execution or audit, not at design.** The data limits were already known before any of them ran:
  - E-0049 (main thread): outputs were truncated to 300 characters and retry tokens were never logged.
  - Iteration 26 (thread T03): no token identities were stored, and the eligibility filter tested `finish=='normal'` while the writer stores `'stop'`.
  - Iteration 21 (thread T02): E-0052 went to execution, the S7 stage, even though its own vote listed "record availability unverified" as an unresolved fatal issue.
  - **Which stage should have caught them:** S6 pre-flight. A 5-minute schema check of the fields the design needs would have stopped all of them.
- **Iterations that redid S1 without progress.** Iterations 22 and 26 both voted S1 → S1 for the same idea (C-0083, whether wrong attempts look more confident).

## 3. Failure patterns
- **Guard loophole.** Twice-rejected syntheses were applied in iteration 22 (T03) and iteration 26 (T03). Their preregs were not locked, so S7 was blocked, and both cases became pending human escalations. F4 stops these preregs from being *locked*, but it does not stop the synthesis from being *applied*.
- **A report contradicts its audit.** E-0049's `report.json` still says `pass=true` after the executor withdrew the result. Nothing checks that the two agree.
- **Agreement without checking.** Both models agreed to send E-0052 to execution while it had an open fatal issue. A vote with an unresolved fatal issue should not be able to choose S7.

## 4. Directive conflicts
- Directive 12-03 ("prefer fresh generation; run many pilots") conflicts with practice. 0 GPU-h has been used, and every recent prereg is CPU-only. The process has no rule that forces a GPU pilot.
- Directive 12-03 asks for up to 6 pilot preregs per synthesis. The pre-flight check still uses CONFIRM-tier strictness, which rejects pilots twice (iterations 22 and 26).

## 5. Proposed changes

**P1 (`gate/budget/rule`, needs human approval). Block S7 when a fatal issue is open.**
- **Problem:** E-0052 went to execution with an unresolved fatal issue (iteration 21).
- **Change:** in `decide.md` and the engine, if any vote has a non-empty `unresolved_fatal`, then `next≠S7`.
- **Risk:** slower execution.
- **Success metric:** the share of S7 runs later marked infeasible goes down.

**P2 (`gate/budget/rule`). Do not apply a synthesis that was rejected twice.**
- **Problem:** iterations 22 and 26.
- **Change:** a twice-rejected synthesis is not applied. The thread falls back to S1 with the rejection reasons attached.
- **Risk:** the loop could stall. Mitigate this by escalating on the third rejection.
- **Success metric:** zero "applied without lock" escalations.

**P3 (`prompt-wording`). Add a data-availability table to S6.**
- **Problem:** E-0049, E-0052, and the iteration 26 filter bug.
- **Change:** add to `S6_prereg.md`: "Before any stored-row design, list every field the analysis needs, and for each give the file, one example value, and whether it is truncated. If any needed field is missing, the design must be fresh generation."
- **Risk:** low.
- **Success metric:** the infeasible-at-audit rate among stored-row experiments.

**P4 (`gate/budget/rule`). Add a GPU pilot floor.**
- **Problem:** 0 GPU-h used against the 12-03 directives.
- **Change:** if `gpu_h_used` has not increased for 3 iterations, the next S1 or S6 synthesis must queue at least one fresh-generation pilot with full logging: tokens, logprobs, finish reasons, and full tool output.
- **Risk:** low-value runs.
- **Success metric:** GPU-h per iteration, and the number of pilots with full logs.

**P5 (`prompt-wording`). Check that reports agree with audits.**
- **Problem:** E-0049's `report.json` says pass after the result was withdrawn.
- **Change:** in `audit.md`, require that the report's `pass` agrees with the audit verdict. If they disagree, the audit fails.
- **Success metric:** escalations of this kind go to 0.

**P6 (`prompt-wording`). Make pre-flight match the pilot tier.**
- **Change:** in `review.md` and `ticket_check.md`, reject a PILOT-tier prereg only for infeasibility or for missing baselines and token charging, not for power. Power is checked at the CONFIRM tier.
- **Success metric:** twice-rejected pilots fall.

## 6. Roadmap check
| Item | Trigger | Signal values | Met? |
|---|---|---|---|
| R1 (auto-apply reviewed retro prompt patches) | ≥ 3 CHANGELOG entries that applied a retro proposal unchanged, none reverted | CHANGELOG has no retro-applied entries | No |
| R2 (prompt regression check by replay) | `prompt_versions` ≥ 2 **and** a metric got worse after the latest prompt change | `prompt_versions` = 5, but `late_kill_rate` is null and fabrication flags fell (0.026 → 0.0) | No |
| R3 (pairwise tournament for ranking candidates) | `round2_rate` ≥ 0.3 | `round2_rate` = 0.1, and no evidence of top-ranked candidates being repeatedly killed at S5 | No |
| R4 (aggregate metric charts in the report) | `metrics_lines` ≥ 2000 or `iterations` ≥ 40 | `metrics_lines` = 324, `iterations` = 20 | No |

```roadmap
triggered: []
```
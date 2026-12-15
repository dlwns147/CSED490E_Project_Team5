# Retro — iteration 210 (thread T07, Part P: no-check natural-language proofs)

**Summary.** I read the last five iterations' decisions and apply logs (207–211), the changelog, the directives, and the engine-computed `signals.json`. The loop spends a lot of model tokens and almost no GPU: 499M input tokens and about $342, against 14.3 of 300 GPU-hours. Most recent P (propose) iterations in thread T07 produced no runnable experiment. I see three causes: a vote rule the engine keeps overriding, prereg format rejections, and a measurement that only the PI can perform. One roadmap item, R4, is triggered by signals. I am fairly confident about these patterns because they come from the logs. How much each change would help is a guess.

## 1. What worked
- **Iteration 211 (T05):** E-0141 was created, its prereg was locked and it was queued in the same P stage. That follows the 12-03 directive ("queue a pilot the same stage"). Two dead hypotheses also went to the graveyard (G-0038, G-0039, both stored-pair headroom analyses) instead of lingering.
- **Iteration 207 (T05):** E-0139 gave a decisive negative. RESTART's edge over one Euler attempt disappears once re-sent input costs more than about 2.5% of a generated token. The thread then pivoted cheaply instead of rerunning.
- **Citation checks:** every reference in iterations 210 and 211 was VERIFIED by the apply step (arXiv:2606.04883, 2602.03814, 2606.30852). The current prompt version has no fabrication flags; the previous version had 0.056 per review.

## 2. Waste
- **GPU is idle while tokens burn.** 14.3 GPU-h have been used (4.8% of the cap), compared with $342 of agent calls. The 12-03 directive says GPU use is the bottleneck, but T07 has not run a fresh-generation proof experiment since that directive.
- **Iteration 210 lost its prereg to a format check.** The apply log says "prereg not queued: `- Size:` must state the independent units…". The P stage should have caught this before the decision, not after it.
- **Iterations 208 and 210 repeated the same escalation:** "please label the 16-proof blind packet (E-0137)". The thread stalled on it twice.

## 3. Failure patterns
- **The guard overrides the vote:** `owner_invalid->fallback` fired in 3 of 5 recent iterations (208, 209, 210). Each time Claude voted A (analyze) with nothing queued or running, and the guard sent it back to P. This is a prompt-wording failure: the decide prompt does not tell the voter to check the queue.
- **The validity measurement depends on the PI.** CHARTER §3e and rule 17 forbid any model from judging candidates, and Claude's own two reading passes disagreed (G-0040). As a result, T07 cannot measure proof accuracy without human labels.
- **Infrastructure:** metrics log 18 `infeasible` and 6 `crash` events. Changelog examples are E-0116/18/19 (dispositions queued as preregs), E-0139 (the `cd &&` syntax error, F14 staged but not installed) and the E-0133 mode-000 key file.

## 4. Directive conflicts
- **T07 vs. the no-check rule.** The 12-03 directive asks T07 for fresh-generation pilots with measured accuracy. Rule 17 forbids model judging, and offline grading needs PI labels, which have not arrived. The process cannot satisfy both without one of:
  - (a) a budget of PI labels per experiment, or
  - (b) proof problems that have a mechanically checkable component (for example, a final-answer subpart).

  This needs a PI decision.

## 5. Proposed changes
1. **Queue check in the decide prompt** (`prompt-wording`).
   - **Problem:** 3 of 5 votes were overridden by `owner_invalid->fallback` (iterations 208–210).
   - **Change:** add to `decide.md`: "Before voting A, confirm one of this thread's experiments is queued or running (see Run info experiment_queue); otherwise vote P."
   - **Risk:** none.
   - **Metric:** the fallback rate falls below 10% over the next 10 decisions.
2. **Prereg field check in the P stage** (`prompt-wording`).
   - **Problem:** iteration 210's prereg was rejected for the `Size:` field.
   - **Change:** add to `P_propose.md` a checklist of required prereg fields that the apply step validates, including `Size:` (independent units and why they resolve the threshold above noise).
   - **Metric:** zero "prereg not queued" lines in apply logs.
3. **Install the staged engine fix F14 at the next restart** (`gate/budget/rule`: engine change).
   - **Problem:** E-0139 failed with return code 2 because the one-item pre-run breaks on `cd x && ...`, and 0-GPU experiments are given a Slurm GPU.
   - **Change:** install the staged F14 fix with the next batched restart.
   - **Metric:** no rc-2 failures in one-item pre-runs.
4. **Cap repeated human escalations** (`gate/budget/rule`).
   - **Problem:** the same labelling escalation was raised twice and the thread stalled.
   - **Change:** if the same escalation is unanswered after two iterations, the thread pauses automatically instead of re-proposing.
   - **Risk:** T07 idles.
   - **Metric:** no duplicate escalations.
5. **PI decision on how T07 measures validity** (`gate/budget/rule`).
   - **Problem:** see section 4.
   - **Change:** choose option (a) or (b) above.

## 6. Roadmap check

| Item | Status | Signal values | Triggered? |
|---|---|---|---|
| R1 (retro proposals as reviewed prompt patches) | deferred | No changelog entry in the recent entries shows a retro proposal applied unchanged; the trigger needs 3 or more. | No |
| R2 (prompt regression check by replay) | deferred | `prompt_versions` = 20 meets the ≥ 2 condition. `late_kill_rate` improved from 1.0 to 0.0, and `fabrication_flags_per_review` is null for the current version. | No (neither metric got worse) |
| R3 (pairwise tournament for ranking candidates) | deferred | `round2_rate` = 0.0 is below 0.3. No evidence that top-ranked candidates were repeatedly killed. | No |
| R4 (aggregate metric charts in the report) | deferred | `iterations` = 210, which meets the ≥ 40 condition. | **Yes** |

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 210 >= 40 (signals.metrics_lines = 1462 < 2000)"
```
# Retro, iteration 78 (Claude)

**Summary.** I went through `metrics.jsonl` (848 lines), `signals.json`, STATE, the changelog, the directives, and the recent iterations 74, 81, 84, 85 and 87. The loop now fails in a different place. It used to stall on designs that could not be run. Now it spends many cheap model calls on design gates that never pass, while the GPUs sit idle: 5.5 of 300 GPU-hours are booked, against $228 and 311M input tokens of model calls. The best item is E-0103, a 0.48 GPU-hour check showing that replaying capped runs from long logs is not valid path by path on the real server. It caught that cheaply, before a bank of 8 or more GPU-hours was built on the idea. I am confident about the counts below. I don't know why owner votes were invalid, and say how to find out.

## 1. What worked
- **E-0103 (replay check, iterations 79→81→87).** For 0.48 GPU-hours it showed that same-seed runs on the real server match on 0 of 15 problems. That moved the T05 design to directly executed runs before the full bank was built. The A stage also found that the logged cost projection was too high: about 8.3 GPU-hours, not 10.3.
- **Citations.** Every citation check from iteration 2 to iteration 79 verified. The F3 title fix caught two wrong titles of our own.
- **One-round P/D gates (template 42f8ed3).** After 18 iterations without a ticket, they turned design work into tickets: E-0103 in iteration 79, E-0104 and E-0105 in iteration 84.

## 2. Waste
- **Design-gate churn, iterations 57–84.** 15 gate reviews were held and none passed; each found 2 to 8 major issues. 13 decisions ended as `owner_invalid->fallback`, sending the thread back to P with 0 to 3 claim changes. T08 needed 8 iterations (61 to 84) to queue a 15-minute CPU run. That run, E-0104, then failed on an `IndentationError`. A compile check or a 10-row dry run before queueing would have caught it in seconds.
- **The S1 loop in full mode, iterations 2–39.** 13 decisions went from S1 straight back to S1. The unified cycle has since fixed this.
- **Main-thread scans at iterations 60, 67 and 78.** They added 0 to 1 claims each, while no thread had a run in progress.
- **Repeated retros.** Retros run every 5 iterations. Both models reported R4 at iterations 60, 75 and 80, and it is still deferred. Each retro re-reads 849 metric lines and finds the same thing.
- **GPU use.** 5.5 of 300 GPU-hours in about 27 hours, all of it self-reported.

## 3. Failure patterns
- **The gate's pass flag carries no information.** 0 of 15 gates passed, yet preregs are queued anyway after the owner's response.
- **Audit loophole.** E-0103 passed its audit with `jobs: 0` and `gpu_h_source: self_reported`. Audit rule 5a says such results must be flagged, and the 12-02 directive requires every run to go through `rloop job`.
- **A reporting error that bypassed review.** E-0103's report gave I3 (top-5 logprob coverage) as 1.0, but the measured value under the prereg's definition is 0.9969, below the registered 0.999. Under the decision rule, that would drop DeepConf-6. The audit missed it. The owner's A analysis found it, but the blind review was skipped (`checked_by: null`) because no claim status changed.
- **Engine misclassification.** E-0104's `IndentationError` was classified as `env`, so the ticket is now `env_blocked` and waiting on the PI, when it should have gone to a crash fix round.
- **Exec format repairs.** 12 of the 24 format repairs are the exec-report or brief blocks, needed on every exec run. At iteration 50 the precheck repeated the same issue three times in 40 seconds.
- **Self-preference (historical).** In full mode, all 62 of 62 cross-reviews preferred the reviewer's own answer. The solo mode with gates removed that comparison.

## 4. Directive conflicts
- **Pilots pass the gate when runnable (12-03).** This is not written in `gate_review.md`. Gates in iterations 78 to 84 still failed with 2 to 7 major issues each.
- **At least one pilot queued or running per active thread.** Right now only E-0105 is running. T05 is at D with nothing queued, and T06 has had no ticket since E-0102. No process step enforces this directive.
- **Every run through `rloop job`.** Jobs on gpu-server are started by hand (P02, P03, E-0102), so the budget ledger leaves them out. As a result, "GPU-hours remaining: 294.5" means nothing.
- **Cost should include active parameters × tokens (12-03), and possibly re-sent input tokens (C-0161).** Rule 10 still charges only generated tokens. In E-0103, input was 128k tokens per attempt against 8k generated.

## 5. Proposed changes
1. **[gate/budget/rule] Write the pilot clause into the gate.** Add to `gate_review.md`: "For pilot-tier preregs (≤ 2 GPU-h or CPU-only, no claim promotion), `pass: true` when the run is runnable, budgeted and has a falsifier; bookkeeping objections are `minor`. Use `major` only for confounds that make the result uninterpretable."
   - Fixes: 0 of 15 gates passed, and T08 took 8 iterations to queue one run.
   - Risk: weak pilots get through. That is acceptable, because pilots never change claims.
   - Metric: median iterations from first P to ticket, per thread (now 8 for T08), and the gate pass rate on pilot preregs.
2. **[gate/budget/rule] Dry run before admission.** No ticket is queued unless `py_compile`, plus a 10-row dry run (or the known-answer test), passed and is logged. Also fix the classifier so that SyntaxError, IndentationError and NameError count as `crash`, not `env` (call it F9).
   - Fixes: E-0104's late failure and its wrong block.
   - Metric: exec failures of kind crash or env that happen in the first minute of a run.
3. **[gate/budget/rule] Audit and A-stage review.**
   - The audit cannot pass when `gpu_h > 0` and `jobs = 0`.
   - The A stage keeps its blind review whenever the owner's draft reports a gap between the exec report and the raw data that changes which branch of the decision rule applies.
   - Fixes: E-0103 (no job records, and the I3 misreport).
   - Risk: one extra call per affected A stage.
   - Metric: discrepancies found after an audit passed.
4. **[prompt-wording] Exact block skeleton in `execute.md`.** End the prompt with the literal `exec-report` and `brief` skeleton, including the field `sanity_test_passed`.
   - Fixes: 12 format repairs on exec runs.
   - Metric: format repairs per exec, aiming for at most 0.2.
5. **[prompt-wording] Find out why owner votes are invalid, then state the valid votes per stage in the owner prompt.** The cause of the 13 invalid votes is unknown. The cheapest check is to read `guard_notes` in iterations 70, 76 and 77. Then list the valid `next` values for P and D in the prompt.
   - Metric: `owner_invalid->fallback` decisions per 10 decisions (now 13 of 25).
6. **[gate/budget/rule] The PI decides on R4 (build it or reject it), and `retro_every` goes back to 10.**
   - Fixes: three retros in a row reporting the same item.

## 6. Roadmap check
- **R1 — not triggered.** The changelog has no entry that applied a retro proposal unchanged.
- **R2 — not triggered.** `prompt_versions = 12` is at least 2, but the current prompt version has `late_kill_rate = null` and `fabrication_flags_per_review = null` (2 decisions, no reviews). Nothing shows it is worse than before the change.
- **R3 — not triggered.** `round2_rate = 0.0`, below 0.3. The unified mode has no S5 stage, so there is no evidence of top-ranked candidates being killed in S5.
- **R4 — triggered.** `iterations = 78`, which is at least 40.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 78 >= 40 (metrics_lines = 848 < 2000; the trigger is an OR); both retros also reported R4 at iterations 60, 75 and 80 and it is still deferred"
```
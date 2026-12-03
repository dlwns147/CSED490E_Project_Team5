# Retro at iteration 80 (thread T08, process review)

**Summary.** I went through iterations 57–80, `process/metrics.jsonl` (796 lines), the changelog, the roadmap signals and the prompts in use. The loop's checks are catching real errors: the citation checks, the engine guards F1–F3 and the gate reviews all found genuine problems. But the loop has nearly stopped turning designs into measurements. All 12 recorded design-gate reviews failed, 11 of the last 24 decisions were fallbacks from an invalid owner vote, and in 80 iterations the loop has recorded 0.0 GPU-hours [OBS:process/metrics.jsonl] [OBS:process/signals.json]. I am confident in these counts; they come from the records. The causes I give for them are my inference.

## 1. What worked
- **Citations.** 19 citation checks verified every reference they checked. F3 (title matching in both directions) caught two wrong titles of our own before they spread [OBS:process/CHANGELOG.md].
- **Engine guards.** F1 (append-only prereg lock registry) caught an operator overwriting E-0050's prereg [OBS:process/CHANGELOG.md].
- **Gates found real flaws.** In iteration 79 (T05, restart frontier), the reviewer found three errors the owner accepted, each of which would have invalidated a result:
  - a zero-violation bootstrap used as an audit bound;
  - an MDE (minimum detectable effect) variance that left out between-problem variance;
  - a hard-cap versus completed-request cutoff mismatch [OBS:recent/0079-T05-P/synthesis.md].
- **Evaluation-first paid off.** Iteration 80 (T08) found that the parser behind E-0102 (the Part B reward screen) takes answer shape from the reference solution, so the "label-free" rewards may leak labels [OBS:recent/0080-T08-D/decision.yaml].
- **Cost accounting gap found.** Iteration 78 (S2) found that the cost metric ignores context re-sent on every tool call (C-0161), and both references it cited verified.

## 2. Waste
- **Spend versus output.** 80 iterations have used $219 of Claude calls (Codex usage is not priced) and 25.7 agent-hours. Input tokens total 297M against 4.5M output tokens, a ratio of 66 to 1 [OBS:process/signals.json].
- **Only two loop-run experiment records.** E-0048 used no GPU, and E-0102 failed because of the bridge bug.
- **P/D ping-pong.** Iterations 57–80 alternated between P (propose) and D (redesign) and queued one experiment, E-0103 (iteration 79).
- **Small runs held for many rounds.**
  - T07 (proofs) spent 8 design rounds on a 1.5 GPU-hour preparation run before the engine auto-paused it (iteration 76).
  - T05's 1–1.5 GPU-hour instrument check was rejected several times.
  - Each design round costs roughly what the run would. A pilot-tier gate should have let these run.
- **Repair loop.** The pre-run check on E-0102 raised the same issue (`sanity_test_passed` missing) three times in 38 seconds. Format repair cannot fix a missing test, and the audit failed anyway (iteration 50).

## 3. Failure patterns
- **Invalid owner votes.** The owner voted A (analyse) with nothing queued 11 times (rule `owner_invalid->fallback`, iterations 57–80).
- **Gate never passes.** 0 of 12 gates passed, with a mean of 5.3 major issues per gate. The majors look real rather than inflated, but the pilot tier is being reviewed to confirm-tier standard. P syntheses run 369–447 lines.
- **Ownership imbalance.** Claude owned 11 of the 12 gates and is also the only executor, so executor bias has no counterweight at the owner step.
- **Accounting loophole.** gpu-server runs (E-0100/E-0101/E-0102) were started by hand and are not metered, so the 300 GPU-hour budget gate never binds. The engine records `gpu_h_source: self_reported` with `jobs: 0`.
- **No fabrication, no graveyard re-proposals, no rubber-stamping seen.**

## 4. Directive conflicts
1. **Pilot tier versus gate.** CHARTER §3c says a pilot gets "one quick Codex pre-flight, then RUN, many in parallel", but queue admission needs a gate pass, and no gate has passed. Owners escalated exactly this in iterations 76 and 79.
2. **"Dry run before review" (merged plan rule 3).** The owner session could not get approval even for a read-only CPU replay (iteration 80), so this rule cannot be met as the sessions run now.
3. **"Charge every cost" and the GPU budget.** These cannot hold while gpu-server jobs bypass `rloop job`.

## 5. Proposed changes

| # | Type | Problem (evidence) | Change | Risk | Metric that shows it worked |
|---|---|---|---|---|---|
| C1 | gate/budget/rule | 0 of 12 gates passed; one experiment queued in 24 iterations | A prereg marked `tier: pilot` with budget ≤ 2 GPU-h is admitted unless the reviewer marks an issue `blocking` (the run would be uninformative or unsafe). Other majors become required checks in that thread's A stage. Add the `blocking` severity to `gate_review.md`. | Flawed pilots run. This is bounded: 2 GPU-h each, and pilots never promote claims. | At least 1 experiment queued per 3 P/D iterations; GPU-h measured per iteration |
| C2 | prompt-wording | 11 `owner_invalid` fallbacks | In `solo.md`/`decide.md`: "Vote A only if your prereg is already queued or running, or your gate passed. After `pass: false`, vote D." | None | `owner_invalid->fallback` count goes to 0 |
| C3 | gate/budget/rule | gpu_h_used stays 0.0 while gpu-server runs | Every gpu-server run goes through a wrapper that writes `jobs.jsonl`. A running experiment with 0 metered jobs for more than 1 hour raises a non-blocking escalation. | Small tooling work | gpu_h_used > 0 and matches the gpu-server logs |
| C4 | gate/budget/rule | Same pre-run issue repeated 3 times (E-0102) | If a pre-run issue repeats, stop format repair and send the experiment back to the executor as an `infeasible` or fix ticket. | None | No repeated pre-run issues in the metrics |
| C5 | prompt-wording | P answers of 369–447 lines; the 12-02 directive already said designs grow too large | `P_propose.md`: pilot prereg at most about 60 lines; analysis beyond the prereg goes in a separate `notes` section the gate skims. | Detail gets lost | Synthesis length, majors per gate |
| C6 | gate/budget/rule | Dry run impossible without approval (iteration 80) | Pre-approve read-only CPU replays under `experiments/*/` for the owner session, or let a CPU dry-run ticket go through the queue without the gate. | Permission scope | Gate reviews that cite an actual dry run |

## 6. Roadmap check
- **R1** (retro proposals applied as reviewed prompt patches): not triggered. The changelog has no entry that applied a retro proposal.
- **R2** (prompt regression check by replay): not triggered. `prompt_versions` = 11 ≥ 2, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are both null, so neither can be worse than before.
- **R3** (pairwise tournament for ranking candidates): not triggered. `round2_rate` = 0.0 < 0.3, and with no S5 stage in the unified cycle there is no record of top-ranked candidates being killed.
- **R4** (aggregate metric charts in the report): triggered. `iterations` = 80 ≥ 40. Both retros already reported it at iterations 60 and 75, and it is still deferred, so the PI needs to approve or reject it.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 80 >= 40 (metrics_lines = 796 < 2000; trigger is OR); both retros also reported R4 at iterations 60 and 75 and it remains deferred"
```
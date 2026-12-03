# Retro: iteration 75 (thread T08, at the design stage)

**Summary.** Since the unified propose/design/analyze cycle was adopted (from iteration 57), the loop has not queued a single new experiment. All 8 logged gate reviews failed (iterations 66–76). Nine of the 17 thread decisions in that period were cast for a stage the guards forbid, and the engine overrode them with a fallback. The engine has recorded 0.0 GPU-hours out of 300, after $212.6 and 284M input tokens of model calls. I am confident this is a structural deadlock, not a lack of ideas: text-only stages are being judged by a gate that asks for executable artifacts.

## 1. What worked
- **Forced minimal 0-GPU preregistrations under the old flow (iterations 7–21)** produced the project's informative results [OBS:process/directives.md]:
  - E-0035 (priced hindsight headroom of 2.9–14.3 U over fixed baselines);
  - E-0040 (within-pair accuracy of trace signals);
  - E-0045 (the self-built checker is dominated by PHP);
  - E-0047 (GATE-NC trade-off on MathConstruct).
- **Citation discipline.** All 17 citation checks verified every title [OBS:process/metrics.jsonl]. Engine fixes F1 (prereg lock moved to an append-only registry) and F3 (two-way title matching) each caught real errors.
- **Claim renumbering across threads.** In iteration 75, C-0152..C-0157 were renumbered to C-0154..C-0159, and the cross-references inside them stayed consistent (C-0155 cites C-0154) [OBS:knowledge/claims.jsonl].

## 2. Waste
- **Iterations 57–76:** 17 thread decisions, 0 preregistrations admitted, about 30 new claims all still "hypothesized" [OBS:STATE.yaml]. Between iterations 70 and 76 alone, about $9.3 of model calls produced nothing that can run [OBS:recent/*/decision.yaml].
- **T07 (no-check proofs)** went through 8 design rounds for a 1.5 GPU-hour preparation run before it was auto-paused at iteration 76. Each round found new bookkeeping faults; the reviewer's major-issue count went 6, 8, 3, 7, 3 rather than falling [OBS:process/metrics.jsonl].
- **The design gate should have stopped this pattern after round 2.** Instead the fallback sent each thread back to P, which re-proposes ideas, rather than to D, which only redesigns [INFER].

## 3. Failure patterns
- **Gate bar versus text-only stages.** Reviews reject because "no frozen command, manifest, passing fixtures or logged dry run exist" (iterations 70 and 75). Neither P nor D can execute anything, and three threads escalated exactly this [OBS:STATE.yaml pending_human].
- **Votes cast before the gate outcome.** The owner votes A ("experiments queued") before its design has been reviewed. The guard then voids the vote: "no results to analyze and none of this thread's experiments are queued" appears in 9 of 17 decisions [OBS:recent/0070-T08-P/decision.yaml].
- **Self-preference.** 62 of 78 cross-reviews (79%) preferred the reviewer's own answer [OBS:process/metrics.jsonl].
- **Scope drift.** T08 owns C-0024 (corrected-policy evaluation on OR). It is now designing reader-validity tests (C-0154..C-0157) on E-0102, which is thread T06's Part B screen [OBS:knowledge/INDEX.md]. The finding is valuable as an evaluation audit (rule 14), but the design work should belong to T06 [INFER].
- **No fabricated citations found.**

## 4. Directive conflicts
1. **Pilot tier.** The pilot tier (directive of 12-03: "one quick Codex pre-flight, then RUN") cannot be met, because `gate_review.md` applies the full queue-admission bar to every P/D design.
2. **"Fresh generation only, no more stored-row diagnostics."** It is unclear whether this forbids tabulating already-generated fresh rows (E-0100 seeds 21–26, E-0102 calibration rows). This was escalated in iterations 70 and 72 and is still unanswered.
3. **"Every run goes through `rloop job`."** E-0102's gpu-server jobs are started by hand (see the CHANGELOG caveat), so the engine records 0.0 GPU-hours ("self_reported"). The GPU signals are uninformative as a result.

## 5. Proposed changes

**P1 (gate/budget/rule) — a pre-gate smoke run for P/D designs.**
- **Problem:** the deadlock in §3. Its evidence is the escalations in iterations 70, 71, 75 and 76.
- **Change:** before the P/D gate review, Claude may run a CPU-only `rloop job` of at most 15 minutes and 0 GPU. It runs the known-answer fixtures and a 10-row dry run, and its log and manifest go into the gate bundle. Add to `gate_review.md` under D/P: "Judge the attached smoke-run log; do not raise the absence of a dry run if `smoke/` is present."
- **Risk:** some code gets written for designs that are later rejected.
- **Metric:** the share of P/D gates passing on the second look rises above 0; median design rounds before queueing is at most 2.

**P2 (gate/budget/rule) — a pilot-tier admission bar.**
- **Change:** in `gate_review.md`, for a prereg marked `tier: pilot` with GPU at most 2 h, `major` is limited to:
  - wrong data or labels;
  - uncharged tokens;
  - a missing or broken known-answer test;
  - an unsafe budget.

  Bookkeeping fixes become `minor` and go onto an executor checklist.
- **Why:** it implements the directive of 12-03. Pilots never promote claims, which limits the damage a weaker design can do.
- **Risk:** weaker pilots use GPU time. The engine audit still runs.
- **Metric:** pilots queued per 10 iterations, and the pilot audit-failure rate.

**P3 (gate/budget/rule) — rejected design goes to D, and stuck threads stop early.**
- **Change:** when a gate rejects a design twice, the thread's next stage is D, not the P fallback. After 3 consecutive rejected rounds the thread auto-pauses, with a blocking escalation, instead of after 8.
- **Metric:** the `owner_invalid->fallback` rate, and the number of design rounds per admitted experiment.

**P4 (prompt-wording) — vote with the gate in mind (`decide.md`).**
- **Change:** add: "In P/D your vote is cast before the gate. Vote A only if this thread already has a queued or running experiment; otherwise vote D (or P for new ideas)."
- **Risk:** negligible.
- **Metric:** invalid owner votes fall from 9 of 17 to 0.

**P5 (prompt-wording) — scope hand-off (`_common.md`, research threads paragraph).**
- **Change:** add: "If your finding concerns another thread's experiment, record it as an observation and flag that thread; do not design experiments on it."
- **Metric:** no thread queues work on another thread's experiment.

## 6. Roadmap check
- **R1 (retro proposals applied automatically) — not met.** No CHANGELOG entry applies a retro proposal unchanged.
- **R2 (prompt regression replay) — not met.** `prompt_versions = 11 ≥ 2`, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are both null, so neither can be worse than before.
- **R3 (pairwise tournament) — not met.** `round2_rate = 0.0 < 0.3`, and there is no S5 kill evidence in the unified cycle.
- **R4 (metric charts in the report) — met.** `signals.iterations = 75 ≥ 40`. Both models already reported R4 at iteration 60, but its status in ROADMAP.md is still `deferred`, so it is waiting on human approval.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 75 >= 40 (metrics_lines = 765 < 2000; trigger is OR); also reported by both retros at iteration 60 and still deferred"
```
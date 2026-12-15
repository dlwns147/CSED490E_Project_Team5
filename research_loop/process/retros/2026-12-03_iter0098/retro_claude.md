# Retro (iteration 98, main thread)

**Summary.** I read the signals file, the roadmap, the changelog, the directives and the latest decisions (iterations 102–111). The loop has used **5.5 of 300 GPU-hours (1.8%)**, but **$246 and 342M input tokens** in model calls over 98 iterations. Most of the waste is in process mechanics: design gates rejecting the same thing repeatedly, crash rounds counted as fix rounds, and an engine flag that ran one idea iteration per start. Weak science is a smaller share. One roadmap item, R4, is triggered by its signal. I am fairly confident in the waste diagnosis. I am less sure the proposed fixes are the right size.

## 1. What worked
- **Template 42f8ed3 (one review round at the P/D gates, adopted 12-03 06:45Z).** This ended the repeated "Codex still rejects the design" escalations on T05, T07 and T08 during iterations 62–84. Since then, decisions 110 and 111 resolved with 0–1 rounds. [OBS:process/CHANGELOG.md; recent/0110-S7, 0111-T07-A]
- **Evaluation-first auditing caught real problems before any claim moved.** E-0102 (the small-model screen) was closed as exploratory because its checker-fixture gate never passed. E-0106 (the max_tokens invariance pilot) was correctly labelled incomplete and imprecise rather than as a null result. [OBS:process/directives.md]
- **Citation discipline holds.** Under earlier prompt versions there were 0.056 fabrication flags per review. [OBS:process/signals.json]

## 2. Waste
- **Model spend against GPU spend is upside down.** $246 and 342M input tokens bought 5.5 GPU-hours of experiments. The PI's directive "GPU use is the bottleneck" is still not being met. [OBS:signals.json budget]
- **Idea threads sat idle for a whole day.** `rloop cycle` defaults to `--max-iters 1`, so each engine start ran only one idea iteration. This was found at 13:05Z. [OBS:CHANGELOG]
- **E-0108 (the proof restart screen) died at the A stage when the gate should have stopped it.** Its kill rule could not trigger at n=40 problems (claim C-0182). Rule 11, which requires the minimum detectable effect (MDE) to be computed before a run, should have caught this when the prereg was written. [OBS:recent/0111-T07-A]
- **Fix-round budget was burned on infrastructure crashes, not design flaws.** For E-0102, a bridge crash on router-inserted flags counted as fix round 1. For E-0106, a dropped ssh connection (rc 255) counted as a fix round. E-0104 was misclassified as "env" from setup failures that had already been rerun successfully. F9 now fixes the E-0104 case only. [OBS:CHANGELOG, directives]

## 3. Failure patterns
- **Gate loophole.** The prereg MDE/power check is something the model asserts, not something the engine computes. The E-0108 kill rule is the evidence.
- **Lost provenance.** E-0106's round-0 event logs were overwritten, and E-0102's interrupted-calibration tokens were lost. Both made results unusable after the fact.
- **Format repairs:** 25 in total. This is not alarming, but it is not zero.
- I found no ignored graveyard entries and no self-preference evidence in the records I read. My sample was small.

## 4. Directive conflicts
- **"Keep GPUs busy, many pilots in parallel" against rule 11, "do not run if underpowered."** Pilots are exempt from claim promotion, but they still go through MDE-style gates. The 12-03 operator decision softened this for pilots of 2 GPU-hours or less, but `_common.md` rule 11 was never updated, so the prompts still say the opposite.
- **"Each part must always have an active line"** cannot be met: T01, T02 and T04 are stopped, and T06 (Part B) has no running experiment in the queue snapshot.

## 5. Proposed changes

| # | Type | Problem (evidence) | Exact change | Risk | Success metric |
|---|---|---|---|---|---|
| P1 | gate/budget/rule | Kill rules that cannot fire (E-0108) | In `S6_prereg.md` and `D_design.md`, every kill row must include `n`, `s_D` (from a measurement or a pilot) and the computed MDE. The engine refuses to queue the prereg if a kill threshold is smaller than the MDE. | Slows the first prereg when `s_D` is unknown (fallback: a calibration-only pilot) | Zero A-stage findings of the form "kill rule cannot trigger" over the next 20 decisions |
| P2 | gate/budget/rule | Crash rounds consume fix rounds (E-0102, E-0106) | A failure with rc 255, a bridge error, or a setup failure that was rerun successfully is classed as `infra` and does not count toward the 2 fix rounds | A real design failure could be mislabelled as infra | Escalations reading "audit failing after 2 fix rounds" where one round was infra drop to 0 |
| P3 | prompt-wording | Rule 11 contradicts the pilot-tier directive | Append to `_common.md` rule 11: "Pilot tier (≤2 GPU-h, no claim change): report the MDE but do not block on it." | Underpowered pilots get over-read | Pilots queued per active thread per 10 iterations rises above 1 |
| P4 | gate/budget/rule | Too much model spend per GPU-hour | Add a signal for USD per GPU-hour. When it exceeds $20/GPU-h with GPU slots idle, the engine skips S2 and coordinate calls until a queued pilot starts | Fewer new ideas | GPU-hours used per 10 iterations; USD per GPU-hour |
| P5 | prompt-wording | Lost logs (E-0106) | In `execute.md`: write event logs append-only under `attempts/<n>/` and never overwrite them | Disk use | No more "provenance incomplete" audit findings |

## 6. Roadmap check
- **R1 (retro proposals as reviewed prompt patches):** not triggered. The changelog contains no entries that applied a retro proposal unchanged; it needs at least 3.
- **R2 (prompt regression check by replay):** not triggered. `prompt_versions` is 16, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are null (only 2 decisions so far), so "worse after the change" cannot be shown.
- **R3 (pairwise tournament for ranking candidates):** not triggered. `round2_rate` is 0.0, below 0.3. I found no evidence of top-ranked candidates repeatedly killed at S5.
- **R4 (aggregate metric charts in the report):** triggered. `signals.iterations` is 98, which is at least 40.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 98 >= 40"
```
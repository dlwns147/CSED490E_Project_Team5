# Retro, iteration 130 (Claude)

**Summary.** I read the five most recent iterations (123–130), the roadmap signals, the changelog and the directives. The main problem is not bad ideas. The loop spends a lot of model budget on designs that never reach a GPU: 5.5 of 300 GPU-hours used, against USD 259 and 367 M input tokens over 130 iterations. Several hypotheses were killed at the design or preparation stage after a full proposal cycle, when a cheap identity check would have killed them first. I am fairly confident in this diagnosis, because it comes straight from the budget signals and the recent decisions. The proposed fixes are untested.

## 1. What worked
- **E-0113 (restart at the first submission reminder), iteration 128.** This was a fresh-generation screen against a measured rival, RESTART (restart only when an attempt ends without submitting). It gave a clean negative result: lower accuracy *and* higher cost. Its audit passed, and the T10 analysis correctly kept "screened out" separate from "formally refuted", because the prereg forbade pilot-driven status changes. [OBS:recent/0128-T10-A/synthesis.md]
- **Review → response discipline at iteration 130.** The reviewer's overreaching "universal cutoff kill rule" was answered with a reasoned *alternative*, not accepted wholesale: the stored token ratio was 0.75 versus RESTART, so savings are not uniformly negligible. This is the constructive-critic rule working in both directions. [OBS:recent/0130-T09-P/synthesis.md]
- **Operator infrastructure fixes** (F7 bridge flags, F10 symlinked bundles, `--max-iters` default) found real causes of idle threads. [OBS:process/CHANGELOG.md]

## 2. Waste
- **GPU underuse.** `gpu_h_used = 5.5 / 300` while `usd_used = 259` [OBS:process/signals.json]. The PI's directive "GPU use is the bottleneck, not ideas" is not being met. [OBS:process/directives.md]
- **Late death of E-0109 (submission-objective restart pilot).** It reached preparation before anyone noticed that its selected treatment *is* its RESTART comparator, so the expected difference was zero by construction. Iteration 127 (D) and iteration 130 (P) both went to diagnosing this. [OBS:recent/0127-T09-D/synthesis.md] A one-line equivalence check at P should have caught it before any prereg was locked.
- **Thread T09 consumed P → D → P cycles** and ended by recommending that it merge into T05. Its scope ("does submission-based restart timing beat RESTART?") overlapped T05 from the start, so the thread-spawn step should have caught the overlap. [INFER]

## 3. Failure patterns
- **Degenerate designs pass the design gate.** A treatment identical to the comparator is not "a confound". It is a zero-information experiment, and the gate has no explicit check for it.
- **Rubber-stamp risk:** `round2_rate = 0.0` and `disagree_rate = 0.1` over 130 iterations [OBS:process/signals.json]. In solo_with_gates mode this may be structural, but near-zero disagreement is weak evidence that the reviews have teeth. [SPEC]
- **No fabricated citations were flagged under the current prompt version.** Current `fabrication_flags_per_review` is null with 6 decisions; the previous rate was 0.056. Too few decisions to judge.
- **Operational crashes recorded as scientific failures.** Before the fix, the E-0106 escalation came from an ssh drop being counted as a fix round. [OBS:process/directives.md]

## 4. Directive conflicts
- The directive "Each active thread should keep ≥ 1 pilot queued or running" conflicts with the queue backpressure setting (`experiments.max_queued`, which pauses P/D while the queue is full). Six experiments are running and `room: 6`, so idea threads can stall even though Slurm has free GPUs. [OBS:Run info] [INFER]

## 5. Proposed changes
1. **Distinctness check at P** (`prompt-wording`, low risk). Add to the P prompt: "Before locking a prereg, state in one line how the treatment's action differs from the rival's on at least one concrete input. If no such input exists, the design is infeasible; do not submit it."
   - Problem it fixes: E-0109.
   - Risk: one extra line of output per prereg.
   - Metric that shows it worked: zero preregs closed as "identical to comparator" in the next 20 iterations.
2. **Overlap check at thread spawn** (`prompt-wording`). When S2 proposes a thread, it must name the closest existing thread and explain why the new problem is not a sub-question of it.
   - Problem it fixes: T09 duplicating T05.
   - Metric that shows it worked: fewer threads stopped as "merge into X".
3. **GPU-floor rule** (`gate/budget/rule`, needs human approval). When `gpu_h_used / usd_used` falls below a threshold and GPUs are free, the engine exempts pilot-tier tickets from `max_queued`.
   - Problem it fixes: 5.5 GPU-h used against $259 of model calls.
   - Risk: the queue fills with weak pilots.
   - Metric that shows it worked: GPU-h per iteration over the next 20 iterations.
4. **Separate infrastructure crashes from fix rounds** (`gate/budget/rule`). Any exit with rc 255 or a lost transport does not count toward the audit-escalation limit.

## 6. Roadmap check
- **R1 (retro proposals as reviewed prompt patches):** not met. The changelog has only 2 mentions of "retro" and no entries that apply a retro proposal unchanged.
- **R2 (prompt regression check by replay):** not met. `prompt_versions = 17 ≥ 2`, but both `late_kill_rate` and `fabrication_flags_per_review` are null for the current prompt version, so "worse than before" cannot be shown.
- **R3 (pairwise tournament for ranking):** not met. `round2_rate = 0.0 < 0.3`, and the recent decisions show no evidence of top-ranked candidates being killed while lower-ranked ones survived.
- **R4 (aggregate metric charts in the report):** triggered, because `iterations = 130 ≥ 40`.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 130 >= 40"
```
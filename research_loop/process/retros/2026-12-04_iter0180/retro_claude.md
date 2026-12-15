I've read the inputs (signals, roadmap, changelog, directives, recent decisions, metrics). Here is the retro.

# Retro: iteration 180 (thread T05, Part A frontier)

## Summary
The loop's process is stable, with no fabricated citations flagged this prompt version and almost no disagreement between the models. Its main problem is converting effort into compute. Only 13.5 of the 300 GPU-hours (4.5%) have been used, while about US$304 and 442M input tokens have gone to model calls. That is despite several user directives saying idle GPUs are the bottleneck. I am confident about this diagnosis because it comes directly from the engine's signals. I am less sure the fixes below will work. Only roadmap item R4 is triggered.

## 1. What worked
- **Fresh, fully logged generation pays off.** E-0107 (510 fresh Euler attempts from gpt-oss-120b, 170 problems × seeds 151–153, every token's log-probability and top-5 list kept) made three old claims testable at iteration 180. Those are C-0083 (wrong final messages are more confident), C-0084 (the windowed-minimum confidence is biased by length) and C-0089 (tool calls and confidence are uncorrelated once problem and correctness are fixed). The new test (CONFFLOOR) costs about one CPU-hour. Earlier stored banks could not test them because they kept only scalars (E-0050/51/52).
- **Audits block only on issues that change decisions.** E-0110 was closed cleanly with a kill row met (stop-rate difference +0.010 [−0.005, +0.027]). Its unresolved part was labelled "threshold met; claim unresolved" rather than over-claimed (directives 12-04).
- **Pre-run input checks.** The 13 `infeasible` events in metrics were mostly stopped without spending GPU time (upstream bb376c1).

## 2. Waste
- **Model calls are far more expensive than experiments.** The loop has used 442M input tokens against 6.6M output, a 67:1 ratio. Most of the money goes to re-reading bundles, not to new reasoning. Over the same period, GPU use stayed at 13.46 h across iterations 176–180: no GPU was used in those five iterations.
- **Old stored-row hypotheses are being revived.** Iterations 177 and 180 (T05) both went to CPU re-scoring: first E-0123, which was infeasible because the stored top-5 data had gaps, then its repair. That is legitimate, but it ignores T05's actual question, which is whether RESTART is on the frontier against short-m@k, DeepConf and PHP on fresh runs. That question has no locked GPU pilot. The P/D design stage should have redirected this.
- **Dispositions were queued as experiments.** E-0116, E-0118 and E-0119 were preregs that said "NOT ADMITTED" but were queued anyway (CHANGELOG 12-03 16:00Z). This cost calls and queue slots.

## 3. Failure patterns
- **Reviews no longer run in solo-with-gates mode.** `round2_rate` is 0.0 and `disagree_rate` is 0.1, and every recent decision shows `review_passed: false`, `solo: true`. Agreement is near-total because the second model is largely absent, not because the work is validated.
- **The late-kill rate is 1.0 in the current prompt version (39 decisions).** Every kill happened late, at the audit stage (S8), rather than at review (S5). This fits the missing review: confounds surface only at audit, as in E-0110's construction-validity issue.
- **Directives are duplicated.** The E-0110 acceptance appears twice on 12-04. This is harmless now, but the file is growing without consolidation.

## 4. Directive conflicts
- "Keep ≥1 pilot queued or running per active thread while GPUs are free" (12-03) conflicts with the actual GPU use of 13.5 h. Queue room is 6, and E-0132, a CPU-only experiment, is T05's only queued item. The process does not currently enforce the directive.
- "Fresh generation only, no more stored-row diagnostics" versus CONFFLOOR. The tension is only partial, because E-0107 is a fresh bank. Even so, the design stage needs a rule that says when re-scoring a fresh bank still counts as fresh work.

## 5. Proposed changes
1. **Require a GPU pilot in the design (D) stage** (`gate/budget/rule`).
   - **Problem:** zero GPU-hours over five iterations, despite three user directives.
   - **Change:** in `rloop/prompts/` for D, a thread whose last two experiments were CPU-only must lock a GPU pilot on fresh generation (≤2 GPU-h) or state why none is runnable.
   - **Risk:** rushed pilots.
   - **Success metric:** at least 20 GPU-hours used within the next 10 iterations.
2. **Never queue dispositions** (`prompt-wording` plus a small engine check).
   - **Problem:** E-0116, E-0118 and E-0119 were queued as experiments.
   - **Change:** a prereg whose first line is a disposition (`no_experiment` / `NOT ADMITTED`) is not written as a ```prereg``` block.
   - **Risk:** none.
   - **Success metric:** zero `infeasible: disposition` events.
3. **Restore a cheap peer pre-flight in solo mode** (`gate/budget/rule`).
   - **Problem:** the late-kill rate is 1.0 and `review_passed` is false throughout.
   - **Change:** one short review by the other model of each locked prereg, limited to confounds that would make the result uninterpretable (per the 12-03 operator rule).
   - **Risk:** design loops return.
   - **Success metric:** late-kill rate below 0.5 in the next prompt version.
4. **Trim bundles** (`prompt-wording`).
   - **Problem:** the 67:1 input-to-output token ratio.
   - **Change:** outside the S0–S2 stages, include only claims in the thread's scope and the two most recent `recent/` entries.
   - **Success metric:** input tokens per call fall by 30% or more.

## 6. Roadmap check
- **R1 (retro proposals applied automatically as reviewed prompt patches):** not triggered. The CHANGELOG entries are upstream adoptions and operator fixes. None of them is a retro proposal applied unchanged.
- **R2 (prompt regression check by replay):** not triggered. `prompt_versions` is 18, but the previous version's `late_kill_rate` is null and the current `fabrication_flags_per_review` is null. "Worse than before" therefore cannot be computed.
- **R3 (pairwise tournament for ranking candidates):** not triggered. `round2_rate` is 0.0, below the 0.3 threshold, and there is no evidence of top-ranked candidates repeatedly dying at review.
- **R4 (metric charts in the report):** triggered. `iterations` is 180, above the threshold of 40.

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 180 >= 40"
```
# Phase C′ faithfulness check: the iteration-47 T06 synthesis (fresh Qwen3-4B reward screen)

## Summary

I checked the synthesis against both candidates and both reviews. The synthesis turns the two candidates into one bounded pilot. It is a fresh Qwen3-4B screen with 64 MathConstruct development problems and 8 rollouts each. It separates the completion (termination) part of the shortness–correctness association from the residual part that survives within termination states. The other proposals (the forced-finalization prefix probe and the matched-update transfer test) are kept but not registered.

I found no faithfulness or validity problem that would justify rejection:
- The three fatal flaws raised in the review of A were all removed, and the synthesis says why.
- The four weaknesses raised in the review of B are all handled: power was not addressed, the capability gate was missing, the majority-vote comparison was missing, and the reward was undefined.
- The prereg can be run as written.

I am fairly confident in approval. Below are some minor points that I do not consider blocking.

## 1. Dropped items

- **A's Qwen3-8B reference arm** (A ran 276 problems on both 4B and 8B). This arm is excluded in the Budget section and appears only as a conflict about panel size. Its stated purpose was to be a capability reference. The synthesis does not explain why that purpose is deferred. The latest operator directive keeps Qwen3-8B only as a capability reference and makes Qwen3-4B the training target, so the omission is defensible but should be stated. Minor.
- **A's family-heterogeneity statistic** (the variance τ² of the shorter-is-correct rate across families). This becomes "report family summaries descriptively". The review of A gave the reason: heterogeneity in the untrained model is not evidence about transfer after training. Acceptable.
- Everything else of substance from both candidates is kept, dropped with a reason taken from a review, or listed in the "Dropped" table. That covers the finish-only and shuffled controls, the equivalence band, untouched confirmation families, KL matching, the grader audit strata, the known-answer fixtures, and the OR/Euler parking-lot item.

## 2. Distortion and misattribution

- I found none that matters. C-0054 (historical shorter-attempt discrimination: 0.661, interval [0.545, 0.770]) matches `knowledge/INDEX.md`.
- The historical power numbers match `prev/synthesis.md`: planning MDE about 0.008 against a residual covariance of 0.0054, and an extrapolated fresh MDE near 0.010. Both are correctly labelled as attributed historical values.
- The 10% accuracy and 15% mixed-outcome thresholds are correctly relabelled as pilot triage rules rather than kill rules, as the review of A required.
- One tag, `[OBS:check_feedback.md]`, points to a file that is not in this bundle. It presumably holds the earlier checker feedback. Cosmetic.

## 3. Conflicts

The conflicts are turned into actions rather than settled by argument:
- Panel size: decided by a calibration gate.
- 4B versus 8B scope: deferred to S2 at 0 GPU-hours.
- Update-experiment cost: deferred until training throughput is measured.

The 276-versus-64 conflict is only partly resolved. The calibration reports the required cluster count, (2.80·s_D/0.010)², so it does tell us whether a larger panel would be needed. However, the registration cannot expand on its own, and the synthesis says so explicitly ("selecting the smaller pilot … does not establish that the smaller design is scientifically superior").

## 4. Fatal flaws flagged by the reviews

All three fatal flaws from the review of A were removed, each with its reason:
- the claim that a 1-point accuracy margin can never be confirmed on MathConstruct;
- the within-modal-class discordance statistic, which is undefined;
- treating the prefix probe as evidence of redundant reasoning.

The review of B listed no fatal flaws.

## 5. Machine-readable blocks and queue admission

- **Claims block.** `claims-jsonl` is valid JSON. It contains updates only, and both statuses are unchanged (C-0101 `open`, C-0103 `hypothesized`), so no new IDs are needed and nothing is promoted.
- **Prereg sections.** It has every section of the template.
- **Predictions block.** It has a metric (the within-state covariance W), directions, thresholds (±0.010), and a power stop.
- **Known-answer checks.** There are synthetic termination-only and planted-association fixtures, plus the C = W + B identity check.
- **Budget.** 4 GPU-h hard ceiling, far under the 16 GPU-h per-experiment cap. 512 rollouts of at most 16k tokens on a 4B model is plausible within it.
- **Dependencies.** There are no `Depends on` entries, which is correct.
- **Power.**
  - The registered effect (0.010) equals the planning MDE and is larger than the historical residual (0.0054). The synthesis states this openly: it only screens for large effects, and a smaller effect would come out imprecise rather than falsified.
  - Under the 12-03 PILOT-tier directive, a full power analysis is reserved for the CONFIRM tier, so I do not treat this as a rule-11 violation.
- **Minor ambiguity.** In the decision table, "W resolves positive, with the registered large-effect magnitude retained" does not say which interval bound is meant. The natural reading is that the CI lower bound is above 0 and the upper bound is at least 0.010. The executor should write that down at lock time.

## 6. Readability

The body explains its IDs (C-0101, C-0103, C-0054, C-0072, C-0073, C-0077, E-0040) and defines its symbols (Y, R, K, Z, W, B, G, H, U). The brief:
- is in English, as `human_language` requires;
- has no evidence tags, IDs, or A/B labels;
- describes support at the right strength: the historical rate as "an audited experiment on another model", and fresh mechanisms as "reasoning and planning assumptions";
- says plainly that we do not know yet whether fresh alignment is detectable, and that calibration is the cheapest check.

Its "Result" section describes the planned design, which is acceptable because no result exists yet.

## 7. Research overview

No `research-md` block is required in S1 (it is required only in S3, S4 and S8), and none is present.

```verdict
approved: true
issues: []
```

## Vote

- The pilot needs approval and queueing before S8 is possible, and this thread has nothing in `mine_pending`.
- The cheapest open uncertainty is bookkeeping and design rather than compute. C-0101 and C-0103 still name Qwen3-8B, while the binding operator decision makes Qwen3-4B the training target.
- The unseen-family population for C-0103 is also undecided: MathConstruct families alone, or OR/Euler as well. The number of families in the manifest is unknown, and counting them costs 0 GPU-hours.
- S2 can settle both while the screen runs.
- Priority stays high: the screen's outcome (capability floor, termination-only, or residual alignment) decides whether any Part B training is worth paying for.

```vote
next: S2
focus: [C-0101, C-0103]
reason: "Restate C-0101 (label-free RL for cheaper MathConstruct solutions) and C-0103 (training-family gains with unseen-family accuracy loss) for the Qwen3-4B training target, and fix the unseen-family evaluation population (count MathConstruct families; consider OR/Euler), while the 4 GPU-hour fresh Qwen3-4B reward screen runs."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```
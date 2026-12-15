# Retro, iteration 120 (thread T09, design stage)

**Summary.** I read the last five recent iterations (113, 115, 117, 118, 120), the engine signals, the roadmap and the changelog. The main problem is waste: designs that could not be built reached execution, and the pipeline still spends a lot on model calls compared with what it learns. Of the 300 GPU-hour cap, 5.5 GPU-h have been used, against $255 and 355M input tokens spent on model calls. Only one roadmap item, R4 (aggregate metric charts in the report), meets its trigger: 120 iterations is past its threshold of 40.

## 1. What worked
- **Iteration 120** labelled E-0109 (the submission-objective restart pilot) as *infeasible*, not as falsified or imprecise, and moved no claim. Project rule 15, which keeps those three outcomes apart, did its job.
- **Iteration 115** parked the fixed-token cutoff restarts (C-0146) after they clearly lost on E-0107 (the logged Euler attempt bank). The next step it chose was a CPU-only replay that costs 0 GPU-h, which is good information per unit cost.
- Recent operator decisions are now in force: pilot-tier runs pass the design gate when runnable, and P/D gates get one review round. In the last 10 decisions the rate of second voting rounds is 0.0 and the disagreement rate is 0.1, so the design-rejection loops of iterations 76–83 have stopped.

## 2. Waste
- **E-0109 died at preparation, and design should have caught it.** In its implementation, the policy chosen by the "minimise tokens per submission" objective (a 38,000-token cutoff) was identical to its RESTART comparator: the token ratio was 1.0 and the accuracy difference was 0. The development table also showed that only the 8,000-token cutoff saved tokens (ratio 0.75), and it lost 11.7 utility units. The prereg's own power and runtime checks then failed admission. A five-minute dry run of the selector on the development split before queuing would have shown all of this.
- **Compute versus calls.** GPU use is 1.8% of the cap while model-call spend keeps rising. The 12-03 operator directive says GPU use is the bottleneck, not ideas, so the call budget is going to deliberation rather than measurement.

## 3. Failure patterns
- **Unchecked equivalence of arms.** No prompt asks whether the treatment and comparator can collapse to the same policy, either after selection or by definition.
- **Power gate checked too late.** Rule 11 (gates are computed, not asserted) is enforced only at execution admission, not when the design is written.
- **Fabrication.** No new flags. The rate is unmeasured for the current prompt version (null) and was 0.056 flags per review before it. That is too little data to judge.
- **Format repairs.** There have been 25 so far. That is moderate, but it is a token cost.

## 4. Directive conflicts
- The 12-03 directive asks each active thread to keep one pilot queued or running. With five experiments running and room for six more, this conflicts with the `max_queued` backpressure only when the queue is full; it is not doing so now.
- The directive also pushes for speed, which can conflict with rule 11 when a design is pilot-tier. Pilot-tier runs move no claim, so I see no real conflict as long as that stays true.

## 5. Proposed changes

**P1 (`prompt-wording`) — arm-distinctness check in the D/P prompts.**
- **Problem:** E-0109's selected treatment was the same policy as its comparator.
- **Change:** add "Before registering, state the condition under which the selected treatment equals a comparator. If it can, the prereg must either exclude that selection or define the run as a no-op HOLD, decided before any generation."
- **Risk:** slightly longer preregs.
- **Metric:** the number of experiments ending infeasible at preparation because arms coincide should be 0 over the next 10 experiments.

**P2 (`gate/budget/rule`) — compute the MDE at design time.**
- **Problem:** E-0109 failed its power and runtime admission only after being queued. (MDE is the minimum detectable effect, about 2.80·s_D/√n from a paired, problem-clustered bootstrap.)
- **Change:** when a stored bank exists, a D-stage prereg must include an executed CPU dry run that reports the MDE and the projected runtime. If either fails, the design does not leave D.
- **Risk:** delays designs that have no prior bank, so those would be exempt.
- **Metric:** the infeasible-at-preparation rate among queued experiments.

**P3 (`prompt-wording`) — make the retro log which proposals it applies.**
- **Problem:** no changelog entry applies a retro proposal unchanged, so roadmap item R1 (retro proposals as reviewed prompt patches) can never be evaluated.
- **Change:** each applied retro proposal gets a changelog line tagged `retro-applied: <iter>/<id>`.
- **Risk:** none.
- **Metric:** a nonzero count within 3 retros.

## 6. Roadmap check
- **R1 (retro proposals as reviewed prompt patches):** not triggered. The changelog has 0 entries that applied a retro proposal unchanged; it needs 3.
- **R2 (prompt regression check by replay):** not triggered. `prompt_versions` = 16 meets its first condition, but the current version's `late_kill_rate` and `fabrication_flags_per_review` are null, so nothing shows things got worse.
- **R3 (pairwise tournament for ranking candidates):** not triggered. `round2_rate` = 0.0, below 0.3, and the recent iterations show no pattern of top-ranked candidates being killed at S5.
- **R4 (aggregate metric charts in the report):** triggered. `iterations` = 120, at least the threshold of 40. (`metrics_lines` = 995 is below its 2000 threshold, but the trigger needs only one of the two.)

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 120 >= 40"
```
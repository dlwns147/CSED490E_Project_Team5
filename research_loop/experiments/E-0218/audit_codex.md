**The registered rows yield PROMOTE, but the audit fails the no-leakage gate.** All seven tasks appear once per arm for `tasks_closed`. V3 has six values of 7 and one of 0, giving a mean of 6. V2 has seven zeros. The decision uses the absolute V3 count, with promotion at 5 or more and kill at 2 or fewer. `konig_general` is the sole recorded failure.

The count is exact for these seven fixed tasks. To assess sensitivity to task composition, resampling seven paired tasks gives a V3-minus-V2 count distributed as `Binomial(7, 6/7)`, with a 95% percentile interval of **[4, 7]**. The advantage over V2 stays positive throughout. The one-task cushion above the minimum winning count is within resampling noise because the interval includes HOLD.

**The blocking issue is how the backend obtained the proofs.** `frozen_backend.json` records that a diagnostic search on all seven evaluation references led to two changes before scoring. Freezing afterward establishes which backend ran, but leaves no independent evaluation of those changes. At the registered budget, search closed three tasks. The other three credited closures were `cover_monotone`, `equality_certificate`, and `konig_single_edge`. For each, `plan_for(task, st)` selects a hand-written chain from `PLANS[task]` and attaches the statement hash. The validator checks the chain against the statement, and the exporter produces a valid Lean proof. That establishes that the backend can **check and export** the supplied certificate. It leaves the registered generic-plan requirement unverified because the task ID supplies the chain. Excluding those three credits gives **3/7, HOLD**. The larger-budget search closed five, but the preregistration assigns that budget to separate reporting.

The production scorer and run records support the proof-checking result. The six credited proofs passed Lean compilation, ProofAudit kernel replay, and the bridge to the frozen intended proposition. All seven tasks passed their three offline scorer probes. Full job `1732597` lists all seven outcomes, has a matching log, and exited with rc 0. Setup, proposition checking, and compatibility testing each have a logged successful retry after an earlier failure. Final aggregation has a separate log and reproduces the counts already recorded by the full job.

Two other findings leave the seven-task decision arithmetic intact. First, the registered rival is the teammate’s V2 route, with zero specified by construction. The runner gives its parser V3-formatted inputs, and `aggregate.py` forces every baseline value to zero with `and False`. This reproduces the registered reference but provides no independent matched measurement. Second, the compatibility job exited successfully while its test result was `pass: false`. Four of five legacy references had unequal self-grade records. The test supplies `None` class IDs on the legacy side and computed IDs on the V3 side, so those comparisons do not establish a production regression. The 3,232 stored pairs compared with matched inputs showed zero score differences.

```audit
pass: false
verdict: promote
interval: "Recorded paired count advantage +6; 95% task-bootstrap interval [4, 7]. The interval crosses the promotion boundary."
blocking:
  - "Search was tuned on all seven evaluation references before the freeze."
  - "Three decision-relevant closures use hand-written chains selected by evaluation task ID. Requiring a generic plan produced from the statement leaves 3/7, HOLD."
nonblocking:
  - "V2 zero is the registered construction baseline. Aggregation hard-codes it, and the parser comparison uses V3 inputs."
  - "Legacy compatibility remains unverified for four reference self-grades because the test supplies different class-ID inputs."
```
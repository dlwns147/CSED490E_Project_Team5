The records show effective safeguards against interpreting failed preparation as scientific falsification, but unresolved routing and documentation inconsistencies still waste work. [OBS:recent/0120-T09-A/synthesis.md] [OBS:process/PROCESS.md] Only the aggregate-report roadmap trigger is demonstrably met; the supplied signals cannot establish whether recent prompt changes improved research quality. [OBS:process/signals.json]

## What worked

- **Iteration 120:** E-0109 (the submission-objective restart pilot) was classified as infeasible after preparation selected the same policy as its comparator and failed power/runtime admission. The analysis preserved the untested hypotheses rather than declaring them falsified. [OBS:recent/0120-T09-A/synthesis.md]
- **Iterations 123 and 125:** E-0113 and E-0115 (completed experiment tickets) received passing audits and separate engine verdicts, KILL and HOLD respectively. Audit success therefore did not automatically imply scientific success. [OBS:recent/0123-S7/decision.yaml] [OBS:recent/0125-S7/decision.yaml] [OBS:process/metrics.jsonl]

## Waste and failure patterns

**Preparation caught a comparison that could not test the hypothesis.** E-0109’s treatment and comparator implemented the same selected policy. The proposal stage should have specified what happens when selection produces identical arms; the executor correctly avoided evaluation generation. [OBS:recent/0120-T09-A/synthesis.md] [INFER]

**Useful discovery lacked an executable handoff.** Iteration 117 proposed preparation for C-0161 (input-cost sensitivity) and C-0174 (correct printed answers lost before submission), but its decision retained discovery because `main` is the scout. The vote contained no split, leaving these proposed next actions without a newly recorded owner. [OBS:recent/0117-S2/decision.yaml] [OBS:recent/0117-S2/apply_log.md]

**Review inputs remain expensive.** Iteration 123’s audit call recorded 245,156 input tokens, including 185,984 cached tokens, for an experiment completed without fix rounds. That does not establish unnecessary reading, but warrants inspecting bundle composition before adding more review calls. [OBS:process/metrics.jsonl] [INFER]

**Rejected-output handling is ambiguous.** Iteration 117 records `approved: false` while its apply log records claim-note and literature updates. This establishes partial application, not an unauthorized status promotion. The process document also retains “apply it anyway” for twice-rejected syntheses, conflicting with the charter’s rejection rule. [OBS:recent/0117-S2/decision.yaml] [OBS:recent/0117-S2/apply_log.md] [OBS:process/PROCESS.md] [OBS:CHARTER.md]

The supplied recent records do not establish fabricated citations, graveyard violations, rubber-stamp reviews, or self-preference. Missing current-version fabrication statistics cannot establish their absence either. [OBS:process/signals.json] [INFER]

## Directive conflicts

Fast exploratory pilots coexist with an unconditional detectable-effect gate. The distinction between estimating feasibility and testing an effect needs explicit resolution; silently waiving power would be unjustified. [OBS:PROMPT.md] [OBS:process/directives.md] [INFER]

The directive “fresh generation only, no more stored-row diagnostics” also conflicts with iteration 117’s proposed existing-bank analyses. Treating analysis of recently generated banks as an exception requires explicit scope, rather than repeatedly rediscovering the conflict. [OBS:process/directives.md] [OBS:recent/0117-S2/synthesis.md] [INFER]

## Proposed changes

These are reviewable proposals, not applied edits; this workspace is read-only.

1. **`prompt-wording` — scout handoff.** Append to `rloop/prompts/S2_problem.md`: “Every actionable shortlisted gap names an existing receiving thread or includes a split request; main cannot advance itself to P.” This addresses iteration 117. Risk: redundant threads; prefer existing owners. Metric: actionable scout outputs without recorded ownership. [INFER]

2. **`prompt-wording` — identical-arm handling.** Append to `rloop/prompts/P_propose.md`: “State whether treatment selection can yield the comparator’s exact policy. If so, predeclare a preparation-stop outcome without a performance verdict or evaluation generation.” Risk: overlooking informative alternative contrasts; retain them as separately designed follow-ups. Metric: identical-arm comparisons reaching generation. [INFER]

3. **`gate/budget/rule` — rejection semantics.** Replace “apply it anyway” in `process/PROCESS.md` with: “Rejected outputs cannot enqueue experiments or change claim status; any permitted metadata-only application must be explicitly identified in the decision and apply log.” Human approval is required. Risk: delaying useful corrections. Metric: unexplained rejected-output applications. [INFER]

## Roadmap check

- **R1:** Not demonstrated: the changelog does not establish three unchanged, unreverted retro adoptions. [OBS:process/CHANGELOG.md]
- **R2:** Not demonstrated: 17 prompt versions exist, but current deterioration metrics are null. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0, below 0.3; repeated ranking failures are not established. [OBS:process/signals.json]
- **R4:** Triggered: 117 iterations exceed 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 117 >= 40"
```
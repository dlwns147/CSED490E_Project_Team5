I reviewed the process records, recent decisions, prompts, and E-0109 preparation artifacts. Reviews prevented unsupported conclusions, but inconsistent instructions and weak fixtures still create avoidable work; these findings support targeted repairs, not a direction change. [INFER]

## What worked

- **Iteration 115:** Review caught an estimand mismatch in E-0107 (the fresh Euler calibration pilot): correctness versus completed length had been interpreted as submission hazard. The response withdrew the associated power calculation and retained the affected hypotheses as untested. [OBS:recent/0115-T05-A/synthesis.md]
- **Iteration 118:** Review corrected omitted replacement costs and fallback accuracy in RESTART-2 (restarting after the second unanswered submission reminder). The revised proposal restricted replay to accounting and feasibility rather than claim confirmation. [OBS:recent/0118-T05-P/synthesis.md]
- **Iteration 120:** E-0109 (submission-objective cutoff selection) stopped before evaluation because its selected treatment duplicated RESTART and failed admission. Its apply log preserved claim statuses; recorded expenditure was zero GPU-hours across two preparation jobs. [OBS:experiment/exec_report.md] [OBS:recent/0120-T09-A/apply_log.md]

## Waste and failure patterns

The identical-arm comparison should have ended at policy selection, before detailed power justification. Identical policies have zero expected improvement under matched execution and sampling; additional repetitions cannot resolve that design defect. [INFER]

E-0109’s “all fixtures passed” statement overstates coverage: its truncated-tool check bounds retained tokens, while its exact-distribution comparison reuses the same policy implementation. Neither independently verifies the promised execution semantics. Replace broad pass claims with explicit properties tested. [OBS:experiment/code/e0109_prep.py] [OBS:experiment/exec_report.md]

Iteration 115 also reports a discrepancy between zero GPU-hours in an audit record and approximately 2.87 GPU-hours in the job ledger. This is unresolved accounting evidence in the supplied synthesis, not independently remeasured expenditure. [OBS:recent/0115-T05-A/synthesis.md]

The recent corrections demonstrate substantive criticism rather than universal rubber-stamping. They do not establish absence of executor bias or self-preference. Current fabrication statistics are missing, so a trend cannot be inferred; no new fabricated citation or graveyard violation is established here. [OBS:process/signals.json] [INFER]

## Directive conflicts

The recorded rules disagree: `PROCESS.md` permits applying a twice-rejected synthesis, while the charter and changelog prohibit it. The audit prompt requests recomputation despite the explicit restriction that Codex never measures. [OBS:process/PROCESS.md] [OBS:CHARTER.md] [OBS:process/CHANGELOG.md] [OBS:rloop/prompts/audit.md] [OBS:process/directives.md]

The short pilot workflow also conflicts with the design prompt’s full-template requirement. Input-token pricing remains unresolved, preventing an unqualified cost-frontier conclusion; recording separate cost components can continue. [OBS:rloop/prompts/D_design.md] [OBS:process/directives.md] [OBS:STATE.yaml]

## Proposed changes

These are reviewable proposals; no files were changed.

1. **`prompt-wording` — identify duplicate arms early.** Append to `D_design.md`: “Before power analysis, describe an execution history where treatment and comparator take different actions. If selection returns the comparator, report policy identity and stop the unchanged design.” This addresses E-0109. Risk: an example alone does not establish a useful difference. Metric: identical-arm tickets reaching generation. [INFER]

2. **`prompt-wording` — bind fixtures to their claims.** Append to `audit.md`: “For each fixture, state the property tested and whether expected outcomes are independent of production code. Token bounds do not establish tool-execution semantics.” This addresses E-0109’s overstated coverage. Risk: extra fixture maintenance. Metric: semantic defects first discovered after generation. [INFER]

3. **`prompt-wording` — preserve role separation.** Replace “Recompute a few” in `audit.md` with “Inspect retained independent checks; request missing computations from Claude.” Risk: additional executor turnaround. Metric: auditor measurement violations and unresolved numerical discrepancies. [INFER]

4. **`gate/budget/rule` — requires human approval.** Replace the rejected-synthesis default with “Do not apply or queue rejected content; escalate non-blockingly.” Add an explicit pilot/confirmation branch to the design requirements, preserving the computed power rule unless separately amended. Risk: migration changes effective admission behavior. Metrics: rejected content applied, review rounds per pilot, and post-admission infeasibility. [INFER]

## Roadmap check

- **R1:** Not established; the changelog does not document three unchanged, unreverted retro proposals being applied. [OBS:process/CHANGELOG.md]
- **R2:** Not established. There are 16 prompt versions, but current late-kill and fabrication rates are null; deterioration cannot be assessed. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0, below 0.3; supplied records do not establish repeated ranking reversals. [OBS:process/signals.json]
- **R4:** Triggered: 120 iterations exceed the 40-iteration threshold. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 120 >= 40"
```
# Preregistration disposition — no experiment admitted

- Type: poc
- Target claims: []
- Code change: none
- Depends on: none
- Admission: NOT ADMITTED; do not enqueue.
- no_experiment: all_killed
- Inputs: none for execution.
- Start from: none.
- One-item command: none.
- Expected fields: none.
- Question: Does any reviewed replacement presently justify a distinct and decision-relevant experiment?
- Answer: No. The unchanged policy is identical to RESTART; the universal cutoff kill condition is contradicted by retained results; the Luby proposal lacks a valid quantitative prediction and intervention-specific feasibility calculation.

## Machine-readable predictions

```predictions
[]
```

## Hypotheses under test & predictions

No hypothesis is commissioned for testing. Policy identity predicts zero expected differences for the unchanged comparison. No empirical performance prediction is asserted for an untested Luby-prefix schedule.

## Design

- Manipulated variable: none.
- Controlled variables: not applicable.
- Strongest simple baseline for any successor: RESTART, with eligibility checked against the broader measured frontier.
- Model / data: no generation, replay, grading, or extraction commissioned.
- Seeds / independent items: zero new runs.
- Known-answer / sanity test: none commissioned.

## Metrics and statistical criterion

No new metrics are collected.

E-0109's stored planning MDEs were 6.28 accuracy points, 6.47 utility units and 1.67 ktok at 85 planned evaluation problems with two fresh replicates per arm. They do not certify the precision of a different schedule or replay estimator.

A successor must calculate its own paired problem-clustered MDE, approximately 2.80*s_D/sqrt(n), before running a decision experiment. An underpowered proposed experiment is redesigned rather than run and retrospectively excused as imprecise.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| No reviewed design passes admission | No justified experiment is available in this thread | Park C-0169; retain existing parked hypotheses | STOP for this thread |
| A distinct feasible proposal later meets the revival condition | The unresolved question becomes testable | Reconsider parking; no automatic support | P |

## Budget

- Max GPU-hours: 0.
- Max experimental CPU time: 0.
- Max execution wall-clock: 0.

## Pseudocode

```text
Do not instantiate a new experiment from this disposition.
Do not rerun the identical-policy comparison.
Do not modify the existing running ticket.
Preserve the distinction between rejected designs and refuted hypotheses.
```

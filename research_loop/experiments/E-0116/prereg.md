# Preregistration — NOT ADMITTED: unchanged submission-objective restart

- Type: poc
- Target claims: C-0175, C-0176
- Code change: none
- Depends on: none
- Admission: NOT ADMITTED. Do not enqueue or execute this disposition.
- Setting: Part A, standard no check.
- Tier: pilot; no empirical claim-status changes.
- Inputs: none for execution, because no run is admitted.
- Reviewed design evidence: `experiment/prereg.md`, `experiment/code/e0109_prep.py`, `experiment/results/prep.json`, and `experiment/audit.json`; all exist in the listed workspace.
- Start from: none; the reviewed preparation script is not authorized for another run.
- One-item command: none.
- Expected fields: none; do not create empirical metrics for an unexecuted comparison.
- Question: Can the unchanged selected policy distinguish submission-efficiency transfer from accuracy-sacrificing savings against RESTART?
- Answer: No. The selected treatment and comparator have identical action rules.

## Machine-readable predictions

These preserve the existing performance targets for reference. They are not executable admission criteria, and no result values should be fabricated for them.

```predictions
- claim: C-0175
  role: win
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: below
  threshold: -0.10
  why: "The existing hypothesis requires at least ten percent fewer generated tokens."
- claim: C-0175
  role: win
  metric: accuracy
  group: submission_restart
  vs: frozen_rival
  direction: above
  threshold: -0.02
  why: "The existing hypothesis permits no more than two percentage points of accuracy loss."
- claim: C-0175
  role: win
  metric: utility
  group: submission_restart
  vs: frozen_rival
  direction: above
  threshold: 2.0
  why: "The existing hypothesis requires at least two utility units of improvement."
- claim: C-0175
  role: kill
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: above
  threshold: -0.10
  why: "Failure to save ten percent of tokens violates the existing performance prediction."
- claim: C-0176
  role: win
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: below
  threshold: -0.10
  why: "The accuracy-sacrifice hypothesis also requires at least ten percent token savings."
- claim: C-0176
  role: win
  metric: accuracy
  group: submission_restart
  vs: frozen_rival
  direction: below
  threshold: -0.02
  why: "The accuracy-sacrifice hypothesis requires an accuracy loss exceeding two percentage points."
- claim: C-0176
  role: kill
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: above
  threshold: -0.10
  why: "Absence of the required token saving violates the accuracy-sacrifice hypothesis."
```

## Hypotheses under test & predictions

| Hypothesis | Required outcome | Current design limitation |
|---|---|---|
| C-0175: submission savings preserve accuracy and improve utility | Token ratio at most 0.90, accuracy difference at least −0.02, utility difference at least 2. | Identical policies predict ratio 1 and differences 0 in expectation. |
| C-0176: submission savings sacrifice accuracy | Token ratio at most 0.90 and accuracy difference below −0.02. | Identical policies predict ratio 1 and accuracy difference 0 in expectation. |

## Design

- Manipulated variable: none remains after the development selector chooses the full cutoff.
- Controlled variables: the frozen policy definitions, including submission detection, second-attempt admission, cap, and fallback.
- Strongest eligible measured baseline in E-0109: RESTART.
- Model / data: no new model execution or dataset construction.
- Seeds / independent items: zero new sessions and zero new evaluation items.
- Sizing decision: no finite sample size repairs the lack of a treatment contrast.
- Known-answer / sanity test: none is commissioned; another fixture run would not resolve the design limitation.

## Metrics

- Primary: no new empirical metric.
- Required for any successor: paired accuracy and token costs, with U = 100 × accuracy − 0.5 × generated ktok.
- Secondary for any successor: input usage, active-parameter tokens, retries, failed work, finish reasons, truncation, available logits, tool traces, and execution provenance.
- Grading: any successor must audit specification, gold, and grader disagreements offline before attributing a gain.

## Statistical criterion

No statistical test is admitted for the unchanged comparison. The previous minimum detectable effects do not certify any successor intervention. A successor must supply a numerical, problem-clustered power calculation before generation.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Current policy identity remains | The proposed comparison has no method contrast. | Propose parking the current implementations of C-0175 and C-0176; no refutation. | P |
| A genuinely different policy is proposed | The intervention and its predictions require a new design. | Keep C-0169 open. | P |
| Only sample size or budget changes | The identity problem remains unresolved. | None. | P |

## Budget

- Max GPU-hours: 0.
- Max additional CPU experiment time: 0.
- Max execution wall-clock: 0.
- No generation, replay measurement, or grading is authorized by this disposition.

## Pseudocode

```text
Do not enqueue the unchanged comparison.
Preserve E-0109's infeasible outcome.
Record the proposed parking decision.
Return the broader problem to proposal work.
Require a distinct policy and a justified effect before issuing a new executable preregistration.
```

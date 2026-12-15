# Preregistration — Finite submission-objective restart versus one measured rival

- Type: poc
- Target claims: C-0175, C-0176
- Code change: new
- Depends on: E-0107: the fresh logged Euler bank, its audit disposition, and compatible baseline artifacts.
- Tier: pilot; no automatic claim-status changes.
- Setting: standard no check; correctness is evaluated offline only.
- Question: Does a submission-only cutoff objective reduce tokens while preserving accuracy against one measured rival?
- Admission: preparation may proceed when dependency artifacts arrive; generation is disabled until the numerical power and runtime certificate passes.

## Machine-readable predictions

```predictions
- claim: C-0175
  role: win
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: below
  threshold: -0.10
  why: "The submission-objective policy must save at least ten percent of generated tokens after charging all policy work."
- claim: C-0175
  role: win
  metric: accuracy
  group: submission_restart
  vs: frozen_rival
  direction: above
  threshold: -0.02
  why: "The policy must preserve accuracy within two percentage points."
- claim: C-0175
  role: win
  metric: utility
  group: submission_restart
  vs: frozen_rival
  direction: above
  threshold: 2.0
  why: "The policy must gain at least two utility units."
- claim: C-0175
  role: kill
  metric: tokens_per_problem
  group: submission_restart
  vs: frozen_rival
  relative: true
  direction: above
  threshold: -0.10
  why: "A precise saving below ten percent fails the registered efficiency requirement."
- claim: C-0175
  role: kill
  metric: accuracy
  group: submission_restart
  vs: frozen_rival
  direction: below
  threshold: -0.02
  why: "A precise accuracy loss exceeding two percentage points fails the registered accuracy requirement."
- claim: C-0175
  role: kill
  metric: utility
  group: submission_restart
  vs: frozen_rival
  direction: below
  threshold: 2.0
  why: "A precise gain below two utility units fails the registered utility requirement."
- claim: C-0176
  metric: accuracy
  group: submission_restart
  vs: frozen_rival
  direction: below
  threshold: -0.02
  why: "Accuracy-sacrificing savings require this accuracy loss together with a token ratio at most 0.90."
```

Engine point-estimate outcomes are pilot screens. Scientific win or failure requires the confidence-interval criteria below; a screen does not change the ledger.

## Hypotheses under test and predictions

| Hypothesis | Predicted outcome | Contradictory outcome |
|---|---|---|
| C-0175, submission objective transfers to utility | Token ratio at most 0.90, accuracy difference at least −0.02, utility difference at least 2. | Any requirement fails precisely. |
| C-0176, submission savings sacrifice accuracy | Token ratio at most 0.90 and accuracy difference below −0.02. | Either condition fails precisely. |
| Unregistered artifact alternative | Development estimates disagree with direct results or depend strongly on accounting and pooling assumptions. | Estimates are stable and agree with direct results within uncertainty. |

## Design

- Executor: Claude writes code, computes preparation statistics, runs generation and audits disagreements. Codex reviews artifacts without producing new labels or measurements.
- Model/data: gpt-oss-120b and the canonical Euler manifest from E-0107.
- Split: sort canonical IDs by SHA-256 of `T09-100:<id>`; the first floor(N/2) problems are development and the remainder evaluation. Freeze the manifest before reading outcomes.
- Independent items: evaluation problems, not sessions. Use two fresh independent session replicates per arm per evaluation problem.
- Manipulated variable: submission-objective restart versus one frozen measured rival.
- Controls: checkpoint, effort, prompt, sampling parameters, tool environment, reminder protocol, public answer reader, grader, fallback handling and token accounting.
- Cutoff grid: 8,000, 16,000, 24,000 and 38,000 generated tokens.
- Development estimator: for each problem, apply the specified two-attempt policy to all available ordered pairs of independent development sessions; average pairs within problem before averaging problems. Require at least two independent sessions per development problem. Replayed cutoff estimates remain explicitly conditional on C-0167, distributional cap invariance.
- Selection: minimize predicted total two-attempt tokens divided by predicted total submission probability. Exclude zero-submission candidates; break ties toward the larger cutoff. Do not use correctness labels for this selection.
- Method: execute at most two fresh attempts at the selected cutoff. Stop at the first submission. If neither submits, return the second attempt's last nonempty answer, then the first attempt's last nonempty answer, then empty.
- Cap semantics: limit each request by remaining generated-token allowance and do not execute a length-truncated tool request.
- Rival: select the eligible measured development policy with highest utility among ONE, termination-triggered RESTART, PHP, short-m@k and online DeepConf. Require compatible specification, reader and complete cost records. Break ties by lower token cost, then the listed order. Freeze the exact implementation and settings. Missing required records produce INFEASIBLE, not an invented baseline.
- Evaluation: directly execute both arms; randomize their order within problem blocks. Matching seed labels do not imply matched token paths.
- Seed manifest: Claude records unused seeds and session identifiers before generation.
- Scope: comparison with one measured rival; no complete-frontier or cross-family claim.

## Preparation and power gate

Preparation is bounded feasibility work within this ticket, not a separate hazard experiment.

1. Verify dependency provenance, grader eligibility, complete usage records and ordered-pair independence.
2. Compute finite-policy submission, accuracy, fallback and token predictions. Report pooled-model differences as sensitivity, without fitting a decisive per-problem hazard model.
3. Check the finite-cutoff opportunity against the same two-attempt policy at 38,000 tokens. Simultaneous uncertainty across the cutoff grid must accompany any assertion that all finite cutoffs lack useful savings. A point estimate below ten percent is not a claim kill.
4. Compute paired problem-level standard deviations for accuracy, utility and the token contrast from compatible development records. Unsupported contrasts cannot receive an assumed variance.
5. Publish the actual minimum detectable effects before generation:
   MDE ≈ 2.80 × s_D / sqrt(n).
   For the token requirement, use the paired contrast C_method − 0.90 C_rival.
6. Assess power against the distance between the anticipated effect and each decision boundary: −0.02 accuracy, +2 utility units and zero for the token contrast above. Detecting a positive utility difference does not establish a gain above two units.
7. Use the full frozen evaluation half, with no outcome-dependent enlargement or repeated significance checking. If compatible estimates do not support adequate power for the promised decision, return INFEASIBLE/UNDERPOWERED without generation.
8. Project runtime from measured throughput, including both arms, two replicates, dry run and failed work. If the two-GPU-hour ceiling cannot accommodate the design, return INFEASIBLE.

No numerical MDE is available in this bundle. This registration does not assert that the gate has passed and does not authorize an underpowered run. Development replay uncertainty must enter the feasibility assessment; if it prevents a defensible assessment, return to design.

## Known-answer and sanity tests

Before evaluation, Claude verifies synthetic fixtures covering immediate submission, terminal non-submission, cutoff inside a tool request, correct fallback after two non-submissions, and wrong early submission.

An exact finite-distribution fixture must reproduce the registered two-attempt formulas, including fallback. A heterogeneous fixture must distinguish the ordered-pair estimator from the pooled plug-in estimate. These are instrument tests, not empirical model findings.

After the power gate, execute a ten-row development dry run across the two arms. Charge its cost and exclude those development problems from evaluation.

## Metrics

- Primary: paired accuracy difference and generated-token ratio.
- Required summary: U = 100 × accuracy − 0.5 × thousands of generated tokens.
- Additional cost: requested input tokens, available cached-input usage, active-parameter tokens, tool time, retries and aborted work.
- Development and dry-run costs: report separately and include in total experimental expenditure; show an amortized-cost sensitivity rather than hiding fixed preparation costs.
- Diagnostics: submission rate, submitted-answer precision, fallback contribution, direct-versus-development prediction error.
- Traces: requests, responses, available token IDs and log probabilities, finish reasons, truncation, reminders, tool calls and outputs, exceptions, retries and job provenance.
- Evaluation audit: Claude examines every accuracy-discordant pair against the problem specification, gold and grader before attributing gain. Unresolved grades receive bounds; retain the original frozen-grader result alongside adjudicated sensitivity.

## Statistical criterion

Use a paired problem-clustered bootstrap, retaining both session replicates and arms within each resampled problem. Report simultaneous 95% intervals across the three primary decision contrasts.

A scientific win requires the accuracy lower bound above −0.02, utility lower bound above 2, and token-ratio upper bound below 0.90. Failure requires the corresponding interval wholly on the losing side. Equality or overlap is HOLD/imprecise.

Neither a pooled hazard curve nor correctness-aware development predictions establish the causal mechanism.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All win requirements established | The scoped policy merits independent confirmation. | None in pilot tier. | A, then P for confirmation |
| Any requirement fails precisely | The registered performance prediction fails on the tested population. | None automatically; analysis records the failure. | A |
| Token savings and accuracy loss both established | C-0176's outcome pattern is observed; cause remains unknown. | None in pilot tier. | A |
| Intervals span decision boundaries | The comparison is imprecise. | None. | A, then D if worthwhile |
| Missing records, failed power, invalid grading or excessive projected cost | The design is infeasible before evaluation. | None. | D |
| Direct outcomes disagree with replay prediction | Development-model transfer is questionable. | No automatic change to another thread's claim. | A; inform T05 |

## Budget

- Max GPU-hours: 2.0 total, including dry run, both arms, retries and aborted work.
- CPU preparation ceiling: 2 CPU-hours.
- Max wall-clock: 24 hours after dependency availability.
- These are ceilings, not measured runtime estimates.
- Stop before launching work projected to exceed the remaining ceiling.
- Preserve job command, return code, elapsed time, logs and actual resource use.

## Pseudocode

```text
Claude loads and validates dependency and baseline artifacts.
Freeze the development/evaluation split.
On development records, estimate finite two-attempt policy outcomes.
Choose the submission-only cutoff and one measured rival.
Compute numerical power, replay sensitivity and runtime certificates.
If any certificate fails, emit INFEASIBLE and stop without generation.
Pass synthetic fixtures and the charged development dry run.
Freeze code, settings, seed manifest and predictions.
Execute both arms directly on all frozen evaluation problems.
Retain failed work and complete traces.
Audit accuracy disagreements offline.
Report paired accuracy, costs, utility and simultaneous intervals.
Return pilot findings without automatic ledger changes.
```

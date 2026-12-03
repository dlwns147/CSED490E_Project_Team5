~~~prereg
# Preregistration — Matched Euler pilot admission

status: deferred
runnable: false
tier: pilot
focus_claims: [C-0048, C-0085, C-0088]
launch_authorized: false
queue_action: none

## Objective
Prepare a bounded admission analysis and frozen pilot contract for MATCH-3. Launch readiness remains unresolved. No scientific claim is promoted or refuted.

## Proposed design
Conditional on corrected admission, compare newly generated fresh attempts (F), first-answer hints (H), and random-number hints (P) on 170 Euler problems using stored first attempts from seeds {5, 1, 2, 3}. Interpretation is limited to that stored first-attempt distribution.

Use reset sessions, matched checkpoint and sampling settings, randomized branch order, frozen prompt bytes, common readers, and offline evaluation. Gold labels and model judgments must not select answers in the standard no-check setting.

The control design remains unresolved: retain the random-number comparison or explicitly adopt an additional content-free control with revised cost and precision. Resolve gold-dependent placebo rejection before admission.

## Endpoints
Proposed primary contrasts are paired accuracy differences H−F and H−P. Report P−F, submission rates, rescue and preservation contrasts, and submitted-correct, submitted-wrong, and no-parsable-submitted-answer strata.

Report fully charged tokens, accuracy–tokens trade-offs, active-parameter-times-token cost, and secondary utility U = 100 × accuracy − 0.5 × thousands_of_tokens. Charge every purchased stage and consumed failed or retried call.

A single hinted continuation is not complete PHP. Historical comparisons remain descriptive until readers, endpoints, populations, and accounting are comparable.

## Required admission analysis
Compute retained-seed planning quantities at zero GPU cost. Separate conditional-independent variance-transport scenarios from heterogeneous-effect and dependent-repetition scenarios. Include both primary contrasts, multiplicity, and stratum-specific precision.

Justify the target effect using the matched endpoint and complete-policy costs. Historical PHP-minus-ONE accuracy is not the raw hinted-minus-fresh effect. Freeze the planning objective and prospective precision criterion before launch. Any reduced panel requires renewed admission.

## Evaluation prerequisites
Fold reader replay into preparation; do not present it as standalone mechanism discrimination. Validate specifications, gold answers, and disagreements offline. Targeted repeated-wrong-answer screening supports selected-case defect discovery only; population inference requires a representative audit with inclusion probabilities and bounded cost.

Require reader and stopping fixtures, stored ONE reproduction, planted decomposition and termination cases, prompt-byte checks, injected failed-call accounting, undefined outputs for empty strata or missing metadata, and run-bound prerequisite enforcement.

Correct E-0049’s conflicting validity language before downstream scientific use.

## Logging and stopping
Retain full outputs, submission and finish records, truncation, tool calls, execution lineage, token identities, available log probabilities, and failed or retried call usage.

Under a subsequently accepted contract, reconcile the first 60 fresh attempts against server usage. Any accounting discrepancy stops generation. Failed prerequisites block dependent execution despite stale passing artifacts.

## Budget
Admission analysis and reader replay require zero GPU-hours. Reader replay is proposed at at most one CPU-hour excluding labeling; admission-analysis CPU runtime is unspecified.

Fresh generation has a speculative 6–12 aggregate GPU-hour estimate and a proposed 16 aggregate GPU-hour cap, including the initial 60-attempt tranche. Throughput remains unmeasured. These figures do not authorize execution.

## Interpretation
Pilot outputs are descriptive, with no automatic claim promotion or refutation. A nonsignificant pooled contrast does not establish execution-only confounding; rescue and preservation effects may cancel. Estimates within ±MDE do not establish equivalence. Submission decompositions and arm patterns do not uniquely identify mechanisms.

## Next artifact
Produce the bounded admission calculation, freeze readers and controls, and submit one corrected pilot contract for pre-flight. No experiment is queued by this registration.
~~~
~~~prereg
# Preregistration — Euler hint diagnostic admission

status: blocked_not_launch_ready
stage: S1
focus_claims: [C-0048, C-0085, C-0088]
generation_authorized: false
claim_status_changes: none

## Scope
Prepare a bounded precision-and-runtime admission package for matched hinted-versus-fresh second attempts on the existing 170 Project Euler problems. This block records the unresolved design and admission requirements; it does not register an executable experiment.

## Retained design
Use gpt-oss-120b in the standard no-check setting, with gold labels used only offline. Generate fresh first attempts, followed by hinted and fresh second attempts in reset sessions. Match checkpoint, sampling, serving configuration, tools, and token limits; randomize branch order.

Use a common gold-independent answer reader and explicit parsable submission for correctness. Partition first attempts offline into submitted-correct, submitted-wrong, and no parsable submission. For missing submissions, retain the template’s literal `unknown` hint. The pooled contrast measures the complete template intervention.

Retain complete outputs, submission and finish records, truncation, tool failures, execution lineage, token identities, available log probabilities, and all failed-call and retry charges.

## Endpoints and interpretation
Primary-endpoint admission remains unresolved. Evaluate precision for both:
- Population paired accuracy difference between hinted and fresh second attempts.
- Difference in matching the first answer among submitted-wrong first attempts.

Answer matching is a behavioral diagnostic and cannot substitute for the accuracy prediction of C-0088. Report rescue, preservation, submission, and first-answer matching separately. Report accuracy–tokens comparisons, secondary utility U = 100 × accuracy − 0.5 × thousands of tokens, and active parameters × processed tokens. Charge every purchased stage.

A sufficiently precise validated nonzero population accuracy contrast contradicts the pure execution-confounding prediction. Nonsignificance does not establish equivalence. No result automatically promotes a mechanism or revives G-0006.

## Required admission artifacts
1. Known-answer panels where matching changes with unchanged accuracy, and panels where both change, identifying which predictions each endpoint distinguishes.
2. A bounded precision analysis covering both endpoints, problem clustering, dependent repetitions, heterogeneous effects, stratum sizes, and historical-to-fresh transport assumptions.
3. Frozen endpoint choice, repetitions, weights, multiplicity treatment, equivalence rules, and decision criteria before generation.
4. A serving-time estimate for the exact frozen design, including fresh first attempts and missing-answer hinted branches.
5. Specification, reader, and gold-validation preparation; statement and normalization checks alone do not establish mathematical gold correctness.
6. Passing reader fixtures, planted rescue/preservation/cancellation checks, prompt-byte checks, failed-call accounting checks, and refusal to execute after failed prerequisites despite stale passing artifacts.
7. Review of the completed admission package before any generation launch.

Historical estimates remain planning scenarios, not validated prospective effect sizes or precision evidence. Any adoption-mixture revival requires the existing held-out PERT condition; this panel does not replace it.

## Resources and stopping
Admission preparation requires zero generation GPU-hours; CPU and review time remain unestimated. Generation runtime is unknown. The proposed 16-GPU-hour ceiling is not a runtime estimate or launch authorization. Any generation dry run must be included in resource accounting.

Do not launch while endpoint admission, precision, runtime, or prerequisite validation remains unresolved.

## Scientific status
No measurements are produced, no scientific claim is added or changed, and no graveyard entry is revived. The next deliverable is the bounded precision-and-runtime admission package.
~~~
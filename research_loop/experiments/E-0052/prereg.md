# Preregistration — Stored Euler selector ceilings and fallback decomposition

- Type: diagnostic.
- Tier: bounded preparation and descriptive pilot; population confirmation is deferred.
- Target claim: C-0060, the hypothesis that the submitted-status opportunity ceiling exceeds 2.0 utility units with historical CONF-TAIL but remains below 2.0 with the shorter-attempt selector.
- Question: On the same eligible stored Euler pairs, how do confidence ranking, answer fallback, and purchase cost contribute to the two selectors’ submitted-status ceilings?
- Setting: Part A, inference-time answering, standard no check; correctness validation occurs offline only.

This registration merges the stored-row designs and review corrections; no experiment has been run by the synthesizer. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Contradicting or distinguishing outcome |
|---|---|---|
| C-0060, operational selector limitation | A_CONF > 2.0 U and A_SHORT < 2.0 U. | A_CONF < 2.0 U or A_SHORT > 2.0 U contradicts a component; uncertainty crossing thresholds is inconclusive. |
| Purchase cost prevents submitted-cell value | Direct submitted-cell mean purchase payoff is nonpositive for both selectors. Under within-cell exchangeability, r_z <= 1/2 + c_z/(100 delta_z). | A positive direct submitted-cell payoff contradicts the corresponding nonpositive prediction. |
| Answer fallback explains the linear advantage | The Q contribution is zero, and the non-Q contribution accounts for the cell-payoff difference. | A nonzero Q contribution contradicts complete fallback attribution. |

These explanations need not be mutually exclusive: an operational selector advantage can be driven by fallback rather than confidence ranking. [INFER]

## Design

- Manipulated variable: the frozen terminal selector applied to the same purchased pair.
- Controlled variables: initial attempts, parsing and answer equivalence, pair weights, submitted-status partition, correctness treatment, and charged costs.
- Strongest simple baseline: ONE, retaining the first attempt, for the registered ceiling; also report always-buy SHORT, historical CONF-TAIL, and the stored execution-provenance selector PROV2. Include Progressive-Hint Prompting (PHP) and the stored agreement-based ASC-2 baseline only on genuinely matched records with frozen historical implementations.
- Model/data: stored gpt-oss-120b Euler initial snapshots identified as `tirdis2_{euler,eulert}_medium_s14_15.jsonl` and `tirdis2_{euler,eulert}_medium_s16_17.jsonl`.
- Seeds: inference seeds 14, 15, 16, and 17, forming two seed blocks on the same historically reported 170 problems. No new inference seeds are authorized.
- Execution responsibility: Claude implements and executes; Codex reviews retained artifacts. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Preparation, eligibility, and artifacts

Claude will implement the diagnostic at the proposed project-relative path `host/collab/data/t02_selector_ceiling.py` and retain outputs under `results/t02_selector_ceiling/`, using a provenance-preserving `python -m rloop job` invocation. These are prospective paths, not claims that files already exist. [INFER]

Before correctness analysis, retain:
1. `manifest.json`: resolved paths and hashes, set-qualified problem identifiers, seed pairs, dependency/code hashes, initial-session lineage, parser/equivalence rules, and deterministic ordering.
2. `inventory.json`: duplicates, exclusions and reasons, required confidence availability, generated lengths, cost completeness, submitted status, finish reasons, truncation and failures.
3. `selector_contract.json`: exact historical CONF-TAIL behavior, including ties and missing-confidence fallback, alongside SHORT’s length-only rule.
4. `sanity.json`: fixture inputs, exact targets and pass/fail outcomes. [INFER]

The eligible comparison requires both prescribed seed blocks, recoverable initial lineage, generated lengths, and confidence wherever historical CONF-TAIL requires a comparison. Exclude a problem from the complete-panel primary comparison if a required block is unavailable; report all exclusions without selecting on correctness. Full costs are additionally required for absolute utility endpoints. Report historical baseline reproduction separately, including its missing-confidence behavior, so restricted eligibility is not confused with reproduction of the original full panel. [INFER]

SHORT selects the attempt with fewer generated tokens and retains the first on ties; it has no answer-availability override. Historical CONF-TAIL uses the frozen historical confidence definition and fallback. Both orientations mean treating each stored attempt in turn as attempt 1. Average orientations and seed blocks within each problem, then weight problems equally. The estimand is therefore an orientation-averaged opportunity on the declared eligible panel. [OBS:candidates/A.md] [OBS:reviews/R1.md] [INFER]

Use only initial snapshots for the no-check counterfactual. Charge every cost incurred by that trajectory, including failed work; report later referee, judge and checking expenditure separately. Do not infer full charged costs from generated length alone. [OBS:candidates/A.md]

### Evaluation validation

Audit every eligible selector-disagreement pair across both submitted-status cells. In addition, audit up to four shared-decision pairs from each nonempty submitted-status-by-seed-block stratum, selected by lexicographic set-qualified problem identifier. This includes shared-decision no-answer rows rather than limiting review to submitted disagreements. Audit each physical pair once while preserving both orientation classifications. [OBS:check_feedback.md] [INFER]

Claude validates the problem specification, gold answer, retained final text and parsing, blinded to selector identity. Record attempt identifiers, original grade, validated grade or unresolved status, evidence and correction rationale in `evaluation_audit.jsonl`; propagate each correction wherever the attempt recurs. Reuse corrections from E-0049, the earlier Euler identification/precision preparation, only for matching attempt identities. Its broader process-failure partition does not replace the present submitted-status partition. [OBS:candidates/A.md] [INFER]

If the time cap prevents complete audit coverage, preserve the unfinished list and treat those labels as unresolved. Report recorded-label estimates, partially corrected estimates, and conservative bounds over unresolved labels separately. A clean sample does not certify every unaudited label. [INFER]

### Known-answer / sanity test

Run all fixtures through the production loader, selectors, accounting and aggregation before target correctness analysis. [INFER]

1. Missing first answer with a parsable second answer exercises CONF-TAIL fallback without changing SHORT.
2. Different parsable answers exercise confidence ordering and its frozen tie behavior.
3. Identical selector decisions yield exactly zero linear selector contrast and zero ceiling difference.
4. An algebra-only fixture has two different parsable answers: the correct attempt is longer and has higher tail confidence; both attempts have zero synthetic charged cost. Average both orientations, all in the submitted cell. CONF-TAIL has mean payoff +50 U and SHORT -50 U. The Q/non-Q decomposition must sum to the **cell-payoff contrast of 100 U**; the ceilings are 50 U and 0 U, giving a **ceiling difference of 50 U**. These are exact synthetic targets, not empirical measurements.
5. Hide and restore fixture correctness labels: conservative bounds contain the exact target while hidden and collapse when restored.
6. Empty finite-panel cells contribute zero empirically; each selector satisfies max(0,E[D_S]) <= A_S <= E[max(D_S,0)]. An empty observed cell must not be interpreted as zero population mass. [INFER]

## Metrics

- Primary: m_S,z = E[1{Z=z} D_S], A_S = sum_z max(m_S,z,0), and A_CONF - A_SHORT, with D_S = 100 S(Y2-Y1) - 0.5 K2 and K2 in thousands of fully charged tokens.
- Mechanism: Q and non-Q contributions to each linear cell-payoff contrast, where Q means two parsable different answers.
- Label-free screening: disagreement mass by cell, confidence coverage, failures, and second-attempt token distribution.
- Secondary: accuracy, mean charged tokens, U, paired accuracy differences and Pareto comparison for matched achieved arms; per-selector hindsight ceiling E[max(D_S,0)] and perfect terminal selection are labeled oracle diagnostics.
- Traces: finish reasons and truncation for no-answer rows; tail confidence, token accounting, tool calls and execution provenance for every correctness-discordant submitted-cell pair. Missing trace fields remain missing, not negative evidence. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

### Inference and detectable effects

Use 2,000 problem-clustered bootstrap replicates with a frozen analysis seed of 21; resample complete problems with all orientations and seed blocks together. Recompute the positive parts inside each replicate for descriptive ceiling distributions. [OBS:candidates/B.md] [INFER]

Retain Bonferroni propagation as a candidate interval procedure: construct simultaneous intervals for the four linear selector-by-cell means, then map their lower and upper endpoints through sum_z max(m_S,z,0). Do not assume direct percentile intervals of the clipped ceiling are calibrated near zero or in sparse cells. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

Before any subsequent confirmatory run, report MDE approximately 2.80 s_D/sqrt(n) for each specified linear problem-level contrast. Here n is the actual number of eligible independent problem clusters, not the number of orientations or seeds. Label-free simulations may screen possible precision, but cannot provide an outcome-identified variance or refute the joint threshold claim. [INFER]

No numerical MDE or plausible joint-threshold margin is established in this synthesis. Confirmation requires a separately frozen calibration of simultaneous ceiling bounds, including sparse and empty cells, label uncertainty, and margins on both sides of 2.0 U. If detectable margins exceed plausible margins, do not run confirmation. C-0079’s rare-cell calibration is motivation for this requirement, not evidence that the present gate has passed. [OBS:knowledge/claims.jsonl] [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing essential lineage, confidence or costs; failed fixtures | Affected endpoint is infeasible. A cost-cancelling contrast may remain descriptive if otherwise valid. | None. | S1 with an exact blocker report. |
| Valid finite-panel diagnostic, including a large or small observed ceiling | Descriptive evidence for subsequent observation/gap review. | None in this pilot. | S2. |
| Wide bounds or unestablished joint precision | Imprecise or confirmation not yet feasible; not falsified. | None. | S1 redesign or S2 review of the limitation. |
| Later calibrated lower CONF bound >2 and upper SHORT bound <2 | Supports the registered joint prediction on the declared eligible population. | Only after separate confirmation and audit. | S2 before method design. |
| Later calibrated upper CONF bound <2 | Meets C-0060’s registered falsifier. | Only after separate confirmation and audit. | S2. |
| Later calibrated lower SHORT bound >2 | Contradicts C-0060’s shorter-selector component. | Only after separate confirmation and audit. | S2. |

A fallback-driven linear advantage does not establish confidence discrimination, even if a later operational ceiling claim is supported. [INFER]

## Budget

- Max GPU-hours: 0.
- Max compute: four CPU-hours.
- Max active implementation/validation time: four person-hours.
- Max wall-clock for the bounded preparation attempt: one working day.
- These are planning caps, not measured runtime estimates. At the cap, retain partial artifacts and blockers; do not substitute fresh generation or silently narrow audit coverage. [OBS:candidates/A.md] [INFER]

## Pseudocode

```text
Freeze implementation contracts, manifest rules and artifact paths.
Locate and hash the prescribed initial-attempt records.
Run label-free inventory; freeze the common eligible panel.
Run exact known-answer fixtures; stop affected endpoints on failure.
Freeze audit queue; validate offline and retain unresolved labels.
Aggregate both orientations and seed blocks within each problem.
Compute cell payoffs, linear decomposition, ceilings and matched arm metrics.
Report recorded, corrected and unresolved-label-bound results separately.
Bootstrap whole problems for descriptive uncertainty.
Document precision requirements for any separate confirmation.
Retain job command, return code, elapsed time, logs and artifact hashes.
Leave all scientific claim statuses unchanged.
```

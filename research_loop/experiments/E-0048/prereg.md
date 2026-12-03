# Preregistration — Project Euler binary failure-partition diagnostic

- Type: diagnostic.
- Part and setting: Part A, inference-time answering; standard no check.
- Target claims: C-0059 (failure-kind opportunity), C-0057 (restricted acquisition ceilings), with C-0048 (evaluation/accounting distortion) as a validity limitation.
- Question: Does the registered observable failure partition expose sufficient second-attempt opportunity to justify a subsequent powered method experiment?
- Execution owner: Claude; Codex reviews implementation and retained artifacts without performing extraction, labelling or measurements.
- Registration scope: One bounded stored-row diagnostic, including power preparation. It does not authorize new model generation or a confirmatory method PoC.

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome if true | Contradictory outcome |
|---|---|---|
| C-0059, failure-kind opportunity | The failure-partition ceiling exceeds 2.0 utility units, and the rescue-rate advantage is at least 0.10. | A valid powered ceiling upper bound below 2.0, or a rescue interval wholly inside [-0.05, 0.05], meets the existing falsifier. |
| C-0047, late information, restricted to this partition | Hindsight opportunity exceeds 2.0 while the failure-partition ceiling is below 2.0. | A failure-partition lower bound above 2.0 contradicts this restricted prediction, not every late-information explanation. |
| C-0048, distortion | Corrected labels or full costs materially change recorded opportunity. | This bounded audit alone cannot refute population-wide distortion. |

The diagnostic may return imprecise or validation-limited results without changing these claims. [INFER]

## Design

- Manipulated variable: None. This is retrospective accounting on frozen attempt pairs.
- Controlled variables: Problem population, seed ordering, selector, binary partition, token convention, baseline matching, bootstrap seed and audit cap.
- Model/data: Stored gpt-oss computation attempts from E-0047, the token-gated shorter-selection evaluation, on the registered 170 Project Euler problems.
- Seeds: 1–6, using cyclic ordered pairs 1→2, 2→3, …, 6→1. Average the six contributions within each problem before population aggregation.
- Strongest simple baseline: ONE, retaining attempt 1, is the estimand comparator. Report matched ASC-2, agreement-based continuation, and PHP, Progressive-Hint Prompting, alongside it without selecting a comparator from observed performance.

### Fixed input resolution and execution

Project root: `~/SJ/POSTECH/nlp`.

Resolve only the Euler entries of `poc/stratledger.py::files()`:
`tirsub3_S0_{set}_medium_s{seed}.jsonl`,
where set is `euler` or `eulert` and seed is 1–6.

Use the registered population from `run_compute.problems` for those two sets. Preserve set-qualified row identifiers and the existing problem-cluster mapping. Missing or duplicate required rows stop the original-panel endpoint; do not substitute seeds.

Before endpoint computation, retain resolved absolute paths, SHA-256 hashes, population identifiers, parser/dependency hashes, execution lineage and the diagnostic script hash. Require identical hashes for the subsequent analysis.

Proposed implementation path: `poc/euler_failure_diagnostic.py`. Claude must implement and submit this script for review; this synthesis does not assert that it exists.

Run through `python -m rloop job` or an equivalent approved wrapper retaining command, timestamp, return code, elapsed seconds and logs in `jobs.jsonl`. Preserve manifests, audit evidence and output under the assigned experiment’s results directory. No other session’s files may be edited.

### Binary partition and selector

Process failure means at least one documented timeout, generation truncation, code error, or absent parsable final answer. Otherwise the attempt is a normal submission. Failure takes precedence when an answer was also submitted.

Unknown required metadata remains unknown. Absence of a failure flag is not evidence of normal completion unless the logging schema establishes that interpretation. Missing required provenance or costs makes the original-panel endpoint infeasible.

Select attempt 2 only when its generated-token count is strictly smaller. Fully charged costs are a separate quantity and include every incurred stage, including failed work. Retain finish reasons, truncation, error records, execution provenance and logprob availability; do not reconstruct missing confidence.

### Bounded evaluation audit

Sample at most 40 ordered pairs: 10 from each cross-stratum of first-attempt failure status and recorded correctness discordance. Sample uniformly without replacement using PCG64 seed 20261213; sort pair keys before sampling. If a stratum contains fewer than 10 pairs, audit all of them and do not redistribute unused places.

Claude audits both answers, the gold answer and specification, blinded to selector decisions and estimated payoff. Retain stratum sizes, inclusion probabilities and unresolved judgments. Apply verified corrections consistently wherever an audited attempt reappears.

Report the sample’s discordant-versus-concordant defect contrast descriptively. Do not extrapolate a clean sample into population validity.

For scientific threshold conclusions, treat unaudited or unresolved correctness labels as uncertain and report conservative endpoint bounds. For linear payoff contributions, bound each unresolved pair over its possible binary correctness values; conservative pairwise bounds may be wider than bounds enforcing shared-attempt consistency. Recompute hindsight opportunity after corrections. If uncertainty can change the threshold classification, report validation-limited opportunity and leave claim status unchanged. [INFER]

## Metrics

### Primary

For each problem, average the six pair contributions:

D = 100 S (Y2 − Y1) − 0.5 K2,
m_z = E[1{Z=z}D],
A = max(m_failure,0) + max(m_normal,0).

Report recorded-label and corrected/uncertainty-bounded versions separately.

### Secondary

- H = E[max(D,0)], descriptive hindsight opportunity.
- R = P(Y2=1 | Y1=0, failure) − P(Y2=1 | Y1=0, normal).
- Leave-pair-out correctness frequency from the other four seeds, reported beside each rescue group using the same group weights; this is descriptive, not causal adjustment.
- Every eligible baseline’s accuracy, mean fully charged tokens and utility.
- Paired accuracy and token differences, with a descriptive Pareto comparison.
- PHP comparisons use its registered seed-5 base and stored `php_eul_s73` records. Unavailable matched baselines are explicitly unavailable.
- No learned gate, submitted-status ceiling or cross-fitting endpoint is included.

### Inference

Use 2,000 problem-clustered bootstrap replicates, PCG64 seed 20261213, retaining all rotations of each sampled problem.

Construct simultaneous component intervals for m_failure, m_normal and R using Bonferroni two-sided percentile intervals: each tail probability is 0.05/6. Propagate the two linear-cell intervals to:

[ max(L_failure,0)+max(L_normal,0),
  max(U_failure,0)+max(U_normal,0) ].

If a rescue denominator is zero in the observed panel or any bootstrap replicate, report R as unresolved rather than dropping replicates.

These intervals remain conditional on calibration and evaluation validity. No direct percentile interval of the positive-part ceiling is used. [INFER]

### Known-answer checks and bounded calibration

Before real-data endpoint interpretation:

1. Enumerate binary correctness pairs to check payoff algebra, tie retention and acquisition-cost charging.
2. Verify max(0,E[D]) ≤ A ≤ H to numerical tolerance 10^-9.
3. Reproduce the historical ONE row using its original convention: 51.5% accuracy and 10.50 thousand tokens at the published rounding precision. Show subsequent label/cost corrections separately.
4. Run 500 synthetic panels per ceiling configuration, each with 170 independent problem clusters and six identical within-cluster contributions. Draw Z with failure probability q, and D = μ_Z + ε, where ε is equally likely to be −1 or +1:
   - q=0.5, μ_failure=0, μ_normal=0;
   - q=0.5, μ_failure=6, μ_normal=−6;
   - q=0.5, μ_failure=−6, μ_normal=−6;
   - q=0.05, μ_failure=60, μ_normal=−6.
   Their planted ceilings are respectively 0, 3, 0 and 3 utility units.
5. Require simultaneous component coverage and propagated-ceiling coverage of at least 90% in each configuration. Report detection frequency for a lower bound above 2.0 in the planted-3 configurations.
6. Calibrate the rescue interval on 500 panels per configuration: 170 independent clusters, six identical pairs per cluster, Y1=0, failure probability q∈{0.5,0.05}, and Y2 Bernoulli with normal probability 0.5 and failure probability 0.5+r, for r∈{0,0.20}. Require at least 90% coverage in every configuration; unresolved intervals count as non-detections.

Synthetic configurations are instrument checks, not models asserted to describe Euler. Use distinct deterministic random streams indexed by configuration and replicate. Failed calibration stops threshold interpretation; do not retune the procedure within this registration. [INFER]

### Power preparation and stopping rule

A numerical minimum detectable effect is not supplied by the candidate evidence and must not be invented.

Claude reports the paired problem-level standard deviation and bootstrap standard error for each linear contribution, with approximate minimum detectable effect:

MDE = 2.80 s_D / sqrt(n), equivalently 2.80 SE_boot.

Do not divide a bootstrap standard error by sqrt(n) again. Report rescue-contrast precision separately. Do not treat either calculation as the MDE of the nonlinear ceiling or of a learned gate.

This registration authorizes the bounded preparatory diagnostic needed to obtain those quantities. It authorizes no subsequent confirmatory PoC. Any subsequent proposal must use the measured variability to compute power for its own endpoint and distance from the 2.0-unit threshold; underpowered proposals must be redesigned before execution. C-0061, learned submitted-status-gate imprecision, is not tested here. [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Missing required records, lineage or costs; failed reproduction or calibration | The diagnostic is infeasible as specified. | None. | S1 instrument repair. |
| Recorded opportunity exceeds 2.0 but audit uncertainty can change classification | Opportunity remains validation-limited. | None. | S1 targeted validation design. |
| Intervals cross the registered thresholds | The diagnostic is imprecise. | None. | S1 endpoint-specific redesign. |
| Validated intervals satisfy both failure-kind predictions | Candidate evidence for the registered partition, not a deployed method. | No automatic change; require audit and a documented endpoint-specific power assessment. | S2 observation/gap review, then S3 if justified. |
| Validated intervals meet a registered falsifier | Candidate evidence against the scoped failure-kind prediction. | No automatic change; require audit and power assessment. | S2 review of the scoped result. |

## Budget

- Max GPU-hours: 0.
- Max analysis CPU time: 4 CPU-hours.
- Max audit effort: 4 person-hours.
- Max elapsed wall-clock: 8 hours.
- At a cap, preserve completed artifacts and report incomplete/infeasible work. Do not expand the audit, generate attempts or silently reduce calibration repetitions.
- These are execution caps, not measured runtime forecasts.

## Pseudocode

```text
resolve fixed Euler inputs and freeze hashes
validate required rows, trace semantics, lineage and complete costs
run algebra checks, historical reproduction and fixed calibration
stop if any required instrument check fails
select the bounded stratified audit sample
Claude audits selected pairs and retains evidence
construct recorded, corrected and uncertainty-bounded contributions
average rotations within problem
compute registered bootstrap summaries and power-preparation quantities
report accuracy–token baseline comparisons and diagnostic limitations
retain logs and artifacts; make no automatic empirical claim promotion
```

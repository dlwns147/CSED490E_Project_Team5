I merged the two proposals and their reviews into one bounded, stored-row diagnostic of whether observable failures identify worthwhile second attempts on Project Euler. The revision removes the learned-gate endpoint from the immediate registration, fixes the audit and inference procedures, and retains the confidence-selector comparison as a deferred experiment. No new measurements or empirical claim-status changes are justified by this synthesis. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 1. Convergent

Both candidates prioritize **Part A: inference-time answering in the standard no-check setting**. Correctness labels may be used offline to evaluate the diagnostic, but neither the purchase decision nor answer selection may inspect them. [OBS:candidates/A.md] [OBS:candidates/B.md]

The motivating record is **E-0047, the evaluation of a token-based acquisition gate with shorter-attempt selection**. On Project Euler’s 170 problems, using rotations of stored seeds 1–6, the previous synthesis reports ONE, retaining the first attempt, at 51.5% accuracy and 10.50 thousand tokens, versus hindsight purchasing at 55.5% and 10.92 thousand tokens. These are recorded-label, recorded-token results awaiting validation and full-cost reconciliation; hindsight purchasing is an opportunity bound, not a deployable method. [OBS:prev/synthesis.md]

The shared diagnostic concerns:

- **C-0059, failure-kind opportunity:** process failures have a rescue-rate advantage of at least 10 percentage points, and their observable partition identifies more than 2.0 utility units of acquisition value.
- **C-0047, late information:** useful opportunity exists, but the tested pre-purchase partition cannot identify enough of it.
- **C-0057, restricted acquisition ceilings:** the open accounting question of how much opportunity a fixed partition exposes.
- **C-0048, evaluation and accounting distortion:** grading defects or omitted costs inflate apparent opportunity. [OBS:knowledge/claims.jsonl]

These explanations can coexist. A rescue-rate difference does not itself establish useful acquisition value, and a low ceiling for one partition does not exclude richer first-attempt features. [INFER]

Let \(Y_1,Y_2\) be specification-valid correctness, \(K_2\) the fully charged second-attempt cost in thousands of tokens, and \(S=1\) when attempt 2 has fewer generated tokens; ties retain attempt 1. Then

\[
D=100S(Y_2-Y_1)-0.5K_2,\qquad
U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}.
\]

For a frozen observable partition \(Z\),

\[
m_z=E[1\{Z=z\}D],\qquad
A_Z=\sum_z\max(m_z,0),\qquad H=E[\max(D,0)].
\]

The partition ceiling assumes population-optimal cell decisions; it is not demonstrated learned-policy performance. The identity
\[
\max(0,E[D])\le A_Z\le H
\]
is a sanity check. [INFER]

Both candidates require problem-clustered inference, complete cost accounting, execution lineage, and an evaluation audit before mechanism attribution. Seed rotations are repeated evaluations of the same problems, not independent population replications. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## 2. Divergent points retained

| Source | Retained contribution and its limitation |
|---|---|
| A | Report a leave-pair-out difficulty estimate alongside rescue rates, using the other four seeds. This is a descriptive safeguard against difficulty confounding, not a causal adjustment. |
| A | Reproduce the historical ONE row before applying corrections, then show changes caused by corrected labels and accounting separately. |
| A | Audit concordant controls as well as discordant pairs; restricting audits to apparently profitable cells can miss errors that conceal opportunity. |
| B | Use the registered binary failure partition. Keep the submitted-status partition separate rather than substituting one endpoint for another. |
| B | Construct simultaneous intervals for linear cell contributions and propagate their bounds through the positive-part transformation. |
| B | Treat absent metadata as unknown. Do not silently replace missing attempts or reinterpret a complete-record subset as the original population. |
| B | Match PHP, Progressive-Hint Prompting, against its seed-5 base rather than the rotation average. |

These contributions survive the reviews, subject to the limitations stated above. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Direct inspection confirms that the existing `poc/stratledger.py` loader exposes the Euler file pattern and population definition, but its existing visible-failure definition includes provenance and is therefore not the proposed failure partition. Its transformed rows also do not by themselves establish complete token accounting or execution lineage. Reusing the file resolver does not authorize reusing those definitions unchanged. [OBS:~/SJ/POSTECH/nlp/poc/stratledger.py]

## 3. Conflicts and cheapest resolving actions

| Conflict | Cheapest resolving action | Cost |
|---|---|---|
| A uses a three-cell partition; B preserves the registered binary partition. | Run only the registered binary endpoint now. Any later three-cell analysis requires a separately declared estimand. This prevents endpoint substitution without deciding which partition is scientifically better. | No additional GPU time. |
| A assigns a near-zero rescue gap to late information; B allows a large rescue gap with insufficient overall acquisition value. | Jointly report the rescue contrast and partition ceiling. A rare failure group can have high rescue probability yet little population value. | Included in the stored-row diagnostic. |
| A permits confidence-panel regeneration; B first requires an eligible stored panel. | Inspect confidence fields, costs and lineage before drafting a separately powered generation experiment. | Zero GPU-hours for inspection; generation cost remains unverified. |
| One review calls A’s collision test fatal; the other calls it fixable. | Require a null preserving problem-specific wrong-answer distributions and a matched independent-lineage comparator before reconsideration. | A theoretical revision first; measurement cost unknown. |

The first two conflicts concern what the proposed statistics identify; the retained registration does not resolve them by treating reviewer agreement as evidence. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 4. Dropped or deferred

- **Drop the cross-problem wrong-answer collision test.** Independent draws can collide frequently when a problem has a concentrated wrong-answer distribution. Cross-problem permutation changes that distribution and cannot establish dependence. Do not create the proposed persistent-error claim. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]
- **Drop direct percentile bootstrapping of the positive-part ceiling.** Near zero cell means, the nonsmooth transformation requires stronger treatment than one planted interval containing its target. Retain component-interval propagation and repeated calibration. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Drop unsupported prediction restrictions.** Late information does not require a zero rescue gap; distortion need not eliminate every useful margin; equal defect rates are not implied by the other hypotheses. [OBS:reviews/R1.md]
- **Defer C-0061, learned submitted-status-gate imprecision.** Its cross-fitting and relearning bootstrap are a separate endpoint. Failure-partition power cannot update that claim or establish that every Euler method is underpowered. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md]
- **Defer automatic generation and broader family expansion.** Neither has an endpoint-specific computed power gate in these candidates. [OBS:reviews/R1.md]
- **Replace the unbounded audit with a fixed audit cap.** This directly addresses the checker’s scope objection. Unaudited labels retain uncertainty rather than being certified by a clean sample. [OBS:check_feedback.md] [INFER]

No graveyard entry is revived. In particular, fresh resampling differs from extending timed-out sessions, and the parked proof resource ladder is not reintroduced. [OBS:knowledge/graveyard.jsonl] [OBS:knowledge/claims.jsonl]

## 5. Ranked shortlist

1. **Binary failure-partition diagnostic on stored Project Euler attempts.** It targets the population behind the unexplained gate result, requires no confidence panel, and costs zero GPU-hours. The immediate registration is a bounded diagnostic and power preparation, not a method PoC. [INFER]
2. **Deferred confidence-selector comparison.** Test **C-0060, the selector-bottleneck hypothesis**, on eligible matched records using the submitted-status partition. Compare CONF-TAIL, selection by stored tail confidence, with shorter-attempt selection:
   \[
   D_{\rm conf}-D_{\rm short}
   =100(S_{\rm conf}-S_{\rm short})(Y_2-Y_1).
   \]
   Acquisition cost cancels only in this paired contrast, not in either absolute ceiling. [OBS:candidates/B.md] [INFER]

The second experiment retains A’s execution-state control for **C-0051, the hypothesis that confidence identifies stronger execution states rather than better attempts**. Eligible lineage alone is insufficient: within-state contrasts are needed, or that explanation remains unresolved. Identical selector decisions must yield zero contrast; a perfect selector need not reproduce a hindsight ceiling defined for a different selector. [OBS:reviews/R1.md] [INFER]

**Why the top proposal beats the others.** Both stored-row proposals nominally cost zero GPU-hours, making a numerical information-per-GPU-hour ratio unhelpful. The first has fewer input dependencies and directly tests the registered failure partition. [INFER]

**Part B coverage limitation.** The supplied charter also requires an active reinforcement-learning line, but neither candidate supplies a Part B diagnostic. Faithful synthesis cannot invent one or claim that requirement is satisfied. Part B therefore remains an explicit uncovered work item for the next independent proposal round, with no changes to the other session’s training files. [OBS:CHARTER.md] [OBS:candidates/A.md] [OBS:candidates/B.md]

## 6. Knowledge updates

No empirical status changes are proposed. These updates record scope and deferral only. No new claim, citation, or graveyard entry is warranted. [INFER]

```claims-jsonl
{"op":"update","id":"C-0059","status":"hypothesized","notes":"Iteration 13 retains the registered binary observable process-failure partition, with failure taking precedence over answer submission. The immediate stored-row diagnostic measures partition opportunity and rescue rates with bounded evaluation auditing; no new empirical evidence or support is claimed."}
{"op":"update","id":"C-0057","status":"open","notes":"Iteration 13 restricts the immediate diagnostic to the Project Euler binary failure-partition ceiling and descriptive hindsight accounting. The submitted-status partition, learned-policy value and other problem families are deferred to avoid expanding the registration."}
{"op":"update","id":"C-0061","status":"hypothesized","notes":"Iteration 13 defers the learned submitted-status-gate endpoint and its relearning bootstrap. Power estimates for the failure partition cannot support or refute the learned-gate imprecision hypothesis."}
```

~~~prereg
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
~~~

~~~brief
**What changed.** Both models’ proposals are reduced to one bounded diagnostic of whether observable failures identify worthwhile second attempts; no new result has been established.

**Question.** On the Project Euler problem set’s 170 problems, do process failures reveal when another attempt is worth buying without an answer-time checker? Utility units mean U = 100 × accuracy − 0.5 × thousands of tokens, with every stage charged.

**Result.** The proposed diagnostic uses stored seeds 1–6, a fixed failure-versus-normal-submission grouping, and an audit capped at 40 answer pairs. It measures acquisition opportunity and rescue rates. Learned-gate power and confidence-selection experiments are deferred.

**Why we think so.** Both models favor this diagnostic, but that agreement is not evidence. The proposal rests on mathematical accounting and review. Historical hindsight gains still depend on recorded grades and tokens.

**What would prove it wrong.** A validated, sufficiently precise upper bound below 2.0 utility units would rule out useful acquisition through this grouping. Missing records would instead make the test infeasible.

**Disagreements.** The models differ on grouping detail and confidence-panel regeneration. Neither supplied the required reinforcement-learning diagnostic.

**Next.** Claude implements and runs the registered preparation: zero GPU-hours, capped at four CPU-hours and four person-hours of auditing. We do not know the numerical detectable effect yet; computing it from eligible stored records is the cheapest next check.
~~~
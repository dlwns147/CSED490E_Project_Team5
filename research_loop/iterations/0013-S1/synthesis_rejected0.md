The candidates converge on a stored-row diagnostic of whether observable failures identify worthwhile second attempts on Project Euler. Both reviews prefer B’s separation of endpoints and treatment of ceiling uncertainty, while retaining A’s difficulty and execution-state controls. No new measurements establish any hypothesis, and the merged preregistration remains conditional because input eligibility, audit allocation, calibration settings, and numerical power are unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Target and scope

Both candidates prioritize the standard **no-check setting**: acquisition and answer selection use only the problem, attempts, and their traces; correctness is available only for offline evaluation. The proposed panel is the 170 Euler problems and stored seeds 1–6 used in **E-0047 (evaluation of token-gated acquisition with shorter-attempt selection)**, with ordered pairs 1→2, 2→3, …, 6→1 and averaging within problem. Rotations are repeated evaluations of the same problems, not independent population replications. [OBS:candidates/A.md] [OBS:candidates/B.md]

The prior synthesis reports ONE, which retains the first attempt, at 51.5% accuracy and 10.50 thousand tokens, versus a hindsight acquisition rule at 55.5% and 10.92 thousand tokens on that panel. These are historical recorded-label and recorded-token figures, pending specification validation and full-cost reconciliation; the hindsight rule is an opportunity bound, not deployable performance. [OBS:prev/synthesis.md]

The diagnostic addresses:

- **C-0059 (failure-kind acquisition opportunity):** process failures have greater rescue probability and identify useful acquisition cells.
- **C-0047 (late information):** useful selection information may arrive too late to guide acquisition.
- **C-0057 (restricted acquisition ceilings):** the open question of hindsight, partition, and learned-gate value.
- **C-0048 (evaluation and accounting distortion):** grading defects or omitted costs inflate apparent opportunity.
- **C-0061 (learned-gate imprecision):** the submitted-status learned endpoint may not resolve a 2.0-utility-unit effect. [OBS:knowledge/claims.jsonl]

These explanations can coexist; the experiment does not choose one universal mechanism. [INFER]

### Shared mathematical model

Let \(Y_1,Y_2\) be specification-valid correctness, \(K_2\) the fully charged second-attempt cost in thousands of tokens, and \(S=1\) when the frozen selector returns attempt 2. Utility is \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\). The acquisition payoff relative to retaining attempt 1 is

\[
D_S=100S(Y_2-Y_1)-0.5K_2.
\]

For a frozen observable partition \(Z\),

\[
H_S=E[(D_S)_+],\qquad
A_Z(S)=\sum_z\max\{E[1\{Z=z\}D_S],0\},
\]

and

\[
\max(0,E[D_S])\le A_Z(S)\le H_S.
\]

The partition ceiling assumes population-optimal cell decisions. It is distinct from \(V_{\mathrm{CF}}\), the held-out value obtained by learning cell signs on training problems and applying them to other problems. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

### Shared validity requirements

Both candidates require trace eligibility, token reconciliation, offline rescue rates, known-answer checks, and problem-clustered inference before interpreting acquisition value. Claude performs extraction, labelling, simulation, and execution; this synthesis performs none of those measurements. [OBS:candidates/A.md] [OBS:candidates/B.md]

Accuracy and fully charged mean tokens, paired accuracy differences, and the accuracy–token Pareto comparison must appear alongside measured baselines. Utility remains a required secondary summary. [OBS:process/directives.md]

## 2. Divergent points retained after review

| Source | Retained contribution and reason |
|---|---|
| A | Report leave-pair-out estimated problem difficulty beside rescue rates. A rescue-rate difference can reflect different problem difficulty rather than failure type; this control is descriptive, not a causal adjustment or an independence test. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A | Reproduce the historical E-0047 ONE result using its original accounting before reporting corrected results. Matching a rounded published value alone is insufficient for exact reproduction. [OBS:candidates/A.md] [INFER] |
| A | Reconcile second-attempt cost stage by stage and retain concordant audit controls. Corrections can reveal hidden opportunity as well as remove apparent opportunity. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A | Preserve matched-execution-state comparisons for **C-0051 (execution-state confounding)** in the deferred confidence diagnostic. Eligible lineage alone does not establish comparable execution states. [OBS:reviews/R1.md] |
| B | Keep the binary failure partition separate from the binary submitted-status partition. They answer different registered questions. [OBS:candidates/B.md] |
| B | Treat missing metadata as unknown. An eligible complete-record subset is a selected population and cannot silently replace the original panel. [OBS:candidates/B.md] |
| B | Construct simultaneous intervals for linear cell contributions, then propagate them through the positive-part sum. Validity remains conditional on calibrated component coverage. [OBS:candidates/B.md] |
| B | Relearn cell signs within every problem-clustered bootstrap replicate. Both reviews report that the existing gate code instead bootstraps previously computed held-out differences. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B | Preserve the matched seed-5 PHP comparison and prohibit attaching confidence from other seed panels to seeds 1–6. Code references establish intended inputs, not record completeness. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

## 3. Conflicts

The review-supported design choices below do not establish which empirical explanation is true. [INFER]

| Conflict | Positions | Cheapest resolving action and cost |
|---|---|---|
| Which partition answers the registered claim? | A proposes three cells with a size-dependent merge; B preserves two separate binary partitions. | Compare each endpoint with the ledger definitions before execution. The reviews identify the binary failure partition as the C-0059 endpoint and submitted status as the C-0061 endpoint. No measurement or GPU time is required; the finer partition remains outside those tests. [OBS:reviews/R1.md] |
| Does late information imply similar rescue rates? | A predicts a rescue difference near zero under C-0047; B permits failure heterogeneity alongside low acquisition value. | Measure the registered rescue contrast and partition ceiling jointly. Their empirical relationship remains unknown; the stored-row diagnostic costs 0 GPU-hours if eligible. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| How should ceiling uncertainty be estimated? | A directly bootstraps the nonlinear ceiling; B propagates simultaneous linear-component intervals. | Claude calibrates coverage near zero cell means, mixed signs, positive ceilings, and rare cells. Both reviews favor B’s construction, but calibration has not been performed. Cost: 0 GPU-hours; CPU time unknown. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| How much auditing is sufficient? | A audits discordant pairs in estimated-positive cells with concordant controls; B requires broader sampling and uncertainty propagation. | Freeze an audit allocation spanning relevant strata and bound the contribution of unaudited records. Cost: Claude’s labelling time plus CPU analysis, neither estimated reliably. [OBS:reviews/R1.md] |
| Can missing confidence trigger generation? | A offers a fresh-generation fallback; B stops the stored-row test when confidence is unavailable. | First inspect confidence-panel eligibility. Any generation requires its own registration and computed power; A’s 4–8 GPU-hour estimate is unverified and does not authorize a run. [OBS:candidates/A.md] [OBS:reviews/R1.md] |

The reviews also differ in severity: R1 labels A’s endpoint substitutions and collision null fatal, whereas R2 lists no fatal flaws but still recommends deferring the collision test and replacing the problematic inference. Both reviews agree on the practical exclusions retained here. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 4. Dropped

- **Cross-problem wrong-answer collision test.** Independent draws can repeatedly produce the same wrong answer when a problem’s wrong-answer distribution is concentrated. Cross-problem permutation does not preserve that distribution. The proposed test therefore cannot support dependence or justify adding C-0062; R1 calls this fatal, and R2 recommends continued deferral. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Three-cell results as evidence for the registered binary claims.** A finer partition may have a larger ceiling. Its results cannot directly update the binary failure hypothesis or submitted-status power hypothesis. [OBS:reviews/R1.md]
- **Near-zero rescue differences or equal defect rates as necessary predictions of late information.** Those restrictions do not follow from C-0047. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Population validation from auditing only estimated-positive cells.** Errors outside those cells can hide acquisition opportunity. [OBS:reviews/R1.md]
- **One planted interval as proof of coverage.** A single interval containing 3.0 utility units does not validate coverage near the positive-part boundary. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **Perfect selection reproducing the shorter-selector hindsight ceiling.** These use different payoffs; the sanity check must hold the selector fixed. [OBS:reviews/R1.md]
- **Power conclusions about every Euler method, or guaranteed repair by adding attempts.** C-0061 concerns one learning procedure and partition. Additional attempts require a new power calculation and do not create new problem clusters. [OBS:reviews/R1.md] [INFER]

No graveyard entry is revived, and no new empirical claim is added. [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Conditional stored-Euler failure-kind diagnostic.** It directly examines the population behind the failed token gate and combines eligibility, accounting, restricted ceilings, rescue rates, and endpoint-specific power without new generation. Estimated GPU cost is zero; execution readiness is not established. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Deferred confidence-selector diagnostic.** On one eligible matched panel, compare the submitted-status ceilings for CONF-TAIL, which selects higher tail confidence, and shorter-attempt selection. Preserve the execution-state control. Estimated GPU cost is zero conditional on stored records. [OBS:candidates/A.md] [OBS:candidates/B.md]

For the deferred comparison,

\[
D_{\mathrm{conf}}-D_{\mathrm{short}}
=100(S_{\mathrm{conf}}-S_{\mathrm{short}})(Y_2-Y_1).
\]

Acquisition cost cancels only in this paired selector contrast, not in either absolute acquisition ceiling. **C-0060 (selector bottleneck)** predicts a confidence-ceiling lower bound above 2.0 utility units and a shorter-selector upper bound below 2.0 on the same submitted-status partition. Missing confidence, costs, or lineage makes that test infeasible rather than falsified. [OBS:knowledge/claims.jsonl] [INFER]

The first proposal ranks higher because it does not depend on a separate confidence panel. A numerical information-gain-per-GPU-hour ratio is uninformative when both conditional GPU costs are zero. MathConstruct replication remains deferred to keep this iteration narrow. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 6. Knowledge updates

Only interpretive notes change. Claim statuses remain unchanged because this iteration supplies no new audited experiment. No reference or graveyard update applies. [OBS:candidates/A.md] [OBS:candidates/B.md]

```claims-jsonl
{"op":"update","id":"C-0057","notes":"Iteration 13 retains separate binary failure and submitted-status partitions on the stored Euler panel. Population partition ceilings remain distinct from held-out learned-cell-sign value. Ceiling intervals should propagate calibrated simultaneous intervals for linear cell contributions, rather than rely on a direct positive-part bootstrap or one planted interval. No new measurement resolves the open question."}
{"op":"update","id":"C-0059","notes":"Iteration 13 retains the binary observable process-failure partition, with failure taking precedence over submission and missing required metadata treated as unknown. The offline rescue contrast requires its own uncertainty assessment and a leave-pair-out difficulty summary. A three-cell ceiling cannot directly test the registered binary prediction, and the wrong-answer collision proposal remains excluded because its cross-problem permutation null does not preserve problem-specific answer distributions."}
{"op":"update","id":"C-0061","notes":"Iteration 13 restricts power assessment to the held-out learned submitted-status gate and requires relearning cell signs inside every problem-clustered bootstrap replicate. The problem-level standard deviation and bootstrap standard error of the mean must be distinguished to avoid dividing by the square root of the problem count twice. Numerical power remains unknown, and this endpoint cannot establish power for other Euler methods or nonlinear ceilings."}
{"op":"update","id":"C-0048","notes":"Iteration 13 requires audit coverage beyond estimated-positive acquisition cells, concordant controls, retained sampling probabilities, full-cost reconciliation, and propagation of uncertainty from unaudited records. Hindsight choices must be recomputed after corrections. A defect-rate difference alone does not establish that correction removes the useful-effect margin."}
```

~~~prereg
# Preregistration — Euler failure-kind acquisition diagnostic

**Status: conditional synthesis draft; not locked or execution-ready.** The candidates and reviews agree on the scientific core but do not supply a resolved input manifest, complete audit allocation, calibrated inference specification, or computed power. These omissions must be completed by Claude before confirmatory execution; this document does not invent their values. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]

- Type: diagnostic / discriminative.
- Target claims: C-0059 (failure-kind acquisition opportunity), C-0057 (restricted acquisition ceilings), C-0047 (late information), C-0048 (evaluation and accounting distortion), and C-0061 (submitted-status learned-gate imprecision).
- Question: On the stored Euler panel, do observable first-attempt process failures identify useful second-attempt acquisition value after label validation and full-cost reconciliation?
- Setting: standard no-check; correctness is used only offline.
- Execution owner: Claude. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Hypotheses under test & predictions

| Hypothesis | Predicted outcome | Contradicting or unresolved outcome |
|---|---|---|
| C-0059: failure-kind opportunity | The offline rescue difference is at least 10 percentage points, and the binary failure-partition ceiling has a lower confidence limit above 2.0 utility units. | Its registered falsifiers are a rescue interval wholly within ±5 percentage points, or a ceiling upper limit below 2.0 utility units. Other outcomes need not decide the claim. |
| C-0047: restricted late-information explanation | Hindsight opportunity exceeds 2.0 utility units while the failure-partition ceiling is below 2.0. | A high failure-partition ceiling contradicts the low-value prediction for that partition, but neither ceiling establishes performance of a learned method or resolves all first-attempt information. |
| C-0048: material distortion | Validated labels and full costs remove the recorded margin above 2.0 utility units, with audit evidence addressing preferential distortion. | A valid correction bound that leaves opportunity above 2.0 contradicts the margin-removal explanation for this endpoint. |
| C-0061: learned-gate imprecision | The submitted-status learned gate has minimum detectable effect above 2.0 utility units. | A computed minimum detectable effect at or below 2.0 contradicts this endpoint-specific prediction. |

These are existing hypotheses, not measured outcomes. [OBS:knowledge/claims.jsonl]

## Design

- **Manipulated variable:** None prospectively; this is a retrospective comparison of frozen first-attempt partitions.
- **Model / data:** The stored Euler panel behind E-0047, the token-gated shorter-attempt evaluation: 170 problems and seeds 1–6.
- **Seeds and pairing:** Ordered cyclic pairs 1→2 through 6→1; retain all rotations within each problem cluster. Do not replace missing seeds with alternative seeds.
- **Controlled variables:** Problem population, pair ordering, parser, selector, accounting convention, and execution lineage.
- **Selector:** Choose attempt 2 only when it has fewer generated tokens; ties retain attempt 1. Generated tokens determine selection, while all charged stages determine utility.
- **Failure partition:** Process failure means timeout, generation truncation, recorded code error, or absent parsable final answer. Failure takes precedence over submission. The other cell is normal submission.
- **Submitted-status partition:** Parsable final answer present versus absent, regardless of other process failures.
- **Missingness:** Unknown required metadata makes the affected original-panel endpoint infeasible. Any complete-record subset is reported separately as a selected population.
- **Baselines:** ONE, ASC-2 (agreement-based continuation), and PHP (Progressive-Hint Prompting), using eligible matched records. Preserve PHP’s registered seed-5 comparison rather than compare it against an unmatched rotation average. PROV2 (provenance-based selection) and CONF-TAIL (tail-confidence selection) are reported only where matching records qualify. No strongest baseline is selected from evaluation outcomes. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### Inputs and execution provenance

The reported reader is `poc/stratledger.py`, called by `poc/gate_nc.py`. The proposed implementation path is `poc/euler_failure_diagnostic.py`; its existence and correctness are not established by this synthesis. Before execution, freeze file paths and hashes, problem and seed identifiers, parser and recipe versions, and lineage metadata. [OBS:candidates/B.md]

Run through `python -m rloop job`, or an allowed wrapper retaining equivalent `jobs.jsonl` fields: timestamp, command, return code, elapsed seconds, and log. Retain audit evidence and outputs under `results/`. [OBS:process/directives.md]

### Evaluation audit

Claude audits blinded discordant pairs and concordant controls across relevant strata, without restricting selection to estimated-positive cells. Retain sampling probabilities, inspect the specification and gold answer, reconcile all token stages, and recompute hindsight choices after correction. Unaudited-label and unresolved-cost uncertainty must propagate into the decision or leave it unresolved. [OBS:reviews/R1.md]

**Outstanding before lock:** Audit sample size, allocation, randomization, weighting, and the procedure for bounding unaudited contributions. The candidates do not provide these choices. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Metrics

For validated correctness Y, fully charged second-attempt cost K₂ in thousands of tokens, and shorter-attempt selector S:

D = 100·S·(Y₂ − Y₁) − 0.5·K₂.

- **Primary diagnostic:** Binary failure-partition ceiling A_failure and offline rescue difference R.
- **Additional registered endpoints:** Hindsight ceiling H, submitted-status ceiling A_submission, and held-out learned submitted-status value V_CF.
- **Rescue contrast:** R is second-attempt correctness after a wrong process-failure first attempt minus second-attempt correctness after a wrong normally submitted first attempt.
- **Difficulty control:** Report leave-pair-out estimated problem success probability beside each rescue rate. This is descriptive and does not establish causality.
- **Reporting:** Accuracy, fully charged mean tokens, paired accuracy differences, Pareto comparisons, and U = 100·accuracy − 0.5·ktok.
- **Trace diagnostics:** Finish reason, truncation, execution provenance, code errors, timeouts, cost reconciliation, and availability of stored logprobs. Missing logprobs are not reconstructed. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Inference and power

For each partition cell, estimate the linear contribution m_z = E[1{Z=z}D] using problem-clustered inference. Construct simultaneous component intervals [L_z,U_z], including both partitions, and propagate them to:

[Σ_z max(L_z,0), Σ_z max(U_z,0)].

The coverage guarantee is conditional on valid simultaneous component coverage. Include the rescue contrast in the declared simultaneous testing plan; its ratio denominators and sparse-cell behavior require calibration. [OBS:candidates/B.md] [OBS:reviews/R1.md]

Use five problem-separated folds for learned cell signs, retaining all copies of a problem together. Relearn signs within every problem-clustered bootstrap replicate. Candidate A proposes 2,000 replicates; the final fold assignment and simultaneous-interval implementation remain to be frozen. [OBS:candidates/A.md] [OBS:reviews/R1.md]

For the learned endpoint, report the problem-level paired standard deviation and:

MDE ≈ 2.80·s_D/√170.

If using the bootstrap standard error of the mean directly, the corresponding approximation is 2.80 times that standard error, without another division by √170. Report relearning uncertainty explicitly. This approximation does not substitute for nonlinear-ceiling power calibration. [OBS:reviews/R1.md] [INFER]

Calibrate coverage and power near zero cell means, mixed positive and negative means, a planted ceiling of 3.0 utility units, and rare failure cells. Testing whether a ceiling exceeds 2.0 requires power for its distance above that threshold. If the detectable effect exceeds the plausible effect, stop before confirmatory execution and redesign. [OBS:candidates/B.md] [OBS:reviews/R1.md]

**Outstanding before lock:** Numerical power, synthetic population specifications, simulation replicate count, coverage acceptance criteria, exact simultaneous construction, rescue-contrast inference, and deterministic fold assignment. The review’s example calibration settings are suggestions, not an agreed validated protocol. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## Known-answer / sanity tests

1. Reproduce the underlying historical E-0047 ONE result under original accounting; the supplied rounded reference is 51.5% accuracy at 10.50 thousand tokens on 170 problems and rotations of seeds 1–6.
2. Never purchasing must reproduce ONE.
3. Equal-correctness pairs must produce only acquisition cost.
4. Generated-token ties must retain attempt 1.
5. Verify max(0,E[D]) ≤ A_Z ≤ H with the same selector and accounting on both sides.
6. Check repeated coverage and detection of the planted 3.0-utility-unit ceiling, including boundary and rare-cell cases. A single successful interval is insufficient. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Valid simultaneous inference establishes both registered C-0059 predictions. | Failure-kind acquisition opportunity exists within the frozen partition and population. | Propose scoped support only after experiment audit. | S2 observation-and-gap review, followed by S3 hypothesis/method development if justified. |
| Failure-ceiling upper bound is below 2.0 utility units, or the rescue interval is wholly within ±5 percentage points. | A registered failure-kind prediction is falsified within scope. | Propose scoped C-0059 refutation after audit. Do not promote global C-0047. | Assess the deferred selector diagnostic’s eligibility. |
| Valid correction removes the useful-effect margin and audit evidence supports preferential distortion. | Evaluation/accounting distortion explains the scoped recorded opportunity. | Propose a scoped C-0048 update after audit. | S2 evaluation-gap reassessment. |
| Learned submitted-status MDE exceeds 2.0 utility units. | The specified learned endpoint is underpowered. | Propose scoped C-0061 support after audit; no conclusion about other endpoints. | S1 redesign. |
| Intervals cross the relevant boundaries. | The executed endpoint is imprecise. | No supported/refuted promotion. | S1 redesign. |
| Required records, accounting, provenance, or controls fail. | The affected endpoint is infeasible as designed. | No mechanism falsification. | Repair feasibility before another execution decision. |

No status update is automatic or based merely on agreement between candidates. [OBS:knowledge/claims.jsonl] [INFER]

## Budget

- **Max GPU-hours:** 0; no generation fallback is included.
- **Max wall-clock:** Not supplied by the candidates and therefore unresolved before lock.
- **Estimate:** A estimates the basic CPU pass at under one hour, unverified; calibration and human audit time are not bounded by that estimate. [OBS:candidates/A.md]

## Pseudocode

```text
Claude freezes the manifest, audit design, folds, inference settings, and budget.
Claude runs the preparatory work through the required provenance wrapper.
Check required fields, pair ordering, lineage, and original baseline reproduction.
Reconcile costs and audit labels using the frozen sampling design.
Calibrate inference and compute endpoint-specific power.
Stop if feasibility, calibration, or power requirements fail.
Compute the two distinct partitions and the fixed-selector payoffs.
Estimate simultaneous cell and rescue intervals; propagate ceiling bounds.
Cross-fit submitted-status cell signs, relearning in each bootstrap replicate.
Report baseline accuracy–token comparisons, utility, traces, and limitations.
Submit outputs and audit evidence before proposing empirical ledger changes.
```
~~~

~~~brief
**What changed.** Both models now prioritize the same Euler diagnostic, with separate failure and submission groupings and a clearer uncertainty plan; no new result has been measured.

**Question.** Can observable process failures identify second attempts worth buying without an answer-time checker?

**Result.** The proposed diagnostic uses 170 Euler problems and six stored seeds. It tests C-0059 (failure-kind acquisition opportunity): a rescue-rate advantage of at least 10 percentage points and a grouping ceiling above 2.0 utility units relative to retaining the first attempt. That ceiling is an opportunity bound, not demonstrated method performance.

**Why we think so.** The proposal is reasoning only, motivated by E-0047 (the audited token-gate evaluation), where the Euler gate retained one attempt. Historical hindsight figures still require label validation and full-cost reconciliation.

**What would prove it wrong.** A valid ceiling upper bound below 2.0 utility units, or a rescue-difference interval wholly within ±5 percentage points, would reject the registered failure-kind prediction.

**Disagreements.** Both models agree on priority. They differ on partition detail, auditing, uncertainty estimation, and whether missing confidence records should trigger generation; no generation fallback is included.

**Next.** Claude must resolve the input manifest, audit allocation, calibration settings, and computed minimum detectable effect before locking the experiment. We do not know yet whether the records and power suffice. The cheapest check uses stored records and no GPU time; CPU and audit time remain unverified.
~~~
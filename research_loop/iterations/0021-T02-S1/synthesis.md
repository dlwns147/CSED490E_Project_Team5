The candidates converge on a stored-pair diagnostic for C-0060, the hypothesis that Euler’s acquisition opportunity is limited by selecting the shorter attempt. The synthesis retains the historical selectors and separates confidence ranking from answer-availability fallback; it rejects a stopping rule that could incorrectly refute the hypothesis. The next step requires no new GPU inference, but record availability, complete token accounting, evaluation validity, and population precision remain unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

**Scope.** This is Part A, inference-time answering, in the standard **no-check setting**: neither acquisition nor answer selection receives correctness labels or checker results. Offline evaluation is used only to assess the stored trajectories. Both candidates favor comparing existing selectors before generating additional attempts. [OBS:candidates/A.md] [OBS:candidates/B.md]

**Target.** C-0060 predicts that the submitted-status partition ceiling exceeds **2.0 utility units over retaining the first attempt** for CONF-TAIL, the historical tail-confidence selector, while remaining below 2.0 for SHORT, the shorter-generated-attempt selector. This is a joint statement about two absolute ceilings, not a requirement that their difference exceed 2.0. [OBS:knowledge/claims.jsonl]

**Data.** Both candidates identify stored Euler seed pairs **14/15 and 16/17**, historically covering the same **170 problems**. Those seed blocks and reversed pair orientations are dependent observations within problems, not additional independent population replications. Actual usable coverage must be established from retained records. [OBS:candidates/A.md] [OBS:candidates/B.md]

**Model.** Let \(Y_1,Y_2\) denote validated correctness, \(S=1\) mean selecting attempt 2 after purchasing it, and \(K_2\) denote the second attempt’s fully charged cost in thousands of tokens. Let \(Z\) distinguish a parsable submitted first answer from no parsable submitted first answer. Define

\[
D_S=100S(Y_2-Y_1)-0.5K_2,\qquad
m_{S,z}=E[\mathbf1\{Z=z\}D_S],\qquad
A_S=\sum_z[m_{S,z}]_+.
\]

Here \([x]_+=\max(x,0)\). The expression \(A_S\) follows by allowing an oracle to purchase independently in each submitted-status cell; it is an opportunity ceiling, not the achieved performance of an implementable gate. [INFER]

**Reporting.** Show accuracy and fully charged mean tokens together, paired accuracy differences, and a Pareto comparison; report \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\) alongside them. Missing costs can invalidate absolute utility ceilings even when a common-cost selector contrast remains computable. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md]

**Precision.** Both candidates recognize sparse-cell risk. C-0079, the recorded rare-failure calibration observation from E-0048, reports that a planted **3.0-unit ceiling** exceeded a **2.0-unit lower-bound threshold** in only **6.8% of 500 synthetic panels**, each with **170 independent problem clusters**, when failure probability was **0.05**; the corresponding detection rate was **96.6%** at failure probability **0.5**. These are calibration results for another partition, not power estimates for the present selector comparison. [OBS:knowledge/claims.jsonl]

## 2. Divergent

### A — Separate confidence ranking from fallback

Historical CONF-TAIL ranks confidence when both answers are parsable and different; otherwise its answer-availability behavior can differ from selecting solely by generated length. Both reviews report that this distinction matches the historical implementation. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Let \(Q\) indicate two parsable, different answers under the frozen historical equivalence function. Then

\[
\begin{aligned}
m_{\mathrm{CONF},z}-m_{\mathrm{SHORT},z}
={}&100E[\mathbf1_zQ(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)]\\
&+100E[\mathbf1_z(1-Q)(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)].
\end{aligned}
\]

The first term measures confidence-ranking contributions; the second measures fallback/non-disagreement contributions. This decomposition is exact for **linear cell-payoff differences**, not for the nonlinear difference \(A_{\mathrm{CONF}}-A_{\mathrm{SHORT}}\). [INFER]

A also preserves initial-attempt snapshots, distinguishes generated length from charged cost, and keeps recorded-label estimates separate from validated estimates and unresolved-label bounds. Later referee, judge, or checking continuations must not enter the counterfactual no-check trajectory. [OBS:candidates/A.md]

### B — Label-free inventory and purchase-cost explanation

Retain the label-free inventory of confidence availability, selector disagreement, submitted status, finish reasons, truncation, tool failures, and second-attempt cost. With common weights and costs,

\[
|A_{\mathrm{CONF}}-A_{\mathrm{SHORT}}|
\le E|D_{\mathrm{CONF}}-D_{\mathrm{SHORT}}|
\le100P(S_{\mathrm{CONF}}\ne S_{\mathrm{SHORT}}).
\]

After correctness validation, the tighter bound includes \(Y_1\ne Y_2\). Neither bound alone refutes a claim that the two ceilings straddle 2.0. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

Retain B’s purchase-cost model as an explicitly conditional alternative. Within the submitted-answer cell, let \(\delta_z\) be the probability of exactly one correct attempt, \(r_z\) the selector’s accuracy on those pairs, and \(c_z=0.5E[K_2\mid Z=z]\). **If correctness is exchangeable within that cell**, then

\[
E[D_S\mid Z=z]=50\delta_z(2r_z-1)-c_z,
\]

so positive purchase value requires

\[
r_z>\tfrac12+\frac{c_z}{100\delta_z}.
\]

Conditioning on the first answer being submitted can break exchangeability, so the direct cell payoff remains the primary measurement. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

B’s historical context survives as **unaudited recorded evidence**, reproduced in the candidates and checked by the reviews: [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

| Historical arm, seed pair 16/17, 170 problems | Accuracy | Mean tokens | Utility |
|---|---:|---:|---:|
| ONE: retain first attempt | 45.6% | 9.30k | 40.94 |
| Always purchase, then CONF-TAIL | 50.6% | 18.61k | 41.29 |
| ORACLE2: perfect selection after purchasing both | 53.5% | 18.61k | 44.23 |

The recorded utility gains over ONE are **0.35** for always-buy CONF-TAIL and **3.29** for ORACLE2. The recorded within-discordant-pair selection rates are **0.70** for CONF-TAIL and **0.56** for fewer tokens on **27 pairs**; CONF-TAIL’s rate is **0.79** on **24 pairs** from seeds 14/15. These pooled rates do not identify submitted-cell rates or establish the gated ceiling. [OBS:candidates/B.md] [OBS:reviews/R2.md]

B’s illustrative substitution \(\delta_z\approx0.16\), \(c_z\approx4.65\) yields a break-even rate near **0.79** under the stated assumptions. Retain this as a sensitivity example, not a measured conditional prediction. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Cheapest resolving action and cost |
|---|---|
| A leaves the operational ceiling unresolved; B predicts nearly equal ceilings, with purchase cost binding. | Calculate both absolute ceilings and direct cell payoffs on validated, fully charged stored pairs. This is the proposed diagnostic: **0 GPU-hours**, within the preparation caps below. The merged result does not choose an empirical winner. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| A identifies a fallback contribution; B’s modified SHORT removes that contribution by construction. | Freeze the historical functions and test missing-answer fixtures before reading outcomes. Report fallback contributions under the actual selectors. This requires CPU-only preparation, included in the same cap. The modified selector is excluded from the target comparison. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| One review favors carrying forward the numerical break-even prediction; the other emphasizes that pooled rates cannot establish it conditionally. | Retain the equation and illustrative substitution, then measure submitted-cell discordance, selection accuracy, cost, and correctness-direction imbalance. This adds no GPU inference and is included in the same analysis. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

## 4. Dropped

| Removed or deferred item | Review reason |
|---|---|
| \(100P(\mathrm{disagree})/2\) and automatic label-free refutation | Fatal mathematical and decision-rule errors: the factor \(1/2\) is unjustified, and threshold straddling does not require a 2.0-unit gap. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Replacing SHORT with shorter-plus-answer-fallback | Changes the target selector and removes a mechanism under investigation. A separate variant would require a separately declared comparison. [OBS:reviews/R1.md] |
| Supporting C-0060 from a positive selector gap and CONF-TAIL alone; refuting it from a low lower bound | Neither establishes the registered joint decision. Support needs both threshold inequalities; refutation of a positive ceiling requires an upper bound. [OBS:reviews/R1.md] |
| Treating pooled selection rates as submitted-cell rates or bounds | The conditioning is unsupported and can break exchangeability. The historical figures and conditional model remain, with their limits explicit. [OBS:reviews/R1.md] |
| The inconsistent “3.2-unit” synthetic fixture | Its stated target differs from its clipped payoff calculation. Replace it with exact fixtures below. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Automatic fresh-seed fallback using unchanged `tir_dispute2.py`, estimated at 3–5 GPU-hours | The unchanged harness includes later stages; regenerating stochastic traces cannot validate confidence to floating-point tolerance; more seeds do not increase independent problem count. Any future generation requires a separate costed, powered design. [OBS:reviews/R1.md] |
| A four-pair-per-stratum cap replacing all disagreement audits | The cap omitted B’s full disagreement coverage and was insufficient for absolute ceilings. Audit all selector-disagreement pairs, plus shared-decision and no-answer samples; unfinished work remains unresolved. [OBS:check_feedback.md] |
| Confidence discrimination on S0 seeds 1–6 | Those records lack the needed tail confidence according to B, so they cannot answer the registered two-selector question. [OBS:candidates/B.md] |

No graveyard proposal is revived, and no external paper is newly cited or verified in this synthesis. [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

**1. Stored Euler selector-ceiling preparation and finite-panel diagnostic.** Combine A’s historical-selector fidelity and exact contribution decomposition with B’s label-free inventory, cost sensitivity, and trace reading. This directly addresses the target at an estimated **0 GPU-hours**, before committing to new generation or population confirmation. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

Retain descriptive side readings for C-0059, the hypothesis that observable process failures are more rescuable than submitted wrong answers, and C-0047, the hypothesis that useful information arrives mainly after acquisition. The present panel and submitted-status partition cannot directly settle either broader claim. Likewise, it does not test C-0061, the separate hypothesis about precision of a learned held-out gate. [OBS:knowledge/claims.jsonl] [OBS:candidates/B.md] [INFER]

For every correctness-discordant pair in the submitted cell, retain tail confidence, generated and charged tokens, tool-call count, and execution provenance. Share relevant findings with the reinforcement-learning thread and the provenance-censoring thread, without treating Euler’s selection rate as a training result or missing logged provenance as proof of unsupported execution. [OBS:candidates/B.md] [INFER]

**Why this proposal beats the alternatives.** It resolves selector fidelity, missingness, and accounting before buying more trajectories. Fresh seeds cannot repair an undefined estimand or missing historical costs, and repeating shorter-only analysis would not answer this thread’s comparison. [OBS:candidates/A.md] [INFER]

**Parking lot.** B’s cheaper second attempt—through a smaller budget or stopping rule—targets the purchase-cost term. It remains a deferred method idea requiring a mathematical prediction and separate design; it is not an experiment proposed at this diagnosis stage. [OBS:candidates/B.md]

## 6. Knowledge updates

C-0060 remains **hypothesized**. No new measurements, claim additions, status promotions, reference entries, or graveyard entries are warranted by this synthesis. The following registration is a bounded preparation/diagnostic contract, not an executed experiment or a completed population confirmation. [OBS:knowledge/claims.jsonl] [INFER]

~~~prereg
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
~~~

~~~brief
**What changed.** The proposed Euler diagnostic now separates confidence ranking from answer fallback and removes a stopping rule that could wrongly reject the hypothesis.

**Question.** C-0060 (the selector-limited acquisition hypothesis) asks whether buying a second attempt offers more than 2.0 utility units over keeping the first with the historical confidence selector, but less than 2.0 with the shorter-attempt selector.

**Result.** Both models favor comparing stored attempts first. The merged design preserves the historical selectors, audits every selector disagreement plus shared-decision samples, and reports accuracy, tokens, and utility. It makes no claim-status changes.

**Why we think so.** The implementation distinction is supported by the candidates’ code review and both reviews. The decomposition is mathematical reasoning. Historical performance figures are unaudited; they do not establish either partition ceiling.

**What would prove it wrong.** After valid evaluation and calibrated inference, an upper confidence-selector ceiling bound below 2.0 utility units would contradict the hypothesis. A lower shorter-selector ceiling bound above 2.0 would also contradict its joint prediction.

**Disagreements.** One model expects purchase cost to erase the selector advantage. The other leaves that question open and identifies answer fallback as a competing explanation.

**Next.** Claude performs bounded stored-record preparation and the diagnostic: zero GPU-hours, capped at four CPU-hours and four person-hours. We do not yet know whether complete costs and sufficient precision are available; the inventory and calibration preparation are the cheapest checks.
~~~
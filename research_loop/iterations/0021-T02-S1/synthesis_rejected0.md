I merged the two candidate designs and their reviews for C-0060, the hypothesis that answer selection limits the value of buying another Euler attempt. The surviving proposal is a bounded, zero-GPU diagnostic that separates confidence ranking from fallback to an available answer. No new measurements establish either explanation, and population-level testing remains conditional on recoverable costs, validated labels, and calibrated precision. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

Both candidates favor comparing existing selectors on the same stored Euler attempts before generating more attempts. The target belongs to Part A, inference-time answering, in the standard no-check setting: correctness labels are used only for offline evaluation. [OBS:candidates/A.md] [OBS:candidates/B.md]

The shared target is **C-0060 (selector-limited acquisition opportunity)**. Its registered prediction is that the submitted-status partition ceiling exceeds 2.0 utility units above keeping the first attempt with CONF-TAIL, while remaining below 2.0 with the shorter-attempt selector. This is a joint statement about two absolute ceilings, not a requirement that their difference exceed 2.0. [OBS:knowledge/claims.jsonl]

For an ordered pair, define:

- \(Y_1,Y_2\): specification-valid correctness indicators.
- \(K_2\): fully charged second-attempt cost, in thousands of tokens.
- \(S\): an indicator that the selector returns attempt 2.
- \(Z\): whether attempt 1 submitted a parsable answer.

Then
\[
D_S=100S(Y_2-Y_1)-0.5K_2,\qquad
m_{S,z}=E[\mathbf1\{Z=z\}D_S],
\]
\[
A_S=\sum_z\max(m_{S,z},0).
\]

The ceiling follows by choosing independently whether to purchase in each partition cell. It describes oracle acquisition opportunity under a fixed selector, not the achieved performance of a learned gate. [INFER]

The proposed records are the confidence-bearing seed pairs 14/15 and 16/17, reported to cover the same 170 Euler problems. Both pair orientations—treating each attempt in turn as first—remain inside the same problem cluster; additional orientations and seeds are not independent population replications. Record availability remains unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both designs require accuracy, tokens, utility, and trace inspection. Missing lineage or complete costs makes the affected endpoint infeasible; wide intervals make it imprecise. Neither outcome falsifies C-0060. [OBS:candidates/A.md] [OBS:reviews/R1.md]

## 2. Divergent

### A — Separate confidence ranking from answer availability

Historical CONF-TAIL chooses by confidence when both parsable answers disagree. Otherwise, it keeps the first available answer and falls back to the second. On disputed answers, missing confidence or tied confidence retains attempt 1. These rules are visible in the inspected selector implementation. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

Let \(Q\) indicate two parsable, disagreeing answers. On common rows with common acquisition costs:
\[
m_{\mathrm{CONF},z}-m_{\mathrm{SHORT},z}
=
100E[\mathbf1_zQ(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)]
+
100E[\mathbf1_z(1-Q)(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)].
\]

The first term measures the confidence-ranking contribution; the second measures the fallback/non-disagreement contribution. Costs cancel from this contrast, but not from either absolute ceiling. The decomposition is additive for cell payoffs, not for the nonlinear ceiling difference. [INFER]

A also preserves initial snapshots separately from later referee, judge, and small-instance continuations. The inspected code stores initial results before those subsequent stages, but its stored generated-token field alone does not establish complete cost recovery. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

### B — Inventory disagreement before inspecting correctness

Retain a label-free inventory of confidence coverage, selector disagreement, submitted status, failure metadata, and second-attempt costs. The corrected bound is
\[
|A_{\mathrm{CONF}}-A_{\mathrm{SHORT}}|
\le E|D_{\mathrm{CONF}}-D_{\mathrm{SHORT}}|
\le100P(S_{\mathrm{CONF}}\ne S_{\mathrm{SHORT}},Y_1\ne Y_2)
\le100P(S_{\mathrm{CONF}}\ne S_{\mathrm{SHORT}}).
\]
It bounds the contrast’s possible magnitude; it neither establishes statistical power nor generally refutes the registered threshold-straddling claim. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### B — Retain purchase cost as a competing explanation

Under the additional assumption that correctness is exchangeable within the submitted-answer cell, let \(\delta_z\) denote correctness discordance, \(r_z\) selector accuracy on discordant pairs, and \(c_z=0.5E[K_2\mid Z=z]\). Then
\[
E[D_S\mid Z=z]=50\delta_z(2r_z-1)-c_z,
\]
so the cell pays only if
\[
r_z>0.5+\frac{c_z}{100\delta_z}.
\]
Conditioning on the first attempt’s submission can violate exchangeability, so this is a conditional model to examine, not an established description of the cell. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The reviews corroborate the following **unaudited pre-loop figures**, reported for one seed pair, 16/17, over 170 problems. They are context, not new measurements or validated full-cost estimates. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

| Recorded arm | Accuracy | Mean recorded tokens | Recorded utility |
|---|---:|---:|---:|
| ONE: retain the first attempt | 45.6% | 9.30 thousand | 40.94 |
| Always-buy CONF-TAIL | 50.6% | 18.61 thousand | 41.29 |
| ORACLE2: perfect selection after buying both | 53.5% | 18.61 thousand | 44.23 |

The candidate reports utility differences of +0.35 for CONF-TAIL and +3.29 for ORACLE2 relative to ONE. It reports confidence selection accuracy of 0.70 versus 0.56 for fewer tokens among 27 one-right pairs; the confidence rate was 0.79 among 24 such pairs in seed block 14/15. These pooled rates do not identify submitted-cell rates. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The illustrative break-even rate of approximately 0.79 survives only under B’s assumed discordance of 0.16, cost of approximately 4.65 utility units, and within-cell exchangeability. It is not a measured submitted-cell threshold. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Cheapest resolving action and cost |
|---|---|
| A allows a fallback contribution; B predicts equality in the no-answer cell after adding fallback to SHORT. | Replay both explicitly named selector definitions on stored rows and synthetic absent-answer cases. This requires zero GPU-hours and fits the preparation budget below. Preserve length-only SHORT as the target; report SHORT-with-availability-fallback only as a sensitivity analysis. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B predicts a ceiling difference below 1.0 utility unit from pooled rates; A leaves the mechanism unresolved. | Measure submitted-cell payoffs and the exact contribution decomposition after evaluation validation. Zero GPU-hours; bounded by four CPU-hours and four person-hours. Neither prediction is adopted as a result. [OBS:candidates/A.md] [OBS:candidates/B.md] |
| One review recommends carrying forward the numerical break-even prediction; the other rejects substituting pooled rates into a conditional cell model. | Report the illustrative calculation alongside directly evaluated cell quantities and the exchangeability assumption. This uses the same stored-row diagnostic, with no additional inference expenditure. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B offers fresh seeds after a power failure; A stops at preparation. | First calibrate whether extra within-problem draws could improve the joint threshold decision. This is CPU preparation only. B’s estimated 3–5 GPU-hours remains an unvalidated proposal cost, not an authorized fallback budget. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] |

Potential implications should be communicated without taking over other threads: T01, the label-free reinforcement-learning thread, cannot infer training benefit from pooled Euler selector accuracy; T04, the provenance-censoring thread, may help explain missing trace evidence but must not redefine submitted status. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| \(100P(\mathrm{disagree})/2\) as the general contrast bound. | Fatal mathematical flaw: no stated assumption supplies the factor one-half. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Automatic refutation when the contrast bound is below 2.0. | Fatal logical flaw: two ceilings can straddle 2.0 with an arbitrarily small positive difference. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Replacing length-only SHORT with a fallback-equipped selector. | Changes the target and removes a mechanism the diagnostic should measure. The variant survives only as a separately named sensitivity analysis. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Supporting C-0060 from a positive contrast and a CONF-TAIL lower bound alone. | Omits the required SHORT upper bound below 2.0. [OBS:reviews/R1.md] |
| Refuting an above-threshold ceiling because its lower bound is below 2.0. | Confuses imprecision with falsification; the registered falsifier requires an upper bound below 2.0. [OBS:reviews/R1.md] |
| The synthetic fixture described as both a 3.2-unit contrast and a different clipped, cell-weighted value. | Internally inconsistent known-answer target. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Auditing only submitted-cell selector disagreements. | Insufficient for absolute ceilings: shared decisions and no-answer-cell payoffs also matter. [OBS:reviews/R1.md] |
| Rerunning stochastic trajectories to require identical confidence values. | Does not validate deterministic confidence computation; retained token/log-probability inputs are the appropriate fixture. [OBS:reviews/R1.md] |
| Running the historical dispute script unchanged as a two-attempt GPU fallback. | Includes later checking stages and has an incomplete cost contract; new seeds also do not increase independent problem count. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

No citation fabrication was established by either review. No graveyard proposal is revived. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Stored-pair feasibility, evaluation, and selector decomposition.** This directly addresses C-0060 while distinguishing confidence ranking, answer availability, and purchase cost, with zero new GPU inference. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Conditional fresh-pair extension, deferred.** Consider only after a separate calibrated design shows that additional within-problem draws can resolve the relevant threshold margins and supplies a complete generation budget. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The top proposal beats fresh generation because it first determines whether the available comparison is valid and informative. Repeating a shorter-only analysis would not test the confidence-selector contrast and would duplicate the main thread’s work. [OBS:candidates/A.md] [INFER]

## 6. Knowledge updates

No claim status changes or new empirical claims are warranted. C-0060 remains hypothesized; preparation results must be reviewed before any subsequent ledger update. No literature references are added because this synthesis makes no new paper-based claims. [OBS:knowledge/claims.jsonl] [INFER]

~~~prereg
# Preregistration — Stored Euler selector preparation

This registration specifies a bounded diagnostic, not a confirmatory population test. It compares existing selectors and prepares the evidence needed to decide whether C-0060, the selector-limited acquisition hypothesis, can be tested. No measurements have yet been made under this registration. [INFER]

- Type: diagnostic.
- Tier: preparation pilot; no claim promotion.
- Target claim: C-0060, which predicts a submitted-status partition ceiling above 2.0 utility units for CONF-TAIL and below 2.0 for length-only SHORT.
- Question: Do recoverable stored Euler pairs permit a valid comparison, and does their selector difference arise from confidence ranking, answer availability, or purchase cost?
- Setting: Part A, standard no check; validation labels never enter selector decisions.

## Hypotheses under test & predictions

| Explanation | Prediction to examine | Contradictory outcome |
|---|---|---|
| Operational selector limitation, C-0060 | Population A_CONF > 2.0 and A_SHORT < 2.0 utility units above ONE. | A calibrated CONF upper bound below 2.0 meets the registered falsifier; a SHORT lower bound above 2.0 contradicts the joint prediction. |
| Purchase cost prevents useful acquisition | Both absolute partition ceilings are at most 2.0. Under within-cell exchangeability, a cell is profitable only when r_z > 0.5 + c_z/(100 delta_z). | Validated cell payoffs or ceilings exceed the stated thresholds. |
| Availability explains the selector contrast | The Q contribution is zero and the non-Q contribution explains the linear cell-payoff difference. | A validated nonzero Q contribution contradicts the exact fallback-only explanation. |

These are diagnostic alternatives; the fallback explanation can coexist with the operational prediction. This pilot makes no population support or refutation decision. [INFER]

## Design

- Manipulated variable: offline replay of frozen terminal selectors on identical initial attempts.
- Controlled variables: problem, seed block, orientation, initial snapshot, parsing, equivalence, accounting, and weights.
- Strongest simple baseline: ONE, retaining the first attempt, for both registered ceilings; matched historical PROV2 is an additional operational comparator.
- Model/data: stored gpt-oss-120b Euler log-probability runs identified in the candidate records.
- Seeds: existing inference seeds 14, 15, 16, and 17, arranged in two blocks. These are not four independent population replications. [OBS:candidates/A.md] [OBS:candidates/B.md]

### Bounded implementation and manifest

Claude implements and executes the diagnostic; Codex reviews code and retained artifacts. The proposed implementation path is `host/rloop/diagnostics/t02_selector_prepare.py`; this path names a future deliverable, not existing code. Execute through `python -m rloop job` and retain command, return code, elapsed time, and logs. [INFER]

Resolve these four filenames from the project’s local results tree or its documented NAS mirror:

- `tirdis2_euler_medium_s14_15.jsonl`
- `tirdis2_eulert_medium_s14_15.jsonl`
- `tirdis2_euler_medium_s16_17.jsonl`
- `tirdis2_eulert_medium_s16_17.jsonl`

Freeze resolved paths, hashes, source versions, set-qualified problem identities, and initial-session lineage before reading correctness. Conflicting duplicate records stop the affected comparison; identical copies are recorded once. Missing records are reported, never silently replaced. [INFER]

The primary common panel requires both seed blocks for a problem, valid initial snapshots, generated lengths, and the confidence fields needed on disputed answers. Record all exclusions by reason. Complete accounting is additionally required for absolute utility endpoints. Incomplete costs may leave the cost-cancelling selector contrast available, but not absolute ceilings. [INFER]

### Frozen selectors

1. **CONF-TAIL:** When both parsable answers disagree, choose attempt 2 only if both retained `tail_conf` values exist and its value is strictly greater. Otherwise retain attempt 1. On non-disputed pairs, retain the first parsable answer, falling back to attempt 2.
2. **SHORT:** Choose attempt 2 only if its generated-token count is strictly smaller. Do not add an availability override.
3. **SHORT-AVAILABLE, sensitivity only:** Prefer a parsable answer over an absent answer, then use generated length with first-attempt ties.
4. **Historical reproduction:** Separately reproduce CONF-TAIL on its historical population, including its missing-confidence fallback. Do not confuse that population with the common eligible comparison.

The primary CONF-TAIL rule follows the inspected historical implementation. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

Use the historical normalized-answer and equivalence functions, with frozen versions and parser tests. Required missing confidence excludes a pair from the common primary comparison, not from the separately reported historical reproduction. [INFER]

### Weighting and scope

Treat each stored attempt in turn as first. Average the two orientations and two seed blocks within each problem, then weight eligible problems equally. The finite-panel estimand is explicitly orientation-averaged. Resampling, when used for precision preparation, samples whole problem clusters with all dependent observations retained. [INFER]

Define Z only by parsable submitted-answer status. Finish reasons, truncation, tool failures, and provenance are descriptive strata, not replacements for Z. Initial snapshots alone define the no-check trajectory; later referee, judge, and checking continuations are excluded from that counterfactual and their historical expenditure is reported separately. Charge all failed work actually incurred by the initial trajectory. [INFER]

### Label-free preparation

Before loading correctness, retain:

- Eligibility and missingness by seed block.
- Submitted status and available failure metadata.
- Selector disagreement by submitted-status cell.
- Generated lengths and recoverable charged costs separately.
- Confidence-summary provenance and availability of retained token/log-probability inputs.
- The corrected label-free contrast bound, 100 times selector disagreement mass.

The bound is descriptive screening, not an automatic C-0060 decision or a power certificate. [INFER]

### Evaluation validation

Freeze a deterministic sample by ordering pair identifiers with SHA-256 using the salt `T02-21`. Stratify ordered pairs by submitted status, Q, and whether CONF-TAIL and SHORT disagree. Select up to four pairs per nonempty stratum. This is a proposed audit cap, not a measured sample size. [INFER]

Claude validates both attempts against the problem specification, gold answer, retained final text, and parser behavior, blinded to selector identity. If evidence is insufficient within the person-time cap, mark correctness unresolved. Reuse existing corrections only when exact attempt identities match. [INFER]

Store corrections with attempt identity, recorded label, validated label or unresolved status, defect category, supporting source, and explanation. Propagate each correction to every recurrence and orientation of that attempt. Report recorded-label estimates, partially corrected estimates, and conservative bounds separately; unsampled labels remain unresolved for the conservative analysis. A clean sample does not validate all labels. [INFER]

### Known-answer / sanity test

Use one exact synthetic fixture containing a single pair with both answers parsable and different: the first is wrong, the second correct; both costs are zero; the wrong attempt is shorter; confidence prefers the correct attempt. Average both orientations. The exact ceilings are A_CONF = 50 and A_SHORT = 0 utility units, with contrast 50. These are algebraic fixture targets, not empirical predictions. [INFER]

Additional fixtures must establish:

- An absent shorter first answer and a correct submitted second answer expose the distinction between SHORT and CONF-TAIL fallback.
- Confidence ties and missing values reproduce historical first-attempt retention on disputes.
- Identical selector choices give zero contrast.
- Q and non-Q contributions sum to each linear cell-payoff contrast.
- Hiding and restoring labels gives bounds that contain and then collapse to the known finite-panel target.
- Empty observed cells contribute zero to empirical ceilings.
- max(0, mean(D_S)) <= A_S <= mean(max(D_S, 0)).
- If retained token/log-probability inputs exist, deterministic confidence recomputation matches the frozen summary implementation; stochastic regeneration is not used as a fidelity test.

Empty observed cells do not imply zero population mass. [INFER]

## Metrics

- Primary: feasibility of the common panel and absolute-cost endpoints; per-cell payoffs; finite-panel ceiling bounds; paired selector contrast; exact Q/non-Q contribution decomposition.
- Secondary: accuracy, mean fully charged tokens, utility, paired accuracy differences, and the accuracy–tokens Pareto comparison for ONE, always-buy SHORT, CONF-TAIL, and matched PROV2.
- PROV2 is the historical provenance/finish-flag acquisition-and-selection baseline. PHP, Progressive-Hint Prompting, and ASC-2, the stored agreement-based sampling comparator, are included only if genuinely matched records and their frozen rules are recoverable.
- Report ORACLE2 and partition ceilings as oracle references, never achieved methods.
- Report finish reasons, truncation, calls, provenance, confidence inputs, and missingness alongside performance. [INFER]

### Precision preparation and confirmation boundary

No numerical minimum detectable effect has been established. For each linear problem-level contribution or paired contrast, Claude reports the planning approximation MDE ≈ 2.80 s_D / sqrt(n), with n the eligible independent problem count. This does not certify the nonlinear joint threshold decision. [INFER]

Use 2,000 problem-clustered bootstrap replicates for descriptive precision preparation. Any candidate simultaneous component bounds and propagated ceiling intervals must be calibrated before population use, including sparse or empty cells, unresolved labels, and both margins relative to 2.0. Simply bootstrapping the positive-part ceiling is not accepted as a calibrated population procedure. [INFER]

This registration authorizes preparation only. A later confirmatory registration must state plausible margins and demonstrate detectable effects compatible with them before execution; otherwise redesign rather than run an underpowered test. Precision estimates here do not decide C-0061, the separate hypothesis about a learned gate’s held-out value. [OBS:knowledge/claims.jsonl] [INFER]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Essential lineage, fields, accounting, or controls fail | The affected endpoint is infeasible; preserve any independently valid descriptive endpoint. | None. | S1 with the exact blocker. |
| Preparation succeeds and finite-panel results are informative | The diagnostic supplies observations for gap review, not population evidence. | None in this pilot. | S2. |
| Bounds remain broad or confirmation is underpowered | Precision is unresolved; do not call the hypothesis falsified. | None. | Costed redesign in S1. |
| Fallback dominates the descriptive contrast | Operational advantage must not be attributed to confidence ranking alone. | None. | S2 mechanism review. |

Only a later audited, calibrated test may support C-0060 using L_CONF > 2.0 and U_SHORT < 2.0, or meet its registered falsifier using U_CONF < 2.0. [INFER]

## Budget

- Max GPU-hours: 0.
- Max CPU-hours: 4.
- Max person-hours for validation: 4.
- Max wall-clock: 8 hours, an operational cap for this preparation.
- No automatic fresh-generation fallback.

These are planning limits, not observed runtimes. [INFER]

## Required artifacts

Retain `manifest.json`, `inventory.json`, `audit_sample.jsonl`, `corrections.jsonl`, `sanity.json`, `panel_results.json`, `precision.json`, `report.md`, and job provenance under the assigned experiment’s results directory. On early termination, retain the manifest and an explicit blocker report. No experiment identifier is invented in this synthesis. [INFER]

## Pseudocode

```text
freeze source versions and resolve input manifest
validate uniqueness and initial-session lineage
construct common eligibility without correctness
run selector, accounting, and known-answer fixtures
write label-free inventory and disagreement bound
freeze stratified validation sample
have Claude validate labels within the fixed cap
propagate corrections by exact attempt identity
compute finite-panel results and unresolved-label bounds
compute descriptive clustered precision where feasible
write artifacts and explicit confirmation blockers
leave claim statuses unchanged
```
~~~

~~~brief
**What changed.** The proposed Euler diagnostic now distinguishes confidence ranking from fallback to an available answer, and removes an invalid shortcut for refuting the hypothesis.

**Question.** C-0060 (selector-limited acquisition opportunity) asks whether choosing by tail confidence permits more than 2.0 utility units of opportunity over keeping the first attempt, while choosing the shorter attempt remains below that threshold.

**Result.** Both models favor a stored-pair comparison. The merged design inventories eligibility and costs, validates a bounded sample, and separates confidence and fallback contributions. It uses no new GPU inference and makes no claim promotions.

**Why we think so.** Inspected code confirms that historical confidence selection includes an answer-availability fallback. The cost argument is reasoning only. Historical performance figures are unaudited and do not establish the required conditional effects.

**What would prove it wrong.** A later calibrated test placing the confidence-selector ceiling’s upper bound below 2.0 utility units would falsify the registered prediction. Missing records or wide intervals would not.

**Disagreements.** One model predicts that purchase cost prevents useful acquisition; the other leaves that unresolved. We do not know yet. Directly comparing validated cell payoffs is the cheapest check.

**Next.** Have Claude execute the bounded preparation and Codex review its artifacts: zero GPU-hours, at most four CPU-hours and four person-hours. Fresh generation requires a separately justified design.
~~~
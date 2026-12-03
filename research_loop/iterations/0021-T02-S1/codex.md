I reviewed C-0060 (the hypothesis that terminal selection limits Euler acquisition value), its supporting records, and the existing selector code. The cheapest useful experiment is a stored-pair comparison, but the implementation reveals an important ambiguity: historical CONF-TAIL includes an answer-availability fallback as well as confidence ranking. The proposed diagnostic separates those contributions before any population claim; confidence coverage, full costs, and statistical power remain unverified. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]

## Rank 1 — Matched selector ceilings with an exact contribution decomposition

**Part A: inference-time answering. Standard setting: no check.** This is a diagnostic of existing selectors, not a proposed answering method. Correctness validation occurs offline and supplies no information to selection or acquisition. [INFER]

### Target and competing explanations

C-0060 predicts that, on the same eligible Euler pairs, the submitted-status partition ceiling exceeds **2.0 utility units above retaining the first attempt** with CONF-TAIL, but remains below that threshold with the shorter-attempt selector. Here, utility is \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\), with ktok denoting thousands of fully charged tokens. [OBS:knowledge/claims.jsonl]

The historical code uses confidence only when both attempts supply different parsable answers. Otherwise, it retains the first answer if present and falls back to the second if absent. Thus, an advantage over keeping the shorter attempt could arise from answer availability rather than confidence discrimination. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

| Explanation | Quantitative prediction |
|---|---|
| **C-0060’s operational selector limitation** | \(A_{\mathrm{CONF}}>2\) and \(A_{\mathrm{SHORT}}<2\). |
| **Neither selector provides useful opportunity under this partition** | \(A_{\mathrm{CONF}}\le2\) and \(A_{\mathrm{SHORT}}\le2\). |
| **The shorter selector is not the limiting factor** | \(A_{\mathrm{SHORT}}\ge2\), contradicting the shorter-selector component of C-0060. |
| **Answer-availability fallback explains the selector difference** | The confidence-ranking contribution defined below is zero, while the remaining contribution explains the difference in cell payoffs. |

These are distinguishable predictions, but the last explanation can coexist with C-0060’s operational ceiling prediction; it changes the mechanism interpretation. [INFER]

### Mathematical model and measurements

For each ordered pair, let \(Y_1,Y_2\) be validated correctness, \(K_2\) the fully charged second-attempt cost, and \(S\) indicate selection of attempt 2 after purchasing it. Freeze two selectors: historical CONF-TAIL, including its fallback, and shorter generated length with ties retaining attempt 1. Define \(Z\) solely by whether attempt 1 has a parsable submitted answer; **do not replace this with a broader timeout/error partition**. [INFER]

\[
D_S=100S(Y_2-Y_1)-0.5K_2,\qquad
m_{S,z}=E[\mathbf1\{Z=z\}D_S],
\]
\[
A_S=\sum_z\max(m_{S,z},0).
\]

The positive-part expression follows because a partition-based oracle independently chooses whether to purchase in each cell. It is an opportunity ceiling, not achieved performance of a learned gate. [INFER]

Let \(Q\) indicate that both answers are parsable and disagree under the frozen historical equivalence function. On identical pairs with identical acquisition costs,

\[
m_{\mathrm{CONF},z}-m_{\mathrm{SHORT},z}
=
\underbrace{100E[\mathbf1_zQ(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)]}_{\text{confidence-ranking contribution}}
+
\underbrace{100E[\mathbf1_z(1-Q)(S_{\mathrm{CONF}}-S_{\mathrm{SHORT}})(Y_2-Y_1)]}_{\text{fallback/non-disagreement contribution}}.
\]

Acquisition costs cancel in this selector contrast, but remain essential to both absolute ceilings. The ceiling difference itself is nonlinear and must be recomputed from cell means rather than assigned the additive decomposition above. [INFER]

Report the cell contributions, both ceilings, and the paired selector contrast. Alongside them, report accuracy, mean fully charged tokens, and utility for retaining the first attempt, always purchasing with SHORT, historical CONF-TAIL, and the stored PROV2 baseline. Add PHP and ASC-2 only where genuinely matched records exist; otherwise explicitly mark those comparisons unavailable. Never put an oracle ceiling on the plot as achieved method performance. [INFER]

### Smallest setup

Use the existing confidence-bearing Euler records identified by `tir_dispute2.py`:

- `tirdis2_{euler,eulert}_medium_s14_15.jsonl`
- `tirdis2_{euler,eulert}_medium_s16_17.jsonl`

The historical record describes these as two seed pairs covering the same 170 Euler problems. Freeze resolved paths, hashes, set-qualified identifiers, dependencies, and execution lineage before analysis. Average both pair orientations and both seed blocks within each problem; resample whole problems, retaining all dependent observations together. These seed blocks do not create additional independent problem replications. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]

Use only initial attempt snapshots. The code saves initial answers, costs, and confidence summaries before referee, judge, and smaller-instance continuations. Those subsequent stages must neither influence selection nor enter the counterfactual no-check trajectory; their historical experimental expenditure should be reported separately. Failed work actually incurred by a no-check trajectory must still be charged. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]

Claude should first verify:

- Unique paired records and initial-session lineage.
- Available confidence summaries wherever the frozen selector requires them; missing confidence must not silently become a new fallback.
- Generated lengths separately from complete charged costs.
- Final-answer parsing, finish reasons, truncation, tool failures, and confidence-summary provenance.

The existing script retains generated-token totals but does not visibly persist every cost counter available in its session implementation. Full-cost recoverability is therefore a feasibility question, not an established property. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]

### Evaluation validity and precision gate

Before interpreting gains, Claude should validate a frozen sample of selector disagreements against the problem specification, gold answer, and retained final text, blinded to selector identity. Propagate each correction everywhere the attempt recurs. Keep recorded-label estimates, partially corrected estimates, and conservative bounds with unresolved labels free to vary separate; a clean sample alone cannot validate the entire population ceiling. [INFER]

Reuse available validated corrections from E-0049 (Euler identification and precision preparation) only where attempt identities match. Its broader process-failure partition is not C-0060’s submitted-status partition. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0049/prereg.md]

**No numerical minimum detectable effect is established here.** Claude’s preparation should obtain problem-level variation for the linear cell contributions and paired selector contrast:

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n.
\]

This approximation does not establish power for the nonlinear joint decision \(A_{\mathrm{CONF}}>2\) and \(A_{\mathrm{SHORT}}<2\). A subsequent confirmatory registration must calibrate simultaneous component intervals and their propagated ceiling bounds, including sparse submitted-status cells and the plausible margins on either side of 2.0. If detectable margins exceed plausible margins, do not run the confirmatory test. [INFER]

This safeguard matters because E-0048 (the stopped failure-partition diagnostic) passed audit as **infeasible**, not as a successful scientific test; its calibration exposed sparse-cell inference problems. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/audit_codex.md]

### Known-answer sanity checks

Exercise the production loader, selectors, accounting, and aggregation on synthetic fixtures:

1. An absent first answer and parsable second answer must exercise historical CONF-TAIL’s fallback.
2. Two different parsable answers must exercise confidence ranking, including ties.
3. Identical selector decisions must give exactly zero paired selector contrast.
4. The confidence and fallback contributions must sum to the cell-payoff difference.
5. Known labels hidden and restored must produce bounds containing, then collapsing to, the exact ceiling.
6. Empty partition cells must contribute zero, while every ceiling satisfies
   \[
   \max(0,E[D_S])\le A_S\le E[\max(D_S,0)].
   \]

These are proposed algebraic controls, not measured results. [INFER]

### Cost and execution boundary

**Estimated GPU requirement: 0 GPU-hours**, because the diagnostic uses stored attempts and stored confidence summaries. Propose caps of four CPU-hours and four person-hours for preparation and validation; these are planning caps, not measured runtime estimates. Claude implements and executes through a provenance-preserving job wrapper; Codex reviews retained artifacts. Missing essential records stop the affected endpoint rather than triggering new generation. [INFER]

### Outcomes, ledger changes, and next stage

| Outcome | Ledger consequence and next stage |
|---|---|
| Missing confidence, lineage, complete costs, or failed controls | Record the endpoint as infeasible; leave C-0060 hypothesized. Return to S1 with the exact blocker. |
| Valid finite-panel bounds are informative, but population power is unestablished | Add only a scoped observation; proceed to S2 observation/gap review. |
| Calibrated simultaneous bounds establish \(A_{\mathrm{CONF}}>2\) and \(A_{\mathrm{SHORT}}<2\) | Support C-0060 only on the declared eligible population; proceed to S2 before method design. |
| A valid upper bound places \(A_{\mathrm{CONF}}<2\) | Meet C-0060’s existing scoped falsifier; proceed to S2. |
| A valid lower bound places \(A_{\mathrm{SHORT}}>2\) | Contradict C-0060’s joint prediction; revise the selector-limitation explanation in S2. |
| Bounds cross a required threshold | Record imprecision, not falsification or support; consider only a costed redesign. |
| Fallback accounts for the difference | Retain any supported operational ceiling result, but reject attribution of that difference to confidence ranking. |

All population decisions remain conditional on validated evaluation, complete accounting, and the calibrated precision gate. [INFER]

## Why the top proposal beats the others

This single proposal directly tests the thread’s claim using existing confidence-bearing attempts and exposes a concrete implementation ambiguity that could change its interpretation. A fresh generation run would incur cost before establishing that the stored comparison is feasible or informative; repeating the shorter-only analysis would duplicate the main thread without testing C-0060. No second proposal is justified yet. [INFER]
E-0048 (the Project Euler failure-partition diagnostic) stopped during synthetic calibration, so it provides no evidence for or against the Euler acquisition hypotheses. The retained implementation rejects the rescue contrast whenever any bootstrap replicate lacks a required group; the audit also identifies unfinished validation and accounting safeguards. I recommend one bounded, zero-GPU diagnostic under a new registration, preserving E-0048’s stopped status. [OBS:experiment/results/euler_failure_diagnostic.py] [OBS:experiment/audit_codex.md]

## Ranked proposal 1: Repair and test the binary failure-partition diagnostic

**Part A, standard no-check setting.** This proposal measures an existing opportunity; it introduces no answering method. Correctness labels are used only for offline evaluation, never as acquisition features. Claude implements, labels and measures; Codex reviews the implementation and retained evidence. [INFER]

### Target question and competing explanations

The targets are C-0059 (observable process failures predict useful second attempts), C-0057 (restricted acquisition ceilings), C-0047 (useful information arrives too late for acquisition), and C-0048 (grading or incomplete costs inflate apparent opportunity). The immediate question is whether the **fixed binary process-failure partition**, with the **fixed shorter-attempt selector**, identifies validated opportunity above 2.0 utility units relative to keeping the first attempt. [OBS:knowledge/claims.jsonl]

These explanations are not mutually exclusive. In particular, a weak partition does not establish that every first-attempt signal is uninformative. [INFER]

### Mathematical model and measurements

For each ordered attempt pair, let:

- \(Y_1,Y_2\) denote specification-valid correctness.
- \(S=1\) when attempt 2 has strictly fewer generated tokens; ties retain attempt 1.
- \(K_2\) denote the fully charged second-attempt cost in thousands of tokens.
- \(Z\) denote observable process failure or normal submission, with failure taking precedence.

The incremental utility, cell contributions, partition ceiling and hindsight ceiling are

\[
D=100S(Y_2-Y_1)-0.5K_2,\qquad
m_z=E[1\{Z=z\}D],
\]
\[
A=\sum_z\max(m_z,0),\qquad H=E[\max(D,0)].
\]

Consequently,
\[
\max(0,E[D])\le A\le H.
\]
These are accounting identities; \(A\) is an oracle ceiling within the fixed partition, not the performance of a learned or deployed gate. [INFER]

Also measure the offline rescue contrast
\[
R=P(Y_2=1\mid Y_1=0,Z=\mathrm{failure})
-P(Y_2=1\mid Y_1=0,Z=\mathrm{normal}).
\]
Report generated tokens separately from charged tokens, alongside finish reasons, truncation, errors, execution lineage and logprob availability. Missing logits remain missing. [INFER]

| Explanation | Quantitative prediction | What would contradict or limit it |
|---|---|---|
| C-0059: failure-partition opportunity | Validated \(A>2.0\) utility units and \(R\ge0.10\). | An upper bound for \(A\) below 2.0, or an interval for \(R\) wholly inside \([-0.05,0.05]\), meets the existing scoped falsifier. |
| C-0047: information is unavailable in this partition | \(H>2.0\), but \(A<2.0\). | A validated lower bound for \(A\) above 2.0 contradicts this restricted prediction; it does not establish an achievable policy gain. |
| C-0048: apparent opportunity is distorted | Label or cost corrections remove the recorded margin above 2.0. | Conservative correction bounds that preserve a lower bound above 2.0 contradict margin-erasing distortion for this endpoint only. |

The numerical predictions and falsifiers come from the existing claims; no new empirical effect estimate is asserted here. [OBS:knowledge/claims.jsonl]

### Smallest setup

Reuse the registered 170 Euler problems and stored seeds 1–6, with cyclic ordered pairs \(1\rightarrow2,\ldots,6\rightarrow1\). Average the six contributions within each problem and resample whole problems; the rotations are not independent replications. Use the original `tirsub3_S0_{set}_medium_s{seed}.jsonl` inputs for `euler` and `eulert`, without replacing missing seeds. [OBS:experiment/prereg.md]

Before endpoint computation, Claude must complete the safeguards identified in the retained audit:

1. Freeze and enforce actual input paths, population and dependency hashes; substantiate execution lineage and logging semantics.
2. Establish complete token costs, including failed work, and stop on failed historical baseline reproduction.
3. Exercise production payoff code with independently specified expected outputs.
4. Ingest blinded evaluation corrections and propagate uncertainty in unaudited labels.
5. Retain unfiltered logs, versioned outputs and the actual process exit status. [OBS:experiment/audit_codex.md]

Retain the existing audit cap: at most 40 ordered pairs, sampled across failure status and recorded correctness discordance, with no redistribution from undersized strata. Audit both answers, the gold answer and the specification. Apply corrections consistently when an attempt appears in multiple pairs. Unaudited or unresolved labels remain uncertain for scientific threshold conclusions. [OBS:experiment/prereg.md]

This cap may leave the opportunity unidentifiable. That would be a substantive validation limitation, not grounds to assume the remaining labels are correct. [INFER]

### Specific inference repair

Under a **new registration**, retain the problem-clustered bootstrap and simultaneous component intervals. Replace the undefined rescue output with the full parameter range \([-1,1]\) whenever the observed panel or any bootstrap replicate has a zero rescue denominator. Otherwise retain the prespecified rescue interval. Report full-range frequency, unconditional coverage and detection frequency separately. [INFER]

This replacement makes the interval defined without pretending that rare groups supply information: \([-1,1]\) cannot establish either the positive rescue prediction or equivalence within five percentage points. It does not establish coverage for the remaining bootstrap intervals; calibration is still required. [INFER]

The failure mechanism has an explicit quantitative prediction. If a synthetic panel contains \(k\) failure-group clusters among \(n\) clusters, the probability that one bootstrap sample omits them is \((1-k/n)^n\). With \(B\) independently drawn bootstrap samples, the probability of at least one omission is

\[
1-\left[1-(1-k/n)^n\right]^B.
\]

Thus the old unresolved rule can become more restrictive as bootstrap repetitions increase. This derivation applies directly to the registered synthetic configuration with group membership fixed within each cluster; it is not an estimate of Euler’s failure frequency. [INFER]

### Known-answer checks and power gate

Repeat the original fixed synthetic configurations, with 500 panels per configuration, 170 independent problem clusters per panel and 2,000 bootstrap replicates. Preserve the existing coverage floor of 90%; separately report component coverage, propagated-ceiling coverage, rescue coverage and detection. Full-range rescue intervals count as coverage when the parameter exists, but never as detections. Add a deterministic empty-group fixture that must return the full range and an unidentified point estimate. [OBS:experiment/prereg.md] [INFER]

Verify payoff algebra, tie handling, complete acquisition charging and the ceiling ordering through production functions. A deliberately broken reproduction fixture must stop before analysis. These checks address documented implementation gaps rather than adding scientific endpoints. [OBS:experiment/audit_codex.md] [INFER]

**No numerical minimum detectable effect is presently established.** Claude’s bounded preparation must report problem-level variability and bootstrap standard errors, using

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\quad\text{or}\quad2.80\,SE_{\mathrm{boot}}
\]

for each linear paired endpoint. These quantities are not the minimum detectable effect of the nonlinear ceiling. Before any confirmatory experiment, compute endpoint-specific power against the proposed effect and distance from the 2.0-unit boundary; redesign if the detectable effect exceeds the plausible effect. [OBS:experiment/prereg.md] [INFER]

### Baselines, budget and decisions

Report accuracy, mean fully charged tokens and \(U=100\,acc-0.5\,ktok\) for ONE (retain the first attempt), ASC-2 (the stored agreement-based continuation baseline), and available matched Progressive-Hint Prompting records. Keep the seed-5 comparison separate from rotation-averaged comparisons. Report paired accuracy and token differences and unavailable baselines explicitly; the hindsight ceilings are not deployable points on the accuracy–tokens frontier. [INFER]

**Estimated GPU use: 0 GPU-hours.** Proposed caps remain four analysis CPU-hours, four person-hours of auditing and eight elapsed hours. These are caps, not measured runtime forecasts. No model generation or training is included. [OBS:experiment/prereg.md] [INFER]

| Outcome | Ledger consequence and next stage |
|---|---|
| Calibration, provenance, cost or production checks fail | Record infeasible; change no scientific claim; remain in S1 instrument repair. |
| Correctness uncertainty can change the threshold conclusion | Record validation-limited; change no scientific claim; remain in S1 targeted validation design. |
| Valid intervals cross the relevant thresholds | Record imprecise; change no scientific claim; remain in S1 precision redesign. |
| Validated, adequately powered results satisfy both C-0059 predictions | Submit scoped evidence for audit, then S2 observation/gap review; do not promote a method claim. |
| Validated, adequately powered results meet a registered falsifier | Submit the scoped negative result for audit, then S2; do not generalize beyond this partition and selector. |

These transitions preserve infeasible, falsified and imprecise as distinct outcomes. [INFER]

Part B reinforcement-learning work remains with thread T01; this diagnostic neither duplicates that work nor treats inference-time trace associations as established training rewards. [OBS:STATE.yaml] [INFER]

## Why the top proposal beats the others

The stopped experiment has not yet answered its original question. Repairing its bounded diagnostic preserves the population, selector and predictions while addressing a specific demonstrated obstacle at zero GPU cost. Adding confidence selectors, learned gates or new generations now would expand scope before the existing opportunity is validated; no second proposal is warranted in this iteration. [OBS:experiment/audit_codex.md] [INFER]
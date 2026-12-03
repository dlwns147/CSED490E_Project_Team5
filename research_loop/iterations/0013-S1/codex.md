I reviewed the claim ledger, previous decision, and existing evaluation code. I recommend one stored-row diagnostic of whether observable process failures identify worthwhile second attempts, with a confidence-selector comparison deferred until its records qualify. The hypotheses remain untested; numerical power and complete token accounting are still unknown. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml]

## 1. First priority: failure-kind opportunity on stored Euler attempts

**Setting:** standard no-check. Correctness labels are used only for offline evaluation; neither acquisition features nor answer selection may inspect them.

### Target and competing explanations

This experiment addresses:

- **C-0059 (failure-kind heterogeneity):** fresh attempts rescue observable process failures more often than submitted wrong answers.
- **C-0047 (late information):** information available before purchasing another attempt identifies little useful acquisition opportunity.
- **C-0057 (restricted acquisition ceilings):** how much value a frozen observable partition can identify.
- **C-0048 (evaluation and accounting distortion):** grading defects or omitted costs inflate apparent opportunity.
- **C-0061 (learned-gate imprecision):** the held-out gate endpoint may be underpowered on Euler. [OBS:knowledge/claims.jsonl]

These explanations can coexist. The experiment distinguishes their stated predictions, rather than choosing one universal mechanism. [INFER]

### Smallest setup

Use the Euler panel from **E-0047 (stored evaluation of token-gated shorter-answer selection)**: the registered 170 problems, seeds 1–6, and cyclic adjacent-seed pairs, averaged within problem. Preserve the existing problem population and pair ordering; do not replace missing seeds with the next available seed. These rotations are repeated evaluations of the same problems, not independent replications. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/prereg.md] [INFER]

Claude should freeze the resolved file manifest, hashes, problem identifiers, seed identifiers and execution lineage before measurement. The existing loader is `poc/stratledger.py`, called by `poc/gate_nc.py`; a proposed diagnostic implementation is `poc/euler_failure_diagnostic.py`. That new implementation does not yet exist or have a reviewed execution record. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py] [SPEC]

Freeze two separate binary partitions:

1. **Failure partition:** process failure if a timeout, generation truncation, recorded code error, or absent parsable final answer occurs; otherwise normal submission. Failure takes precedence when an attempt also submits an answer.
2. **Submission partition:** parsable final answer present versus absent, regardless of other failures.

Missing trace metadata is **unknown**, not normal completion. Missing required metadata makes the affected endpoint infeasible on the original panel; any complete-record subset receives a separate, explicitly selected-population report. [INFER]

### Measurement and mathematical model

Let \(Y_1,Y_2\) denote specification-valid correctness, \(K_2\) the fully charged second-attempt cost in thousands of tokens, and \(S=1\) when attempt 2 has fewer generated tokens. Ties retain attempt 1.

\[
D=100S(Y_2-Y_1)-0.5K_2.
\]

For partition \(Z\), measure:

\[
H=E[D_+],\qquad
A_Z=\sum_z\max\{E[1\{Z=z\}D],0\}.
\]

Here \(H\) is hindsight opportunity and \(A_Z\) is the best population value attainable using only that partition. They satisfy

\[
\max(0,E[D])\le A_Z\le H.
\]

This identity provides an implementation check, not evidence for a mechanism. [INFER]

Also measure the offline rescue contrast

\[
R=P(Y_2=1\mid Y_1=0,\text{process failure})
-P(Y_2=1\mid Y_1=0,\text{normal submission}).
\]

Conditioning on correctness is permitted for this diagnostic only. \(R\) does not establish a causal effect of failure type because the groups can differ in problem difficulty. [INFER]

| Explanation | Quantitative prediction | Interpretation |
|---|---|---|
| Failure-kind opportunity, C-0059 | \(R\ge0.10\), and the lower confidence limit for \(A_{\rm failure}\) exceeds 2.0 utility units. | Supports the specified failure partition only. |
| Restricted late-information explanation, C-0047 | \(H>2.0\), but \(A_{\rm failure}<2.0\). | Opportunity exists but this partition cannot identify enough of it; richer first-attempt features remain unresolved. |
| Material distortion, C-0048 | Correcting labels and costs removes the margin above 2.0 utility units. | Recorded opportunity does not survive validation. |
| Endpoint imprecision, C-0061 | The learned submitted-status gate has minimum detectable effect above 2.0 utility units. | The proposed learned-gate test cannot resolve the target effect. |

The thresholds are existing ledger predictions, not new observations. [OBS:knowledge/claims.jsonl]

### Evaluation validity and inference

Before attribution, Claude should audit a blinded sample of correctness-discordant pairs and concordant controls, inspect gold answers and specification validity, and reconcile every incurred token stage. The audit must retain sampling probabilities and uncertainty; a clean sample cannot certify every unaudited label. If unresolved labels or costs could change the threshold decision, report bounds or leave the endpoint unresolved. Recompute hindsight choices after corrections. [INFER]

Retain finish reasons, truncation, code-error records, provenance and stored logprob availability alongside each payoff. Do not reconstruct missing confidence values or execute answer checks at decision time.

For ceiling inference, avoid directly bootstrapping the positive-part maximum near zero cell means. Instead, obtain simultaneous problem-clustered bootstrap intervals \([L_z,U_z]\) for the linear quantities

\[
m_z=E[1\{Z=z\}D].
\]

Propagate them to

\[
\left[\sum_z\max(L_z,0),\ \sum_z\max(U_z,0)\right].
\]

This transformation preserves simultaneous coverage **if the component intervals have valid coverage**; the bootstrap itself still requires calibration. Include both partitions in the simultaneous family. [INFER]

Keep the existing learned-cell-sign diagnostic separate: use problem-separated folds, learn signs only on training problems, and repeat learning inside every clustered bootstrap replicate. The current `gate_nc.py` bootstraps already-computed held-out differences without relearning, so its uncertainty routine cannot simply be reused for this endpoint. [OBS:~/SJ/POSTECH/nlp/poc/gate_nc.py]

### Power and known-answer checks

Claude’s preparatory measurement must report endpoint-specific minimum detectable effects:

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

using the relevant problem-level paired payoff, together with uncertainty from relearning for the learned endpoint. Numerical \(s_D\) is unavailable here. If MDE exceeds the plausible effect, stop before confirmatory execution and redesign; do not label that pre-flight failure a falsified mechanism. [INFER]

For the nonlinear ceiling, calibrate the complete inference procedure on synthetic populations with:

- zero cell means;
- positive and negative cell means;
- a planted ceiling of 3.0 utility units;
- rare failure cells.

Require repeated coverage and power checks, not merely one interval containing the planted value. Check that identical-correctness attempts yield only acquisition cost, that ties retain attempt 1, and that never purchasing reproduces ONE exactly. [INFER]

### Reporting, cost and next stage

Report accuracy, fully charged mean tokens, paired differences and a Pareto view first; report utility second. Include **ONE (one attempt)**, **ASC-2 (agreement-based continuation)** and **PHP (Progressive-Hint Prompting)** where matched records qualify. PHP requires the seed-5 comparison specified by E-0047, rather than comparison against an unmatched rotation average. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/prereg.md]

**Estimated GPU cost: 0 GPU-hours**, conditional on adequate stored records; CPU and human audit time remain unverified. Claude performs all extraction, labelling, simulation and execution.

- Valid intervals meeting both C-0059 predictions support that scoped hypothesis; proceed to S2, the observation-and-gap stage.
- A powered upper bound below 2.0 for the failure ceiling refutes its acquisition-value prediction, without excluding other partitions.
- Threshold-crossing intervals are **imprecise**.
- Missing provenance, unreconciled costs or failed controls are **infeasible**.
- C-0061 is assessed only for its specified learned submitted-status endpoint.

## 2. Deferred: confidence selector versus shorter-attempt selector

**Target:** **C-0060 (selector bottleneck)**, which predicts that confidence selection clears the acquisition threshold where shorter-attempt selection does not. [OBS:knowledge/claims.jsonl]

Use only a matched panel with stored tail confidence, full costs and eligible execution lineage. The existing `poc/prov_conf_offline.py` references paired seeds 14/15 and 16/17; source-code references establish intended inputs, not their availability or eligibility. Do not splice their confidence measurements onto seeds 1–6. [OBS:~/SJ/POSTECH/nlp/poc/prov_conf_offline.py]

On the same eligible pairs and submission partition, compare the existing frozen selectors:

\[
D_{\rm conf}-D_{\rm short}
=100(S_{\rm conf}-S_{\rm short})(Y_2-Y_1).
\]

Acquisition cost cancels in this paired selector contrast, although it remains charged in both absolute ceilings. [INFER]

| Explanation | Prediction |
|---|---|
| C-0060 selector bottleneck | Lower limit of \(A_{\rm conf}>2.0\), and upper limit of \(A_{\rm short}<2.0\). |
| Restricted acquisition-information limitation | Both ceiling upper limits are below 2.0 despite positive terminal selection value. |
| Neither resolved | The relevant intervals overlap the thresholds. |

Use the first proposal’s validity and ceiling-inference controls. As a known-answer check, identical selector decisions must give exactly zero selector contrast. Compare eligible baseline accuracy–token points, including **PROV2 (provenance-based selection)** and **CONF-TAIL (tail-confidence selection)**; unavailable comparators remain unavailable.

**Estimated GPU cost: 0 GPU-hours**, conditional on eligible stored confidence. Missing confidence makes this test infeasible, not evidence against C-0060. A decisive result updates that claim and proceeds to S2; an imprecise result requires redesign.

## Why the top proposal beats the others

Both proposals require zero GPU-hours, so a numerical information-gain-per-GPU-hour ratio is uninformative. The failure-kind diagnostic ranks first because it targets the population behind the unexplained gate result and does not depend on a separate confidence panel. The selector comparison is potentially sharper, but its record eligibility is less established. [INFER]

No new method, measurement, literature claim or graveyard revival is proposed. The immediate deliverable is one diagnostic registration with verified inputs and computed power—not another unsupported assertion that a run is ready.
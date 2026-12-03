I reviewed the claim ledger, previous synthesis, and the execution audit. A fresh, matched hinted-versus-fresh comparison remains the most direct diagnostic, but neither its detectable effect nor its complete GPU cost has been established. The stored experiment cannot supply those missing guarantees because its registered failure and full-cost endpoints were withdrawn as infeasible. [OBS:prev/synthesis.md] [OBS:experiment/exec_stdout.md]

## 1. Matched hint-conditioning diagnostic

**Rank: first. Part A, frozen-model inference; standard no-check setting.** This tests **C-0085 (unresolved hinted-versus-fresh behavior)** against **C-0088 (execution differences fully explain the historical contrast)**. It proposes an experimental comparison, not a new answering method. [OBS:knowledge/claims.jsonl]

### Measurements and mathematical predictions

For each problem, generate a first attempt \(A_1\), then two reset-session continuations: \(H\), receiving the problem and the first submitted answer through the existing hint construction; and \(F\), receiving the original problem alone. Freeze the behavior when \(A_1\) submits no answer rather than silently excluding those problems. Match the checkpoint, sampling settings, limits, reader, and execution environment; randomize branch execution order. [INFER]

Let \(Y_1,Y_H,Y_F\) denote specification-valid correctness, with missing final answers scored incorrect. Define
\[
p=P(Y_1=1),\qquad
r_T=P(Y_T=1\mid Y_1=0),\qquad
b_T=P(Y_T=0\mid Y_1=1).
\]
Then the raw second-attempt contrast decomposes exactly as
\[
\Delta a=E[Y_H-Y_F]
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]
This separates rescue from preservation without asserting that either identifies a latent adoption mechanism. [INFER]

| Competing explanation | Quantitative restriction | Discriminating observation |
|---|---|---|
| Pure execution confounding | \(\Delta a=0\) under matched conditions. | A validated, sufficiently precise nonzero contrast contradicts this explanation. |
| Preservation-only difference | \(r_H-r_F=0\). | A resolved rescue difference contradicts preservation-only behavior. |
| Rescue-only difference | \(b_F-b_H=0\). | A resolved preservation difference contradicts rescue-only behavior. |
| Evaluation distortion alone | The validated contrast is zero despite a recorded contrast. | Correction bounds that retain a nonzero contrast contradict this explanation. |

These are restricted explanations, not mutually exclusive descriptions of every possible result; rescue and preservation may both contribute. [INFER]

Report raw correctness, submission, finish reasons, truncation, documented process failures, and fully charged tokens separately. Retain complete tool inputs and outputs, call-level usage including retries, available token log probabilities, session lineage, and job outcomes. Missing evidence remains unknown. [INFER]

### Smallest setup and baselines

Use the existing 170-problem Euler population and gpt-oss-120b, with one shared first attempt per problem as the initial design candidate. Additional attempts are justified only through a problem-clustered precision calculation; they are not additional independent problems. [OBS:knowledge/claims.jsonl] [INFER]

Measure complete trajectories for ONE, which retains \(A_1\); Progressive-Hint Prompting (PHP); and ASC-2, the existing agreement-based continuation baseline. Include the existing provenance selector PROV2 and tail-confidence selector CONF-TAIL where their frozen implementations have the required signals. A raw hinted continuation is **not** the full PHP baseline: stopping, fallback, and any additional rounds must be executed and charged. [OBS:prev/synthesis.md]

For every complete arm, report accuracy, mean thousands of tokens, paired accuracy differences, and
\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}.
\]
Shared physical generation does not make purchased attempts free in an arm’s accounting. [INFER]

### Precision, cost, and stop conditions

For the primary endpoint, let \(D_i=Y_{Hi}-Y_{Fi}\), averaged within problem if repeated attempts are used. Before a discrimination run, Claude must establish
\[
\mathrm{MDE}_{a}\approx 2.80\,s_D/\sqrt n
\]
using the paired, problem-clustered design. Rescue and preservation require their own precision calculations because their conditional denominators differ. Historical full-PHP-versus-ONE gains do not establish a plausible effect for this raw continuation contrast. [INFER]

**Estimated GPU-hours: unknown. Proposed maximum: 16 GPU-hours, not an estimated completion cost.** Budget all baseline branches, serving GPUs, retries, and logging before execution. If necessary, separately specify a bounded throughput-and-variance calibration; do not present calibration as a powered hypothesis test. If the detectable effect exceeds the justified plausible effect, redesign rather than run the discrimination experiment. [OBS:prev/synthesis.md] [INFER]

### Known-answer checks

Use deterministic synthetic fixtures with planted zero, rescue-only, and preservation-only contrasts. Verify that retry tokens change utility but not correctness, that empty conditional denominators return undefined, and that injected prerequisite failure blocks dependent execution even when stale passing artifacts exist. These fixtures test the instrument, not expected model behavior. [INFER]

### Consequences

A resolved nonzero validated contrast would motivate S2 analysis of the surviving rescue/preservation pattern; a precise near-zero contrast would prioritize execution confounding. Wide intervals mean **imprecise**, while missing required provenance or costs mean **infeasible**. Pilot outcomes leave claim statuses unchanged; empirical promotion or falsification requires the subsequent confirmation and audit process. [INFER]

This does not revive **G-0006 (the retired adoption-only or hint-closeness explanation)**: no qualifying held-out calibration evidence was supplied. [OBS:knowledge/graveyard.jsonl]

## 2. Paired evaluation-distortion diagnostic on the fresh panel

**Rank: second; companion to proposal 1.** This targets **C-0048 (grading and omitted costs inflate apparent headroom)** without attempting to recover historical retry records that no longer exist. [OBS:knowledge/claims.jsonl] [OBS:experiment/exec_stdout.md]

### Measurements and predictions

For a frozen arm \(\pi\) and baseline \(b\), let \(e\) denote recorded minus validated correctness and \(m\) denote omitted thousands of tokens. Then
\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
\]
The existence of defects does not determine this expression’s sign. [INFER]

| Competing explanation | Prediction |
|---|---|
| Differential distortion explains the apparent advantage. | Signed correction removes the advantage or useful-effect margin. |
| Defects exist but do not explain the advantage. | Corrected bounds retain the advantage despite detected defects. |
| Validation is insufficient. | Bounds span both explanations; the result remains unresolved. |

These predictions distinguish distortion of a contrast from the mere presence of grading errors. [INFER]

### Smallest setup, sanity check, and cost

Reuse proposal 1’s complete logs. Claude audits specifications, gold answers, and outputs offline, blinded to arm identity, with sampling from both concordant and discordant outcomes and known inclusion probabilities. Preserve unresolved judgments and use population-weighted correction bounds; recompute hindsight selections after correction rather than correcting only the originally selected winner. [INFER]

Use planted label swaps and deliberately omitted retry records as known-answer fixtures, excluded from scientific estimates. A sampled audit cannot validate every unaudited label; its uncertainty must enter the correction bounds. [INFER]

**Incremental generation cost: zero GPU-hours if proposal 1 is completed.** Human or model-assisted validation cost remains unknown and must be separately budgeted. The smallest adequate sample depends on the prespecified correction margin and attainable bound width; neither is established in the supplied record. [INFER]

### Consequences

If corrected bounds preserve a useful advantage, proceed to S2 with reduced concern about differential distortion. If correction removes it, repair evaluation before interpreting mechanisms. Crossing bounds mean imprecision, not falsification of distortion. Pilot findings do not change ledger statuses. [INFER]

## Scope and next stage

**C-0047 (useful acquisition information arrives after payment)** and **C-0059 (process failures predict rescue)** remain secondary questions. The fresh panel can preserve their required observations, but their partition-value and conditional-rescue endpoints need separate precision contracts. Neither should enlarge this primary comparison before that work is complete. [OBS:knowledge/claims.jsonl] [INFER]

The reinforcement-learning, selector-ceiling, shortcut-mode, and historical provenance-censoring questions remain with their existing threads. No experiment was run, no labels or measurements were produced, and no claim status changed.

## Why the top proposal beats the others

The matched intervention directly addresses a contrast that historical cross-tabs cannot identify, while its fresh traces also enable the evaluation diagnostic. The second proposal protects interpretation but cannot independently establish a conditioning effect. This ranking reflects expected scientific information, not measured information per GPU-hour: the complete generation cost and endpoint-specific precision remain the cheapest unresolved planning checks. [INFER]
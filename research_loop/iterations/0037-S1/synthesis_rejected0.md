Both candidates favor a fresh, matched comparison of hinted and fresh second attempts on Euler. The reviews retain that diagnostic but disagree about execution readiness; calibration details improve the design without establishing its precision or complete cost. This synthesis preserves the complementary diagnostics and removes unsupported conclusions, while leaving all claim statuses unchanged. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Primary question and comparison

The shared proposal belongs to **Part A, frozen-model inference in the standard no-check setting**. It addresses **C-0085 (unresolved hinted-versus-fresh behavior on Euler)** and **C-0088 (execution differences explain the historical hinted-versus-fresh contrast)** using gpt-oss-120b and the existing 170-problem Euler population. Offline correctness validation supplies no information to the answering model. [OBS:candidates/A.md] [OBS:candidates/B.md]

For each shared first attempt \(A_1\), generate:

- A fresh attempt \(F\), receiving the original problem.
- A hinted attempt \(H\), receiving the problem and the first submitted answer.

Match checkpoint, sampling settings, generation and tool limits, reader, backend, and reset-session conditions; freeze seeds and randomize branch order. Retain first attempts without submitted answers, but specify their hinted prompt before execution. Repeated attempts remain clustered within problems. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

Let \(Y_1,Y_H,Y_F\) denote specification-valid correctness, with missing final answers scored incorrect. Define first-attempt accuracy \(p=P(Y_1=1)\), rescue \(r_T=P(Y_T=1\mid Y_1=0)\), and breakage \(b_T=P(Y_T=0\mid Y_1=1)\). Both candidates use the exact decomposition

\[
\Delta a=E[Y_H-Y_F]=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

The decomposition separates rescue from preservation; it does not identify an adoption or termination mechanism. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

| Restricted explanation | Quantitative restriction | Discriminating observation |
|---|---|---|
| Pure execution confounding | Matched \(\Delta a=0\). | A sufficiently precise, validated nonzero contrast contradicts the restriction. |
| Preservation-only difference | \(r_H-r_F=0\). | A resolved rescue difference contradicts preservation-only behavior. |
| Rescue-only difference | \(b_F-b_H=0\). | A resolved preservation difference contradicts rescue-only behavior. |
| Evaluation distortion explains the recorded accuracy difference | Validated \(\Delta a=0\), despite a recorded difference. | Correction bounds retaining a nonzero contrast contradict that explanation. |

These restrictions can overlap. In particular, a zero overall contrast can conceal opposing rescue and preservation effects and does not establish execution confounding. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### Complete baselines, accounting, and traces

A raw hinted continuation is distinct from **Progressive-Hint Prompting (PHP)**, the complete baseline with its stopping, further rounds, and fallback behavior. The proposed measured comparators are **ONE**, which retains the first attempt; PHP; **adaptive self-consistency with two initial samples (ASC-2)**, including its third attempt on disagreement; **PROV2**, the existing execution-provenance selector; and **CONF-TAIL**, the existing tail-confidence selector. Exact implementations, ties, missing-signal behavior, and trajectories still require freezing. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

Report each complete arm’s accuracy and mean thousands of tokens, paired accuracy differences, and the accuracy–tokens trade-off. Also report

\[
U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok},
\]

charging every purchased stage and retry. Sharing physical generation does not make an arm’s purchased attempts free. [OBS:candidates/A.md] [OBS:candidates/B.md]

Retain complete tool inputs and outputs, call-level usage, available token log probabilities, finish reasons, truncation, submission status, documented failures, session lineage, and job outcomes. Missing metadata remains unknown. **E-0049 (the stored Euler acquisition diagnostic)** cannot supply the missing evidence: its registered failure and fully charged endpoints were withdrawn because outputs were censored and retry costs were never recorded. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/exec_stdout.md]

### Validation and interpretation

Audit specifications, gold answers, and grading before attributing differences to conditioning. Sample both concordant and discordant outcomes, retain inclusion probabilities and unresolved judgments, and propagate validation uncertainty into the reported contrast. A sampled audit does not validate every unaudited outcome. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Pilot observations do not promote claims. Missing required evidence means **infeasible**; an interval too wide to distinguish predictions means **imprecise**; **falsified** requires an adequately tested prediction to fail. [OBS:candidates/A.md] [OBS:reviews/R2.md]

## 2. Divergent

### A: Signed distortion and corrected hindsight selection

Candidate A’s evaluation companion targets **C-0048 (grading and omitted costs inflate apparent headroom)**. For fixed arm \(\pi\) and baseline \(b\), let \(e\) be recorded minus validated correctness and \(m\) omitted thousands of tokens:

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
\]

Defects alone do not determine the correction’s sign or whether it removes an advantage. Hindsight selections must be recomputed after correction rather than correcting only the originally selected winner. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The fresh-panel companion requires no additional generation, but validation cost, sample allocation, and the correction margin remain unspecified. Preserve population-weighted correction bounds and unresolved cases. If corrected bounds retain an advantage, differential distortion is constrained for that contrast; crossing bounds leave the question unresolved. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### B: Explicit calibration and dependence-aware precision

Candidate B proposes calibration on **40 randomly selected problems with two first attempts per problem**, followed conditionally by a larger panel. Let \(q\) be hinted/fresh correctness discordance, \(\rho\) the within-problem correlation of their differences, and \(m\) the number of shared first attempts per problem. Its planning approximation is

\[
\mathrm{MDE}_a
\approx
\frac{2.80}{\sqrt{170}}
\sqrt{\frac{q[1+(m-1)\rho]}{m}},
\]

where MDE means minimum detectable effect. These inputs are unknown for the proposed contrast. [OBS:candidates/B.md]

B’s illustrative values are planning assumptions, not observations:

| Assumed \(q\) | Assumed \(\rho\) | \(m=1\) | \(m=2\) | \(m=4\) |
|---|---:|---:|---:|---:|
| 0.30 | 0.3 | 11.8 points | 9.5 points | 8.1 points |
| 0.20 | 0.3 | 9.6 points | 7.8 points | 6.6 points |

All entries concern hinted-minus-fresh accuracy across 170 problem clusters. The first review reports checking the candidate’s arithmetic. [OBS:candidates/B.md] [OBS:reviews/R1.md]

Retain calibration as a design option, including an explicit stop-before-expansion outcome. Before execution, specify calibration reuse, repetition selection, uncertainty in \(q\) and \(\rho\), and endpoint-specific precision for rescue and preservation. The proposed six-percentage-point expansion gate remains an ungrounded practical target; it is neither a derived plausible effect nor an equivalence margin. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

B estimates approximately four million calibration tokens and seventeen million larger-panel tokens, assuming two first attempts per problem, approximately 4.5 generated attempts per first attempt, and approximately 11,000 tokens per generated attempt. Its corresponding 1–2 and 5–10 GPU-hour estimates depend on speculative throughput and incomplete serving-resource accounting. Preserve those figures as unverified candidate estimates, not proof that the experiment fits the 16 GPU-hour cap. [OBS:candidates/B.md] [SPEC]

### B: Descriptive failure and information-timing companions

**C-0059 (failure-associated rescue)** predicts that a fresh attempt rescues wrong first attempts at least ten accuracy percentage points more often after observable process failure than after a submitted wrong answer. Preserve B’s proposed failure-first classification and unknown-metadata category. The rescue association and the fully charged acquisition-value endpoint are separate; neither establishes a causal failure mechanism. [OBS:knowledge/claims.jsonl] [OBS:candidates/B.md] [OBS:reviews/R2.md]

For **C-0047 (useful acquisition information arrives after payment)**, retain B’s restricted partition diagnostic. With \(S\) indicating selection of the fresh attempt under the frozen shorter-attempt rule, and \(K_F\) its fully charged thousands of tokens,

\[
D=100S(Y_F-Y_1)-0.5K_F,\qquad
A(\mathcal P)=\sum_zP(z)\max(E[D\mid z],0).
\]

The proposed early partition crosses first-attempt failure kind with thirds of the first-attempt tail-confidence distribution; the late partition adds the fresh attempt’s failure kind. The restricted prediction is \(A_{\rm early}<2<A_{\rm late}\), in utility units. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl]

A low early ceiling restricts only policies measurable in that partition. It neither excludes richer first-attempt information nor demonstrates useful late information without the late endpoint. Partition construction, sparse-cell handling, and precision remain unresolved, so these are descriptive companions rather than independent confirmation experiments. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

### B: Historical grading audit

B proposes auditing **30 recorded-discordant and 30 concordant pairs** from **E-0035 (the stored hindsight-headroom analysis)**, using blinded, contribution-aware sampling with known inclusion probabilities. Its estimate is zero generation GPU-hours and a few hours of labelling by Claude. [OBS:candidates/B.md]

Retain this as an optional, accuracy-only diagnostic. Historical retry costs cannot be recovered; defect-rate enrichment alone does not determine signed headroom correction. **C-0094 (grading errors flip apparent within-pair trace signals)** is related but does not automatically become a hypothesis about the raw hinted-versus-fresh contrast. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:experiment/exec_stdout.md]

### Retained instrument checks

The merged design retains:

- Synthetic zero, rescue-only, and preservation-only contrasts; B’s proposed nonzero fixtures plant eight-percentage-point effects. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Deterministic checks that the hinted prompt contains exactly the parsed first answer and the fresh prompt equals the original prompt; no-answer behavior still needs specification. [OBS:candidates/B.md] [OBS:reviews/R2.md]
- Reconciliation on twenty attempts between summed call-level tokens and corresponding vLLM counters, including retries. [OBS:candidates/B.md]
- Retry costs changing utility without changing correctness; empty conditional denominators returning undefined. [OBS:candidates/A.md]
- Run-bound prerequisite checks that reject stale passing artifacts after an injected failure. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Five blinded planted label swaps for the historical audit, excluded from estimates; and planted fifteen-percentage-point rescue and three-utility-unit ceiling fixtures for the secondary analyses. [OBS:candidates/B.md]

## 3. Conflicts

| Unresolved disagreement | Cheapest resolving action and cost |
|---|---|
| A leaves complete cost unknown; B considers its speculative estimates sufficient to fit the cap. | Freeze all baseline branches, retry limits, serving GPU allocation, and stopping limits. This requires zero generation GPU-hours; analyst time is unspecified. Measure throughput only under a separately bounded calibration contract. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A considers precision unresolved; B proposes a six-point expansion gate. | Specify a justified effect target and equivalence margin, then assess clustered precision and calibration uncertainty. Planning requires zero generation GPU-hours; any necessary calibration remains uncosted. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A treats near-zero results cautiously; B attributes them to execution confounding and dismisses hint conditioning. | Examine validated rescue and preservation components alongside complete-baseline results. This adds no generation to a completed panel, but endpoint-specific precision is required. [OBS:reviews/R2.md] |
| A defers acquisition diagnostics; B treats their outcomes as settling broad claims. | Freeze the restricted information partitions and independently assess rescue and ceiling precision. Design work requires zero generation GPU-hours; additional sampling cost is unknown. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| The first review prefers B’s concrete planning; the second prefers A’s narrower interpretation. | Review one completed pilot contract covering baseline behavior, no-answer prompts, validation, budget, and calibration transition. Reviewer preference itself supplies no empirical evidence. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |

## 4. Dropped

| Removed conclusion or execution claim | Review reason |
|---|---|
| A zero raw contrast proves that the historical complete-PHP gain was an execution artifact. | Fatal inference error: different estimands and possible cancellation between conditional effects. [OBS:reviews/R2.md] |
| Pure execution confounding necessarily predicts equal rescue, preservation, and submission rates separately. | The ledger’s average-zero restriction does not entail these stronger restrictions. [OBS:reviews/R2.md] |
| Preservation establishes adoption, or submission-associated rescue establishes a termination mechanism. | Associations do not identify those mechanisms; a cheaper selector’s benefit is also unproven. [OBS:reviews/R2.md] |
| A low early partition ceiling excludes useful pre-purchase gates generally. | Fatal scope error: the ceiling bounds only the frozen partition and requires a useful late endpoint to support the restricted timing explanation. [OBS:reviews/R2.md] |
| Equal defect rates or retained accuracy headroom falsify total utility distortion. | Fatal decision rule: defect direction matters, and historical costs remain missing. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Historical PHP-versus-ONE gains justify the hinted-versus-fresh effect target. | Comparator mismatch; the six-point target remains provisional. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| Complete precision and budget gaps are already closed. | Neither candidate supplies the full operational contract; throughput estimates do not establish GPU-hour feasibility. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| An exact recount can recover historical retry costs. | Those records were never retained. [OBS:experiment/exec_stdout.md] |
| Pilot outcomes directly support, refute, or settle ledger hypotheses. | Pilot findings remain descriptive pending confirmation and audit. [OBS:reviews/R2.md] |

**G-0006 (the retired adoption-only or hint-closeness explanation)** remains unrevived: no evidence satisfying its held-out calibration condition was supplied. Retaining answer-equality measurements does not revive that mechanism. [OBS:knowledge/graveyard.jsonl] [OBS:candidates/A.md]

## 5. Ranked shortlist

1. **Matched hinted-versus-fresh Euler panel, preceded by bounded calibration:** highest scientific priority because it directly changes conditioning under matched execution and supplies complete prospective traces. Its information gain per GPU-hour remains conditional on a valid budget. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Signed evaluation-distortion companion:** protects interpretation using complete fresh logs, with the historical accuracy-only audit retained as a narrower option. Incremental generation is zero after the panel; validation cost and precision remain unresolved. [OBS:candidates/A.md] [OBS:candidates/B.md]
3. **Failure-rescue and information-timing companions:** reuse the panel without additional generation but remain descriptive until their separate denominators, partitions, and precision contracts are fixed. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The top proposal outranks the companions because matched prospective generation can test the conditioning contrast that incomplete historical records cannot resolve. This is a conditional scientific ranking, not an established numerical efficiency ranking. [INFER]

```concept
flowchart LR
  P[Euler problem] --> A[Shared first attempt]
  P --> F[Fresh second attempt]
  P --> H["First-answer hint (changed)"]
  A --> H
  A --> B[Complete baseline branches]
  F --> B
  H --> B
  F --> L[Full traces and all token costs]
  H --> L
  B --> L
  L --> V[Offline validation]
  V --> R[Paired accuracy and token comparison]
```

## 6. Knowledge updates

No claims, references, or graveyard entries are added, and no claim status changes. No measurements or labels were produced. [INFER]

**No executable preregistration is emitted.** Both reviews identify missing operational specifications; inserting them through synthesis would create a new design rather than faithfully merge the reviewed candidates. The calibration proposal remains a candidate requiring a fixed budget, baseline trajectories, no-answer behavior, validation contract, and transition rule. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

The fresh panel may provide prospective data to the reinforcement-learning, selector-ceiling, shortcut-mode, and provenance-censoring threads. It does not replace their historical populations or authorize duplicate analyses. [OBS:candidates/A.md] [OBS:candidates/B.md]

~~~brief
**What changed.** Both models retained the matched Euler comparison, and review clarified which calibration details are useful and which proposed conclusions exceed the evidence.

**Question.** Does showing the first answer change a second attempt’s correctness under matched execution, through rescue of wrong answers or preservation of correct ones?

**Result.** The leading diagnostic compares fresh and hinted continuations from shared first attempts, keeps complete traces, and measures complete baselines on accuracy and tokens. No experiment was run or queued.

**Why we think so.** The design rests on reasoning. The execution and audit records for E-0049 (the stored Euler acquisition diagnostic) document missing retry costs and censored outputs, preventing its registered conclusions. The proposed precision and throughput figures remain assumptions.

**What would prove it wrong.** A precise, validated nonzero matched contrast would contradict pure execution confounding. A zero average alone would not establish confounding, because rescue and preservation could cancel. Correctness validation could also remove a recorded difference.

**Disagreements.** The reviews differ on readiness. Complete GPU cost, the expansion threshold, and precision for secondary diagnostics remain unresolved.

**Next.** Claude should complete one bounded calibration contract with frozen baseline trajectories, no-answer handling, validation, and stopping rules. Design review requires zero generation GPU-hours. We do not know the complete generation cost yet; the cheapest check is a full trajectory and serving-resource budget before calibration.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Matched Euler diagnostic pending specification

Status: Blocked; not executable. No experiment is authorized, run, or queued. All claim statuses remain unchanged.

## Proposed comparison
Part A: frozen gpt-oss-120b inference on the existing 170-problem Euler population in the standard no-check setting. Compare hinted and fresh second attempts from shared first attempts under matched execution. Correctness validation remains offline.

Primary contrast:
Δa = E[Y_H − Y_F] = (1 − p)(r_H − r_F) + p(b_F − b_H).

Missing final answers count as incorrect. Repeated attempts remain clustered within problems. A zero overall contrast does not establish execution confounding because rescue and preservation effects may cancel.

## Required specifications before execution
- Freeze checkpoint, sampling, seeds, branch-order randomization, generation and tool limits, reader, backend, and session resets.
- Specify hinted prompts for first attempts without submitted answers.
- Freeze complete ONE, PHP, ASC-2, PROV2, and CONF-TAIL trajectories, including stopping, ties, fallback, missing signals, and retries.
- Establish a bounded calibration budget and complete serving-resource accounting before assessing feasibility under the proposed 16 GPU-hour cap.
- Specify calibration reuse, repetition selection, expansion and stopping rules, justified effect targets, and endpoint-specific clustered precision.
- Freeze validation sampling, inclusion probabilities, unresolved-case handling, and propagation of validation uncertainty.
- Require complete tool traces, call-level usage, retry costs, session lineage, and run-bound instrument checks.

## Reporting and interpretation
Report accuracy, mean thousands of tokens, paired contrasts, and U = 100 × accuracy − 0.5 × ktok, charging every purchased stage and retry.

Retain signed evaluation-distortion analysis as a companion. Failure-rescue and restricted information-timing analyses remain descriptive until their separate specifications and precision requirements are fixed. Historical audits are accuracy-only because missing retry costs cannot be recovered.

The proposed 40-problem calibration with two first attempts per problem remains a design option. Its six-percentage-point expansion target and token/GPU-hour estimates are unverified; they do not establish precision or feasibility.

Missing required evidence means infeasible; insufficient precision means imprecise. Pilot outcomes do not change claim statuses. No executable preregistration is established until the operational contract is completed and reviewed.
~~~

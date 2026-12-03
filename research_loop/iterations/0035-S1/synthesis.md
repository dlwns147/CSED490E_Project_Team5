The candidates converge on a fresh, fully logged Euler comparison of hinted and fresh second attempts, sharing the same first attempt. The reviews preserve that scientific question but disagree about whether the proposed power and cost assumptions justify execution. This synthesis retains the complementary diagnostics and validation checks, but emits no preregistration because neither reviewed design is run-ready; no new measurement or claim-status change is made. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

**The main question concerns Part A—inference with a frozen model—in the standard no-check setting.** Both candidates propose using the existing 170-problem Project Euler population and gpt-oss-120b to investigate **C-0085 (the unresolved Euler hint-conditioning contrast)** and **C-0088 (execution confounding explains that contrast)**. Correctness validation happens offline and supplies no information to the answering model. [OBS:candidates/A.md] [OBS:candidates/B.md]

For each newly generated first attempt, generate a fresh second attempt from the original problem and a hinted second attempt receiving the first answer. Match the checkpoint, sampling configuration, generation and tool limits, reader, backend, and reset-session conditions; freeze seed assignment and randomize execution order. Repeated attempts within a problem remain clustered observations, not independent population replications. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

**The historical stored panel cannot settle the proposed contrast.** **E-0049 (the stored Euler acquisition diagnostic)** was withdrawn as infeasible for its registered failure and fully charged endpoints because outputs were censored and retry costs were not retained. Its report still contains validity language inconsistent with that withdrawal; the audit requests an authoritative correction and stronger execution guards before pipeline reuse. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

Both candidates retain the following requirements:

- Report paired accuracy differences and each arm’s accuracy–tokens trade-off, with utility \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{ktok}\) as a secondary summary; `ktok` means thousands of fully charged tokens. Charge every purchased stage, including failed retries. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Retain full tool inputs and outputs, token records and available log probabilities, finish reasons, truncation, submissions, failure kinds, session lineage, backend configuration, and job outcomes. Missing metadata remains unknown. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Audit the grader, gold answers, and specification before attributing an advantage to hint conditioning. Include concordant as well as discordant outcomes and preserve unresolved judgments. [OBS:candidates/A.md] [OBS:candidates/B.md]
- Use paired, whole-problem resampling and endpoint-specific precision planning. A wide confidence interval is imprecision; missing required evidence is infeasibility. Neither is falsification. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Agreement identifies the shared design, not evidence that hint conditioning improves performance. [INFER]

## 2. Divergent

### A: Separate conditional generation from complete baseline behavior

Candidate A distinguishes raw second-attempt correctness from the final answer returned by a deployed baseline. Missing second answers count as incorrect for the raw comparison. Full **Progressive-Hint Prompting (PHP)** may generate another hinted round, stop on consecutive agreement, and fall back to an earlier answer; both reviews corroborate this implementation distinction. A single hinted continuation must therefore not be labelled the full PHP baseline. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The retained comparator set is:

| Arm | Meaning and required treatment |
|---|---|
| ONE | Keep the shared first attempt. |
| PHP | Execute the complete existing hinted stopping and fallback rule, including any additional round. |
| ASC-2 | Execute agreement-based continuation, including a third fresh attempt when its rule requires one. |
| ALWAYS-SHORTER(A1,F) | Purchase the fresh second attempt and retain the attempt with fewer generated tokens; freeze tie handling. |
| PROV2 | Use the existing execution-provenance selector, based on answer support in the attempt’s own code output. |
| CONF-TAIL | Use the existing tail-confidence selector. |

These are proposed paired measurements, not newly obtained baseline results. Exact selector implementations, tie rules, unavailable-signal behavior, and trajectory requirements must be frozen before execution. Shared generation reduces physical work but does not remove an arm’s accounting obligation. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

Candidate A also supplies an exact decomposition. Let \(Y_1\) be first-attempt correctness, \(Y_H,Y_F\) raw hinted and fresh second-attempt correctness, \(p=P(Y_1=1)\), \(r_T=P(Y_T=1\mid Y_1=0)\), and \(b_T=P(Y_T=0\mid Y_1=1)\). Then

\[
\Delta a=E[Y_H-Y_F]=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

The terms separate rescue of wrong first attempts from preservation of correct first attempts; they do not identify a causal adoption mechanism. [OBS:candidates/A.md] [INFER]

| Restricted explanation | Prediction | Contradicting observation |
|---|---|---|
| Pure execution confounding | The matched raw contrast is zero. | A sufficiently precise, validated contrast excludes zero. |
| Preservation only | \(r_H-r_F=0\). | A resolved nonzero rescue contribution. |
| Rescue only | \(b_F-b_H=0\). | A resolved nonzero preservation contribution. |
| Grading distortion explains an accuracy advantage | Correctness validation removes the advantage. | Correction bounds retain a positive accuracy contrast. |
| Grading and accounting explain a utility advantage | Full correction removes the utility advantage. | Correction bounds retain positive utility. |

These are diagnostic restrictions; rescue, preservation, and distortion can coexist. Cost correction can change utility but cannot change accuracy. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### A: Signed distortion and execution checks

For fixed hinted-minus-fresh arm definitions, let \(e_T\) be recorded minus validated correctness and \(m_T\) omitted thousands of tokens. Candidate A retains

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

The correction’s sign must be measured rather than inferred from the existence of defects. For hindsight headroom, selections must be recomputed after correction. Unresolved labels or costs require bounds. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl]

Retain synthetic fixtures for zero contrast, rescue-only and preservation-only differences, retry tokens affecting utility but not accuracy, and empty conditional denominators returning undefined. Also retain a prerequisite-failure test that blocks downstream execution even when stale passing artifacts exist; inputs and prerequisites must be bound to the frozen run identity. [OBS:candidates/A.md] [OBS:reviews/R2.md]

### B: Repeated attempts and explicit calibration

Candidate B proposes four shared first attempts per problem, compared with A’s one. Its quoted planning range—minimum detectable effect of approximately 5.4–7.5 accuracy percentage points for hinted minus fresh across 170 problems—is speculative, not measured. The reviews require accounting for correlation among the four within-problem contrasts before relying on that range. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Retain B’s proposed 40-problem calibration block as a design option for estimating paired variability and throughput, conditional on a separately fixed budget and interpretation. It does not retroactively establish prospective power for the discrimination experiment. [OBS:candidates/B.md] [OBS:reviews/R2.md]

**Retain the token-accounting sanity check:** on 20 attempts, summed call-level tokens must reconcile exactly with the corresponding vLLM usage counters under the same accounting scope, including retries. Missing counters or reconciliation failures must remain explicit. [OBS:candidates/B.md] [OBS:check_feedback.md]

### B: Conditional grading audit

Candidate B proposes an offline audit of **C-0048 (grading and cost distortion inflates apparent headroom)** using **E-0035 (the stored hindsight-headroom analysis)**: 30 recorded-discordant pairs and 30 concordant pairs, with contribution-aware sampling. This remains a conditional zero-GPU companion diagnostic, estimated by B to require a few hours of labelling. [OBS:candidates/B.md]

Before execution, specify inclusion probabilities, population weights, independent gold/specification validation, and treatment of unresolved cases. Pairs with zero recorded contribution cannot be excluded merely because correction might make their contribution positive. The historical retry-cost component is unrecoverable, so a grading audit alone cannot establish fully corrected utility headroom. [OBS:reviews/R2.md] [OBS:experiment/exec_stdout.md]

**Retain the labeller sanity check:** five planted pairs with deliberately swapped labels must be flagged by the blinded validation procedure. The fixture checks the audit instrument and is excluded from scientific estimates. [OBS:candidates/B.md] [OBS:check_feedback.md]

### B: Secondary diagnostics retained for later specification

**C-0059 (failure-associated rescue)** predicts a fresh-second-attempt rescue rate at least 10 percentage points higher after documented process failure than after submitted wrong answers. The separate acquisition-value prediction concerns a ceiling above 2 utility units over ONE. Failure takes precedence over submission, unknown metadata remains unknown, and each endpoint needs its own precision assessment. [OBS:knowledge/claims.jsonl]

**C-0047 (decision-relevant information arrives after acquisition)** retains B’s proposed nested information partitions: first-attempt failure and confidence information, then refinement with second-attempt information. For a frozen selector, let \(S\) indicate choosing the second attempt, \(K_2\) its fully charged cost in thousands of tokens, and

\[
D=100S(Y_2-Y_1)-0.5K_2,\qquad
A(\mathcal P)=E[\max(E[D\mid\mathcal P],0)].
\]

The proposed crossing \(A_{\mathrm{early}}<2<A_{\mathrm{late}}\) requires a frozen partition estimator, sparse-cell rules, and uncertainty for the nonlinear positive-part quantity. Late information is retrospective and does not itself establish a deployable acquisition policy. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [OBS:reviews/R2.md]

**C-0086 (difficulty-dependent shorter-is-right accuracy)** remains an optional zero-GPU diagnostic on stored Euler and MathConstruct attempts. Both evaluated attempts must be excluded from their difficulty estimate. B’s slope threshold and planted-slope fixture remain provisional because the slope scale and precision calculation are unspecified. [OBS:candidates/B.md] [OBS:reviews/R2.md]

## 3. Conflicts

| Conflict | Cheapest resolving action and cost |
|---|---|
| A proposes one first attempt per problem; B proposes four to reduce variance. | Claude supplies endpoint-specific variance sensitivity, including within-problem correlation, and complete trajectory costs. This planning requires no generation GPU-hours; analyst time is unspecified. If measurements are needed, separately cost B’s calibration block. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A leaves generation cost unknown under a proposed 16 GPU-hour ceiling; B estimates 2–4 GPU-hours under a 12 GPU-hour cap. | Freeze serving GPU count and budget all PHP/ASC-2 branches, retries, logging, and calibration. B’s estimate covers roughly 21 million core-panel tokens under speculative throughput and is not a complete budget. Read-only planning costs zero generation GPU-hours; calibration cost remains unknown. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md] |
| R1 prefers B’s concrete planning; R2 prefers A’s narrower estimand and identifies fatal inference defects in B. | Complete the baseline contract and endpoint-specific power justification, then repeat pre-flight review. Neither reviewer preference resolves the scientific question. This review needs zero generation GPU-hours; duration is unspecified. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A defers failure-rescue and information-timing decisions; B makes them panel endpoints. | Specify their denominators, partitions, uncertainty, and detectable effects before deciding endpoint status. Design work costs zero generation GPU-hours; any additional required observations must be separately budgeted. [OBS:candidates/A.md] [OBS:candidates/B.md] |

The historical approximately 7.6-percentage-point gain was full PHP versus ONE on one 170-problem seed panel. It is not a justified effect-size prior for raw hinted-second versus fresh-second correctness. The proposed equivalence band of ±2 percentage points also remains provisional. [OBS:reviews/R2.md] [OBS:knowledge/claims.jsonl]

## 4. Dropped

| Item removed from executable conclusions | Review reason |
|---|---|
| Calling one hinted continuation “PHP.” | Fatal comparator mismatch: the complete baseline includes additional stopping and fallback behavior. [OBS:reviews/R2.md] |
| Claiming the panel is already powered using historical PHP-versus-ONE improvement. | Fatal power justification: the historical and proposed contrasts differ. [OBS:reviews/R2.md] |
| Declaring distortion falsified whenever an audit fails to remove the margin. | Fatal decision rule: incomplete costs or crossing bounds leave the question unresolved. [OBS:reviews/R2.md] |
| Claiming the outcome table uniquely separates all explanations. | Unrestricted cells permit overlapping explanations. [OBS:reviews/R2.md] |
| Automatically declaring fewer than 30 failures infeasible. | A defined contrast with a small denominator may be imprecise; an empty denominator is undefined. [OBS:reviews/R2.md] |
| Requiring near-total adoption of gold hints as a harness test. | Model behavior is not a known-answer instrument check. Retain deterministic prompt-construction and grading fixtures; any gold-hint generation is a separately labelled offline diagnostic outside the no-check result. [OBS:reviews/R2.md] |
| Promoting or refuting claims directly from pilot outcomes. | Pilot reporting does not authorize scientific status changes. [OBS:reviews/R2.md] |
| Allocating preservation to C-0089. | That identifier already denotes a calls-and-confidence hypothesis. No new claim is added here. [OBS:reviews/R1.md] |
| Saying fresh logs replace historical populations studied by other threads. | Prospective observations cannot repair missing historical evidence. [OBS:reviews/R2.md] |
| Random-number-hint mechanism extension. | **G-0006 (retired adoption-only or closeness-based hint mechanism)** has no demonstrated satisfaction of its held-out calibration revival condition. [OBS:knowledge/graveyard.jsonl] |
| An unfinished preregistration block. | The checker explicitly rejects a non-runnable registration that could occupy the queue. Readiness is recorded in prose only. [OBS:check_feedback.md] |

## 5. Ranked shortlist

1. **Matched hinted-versus-fresh Euler panel:** highest proposed scientific priority because it manipulates the unresolved conditioning difference directly; information gain per GPU-hour remains conditional on a complete cost and precision contract. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Conditional grading audit:** zero generation GPU-hours and protects attribution, but unrecoverable historical costs prevent a complete utility-distortion conclusion. [OBS:candidates/B.md] [OBS:reviews/R2.md]
3. **Difficulty-stratified shorter-is-right diagnostic:** zero generation GPU-hours, but lower priority because it reuses limited stored data and still needs leakage-free difficulty estimation and a defined slope endpoint. [OBS:candidates/B.md] [OBS:reviews/R2.md]

The first proposal outranks the others because fresh matched generation can address the execution-confounding question that additional historical cross-tabs cannot resolve. This is a conditional ranking, not a measured efficiency comparison. [INFER]

```concept
flowchart LR
  P[Euler problem] --> A[Shared first attempt]
  P --> F[Fresh second attempt]
  A --> H["Hinted second attempt (changed)"]
  P --> H
  A --> B[Complete baseline branches]
  F --> B
  H --> B
  F --> L[Full traces and token accounting]
  H --> L
  B --> L
  L --> V[Offline validation]
  V --> R[Paired accuracy and token comparison]
```

## 6. Knowledge updates

No claims are added, promoted, refuted, parked, or killed. No references or graveyard entries are added, and no preregistration or queue operation is emitted. The three proposals remain design-stage candidates; recording their missing specifications does not create runnable experiments. [OBS:check_feedback.md] [INFER]

The fresh panel could inform the separate selector-ceiling and provenance-censoring threads prospectively, without replacing their historical populations. Reinforcement-learning rewards and confident-shortcut mechanisms remain with their existing threads. [OBS:candidates/A.md] [OBS:reviews/R2.md]

~~~brief
**What changed.** Both models converged on a matched Euler diagnostic, while review clarified that raw hint effects must be separated from complete baseline behavior and that execution readiness remains unresolved.

**Question.** Does showing a first answer change a second attempt’s correctness when execution conditions are matched, and does any difference come from rescuing wrong answers or preserving correct ones?

**Result.** The leading proposal shares each first attempt between fresh and hinted continuations, retains full logs, and measures complete baselines on accuracy and tokens. No experiment was run or queued.

**Why we think so.** This is design reasoning, not a new empirical finding. The execution and audit records for E-0049 (the stored Euler acquisition diagnostic) show that missing retry costs and censored outputs prevent its registered conclusions.

**What would prove it wrong.** A precise, validated zero contrast would undermine a meaningful hint-conditioning effect. A surviving matched difference would contradict pure execution confounding.

**Disagreements.** The models differ on one versus four first attempts per problem and on including additional diagnostics. The reviews disagree about readiness; the proposed power and cost estimates remain assumptions.

**Next.** Claude should complete the trajectory budget, endpoint-specific precision planning, and validation contract. Paper planning requires zero generation GPU-hours. We do not know the complete generation cost yet; the cheapest next check is to budget all baseline branches before considering a bounded throughput calibration.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Matched Euler hint comparison deferred

Status: deferred; not executable or authorized for queue submission.

No experiment is registered, run, or queued. No claim status changes are made.

The leading design compares raw hinted and fresh second-attempt correctness using shared first attempts on the 170-problem Euler population with frozen gpt-oss-120b under matched execution conditions. Correctness validation is offline and supplies no information to the answering model.

Execution remains blocked pending:
- Selection of one versus four first attempts per problem and endpoint-specific precision planning that accounts for within-problem dependence.
- A complete trajectory budget covering full PHP and ASC-2 behavior, retries, logging, serving GPU count, and any calibration.
- Frozen selector implementations, tie rules, missing-signal handling, seeds, execution order, and baseline stopping and fallback rules.
- Full-trace retention, fully charged token accounting, independent correctness validation, unresolved-case bounds, and run-bound prerequisite guards.

Report paired accuracy and fully charged tokens; retain utility U = 100 × accuracy − 0.5 × ktok as secondary. Separate raw hinted continuation from the complete PHP baseline. Resample whole problems.

Historical PHP-versus-ONE improvement does not establish power for hinted-versus-fresh correctness. Proposed detectable effects, equivalence margins, and generation costs remain unvalidated. Imprecision and missing evidence do not constitute falsification.

The next action is zero-generation-GPU planning of complete trajectory costs and endpoint-specific precision, followed by pre-flight review. Any calibration requires a separately fixed budget and interpretation. Conditional grading and difficulty diagnostics remain design-stage proposals.
~~~

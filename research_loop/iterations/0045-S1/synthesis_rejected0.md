The candidates converge on a fresh, matched Euler comparison, but disagree about whether answer matching should replace accuracy as its main endpoint. The synthesis retains their shared design and surviving diagnostics while preserving the unresolved endpoint and admission disputes. No new measurement establishes power, runtime, or a mechanism, so the registration below remains deferred rather than being represented as executable. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

## 1. Convergent

### Research question and scope

The shared targets are:

- **C-0085 (hinted versus fresh Euler attempts):** whether conditioning a second attempt on the first answer changes correctness, answer preservation, rescue, or submission.
- **C-0088 (execution confounding):** whether the historical accuracy difference disappears under matched generation conditions and common evaluation.
- **C-0048 (evaluation and accounting distortion):** whether grading errors and omitted costs inflate apparent useful headroom, particularly after hindsight selection. [OBS:knowledge/claims.jsonl]

Both candidates retain a **Part A diagnostic in the standard no-check setting**: generation receives only the problem and, in the hinted condition, the first answer. Correctness judgments remain offline and never select an answer during generation. The comparison is diagnostic preparation for a methods result, not itself a proposed answering method. [OBS:candidates/A.md] [OBS:candidates/B.md]

Both propose freshly generated hinted and unhinted second attempts, reset sessions, matched model and serving conditions, randomized branch order, common answer readers, and complete logging. They differ over whether the first attempt should also be newly generated. [OBS:candidates/A.md] [OBS:candidates/B.md]

### What the historical evidence establishes

**E-0049 (the stored Euler acquisition diagnostic)** cannot supply validated failure-partition or fully charged endpoints: retained tool outputs were truncated, and failed retry costs were not recorded. Its executor withdrew those endpoints, while the retained machine-readable report still contains conflicting validity language. Neither the historical baseline summaries nor the withdrawn endpoints establish prospective power for this experiment. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md] [OBS:experiment/results/report.json]

The previous synthesis records inconsistent submission requirements and omitted failed-retry costs. Those records justify prospective reader and accounting checks; they do not establish the sign or size of distortion in the hinted-minus-fresh comparison. This synthesis did not independently inspect the external producer files. [OBS:prev/synthesis.md] [INFER]

### Shared reporting and interpretation

Report accuracy and fully charged tokens together, paired differences, and the accuracy–tokens trade-off. Also report secondary utility

\[
U=100\,\mathrm{acc}-0.5\,\mathrm{ktok},
\]

where accuracy is a fraction and `ktok` is charged tokens in thousands, plus active parameters × processed tokens as the requested compute proxy. Every purchased stage and consumed failed or retried call must be included under one declared accounting convention. [OBS:candidates/A.md] [OBS:candidates/B.md]

A single hinted interaction is not complete **Progressive-Hint Prompting (PHP)**. The verified paper describes repeated interactions using previous answers as hints; it does not validate this project’s historical implementation or cost accounting. [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

Both candidates require offline evaluation checks before attributing an advantage. Missing metadata, unresolved gold answers, and incomplete accounting remain explicit uncertainties rather than being silently treated as valid observations. Pilot outcomes do not automatically promote or refute claims. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 2. Divergent contributions retained

### A — answer matching as a narrower behavioral diagnostic

Let the first-attempt strata be:

- \(C\): a parsable answer was submitted and is correct;
- \(W\): a parsable answer was submitted and is wrong;
- \(N\): no parsable answer was submitted.

For hinted branch \(H\), fresh branch \(F\), and first answer \(A_1\), retain

\[
\Delta m_W
=P(\operatorname{answer}_H=A_1\mid W)
-P(\operatorname{answer}_F=A_1\mid W).
\]

This measures whether a hint changes repetition of a wrong first answer. Both reviews recognize its behavioral value, but it does not directly test C-0088’s zero-population-accuracy prediction. Correcting gold labels can change membership in \(W\), so the conditional endpoint is not grading-invariant. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [INFER]

A’s proposed mixture restrictions are retained as the mathematical content of its disputed explanation. If an attempt copies the first answer with probability \(\alpha\), otherwise following the fresh conditional answer law, then

\[
m_z^H=\alpha+(1-\alpha)m_z^F,\qquad
\Delta_C=\alpha(1-f_C),\qquad
\Delta_W=-\alpha f_W,
\]

where \(f_z=P(Y_F=1\mid z)\). These are conditional model implications, not evidence of copying. The stronger population cancellation formula additionally requires a shared per-problem generation law and the stated submission model; historical-to-current transport cannot be assumed while execution drift is under investigation. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [INFER]

The proposed signatures remain distinguishable descriptions:

| Proposed explanation | Conditional signature |
|---|---|
| Unchanged answer distribution | Answer-match, accuracy, and submission contrasts are zero. |
| Common copying mixture | Matching increases, with positive accuracy change in \(C\) and negative change in \(W\) under the restrictions above. |
| Selective preservation | The correct-first-answer stratum exceeds the common-mixture prediction; the excess need not be large. |
| Exclusion of a wrong first answer | Matching decreases in \(W\), accompanied by positive accuracy change there. |
| Additional submission channel | Submission exceeds the mixture prediction \(\alpha+(1-\alpha)\sigma_F\), where \(\sigma_F\) is fresh submission probability. |

These signatures do not uniquely identify internal reasoning mechanisms. No adoption-mixture claim is revived or registered by retaining this account of A’s proposal. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:knowledge/graveyard.jsonl] [INFER]

A’s surviving instrument checks are answer-equality versus correctness consistency within \(C\), planted estimator panels, and separating model fitting from evaluation across problems. A fixed held-out error threshold is not retained as a validated decision rule. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

### B — fresh first attempts and missing-answer coverage

B generates the first attempt prospectively, then purchases both reset-session branches. This permits contemporaneous comparisons of retaining the first attempt, purchasing the fresh branch, and purchasing the hinted branch with the first-attempt cost charged to both branch procedures. Both reviews identify this as an improvement over presenting historical first-attempt costs as fully comparable. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

B retains \(N\) using the existing hint template’s literal `unknown` substitution, as reported in the candidates and reviews. The resulting population estimand is the effect of the **complete hint template**, including its missing-answer behavior. The answer-bearing and `unknown` strata must be reported separately; their pooled contrast does not isolate answer content. [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

### B — rescue, preservation, and signed corrections

Let \(Y_1,Y_H,Y_F\) denote correctness under the common submission-required endpoint. With

\[
p=P(Y_1=1),\quad
r_T=P(Y_T=1\mid Y_1=0),\quad
b_T=P(Y_T=0\mid Y_1=1),
\]

the population contrast satisfies

\[
\Delta a
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

This separates rescue and preservation outcomes without identifying an internal mechanism. Opposing components can cancel, so a zero pooled difference does not establish execution confounding or absence of behavioral effects. [OBS:candidates/B.md] [INFER]

For recorded-minus-valid correctness error \(e_T\) and omitted cost \(m_T\), in thousands of tokens,

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{valid}}
=100E[e_H-e_F]+0.5E[m_H-m_F].
\]

The correction’s sign matters. This identity concerns fixed procedures; testing C-0048’s broader hindsight-selection hypothesis additionally requires recomputing the selected choices after correction. [OBS:candidates/B.md] [OBS:knowledge/claims.jsonl] [INFER]

B also contributes deterministic cancellation fixtures, failed-call accounting fixtures, and a prerequisite-failure test that rejects stale passing artifacts. [OBS:candidates/B.md]

### A — bounded evaluation and historical descriptions

A’s census survives as a proposed comparison of all **170 Euler problem statements and answer-format conventions**, not as a mathematical validation of every gold answer. Its proposed cost is **zero GPU-hours and approximately 4–6 labeling hours**, an unmeasured estimate. Five blinded statement mutations, with at least four detected, are its proposed sanity check. An unresolved gold answer must remain unresolved. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

A’s historical PHP decomposition survives only as a low-priority description of where recorded changes occur across \(C,W,N\). Its proposed cost is **zero GPU-hours and under one CPU-hour**, conditional on suitable final-answer fields being available. It cannot distinguish execution drift from hint effects, and a single-round mixture restriction cannot be used to falsify a multi-round procedure with fallback. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The missing-submission purchasing idea remains a handoff to **T02 (selector versus acquisition opportunity)** and **T05 (the inference-time accuracy–cost frontier)**, not a new method proposal here. Complete uncensored traces could also inform **T04 (provenance censoring)**, while submission findings could inform **T01 and T06 (reinforcement-learning reward studies)**. No additional thread is created. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 3. Conflicts and cheapest resolving actions

The reviews prefer different candidates and disagree about the severity of the admission failure. Their rankings are retained as disagreement, not combined into evidence. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Which endpoint deserves priority? | A prioritizes wrong-answer matching; B prioritizes population accuracy. Both reviews distinguish answer-distribution effects from C-0088’s actual accuracy prediction. | Claude prepares endpoint-specific operating-characteristic calculations tied to the different scientific decisions. Zero generation GPU-hours; CPU runtime is unknown. This must precede choosing the launch endpoint. |
| Is the accuracy design practically underpowered? | A and one review regard cancellation and variance as making the proposed accuracy design inadequate. B and the other review say compatible prospective variance has not been established. | Compare independent, dependent-repetition, and heterogeneous-effect planning scenarios. Historical calculations must disclose transport assumptions. Zero generation GPU-hours; no calculation is supplied here. |
| Does answer matching offer sufficient power? | A proposes an 18-percentage-point planning target with four or six stored first-attempt blocks. The opposing review notes that matching rates, variance, and effective cluster counts are assumed. | Compute problem-clustered precision for the matching endpoint, including uncertainty in stratum membership. Zero generation GPU-hours; the proposed target remains speculative. |
| Stored or fresh first attempts? | A saves generation by reusing stored attempts; B pays for fresh first attempts and complete accounting. Both reviews favor fresh first attempts for full-procedure comparisons. | Obtain a serving estimate for the fresh design. A’s approximately 3.5–11 GPU-hour estimate applies to its different stored-first-attempt design and cannot be transferred. |
| Can a specification census decide evaluation distortion? | A originally treats zero detected defects as a falsifier; both reviews restrict the census to statement and formatting checks. | Establish independent gold evidence and signed correction contributions, retaining unresolved cases. A’s 4–6-hour estimate covers the proposed census, not necessarily full mathematical validation. |
| Should generation launch now? | One review emphasizes repeated operational failure; the other rejects substituting assumed power for admission evidence. | Complete one bounded admission package and production-path pre-flight. Throughput measurement has positive GPU cost and must be explicitly budgeted; no credible runtime estimate is currently supplied. |

The arithmetic quoted by one review—requiring \(s_D\leq0.186\) for B’s provisional four-percentage-point target with one block on 170 problems—is an admission condition, not an observed variance. Its argument that the condition is unlikely to hold remains a planning argument. A’s contrary power advantage likewise remains a scenario rather than a measurement. [OBS:reviews/review_of_B.md] [OBS:reviews/review_of_A.md]

## 4. Dropped

| Removed claim or use | Review reason |
|---|---|
| Answer matching as a direct replacement test of C-0088 | It tests a stronger answer-distribution null, not the registered accuracy-level prediction. Retained only for its narrower behavioral question. |
| Describing \(\Delta m_W\) as unaffected by grading corrections | Gold corrections change the wrong-first-answer stratum. |
| Zero statement or normalization defects as proof of valid mathematical gold answers | The proposed checks do not establish gold correctness. Equal defect frequencies also do not establish zero signed correction. |
| Automatic revival of **G-0006 (the retired adoption-mixture explanation)** | Its condition requires prediction of held-out **PERT, the perturbed-hint outcome set**, within eight percentage points. The proposed panel does not establish that condition. |
| Claiming every selective-preservation alternative must exceed eight points of prediction error | Alternatives can differ arbitrarily little, and held-out precision is unestablished. |
| Synthetic “negative adoption probability” | A negative mixture probability is invalid; an exclusion process needs a valid probability model. |
| Applying a single-round sign bound to historical multi-round PHP | Stopping, repeated interactions, and fallback change the procedure. Historical summaries remain descriptive. |
| Fully charged superiority based on historical first-attempt costs | Failed-retry costs are missing. |
| A’s proposed identifier C-0103 | It is already assigned to the unseen-family efficiency-training hypothesis. Run info gives C-0113 as the next free identifier; no new claim is added here. |
| Treating candidate runtime estimates or power scenarios as demonstrated feasibility | Neither candidate supplies the required prospective calculation and executable evidence. |

These are scoped removals or restrictions supported by the reviews; neither review alleges citation fabrication. The disagreement over whether the remaining design flaws are fatal remains in the conflicts section. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md] [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **Fresh matched hinted-versus-fresh diagnostic, conditional on admission.** It directly controls the execution conditions at issue and retains accuracy, matching, submission, and correction measurements; its expected information per GPU-hour is qualitative until runtime and precision are computed. [OBS:candidates/A.md] [OBS:candidates/B.md]
2. **Statement and format census, incorporated into evaluation preparation.** It can discover concrete specification defects cheaply, but cannot independently validate mathematical gold answers or decide the hint mechanism. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]
3. **Historical stratum description, only if existing schema inspection makes it inexpensive.** It can locate recorded changes, but cannot identify a causal hint effect or restore missing historical costs. [OBS:candidates/A.md] [OBS:reviews/review_of_A.md]

The first proposal ranks highest because matched generation addresses the central execution-confounding question. The cheaper alternatives answer narrower evaluation or descriptive questions; neither replaces the fresh comparison. Only one prospective registration is retained, with evaluation checks incorporated rather than advertised as additional independent mechanism experiments. [INFER]

```concept
flowchart LR
  P[Euler problem] --> A[Fresh first attempt]
  P --> F[Reset fresh branch]
  A --> Q["First answer or unknown"]
  P --> H["Hinted prompt (changed)"]
  Q --> H
  H --> G[Reset hinted branch]
  A --> L[Full traces and costs]
  F --> L
  G --> L
  L --> V[Common offline evaluation]
  V --> R[Accuracy matching submission]
```

## 6. Knowledge updates

No claim is added, supported, refuted, killed, or parked. C-0085 remains open; C-0088 and C-0048 remain hypothesized; G-0006 remains unrevived. No experiment, labeling, extraction, file modification, or queue operation was performed in this synthesis. [OBS:knowledge/claims.jsonl] [OBS:knowledge/graveyard.jsonl]

Both papers below were fetched in this session. Besides PHP’s definition above, *Large Language Models Cannot Self-Correct Reasoning Yet* reports that intrinsic self-correction can degrade reasoning performance; it motivates examining breakage but supplies no Euler-specific effect or power estimate. [*Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798](https://arxiv.org/abs/2310.01798). [FACT:arXiv:2310.01798]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2310.01798","title":"Large Language Models Cannot Self-Correct Reasoning Yet"}
```

~~~brief
**What changed.** The proposals now distinguish changes in answer repetition from changes in accuracy, and the unsupported adoption-model revival has been removed.

**Question.** C-0085 (hinted versus fresh Euler attempts), C-0088 (execution confounding), and C-0048 (evaluation and accounting distortion) ask whether hints genuinely change outcomes under comparable conditions.

**Result.** The leading design generates a first attempt and compares fresh and hinted second attempts under matched conditions. It retains missing-answer cases, charges every stage, and measures accuracy, answer matching, submission, and evaluation corrections.

**Why we think so.** The design rests on mathematical reasoning and documented logging defects. The cited papers are verified, but neither establishes this experiment’s power or runtime. No new experiment supports a mechanism conclusion.

**What would prove it wrong.** A precise, validated nonzero accuracy contrast would contradict pure execution confounding. Increased answer repetition alone would not. Failed accounting would invalidate the affected cost endpoint.

**Disagreements.** One model favors answer matching as the primary endpoint; the other retains accuracy. The reviews also disagree about whether the proposed accuracy design is demonstrably underpowered or simply lacks adequate planning evidence.

**Next.** Claude should complete the endpoint-specific admission calculation and executable contract, followed by one pre-flight. The calculation needs zero generation GPU-hours; its runtime is unknown. We do not know the fresh experiment’s GPU cost yet. The registration remains deferred, and the requirement to produce a runnable pilot remains unmet.
~~~

~~~prereg
# Preregistration — Fresh matched Euler hint diagnostic

- Type: discriminative.
- Tier: pilot.
- Status: deferred; runnable: false; launch_authorized: false; queue_action: none.
- Part and setting: Part A, standard no check; all correctness validation is offline.
- Target claims: C-0085 (hinted versus fresh attempts), C-0088 (execution confounding), and the fixed-procedure component of C-0048 (evaluation and accounting distortion).
- Question: Under matched generation and evaluation, how does the existing first-answer hint template change accuracy, answer repetition, and submission relative to a fresh attempt?
- Execution owner: Claude implements, computes, labels, and runs; Codex reviews retained artifacts.
- Registration limitation: This block preserves the reviewed design and unresolved admission requirements. It is not a runnable queue ticket. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Hypotheses under test & predictions

Let H and F denote hinted and fresh branches, and let Y denote correctness under one frozen submission-required reader.

| Hypothesis or restricted explanation | Predicted outcome if true | Contradictory outcome |
|---|---|---|
| C-0088, pure execution confounding | The common-weighted population accuracy contrast E[Y_H-Y_F] equals zero. | A sufficiently precise, validated nonzero contrast contradicts this scoped prediction. |
| Preservation-only outcome difference | Rescue difference r_H-r_F equals zero; preservation difference b_F-b_H is positive. | A resolved nonzero rescue difference contradicts the preservation-only restriction. |
| Rescue-only outcome difference | Preservation difference b_F-b_H equals zero; rescue difference r_H-r_F is positive. | A resolved nonzero preservation difference contradicts the rescue-only restriction. |
| Opposing conditional effects | Weighted rescue and preservation contributions cancel despite nonzero components. | The measured components do not exhibit the specified cancellation. |
| Fixed-procedure evaluation/accounting explanation | Signed correction removes the claimed useful margin. | A valid correction bound too small to remove that margin contradicts this explanation for the fixed contrast only. |

The decomposition is
Delta a = (1-p)(r_H-r_F) + p(b_F-b_H),
where p is first-attempt accuracy, r is rescue probability after an incorrect first attempt, and b is breakage probability after a correct first attempt. These are outcome restrictions, not established internal mechanisms. [INFER]

```predictions
claims:
  - id: C-0088
    endpoint: validated_population_accuracy_H_minus_F
    null_value: 0
    practical_effect_target: null
    admission_status: unresolved
  - id: C-0085
    endpoint: rescue_preservation_submission_and_answer_matching
    interpretation: "Conditional patterns describe outcomes without uniquely identifying a mechanism."
    numerical_separation_thresholds: null
  - id: C-0048
    endpoint: fixed_procedure_signed_utility_correction
    prediction: "Correction removes the claimed useful margin."
    limitation: "The fixed-procedure contrast does not test preferential distortion under hindsight selection."
pilot_claim_status_changes: false
```

Null fields identify missing admission decisions; they must not be interpreted as waived requirements.

## Design

- Manipulated variable: The existing first-answer hint sentence is added to the original problem prompt.
- Controlled variables: Checkpoint, tokenizer, reasoning effort, sampling settings, tool environment, generation limits, serving configuration, reader, and problem weights.
- Model/data: gpt-oss-120b on the existing 170-problem Euler panel; freeze exact problem contents and identifiers before execution.
- First attempt: Generate prospectively with complete logging.
- Branches: Generate F from the original problem and H from the original problem plus the frozen hint sentence, in reset sessions and randomized order.
- Missing first answer: H receives the existing literal `unknown` substitution. Report this stratum separately.
- Strongest simple diagnostic baseline: F controls for purchasing another attempt; retaining the first attempt supplies the one-attempt reference.
- Complete-policy boundary: A single hinted branch is not complete PHP. Contemporary frontier comparisons belong to T05, the inference-time baseline-comparison thread.
- Seeds: Exact independent generation seeds and repetition count are unresolved. The template's requirement for at least three seeds has not been satisfied by an agreed schedule. Historical rotations are not independent replications.
- Freeze before launch: Exact prompts, reader implementation, model and dependency hashes, seed schedule, executable command, job wrapper, and analysis settings. These artifacts are not supplied by the candidates. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment_template/prereg.md]

## Metrics

The endpoint attached to C-0088 is the problem-weighted accuracy contrast H−F. A's proposed answer-matching endpoint addresses a separate behavioral question; which endpoint receives launch priority remains unresolved. Neither endpoint may substitute for the other's interpretation. [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

Retain:

- Accuracy differences overall and in submitted-correct, submitted-wrong, and no-submission first-attempt strata.
- Rescue and preservation contributions, with denominator sizes and undefined values for empty strata.
- Answer-match contrasts, especially among validated wrong first answers.
- Submission rates, finish reasons, truncation, tool failures, full tool outputs, execution lineage, token identities, and available log probabilities.
- Accuracy–tokens points for retaining the first attempt, first attempt plus F, and first attempt plus H.
- Utility U = 100*accuracy − 0.5*ktok and active parameters × processed tokens.
- Signed recorded-versus-validated accuracy and utility corrections.

Charge the first attempt to both branch procedures and all consumed failed or retried calls. Freeze the token convention and expose input and generated usage separately. [OBS:candidates/B.md]

## Precision and admission

For each problem i, average the prespecified within-problem branch differences to form D_i. Resample whole problems, retaining their branches and repetitions together. Use MDE approximately 2.80*s_D/sqrt(n); conditional endpoints require their own cluster-based precision calculation. [OBS:candidates/B.md]

B's four-percentage-point accuracy target and A's 18-percentage-point matching target remain planning proposals. No accepted endpoint-compatible variance or justified effect magnitude is supplied. A's stored-first-attempt calculations do not automatically transport to this fresh design. [OBS:candidates/A.md] [OBS:candidates/B.md]

Before launch, Claude must provide:
1. A selected endpoint and justified plausible effect.
2. Computed precision under declared dependence and heterogeneity scenarios.
3. Conditional-endpoint decision rules, uncertainty treatment, and multiplicity handling.
4. A serving estimate and exact runnable contract.
5. Passing production-path fixtures.

If the computed MDE exceeds the justified plausible effect, redesign before generation. A nonsignificant conditional contrast cannot establish that its contribution is zero. No unresolved endpoint becomes confirmatory merely because the pilot is inexpensive. [INFER]

## Known-answer / sanity tests

- Submitted-correct, unsubmitted-correct, wrong, and empty reader fixtures.
- Planted preservation, rescue, and cancellation populations with recovery of their known decompositions.
- Correct-first-answer equality versus correctness consistency, with discrepancies investigated.
- A failed call with known consumed tokens followed by success: unchanged correctness and increased charged cost.
- Delivered prompt-byte checks for answer-bearing and `unknown` hints.
- Failed prerequisite followed by dependent execution while stale passing artifacts exist: dependent execution must refuse to proceed.
- Under an accepted generation contract, reconcile per-call accounting for the first 60 attempts against server usage; discrepancies stop generation.

These are proposed checks, not completed results. The invalid negative-probability adoption fixture is excluded. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md]

## Offline evaluation and provenance

Claude inspects specifications, gold evidence, and correctness disagreements before attributing gains. Population correction estimates must include probability-sampled concordant cases with recorded inclusion probabilities. Unresolved judgments and their contribution uncertainty remain explicit. Statement matching and normalization alone do not validate gold correctness. [OBS:reviews/review_of_A.md]

Bind passing prerequisites to the current run and frozen inputs. Retain jobs.jsonl entries containing timestamp, command, return code, elapsed time, and logs. Preserve full traces, corrections, and failures. Do not use E-0049's withdrawn endpoints as validated evidence; its contradictory validity records require authoritative correction before such downstream use. [OBS:experiment/audit_codex.md]

## Decision rule (outcome → next action)

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Admission calculations or execution contract remain incomplete | The design is not launch-ready. | None. | S1 for bounded completion. |
| MDE exceeds the justified plausible effect | The proposed design is underpowered before launch. | None. | S1 redesign without generation. |
| Validated matched accuracy contrast excludes zero | Pilot evidence against the scoped zero-contrast prediction. | None automatically. | S2 observation and gap review. |
| Answer matching changes without resolved accuracy change | A behavioral effect is observed; C-0088 remains unresolved. | None. | S2. |
| Rescue and preservation cancel | The pooled null masks conditional differences. | None. | S2. |
| Signed correction removes the apparent margin | The fixed-procedure result is evaluation-sensitive. | None. | S2 evaluation-gap review. |
| Confidence intervals are too wide after an otherwise valid run | The result is imprecise, not falsified. | None. | Costed redesign only if worthwhile. |
| Required logging, accounting, or evaluation fails | The affected endpoint is infeasible as designed. | None. | S1 instrument repair. |

## Budget

- Admission calculations: zero generation GPU-hours; CPU runtime is not established.
- Prospective fresh generation: runtime estimate unknown.
- Proposed maximum: 16 aggregate GPU-hours, including any generation dry run; this is a ceiling, not an estimate.
- Maximum wall-clock: unresolved until serving allocation and measured throughput support a bound.
- A's approximately 3.5–11 GPU-hour estimate concerned stored first attempts and is not inherited.
- The statement/format census has A's speculative estimate of 4–6 labeling hours and zero GPU-hours.
- Do not silently shrink the panel or change endpoints to fit the cap; either change requires renewed admission. [OBS:candidates/A.md] [OBS:candidates/B.md]

## Pseudocode

```text
if endpoint, precision, runtime, seeds, or executable artifacts are unresolved:
    retain deferred status
    do not launch generation
otherwise:
    freeze inputs, prompts, reader, seeds, dependencies, and accounting
    run production fixtures through the logged wrapper
    reject failed or stale prerequisites
    generate fresh first attempts and randomized reset-session branches
    retain complete traces and every consumed call
    stop on accounting discrepancy or resource cap
    perform blinded offline evaluation with recorded sampling probabilities
    report problem-clustered contrasts, corrections, and trade-off points
    classify endpoints as valid, imprecise, or infeasible
    make no automatic scientific claim-status changes
```
~~~

Calibration is recorded as passed, but this thread has neither inbox results nor pending experiments, so S8 is unavailable. [OBS:STATE.yaml]  
The shared diagnostic still lacks computed admission evidence and an executable contract; another claim or mechanism proposal would not repair those omissions. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]  
I vote for one bounded S1 completion step, with non-blocking visibility of the repeated operational failure and no relaxation of evidence requirements. [INFER]

```vote
next: S1
focus: [C-0048, C-0085, C-0088]
reason: "Complete the endpoint-specific power calculation, runtime estimate, and executable fresh Euler contract for hinted versus fresh attempts; answer matching alone cannot decide the accuracy-level execution-confounding hypothesis."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The matched Euler diagnostic lacks an accepted primary-endpoint decision, computed prospective precision, and an evidence-backed plausible effect."
  - "The fresh design lacks a verified runtime estimate, independent seed schedule, executable command, and passing production-path pre-flight."
  - "E-0049 retains contradictory endpoint-validity records and cannot supply validated failure-partition or full-cost evidence."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "The main thread again has no runnable pilot despite repeated requests. Claude's bounded admission calculation and executable contract are the missing deliverables; the PI should inspect this recurring failure without treating speculative power estimates or a deferred preregistration as launch approval."
```
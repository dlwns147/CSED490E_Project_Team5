# S1 synthesis — matched Euler diagnostics

Both candidates identify inconsistent answer reading and incomplete historical accounting as obstacles to explaining the Euler hinting result. They retain fresh, matched generation as the substantive diagnostic, but the reviews disagree about whether the proposed power calculation justifies launching it. This synthesis preserves the experimental predictions and checks, keeps reader replay as an evaluation prerequisite, and leaves launch admission unresolved rather than presenting an incomplete registration as runnable. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### The historical comparison motivates a diagnostic, not a mechanism conclusion

The targets are **C-0085**, the open question of how hinted second attempts differ from fresh attempts; **C-0088**, the hypothesis that execution differences entirely explain the historical contrast; and **C-0048**, the hypothesis that grading or accounting defects inflate apparent useful headroom. None is resolved by this iteration. [OBS:knowledge/claims.jsonl]

The retained report supplies the following descriptive context on 170 Euler problems. **ONE** keeps the first attempt. **ASC-2**, adaptive self-consistency, can purchase a third attempt when the first two disagree. **PHP**, Progressive-Hint Prompting, uses earlier answers as hints and includes stopping and fallback behavior. [OBS:experiment/results/report.json] [OBS:prev/synthesis.md]

| Historical comparison | Recorded accuracy | Recorded mean generated tokens | Replication scope |
|---|---:|---:|---|
| ONE | 51.5% | 10.50 thousand | Six rotations of stored seeds 1–6 |
| ASC-2 | 54.8% | 27.20 thousand | Same six rotations |
| PHP | 59.4% | 23.54 thousand | One historical PHP run, seed 73, using seed-5 first attempts |
| ONE corresponding to PHP | 51.8% | 9.99 thousand | Seed 5 only |

These are recorded-label, recorded-cost descriptions, not validated full-cost comparisons. The six rotations reuse attempts and are not six independent population replications. [OBS:experiment/results/report.json] [OBS:experiment/exec_stdout.md]

The inventory records 1,020 attempts: 783 submitted, 233 stopped without submitting, and four reached the length limit. No attempt has stored log probabilities. [OBS:experiment/results/inventory.json]

**E-0049**, the stored Euler acquisition diagnostic, was declared infeasible for its registered failure-partition and fully charged endpoints. Its machine-readable report still contains conflicting validity language; the audit requires an authoritative correction before downstream scientific use. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]

### Reader asymmetry is concrete, but its interpretation is narrow

Both candidates identify the same implementation discrepancy: ordinary attempts can receive credit from final text without explicit submission, while hinted PHP rounds require submission. The first PHP answer is also read without the submission restriction. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R2.md]

For a retained attempt, let \(L\) denote correctness under a fixed final-text reader and recorded gold, \(Z\) explicit submission, and \(S=ZL\) correctness when submission is required. Then

\[
B_{\mathrm{reader}}=E[L-S]=E[(1-Z)L]\geq0.
\]

For a raw comparison that grades hinted attempts strictly and fresh attempts loosely,

\[
\Delta_{\mathrm{common\ submission}}
-\Delta_{\mathrm{mixed\ readers}}
=B_{\mathrm{reader},F}\geq0.
\]

Thus this particular asymmetry disadvantages the hinted branch in that raw comparison. It does not establish the direction of distortion for complete PHP, whose reader also affects subsequent hints, stopping, and fallback. [INFER]

With identical retained trajectory cost \(K\), measured in thousands of tokens,

\[
U_L-U_S
=(100L-0.5K)-(100S-0.5K)
=100(L-S).
\]

This is an evaluation-only utility difference. It neither recovers omitted retry costs nor measures a regenerated policy. [INFER]

Review R2 additionally reports that `tir_submit.py:180–184` retries a failed whole attempt once without charging the failed try’s tokens. The executor independently records discarded retry accounting as unrecoverable. This establishes an accounting defect, not the magnitude or sign of differential headroom inflation in C-0048. [OBS:reviews/R2.md] [OBS:experiment/exec_stdout.md]

### Fresh comparisons need common conditions and full accounting

Both candidates retain reset sessions, matched checkpoint and sampling settings, common readers, randomized branch order, and offline evaluation. The standard setting remains no check at answer time; neither gold labels nor model judgments select answers. [OBS:candidates/A.md] [OBS:candidates/B.md]

Required traces include full outputs, submission and finish records, truncation, tool calls, execution lineage, token identities and available log probabilities, and consumed failed or retried calls. Before attributing gains, specifications, gold answers, and disagreements require offline validation. [OBS:candidates/A.md] [OBS:candidates/B.md]

Report accuracy, charged tokens, paired differences, and the accuracy–tokens trade-off. Report secondary utility \(U=100\,acc-0.5\,ktok\), charging every purchased stage. A single hinted continuation is not complete PHP; historical baseline points cannot substitute for complete contemporary baseline trajectories. [OBS:candidates/A.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 2. Divergent contributions retained

### A — rescue, preservation, and cancellation

Let \(A_1\) be the first attempt, \(H\) a hinted continuation, and \(F\) a fresh continuation. Write \(p=P(Y_1=1)\), \(r_T=P(Y_T=1\mid Y_1=0)\), and \(b_T=P(Y_T=0\mid Y_1=1)\). Then

\[
\Delta a=E[Y_H-Y_F]
=(1-p)(r_H-r_F)+p(b_F-b_H).
\]

This separates rescue of wrong first attempts from preservation of correct ones without identifying an adoption mechanism. [INFER]

| Restricted explanation | Prediction |
|---|---|
| Pure execution confounding | The validated, matched population contrast satisfies \(\Delta a=0\). |
| Preservation-only difference | \(r_H-r_F=0\); any mean difference comes from \(b_F-b_H\). |
| Rescue-only difference | \(b_F-b_H=0\); any mean difference comes from \(r_H-r_F\). |
| Evaluation distortion | Correction removes the recorded contrast, or remaining validation uncertainty prevents identifying it. |
| Opposing rescue and preservation effects | A zero pooled contrast can coexist with nonzero conditional contrasts. |

A nonsignificant average therefore does not establish execution confounding. [OBS:candidates/A.md] [INFER]

A retains a proposed 40-problem panel with two independent first-attempt blocks per problem. Its conservative planning bound is approximately **44 accuracy percentage points**, using \(s_D\leq1\) and \(\mathrm{MDE}\approx2.80s_D/\sqrt{40}\), where **MDE** means minimum detectable effect. This is an analytical bound reported by A, not a measured result or a justification for detecting small effects. [OBS:candidates/A.md]

### B — matched fresh, first-answer-hint, and random-number-hint arms

B proposes **MATCH-3**: all 170 Euler problems, stored first attempts from seeds \(\{5,1,2,3\}\), and three newly generated branches per first attempt:

| Arm | Proposed input |
|---|---|
| \(F\) | Original problem prompt |
| \(H\) | Original prompt plus the first answer as a PHP hint |
| \(P\) | Original prompt plus a randomly generated number in the same hint template |

Reuse of stored first attempts saves generation, but limits interpretation to that stored first-attempt distribution. Seed 5 preserves the historical PHP base; it does not make new generation an exact historical rerun. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

The random-number arm compares an arbitrary-number hint with no hint, and a first-answer hint with an arbitrary-number hint. It does **not** isolate content-free hint presence. Review R2 proposes an additional content-free control; review R1 requires removing gold-dependent placebo rejection or explicitly labeling that diagnostic exception. Neither repair is silently treated as an agreed fourth arm here. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Define first-attempt strata as \(C\): submitted and correct; \(W\): submitted and wrong; and \(N\): no parsable submitted answer. B’s proposed sign patterns survive as restricted, potentially overlapping explanations:

| Explanation | \(P-F\) | \(H-P\) | Stratum pattern | Termination channel | Historical drift |
|---|---|---|---|---|---|
| Strong execution-only null | Zero | Zero | Zero in every stratum under the stronger conditional null | No submission difference | Comparable historical contrast is assigned to drift terms |
| Termination-only model | Positive | Approximately zero | Larger where fresh attempts fail to submit | Under monotonic submission and unchanged answer correctness, \(\Delta a=\kappa_m\Delta\sigma\), \(0\leq\kappa_m\leq1\) | Unconstrained |
| Preservation | Approximately zero | Positive in \(C\), nonpositive in \(W\) under the proposed anchoring model | More retention of a correct first answer | Conditional-accuracy component may dominate | Unconstrained |
| Rescue | Approximately zero | Positive in \(W\) | More wrong-first-attempt rescues | Additional tokens and calls in \(W\) are a proposed signature, not a necessary implication | Unconstrained |
| Evaluation distortion | Recorded and validated contrasts differ | Recorded and validated contrasts differ | Defects affect contributing comparisons | No unique prediction | Historical terms may also change after correction |

These patterns are model predictions, not uniquely identified mechanisms. The strong execution-only row exceeds C-0088’s actual zero-population-mean prediction. The random-number control also prevents interpreting the termination row as a pure effect of sentence presence. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

Under a common submission-required reader, B’s descriptive decomposition remains:

\[
a_T-a_F=(\sigma_T-\sigma_F)\kappa_F+
\sigma_T(\kappa_T-\kappa_F),
\]

where \(\sigma_T=P(\mathrm{submit})\) and \(\kappa_T=P(\mathrm{correct}\mid\mathrm{submit})\). Changing who submits can change conditional accuracy; the two terms are not automatically causal mechanisms. [INFER]

The historical accounting identity also survives:

\[
H_{\mathrm{hist}}-F_{\mathrm{stored}}
=(H_{\mathrm{hist}}-H_{\mathrm{fresh}})
+(H_{\mathrm{fresh}}-F_{\mathrm{fresh}})
+(F_{\mathrm{fresh}}-F_{\mathrm{stored}}).
\]

Its interpretation requires common round-level endpoints, readers, prompts, populations, and weights. Complete historical PHP cannot fill the historical single-round term. Unavailable historical round outputs make the corresponding drift endpoint unavailable. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

### B — targeted gold-label screening

B’s **GOLD-MODAL** proposal selects problems where at least three stored attempts submit the same normalized non-gold answer, then independently checks the specification and answer key. This survives as targeted defect discovery, including format, modulus, and range-boundary problems. [OBS:candidates/B.md]

It does not supply a population defect bound, a representative discordant-versus-concordant comparison, or a decision on **C-0094**, the hypothesis that evaluation errors distort Euler trace-signal comparisons. That claim belongs to paused thread T03. [OBS:reviews/R1.md] [OBS:knowledge/claims.jsonl]

### Retained production checks

The following checks survive review and must accompany any executable successor:

| Check | Required interpretation |
|---|---|
| Submitted-correct, unsubmitted-correct, wrong, and empty-answer fixtures | Only the unsubmitted-correct case changes under the submission restriction; fixed trajectory costs remain identical. |
| Reader-dependent PHP stopping fixture | Rescoring a realized trajectory must not be reported as regenerated policy behavior. |
| Stored ONE reproduction | Reproduce the reported 51.47% six-rotation accuracy under the original reader and aggregation; this checks implementation consistency, not gold validity. |
| Planted zero, rescue-only, preservation-only, and cancellation cases | Recover the known decomposition, including nonzero conditional effects with a zero mean. |
| B’s planted termination case | Recover the supplied synthetic \(\Delta\sigma=0.10\), \(\kappa_m=0.67\) construction; those fixture values are not empirical assumptions. |
| Prompt-byte checks | Verify original, first-answer-hint, missing-answer, and control prompts under the frozen reader. |
| First 60 fresh attempts | Reconcile per-call tokens with server usage under the same accounting scope; any discrepancy stops generation. |
| Injected failed-call tokens | Utility decreases while correctness remains unchanged. |
| Empty strata and missing metadata | Return undefined or unavailable, never substitute zero. |
| Run-bound prerequisite failure | A deliberately failed prerequisite blocks dependent execution despite stale passing artifacts. |

These are proposed tests, not tests run during this synthesis. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:experiment/audit_codex.md]

B’s gold-hint arm remains an optional, separately labeled behavioral control. Its proposed 85% accuracy threshold is not retained as an instrument-validity test: a model can receive a hint correctly and still fail. Gold-hint outputs must be excluded from standard no-check results. [OBS:reviews/R1.md]

## 3. Conflicts and cheapest resolving actions

### Launch versus defer

A and R1 require a defensible precision calculation before fresh discrimination. B and R2 favor launching MATCH-3 after a stored-row calculation, with R2 requesting weak-null inflation and stratum-specific precision. R2 also objects that another deferral conflicts with directives to prioritize fresh logging and executable pilots. This is a genuine unresolved admission dispute. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

B’s planning calculation is

\[
\widehat q=\operatorname{mean}_i
\frac{2k_i(6-k_i)}{30},
\qquad
\mathrm{MDE}\approx2.80\sqrt{\frac{q}{mn}},
\]

where \(k_i\) is the number of correct stored seeds, \(m\) repetitions, and \(n\) problems. It is retained as a conditional-independence and variance-transport scenario. R2 endorses this scenario as useful preparation; R1 rejects treating it as implied by C-0088. Exchangeability alone does not establish independent repetitions or transport historical variance to current hinted arms. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

| Conflict | Cheapest resolving action | Cost and consequence |
|---|---|---|
| Can stored seeds justify fresh admission? | Claude computes the retained-seed planning quantities and operating characteristics, explicitly separating the independent null from heterogeneous-effect and dependent-repetition scenarios. Include both primary contrasts, multiplicity, and \(C/W/N\) precision. | Zero GPU-hours; CPU runtime is not established in the candidates. Retain calculations for one Codex pre-flight. |
| Is five percentage points a justified target? | Tie the target to the actual matched endpoint and complete-policy costs, rather than the historical PHP-minus-ONE difference. | Analytical review; no generation required. If the plausible effect is below the justified MDE, redesign before launch. |
| Can the panel fit the cap? | Freeze serving allocation and measure throughput in the explicitly budgeted initial execution tranche of a subsequently accepted contract. | B proposes the first 60 attempts; their cost counts toward the 16 aggregate GPU-hour cap. Any reduced panel must pass admission again. |
| Should reader replay be standalone? | Include the replay in evaluation preparation and report its finite-panel discrepancy alongside fresh-design preparation. | A proposes zero GPU-hours and at most one CPU-hour, excluding labeling. It does not consume another standalone mechanism-discrimination cycle. |
| Which control isolates which contrast? | Freeze prompt bytes and hint-reader semantics before pre-flight; explicitly choose between B’s random-number comparison and R2’s added content-free comparison. | Code/design review at zero GPU-hours; an added arm requires revised cost and precision. |
| Does targeted label screening establish population validity? | Retain targeted findings as selected-case observations; specify a random concordant and discordant sample with inclusion probabilities for broader inference. | B proposes up to eight CPU-hours for targeted screening, plus unspecified labeling effort; representative audit cost remains to be bounded. |

The intended tier is **pilot**, with descriptive outputs and no automatic claim promotion. A calibration pilot need not prove a small scientific effect, but it still needs an explicit planning objective and prospective precision justification. Neither candidate supplies an agreed, corrected version of that contract. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Accordingly, this synthesis emits **no `prereg` block**. This follows the feedback’s explicit option to remove the non-runnable block; it does not claim that the pilot-launch directive has been satisfied. The next concrete artifact is the bounded admission calculation and frozen pilot contract, not another open-ended expansion of endpoints. [OBS:check_feedback.md]

## 4. Dropped

| Removed item | Review reason |
|---|---|
| Standalone reader replay presented as discrimination among execution, preservation, and rescue | R2’s fatal scope objection: those explanations do not predict different reader discrepancies. Retain it only as an evaluation prerequisite. |
| Unconditional claim that within-problem correlation is zero and historical discordance determines matched variance | R1’s fatal power objection. R2 supports the independent-null calculation but also requests inflation beyond that scenario. |
| Termination falsifier \(\kappa_m\leq\kappa_F\) | Both reviews identify an unsupported assumption; marginal submitters may be more accurate than existing submitters. |
| Estimates inside ±MDE treated as equivalence | R1’s fatal inference objection. Equivalence requires an appropriate interval within a prespecified margin. |
| Reducing repetitions while keeping the original admission decision | R1 requires renewed precision admission for the reduced design. |
| GOLD-MODAL’s population rule-of-three bound and automatic resolution of C-0094 | R1’s fatal sampling objection: selected repeated-wrong cases do not represent the population. |
| Automatic pilot refutation or promotion, including B’s proposed new mechanism claim | Both reviews require descriptive pilot outcomes and later confirmation. |
| “Exact rerun” of historical PHP and “remeasured PHP baseline” from one hinted round | Readers, sampling, stopping, and endpoint definitions differ. |
| Gold-hint accuracy used as an instrumentation pass/fail gate | Model behavior is not a deterministic test of prompt delivery or grading. |
| Historical 7.6-point full-policy difference used as the plausible raw hinted-minus-fresh effect | R2 identifies an estimand mismatch. |
| B’s approximately 16-point MDE for 40 problems under its independent \(q=0.20\) scenario | R2 reports that the stated formula yields 14.0 points; neither number establishes adequate discrimination. |
| Historical cross-tabs used to distinguish execution drift from hint effects | Execution period remains confounded with arm; retain only descriptive context. |
| The previous non-runnable registration block | The faithfulness feedback identifies contradictory execution status and missing required fields. |

These removals concern invalid conclusions or incomplete contracts, not experimental falsification of the underlying hypotheses. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md]

**G-0006**, the retired closeness-based or adoption-only hint mixture, remains unrevived. Neither candidate supplies the required held-out predictive calibration. [OBS:knowledge/graveyard.jsonl]

## 5. Ranked shortlist

1. **MATCH-3, conditional on corrected pilot admission.** It offers the richest retained contrast structure for distinguishing execution, preservation, rescue, and termination patterns. B estimates 6–12 GPU-hours speculatively, with a 16-GPU-hour cap; throughput and information per GPU-hour remain unknown. [OBS:candidates/B.md] [SPEC]
2. **Reader consistency replay, folded into preparation.** It has an exact signed finite-panel estimand and zero generation cost, but cannot independently resolve the mechanism question. [OBS:candidates/A.md] [INFER]
3. **GOLD-MODAL targeted screening.** It can discover specific evaluation defects at zero GPU cost, but cannot replace representative validation or decide another thread’s claim. [OBS:candidates/B.md] [OBS:reviews/R1.md]

### Why the top proposal beats the others

MATCH-3 manipulates information delivered to newly generated attempts under matched conditions; the two stored-row proposals inspect evaluation properties of already realized outputs. Its potential information gain is therefore greater, but its quantitative cost efficiency is not established. A’s smaller two-arm panel remains an alternative calibration design, not an additional queued experiment. [INFER]

Any later complete method comparison must include measured baseline trajectories rather than label raw continuations as PHP or ASC-2. The provenance selector PROV2 and tail-confidence selector CONF-TAIL remain requested comparators where the necessary complete traces are available. A current implementation must also report active-parameter-times-token cost alongside tokens, following the supplied project preference for model-size-aware comparisons. [OBS:candidates/A.md] [OBS:process/directives.md]

Fresh termination observations may inform thread T01’s training analysis; full confidence traces may inform paused T03; uncensored tool outputs may inform T04’s provenance-censoring work. These are potential shared artifacts, not decisions on those threads’ claims. [OBS:candidates/B.md] [OBS:knowledge/threads.json]

```concept
flowchart LR
  A["Stored first attempt"] --> H["First-answer hint (changed)"]
  A --> P["Random-number hint (changed)"]
  Q["Original problem"] --> F["Fresh branch"]
  Q --> H
  Q --> P
  F --> L["Matched generation and full logs"]
  H --> L
  P --> L
  L --> R["Common offline readers"]
  R --> M["Accuracy, cost, submission, strata"]
  R --> V["Offline label validation"]
```

## 6. Knowledge updates

No scientific claim is added, supported, refuted, killed, or parked. The supplied records support design clarification and unresolved review findings, not new measurements. No experiment, extraction, labeling, file modification, or queue operation was performed. [OBS:candidates/A.md] [OBS:candidates/B.md]

The three cited papers were fetched in this session:

- [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797) describes using previous answers as hints; it does not validate this project’s historical implementation or comparison. [FACT:arXiv:2304.09797]
- [*Fantastic Bugs and Where to Find Them in AI Benchmarks*, arXiv:2511.16842](https://arxiv.org/abs/2511.16842) supports response-pattern screening followed by expert review, not the proposed selected-sample population bound. [FACT:arXiv:2511.16842]
- [*Deep Think with Confidence*, arXiv:2508.15260](https://arxiv.org/abs/2508.15260) describes model-internal confidence for filtering reasoning traces; it motivates retaining confidence information without establishing its value on this Euler panel. [FACT:arXiv:2508.15260]

```refs-jsonl
{"id":"arXiv:2304.09797","title":"Progressive-Hint Prompting Improves Reasoning in Large Language Models"}
{"id":"arXiv:2511.16842","title":"Fantastic Bugs and Where to Find Them in AI Benchmarks"}
{"id":"arXiv:2508.15260","title":"Deep Think with Confidence"}
```

~~~brief
**What changed.** Both models’ proposals now separate an evaluation prerequisite from the fresh comparison needed to explain hinting, while launch readiness remains disputed.

**Question.** C-0085 (hinted versus fresh Euler attempts) asks whether hints change submission, preserve correct answers, rescue wrong ones, or only appear useful because evaluation and execution differ.

**Result.** The leading proposal compares fresh attempts, first-answer hints, and random-number hints under matched conditions. Reader replay remains preparation, not an independent mechanism experiment. No runnable registration or new scientific claim is issued.

**Why we think so.** Source inspection supports inconsistent submission requirements and omitted retry costs. Historical accuracy figures are descriptive, not validated full-cost results. The experimental decompositions are reasoning only.

**What would prove it wrong.** A sufficiently precise, validated matched contrast could reject execution-only confounding. Cancellation between rescue and preservation means a zero average would not establish that explanation. Failed accounting would invalidate the affected endpoint.

**Disagreements.** The reviews disagree about whether stored-seed variance can justify launching the fresh panel and whether the reader replay deserves standalone priority.

**Next.** Claude computes the zero-GPU admission analysis, freezes the control and reader definitions, and submits one short pilot contract for pre-flight. We do not know current throughput or adequate precision yet. The proposed fresh run has a speculative 6–12 GPU-hour estimate and a 16-GPU-hour cap. No experiment was queued; the directive to produce an executable pilot remains unmet.
~~~

<!-- rloop: format repair -->
~~~prereg
# Preregistration — Matched Euler pilot admission

status: deferred
runnable: false
tier: pilot
focus_claims: [C-0048, C-0085, C-0088]
launch_authorized: false
queue_action: none

## Objective
Prepare a bounded admission analysis and frozen pilot contract for MATCH-3. Launch readiness remains unresolved. No scientific claim is promoted or refuted.

## Proposed design
Conditional on corrected admission, compare newly generated fresh attempts (F), first-answer hints (H), and random-number hints (P) on 170 Euler problems using stored first attempts from seeds {5, 1, 2, 3}. Interpretation is limited to that stored first-attempt distribution.

Use reset sessions, matched checkpoint and sampling settings, randomized branch order, frozen prompt bytes, common readers, and offline evaluation. Gold labels and model judgments must not select answers in the standard no-check setting.

The control design remains unresolved: retain the random-number comparison or explicitly adopt an additional content-free control with revised cost and precision. Resolve gold-dependent placebo rejection before admission.

## Endpoints
Proposed primary contrasts are paired accuracy differences H−F and H−P. Report P−F, submission rates, rescue and preservation contrasts, and submitted-correct, submitted-wrong, and no-parsable-submitted-answer strata.

Report fully charged tokens, accuracy–tokens trade-offs, active-parameter-times-token cost, and secondary utility U = 100 × accuracy − 0.5 × thousands_of_tokens. Charge every purchased stage and consumed failed or retried call.

A single hinted continuation is not complete PHP. Historical comparisons remain descriptive until readers, endpoints, populations, and accounting are comparable.

## Required admission analysis
Compute retained-seed planning quantities at zero GPU cost. Separate conditional-independent variance-transport scenarios from heterogeneous-effect and dependent-repetition scenarios. Include both primary contrasts, multiplicity, and stratum-specific precision.

Justify the target effect using the matched endpoint and complete-policy costs. Historical PHP-minus-ONE accuracy is not the raw hinted-minus-fresh effect. Freeze the planning objective and prospective precision criterion before launch. Any reduced panel requires renewed admission.

## Evaluation prerequisites
Fold reader replay into preparation; do not present it as standalone mechanism discrimination. Validate specifications, gold answers, and disagreements offline. Targeted repeated-wrong-answer screening supports selected-case defect discovery only; population inference requires a representative audit with inclusion probabilities and bounded cost.

Require reader and stopping fixtures, stored ONE reproduction, planted decomposition and termination cases, prompt-byte checks, injected failed-call accounting, undefined outputs for empty strata or missing metadata, and run-bound prerequisite enforcement.

Correct E-0049’s conflicting validity language before downstream scientific use.

## Logging and stopping
Retain full outputs, submission and finish records, truncation, tool calls, execution lineage, token identities, available log probabilities, and failed or retried call usage.

Under a subsequently accepted contract, reconcile the first 60 fresh attempts against server usage. Any accounting discrepancy stops generation. Failed prerequisites block dependent execution despite stale passing artifacts.

## Budget
Admission analysis and reader replay require zero GPU-hours. Reader replay is proposed at at most one CPU-hour excluding labeling; admission-analysis CPU runtime is unspecified.

Fresh generation has a speculative 6–12 aggregate GPU-hour estimate and a proposed 16 aggregate GPU-hour cap, including the initial 60-attempt tranche. Throughput remains unmeasured. These figures do not authorize execution.

## Interpretation
Pilot outputs are descriptive, with no automatic claim promotion or refutation. A nonsignificant pooled contrast does not establish execution-only confounding; rescue and preservation effects may cancel. Estimates within ±MDE do not establish equivalence. Submission decompositions and arm patterns do not uniquely identify mechanisms.

## Next artifact
Produce the bounded admission calculation, freeze readers and controls, and submit one corrected pilot contract for pre-flight. No experiment is queued by this registration.
~~~

I reviewed the claim ledger, previous synthesis, and the code and scoring log for E-0100 (the fresh Euler RESTART comparison). The strongest next diagnostic is an accounting and grading audit: the scorer prices capped replay, while the generator can discard failed-request costs, so deployable cost remains unverified. These are concrete code-level risks, not evidence that they explain the recorded gain. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

## Scope and execution limits

All proposals concern Part A, inference-time answering, in the standard no-check setting. They evaluate existing policies; correctness checks occur offline only. Claude performs measurements, extraction, and labeling; this response supplies designs without executing experiments or changing claims. [OBS:PROMPT.md]

C-0100 (whether RESTART improves the measured accuracy–tokens frontier) remains open. Its current Euler implementation accepts the first `submitted` attempt within 38,000 generated tokens, with at most two attempts; it does not select the shorter completed answer. E-0100 uses 170 problems and six overlapping seed rotations, which must remain clustered by problem. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py]

Report accuracy, all incurred generated tokens, input/prefill tokens separately, and \(U=100A-0.5K\), where \(A\) is fractional accuracy and \(K\) is fully charged generated tokens in thousands. Also report active-parameter–token cost, with input and output accounting explicit; it is a compute proxy, not measured FLOPs. [OBS:PROMPT.md] [INFER]

Before any new generation, Claude must provide a numerical minimum detectable effect:
\[
\operatorname{MDE}\approx 2.80\,s_D/\sqrt n,
\]
using paired problem-level contrasts and problem-clustered resampling. The supplied records do not provide the required variance for the corrected frontier or hazard endpoints; therefore no powered generation run is ready for admission. Additional rotations cannot substitute for additional independent problems. [OBS:prev/decision.yaml] [INFER]

## 1. Audit whether measurement artifacts can explain the gain

**Target.** C-0118 (grading errors or omitted costs explain apparent utility improvement), supporting C-0100. This ranks first because it can invalidate the interpretation of every downstream comparison without new generation. [INFER]

**What is measured.** Reconcile recorded versus validated correctness and charged cost for RESTART and its existing comparators. The scorer reads `out_tokens` and charges `min(out_tokens, 38000)` for RESTART; the generator’s exception handler can replace a failed attempt with a zero-token error record and retry it. Neither code observation establishes how frequently these paths affected E-0100. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

Let \(\epsilon_b=A_b^{recorded}-A_b^{validated}\) and \(m_b=K_b^{full}-K_b^{recorded}\). For candidate \(c\) and a fixed comparator \(b\),
\[
B=100(\epsilon_c-\epsilon_b)+0.5(m_c-m_b),
\qquad
\Delta U^{validated}=\Delta U^{recorded}-B.
\]
This is an accounting identity, not an assumed mechanism. [INFER]

| Competing explanation | Quantitative prediction |
|---|---|
| Artifacts fully explain the positive utility gap. | \(B\geq\Delta U^{recorded}\), so \(\Delta U^{validated}\leq0\). [INFER] |
| Artifacts are insufficient. | \(B<\Delta U^{recorded}\), leaving a positive corrected gap. [INFER] |
| Records cannot bound differential missing cost or label error. | The corrected gap remains unidentified; neither explanation is resolved. [INFER] |

**Smallest setup.** Use the exact E-0100 manifest—Euler and `eulert`, seeds 21–26—and retained request/job logs. Preserve the implemented ONE and RESTART answer-eligibility rules rather than silently harmonizing them. Claude audits both directions of correctness disagreement, then a probability sample of agreements to bound defects outside the disagreement set; record sampling probabilities and use weighted corrections. Inspect problem statements, gold answers, parsers, raw finish reasons, truncation, tool execution, retries, and model/configuration provenance. [INFER]

Distinguish actual incurred expenditure from the counterfactual expenditure of a correctly implemented online cap. A `min(tokens, cap)` replay is not evidence that generation actually stopped at that cap. If exact prefix usage or failed-call billing cannot be recovered, report explicit bounds or mark the endpoint infeasible; do not silently assign zero cost. [INFER]

**Known-answer sanity check.** A synthetic fixture contains one correct answer with a non-`submitted` finish, a failed request followed by a successful retry, and a request crossing the cap. The audit must recover the hand-specified answer eligibility and complete request costs, while keeping actual and counterfactual costs separate. [SPEC]

**Estimated GPU-hours.** **0 GPU-hours** for CPU reconciliation and offline inspection of existing evidence. Missing evidence ends this diagnostic as infeasible; historical recovery is not an open-ended task. [INFER]

**Ledger consequence and next stage.** A positive corrected lower confidence bound with insufficient artifact bounds would justify a later audited rejection of the scoped artifact-only explanation. An artifact correction that removes the gain would block a positive method interpretation, without proving every RESTART configuration fails. Unbounded corrections mean infeasible; a wide bounded interval means imprecise. Pilot findings leave claim status unchanged; an executable design proceeds to S6 pre-flight, followed by execution and audit. [INFER]

## 2. Test whether baseline mixtures erase the frontier advantage

**Target.** C-0117 (matched-cost baseline mixtures explain the apparent advantage), conditional on Proposal 1 supplying valid labels and cost accounting. [OBS:knowledge/claims.jsonl] [INFER]

**What is measured.** For a frozen measured baseline set \(\mathcal B\), estimate
\[
F(k)=\max_{\substack{w_b\geq0,\ \sum_b w_b=1\\
\sum_b w_bK_b\leq k}}\sum_b w_bA_b,
\qquad
g=A_R-F(K_R).
\]
Here \(R\) denotes the existing RESTART policy. Mixture assignments are independent of answer correctness and do not introduce an answer-time check. [INFER]

| Competing explanation | Quantitative prediction |
|---|---|
| Comparator mismatch explains the advantage. | \(g\leq0\), even if RESTART beats individual baseline configurations. [OBS:knowledge/claims.jsonl] |
| RESTART exceeds the frozen measured frontier. | \(g>0\); a positive lower confidence bound rejects comparator mismatch for that baseline set and population. [INFER] |
| Available baselines are incomplete or unmatched. | Only a restricted-panel frontier is identifiable; full-frontier superiority remains unknown. [INFER] |

**Smallest setup.** First evaluate the corrected E-0100 panel containing ONE, the project’s ASC-2 agreement-stopping implementation, and ALWAYS-SHORTER. Those arms are explicitly implemented in the inspected scorer. This is a useful falsification screen, but cannot establish superiority over missing baselines. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

For the complete comparison, require matched measurements of the baseline configurations named in C-0100, including Progressive-Hint Prompting, length-based sampling, online confidence stopping, provenance selection, and agreement stopping. Freeze their executable definitions and cost accounting before evaluation; do not substitute historical points or terminal-confidence selection for an unmeasured online policy. [OBS:knowledge/claims.jsonl] [INFER]

Use simultaneous uncertainty bounds for all arm accuracies and costs, and optimize \(g\) over that confidence region. This accounts for selecting the strongest mixture and uncertainty in its cost. A confidence interval for a mixture chosen on the same evaluation rows and then treated as fixed is insufficient. [INFER]

**Known-answer sanity check.** In a synthetic population, place the candidate exactly on a known baseline chord; the population gap must be zero. Add a third baseline above that chord; the frontier calculation must recognize that the candidate is below the expanded frontier. These are planted mathematical cases, not empirical forecasts. [SPEC]

**Estimated GPU-hours.** **0 GPU-hours** for the restricted existing-panel diagnostic. Fresh complete-baseline acquisition has **unknown cost** until Claude supplies a throughput dry run and the endpoint-specific MDE. Any subsequent acquisition proposal must fit the 16 GPU-hour per-experiment cap and pass the detectable-effect gate; no fresh run is authorized by an unsupported runtime estimate. [INFER]

**Ledger consequence and next stage.** A corrected upper bound \(g\leq0\) against even the restricted frontier undermines the current configuration’s superiority claim. A positive restricted gap motivates completing the baseline panel, not rejecting C-0117 globally. A positive simultaneous lower bound against the complete frozen panel supports confirm-tier testing after S6; an interval spanning zero is imprecise. Pilot results do not promote claims. [INFER]

## 3. Separate within-problem submission decline from difficulty mixing

**Targets.** C-0113 (submission hazard declines within problems) versus C-0114 (problem heterogeneity explains the pooled decline while within-problem hazard is constant). This diagnostic explains submission dynamics, not correctness or optimal restart timing. [OBS:knowledge/claims.jsonl] [INFER]

**What is measured.** Fit a competing-risk model for submission and terminal non-submission. Treat the fixed token cap as administrative censoring, but treat crashes, context exhaustion, and other terminal failures as competing events rather than automatically assuming independent censoring. [INFER]

For elapsed generated tokens \(t\), define submission intensity
\[
\lambda_i(t)=
\begin{cases}
a_i,&t\leq t_0,\\
a_i e^\beta,&t>t_0,
\end{cases}
\]
where \(i\) indexes problems and the proposed diagnostic split is \(t_0=19{,}000\) tokens, half the existing cap. This split is a design choice, not an estimated breakpoint. Execution-block effects and failure processes must be specified before fitting. [SPEC]

Under the constant-hazard restriction, the conditional probability of submission over an uninterrupted exposure interval of length \(d\), absent competing events, is \(1-e^{-a_i d}\). Under declining hazard, the late-interval probability becomes \(1-e^{-a_i e^\beta d}\) with \(\beta<0\). [INFER]

| Competing explanation | Quantitative prediction |
|---|---|
| Within-problem submission decline. | \(\beta<0\) after accounting for problem and execution conditions. [OBS:knowledge/claims.jsonl] |
| Problem heterogeneity with constant within-problem hazard. | \(\beta=0\), despite a potentially negative pooled trend. [OBS:knowledge/claims.jsonl] |
| Neither restricted model fits. | Poor predictive calibration, an increasing hazard, or execution-dependent effects prevent choosing either explanation. [INFER] |

**Smallest setup.** Use each of the six fresh attempts per Euler problem once, rather than treating cyclic pairings as additional attempts. Require terminal token exposure, submission status, failure kind, session identity, and retry provenance. Fit problem-specific submission rates jointly with the common late effect, and assess finite-sample calibration under simulations matching the panel’s repeated-attempt structure. Six attempts per problem may provide inadequate late exposure; that limitation must appear in the computed MDE. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [INFER]

Retain token/logit availability and execution conditions in the report. Missing historical logits must be declared missing; they cannot be reconstructed from aggregate confidence. No additional timeout or continuation experiment is proposed. [INFER]

**Known-answer sanity check.** Simulate heterogeneous constant-rate problems and verify that the diagnostic distinguishes a pooled decline from a within-problem decline. Separately simulate a known negative \(\beta\), then add terminal failures to test whether incorrect censoring handling creates spurious evidence. [SPEC]

**Estimated GPU-hours.** **0 GPU-hours** if the retained fresh records contain the required exposures and failure provenance. Otherwise mark this diagnostic infeasible and defer acquisition until a numerical effect and power justification exist. [INFER]

**Ledger consequence and next stage.** A precise negative \(\beta\) rejects C-0114’s constant-hazard restriction but does not prove a latent runaway state. A precise positive coefficient contradicts both stated restrictions; an interval spanning zero is imprecise, not proof of constant hazard. Audited results feed S2 gap analysis; they cannot establish accuracy preservation or a better restart policy by themselves. [INFER]

## Why the top proposal beats the others

The accounting audit addresses observable weaknesses in the actual scorer and generator, costs no GPU time, and determines whether the frontier comparison is interpretable. The mixture test is next because it directly answers the thread’s scientific question. The hazard diagnostic ranks third because submission timing alone cannot establish a better accuracy–tokens trade-off, even if its mechanism contrast is resolved. [OBS:~/SJ/POSTECH/nlp/poc/restart_confirm.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]
```brief
I reviewed C-0102 (improving natural-language proof generation without answer-time checking) against the supplied ledger and verified proof-evaluation papers. The ledger provides no direct experimental evidence for this claim, so the five hypotheses below are reasoning only. They distinguish generation truncation, persistent early reasoning choices, accumulated local errors, problem-difficulty confounding, and evaluation artifacts. We do not know yet which mechanism matters; the cheapest useful first measurement is an offline audit of completion and first material errors in fully logged baseline proofs, with human grading costs reported separately.
```

**Scope and evidence**

C-0102 is an open problem, not an established observation that shorter proofs or generation-side interventions improve accuracy. Its ledger entry contains no supporting experiment. The supplied workspace also contains neither a previous decision nor active experiment artifacts for this thread. [OBS:knowledge/claims.jsonl] [OBS:/tmp/fl_df_2sago]

The evaluation resources have different purposes:

- [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*](https://arxiv.org/abs/2506.21621), arXiv:2506.21621, provides human-evaluated generated proofs and studies the distinction between final-answer accuracy and proof validity. Its existing labels do not establish the validity of newly generated proofs. [FACT:arXiv:2506.21621] [INFER]
- [*Reliable Fine-Grained Evaluation of Natural Language Math Proofs*](https://arxiv.org/abs/2510.13888), arXiv:2510.13888, introduces ProofBench and the ProofGrader evaluator. Fine-grained proof scores and binary whole-proof validity are different endpoints; evaluator performance does not make its judgments ground truth on our generator. [FACT:arXiv:2510.13888] [INFER]
- [*Towards Robust Mathematical Reasoning*](https://arxiv.org/abs/2511.01846), arXiv:2511.01846, distinguishes IMO-ProofBench, for proof generation, from IMO-GradingBench, for evaluating grading. The latter is useful for grader calibration rather than automatically supplying a new proof-generation population. [FACT:arXiv:2511.01846] [INFER]

All proposed measurements keep grading offline. None supplies correctness feedback to the generator or uses judged selection as a headline result.

Let \(Y\) denote adjudicated whole-proof validity, \(K\) the fully charged token cost in thousands, and \(i\) the problem. Report accuracy \(E[Y]\), mean cost \(E[K]\), and
\[
U=100E[Y]-0.5E[K].
\]
The hypotheses below describe distinct mechanisms under explicit simplifying assumptions. Their signatures distinguish the pure models; several mechanisms may coexist. [INFER]

**1. Generation truncation hides otherwise valid completions**

**Mechanism.** The generator can construct a valid proof, but the output cap interrupts the argument before completion. Additional budget helps by allowing completion, rather than correcting reasoning. [SPEC]

**Model and unique prediction.** Let \(T\) be the token position of natural completion and \(V\) indicate whether that completed proof is valid. In the pure censoring model, conditional on problem \(i\), \(V\) is independent of \(T\), with probability \(p_i\). At cap \(b\),
\[
A_i(b)=p_iF_i(b),\qquad F_i(b)=P(T\le b\mid i).
\]
Consequently,
\[
A_i(b_2)-A_i(b_1)=p_i\{F_i(b_2)-F_i(b_1)\}.
\]
With identical generation prefixes, every accuracy gain must come from previously capped trajectories; validity among naturally completed trajectories remains \(p_i\). This completion-mediated equality, rather than a generic benefit from longer outputs, is the distinguishing prediction. [INFER]

**Falsification.** Reject the pure model if completion increases but validity does not increase by the calibrated prediction, or if completed-proof validity systematically varies with completion length within problems. An interval too wide to resolve the discrepancy is inconclusive. [INFER]

**Evidence for and against.** C-0040 (resource and truncation patterns in stored formal proofs) records generation-truncated attempts, making censoring plausible in a neighboring setting. However, formal execution errors are distinct from generation truncation, and neither observation establishes recoverable natural-language proofs. [OBS:knowledge/INDEX.md] [INFER]

**Prior: medium.** Truncation is a concrete failure mechanism, but useful recoveries on this population are unknown. [INFER]

**Solution space if true.** Completion-aware allocation of generation budget becomes relevant. [INFER]

**2. An early reasoning choice creates persistent success or failure**

**Mechanism.** Early generation commits to a mathematical route that strongly constrains subsequent success. Sampling more suffixes from the same prefix preserves that route, whereas fresh attempts can choose another route. [SPEC]

**Model and unique prediction.** For a fixed problem, let the early route be \(Z\in\{0,1\}\), with \(P(Z=1)=\pi_i\), and let suffix success probabilities be \(q_{i1}\) and \(q_{i0}\). Assume suffix samples are independent conditional on the route. Two continuations sharing a prefix then satisfy
\[
\operatorname{Cov}(Y_1,Y_2\mid i,\text{shared prefix})
=\pi_i(1-\pi_i)(q_{i1}-q_{i0})^2.
\]
Independent fresh routes have zero covariance conditional on the problem under this model. The distinguishing signature is excess shared-prefix outcome dependence, accompanied by recurring route-specific defects after matching completion and inference exposure. [INFER]

**Falsification.** Reject a prespecified material route effect if shared-prefix dependence is smaller than its registered minimum and offline annotations show no corresponding persistence of route-specific defects. Positive covariance alone is insufficient: other prefix properties can also cause it. [INFER]

**Evidence for and against.** C-0023 (context-sensitive errors in selected formal proof obligations) motivates examining upstream dependencies rather than treating every downstream error independently. It does not establish a latent route mechanism in natural-language generation; C-0102 supplies no relevant branch experiment. [OBS:knowledge/INDEX.md] [OBS:knowledge/claims.jsonl] [INFER]

**Prior: medium.** Dependency persistence is plausible, but its magnitude and observability through permitted generation traces are unknown. [INFER]

**Solution space if true.** Managing persistence of generation state becomes relevant, subject to demonstrating usable signals without judging candidates. [INFER]

**3. Necessary reasoning steps accumulate local error risk**

**Mechanism.** Failure arises through repeated opportunities for a new unsupported inference, even when the initial route is sound. More logically necessary steps expose the proof to more opportunities for failure. [SPEC]

**Model and unique prediction.** Let \(M\) be the number of necessary inference steps in the submitted argument. Suppose each step has conditional error probability \(\epsilon_i\), given that earlier necessary steps are valid:
\[
P(Y=1\mid i,M)=(1-\epsilon_i)^M.
\]
If \(J\) denotes the first material error,
\[
P(J=j\mid i)=(1-\epsilon_i)^{j-1}\epsilon_i,
\qquad
\frac{P(Y=1\mid i,M+d)}{P(Y=1\mid i,M)}
=(1-\epsilon_i)^d.
\]
The distinguishing prediction is approximately constant first-error hazard per necessary inference, with validity decreasing multiplicatively with inference count among completed proofs. Raw token length is not interchangeable with inference count. [INFER]

**Falsification.** Reject the constant-hazard model if held-out first-error locations show strong early concentration or another systematic hazard pattern, or if its fitted survival curve fails to predict completed-proof validity. Association between length and failure alone does not establish this mechanism. [INFER]

**Evidence for and against.** The project’s context-sensitive formal-proof observations support separating first errors from consequences. They provide no evidence for constant local hazard, independence from reasoning route, or a causal effect of proof length. [OBS:knowledge/INDEX.md] [INFER]

**Prior: medium.** Accumulated reliability loss is plausible; constant hazard is deliberately restrictive and readily falsifiable. [INFER]

**Solution space if true.** Reducing necessary inferential exposure while preserving a complete argument becomes relevant. [INFER]

**4. Problem difficulty creates the apparent length–accuracy relationship**

**Mechanism.** Harder problems produce longer attempts and lower validity. A pooled association therefore need not imply that shorter attempts are better within a problem. This is a sampling/composition explanation, not a generation improvement. [SPEC]

**Model and unique prediction.** Among adequately budgeted, completed attempts, suppose
\[
Y\perp K\mid i,\qquad P(Y=1\mid i)=p_i,\qquad E[K\mid i]=\mu_i.
\]
Then
\[
\operatorname{Cov}(Y,K)=\operatorname{Cov}_i(p_i,\mu_i),
\]
which can be negative even though every within-problem covariance is zero. For exchangeable correctness-discordant pairs, the tie-adjusted probability that the shorter attempt is correct is exactly \(1/2\). The distinguishing signature is a pooled length association that disappears within problems and completion strata. [INFER]

**Falsification.** A reproducible within-problem association exceeding a registered practical margin rejects the pure composition model, provided evaluation errors and execution differences have been addressed. [INFER]

**Evidence for and against.** C-0054 (shorter-attempt discrimination on MathConstruct) records evidence against a difficulty-only explanation on its particular computation population. That result neither establishes nor rejects the same explanation for natural-language proofs. [OBS:knowledge/INDEX.md] [INFER]

**Prior: medium.** Difficulty confounding is a credible default alternative, but the neighboring result prevents treating it as universal. [INFER]

**Solution space if true.** Problem-level resource allocation remains relevant; the pooled association would not justify attempt-level decisions. [INFER]

**5. Grading or cost-accounting artifacts create apparent gains**

**Mechanism.** A grader may reward presentation, partial progress, or a correct conclusion despite an invalid proof. Separately, omitted retries or discarded generations can make an expensive procedure appear efficient. [SPEC]

**Model and unique prediction.** Let \(\widetilde Y\) be the recorded validity label. For arm \(a\), define false-positive probability \(f_a\), false-negative probability \(g_a\), true accuracy \(p_a\), and omitted mean cost \(m_a\), in thousands of tokens. Then
\[
E[\widetilde Y_a]=p_a(1-g_a)+(1-p_a)f_a.
\]
Writing \(B_a=E[\widetilde Y_a]-p_a\), the apparent arm contrast is
\[
\Delta\widetilde U
=\Delta U+100(B_a-B_b)+0.5(m_a-m_b).
\]
The pure artifact hypothesis predicts that correcting labels and costs removes the apparent advantage, without changing generated proofs. None of the generation mechanisms predicts that correction alone accounts for the whole effect. [INFER]

**Falsification.** Reject the pure artifact explanation if blinded adjudication and complete accounting preserve a material advantage, with uncertainty in adjudication and missing costs propagated into the contrast. [INFER]

**Evidence for and against.** C-0005 and C-0006 (reconciliation and grading defects in earlier computation evaluations) establish that evaluation problems have occurred in this project. Verified proof-evaluation research also distinguishes proof validity from answer correctness and studies evaluator error. Neither establishes that our future proof results will be artifacts. [OBS:knowledge/INDEX.md] [FACT:arXiv:2506.21621] [FACT:arXiv:2510.13888] [INFER]

**Prior: medium.** Evaluation dependence is credible enough to audit first, but there is no current Part P gain to explain away. [INFER]

**Solution space if true.** Valid evaluation and accounting must precede any inference about generation improvements. [INFER]

**Discrimination table**

The cells are conditional predictions of the models above, not measured outcomes. “Unrestricted” means that the hypothesis alone does not determine that measurement. [INFER]

| Hypothesis | Coupled generation caps | Shared-prefix versus fresh attempts | Offline first-error locations | Within-problem length association | Adjudication and full accounting |
|---|---|---|---|---|---|
| Truncation | Accuracy gain equals predicted completion recovery. | No necessary excess dependence after censoring controls. | Newly completed valid proofs lack material errors. | No residual association under the stated independence assumption. | Completion-mediated gain persists. |
| Early route persistence | Longer generation need not escape an unsuccessful route. | Shared prefixes produce excess dependence and recurring route defects. | Errors or missing dependencies concentrate by route. | Can remain; sign is unrestricted. | Route signature persists. |
| Local error accumulation | Completion and increased error exposure can oppose each other. | No route-specific excess after matching relevant state and exposure. | Conditional hazard is approximately constant per necessary inference. | Validity falls with necessary inference count. | Survival relationship persists. |
| Difficulty composition | No material effect after completion is saturated. | No excess dependence under the pure model. | No required pattern within problems. | Pooled association vanishes; pair rate is \(1/2\). | Pooled confounding remains visible. |
| Evaluation/accounting artifact | Apparent cap effects can reflect grading or omitted cost. | Apparent dependence need not survive adjudication. | Recorded and adjudicated defects disagree systematically. | Apparent association weakens after correction. | Correction accounts for the apparent advantage. |

**Highest expected discrimination per GPU-hour**

Choose **one offline joint audit of completion status, first material proof defect, and final validity on a fresh, fully logged baseline capability panel**. This can separate censoring from completed-but-invalid reasoning, distinguish early concentration from distributed errors, and expose grader discrepancies using the same generated artifacts. Its expected value is higher than immediately adding a trained policy because the target generator’s valid-proof yield is still unknown. This ranking is a reasoned assessment, not a measured cost comparison. [INFER]

The panel should contain independent attempts on the same problems. Offline annotations must distinguish an abandoned mistake from an unsupported dependency retained in the submitted argument; only the latter invalidates that argument. Annotators should be blind to experimental arm and existing automated scores, with disagreements adjudicated before interpreting gains. Claude would perform generation and annotation; Codex would review the retained evidence. [INFER]

The audit has no additional generation cost once suitable traces exist, but suitable target traces are not supplied here. Baseline generation and expert annotation therefore remain real costs. This measurement will not by itself establish causal route persistence: shared-prefix branching is a subsequent discriminating measurement if the initial audit warrants it. [OBS:/tmp/fl_df_2sago] [INFER]

Retain complete outputs, token counts for every incurred stage, available logits/log-probabilities, finish reasons, truncation, retries, execution lineage, and failure kinds. An unavailable trace field is missing evidence, not a zero-valued observation. Human grading expense and offline evaluator tokens should be reported separately from deployment cost, while remaining included in the research resource account. [INFER]

**Power and interpretation boundary**

No numerical detectable effect is justified from the supplied material: target-population variance, valid-proof yield, and annotation reliability are unknown. The equations above are quantitative model predictions, not calibrated effect-size forecasts. [OBS:knowledge/claims.jsonl] [INFER]

Before a paired comparison runs, define
\[
D_i=100(\bar Y_{i,a}-\bar Y_{i,b})
-0.5(\bar K_{i,a}-\bar K_{i,b}),
\qquad
\mathrm{MDE}_U\approx\frac{2.80s_D}{\sqrt n},
\]
where \(n\) counts independent problem clusters, and uncertainty is assessed with a paired, problem-clustered bootstrap. Repeated continuations do not increase the number of independent problems. A corresponding accuracy calculation uses the paired validity difference. [INFER]

Claude must supply a justified variance estimate or conservative bound, freeze the practically relevant effect, and compute the gate before execution. If the detectable effect exceeds the plausible effect, redesign rather than run that comparison. A capability screen also needs a prespecified precision target; it cannot silently become an underpowered mechanism test. [INFER]

Unavailable execution or valid grading makes a test **infeasible**; a sufficiently precise contradictory result **falsifies** its scoped prediction; a wide interval is **imprecise**. None establishes permanent model incapability or revives a graveyard proposal. No claim status changes are warranted by this S3 analysis. [INFER]
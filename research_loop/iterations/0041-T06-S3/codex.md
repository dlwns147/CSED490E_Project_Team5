C-0101 asks whether label-free reinforcement learning with Qwen3-8B and low-rank adaptation (LoRA) can reduce MathConstruct token costs while preserving accuracy on families excluded from training; its ledger entry contains no supporting experiments yet. [OBS:knowledge/claims.jsonl] Six mechanisms could explain success, failure, or an apparent improvement, and the existing shorter-answer signal does not distinguish them. [INFER] My first-choice measurement is a fresh, termination-stratified reward–correctness covariance screen, followed by matched updates only when the signal and detectable effect justify them. [INFER]

The analysis below concerns Part B in the standard no-check setting: correctness labels are available for offline evaluation and the explicitly supervised baselines, but not to the label-free reward or the deployed solver. It refines the training questions already catalogued in thread T01, which owns the earlier label-free reinforcement-learning investigation; its pending historical-data work does not establish fresh-model transfer. [OBS:knowledge/INDEX.md] [OBS:STATE.yaml]

**Evidence and common mathematical model.** The ledger records a historical shorter-is-right association on MathConstruct, but supplies no fresh Qwen3-8B training result. [OBS:knowledge/INDEX.md] The verified paper *ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning* defines its target using the shortest **correct** response, while *L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning* optimizes accuracy and length compliance. Their baseline implementations therefore require explicit supervision accounting; neither should be classified as label-free merely because it rewards length. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697] [ShorterBetter](https://arxiv.org/abs/2504.21370), [L1](https://arxiv.org/abs/2503.04697)

For problem \(i\), let \(Y\) denote specification-valid correctness, \(K\) fully charged tokens in thousands, \(Z\) the joint termination/submission/failure state, and \(R\) a frozen reward. Under the **idealized distribution-reweighting model**
\[
\pi_{i,\eta}(\tau)=
\frac{\pi_{i,0}(\tau)e^{\eta R(\tau)}}{\mathbb E_i[e^{\eta R}]},
\]
differentiation at \(\eta=0\) gives
\[
A_i'=\operatorname{Cov}_i(Y,R),\qquad
K_i'=\operatorname{Cov}_i(K,R),\qquad
U_i'=100A_i'-0.5K_i'.
\]
These are local mathematical predictions, not measured effects or guarantees for LoRA optimization; group-derived rewards require freezing the reference group or defining the corresponding expected reward. [INFER]

For an actual parameter update \(\theta_\eta=\theta+\eta u_R\), the relevant prediction instead is
\[
\Delta A_q=\eta\,\nabla_\theta A_q^\top u_R+O(\eta^2),
\qquad
\Delta K_q=\eta\,\nabla_\theta K_q^\top u_R+O(\eta^2),
\]
where \(q\) is the declared evaluation distribution. A positive covariance screen can coexist with an unfavorable parameter update. [INFER]

1. **H1 — Efficient successful trajectories receive transferable reward.**

   **Mechanism.** Shortness distinguishes efficient successful trajectories from unsuccessful, prolonged search even among attempts with the same termination state. Training can increase those trajectories’ probability on previously unseen families. [SPEC]

   **Distinct prediction and model.** Define
   \[
   W_R=\mathbb E_i\mathbb E_{Z\mid i}
   [\operatorname{Cov}(Y,R\mid i,Z)].
   \]
   The correctness-aligned version predicts \(W_R>0\), together with a positive held-out accuracy directional derivative and a negative held-out token derivative. Thus the small-update prediction is
   \[
   \Delta A_{\rm heldout}>0,\quad
   \Delta K_{\rm heldout}<0,\quad
   \Delta U_{\rm heldout}>0
   \]
   to first order. This conjunction distinguishes transferable alignment from termination composition, training interference, and family-specific learning. [INFER]

   **Falsifier.** A sufficiently precise nonpositive residual covariance rejects the proposed correctness-alignment mechanism; an accurately predicted harmful held-out update rejects its transfer component. Either finding leaves open the separate possibility of accuracy-neutral compression. [INFER]

   **Evidence and prior.** The historical shorter-answer association provides indirect support, but the ledger does not establish termination-controlled alignment or transfer to Qwen3-8B. [OBS:knowledge/INDEX.md] ShorterBetter reports efficient reasoning after correctness-informed training, which supports feasibility of compression but not the label-free mechanism. [FACT:arXiv:2504.21370] **Prior: medium**, because the observational precursor exists but both crucial transfer steps remain untested. [SPEC]

   **Solution space if true.** Label-free efficiency learning with demonstrated correctness alignment becomes scientifically motivated. [INFER]

2. **H2 — Termination composition explains the apparent shortness signal.**

   **Mechanism.** Long attempts are disproportionately truncated or fail to submit an answer; length primarily identifies these failure states. A reward may improve completion behavior without improving reasoning among comparable completed attempts. [SPEC]

   **Distinct prediction and model.** The law of total covariance gives
   \[
   \mathbb E_i\operatorname{Cov}_i(Y,R)
   =
   W_R+
   \mathbb E_i\operatorname{Cov}_{Z\mid i}
   \big(\mathbb E[Y\mid i,Z],\mathbb E[R\mid i,Z]\big).
   \]
   The pure termination explanation predicts \(W_R=0\): the entire covariance comes from the second term. If training changes only termination proportions, then
   \[
   \Delta A_i=\sum_z
   \big(w_{i,z}^{\,1}-w_{i,z}^{\,0}\big)a_{i,z}^{\,0},
   \]
   where \(w_{i,z}^{\,t}\) is the probability of state \(z\) before or after training and \(a_{i,z}^{\,0}\) is baseline correctness within that state. [INFER]

   **Falsifier.** Positive residual covariance with adequate precision, or an accuracy change exceeding the termination-composition prediction, rejects the pure explanation. Conditioning on termination alone cannot establish causal mediation because termination is itself affected by generation behavior. [INFER]

   **Evidence and prior.** The project explicitly lists termination confounding and incomplete historical termination records as unresolved questions. [OBS:knowledge/INDEX.md] **Prior: medium**, because the mechanism matches a documented uncertainty but lacks fresh measurements. [SPEC]

   **Solution space if true.** Completion reliability becomes the relevant training target, with claims scoped separately from improved mathematical reasoning. [INFER]

3. **H3 — Majority reward reinforces a prevalent wrong answer.**

   **Mechanism.** Agreement rewards favor a common answer regardless of validity. For construction problems, probability can also be distributed across several valid answers while concentrating on one invalid answer. [SPEC]

   **Distinct prediction and model.** Let \(q_a\) be the probability of answer class \(a\), \(V\) the set of valid classes, and \(m\notin V\) a frozen wrong modal class. For reward \(R(a)=\mathbf1[a=m]\), idealized reweighting predicts
   \[
   A=\sum_{a\in V}q_a,\qquad
   A'=-q_mA<0,\qquad
   q_m'=q_m(1-q_m)>0.
   \]
   Thus majority reward and wrong-mode probability rise while validity falls on the prespecified wrong-mode stratum. This prediction concerns a frozen local reward; it is not a universal ceiling on adaptive majority-reward training. [INFER]

   **Falsifier.** The mechanism cannot explain failure if the frozen modal classes are valid, or if adequately resolved small updates do not increase wrong-mode probability and decrease correctness on the affected stratum. Answer normalization must be fixed first so parser collisions are not mistaken for mathematical agreement. [INFER]

   **Evidence and prior.** *TTRL: Test-Time Reinforcement Learning* verifies majority-derived rewards as an existing label-free baseline and reports successful training elsewhere; it supplies counterevidence to any blanket claim that majority reward necessarily fails. [FACT:arXiv:2504.16084] [TTRL](https://arxiv.org/abs/2504.16084) **Prior: medium**, because the failure mechanism is mathematically possible but its prevalence in these fresh rollouts is unknown. [SPEC]

   **Solution space if true.** Research on reward reliability under multimodal valid answers becomes justified. [INFER]

4. **H4 — Shared LoRA parameters turn useful local signals into harmful updates.**

   **Mechanism.** Improving reward on one problem changes the shared model on other problems. Those cross-problem effects can outweigh locally favorable reward–correctness relationships even on the training distribution. [SPEC]

   **Distinct prediction and model.** For a simplified update with fixed optimizer preconditioner \(M\), problem weights \(w_i\), and reward gradients \(g_{R,j}\),
   \[
   G_{\rm train}
   =\sum_{i,j}w_iw_j\nabla A_i^\top M g_{R,j}
   =D+O,
   \]
   where \(D\) contains same-problem terms and \(O\) cross-problem terms. The interference explanation predicts
   \[
   D>0,\qquad O<-D,\qquad
   \Delta A_{\rm train}\approx\eta(D+O)<0.
   \]
   Its distinguishing signature is harmful **training-distribution** transfer despite positive local terms, rather than failure only on unseen families. The prediction must be reconciled with the actual optimizer’s clipping, normalization, momentum, and regularization. [INFER]

   **Falsifier.** A sufficiently precise nonnegative cross-problem contribution, or an observed update inconsistent with the predicted negative training derivative, rejects this local interference explanation. [INFER]

   **Evidence and prior.** Shared-parameter interference is already a parked hypothesis in the project index; no empirical gradient evidence is supplied here. [OBS:knowledge/INDEX.md] **Prior: low**, relative to the simpler reward and termination explanations, because its decisive quantities remain unmeasured. [SPEC]

   **Solution space if true.** Optimizer-aware transfer analysis becomes necessary before treating a reward screen as evidence of trainability. [INFER]

5. **H5 — The learned efficiency signal is specific to training families.**

   **Mechanism.** Training favors short procedures that work for the observed construction families but do not transfer to different mathematical structures. Reward quality and optimization can both be adequate on training families while deployment performance deteriorates. [SPEC]

   **Distinct prediction and model.** For the same actual update direction \(u_R\), define
   \[
   G_{\rm train}=\nabla A_{\rm train}^{\top}u_R,\qquad
   G_{\rm new}=\nabla A_{\rm new}^{\top}u_R.
   \]
   The negative-transfer version predicts
   \[
   G_{\rm train}>0,\quad G_{\rm new}<0,
   \]
   with token derivatives negative in both populations. Consequently,
   \[
   \Delta A_{\rm train}-\Delta A_{\rm new}
   =\eta(G_{\rm train}-G_{\rm new})+O(\eta^2)>0.
   \]
   Unlike H4, this mechanism permits successful optimization on the training distribution. [INFER]

   **Falsifier.** Positive accuracy transfer and reduced token cost on independently held-out families, consistent with the local predictions, reject this negative-transfer version. A wide interval around zero does not. [INFER]

   **Evidence and prior.** The focus claim explicitly requires disjoint training and test families, but provides no transfer observations. [OBS:knowledge/claims.jsonl] **Prior: medium**, because family-dependent solution procedures make transfer uncertain, although no failure has been observed here. [SPEC]

   **Solution space if true.** The research problem becomes transferable efficiency learning rather than reward calibration alone. [INFER]

6. **H6 — Evaluation or accounting creates the apparent improvement.**

   **Mechanism.** Changed output formatting affects grading, failed attempts disappear from denominators, or omitted rollout/retry costs make an arm appear cheaper. This is the deliberately boring explanation. [SPEC]

   **Distinct prediction and model.** Let recorded correctness be \(\widetilde Y=Y+e\), and recorded cost be \(\widetilde K=K-m\), where \(m\) is omitted cost in thousands of tokens. For a method-minus-baseline contrast,
   \[
   \Delta\widetilde U-\Delta U
   =100\Delta\mathbb E[e]+0.5\Delta\mathbb E[m].
   \]
   The complete-artifact hypothesis predicts that these corrections account for the apparent advantage and that the corrected accuracy–tokens comparison no longer improves. [INFER]

   **Falsifier.** The advantage survives specification-valid grading, fixed denominators, complete cost accounting, and a bound on differential error too small to explain the effect. [INFER]

   **Evidence and prior.** The project record describes previous grader/specification defects and missing execution-cost evidence; these establish a reason to audit, not evidence that the fresh comparison is defective. [OBS:CHARTER.md] **Prior: medium**, because the project has relevant precedents but no current discrepancy. [SPEC]

   **Solution space if true.** A valid comparison becomes possible after repairing the instrument; the artifact itself supplies no new method claim. [INFER]

**Discrimination table.** Predictions below refer to each mechanism as the dominant explanation; mechanisms can coexist. “Unrestricted” means that the hypothesis makes no distinguishing prediction for that measurement. [INFER]

| Hypothesis | Termination-stratified reward screen | Wrong-mode probability after update | Training-distribution update | Unseen-family update | Grading and cost reconciliation |
|---|---|---|---|---|---|
| H1: transferable alignment | Residual correctness covariance is positive. | No required increase. | Accuracy is preserved or improved as tokens fall. | Favorable accuracy and token derivatives transfer. | Advantage survives. |
| H2: termination composition | Residual covariance is zero; between-state covariance explains the signal. | Unrestricted. | Accuracy change follows the termination-mixture equation. | Any benefit follows changed termination proportions. | Composition explanation survives. |
| H3: wrong-mode reinforcement | Majority reward is negatively aligned on wrong-mode problems. | Frozen wrong-mode probability increases. | Correctness falls on that stratum. | Effect depends on wrong-mode prevalence. | Harm survives valid grading. |
| H4: parameter interference | Local alignment may be positive. | Unrestricted. | Negative cross-problem terms overwhelm positive local terms. | No additional family gap is required. | Harm survives reconciliation. |
| H5: family-specific learning | Training-family alignment is positive. | Unrestricted. | Accuracy improves while tokens fall. | Accuracy derivative reverses while tokens still fall. | Transfer gap survives reconciliation. |
| H6: measurement artifact | Recorded and validated alignment disagree, or cost records are incomplete. | Recorded changes may reflect parsing. | Apparent gains shrink after correction. | Apparent gains shrink after correction. | Corrections explain the advantage. |

**Highest expected discrimination per GPU-hour.** Select the **fresh within-problem reward–correctness covariance decomposition by termination state**, using one shared, fully logged Qwen3-8B rollout panel. It directly separates residual alignment from termination composition, exposes negative majority-reward alignment, and supports the necessary grading/accounting audit without first paying for several training runs. This ranking is a reasoned cost assessment, not a measured throughput result. [INFER]

The screen should preserve complete token accounting, sampled-token log probabilities where available, exact finish reasons, truncation, submission status, tool execution provenance, failures, and session lineage. Claude performs extraction, labeling, and computation; Codex reviews the resulting records. Offline labels must remain outside the label-free rewards. [INFER]

The screen cannot resolve H4 or H5: those require actual matched updates and evaluation on disjoint families. Diagnostic family-held-out data should be separated from the final confirmation set, and a majority-reward arm trained only on training families should be described as a TTRL-style adaptation of the reward, with that protocol difference explicit. [INFER]

Before any discriminating run, the next design must compute
\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n
\]
for the paired problem-level endpoint, using a problem-clustered bootstrap and an explicit plausible effect from the model. The supplied evidence does not provide the fresh variance or effect needed to certify a powered run. Generalization across families and training randomness also requires uncertainty beyond repeated generations of the same problems; continuation seeds do not supply independent training replications. [INFER]

Every eventual arm must report accuracy, fully charged tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\) beside the measured baselines. Training and reward-generation costs need separate reporting and an explicit amortization population if included in deployment utility. A nonsignificant accuracy decrease does not establish stable accuracy; failure to execute, a contradicted prediction, and an interval too wide to decide must remain separate outcomes. [INFER]

No new measurement, experiment execution, or claim-status change is reported here.
I reviewed the training claims, prior synthesis, experiment records, and relevant literature. The strongest candidate problem is whether agreement rewards lose correctness information when a construction problem admits many different valid answers; capability limits and transfer to unseen families remain important but less novel questions. [INFER] E-0102 (the fresh Qwen3-4B capability and reward screen) has no usable result: its execution record reports a blocked run, and its audit records no jobs and no passed sanity test. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/exec_stdout.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/audit.json]

**Scope and evidence limits**

C-0101 (label-free training for cheaper MathConstruct solutions) and C-0103 (training-family improvement accompanied by unseen-family accuracy loss) still specify Qwen3-8B, whereas the recorded training target and E-0102 specify Qwen3-4B. The problems below concern the intended **tool-free Qwen3-4B setting**; they do not silently change or resolve the existing 8B claims. [OBS:knowledge/claims.jsonl] [OBS:experiment/prereg.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

All proposed checks are diagnostic experiments, not new solution methods. Generation uses no answer-time checker or model judge; correctness is assessed offline. No measurements, labels, code changes, or experiments were produced in this review.

**1. Does valid-answer diversity make majority rewards anti-informative?**

**Statement — kind: question.** On constructive mathematics problems, does probability spread across distinct valid constructions cause majority-based rewards to favor a concentrated invalid answer? [SPEC]

**Evidence.** MathConstruct evaluates objects satisfying constraints rather than requiring one fixed reference answer. Its benchmark paper therefore establishes a relevant difference from conventional answer-matching tasks, although it does not establish the proposed reward failure on our model. [MathConstruct: Challenging LLM Reasoning with Constructive Proofs](https://arxiv.org/html/2502.10197v2), arXiv:2502.10197. [FACT:arXiv:2502.10197]

The local Part B plan explicitly identifies disagreement between valid constructions as a concern, and E-0102 registers answer-class occupancy and majority-reward alignment measurements. These are documented concerns and planned measurements, not observed Qwen3-4B failures. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [OBS:experiment/prereg.md]

**Mathematical boundary.** For one problem, let \(q_a\) be the probability of canonical answer \(a\), \(y_a\in\{0,1\}\) its offline correctness, and \(p=\sum_aq_ay_a\). For a fixed population modal answer \(m\), rewarding membership in that answer class gives

\[
\operatorname{Cov}(Y,\mathbf1\{a=m\})=q_m(y_m-p).
\]

Consequently, a wrong modal construction gives negative correctness alignment whenever \(p>0\), even if the total probability of valid constructions exceeds that of invalid constructions. This is an exact consequence of the stated model, not a measured result or a prediction that an actual optimizer must collapse. [INFER]

The registered eight-attempt, sample-derived modal reward has additional sampling and tie-breaking effects; the population identity cannot substitute for its empirical evaluation. [OBS:experiment/prereg.md] [INFER]

**Scientific importance; fundamental versus engineering.** The fundamental issue is whether agreement identifies correctness when the solution set is nonunique. Whitespace normalization is an engineering issue; genuinely different valid constructions remain different after faithful normalization. Resolving that distinction would identify a boundary of consensus-based learning, rather than merely a weak parser. [INFER]

**Closest work and remaining gap.** [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/html/2504.16084v3), arXiv:2504.16084, assigns rewards by agreement with an extracted modal answer. [FACT:arXiv:2504.16084] [Understanding and Mitigating Spurious Signal Amplification in Test-Time Reinforcement Learning for Math Reasoning](https://arxiv.org/abs/2604.21327), arXiv:2604.21327, already studies noisy consensus signals and their amplification during optimization. [FACT:arXiv:2604.21327] Therefore, “majority rewards can be wrong” is insufficient novelty; the narrower unresolved issue is failure associated with **valid construction multiplicity**, after separating parser defects, weak capability, and finite-sample ties. [INFER]

**What would make this a non-problem?** The concern weakens if the model concentrates valid probability on a stable canonical construction and majority reward retains positive correctness alignment. Sparse collisions alone establish insufficient information, not harmful alignment. [INFER]

**Cheapest establishing experiment.** Claude can use E-0102’s planned fresh development panel to compare modal-reward correctness alignment with answer-class occupancy, while auditing whether disagreement represents distinct valid objects or parsing failures. The existing registration already includes the principal summaries; additional mechanistic analyses should be declared separately. Estimated generation cost is the existing **2–4 GPU-hours total**, shared with candidate 2, with no additional generation required if the panel becomes available. That estimate remains unmeasured. [OBS:experiment/prereg.md] [SPEC]

**2. Is there enough correctness variation among comparable completions to support a shortness reward?**

**Statement — kind: question.** At the Qwen3-4B capability boundary, does completion-controlled shortness retain meaningful correctness information, or does its apparent value arise entirely from distinguishing completed answers from failed attempts? [SPEC]

**Evidence.** C-0054 (historical shorter-attempt correctness discrimination) records a problem-weighted rate of **0.661**, compared with chance **0.5**, with interval **[0.545, 0.770]** on the historical MathConstruct panel covering **276 instances and generation seeds 1–12**. That is historical evidence under a different model and execution regime, not a fresh tool-free Qwen3 result. [OBS:knowledge/INDEX.md] [OBS:prev/synthesis.md]

E-0102 was designed to separate completion composition from residual association, but its blocked execution supplies no capability, covariance, or power estimate. [OBS:experiment/prereg.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/exec_stdout.md]

**Mathematical boundary.** Let \(Y\) denote correctness, \(R\in[0,1]\) the registered shortness reward, and \(Z\) the recorded termination, submission, and failure state. For each problem \(x\),

\[
\operatorname{Cov}(Y,R\mid x)
=
\mathbb E_Z[\operatorname{Cov}(Y,R\mid x,Z)]
+
\operatorname{Cov}_Z(\mathbb E[Y\mid x,Z],\mathbb E[R\mid x,Z]).
\]

The first term measures residual within-state association; the second measures completion composition. This decomposition is associational and does not identify a causal effect of shortening. [INFER]

Writing \(p_{xz}=P(Y=1\mid x,z)\),

\[
\operatorname{Cov}(Y,R\mid x,z)
=p_{xz}(1-p_{xz})
\bigl(\mathbb E[R\mid Y=1,x,z]-\mathbb E[R\mid Y=0,x,z]\bigr).
\]

Thus bounded-reward alignment vanishes at both a correctness floor and a ceiling. Under independent attempts with success probability \(p\), the probability that an eight-attempt panel contains both outcomes is \(1-p^8-(1-p)^8\); few mixed panels do not by themselves distinguish incapability from near-perfect performance. [INFER]

**Scientific importance; fundamental versus engineering.** This is a fundamental information boundary for learning from observed variation. Missing finish reasons are an instrumentation defect; lack of correctness variation after valid instrumentation is a property of the sampled model–problem regime. Neither establishes a universal inability to learn through shared parameters. [INFER]

**Closest work and remaining gap.** [You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models](https://arxiv.org/html/2511.04902v1), arXiv:2511.04902, already reports dependence on initial capability and training difficulty. [FACT:arXiv:2511.04902] [ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning](https://arxiv.org/html/2504.21370v3), arXiv:2504.21370, already reports collapse under naïve shortest-response targets; its shortest-correct-response target still uses correctness information even when an explicit correctness-reward term is removed. [FACT:arXiv:2504.21370]

The remaining question is narrower: whether fresh, tool-free constructive attempts contain useful shortness information **within comparable completion states**. Generic claims that small models struggle or length penalties collapse would duplicate existing work. [INFER]

**What would make this a non-problem?** A sufficiently precise positive within-state association would reject a completion-only explanation on this panel. A narrow near-zero association with a negative token derivative could instead leave accuracy-neutral compression plausible; positive correctness alignment is not necessary for every efficiency gain. [INFER]

**Cheapest establishing experiment.** The existing E-0102 screen is the appropriate experiment: at most **64 development problems with eight attempts each**, estimated **2–4 GPU-hours**, with a hard **4 GPU-hour** ceiling. Its registered meaningful covariance magnitude is **0.010**. Claude must first obtain the calibration variance and compute

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

where MDE means minimum detectable effect and \(n\) counts independent source-problem clusters. Current power is **unknown**; the preregistration requires stopping before the remaining panel if the projected MDE exceeds 0.010 or cannot be estimated. [OBS:experiment/prereg.md]

**3. Does shortening survive actual optimization and transfer to unseen families?**

**Statement — kind: question.** Can a label-free efficiency update shorten Qwen3-4B outputs without harming unseen-family accuracy, after separating unsuccessful optimization and training-run variability from genuine negative transfer? [SPEC]

**Evidence.** C-0103 predicts a specific sign reversal: training-family accuracy improves while unseen-family accuracy declines, with token reductions in both populations. E-0102 contains no parameter updates and therefore cannot test that prediction. [OBS:knowledge/claims.jsonl] [OBS:experiment/prereg.md]

The historical RFT-R2 experiment—corrected gold-reward reinforcement learning on a tool-using gpt-oss-20b setup—provides a caution about reproducibility. Across **two independent training chains**, evaluated on **126 held-out instances from 44 source problems using generation seeds 1–2**, both chains recorded **71.0% accuracy**, against **73.8%** for the unchanged model. Chain C reduced tokens by **2.90 thousand per attempt**, whereas chain D increased them by **4.19 thousand per attempt**. Their reported utility differences were respectively **−1.33 [−6.57, +4.01]** and **−4.87 [−11.89, +1.76]**, against the unchanged model. These historical records do not establish negative transfer or predict Qwen3 behavior, but they contradict a claim of reproducible shortening in that experiment. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md]

**Mathematical boundary.** For a fixed realized low-rank adaptation direction \(u\), define \(\theta_\eta=\theta_0+\eta u\). For evaluation population \(q\),

\[
\Delta A_q=\eta\,\nabla A_q^\top u+O(\eta^2),
\qquad
\Delta K_q=\eta\,\nabla K_q^\top u+O(\eta^2).
\]

The scoped negative-transfer prediction requires

\[
\nabla A_{\rm train}^{\top}u>0>
\nabla A_{\rm unseen}^{\top}u,
\qquad
\nabla K_{\rm train}^{\top}u<0,\quad
\nabla K_{\rm unseen}^{\top}u<0.
\]

Positive trajectory-level reward covariance does not establish these parameter-space signs. Failure to improve training-family accuracy leaves the specified transfer hypothesis untested. [INFER]

**Scientific importance; fundamental versus engineering.** The fundamental question is whether efficiency learning changes transferable solution behavior or family-specific behavior. Optimizer defects and random update variation are competing explanations that must be excluded before making that attribution. [INFER]

**Closest work and remaining gap.** [PaceReasoner: Label-Free Learning to Answer Briefly from Long Reasoning](https://arxiv.org/html/2610.17900v1), arXiv:2610.17900, already studies label-free brief-answer learning and reports cross-dataset transfer, including Qwen3-4B-Base. Its stated limitations include absent multi-seed variability measurements and a cost metric excluding final-answer tokens and adaptation computation. [FACT:arXiv:2610.17900]

Consequently, label-free brevity and transfer are already addressed in close prior work. The narrower unresolved target is **family-disjoint constructive mathematics, the specified Qwen3 checkpoint, and fully charged accuracy–tokens performance**. [INFER]

**What would make this a non-problem?** Reliable unseen-family accuracy improvement with reduced tokens would contradict the negative-transfer prediction when the same update also improves training-family accuracy and reduces its tokens. Broad intervals, unsuccessful training, or opposite outcomes across training runs would leave different questions unresolved. [INFER]

**Cheapest establishing experiment.** After capability and instrumentation pass, evaluate one small, fixed update from an already contemplated reward arm against the unchanged checkpoint on training-family and diagnostic unseen-family problems. Preserve untouched confirmation families. One update tests that realization only; independent training runs are needed before claiming reproducibility. [INFER]

The prior synthesis gives an **8–16 GPU-hour planning estimate** for an actual-update diagnostic, but throughput and endpoint-specific power remain unverified. The recorded accuracy tolerance is **one percentage point below baseline**; the reward screen’s covariance MDE does not certify precision for that accuracy margin. Claude must compute the paired accuracy and token MDEs before registering the full allocation. [OBS:prev/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

**Ranking**

1. **Valid-answer diversity versus majority reward:** strongest scientific distinction and low marginal verification cost because the planned screen already records answer classes. Its prevalence remains unknown. [INFER]
2. **Capability and completion-controlled shortness:** highest immediate feasibility value, but lower novelty because capability limits and shortening collapse already have direct prior work. [INFER]
3. **Actual-update transfer:** greatest relevance to the final training objective, but higher verification cost and more unresolved prerequisites. [INFER]

These ranks are qualitative applications of significance × plausibility ÷ verification cost; numerical probabilities would be invented. Candidates 1 and 2 share one rollout expense and should not be counted as separate GPU allocations. [INFER]

**Interpretation requirements**

Before attributing any reward effect, audit specification, parser, and checker disagreements. MathConstruct’s revised paper documents problem removals and checker corrections, so historical panel membership alone does not certify validity. [MathConstruct revision](https://arxiv.org/html/2502.10197v2). [FACT:arXiv:2502.10197]

Every eventual comparison must report accuracy, fully charged input/output tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), alongside active-parameter tokens and training costs. Read results through retained token probabilities, termination, truncation, submission failures, and execution provenance. Current evidence supports no fresh accuracy–tokens point, no claim promotion, and no revival of a graveyard proposal. [OBS:experiment/prereg.md] [OBS:knowledge/graveyard.jsonl] [INFER]
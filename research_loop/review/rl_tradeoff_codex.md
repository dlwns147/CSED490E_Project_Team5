**Yes—Part B should explicitly optimize accuracy versus cost. My recommendation is “reduce tokens subject to preserving accuracy,” using offline correctness rewards during training and no checker at deployment.** Label-free rewards should be an experimental arm, not a requirement that weakens the main objective.

This follows the [charter](~/SJ/POSTECH/nlp/host/rloop/CHARTER.md) and the [merged plan](~/SJ/POSTECH/nlp/host/rloop/review/MERGED_PLAN.md). The existing shortness screen supports investigating compression; it does not establish that rewarding shortness improves reasoning.

**1. Objective**

Let \(x\sim D\), \(\tau\sim\pi_\theta(\cdot\mid x)\), \(Y(x,\tau)\in\{0,1\}\) indicate offline-graded correctness, and \(T(\tau)\) count all generated tokens, including reasoning and the final answer. Define
\[
A(\theta)=\mathbb E[Y],\qquad C(\theta)=\mathbb E[T/1000].
\]

I recommend the primary objective
\[
\boxed{\min_\theta C(\theta)
\quad\text{subject to}\quad
A(\theta)\ge A(\pi_0)-\epsilon.}
\]
Here \(\pi_0\) is the frozen starting model under a preregistered deployment configuration. A proposed tolerance is \(\epsilon=0.01\), **one percentage point**, subject to adequate confirmation data.

Train using the practical Lagrangian
\[
\max_\theta\;
\mathbb E[Y-\lambda T/1000]
-\beta\,\mathbb E_x D_{\mathrm{KL}}(\pi_\theta\|\pi_0).
\]
Sweep \(\lambda\), select feasible policies on validation data, and evaluate the frozen selections on test data. KL regularization stabilizes training; it does not guarantee accuracy preservation.

With correctness in \([0,1]\), \(\lambda=0.005\) prices 1,000 tokens at 0.5 accuracy points, matching the charter’s \(U=100A-0.5C\). Keep that utility as a secondary summary rather than the sole success criterion: a utility gain can conceal unacceptable accuracy loss.

A budget-conditioned policy,
\[
\pi_\theta(\tau\mid x,b),\qquad
\max_\theta\mathbb E_{b\sim q}[A_\theta(b)]
\ \text{subject to }C_\theta(b)\le b,
\]
is attractive eventually because one model can expose a frontier. **I would start with separate token-price runs:** they isolate the reward effect and avoid adding budget-conditioning complexity before demonstrating a gain. Budget conditioning is also already close to L1.

Because deployment has no check, these are **population-level guarantees measured offline**. We cannot spend extra tokens only when an answer is known to be wrong. Any learned allocation must depend on the problem and generation state.

**2. What label-free rewards actually add**

Offline gold or a valid construction checker can supply training rewards without violating no-check deployment. The honest description is **“offline correctness-supervised RL; checker-free inference.”**

Label-free rewards can add:

- Access to additional unlabeled problems.
- Lower annotation requirements, though agreement rewards require extra sampling.
- An experiment testing whether compression can be learned without correctness supervision.

They do not supply an accuracy guarantee. Shortness measures cost; agreement measures consistency. A model can be consistently wrong.

The [P01 result](~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md)—approximately zero within-problem correctness–shortness covariance on Euler/OR and \(0.0103\) on MathConstruct, falling to \(0.0054\) after termination adjustment—is weak evidence for a useful proxy. It is neither an RL improvement estimate nor evidence transferable automatically to Qwen3-8B.

For a label-free termination-controlled arm, one possible bounded reward is
\[
r_{\rm LF}=V(\tau)\bigl(1-\alpha T/B\bigr),\qquad 0<\alpha<1,\;T\le B,
\]
where \(V\) means a syntactically complete submission, **not verified correctness**. Incomplete outputs receive zero. This removes the direct reward for an empty response, but a short wrong answer still wins. That remaining vulnerability is precisely what the experiment must test.

For MathConstruct, majority rewards deserve special care: different valid constructions can disagree textually. Canonicalize only genuine representational equivalences; otherwise majority frequency is a particularly poor correctness proxy.

**3. Failure detection**

| Failure | Detection |
|---|---|
| Length hacking | Track total reasoning-plus-answer tokens, malformed submissions, repeated constant answers, answer diversity, and offline correctness. Audit the shortest outputs and use a grader independent of the training parser. Brevity itself is not hacking if accuracy holds. |
| Truncation / early abandonment | Log natural EOS, cap termination, missing final answers, and incomplete constructions separately. Count failures in the accuracy denominator. Re-evaluate with a generous cap to distinguish learned brevity from forced censoring. |
| Hard-problem accuracy collapse | Freeze difficulty bins using pretraining baseline rollouts; report accuracy and cost by bin and family. Easy-question savings must not hide losses on hard questions. Add subgroup non-inferiority constraints if this occurs. |
| Train/test cost mismatch | Evaluate actual deployment decoding, prompt format, budget, and stopping rules. Charge discarded attempts and all output channels. Report mean and tail tokens, plus measured latency/GPU time; equal tokens need not mean equal runtime. |

Termination control addresses one failure mode. It cannot turn a label-free length reward into a correctness reward.

**4. Evaluation and verified closest work**

Evaluate **frontiers over actual mean cost**, using a budget grid such as 2k/4k/8k/16k and a token-price sweep. Freeze tuning on validation data. Report paired accuracy differences, token ratios, and uncertainty clustered by problem/family. Repeated samples are not independent new problems.

Required comparisons on the same starting checkpoint and splits:

- Frozen base model with token caps.
- Gold RLVR without a length penalty.
- Gold RLVR with explicit length penalties.
- ShorterBetter and L1.
- TTRL-style majority-reward training, with and without the same cost term.
- Base-model inference methods, especially RESTART and short-m@k, including all discarded tokens.

Compare against the **best measured baseline envelope**, including random mixtures of baseline configurations at matched expected cost. No oracle choice of method based on correctness.

For the main held-out evaluation, apply TTRL-style rewards only on training problems and freeze weights before testing. Actual adaptation on test inputs is a separate transductive setting; its sampling and optimization costs belong to serving/adaptation cost.

The following titles and identifiers were verified by search against primary sources:

| Work | Relevance |
|---|---|
| [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning* — arXiv:2504.21370](https://arxiv.org/abs/2504.21370) | Uses the shortest correct sampled response as a length target. It is not a purely label-free shortness method. |
| [*L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning* — arXiv:2503.04697](https://arxiv.org/abs/2503.04697) | Direct prior work on accuracy and user-specified length constraints. |
| [*TTRL: Test-Time Reinforcement Learning* — arXiv:2504.16084](https://arxiv.org/abs/2504.16084) | Majority-derived rewards on unlabeled data. |
| [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* — arXiv:2505.17813](https://arxiv.org/abs/2505.17813) | short-m@k stops after the first \(m\) of \(k\) parallel generations finish, then votes. |
| [*QLPO: Quadrant-weighted Sampling for Length-aware Policy Optimization* — arXiv:2607.21793](https://arxiv.org/abs/2607.21793) | Additional close comparator: resamples toward short correct and long incorrect responses. |
| [*Tool Verification for Test-Time Reinforcement Learning* — arXiv:2603.02203](https://arxiv.org/abs/2603.02203) | Different from TTRL; uses external tool evidence. Its answer-time verification setting is secondary here. |

**RESTART is the local method in the supplied records; I have not verified an external paper/title/arXiv identifier for it.** Gold RLVR and “length-penalty RL” name baseline classes, not unique papers. Bibliographic verification above does not establish implementation fidelity or reproduced performance.

Keep separate accounts for training rollouts, optimization, grading, tuning, and deployment. In common compute or monetary units, report the amortization threshold
\[
N_{\rm break-even}
=\frac{\text{additional training cost}}
{\text{baseline serving cost/query}-\text{trained serving cost/query}},
\]
when the denominator is positive.

**5. Minimal PoC**

I would use the merged plan’s **Qwen3-8B with LoRA**, with a fixed reasoning mode and tokenizer.

- **Data:** audited MathConstruct, approximately 60/20/20 train/validation/test, split by source problem family before generating variants. Recheck known statement/checker defects. Reserve Euler/OR as transfer evaluations, not tuning sets.
- **Initial screen:** a 10-row end-to-end dry run, then eight fresh rollouts on each of 64 training problems, capped at 8k tokens. Measure reward variation, correctness, termination, and actual throughput.
- **Core training arms:** gold RLVR; gold RLVR minus token cost; termination-controlled label-free shortness; majority reward minus token cost. Use identical initialization, optimizer, KL settings, and a shared training-compute ceiling.
- **Initial price grid:** \(\lambda\in\{0,0.005,0.02\}\) for the gold cost-aware arm. Use validation to narrow the grid. Match comparison arms by compute and also report problems/rollouts seen.
- **Budget:** target 1–2 GPU-hours for the screen; cap each subsequent pilot experiment at 16 GPU-hours, consistent with the charter. Use the dry run to determine feasible updates—do not promise converged training within that cap. Run the full ShorterBetter/L1/QLPO comparison only if the core screen merits continuation; no novelty claim before it.

**Prediction:** correctness-supervised cost-aware RL has a better chance than pure shortness RL of reducing tokens while preserving hard-problem accuracy. A useful pilot target is **at least 15% lower mean tokens with a point-estimate accuracy loss no larger than one point**, followed by independent confirmation. The small held-out pilot cannot establish one-point non-inferiority reliably.

**What kills it:** no validation frontier improvement over the capped base and RESTART; savings explained by invalid outputs or hard-problem abandonment; no improvement over ordinary gold length-penalty RL; or an apparent gain that disappears on held-out families. Failure to establish non-inferiority because the interval is wide is *inconclusive*, not success.

The research question should therefore be: **Can the proposed training mechanism move the held-out accuracy–cost frontier beyond existing length-aware RL and cheap inference methods?** “RL learns to answer shorter” alone is already well covered.
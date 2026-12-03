I reviewed C-0101 (fresh Qwen3-8B efficiency training) and C-0103 (training-family gains accompanied by unseen-family accuracy loss), the previous synthesis, and the available planning and implementation records. Fresh capability, reward alignment, and transfer remain unestablished; the three diagnostics below separate those questions. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md] The Part B plan supplies a 1-percentage-point accuracy margin and a 15% token-saving target, but no inspected artifact establishes fresh-model statistical power. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] No experiments were run, labels produced, or files changed.

**Shared design and admission conditions**

These are Part B diagnostics in the standard no-check setting. Correctness is evaluated offline; neither a grader nor model judging controls an answer-time decision. The proposals test existing candidate rewards and baselines, rather than introduce a solution. [INFER]

Use a family-disjoint training/development/confirmation split, frozen before generation. Development families excluded from training support the transfer diagnostic; confirmation families remain untouched. Multiple variants of one source problem stay together. Report problem-clustered uncertainty for the fixed panel and family-clustered uncertainty for claims about unseen families. More rollout seeds do not create more independent families. [INFER]

For the initial bounded comparison, propose tool-free generation with a fixed reasoning mode, temperature 0.7, top-p 1, an 8,192-output-token cap, and no forced finalization or repair call. These are proposed experimental settings, not validated defaults. Pin model revisions, tokenizer, prompt, parser, and stopping semantics in the execution manifest; conclusions then apply specifically to this tool-free configuration. [SPEC]

Claude should first execute the planned 10-row end-to-end dry run, including offline grader checks against known valid, invalid, unparsed, and truncated constructions. Audit accepted outputs and disagreements against the actual problem specification before attributing any advantage. Record input/output tokens, sampled-token log probabilities, finish reasons, failures, retries, session lineage, checkpoint identity, and GPU time. Missing accounting makes the affected comparison infeasible. [INFER]

Report accuracy, tokens, active-parameter tokens, and
\[
U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}.
\]
Keep training and reward-generation expenditure explicit. For any amortized utility, declare deployment volume \(N\) and charge
\[
K_{\mathrm{total/query}}=K_{\mathrm{serve}}+K_{\mathrm{training}}/N.
\]
Do not present a serving-only saving as an all-stage saving. [INFER]

For each scientific endpoint \(D_i\), Claude must supply the detectable effect before execution:
\[
\operatorname{MDE}_D\approx 2.80\,s_D/\sqrt n.
\]
Here \(D_i\) is the paired problem-level contrast, averaging repeated attempts within the problem; use family clusters when the claim concerns family generalization. Bootstrap-based uncertainty must preserve these dependencies. The inspected historical screen cannot supply validated fresh-model \(s_D\), and a 10-row instrumentation check cannot certify population precision. Consequently, the proposals below are conditional designs, not power-approved runs; if detectable effects exceed plausible effects, redesign before launching the scientific comparison. [INFER]

**1. Capability and cost screen: is the proposed training population viable?**

**Target and decision.** Address C-0101 before paying for reinforcement learning. Determine whether the fixed Qwen3-8B configuration offers a usable accuracy–cost starting point, or whether low capability, truncation, or an already stronger frozen baseline changes the next action. [INFER]

**Smallest setup.** Use the planned 64 audited MathConstruct development problems, selected without model outcomes. Compare frozen Qwen3-0.6B, 1.7B, 4B, and 8B with frozen gpt-oss-20b and gpt-oss-120b, initially one independent attempt per model/problem. This is the MathConstruct component of the broader small-model screen; it does not duplicate proof or inference-method development owned elsewhere. Reuse its fully logged rows if that screen has already been executed. [SPEC]

Report capped-base comparisons at the fixed cap and a predeclared shorter cap. Prefix replay is admissible only when stopping earlier preserves the generation protocol and final-answer semantics; otherwise generate the comparison directly. Include the already planned cascade only after its development-frozen gate exists, alongside random routing at matched expected cost. Do not optimize that gate on these evaluation outcomes. [INFER]

Let \(C_m=\mathbb E[P_{\mathrm{active},m}(T_{\mathrm{in}}+T_{\mathrm{out}})]\). For a candidate model \(s\) against a frozen comparator \(b\), evaluate
\[
\Delta A=A_s-A_b,\qquad \rho_C=C_s/C_b.
\]
The recorded serving-cost target corresponds to \(\Delta A\ge-0.01\) and \(\rho_C\le0.80\); these are planning targets, not observed effects. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [INFER]

| Competing explanation | Predicted diagnostic outcome |
|---|---|
| A smaller configuration supplies a useful starting point. | Its accuracy loss is within 1 percentage point and serving cost is at least 20% below the comparator. [SPEC] |
| Apparent savings arise from abandoning difficult outputs. | Lower cost accompanies accuracy loss beyond the margin and increased unparsed, truncated, or invalid answers. [SPEC] |
| A frozen baseline already dominates the proposed starting point. | The baseline has at least as much accuracy at lower cost; the smaller-model premise alone supplies no advantage. [SPEC] |

**Known-answer check.** Identical replayed outputs must give zero paired accuracy and cost differences. Empty and cap-truncated outputs must retain their incurred costs and must not receive correctness merely because they are short. [INFER]

**Power and cost.** Treat 64 problems as the proposed panel, not evidence of adequate power for a 1-point margin. Use separate detectable effects for accuracy and cost. Estimated envelope: **4–8 GPU-hours**, including loading and generation; this is an unmeasured planning estimate, with an **8-GPU-hour cap**. [SPEC]

**Ledger and next stage.** A viable configuration permits the reward diagnostic. A capability failure changes the configuration question; domination changes the baseline that training must beat. Wide intervals establish neither viability nor failure. Pilot results do not promote C-0101; an executable design proceeds to S6 registration and pre-flight. [INFER]

**2. Fresh reward screen: does shortness contain information beyond termination?**

**Target and decision.** Address C-0101 while testing the fresh-model relevance of C-0073 (termination explains shortness), whose historical investigation belongs to thread T01. This experiment decides whether termination-controlled shortness merits an actual update comparison. It does not repeat T01’s stored-metadata audit. [OBS:knowledge/INDEX.md] [INFER]

**Smallest setup.** Use the planned **64 training problems × eight independent Qwen3-8B rollouts**, with full traces and the frozen generation contract. Define shortness using tie-aware ranks: equal token lengths receive equal scores. Distinguish natural completion, submitted/unparsed output, and cap termination using a frozen state definition \(Z\). Never remove unsuccessful attempts from the primary population. [SPEC]

The historical implementation uses `argsort().argsort()` ranks and empirical in-group covariance. Consequently, equal lengths can receive different scores, and the resulting finite-group statistic is not automatically the population covariance needed by a policy-gradient model. This requires an estimator check, not a claim that the historical signal is false. [OBS:~/SJ/POSTECH/nlp/poc/pilot_restart_screen.py] [INFER]

For a frozen expected shortness reward \(R\), correctness \(Y\), and charged thousands of tokens \(K\), exponential trajectory reweighting predicts
\[
A'(0)=\mathbb E_x\operatorname{Cov}(Y,R\mid x),\qquad
K'(0)=\mathbb E_x\operatorname{Cov}(K,R\mid x).
\]
Decompose the accuracy derivative into
\[
A'(0)=
\underbrace{\mathbb E_{x,Z}\operatorname{Cov}(Y,R\mid x,Z)}_{W}
+
\underbrace{\mathbb E_x\operatorname{Cov}_{Z}
(\mathbb E[Y\mid x,Z],\mathbb E[R\mid x,Z])}_{B}.
\]
These identities concern trajectory reweighting, not the actual low-rank-adaptation optimizer. Group-derived rewards require independent reference samples or an estimator explicitly targeting the expected group reward; naïve covariance among mutually ranked responses is insufficient. [INFER]

| Competing explanation | Predicted diagnostic outcome |
|---|---|
| Shortness carries correctness information within termination states. | \(W>0\), with \(K'(0)<0\). [SPEC] |
| The entire association comes from termination composition. | \(W=0\); any positive accuracy derivative is supplied by \(B\). [INFER] |
| Shortness compresses without correctness alignment. | The accuracy derivative is approximately zero while \(K'(0)<0\). [SPEC] |
| Shortness favors invalid or abandoned answers. | \(A'(0)<0\) while \(K'(0)<0\), with the relevant failure categories visible in traces. [SPEC] |

For a prespecified tilt \(\eta\), report the quantitative local predictions
\[
\Delta A\approx\eta(W+B),\quad
\Delta K\approx\eta K'(0),\quad
\Delta U\approx\eta\{100(W+B)-0.5K'(0)\}.
\]
The historical **+0.27-percentage-point** prediction is conditional on its historical reward scale and local approximation; it is neither a measured improvement nor a fresh-Qwen forecast. [OBS:prev/synthesis.md] [INFER]

**Known-answer check.** Use synthetic trajectories where correctness depends only on termination: the population target must have \(W=0\) despite positive pooled association. Add a second construction with planted within-state alignment, and verify that tied lengths cannot generate rank discrimination. Claude performs these checks; they are not measurements reported here. [SPEC]

**Power and cost.** Compute detectable effects for \(W\) and the token derivative separately, on the frozen reward scale. Sparse termination strata are non-estimable, not zero. Do not substitute unpowered cap trends for an unresolved covariance endpoint. Estimated cost: **2–4 GPU-hours**, hard cap **4 GPU-hours**, conditional on measured throughput. [SPEC]

**Ledger and next stage.** Resolved positive \(W\) motivates the matched-update diagnostic; resolved negative alignment challenges this reward’s rationale. A near-zero result with adequate precision preserves accuracy-neutral compression as a separate possibility. Imprecision leaves the explanations unresolved. Share the result with T01, retain existing claim statuses during the pilot, and proceed to S6 only with a validated estimator and power calculation. [INFER]

**3. Matched local updates: does favorable learning transfer to unseen families?**

**Target and decision.** Directly discriminate C-0103 from transferable improvement and accuracy-neutral compression. A rollout association cannot decide this question because parameter sharing changes the update’s effect across problems. [OBS:knowledge/claims.jsonl] [INFER]

**Smallest setup.** Use the same initialization and training-family data for the existing four reward arms: termination-controlled shortness, gold-answer reinforcement learning, correctness-informed length reward, and majority-derived reward. Retain the untrained checkpoint, finish-before-cap-only control, and shuffled-reward control. Use three independently initialized training runs per arm as a proposed minimum replication design, subject to the power and compute checks; rollout seeds within one trained checkpoint are not training replications. [SPEC]

Evaluate both fresh problems from training families and development families excluded from training. Freeze update count and evaluation schedule before viewing their outcomes. Match training compute, and report realized distributional movement; equal compute does not imply equal Kullback–Leibler divergence. [INFER]

For each realized update direction \(u\),
\[
\theta_\eta=\theta_0+\eta u,\quad
\Delta A_q=\eta G_q+r_{A,q},\quad
\Delta K_q=\eta H_q+r_{K,q},
\]
where \(G_q=\nabla A_q^\top u\), \(H_q=\nabla K_q^\top u\), and \(q\) identifies the evaluation population. Estimate these derivatives on independent baseline evaluation trajectories and test their predictions with fresh generations. [INFER]

| Competing explanation | Predicted diagnostic outcome |
|---|---|
| C-0103: family-specific learning. | \(G_{\mathrm{train}}>0>G_{\mathrm{new}}\), with \(H_{\mathrm{train}},H_{\mathrm{new}}<0\). [OBS:knowledge/claims.jsonl] |
| Transferable correctness improvement. | Both accuracy derivatives are positive and both token derivatives are negative. [SPEC] |
| Accuracy-neutral compression. | Accuracy changes remain within the prespecified margin while both populations shorten. [SPEC] |
| Movement does not depend on informative shortness rewards. | Finish-only or shuffled-reward controls account for the observed movement within the experiment’s resolution. [SPEC] |

The transfer-gap prediction is
\[
\Delta A_{\mathrm{train}}-\Delta A_{\mathrm{new}}
=\eta(G_{\mathrm{train}}-G_{\mathrm{new}})
+r_{A,\mathrm{train}}-r_{A,\mathrm{new}}.
\]
Propose a **0.25-percentage-point per-population accuracy remainder tolerance**, one quarter of the recorded noninferiority margin. This is a proposed approximation criterion, not an established project gate. Failure of the approximation invalidates the local mechanism interpretation, even if the finite update remains measurable. [SPEC]

**Known-answer check.** A zero update must preserve token probabilities. A synthetic shared-parameter model with analytically opposed training/test gradients must recover the predicted sign reversal. Repeated reward permutations must recover zero reward alignment in expectation; one shuffled run need not show zero movement. [INFER]

**Power and cost.** Require separate power for training accuracy, unseen-family accuracy, their difference, and token savings. A nonsignificant accuracy decline does not establish noninferiority. Estimated total envelope: **8–16 GPU-hours**, including controls and evaluation, hard cap **16 GPU-hours**; feasibility is currently unknown. If replication and adequate precision do not fit, redesign before execution rather than quietly remove controls. [SPEC]

**Ledger and next stage.** Resolved favorable transfer contradicts C-0103’s negative-transfer prediction under the tested update; a resolved sign reversal supports further investigation of that mechanism. A wide interval leaves C-0103 hypothesized. Pilot observations alone do not change claim status; promising outcomes proceed through adversarial review and independent confirmation. [INFER]

For comparator fidelity, *TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084, uses majority-derived rewards; training only on training families is an adaptation of its test-time protocol. [FACT:arXiv:2504.16084] [Paper](https://arxiv.org/abs/2504.16084) *ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370, uses the shortest correct response, while *L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning*, arXiv:2503.04697, optimizes accuracy and length adherence. Generic length penalties must not be reported as reproduced implementations of either method. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697] [ShorterBetter](https://arxiv.org/abs/2504.21370), [L1](https://arxiv.org/abs/2503.04697)

**Why the top proposal beats the others**

The capability-and-cost screen has the highest expected information gain per GPU-hour because it can change the model, configuration, or required comparator before training expense accumulates. The reward screen comes second because it tests a cheaper necessary distinction without establishing trainability. Matched updates come third: they directly address unseen-family transfer, but their interpretation depends on valid capability, rewards, accounting, and adequate precision. This ranking is a design judgment; actual throughput and information gain remain unknown. [INFER]
I merged the two candidate analyses of C-0101 (label-free Qwen3-8B training for cheaper MathConstruct solutions on unseen families), preserving their distinct mechanisms and the reviewers’ unresolved disagreements. The historical shortness association motivates a fresh screen, but neither successful training nor adequate power for the proposed screen is established. The synthesis restores the finish-before-cap-only control, the conditional +0.27-percentage-point prediction, and the unresolved choice of tool access. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:check_feedback.md]

## 1. Convergent

### Scope and evidence

Both candidates address reinforcement learning (RL) with low-rank adaptation (LoRA), evaluated on MathConstruct families excluded from training. The headline setting has no answer-time checking, including model judging; correctness is available offline for evaluation and explicitly supervised comparators. Neither candidate supplies a fresh Qwen3-8B training result. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md]

C-0054 (shorter-attempt correctness discrimination), supported in the ledger by E-0040 (stored-trace comparison), reports a problem-weighted, tie-adjusted correctness rate of 0.661 for the shorter member of discordant MathConstruct pairs, versus chance 0.5, with simultaneous interval [0.545, 0.770]. The historical panel comprises 276 problems and stored seeds 1–12; these are not independent training replications or evidence of Qwen transfer. [OBS:knowledge/INDEX.md] [OBS:RESEARCH.md]

The more detailed historical evidence has a different verification status:

| Reported evidence | What survives synthesis |
|---|---|
| P01, the unaudited stored-row reward screen: raw shortness covariance 0.0103 [0.0047, 0.0162], termination-adjusted covariance 0.0054 [0.0007, 0.0101], on 276 gpt-oss-120b MathConstruct instances with 12 stored seeds. | B reports these values, and R1 reports checking the underlying records. R2 notes that those artifacts are absent from this bundle. They remain attributed historical reports, not independently verified observations in this synthesis. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| E-0050, the stored-metadata audit: no session lineage in 3,312 rows. | Preserve the reported logging limitation, without treating the running experiment as audited or promoting its claims. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [OBS:STATE.yaml] |
| Historical RESTART attribution: 138 of 1,020 first attempts never finished. | Preserve as B’s and R1’s reported motivation for examining termination, not proof that the same mechanism governs fresh Qwen training. [OBS:candidates/B.md] [OBS:reviews/R1.md] |

### Shared mathematical model

For problem \(x\), let \(Y\) be specification-valid correctness, \(K\) fully charged thousands of tokens, \(R\) a frozen reward, and \(Z\) termination, submission, and failure state. Under idealized exponential reweighting of trajectories,

\[
\pi_\eta(\tau\mid x)\propto\pi_0(\tau\mid x)e^{\eta R(\tau)},
\]

the initial derivatives are

\[
A'_x=\operatorname{Cov}_x(Y,R),\qquad
K'_x=\operatorname{Cov}_x(K,R),\qquad
U'_x=100A'_x-0.5K'_x.
\]

Group-derived rewards require a frozen reference group or an explicitly defined expected reward. These identities describe distributional reweighting, not the actual LoRA optimizer. [INFER]

For an actual parameter update \(\theta_\eta=\theta+\eta u_R\),

\[
\Delta A_q=\eta\nabla A_q^\top u_R+O(\eta^2),\qquad
\Delta K_q=\eta\nabla K_q^\top u_R+O(\eta^2).
\]

Here \(q\) is an evaluation population and \(u_R\) is the actual reward-driven update direction. A directional derivative means the predicted initial change along that update. Positive rollout covariance does not guarantee a favorable parameter update. [INFER]

**Retained numerical prediction.** B reports that the historical residual covariance 0.0054 implies approximately **+0.27 accuracy percentage points relative to the untilted distribution at tilt strength 0.5**. R1 reports verifying that prediction against the project review record. It is a conditional, first-order calculation on the historical reward scale—not a measured gain, a fresh Qwen forecast, or a training replication. Reward normalization and the local approximation must be checked before reuse. [OBS:candidates/B.md] [OBS:reviews/R1.md] [INFER]

### Shared mechanisms

**Termination composition.** Shortness may identify attempts that finish and submit rather than improve reasoning among comparable completed attempts. The exact decomposition is

\[
\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W_R+B_R,
\]

where

\[
W_R=\mathbb E_{x,Z}\operatorname{Cov}(Y,R\mid x,Z)
\]

and \(B_R\) is the covariance of state-conditional means. A pure composition explanation predicts \(W_R=0\). If only state proportions change,

\[
\Delta A_x=\sum_z(w^1_{xz}-w^0_{xz})a^0_{xz},
\]

where \(w^t_{xz}\) is the probability of state \(z\) before or after training and \(a^0_{xz}\) its baseline correctness. Precisely positive residual alignment or an update exceeding this composition prediction would reject the pure explanation; conditioning alone does not identify causal mediation. Prior: medium, based on historical termination uncertainty rather than fresh evidence. If true, completion reliability is the relevant solution space. [INFER] [OBS:candidates/A.md] [OBS:candidates/B.md]

B’s **finish-before-cap-only reward arm** survives as a diagnostic comparison against shortness training at matched Kullback–Leibler divergence—the distributional change from the starting model. It supplies an actual update that targets completion rather than graded correctness. Its proposed “80% of the accuracy change” threshold does not survive review. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Agreement-related failure.** Both candidates retain concern about answer-mode concentration, although they specify different mechanisms. A analyzes reinforcement of an invalid modal answer; B asks whether shortness is merely a proxy for modal-answer membership. These are retained separately below because one does not imply the other. [OBS:candidates/A.md] [OBS:candidates/B.md]

**Evaluation and accounting artifacts.** Let recorded correctness be \(\widetilde Y=Y+e\), and recorded cost \(\widetilde K=K-m\), where \(m\) is omitted thousands of tokens. Then

\[
\Delta\widetilde U-\Delta U
=100\Delta\mathbb E[e]+0.5\Delta\mathbb E[m].
\]

The complete-artifact explanation predicts that grading and accounting corrections explain the apparent advantage. It is contradicted if an advantage survives those corrections and differential error is too small to explain it. Prior: medium, reflecting project precedents rather than a demonstrated defect in fresh Qwen outputs. Audits must include accepted, rejected, and unparsed outputs, not only parsed rejections. If true, the comparison instrument needs repair; the artifact supplies no method result. [INFER] [OBS:reviews/R2.md]

### Comparison contract

A’s supervision distinction survives both reviews. [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*](https://arxiv.org/abs/2504.21370), arXiv:2504.21370, uses the shortest correct response as its target. [*L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning*](https://arxiv.org/abs/2503.04697), arXiv:2503.04697, optimizes accuracy and length compliance. These are correctness-informed comparisons, not label-free rewards. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697]

Comparators remain the untrained model, gold-answer reinforcement learning with verifiable rewards, correctness-informed length RL, and majority-derived reward training. Restricting the latter to training families is a **TTRL-style adaptation**, not the original test-time adaptation protocol. Accuracy and tokens must appear together beside measured comparators, with \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), all-stage costs, and separate training/reward-generation accounting. Any amortized comparison needs a stated deployment population. The project context also calls for active-parameter-times-token cost when comparing model sizes. [OBS:candidates/A.md] [OBS:process/directives.md]

A nonsignificant accuracy decrease does not establish stable accuracy. A numerical noninferiority margin, meaningful covariance effect, and tolerance for the local approximation remain design prerequisites. [OBS:reviews/R2.md]

## 2. Divergent

The following points come from one candidate and survived review, subject to the explicit repairs below.

### A: Correctness alignment, optimization, and transfer are separate questions

**Transferable correctness alignment.** The hypothesis predicts positive within-termination covariance \(W_R\), followed by positive unseen-family accuracy and negative token derivatives under the actual update. Precisely nonpositive residual covariance rejects its alignment component; harmful unseen-family updates reject its transfer component. This stronger hypothesis does not cover all useful outcomes: accuracy-neutral compression remains possible. Prior: medium, based on the historical association but no fresh transfer evidence. If true, correctness-aligned label-free efficiency learning becomes justified. This reuses C-0071 (correctness-aligned reward transfer), owned by thread T01, rather than creating a duplicate. [OBS:knowledge/INDEX.md] [INFER]

**Wrong-mode reinforcement.** Let \(q_m\) be the probability of a frozen invalid modal answer and \(A\) total probability of valid answers. For reward \(R=\mathbf1[a=m]\),

\[
A'=-q_mA,\qquad q'_m=q_m(1-q_m).
\]

The unique prediction is increasing wrong-mode probability and decreasing validity on a prespecified wrong-mode stratum. Valid modal answers or sufficiently resolved updates contradicting that joint prediction reject this explanation. Prior: medium; its prevalence is unknown. Answer normalization must distinguish genuinely different valid constructions from parser collisions. If true, reward reliability under multiple valid answers matters. This reuses C-0072 (wrong-mode reinforcement). [INFER] [OBS:knowledge/INDEX.md]

This local calculation is not a universal ceiling: [*TTRL: Test-Time Reinforcement Learning*](https://arxiv.org/abs/2504.16084), arXiv:2504.16084, reports improvement beyond initial majority performance. Separately, [*Can Large Reasoning Models Self-Train?*](https://arxiv.org/abs/2505.21444), arXiv:2505.21444, reports initial gains followed by collapse under prolonged self-reward training. [FACT:arXiv:2504.16084] [FACT:arXiv:2505.21444]

**Shared-parameter interference.** A decomposes the training-population accuracy derivative into same-problem and cross-problem terms:

\[
G_{\rm train}
=\sum_{i,j}w_iw_j\nabla A_i^\top M g_{R,j}
=D+O.
\]

Here \(M\) is the optimizer’s transformation of the gradient, \(g_{R,j}\) the reward gradient for problem \(j\), \(D\) the same-problem sum, and \(O\) the cross-problem sum. The proposed mechanism predicts \(D>0\), \(O<-D\), hence harmful training-population change. A sufficiently precise nonnegative cross-problem contribution contradicts it. The rollout screen determines neither \(D\) nor \(O\); actual optimizer behavior must be represented. Prior: low because these quantities are unmeasured. C-0074 (shared-parameter reward interference) remains parked; this synthesis neither revives it nor schedules its expensive identification. [OBS:knowledge/INDEX.md] [INFER]

**Family-specific learning.** Favorable training-family learning may coexist with harmful unseen-family transfer. Along the same actual update, the negative-transfer version predicts

\[
G_{\rm train}>0>G_{\rm new},\qquad
H_{\rm train}<0,\quad H_{\rm new}<0,
\]

where \(G\) denotes the initial accuracy change and \(H\) the initial token change. Thus

\[
\Delta A_{\rm train}-\Delta A_{\rm new}
=\eta(G_{\rm train}-G_{\rm new})+O(\eta^2)>0.
\]

Unlike shared-parameter interference, this permits successful training-distribution optimization. Favorable accuracy transfer and falling token cost on independent unseen families would contradict the negative-transfer version. Prior: medium, reasoning only. If true, transferable efficiency learning becomes the central problem. This is the genuinely new scoped hypothesis recorded as C-0103 below. [INFER]

### B: Neutral compression and alternative explanations

**Accuracy-neutral compression.** B proposes \(K=A+V\), where \(A\) is the first appearance position of the eventual answer and \(V\) the remaining tail, with \(V\perp Y\mid(x,A)\). Its surviving prediction is conditional independence at fixed problem and answer position—not zero unconditional covariance. The intended training signature is fewer tail tokens with accuracy preserved under a prespecified margin; whether training actually preserves the answer process requires an update test. Prior: medium, with no project measurement of these quantities. If true, compression preserving the answer distribution becomes relevant. [OBS:candidates/B.md] [OBS:reviews/R2.md] [INFER]

ShorterBetter reports reduced repetition and excessive verification after correctness-informed training; this supports compression’s feasibility elsewhere, not label-free tail deletion. [FACT:arXiv:2504.21370] [ShorterBetter](https://arxiv.org/abs/2504.21370). *Concise Reasoning via Reinforcement Learning*, arXiv:2504.05185, connects verbosity to optimization and reports efficient RL training; it does not establish B’s proposed conditional-independence model on Qwen3-8B. [FACT:arXiv:2504.05185] [Paper](https://arxiv.org/abs/2504.05185)

**Difficulty-dependent harm.** B’s model is

\[
\operatorname{logit}P(Y=1\mid S,x)
=\alpha_x+\gamma(p_x)S,\qquad
\gamma(p)=\gamma_0+\gamma_1\operatorname{logit}(p),
\]

with \(\gamma_1>0\) and negative shortness alignment at low success probability \(p\). Here \(S\) is shortness rank, whose normalization still needs fixing. Its distinctive prediction is harmful alignment and declining accuracy or pass@8—the probability of at least one correct answer in eight attempts—on independently identified hard problems, even if pooled accuracy appears stable. Positive alignment in that stratum with adequate precision would contradict the sign-flip version. Prior: medium, without a project measurement of the reversal. [SPEC] [INFER]

The test must separate difficulty estimation from the responses used to estimate alignment and account for the \(p(1-p)\) envelope, using normalized covariance or within-discordant-pair discrimination. C-0086 (difficulty-dependent sign of shorter-is-right) already owns the question. [OBS:reviews/R1.md] [OBS:knowledge/INDEX.md]

[*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*](https://arxiv.org/abs/2505.17813), arXiv:2505.17813, supports a shorter-chain association, not the claimed hard-problem reversal. [FACT:arXiv:2505.17813] [*Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?*](https://arxiv.org/abs/2504.13837), arXiv:2504.13837, reports reduced large-sample coverage in its evaluated RL settings, supplying motivation to inspect coverage without establishing this mechanism. [FACT:arXiv:2504.13837]

**Shortness as answer-mode membership.** Let \(M\) indicate membership in a frozen modal-answer class. B predicts \(\operatorname{Cov}(S,M)>0\) and negligible correctness–shortness association conditional on \(M\). A majority-reward update without a length term should then reproduce some compression if mode concentration is the operative cause; the size must be predicted and powered rather than fixed at an arbitrary percentage. Precisely positive residual shortness alignment rejects the pure proxy explanation. Prior: low to medium because valid constructions can be nonunique, leaving modal groups too sparse to test. Singleton prevalence is a feasibility diagnostic, not a validated 70% cutoff. If true, shortness may not identify a mechanism distinct from majority-derived training. [SPEC] [INFER]

**Optimizer-driven movement.** Group Relative Policy Optimization (GRPO) normalization and clipping may change length independently of informative reward. Permuting rewards within groups makes reward–outcome covariance zero **in expectation over permutations**, not in every realized batch. Replicated shuffled-reward controls and comparison with Dr. GRPO aggregation are retained as diagnostic controls; movement in one shuffled run is not automatically optimizer bias. [OBS:reviews/R2.md] [INFER]

[*Understanding R1-Zero-Like Training: A Critical Perspective*](https://arxiv.org/abs/2503.20783), arXiv:2503.20783, reports GRPO length bias. [*Spurious Rewards: Rethinking Training Signals in RLVR*](https://arxiv.org/abs/2506.10947), arXiv:2506.10947, reports model-dependent gains with uninformative rewards and clipping bias. Neither establishes the direction or magnitude for Qwen3-8B token use. B’s medium-high prior is retained only as its disputed assessment; Qwen3 transfer remains speculation. If true, claimed reward benefits must survive optimizer controls. [FACT:arXiv:2503.20783] [FACT:arXiv:2506.10947] [SPEC]

**Capability floor.** If initial correctness is near zero, the \(p(1-p)\) factor suppresses correctness signal, and “stable accuracy” can be uninformative. B’s provisional screen flags—accuracy below 10%, at least 60% of problems with zero successes in eight attempts, and mean estimated \(p(1-p)<0.03\)—remain visible as proposed criteria, not derived gates. Its counter-thresholds, accuracy at least 25% and mean \(p(1-p)\ge0.08\), likewise require justification. Near-zero accuracy does not prove that gold-reward learning must fail. Prior: medium because fresh capability is unknown. If confirmed, model or population feasibility requires reconsideration before RL. This applies C-0077 (difficulty limits correctness signal) to the fresh model. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

B’s benchmark reference is version-specific: *MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197v1, reports 54% for its evaluated state-of-the-art models. That is neither a Qwen3 estimate nor a comparison on the project’s historical subset. [FACT:arXiv:2502.10197v1] [Version 1](https://arxiv.org/abs/2502.10197v1)

## 3. Conflicts

These disagreements remain unresolved; reviewer preference is not evidence.

| Conflict | Cheapest resolving action and cost |
|---|---|
| A declines to certify fresh-model power; B extrapolates historical P01 uncertainty. R1 calls A’s recommendation underpowered; R2 says the historical design cannot certify fresh-model power. | Retrieve the original P01 estimand, reward scaling, cluster definition, and uncertainty artifacts, then compute endpoint-specific fresh-design power. Artifact review costs 0 GPU-hours; fresh calibration cost is unknown until throughput is measured. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B says cap trends and tail statistics rescue discrimination after residual covariance proves too small; R1 accepts that redesign, while R2 finds those replacement endpoints unpowered. | Derive effects and uncertainty separately for paired cap contrasts and conditional tail statistics before assigning decision gates. The existing algebra review costs 0 GPU-hours; data cost remains unverified. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| B treats unconditional tail covariance as a falsifier of conditional independence; R2 rejects the implication. | Check the conditional covariance decomposition and replace the falsifier with a conditional test. This mathematical check costs 0 GPU-hours; testing whether compression preserves accuracy needs actual updates. [OBS:reviews/R2.md] |
| R1 reports verifying historical pilot, restart, and lineage records; R2 could not inspect those artifacts. | Retrieve those exact records and audit status. Reading them costs 0 GPU-hours. Until then, preserve attribution rather than claim independent verification. [OBS:reviews/R1.md] [OBS:reviews/R2.md] |
| A emphasizes residual correctness alignment; B permits useful compression without positive correctness covariance. | Evaluate paired token reduction and accuracy noninferiority under actual matched updates. Training cost is unknown; neither a covariance screen nor an interval containing zero resolves it. [INFER] |
| B expects optimizer effects to transfer strongly from other Qwen models. | Use replicated shuffled-reward controls and the proposed aggregation comparison after power and throughput calibration. Required GPU-hours are not yet established. [INFER] |

### Discrimination table

Each row describes a dominant explanation; mechanisms may coexist. “No distinctive prediction” means the measurement cannot identify that mechanism alone. [INFER]

| Mechanism | Fresh rollout signature | Actual matched-update discriminator |
|---|---|---|
| Correctness-aligned transfer | Positive termination-residual covariance. | Improved accuracy and reduced tokens on unseen families. |
| Termination composition | Signal explained by between-state covariance. | **Finish-before-cap-only reward versus shortness reward**, compared against the termination-mixture prediction. |
| Neutral compression | Tail behavior consistent with independence conditional on problem and answer position. | Tail tokens fall while accuracy satisfies the fixed noninferiority margin. |
| Difficulty-dependent harm | Negative normalized alignment on independently estimated hard strata. | Hard-stratum accuracy or pass@8 declines despite pooled compression. |
| Wrong-mode reinforcement | Negative majority-reward alignment on frozen invalid-mode strata. | Wrong-mode probability rises while validity falls. |
| Mode-membership proxy | Shortness tracks modal membership; little residual alignment remains. | Majority reward without a length term produces compression linked to mode concentration. |
| Optimizer-driven movement | No distinctive rollout-only prediction. | Replicated shuffled controls and aggregation contrasts reveal reward-independent movement. |
| Capability floor | Very low valid-answer yield and few mixed-correctness groups. | Useful accuracy preservation cannot be inferred from floor-level stability. |
| Shared-parameter interference | Positive covariance is insufficient. | Harmful training-population update with negative cross-problem contribution overwhelming positive local terms. |
| Family-specific learning | Training-family alignment may be favorable. | Accuracy improves on training families but declines on unseen families while both shorten. |
| Grading/accounting artifact | Verdict or cost discrepancies track output behavior. | Reconciled labels, denominators, and full costs remove the apparent advantage. |

All entries are model predictions or proposed discriminators, not findings. [INFER]

### Highest expected information per GPU-hour

Both candidates nominate a **shared, fresh, fully logged Qwen3-8B rollout panel**, with termination-stratified reward–correctness covariance as its central measurement. It also supplies capability, mode-membership, difficulty, and grading diagnostics. Retain this as a candidate measurement with high reuse value, not a proven six-mechanism discriminator. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

B proposes eight samples per problem at a 32k-token cap, estimates 2–4 GPU-hours, and proposes a 10-row throughput dry run first. These are design estimates, not measured costs. Its historical calculation gives minimum detectable effect (MDE) approximately 0.008 on the P01 rank scale, exceeding the reported residual 0.0054; its extrapolated fresh-design MDE of approximately 0.010 is not validated. [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

Before a discriminating run, the endpoint-specific requirement remains

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

with paired problem-clustered uncertainty and family dependence addressed for unseen-family inference. Neither additional responses to the same problems nor continuation seeds supply independent training replications. Underpowered endpoints require redesign; imprecision is not falsification. [INFER]

Retrospective 8k/16k cutoffs are valid substitutes for real hard caps only if prompts, decoding, tools, budget conditioning, forced finalization, and parsing remain equivalent. No monotone covariance trend follows from termination dominance alone. The first appearance of the eventual answer is a hindsight statistic, not an available online stopping signal. [OBS:reviews/R1.md] [OBS:reviews/R2.md]

**Open tool-use decision:** whether Qwen3-8B runs with tools remains unresolved. Historical gpt-oss data used tools; tool access changes capability, costs, and termination semantics. Freeze that choice before interpreting transfer. The project context places a small-model/cascade screen and throughput dry run before the Qwen reward screen; this synthesis does not invent a replacement protocol from unavailable plan files. [OBS:candidates/B.md] [OBS:process/directives.md]

Full traces should retain token counts, available token probabilities, finish reasons, truncation, submission, execution provenance, failure kinds, retries, and session lineage. The resulting evidence may inform T01’s termination question, C-0086’s difficulty question, and thread T05’s inference-time restart interpretation, without duplicating their claims. [OBS:candidates/A.md] [OBS:candidates/B.md]

## 4. Dropped

| Removed item | Review reason and surviving content |
|---|---|
| B’s unconditional tail-covariance falsifier and “remove the tail for free” conclusion. | Fatal mathematical flaw identified by R2: conditional independence does not imply unconditional zero covariance or safe intervention. Retain the conditional model and accuracy-neutral compression hypothesis. |
| B’s asserted decisive discrimination of six mechanisms at 2–4 GPU-hours. | R2 identifies unsupported power for replacement endpoints; R1 disagrees. Retain the proposed screen and cost estimate without readiness certification. |
| Fixed termination-share, cap-ratio, 80% finish-only, tail-share, 70% token-attribution, mode-compression, entropy-correlation, and optimizer-percentage gates. | Both reviews identify thresholds not derived from the models. Retain the mechanisms and measurements; numerical gates require justification. |
| Confidence intervals containing zero as proof of negligible covariance or stable accuracy. | R2 identifies an invalid equivalence inference. Require explicit equivalence or noninferiority margins. |
| Raw covariance increasing with estimated difficulty as a unique sign-flip test. | Both reviews identify the \(p(1-p)\) envelope and reuse of the same responses for stratification. Retain independently estimated strata and normalized or pairwise alignment. |
| Unconditional exactness of retrospective cap simulation. | Both reviews require unchanged generation and finalization semantics. Retain conditional prefix simulation. |
| Exactly zero realized covariance after reward shuffling; any shuffled-arm movement proving optimizer bias. | R2 distinguishes expectation over permutations from finite-run behavior. Retain replicated shuffled controls. |
| The hard-problem reversal attributed as a fact to the shorter-chain paper. | R1 identifies misattribution; R2 confirms that the matrix marks it unverified. Retain it as speculation, not a paper finding. |
| Collapse attributed jointly to TTRL and the self-training paper. | R2 requires separate attribution: successful majority-derived training versus reported prolonged-training collapse. |
| B’s rejection-only grading audit as sufficient validation. | R2 notes missed false acceptances and unparsed outputs. Retain broader specification and accounting reconciliation. |
| New copies of T01’s alignment, wrong-mode, termination, interference, artifact, and capability hypotheses. | R1 identifies cross-thread duplication. Reuse existing claims; shared-parameter interference stays parked. |
| Specific early-exit, difficulty-gating, optimizer-switching, or model-switching prescriptions as S3 solutions. | R2 identifies method design beyond this stage. Retain only the corresponding solution spaces and diagnostic comparisons. |

These removals do not kill the underlying research hypotheses, so no graveyard entry is proposed. No graveyard revival condition has been established. [OBS:knowledge/graveyard.jsonl] [INFER]

## 5. Ranked shortlist

This ranks investigation priority, not posterior truth.

1. **Capability floor and evaluation validity:** establish that the fresh model produces enough valid answers and that measured changes mean what they appear to mean. [INFER]
2. **Termination composition versus residual alignment:** both candidates identify this as the central interpretation of historical shortness; preserve the finish-only control and power limitation. [INFER]
3. **Accuracy-neutral compression:** directly addresses fewer tokens at stable accuracy without requiring a positive accuracy derivative. [INFER]
4. **Optimizer-driven movement:** shuffled controls and aggregation comparisons protect reward attribution during actual updates. [INFER]
5. **Family-specific learning:** the only proposed mechanism directly isolates failure of the required unseen-family transfer despite successful training-family optimization. [INFER]
6. **Difficulty-dependent harm:** pooled stability may conceal lost coverage on hard problems. [INFER]
7. **Mode concentration and wrong-mode reinforcement:** retain both the proxy mechanism and invalid-mode calculation; feasibility depends on meaningful repeated answer classes. [INFER]

Shared-parameter interference remains a lower-priority parked explanation because the inexpensive screen cannot identify its gradient decomposition. No experiment is executed or queued in this S3 synthesis. [OBS:knowledge/INDEX.md] [INFER]

## 6. Knowledge updates

Only the new family-transfer hypothesis is added. Existing cross-thread hypotheses retain their statuses; the other distinctions remain in the synthesis pending operational effect margins and nonduplicative ledger scope.

```claims-jsonl
{"op":"add","id":"C-0103","kind":"hypothesis","title":"Efficiency learning fails across unseen families","statement":"For label-free Qwen3-8B LoRA training on MathConstruct in the no-check setting, an efficiency reward can improve training-family accuracy and reduce tokens while reducing accuracy on families excluded from training because the learned solution behavior is family-specific.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["For the same small reward-driven parameter update, the initial change in training-family accuracy is greater than zero, the initial change in unseen-family accuracy is less than zero, and the initial changes in mean token count are less than zero in both populations.","The training-family accuracy change minus the unseen-family accuracy change equals the update step size multiplied by the difference between their initial accuracy changes per unit step, up to a second-order remainder; the predicted gap is greater than zero.","The numerical noninferiority margin, detectable effect, and permitted second-order remainder must be fixed before a discriminating experiment; an interval crossing zero does not decide the predicted sign reversal."],"falsified_by":"The negative-transfer version is contradicted when independent unseen-family evaluation resolves an accuracy improvement above zero together with a token change below zero under the same update that improves training-family accuracy and reduces training-family tokens; insufficient precision leaves the hypothesis unresolved.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2503.04697","title":"L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.21444","title":"Can Large Reasoning Models Self-Train?"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2504.05185","title":"Concise Reasoning via Reinforcement Learning"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2504.13837","title":"Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?"}
{"id":"arXiv:2502.10197v1","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
```

```threads
threads:
  - problem: C-0101
    key_hypothesis: C-0103
    key_solution: null
    why: "Family-specific learning is the hypothesis to watch because successful reward alignment and training-family compression would still leave the required unseen-family accuracy preservation unestablished."
```

~~~brief
**What changed.** We separated shorter-output training into completion effects, accuracy-neutral compression, reward alignment, optimizer effects, and transfer to unseen families; no training benefit is established.

**Question.** C-0101 (label-free Qwen3-8B training on MathConstruct) asks whether training can reduce tokens while preserving accuracy on families excluded from training.

**Result.** Keep a fresh rollout screen, followed by adequately powered matched updates. Preserve both a finish-before-cap-only reward control and shuffled rewards. Add C-0103 (family-specific efficiency learning), because improvement on training families can coexist with accuracy loss on unseen families.

**Why we think so.** An audited historical experiment supports shorter-attempt discrimination on MathConstruct, but it used another model. Verified papers motivate compression and optimizer controls. The proposed mechanisms and transfer predictions remain reasoning only.

**What would prove it wrong.** Precise fresh measurements could eliminate residual reward alignment, show no removable redundancy, or show that apparent improvements disappear after grading and cost reconciliation. Successful unseen-family accuracy and token improvements would contradict the negative-transfer hypothesis.

**Disagreements.** The reviews disagree about the screen’s power. Historical variance does not yet certify the fresh design, and cap trends have no established replacement power calculation.

**Next.** Verify historical artifacts, freeze tool access and effect margins, and complete the proposed 10-row throughput dry run. One model estimates 2–4 GPU-hours for the later reward screen; that cost is unmeasured. We do not know yet whether the screen can discriminate the central mechanisms; endpoint-specific power calibration is the cheapest way to find out.
~~~

~~~research-md
# Cheaper mathematical reasoning without answer-time checks — research overview

## Problem

The project seeks to maintain or increase mathematical accuracy while reducing computation. Part A changes inference-time generation; Part B trains models; Part P addresses proof generation. The standard setting excludes external verification, self-built tests, and model judging at answer time. Offline checking remains available for evaluation and explicitly supervised training.

Report accuracy, fully charged tokens, and utility, U = 100 × accuracy − 0.5 × thousands of tokens. Comparisons across model sizes also report active parameters × tokens. Training and reward-generation costs remain visible, with an explicit deployment population for amortization.

C-0101 (fresh Qwen3-8B efficiency training) asks whether label-free reinforcement learning with low-rank adaptation can shorten MathConstruct solutions while preserving accuracy on families excluded from training.

## What is established

The ledger records the following audited historical findings; their populations and measurement limitations remain binding.

- C-0042 (recorded hindsight opportunity), from E-0035 (stored-attempt hindsight analysis), establishes opportunity above the registered 2.0-utility-unit threshold under recorded labels and costs. It does not establish an implementable policy.
- C-0054 (shorter-attempt discrimination), from E-0040 (stored-trace comparison), reports that the shorter member of discordant MathConstruct pairs is correct at rate 0.661 versus chance 0.5, with simultaneous interval 0.545–0.770. The panel has 276 problems and stored seeds 1–12. These are not independent training replications, and the result does not establish transfer to Qwen3.
- C-0058 (token-gated shorter-attempt selection), from E-0047 (stored policy evaluation), met its scoped MathConstruct efficiency criterion. No Euler improvement is established.
- C-0031 (corrected hint-prompting comparison), from E-0026 (OR evaluation), does not demonstrate a utility gain or a difference from the two-attempt agreement baseline. This is not established absence of a gain; discarded failed-attempt costs were excluded.

Verified papers supply relevant comparisons. [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) reports majority-derived training. [ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning](https://arxiv.org/abs/2504.21370) and [L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning](https://arxiv.org/abs/2503.04697) use correctness-informed objectives. Their results do not establish label-free Qwen3 compression.

## Current hypotheses

Part B has no established fresh Qwen3 training benefit.

Existing hypothesized claims cover C-0071 (correctness-aligned reward transfer), C-0072 (wrong-mode reinforcement), C-0073 (termination explains shortness), C-0075 (grading and accounting artifacts), C-0076 (degenerate-answer exploitation), C-0077 (difficulty limits signal), and C-0078 (underpowered training comparisons). C-0074 (shared-parameter interference) remains parked.

The new C-0103 (family-specific efficiency learning) predicts improved training-family accuracy but reduced unseen-family accuracy while both populations shorten. Actual updates evaluated on disjoint families can contradict it.

Additional live distinctions are accuracy-neutral compression, difficulty-dependent harm, shortness as modal-answer membership, and optimizer-driven changes. These remain reasoning or speculation. A rollout screen can describe associations; matched updates are needed to establish trainability and transfer. Finish-before-cap-only and shuffled-reward controls separate important alternatives.

Other threads retain their scope: C-0100 (Part A baseline frontier), C-0060 (Euler selector-limited acquisition), C-0050 (censored execution provenance), and C-0102 (no-check proof generation). The thread around C-0053 (confident shortcut errors) is paused; its logger, execution-state, route, and grading alternatives remain unresolved.

## Tried and dropped

The graveyard retains reduction menus, timeout replays, operator/witness approaches, constraint compilation, unidentifiable zero-inflated failure models, failed hint-adoption explanations, imprecise provenance-gated hints, ineffective proof-refutation gates, dependency-incomplete donor lemmas, unsuccessful single-hole repair, numerical-root hints, and an infeasible proof resource ladder. Their recorded revival conditions remain unmet here.

This iteration drops an invalid unconditional tail-covariance falsifier, unsupported numerical gates, and claims that descriptive cap trends already rescue statistical power. The compression and termination hypotheses remain live.

## Open questions and next step

We do not know yet whether Qwen3 has sufficient MathConstruct capability, whether shortness contains information beyond termination, or whether compression transfers across families.

The next preparation is the planned small-model/cascade screen and 10-row throughput dry run, followed by an endpoint-specific power decision for the fresh reward screen. Tool access, reward normalization, accuracy noninferiority margins, grading, and full logging must be fixed first. The proposed reward screen costs an estimated 2–4 GPU-hours; throughput and decisive power are unverified.

Keep diagnostic held-out families separate from final confirmation families. An unsuccessful execution, a contradicted prediction, and an imprecise result remain different outcomes.
~~~
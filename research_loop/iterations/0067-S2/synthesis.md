I reviewed C-0122 (construction-size dependence of shortness alignment) and C-0123 (shortness-specific training attribution) against the gate review, retained records, and verified literature. Training attribution now ranks first; the construction-size question remains conditional because neither its statistical power nor its separation from completion selection is established. Neither question is empirically resolved, and no new measurements or claim promotions are justified. [OBS:review.md] [OBS:knowledge/claims.jsonl] [INFER]

**Responses to the review**

```response
- issue: "The construction-size question was ranked first using the cost of a specification check rather than the cost and power of a decisive experiment."
  decision: alternative
  reason: "I remove the first-place ranking and the implication that zero GPU-hours buys a decisive test. Claude must compute endpoint-specific clustered precision before experimental admission; the small calibration raises concern but does not establish a universal required sample size or prove that every affordable panel is underpowered."
- issue: "Conditioning on completion can create the apparent construction-size interaction."
  decision: alternative
  reason: "I add cap-induced selection as a central alternative explanation and require completion and truncation reporting by prespecified size stratum. Treating every capped attempt as longest and incorrect changes the estimand, so that convention can only be a separately labelled sensitivity analysis; matching completion rates alone does not remove selection bias."
- issue: "The proposed training-attribution update removed its contradictable prediction and left equivalence margins unspecified."
  decision: alternative
  reason: "I restore directional predictions with explicit zero thresholds for accuracy, tokens and utility, and define a proposed two-utility-unit band only for assessing material utility equivalence. Across-training-run standard deviation belongs in uncertainty and power calculations, not in a practical equivalence margin that becomes more permissive as training gets noisier."
- issue: "The shuffled reward changes optimization noise as well as removing the shortness association."
  decision: alternative
  reason: "I require both intended-minus-finish-only and intended-minus-shuffled contrasts and explicitly limit the shuffled arm's causal interpretation. Finish-only training avoids permutation noise but remains stochastic, and independent training repetitions must contribute to uncertainty for both contrasts."
- issue: "The MathConstruct reference matrix claims more inspection than the verified abstract supports."
  decision: accept
  reason: "The revised discussion and matrix use only the abstracts fetched in this session. Claims about inspected parser sections, matrices and lists are removed."
- issue: "External training-record paths need descriptions, and the absence of a new proof finding should remain explicit."
  decision: accept
  reason: "I identify the external paths as the iteration-62 Part B training synthesis and its negative final review. Part P has no new finding in this scan and remains with its existing proof-generation thread."
```

**Analysis**

This is a single-author gate revision of problem discovery. No search lens was supplied, so the analysis uses assumption mining: whether shorter output remains informative after completion selection, and whether a training comparison identifies a reward-specific effect. No new method is proposed.

The external [iteration-62 training synthesis](~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md) contains the proposed finish-only, shortness, and within-finisher shuffled-shortness training arms. Its [final review](~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md) rejects the design as ready to execute because population definitions, mathematical interpretation, power, and execution checks remain unresolved. These are design records, not completed training evidence. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]

**1. C-0123 — Can training gains be attributed to shortness?**

**Kind: question. Scope: Part B, reinforcement-learning training, in the standard no-check setting.**

The problem is whether assigning larger rewards to shorter completed trajectories improves accuracy and cost beyond completion incentives and optimization effects that also occur under shuffled rewards. Offline correctness measurement is allowed; answer-time judging remains excluded. [OBS:CHARTER.md] [INFER]

The control is already present in T06, the existing Part B training thread. The remaining gap is its execution and interpretation, not its absence. E-0102, the fresh untrained Qwen3-4B capability and reward screen, contains a frozen-rollout permutation diagnostic; that diagnostic does not measure the effect of training with shuffled rewards. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md]

*Closest work.* [*Spurious Rewards: Rethinking Training Signals in RLVR*, arXiv:2506.10947](https://arxiv.org/abs/2506.10947), reports model-dependent improvements under uninformative rewards and attributes an important role to clipping bias. [FACT:arXiv:2506.10947] [*Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward*, arXiv:2512.16912](https://arxiv.org/abs/2512.16912), connects spurious rewards to entropy reduction while finding that entropy reduction alone is insufficient. Neither abstract establishes the outcome for Qwen3-4B on MathConstruct. [FACT:arXiv:2512.16912] [INFER]

*What the controls identify.* Let \(F\) indicate normal completion with a parsable answer, and let \(S\) be the shortness score. The intended reward is \(FS\). Permuting \(S\) uniformly among finishers preserves their reward multiset and removes the empirical score–trajectory association in expectation:

\[
\mathbb E_{\sigma}\!\left[
\frac1m\sum_{j=1}^{m}(Y_j-\bar Y)S_{\sigma(j)}
\right]=0,
\]

where \(m\) is the number of finishers and \(Y_j\) is offline correctness. This identity does not imply identical gradient variance, clipping behavior, or subsequent rollout distributions. [INFER]

Accordingly, the two required contrasts answer different questions:

| Contrast | Interpretation and limitation |
|---|---|
| Intended shortness reward minus finish-only reward | Tests the incremental effect of the shortness reward specification, including changes in reward magnitude and optimization. |
| Intended shortness reward minus completion-preserving shuffled reward | Tests the effect of retaining the reward–trajectory association under the registered training procedure, including differences caused by permutation noise. |

Neither contrast alone identifies a pure correctness-alignment mechanism. Finish-only training is free of the added permutation randomness, but it is not noise-free. [INFER]

C-0128, the existing hypothesis about token changes under a **full within-problem reward shuffle**, remains distinct: its permutation also disrupts completion incentives. The completion-preserving control does not replace it. [OBS:knowledge/claims.jsonl]

*Mathematical interpretation.* For an actual parameter-update direction \(v\), define the trajectory score

\[
h_v(\tau,x)=v^\top\nabla_\theta\log p_\theta(\tau\mid x).
\]

Under the usual differentiability assumptions, the first-order change in an outcome \(Z\) is

\[
\left.\frac{d\,\mathbb E[Z\mid x]}{d\epsilon}\right|_0
=\operatorname{Cov}(Z,h_v\mid x).
\]

Replacing \(h_v\) with the shortness reward requires an additional alignment assumption. Consequently, the local exponential-reweighting argument in C-0126, the existing shortness-driven precision hypothesis, is a hypothesis about training behavior, not a guaranteed prediction of shared-parameter optimization. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md] [INFER]

*Contradictable claim and equivalence.* For each control \(c\), define intended-minus-control contrasts

\[
\Delta A_c=A_{\rm short}-A_c,\qquad
\Delta K_c=K_{\rm short}-K_c,\qquad
\Delta U_c=100\Delta A_c-0.5\Delta K_c,
\]

where accuracy is a fraction and \(K\) is thousands of fully charged tokens per problem. The directional benefit account predicts \(\Delta A_c\ge0\), \(\Delta K_c<0\), and therefore \(\Delta U_c>0\). These are testable inequalities, not established effects. [INFER]

For this question, I propose a **material-utility equivalence band of \([-2,+2]\) utility units**. A direct confidence interval wholly inside that band would exclude an incremental utility effect of at least 2 units in either direction; it would not establish identical accuracy, identical tokens, or absence of a reward mechanism. This is an explicitly proposed diagnostic margin, not a measured quantity, a previously registered training threshold, or a replacement for the charter’s method-success criterion. [SPEC]

Across-training-run variance must determine uncertainty and detectable effects. It should not determine practical equivalence: a noisier procedure must not make larger differences count as equivalent. Overlapping separate confidence intervals establish neither equivalence nor reward-independent drift. [INFER]

*Significance and uncertainty.* This is a fundamental attribution problem because shared-parameter training can change behavior without the intended correctness signal. Matching checkpoints, schedules, populations, and accounting is the engineering prerequisite. A valid beneficial contrast against both controls would reduce the concern, while a useful overall training gain could remain real even if shortness-specific attribution fails. [INFER]

*Cheapest establishing experiment and cost.* Repair and use T06’s existing matched training comparison, with independent training repetitions and a common evaluation population. Documentary consolidation costs **0 GPU-hours**, but it does not answer the question. The existing draft has a **16 GPU-hour ceiling**; the negative review does not establish that the required comparison fits that ceiling. No new training run is admitted here. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/synthesis.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]

**2. C-0122 — Does construction size change shortness alignment?**

**Kind: question. Scope: Part B, with implications for Part A inference-time selection.**

The problem is whether the shorter-is-correct relationship among normally completed MathConstruct attempts changes across specification-defined construction sizes, and whether any apparent change instead reflects completion selection. C-0054, the audited historical finding that shorter attempts discriminate correctness on pooled MathConstruct problems, does not establish this interaction on fresh Qwen3-4B attempts. [OBS:knowledge/claims.jsonl]

*Closest work.* [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197](https://arxiv.org/abs/2502.10197), establishes a benchmark of constructed mathematical objects with automated verification; the inspected abstract does not establish a usable size contrast in our development panel. [FACT:arXiv:2502.10197] [*ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning*, arXiv:2504.21370](https://arxiv.org/abs/2504.21370), uses the shortest **correct** sampled response as its length target. That correctness-conditioned objective does not establish label-free shortness alignment on construction tasks. [FACT:arXiv:2504.21370] [INFER]

*What fixed output size can and cannot explain.* If length is \(L_{ij}=b_i+V_{ij}\), adding the same required-output offset \(b_i\) to every attempt on problem \(i\) cannot change within-problem length ranks. But with token cap \(B\), an illustrative completion rule is

\[
F_{ij}=1\{V_{ij}+b_i\le B\}.
\]

Increasing \(b_i\) changes which attempts enter the completed subset. Thus the offset argument does not protect a statistic conditioned on \(F=1\) from selection effects. Whether that selection weakens, strengthens, or reverses the association depends on the joint distribution of length and correctness; the direction is not established by the supplied data. [INFER]

Likewise, for thinking length \(T\) and answer length \(O\),

\[
\operatorname{Cov}(Y,T+O\mid i,F=1)
=\operatorname{Cov}(Y,T\mid i,F=1)
+\operatorname{Cov}(Y,O\mid i,F=1).
\]

This motivates separate length reporting, but covariance and shorter-is-correct probability remain different endpoints. [INFER]

*Power evidence.* The retained, unaudited E-0102 calibration contains **80 attempts: eight generation seeds on each of ten development problems from nine source clusters**. Its report identifies only **two problems with mixed correctness**. These generation samples are not independent training repetitions, and the calibration’s covariance power calculation does not establish power for a size-stratum contrast. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/results/calibration.json]

Define \(r_s\) as the prespecified, problem-weighted shorter-is-correct rate among completed correctness-discordant pairs in size stratum \(s\), and let

\[
\delta=r_{\rm large}-r_{\rm small}.
\]

The ledger’s practical contrast is **0.10 probability units**. Before admission, Claude must estimate the standard error of this actual contrast by resampling source-problem clusters, preserving shared attempts and related problem variants. The approximate minimum detectable effect is \(2.80\,\mathrm{SE}(\hat\delta)\), or \(2.80s_D/\sqrt n\) when a valid cluster-level contribution representation is available. Pair count is not independent sample size. [OBS:knowledge/claims.jsonl] [INFER]

No numerical minimum detectable effect for \(\delta\) is available here. The reviewer’s concern is justified, but neither the historical pooled rate nor the small mixed-problem fraction establishes an exact required sample size. The question therefore receives no claim of affordable decisiveness. [INFER]

*Completion sensitivity.* Report completion, capped attempts, parser failures, thinking length, and answer length by the frozen size strata. Retain the completed-pair endpoint separately from whole-panel, cap-budgeted accuracy and cost. If capped attempts are assigned a synthetic “longest” rank, label that as a different endpoint; a capped attempt is incorrect only under the frozen answer-return and grading rule, not because truncation universally implies mathematical incorrectness. [INFER]

Matching observed completion rates can be informative, but equal completion rates do not guarantee equal selection mechanisms. A causal claim about output size would require stronger identification than a cross-stratum association or a completion-rate covariate. [INFER]

*Significance and uncertainty.* A reproducible residual interaction would delimit where shortness is a useful signal; it would not itself show that shortness training harms accuracy. A parser or specification artifact would instead be an evaluation defect. Reference-solution length is not a minimum required answer length, and size may remain confounded with mathematical difficulty. [INFER]

The distinct concern would weaken if there is no defensible size contrast, an adequately precise interval lies inside \((-0.10,+0.10)\), or the apparent interaction is accounted for by validated grading defects or completion selection. An imprecise interval does not make the question a non-problem. [INFER]

*Cheapest establishing experiment and cost.* First perform the specification and precision feasibility checks within T06’s fresh-data workflow. These require **0 additional GPU-hours** if the necessary fresh records already exist, but they are admission checks. E-0102’s **2–4 GPU-hour planning estimate** concerns its existing screen, not a powered size interaction. Any additional generation requires a validated panel size and cost estimate; otherwise the stratified result remains descriptive, without a verdict. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md] [INFER]

**Convergent points**

Both documents retain the construction-size question as unresolved and recognize that the shuffled training arm already exists. Both support direct matched contrasts rather than interpreting overlapping confidence intervals as equivalence. Agreement is not empirical support for either research question. [OBS:draft.md] [OBS:review.md]

**Divergent contributions retained**

The drafting model’s fixed-offset restriction survives, with its scope limited to an unchanged attempt population. The reviewing model’s completion-selection and permutation-noise concerns are retained as central interpretation limits. [OBS:draft.md] [OBS:review.md] [INFER]

**Conflicts and cheapest resolving actions**

| Unresolved issue | Resolving action | Cost |
|---|---|---|
| Whether an affordable panel can resolve the size interaction | Claude computes endpoint-specific clustered precision and cost from a frozen prospective design. | No additional GPU generation for planning; decisive experiment cost unknown. |
| Whether the interaction reflects completion selection | Prespecified completion sensitivity analysis; stronger causal attribution requires a separately justified design. | Incremental reporting can reuse fresh records; further generation uncosted. |
| Whether shuffled-arm underperformance reflects useful association or optimization noise | Interpret both trained controls jointly with independent repetitions and retained optimization traces. | Existing T06 comparison; feasibility within its 16 GPU-hour ceiling remains unverified. |

These uncertainties are not resolved by choosing one model’s argument. [INFER]

**Dropped**

- The first-place ranking based on a zero-GPU specification check is withdrawn because screening cost was confused with decisive-test cost.
- Claims of inspected MathConstruct task and parser sections are removed; this session verified abstracts.
- “No effect direction is established” is removed as the sole training prediction.
- Training standard deviation is rejected as the practical equivalence margin.
- No duplicate training thread is proposed. E-0049, the historical stored-Euler identification diagnostic, remains infeasible, and no graveyard direction is revived. [OBS:experiment/audit_codex.md] [OBS:knowledge/graveyard.jsonl]

Part A’s existing frontier thread retains its accounting and baseline questions. Part P has no new finding from this scan and remains with the active proof-generation thread. [OBS:knowledge/INDEX.md] [OBS:STATE.yaml]

**Open questions**

1. Can T06 execute the matched training controls with adequate precision and complete cost accounting? Its retained final review leaves that unresolved. [OBS:~/SJ/POSTECH/nlp/host/rloop/iterations/0062-T06-D/review_final.md]
2. Does the development panel contain a specification-defined size contrast with sufficient independent information? The cheapest check combines specification review with endpoint-specific precision planning. [INFER]
3. Can any apparent size interaction be separated from completion selection? A correlation with capped-attempt rates is a diagnostic, not causal identification. [INFER]

Any eventual method comparison must report accuracy, fully charged tokens, active-parameter tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\) beside measured baselines. Interpretation also requires finish reasons, truncation, token probabilities where available, failure kinds, and execution provenance. Infeasibility, falsification, and imprecision remain separate outcomes. [OBS:CHARTER.md] [OBS:PROMPT.md]

**Ranked shortlist**

1. **C-0123 — Shortness-specific training attribution.** It directly affects interpretation of Part B’s method claims and already has a home in the existing training comparison.
2. **C-0122 — Construction-size dependence of shortness alignment.** It is scientifically plausible but conditional on specification validity, identifiable completion effects, and an affordable precision calculation.

This is a qualitative priority ordering, not a computed information-gain score. Training attribution has broader immediate consequences; construction-size analysis is subordinate until its prerequisites hold. Neither item warrants a new parallel thread or an experimental success claim. [INFER]

**Knowledge updates**

Both questions remain open. The updates repair interpretation and testability without promoting or refuting any claim.

```claims-jsonl
{"op":"update","id":"C-0123","status":"open","statement":"For Qwen3-4B training on MathConstruct in the standard no-check setting, does the intended termination-controlled shortness reward improve the accuracy–tokens trade-off relative to matched finish-only and completion-preserving shuffled-shortness training, after accounting for independent training-run variability?","predictions":["The reward-specific benefit account predicts intended-minus-control accuracy differences of at least zero, fully charged mean-token differences below zero, and utility differences above zero relative to both finish-only and completion-preserving shuffled-shortness training on the same prespecified evaluation population; utility is 100 times accuracy minus 0.5 times thousands of tokens."],"falsified_by":"For either registered control, a direct uncertainty interval entirely below zero for the accuracy difference or entirely above zero for the token difference contradicts the corresponding directional prediction. A direct utility interval wholly within the proposed band [-2,+2] utility units establishes only material utility equivalence at that band, not equality of accuracy or tokens and not absence of a reward mechanism; overlapping separate intervals establish none of these conclusions.","notes":"Iteration 67 retains the already drafted controls in the existing Part B training thread. The two-utility-unit equivalence band is a proposed diagnostic margin requiring prospective registration, not a measured effect or a replacement for the charter success criterion. Training-run variability belongs in uncertainty and power calculations rather than in a noise-dependent equivalence margin. The shuffled arm preserves reward multisets within completion strata but can alter gradient noise and optimizer dynamics; the finish-only arm avoids permutation noise but remains stochastic. No numerical training MDE or feasible total training cost is established.","source":"A"}
{"op":"update","id":"C-0122","status":"open","notes":"Iteration 67 lowers the priority of the construction-size question below training attribution. A fixed problem-specific output-length offset cannot change within-problem ranks on an unchanged population, but a token cap can make that offset change which attempts complete. Specification-defined size strata, completion and truncation reporting, and a source-problem-clustered MDE for the 0.10-probability-unit size contrast are required before experimental admission. The retained fresh calibration does not establish that MDE. Treating capped attempts as longest and incorrect changes the estimand and is not a correction for missing completed trajectories; equal observed completion rates do not establish absence of selection bias. No additional generation is justified by the zero-GPU specification check alone.","source":"A"}
```

```refs-jsonl
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2512.16912","title":"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward"}
```

```matrix-csv
arXiv:2502.10197,"MathConstruct: Challenging LLM Reasoning with Constructive Proofs","Constructive mathematics evaluation","Mathematical objects have checkable properties","Benchmark with automated verification","Abstract fetched and inspected this session","Abstract does not establish size strata in our panel","Motivates specification review for construction-size dependence"
arXiv:2504.21370,"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning","Efficient reasoning through reinforcement learning","Correctness feedback identifies a shortest correct sampled response","Adaptive correctness-conditioned length target","Abstract fetched and inspected this session","Does not establish label-free construction-task alignment","Closest length-training comparison for the construction-size question"
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","Mathematical reinforcement learning with spurious rewards","Effects depend on model and optimization","Clipping bias can amplify prior behaviors","Abstract fetched and inspected this session","Reported effects do not determine Qwen3-4B construction-task outcomes","Motivates matched trained controls for shortness attribution"
arXiv:2512.16912,"Exploration vs Exploitation: Rethinking RLVR through Clipping, Entropy, and Spurious Reward","Reinforcement learning with spurious rewards","Clipping and reward alignment affect performance","Entropy reduction and a reward-misalignment account","Abstract fetched and inspected this session","Entropy reduction alone is insufficient; project transfer remains untested","Qualifies interpretation of shuffled-reward training"
```

~~~brief
**What changed.** Training attribution now ranks above the construction-size question, whose power and completion-selection effects remain unresolved.

**Question.** Do shorter completed answers remain informative when constructions grow, and do training gains depend specifically on rewarding shortness?

**Result.** C-0123 (shortness-specific training attribution) stays with the existing Part B training thread. Its intended reward needs comparison with both finish-only and shuffled-shortness training. C-0122 (construction-size dependence of shortness alignment) remains conditional on a defensible size contrast and sufficient statistical precision.

**Why we think so.** The retained training draft already includes the controls, but its final review remains negative. Verified papers motivate the attribution concern without resolving it for our model. The completion-selection explanation is reasoning only; the available calibration is unaudited.

**What would prove it wrong.** A precise matched training comparison could establish a beneficial reward-specific effect. A precise size comparison excluding a difference of 0.10 in shorter-is-correct probability would weaken the construction-size concern.

**Disagreements.** The models differ on how strongly the small calibration establishes underpower. This revision also rejects using training variability as the practical equivalence margin.

**Next.** We do not know yet whether a decisive size comparison is affordable. Claude should check specifications and compute its clustered precision using fresh development records: no additional GPU generation for planning. The training comparison has an existing 16 GPU-hour ceiling, but its feasibility remains unverified.
~~~

The next scout step is a feasibility-gated proposal for the construction-size question; the higher-ranked training-attribution requirement remains with its existing owner. Calibration is passed, and this thread has no pending experiment that permits an analysis-stage vote. The zero-GPU estimate below covers proposal and feasibility work only, not a decisive experiment. [OBS:STATE.yaml] [INFER]

```vote
next: P
focus: [C-0122]
reason: "Develop the construction-size question only through a specification and endpoint-specific power gate; keep the higher-priority shortness-training attribution comparison with the existing Part B training thread."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```
I merged the two hypothesis proposals and both reviews for C-0070 (whether label-free reinforcement learning improves mathematical computation). The defensible conclusion is that offline reward discrimination motivates investigation but does not establish a training benefit; reward calibration, optimization, evaluation validity, and statistical power remain separate questions. No experiment was run, and no training effect or numerical power gate is established. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 1. Convergent

### Scope and evidence

Both candidates address Part B in the standard **no-check setting**: training rewards use problems, generated attempts, and their traces. Gold labels may support offline evaluation and the explicitly supervised comparison arm, but not the proposed label-free reward. The required comparisons are the untrained model, reinforcement learning with verifiable gold-answer rewards (RLVR), and majority-reward test-time reinforcement learning (TTRL), evaluated on the same problems. [OBS:candidates/A.md] [OBS:candidates/B.md]

C-0054 (shorter-attempt discrimination on MathConstruct), backed by E-0040 (stored-pair trace-discrimination experiment), records a problem-weighted, tie-adjusted correctness-selection rate of **0.661**, with simultaneous interval **[0.545, 0.770]**, against chance **0.5**. Candidate A describes a panel of 276 problems and stored seeds 1–12, with observed correctness discordance on 110 problems. These are inference attempts, not independent training runs; the finding concerns recorded labels and the selected discordant population, with raw-row validation limitations reported in the reviews. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:reviews/R2.md]

Both candidates retain four broad possibilities: useful correctness information, reinforcement of wrong answer modes, length or termination effects, and evaluation artifacts. Their agreement supplies no additional empirical support. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

### Common mathematical starting point

Let \(Y\) be validated binary correctness, \(p_i=P(Y=1\mid i)\), and \(r_i\) the probability that a preference selects the correct member of a correctness-discordant pair on problem \(i\), with ties worth half a win. Under independent, identically distributed attempts,

\[
\pi_i=2p_i(1-p_i),\qquad
\Delta\mathrm{acc}_{\mathrm{select},i}
=\pi_i(r_i-\tfrac12)
=p_i(1-p_i)(2r_i-1).
\]

The two expressions are exactly equal. The correction previously attached to C-0046 (difficulty-dependent acquisition value) prevents an extra factor of two; it does not replace the ledger formula with a different formula. Population calculations must retain problem-specific \(p_i\) and \(r_i\), rather than substitute a pooled selector rate. [OBS:knowledge/claims.jsonl] [INFER]

### Shared next measurement

Both candidates favor a frozen stored-attempt diagnostic before training. Its merged scope is reward–correctness association, decomposed by problem, execution conditions, termination state, and normalized answer mode. Candidate B adds difficulty, malformed-answer agreement, and available confidence fields; Candidate A adds validation and contribution-weighted cost reconciliation. [OBS:candidates/A.md] [OBS:candidates/B.md]

Claude should perform any extraction, labeling, or measurement; Codex should review the manifest, code, existing records, and report. The diagnostic requires **0 new GPU-hours if qualifying records already exist**; CPU and labeling costs remain unknown. Missing required records make an endpoint infeasible, rather than negative. [OBS:candidates/A.md] [OBS:context/code_pointers.md] [INFER]

## 2. Divergent

The following contributions survive review with the qualifications stated below. Source labels identify provenance, not evidential strength.

### C-0071 — Correctness-aligned reward transfer  
*Sources: both; mathematical repair from A.*

A trace reward could identify better attempts and induce parameter updates that improve correctness. The information premise and the training-transfer premise must be tested separately. [SPEC]

For frozen reward \(R\), let \(s=\nabla_\theta\log\pi_\theta(\tau\mid i)\) be the **trajectory score**, the gradient of log trajectory probability. Let \(g_R=\mathbb E[(R-b_i)s]\), \(g_Y=\nabla_\theta\mathbb E[Y]\), and \(P\) represent the optimizer’s transformation of the reward gradient. A small update predicts

\[
\Delta\mathrm{acc}=\eta g_Y^\top P g_R+O(\eta^2).
\]

Thus ranking accuracy alone does not determine the learning effect. [INFER]

A’s two-state illustration uses \(p_i=\sigma(z_i)\) and symmetric binary reward calibration

\[
P(R=1\mid Y=1)=\rho_i,\qquad
P(R=1\mid Y=0)=1-\rho_i.
\]

An ordinary gradient step in correctness log-odds \(z_i\) predicts

\[
\Delta p_i=\eta[p_i(1-p_i)]^2(2\rho_i-1)+O(\eta^2).
\]

Here \(\rho_i\) is a **reward-calibration parameter**, not automatically the pairwise ranking accuracy \(r_i\). Under this model, the leading-order effect changes sign at \(\rho_i=1/2\); B’s proposed sign-flip test survives only with this calibration and update specification. [INFER]

**Distinct prediction and falsifier.** Validated residual reward information accompanies positive correctness-gradient alignment. Nonpositive residual information rejects the information premise; nonpositive alignment rejects the transfer premise. A prospective test still needs a fixed update, predicted effect magnitude, and adequate precision. [INFER]

**Evidence and prior.** E-0040 motivates the information premise, but supplies no training-gradient evidence. Prior plausibility is medium. If true, calibrated trace information could justify label-free training objectives. [OBS:knowledge/claims.jsonl] [SPEC]

### C-0072 — Wrong-mode reinforcement  
*Sources: both; restricted dynamics from A.*

Agreement can reward frequent wrong answers even when attempts are independent. This mechanism does not require inherited session state. [SPEC]

Let \(q_a\) be normalized answer-class probability and \(c\) the correct class. A’s idealized independent-peer agreement dynamics give

\[
\dot q_a=q_a\left(q_a-\sum_bq_b^2\right),\qquad
\dot p=p\left(p-\sum_bq_b^2\right).
\]

For a frozen modal target \(m\),

\[
\dot p=p\bigl(\mathbf1[c=m]-q_m\bigr).
\]

On wrong-mode problems with positive correct and modal mass, the latter predicts declining correctness. These are specified idealized dynamics, not an equation for every finite-rollout TTRL implementation. [INFER]

**Distinct prediction and falsifier.** Agreement increases while correctness decreases on validated wrong-mode problems, without requiring shorter or malformed outputs. Positive local correctness movement inconsistent with the frozen-target prediction rejects that restricted account. [SPEC]

**Evidence and prior.** *Tool Verification for Test-Time Reinforcement Learning*, arXiv:2603.02203, identifies reinforcement of frequent wrong answers as a failure mode and introduces external tool evidence. Its abstract was verified here; it supports plausibility, not prevalence in this project. Prior plausibility is medium. If true, no-check objectives need a justification beyond answer concentration. [FACT:arXiv:2603.02203] [SPEC] ([paper](https://arxiv.org/abs/2603.02203))

### C-0073 — Termination explains shortness  
*Sources: both; conditional restriction from A.*

Shorter correct attempts may reflect longer unsuccessful attempts running into caps or execution failures. Let \(L\) be length and \(Z\) the observed finish reason, truncation status, and available failure category. The restricted hypothesis is

\[
Y\perp L\mid(i,Z).
\]

It predicts shorter-attempt selection accuracy \(r_{\mathrm{matched}}=1/2\) within matched strata. Equivalently, for \(R=-L\),

\[
\operatorname{Cov}(Y,R\mid i)
=
\mathbb E[\operatorname{Cov}(Y,R\mid i,Z)\mid i]
+
\operatorname{Cov}(\mathbb E[Y\mid i,Z],\mathbb E[R\mid i,Z]\mid i),
\]

with the first term zero. [INFER]

**Distinct prediction and falsifier.** Length discrimination disappears within termination strata. A validated matched-pair interval wholly above \(1/2\) contradicts that restriction. Because termination is itself generated, conditioning tests residual discrimination; it does not establish a causal mediation explanation. [INFER]

**Evidence and prior.** Existing length and finish-reason results do not establish their conditional relationship. Prior plausibility is medium. If true, stopping behavior and computational competence require separate training interpretations. Execution matching must use available fields; the reviews report absent MathConstruct tool outputs. [OBS:reviews/R2.md] [SPEC]

### C-0074 — Shared-parameter interference  
*Source: A.*

An informative reward can improve some problems while harming others through shared parameters. This can occur even when reward calibration and termination controls pass. [SPEC]

With evaluation weights \(v_i\), training weights \(w_j\), \(a_i=\nabla_\theta p_i\), and \(b_j=\nabla_\theta\mathbb E[R_j]\),

\[
\Delta\bar p_{\mathrm{eval}}
=
\eta\sum_{i,j}v_iw_j a_i^\top P b_j+O(\eta^2).
\]

Separate weights repair the review’s concern about conflating training and evaluation populations. Within-problem terms are interpretable only where populations overlap or where a separate matched diagnostic is defined. [INFER]

**Distinct prediction and falsifier.** Positive local alignment coexists with a nonpositive aggregate, explained by negative cross-problem contributions. Nonnegative cross contributions and aggregate improvement matching the local prediction contradict the restricted interference explanation. [SPEC]

**Evidence and prior.** There is no project gradient evidence. Prior plausibility is medium as a mechanism, with low confidence about its relevance here. If true, the solution space concerns mathematically justified reward transfer across shared parameters. A feasible gradient diagnostic and its cost remain unspecified, so this hypothesis cannot yet authorize a run. [OBS:candidates/A.md] [OBS:reviews/R1.md] [INFER]

### C-0075 — Evaluation and accounting artifacts  
*Sources: both; decomposition from A.*

Incorrect labels, inconsistent execution histories, answer normalization, or omitted costs could produce apparent reward value without better computation. “Execution history” includes recipe, seed block, and whether attempts continued an existing session. [SPEC]

For recorded correctness \(\widetilde Y=Y+e\),

\[
\operatorname{Cov}(R,\widetilde Y)
=\operatorname{Cov}(R,Y)+\operatorname{Cov}(R,e).
\]

If \(m\) denotes omitted thousands of tokens, a method–baseline contrast satisfies

\[
\Delta U_{\mathrm{recorded}}-\Delta U_{\mathrm{validated}}
=100\Delta\mathbb E[e]+0.5\Delta\mathbb E[m].
\]

**Distinct prediction and falsifier.** Validation or accounting reconciliation removes the apparent advantage without changing trajectories. A contribution-weighted correction bound smaller than the claimed margin, together with surviving validated advantage, contradicts the artifact explanation for that margin. An unweighted defect rate is insufficient. [INFER]

**Evidence and prior.** C-0006 (audited grader-defect sample), from E-0006 (review of frozen old-grader errors), records defects in 20 of 40 selected errors; this is a selected audit sample, not a population defect estimate. Prior plausibility is high enough to check first. If true, the immediate need is valid evaluation rather than a new training mechanism. [OBS:knowledge/claims.jsonl] [INFER]

Unlabeled adaptation on evaluation inputs is not automatically leakage: it is part of TTRL’s stated setting. Transductive adaptation and held-out generalization must be declared separately, and forbidden information must be identified before calling a result leakage. [FACT:arXiv:2504.16084] [INFER] ([TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084))

### C-0076 — Degenerate-answer reward exploitation  
*Source: B; separated from termination proxy after review.*

Malformed or empty outputs might receive agreement reward if normalization maps them to the same answer class. This is an implementation-dependent risk, not an established property of the stored rows. [SPEC]

Under C-0072’s independent-peer agreement model, a degenerate class \(d\) has

\[
\dot q_d=q_d\left(q_d-\sum_bq_b^2\right).
\]

It grows only when its reward advantage is positive. [INFER]

**Distinct prediction and falsifier.** Reward increases through a rising contribution from rewarded degenerate collisions while validated accuracy does not improve. If malformed outputs cannot earn agreement reward under the frozen implementation, that collision pathway is unavailable. Stable malformed-output rates do not exclude reinforcement of well-formed wrong answers. [SPEC]

**Evidence and prior.** No supporting project measurement exists; prior plausibility is medium and implementation-dependent. If true, reward semantics and computation must be distinguished. A token reduction alone is an efficiency result, not evidence of better mathematical computation. [OBS:reviews/R2.md] [INFER]

### C-0077 — Difficulty limits correctness signal  
*Source: B; narrowed after review.*

Correctness-directed signal may be scarce because few attempts disagree in correctness, even when a reward ranks such pairs well. This differs from poor reward quality at fixed difficulty. [SPEC]

The relevant selection mass is \(\pi_i=2p_i(1-p_i)\); under C-0071’s illustrative logit update, the correctness movement scales with \([p_i(1-p_i)]^2(2\rho_i-1)\). Both vanish as \(p_i\) approaches zero or one. This does **not** imply that every reward gradient vanishes: rewards can distinguish equally correct or equally incorrect trajectories. [INFER]

**Distinct prediction and falsifier.** The calibrated model predicts small correctness movement on extreme-difficulty problems and larger movement at intermediate difficulty, holding other quantities fixed. A sufficiently precise discrepancy from that registered quantitative prediction rejects the restricted account. B’s suggested mean-discordance threshold of 0.15 remains an uncalibrated screening suggestion, not a gate. [SPEC]

**Evidence and prior.** C-0012 (unidentified zero-success mass), from E-0012 (difficulty-distribution comparison), does not establish a U-shaped difficulty distribution. Prior plausibility is medium. If true, problem-pool composition matters, but no curriculum method is proposed at this stage. [OBS:knowledge/claims.jsonl] [INFER]

### C-0078 — Training comparison is underpowered  
*Source: B; retained as a statistical explanation.*

A real effect might remain undecidable because problem-sampling uncertainty and independent-training-run variability exceed the effect. This explains an inconclusive experiment, rather than a computational failure mechanism. [SPEC]

For a specified paired endpoint \(D_i\) and \(n\) problem clusters,

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n.
\]

The minimum detectable effect (MDE) must use the variance of that endpoint. Independent training variability requires additional accounting; inference-seed contrasts do not identify it. [INFER]

**Distinct prediction and falsifier.** The applicable MDE exceeds the model-derived plausible effect. A defensible endpoint-specific MDE at or below that effect contradicts the underpower account for that design. Neither quantity is established here. [INFER]

**Evidence and prior.** G-0007 (parked provenance-gated hint prompting) records prior imprecision, not a variance estimate for reinforcement learning. Prior concern is high for a small panel, but its magnitude is unknown. If true, the evaluation design must change before an efficacy run; no old method is revived. [OBS:knowledge/graveyard.jsonl] [INFER]

## 3. Conflicts

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Selection identity versus learning law | B proposes a training slope proportional to \(\pi_i(r_i-\tfrac12)\); A requires gradient alignment and an explicit update. Both reviews request correction. | Specify the actual reward, parameterization, and optimizer, then derive the local prediction. **0 GPU-hours** for derivation; empirical gradient verification cost unknown. |
| Majority accuracy as a ceiling | B treats initial finite-sample majority accuracy as an upper bound; A restricts the account to specified modal dynamics. | Literature check completed here at **0 GPU-hours**. *TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084, reports exceeding initial majority performance. *When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling*, arXiv:2606.28661, concerns sampling and selection. The unrestricted bound is removed following review; the restricted mechanism remains. [FACT:arXiv:2504.16084] [FACT:arXiv:2606.28661] |
| Whether stored rows settle training power | B and parts of R1 describe the census as decisive; A and R2 say training endpoint variance remains unidentified. | Inventory the endpoint and available variance components before computing power. **0 GPU-hours** for this review; independent training variability needs a separately costed design. The census is retained without an automatic training go/no-go. |
| Whether stored extremes establish signal starvation | B emphasizes small estimated discordance; R2 warns that few samples and dependence can mimic extreme difficulty. | Claude reports sampling uncertainty, missing discordance, and execution dependence on the frozen panel. **0 new GPU-hours**, CPU time unknown. |
| Which candidate is preferable | R1 prefers B’s operational diagnostic; R2 prefers A’s mathematical qualifications and lists fatal flaws in B’s unrestricted claims. | No additional vote is evidence. Preserve B’s diagnostic and A’s restrictions, with unresolved feasibility stated explicitly. **0 GPU-hours**. |

The cited papers were located in this session: [TTRL](https://arxiv.org/abs/2504.16084) and [When More Sampling Hurts](https://arxiv.org/abs/2606.28661). Their project-specific applicability still requires measurement.

## 4. Dropped

| Removed item | Review reason and retained boundary |
|---|---|
| A universal policy-gradient law derived solely from pairwise ranking accuracy | R2 identifies a fatal missing derivation; R1 also requests a model-specific slope. Retain the selection identity and explicitly conditional learning equations. |
| A universal initial-majority ceiling, necessarily falling pass@\(k\), or exact gain equal to a majority gap | R1 and R2 restrict the ceiling; R2 rejects the diversity implication. Pass@\(k\) means probability of at least one correct answer among \(k\) specified samples, while majority accuracy measures the selected answer. Neither follows from concentration alone during policy change. |
| Automatic training-power clearance from stored inference rows | R2 identifies a fatal variance and effect mismatch; R1 also notes missing training variance. Retain endpoint-specific power planning. |
| C-0031 as evidence of majority-vote gains | R1 flags misattribution. C-0031 records corrected Progressive-Hint Prompting on the OR word-problem panel, with no demonstrated difference from the stored ASC-2 agreement baseline. |
| C-0049 as established length confounding, or C-0039 as evidence of empty collisions | R2 notes that C-0049 is a parked visible-failure hypothesis and C-0039 is a parked answer-law model explicitly assuming empties never collide. Retain both mechanisms as untested possibilities only. |
| Automatic labeling of unlabeled test-time adaptation as leakage | R2 requires a declared transductive versus held-out target and an actual information violation. |
| “No reward gradient” on extreme-difficulty problems | R2 restricts this to correctness-directed signal under the specified model. |
| Stable malformed-output frequency as a falsifier of all reward hacking | R2 notes that a well-formed wrong answer can also exploit agreement. |
| An asserted 8–16 GPU-hour training cost or presumed infeasibility of the larger model | Neither candidate supplies throughput evidence. Retain the resource-feasibility question and B’s proposed short dry run, without treating its duration or affordability as established. |
| A numerical effect threshold inferred from qualitative mechanisms | Both reviews identify missing quantitative calibration. Symbolic predictions survive; no numerical training gate is invented. |

These are removals or restrictions of proposed inferences, not experimentally killed methods. No new graveyard entry is warranted. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 5. Ranked shortlist

1. **C-0075, evaluation and accounting artifacts:** validate the target before attributing reward information or training improvement. [INFER]
2. **C-0073, termination explains shortness:** directly tests the most concrete existing trace signal with stored records. [INFER]
3. **C-0071, correctness-aligned reward transfer:** central scientific bridge from selection to learning, requiring explicit calibration and optimization assumptions. [INFER]
4. **C-0072, wrong-mode reinforcement:** distinguishes agreement from correctness and bears directly on the no-check training baseline. [INFER]
5. **C-0077, difficulty limits correctness signal:** separates reward quality from the availability of informative attempts. [INFER]
6. **C-0076, degenerate-answer reward exploitation:** inexpensive implementation diagnostic, kept separate from general wrong-mode reinforcement. [INFER]
7. **C-0074, shared-parameter interference:** scientifically distinct, but its measurement cost and feasibility remain unresolved. [INFER]
8. **C-0078, training comparison underpower:** a mandatory design constraint rather than evidence against a learning mechanism. [INFER]

### Discrimination table

These are conditional predictions, not results. The hypotheses can coexist. [SPEC]

| Hypothesis | Validated, matched stored associations | Answer and termination behavior | Local training or gradient test | Validation or power diagnostic |
|---|---|---|---|---|
| Correctness-aligned transfer | Residual information survives | No necessary mode or length change | Positive calibrated alignment | Advantage survives correction |
| Wrong-mode reinforcement | Agreement can favor wrong answers | Wrong-mode concentration rises | Wrong-mode correctness falls under specified dynamics | Failure survives valid grading |
| Termination proxy | Matched length rate equals \(1/2\) | Signal lies between termination strata | Changes may chiefly affect stopping | Labels can remain valid |
| Shared-parameter interference | Local information survives | No necessary output-format signature | Positive local, adverse cross-problem terms | Requires gradient feasibility |
| Evaluation artifacts | Information changes after validation or history matching | Normalization may change apparent modes | Recorded and validated effects differ | Correction accounts for the margin |
| Degenerate-answer exploitation | Malformed classes receive reward | Rewarded degenerate contribution rises | Reward rises without corresponding correctness | Depends on normalization semantics |
| Difficulty limitation | Low discordance with uncertainty quantified | No required format signature | Model predicts smaller extreme-difficulty movement | Limited attempts may leave difficulty unknown |
| Underpower | Offline signal can be present | No required behavior signature | Effect interval remains indecisive | Applicable MDE exceeds plausible effect |

### Highest information gain per GPU-hour

Use **one frozen stored-row reward-validity census**, with Euler seeds 1–6, the stored MathConstruct OWN-EF generation recipe’s seeds 1–12, and grader-repaired OR rows as candidate inputs. Availability determines eligible endpoints; this list is not an assertion that every field or validated label exists. [OBS:candidates/B.md] [INFER]

The census should retain:

- A fixed reward definition for leave-one-out majority agreement, shorter-attempt preference, and tail confidence only where stored; normalization and tie handling must be explicit. [OBS:candidates/B.md]
- Per-problem correctness, discordance, and reward discrimination with uncertainty; \(r_i\) remains unestimated when no correctness-discordant pair is observed. [INFER]
- Matched termination and execution comparisons using available fields, plus malformed-answer reward contribution and uncertain modal identity. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]
- Contribution-weighted label and cost reconciliation, with every incurred token stage charged. [OBS:candidates/A.md]
- Power for the **stored diagnostic endpoint**, without presenting that variance as trained-minus-untrained variance. [OBS:reviews/R2.md] [INFER]

This costs **0 new GPU-hours conditionally on record availability**. It can challenge artifact and proxy explanations and characterize agreement risk; it cannot establish beneficial optimization, shared-parameter transfer, or training power. B’s proposed 50-step memory/throughput dry run remains a later feasibility action with unknown GPU-hour cost, not an efficacy experiment or an approved budget. [INFER]

Eventual comparisons must show accuracy and fully charged tokens beside each measured baseline, with \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\) as a secondary summary. Training costs and any amortization denominator must be explicit. Missing execution requirements are **infeasible**; failed predictions after a valid run are **falsified**; intervals too wide to decide are **imprecise**. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0070","status":"open","notes":"Iteration 15 synthesis identifies untested reward-transfer, wrong-mode, termination, interference, artifact, degenerate-output, difficulty and power explanations. The expression p_i(1-p_i)(2r_i-1) is a two-attempt selection identity under independent sampling, not a general reinforcement-learning law. No training benefit or numerical training-power gate is established. The next proposed measurement is a validated stored-row reward census; training endpoint variance and resource feasibility remain unknown."}
{"op":"add","id":"C-0071","kind":"hypothesis","title":"Correctness-aligned reward transfer","statement":"In standard no-check mathematical computation, a calibrated trace reward retains correctness information after execution and termination controls and induces a positive local correctness-gradient alignment under a specified optimizer.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["For a frozen reward and update theta'=theta+eta*P*g_R, first-order accuracy change equals eta*g_Y^T*P*g_R and the alignment is positive.","In the explicitly calibrated binary logit model, first-order per-problem accuracy change equals eta*[p_i*(1-p_i)]^2*(2*rho_i-1), with sign threshold rho_i=0.5; rho_i is reward calibration and is not assumed equal to pairwise ranking accuracy."],"falsified_by":"A valid adequately precise comparison finds nonpositive residual reward information or nonpositive correctness-gradient alignment for the specified update; a prospective numerical effect and precision target must be registered before training.","source":"both"}
{"op":"add","id":"C-0072","kind":"hypothesis","title":"Wrong-mode reinforcement","statement":"In standard no-check mathematical computation, agreement rewards can reduce correctness by reinforcing a wrong answer mode under explicitly specified modal or independent-peer dynamics.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["For a frozen wrong modal target with correct-answer mass p>0 and modal mass q_m>0, the replicator model predicts dp/dt=-p*q_m<0.","For independent-peer agreement, the replicator model predicts dq_a/dt=q_a*(q_a-sum_b q_b^2)."],"falsified_by":"Adequately precise local measurements under the frozen reward and specified dynamics contradict the predicted negative correctness movement on validated wrong-mode problems; no unrestricted ceiling on trained accuracy is asserted.","source":"both"}
{"op":"add","id":"C-0073","kind":"hypothesis","title":"Termination explains shortness","statement":"On eligible stored mathematical-computation attempts, length has no residual correctness information after conditioning on problem and observed termination state.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["Under Y independent of length conditional on problem and termination state, the tie-adjusted shorter-attempt correctness rate within matched discordant pairs equals 0.5."],"falsified_by":"A validated problem-clustered confidence interval for matched shorter-attempt correctness lies wholly above 0.5; missing termination or matching fields make the corresponding endpoint infeasible, and conditioning alone does not establish causality.","source":"both"}
{"op":"add","id":"C-0074","kind":"hypothesis","title":"Shared-parameter reward interference","statement":"In standard no-check reinforcement learning for mathematical computation, negative cross-problem gradient contributions can defeat positive local reward-correctness alignment in shared model parameters.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["With separately declared evaluation weights v_i and training weights w_j, first-order aggregate accuracy change equals eta*sum_ij v_i*w_j*a_i^T*P*b_j.","On an appropriately matched diagnostic population, positive local alignment coexists with nonpositive aggregate alignment because cross-problem contributions are negative."],"falsified_by":"A feasible adequately precise gradient diagnostic finds nonnegative cross-problem contributions and aggregate improvement consistent with the local prediction; the diagnostic cost and numerical precision target remain unspecified.","source":"A"}
{"op":"add","id":"C-0075","kind":"hypothesis","title":"Reward evaluation and accounting artifacts","statement":"Apparent label-free reward value in mathematical computation can arise from recorded-label errors, unmatched execution histories or omitted tokens rather than improved validated computation.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["For recorded-minus-validated correctness error e and omitted thousands of tokens m, recorded-minus-validated method-baseline utility equals 100*Delta E[e]+0.5*Delta E[m].","Contribution-weighted validation and accounting corrections remove the apparent advantage without changing generated trajectories."],"falsified_by":"A valid contribution-weighted audit bounds the correction below the claimed advantage while validated execution-matched value remains positive; an unweighted defect count does not establish that bound.","source":"both"}
{"op":"add","id":"C-0076","kind":"hypothesis","title":"Degenerate-answer reward exploitation","statement":"In a no-check agreement-reward implementation that rewards malformed-answer collisions, reinforcement learning may increase reward by concentrating probability on degenerate answer classes without improving validated correctness.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["Under independent-peer replicator dynamics, a degenerate class grows when q_d exceeds sum_b q_b^2, with derivative q_d*(q_d-sum_b q_b^2).","The proposed collision pathway increases the contribution of rewarded degenerate answers while validated accuracy does not improve."],"falsified_by":"The frozen normalization and reward implementation prevents malformed answers from receiving agreement reward, or a precise contribution analysis excludes the degenerate-collision pathway; stable malformed-output frequency does not refute other reward-hacking mechanisms.","source":"B"}
{"op":"add","id":"C-0077","kind":"hypothesis","title":"Difficulty limits correctness signal","statement":"A mathematical-computation training pool concentrated near per-attempt correctness zero or one can limit correctness-directed signal under the specified selection and calibrated binary-logit models despite informative rewards on discordant attempts.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["Independent-attempt discordance equals 2*p_i*(1-p_i), and the calibrated binary-logit correctness update scales with [p_i*(1-p_i)]^2*(2*rho_i-1).","Both modeled correctness quantities approach zero at extreme difficulty, without implying that every reward gradient vanishes."],"falsified_by":"A registered adequately precise test contradicts the calibrated model's predicted difficulty-dependent movement; small observed discordance alone cannot establish extreme population difficulty or authorize a training gate.","source":"B"}
{"op":"add","id":"C-0078","kind":"hypothesis","title":"Training comparison underpower","statement":"A specified label-free reinforcement-learning comparison may remain inconclusive because its paired endpoint uncertainty, including independent-training-run variability, exceeds its plausible model-derived effect.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["For the specified paired problem endpoint, the minimum detectable effect is approximately 2.80*s_D/sqrt(n), with independent-training variability additionally accounted for, and exceeds the declared plausible effect."],"falsified_by":"A defensible endpoint-specific power calculation places the minimum detectable effect at or below the declared plausible effect; stored inference-seed variance alone cannot decide the training comparison.","source":"B"}
```

```refs-jsonl
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2603.02203","title":"Tool Verification for Test-Time Reinforcement Learning"}
{"id":"arXiv:2606.28661","title":"When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling"}
```

```matrix-csv
arXiv:2504.16084,"TTRL: Test-Time Reinforcement Learning","Reinforcement learning on unlabeled reasoning inputs","Majority-derived rewards; test-time adaptation","Learning from model-generated consensus","Abstract verified in this session; reported empirical results","Project-specific reward calibration and transfer remain untested","Required no-check training baseline; reports exceeding initial majority performance"
arXiv:2603.02203,"Tool Verification for Test-Time Reinforcement Learning","Test-time reinforcement learning with external tool evidence","Tool evidence helps identify reliable pseudo-labels","Verification-aware voting addresses frequent wrong answers","Abstract verified in this session","Uses external evidence outside the standard no-check setting","Supports wrong-mode risk; secondary checker extension rather than main baseline"
arXiv:2606.28661,"When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling","Repeated sampling and answer selection","Selection and sampling dependence determine usable gains","Modal and correlation ceilings constrain sampling benefits","Abstract verified in this session","Does not establish a universal ceiling for a changing trained policy","Relevant to selection theory; cannot justify an unrestricted reinforcement-learning ceiling"
```

~~~brief
**What changed.** The proposed connection between offline reward quality and learning is now separated into testable mechanisms, with no training benefit established.

**Question.** Can label-free reinforcement learning improve mathematical computation when rewards use only problems, attempts, and traces?

**Result.** C-0070 (the open no-check training problem) remains open. The leading scientific hypothesis is C-0071 (correctness-aligned reward transfer), but validation comes first: a reward that selects better stored attempts need not produce beneficial parameter updates.

**Why we think so.** An audited stored-attempt experiment supports shorter-answer discrimination on a restricted MathConstruct population. Training transfer, wrong-mode reinforcement, termination effects, and interference remain reasoning-based hypotheses. Verified literature supports majority-derived training as a baseline and reports frequent-wrong-answer risks.

**What would prove it wrong.** Validated reward information disappearing after termination matching would reject the information premise. Nonpositive correctness-gradient alignment would reject the proposed local transfer mechanism.

**Disagreements.** One model treats stored attempts as sufficient to decide training power; the other requires variance for the actual trained-versus-untrained endpoint. The synthesis retains the diagnostic without an automatic training gate.

**Next.** Claude should perform one frozen stored-row reward-validity census, reviewed by Codex. It needs zero new GPU-hours if the records qualify; CPU and labeling costs are unknown. We do not know yet whether training is affordable or adequately powered. The cheapest next checks are record eligibility, endpoint specification, and then a separately costed resource dry run.
~~~

~~~research-md
# Mathematical computation without a checker — research overview

## Problem

The project seeks methods that improve mathematical computation on the accuracy–tokens trade-off. Part A changes inference-time answer generation, selection, or stopping. Part B changes the model through reinforcement learning. The standard setting provides only the problem, attempts, and traces: no external checker or assumed self-built test.

C-0070 (label-free training benefit) is the current Part B question. Comparisons must include the untrained model, gold-answer reinforcement learning with verifiable rewards, and majority-derived test-time reinforcement learning on the same evaluation problems. Accuracy and fully charged tokens are primary; utility is the secondary summary \(U=100\,\mathrm{accuracy}-0.5\,\mathrm{thousands\ of\ tokens}\). Training cost and any amortization must be explicit.

## What is established

C-0042 (recorded hindsight opportunity), supported by audited E-0035 (stored-attempt hindsight analysis), establishes opportunity above the registered utility threshold under recorded labels and tokens. It does not establish an implementable policy or training opportunity.

C-0054 (shorter-attempt discrimination), supported by audited E-0040 (stored trace comparison), reports a selection rate of 0.661 against chance 0.5, with simultaneous interval [0.545, 0.770], on MathConstruct problems with observed correctness discordance. The candidate report describes 276 problems and stored seeds 1–12. These are inference attempts, not training replications; raw-row validation limitations remain.

C-0058 (token gate with shorter-answer selection), supported by audited E-0047 (stored policy evaluation), met its scoped MathConstruct efficiency criterion. The ledger does not establish a corresponding Euler improvement.

C-0031 (corrected OR hint-prompting comparison), supported by audited E-0026 (gold-independent reader evaluation), does not establish a utility advantage or superiority over the agreement baseline; discarded failed-attempt costs remain excluded.

The verified paper *TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084, supplies the majority-derived no-check training baseline and reports performance beyond initial majority accuracy. That is external evidence, not a project training result. The verified paper *Tool Verification for Test-Time Reinforcement Learning*, arXiv:2603.02203, discusses frequent wrong-answer reinforcement but uses external tool evidence, making its method a secondary extension.

## Current hypotheses

All new Part B hypotheses remain hypothesized, with no project training experiment:

- C-0071 (correctness-aligned reward transfer): test validated residual reward information and the correctness change predicted by a specified optimizer update.
- C-0072 (wrong-mode reinforcement): test whether agreement rises while correctness falls on wrong-mode problems under frozen, explicitly modeled rewards.
- C-0073 (termination explains shortness): test whether shorter-attempt discrimination returns to chance within matched termination states. This tests association, not causal mediation.
- C-0074 (shared-parameter interference): test positive local alignment against negative cross-problem contributions; measurement feasibility remains unresolved.
- C-0075 (evaluation and accounting artifacts): test whether contribution-weighted label and cost corrections explain the apparent advantage.
- C-0076 (degenerate-answer reward exploitation): inspect whether malformed-answer collisions earn reward and account for reward increases.
- C-0077 (difficulty limits correctness signal): test calibrated difficulty-dependent predictions while accounting for sparse sampling.
- C-0078 (training comparison underpower): compare endpoint-specific detectable and plausible effects, including independent training variability.

Part A continues separately. Existing hypotheses concern late-arriving information, selector limitations, observable failure kinds, evaluation distortion, execution-state confounding, sparse useful disagreement, and learned-gate imprecision. C-0059 (Euler observable-failure acquisition opportunity) is the current bounded diagnostic focus; the other thread’s experiment is not changed here.

## Tried and dropped

The graveyard retains reduction menus, longer timeout replays, operator/witness arms, constraint compilation, unidentified zero-success models, unsuccessful hint-mixture explanations, imprecise provenance-gated prompting, proof refutation gates, donor-lemma recombination, single-hole repair, numeric-root hints, and the infeasible proof resource ladder. Their recorded revival conditions remain binding.

This synthesis drops an unrestricted majority ceiling, a universal learning law inferred from selector accuracy, and automatic training-power clearance from inference rows. Those are rejected inferences, not experimentally falsified training methods.

## Open questions and next step

We do not know yet whether validated trace rewards transfer to training, whether the available records support the proposed conditioning, or whether a training comparison is affordable and powered.

The cheapest next step is one frozen stored-row reward-validity census, performed by Claude and reviewed by Codex. It uses zero new GPU-hours if qualifying records exist; CPU and labeling costs are unknown. It should characterize reward information, termination, answer modes, malformed-output rewards, and accounting. It cannot alone establish gradient transfer or training power. Numerical effect predictions and endpoint-specific power must precede an efficacy run.
~~~

```threads
threads:
  - problem: C-0070
    key_hypothesis: C-0071
    key_solution: null
    why: "Correctness-aligned reward transfer is the central untested bridge from useful stored preferences to training improvement; no Part B solution is established."
```
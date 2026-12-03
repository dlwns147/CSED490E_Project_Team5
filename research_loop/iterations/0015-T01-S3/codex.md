I reviewed C-0070 (whether label-free reinforcement learning improves math computation), the stored inference-time evidence, and the relevant baseline papers. The existing evidence supports investigating trace-derived rewards, but does not establish that those rewards produce beneficial training gradients. [OBS:knowledge/claims.jsonl] [INFER] The main distinction is between **recognizing better attempts, reinforcing correct answer modes, and improving a shared model**; these require different tests. [INFER]

### Scope and evidence boundary

This is Part B, thread T01, in the standard no-check setting: rewards use only problems, attempts, and their traces; validated answers are available only for offline diagnosis and the explicitly supervised baseline. No architecture or method changes are proposed here.

E-0040 (the stored-pair trace-discrimination experiment) reports a shorter-attempt correctness rate of 0.661, with simultaneous interval [0.545, 0.770], versus chance at 0.5 on MathConstruct. Its panel contains 276 problems and stored seeds 1–12; 110 problems have observed correctness-discordant pairs. The audit restricts that result to recorded labels, problem-weighted and tie-adjusted selection, and explicitly notes that raw rows were unavailable to the auditor. These are stored attempts, not independent training replications. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json] [OBS:knowledge/claims.jsonl]

The baseline citation needs clarification. **TTRL: Test-Time Reinforcement Learning**, arXiv:2504.16084, uses majority-vote-derived rewards on unlabeled data. **Tool Verification for Test-Time Reinforcement Learning**, arXiv:2603.02203, adds external tool evidence and therefore is not the standard no-check baseline. Both titles and abstracts were verified in this session; this is not a full implementation review. [FACT:arXiv:2504.16084] [FACT:arXiv:2603.02203] ([TTRL](https://arxiv.org/abs/2504.16084), [Tool Verification](https://arxiv.org/abs/2603.02203))

### Mathematical distinction: selection is not learning

For problem \(i\), let \(Y\in\{0,1\}\) denote validated correctness, \(p_i=P(Y=1)\), and \(r_i\) the probability that a label-free preference selects the correct member of a correctness-discordant pair, counting preference ties as half a win.

Under independent, identically distributed attempts, selecting between two attempts rather than retaining a randomly designated first attempt gives

\[
\Delta \mathrm{acc}_i=p_i(1-p_i)(2r_i-1).
\]

This is a **selection identity under the stated assumptions**, not a general policy-gradient law. A pooled problem-weighted estimate of \(r\) cannot replace the problem-specific \(r_i\) inside the population expectation without additional assumptions. [INFER]

For a frozen reward \(R\), model parameters \(\theta\), and trajectory score \(s=\nabla_\theta\log\pi_\theta(\tau\mid i)\), define

\[
g_R=\mathbb E[(R-b_i)s],\qquad
g_Y=\nabla_\theta\mathbb E[Y].
\]

For a small unpreconditioned update \(\theta'=\theta+\eta g_R\),

\[
\Delta\mathrm{acc}
=\eta\,g_Y^\top g_R+O(\eta^2).
\]

With optimizer preconditioning \(P\), the leading term becomes \(\eta g_Y^\top P g_R\). Thus reward ranking accuracy alone does not determine learning progress; gradient geometry, reward magnitudes, and optimizer behavior matter. [INFER]

The following five hypotheses are mechanistically distinct but can coexist. Their predictions discriminate restricted explanations; no observational signature proves a unique cause without the stated controls. [INFER]

### H1 — Correctness-aligned reward information transfers into learning

**Mechanism.** A trace-derived preference captures attempt quality within the same problem and execution conditions. Its advantage survives validation and is aligned with the model’s correctness gradient, so reinforcement learning amplifies genuinely better trajectories. [SPEC]

**Model and unique prediction.** Consider an explicitly idealized two-state model with correctness log-odds \(z_i\), \(p_i=\sigma(z_i)\), and symmetric binary reward noise satisfying

\[
P(R=1\mid Y=1)=r_i,\qquad P(R=1\mid Y=0)=1-r_i.
\]

Then

\[
\frac{\partial\mathbb E[R]}{\partial z_i}
=p_i(1-p_i)(2r_i-1),
\]

but an ordinary gradient step in \(z_i\) predicts

\[
\Delta p_i
=\eta[p_i(1-p_i)]^2(2r_i-1)+O(\eta^2).
\]

The extra factor shows why the proposed learning law requires an explicit parameterization and update rule. Pairwise selector accuracy equals this reward-noise parameter only under an additional calibration assumption. [INFER]

The distinguishing prediction is positive reward–correctness gradient alignment after matching execution state and accounting for finish reason, truncation, and length; a positive raw selector rate alone is insufficient. [SPEC]

**Falsifier.** On a validated, adequately powered panel, the matched reward advantage is nonpositive, or the reward gradient has nonpositive alignment with held-out correctness despite adequate measurement precision. The first rejects the information premise; the second rejects transfer through the proposed local model. [INFER]

**Evidence and prior.** E-0040 supports within-problem discrimination under recorded labels, but supplies neither on-policy reward calibration nor gradient measurements. Prior plausibility is **medium**: there is relevant observational evidence, but the training bridge is untested. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json] [INFER]

**Solution space if true.** Principled label-free training from calibrated trace information. [SPEC]

### H2 — Agreement rewards amplify popular wrong answers

**Mechanism.** Agreement measures answer frequency rather than correctness. A stable wrong mode can therefore receive a stronger learning signal than a correct minority, even with independent fresh attempts. This mechanism does not require shared-session dependence. [SPEC]

**Model and unique prediction.** Let \(q_a\) be the probability of normalized answer class \(a\), and \(c\) the correct class. For agreement with an independent peer, the expected reward conditional on answer \(a\) is \(q_a\). Under an idealized replicator dynamic,

\[
\dot q_a=q_a\left(q_a-\sum_bq_b^2\right),\qquad
\dot p=p\left(p-\sum_bq_b^2\right).
\]

For reward against a frozen unique modal answer \(m\),

\[
\dot p=p\bigl(\mathbf1[c=m]-q_m\bigr).
\]

Thus correct probability decreases when the frozen mode is wrong, while concentration increases. These equations describe idealized dynamics, not the exact finite-rollout TTRL optimizer. [INFER]

The distinguishing signature is increasing agreement accompanied by decreasing correctness specifically on validated wrong-mode problems, without requiring token shortening or censoring. [SPEC]

**Falsifier.** With the modal reward and sampling protocol fixed, sufficiently precise local measurements show positive correctness movement on wrong-mode problems inconsistent with the model. That rejects this restricted modal-amplification account, not every possible consensus failure. [INFER]

**Evidence and prior.** The verified abstract of *Tool Verification for Test-Time Reinforcement Learning* explicitly identifies reinforcement of frequent wrong answers as a failure mode. Whether that mechanism dominates these project populations is unknown. Prior plausibility is **medium**, with external support but no project-specific training evidence. [FACT:arXiv:2603.02203] [INFER] ([paper](https://arxiv.org/abs/2603.02203))

**Solution space if true.** No-check objectives whose justification distinguishes correctness information from answer concentration. [SPEC]

### H3 — Shortness is a termination proxy, not a computation signal

**Mechanism.** Correct attempts may be shorter because unsuccessful attempts continue until a cap or execution failure. Rewarding shortness can then primarily change stopping behavior, without improving mathematical computation. [SPEC]

**Model and unique prediction.** Let \(Z\) encode finish reason, truncation, and execution-failure category; let \(L\) be trajectory length. The restricted proxy hypothesis is

\[
Y\perp L\mid(i,Z).
\]

For two members matched on problem and \(Z\), length then gives \(r=1/2\). For a length reward \(R=-L\), the raw covariance decomposes as

\[
\operatorname{Cov}(Y,R\mid i)
=
\mathbb E[\operatorname{Cov}(Y,R\mid i,Z)\mid i]
+
\operatorname{Cov}(\mathbb E[Y\mid i,Z],
                   \mathbb E[R\mid i,Z]\mid i).
\]

The first term vanishes under the hypothesis; all apparent information comes from mixing termination states. [INFER]

The distinguishing prediction is disappearance of shorter-attempt discrimination within matched finish/censoring strata, accompanied by any later reward improvement concentrating in length or termination statistics. [SPEC]

**Falsifier.** Validated shorter-attempt discrimination remains positive among uncensored, normally completed, execution-matched pairs with adequate precision. [INFER]

**Evidence and prior.** E-0040 reports both length and finish-reason discrimination, but does not establish their conditional relationship. Prior plausibility is **medium** because termination is a credible confounder, not because it has been demonstrated. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [INFER]

**Solution space if true.** Training objectives that explicitly distinguish stopping behavior from computational competence. [SPEC]

### H4 — Shared-parameter interference defeats locally useful rewards

**Mechanism.** A reward can improve individual problems while its aggregate update harms other problems through shared parameters. This differs from H1’s failed reward calibration: the reward may be informative locally and still fail to transfer. [SPEC]

**Model and unique prediction.** Let \(a_i=\nabla_\theta p_i\), \(b_j=\nabla_\theta\mathbb E[R_j]\), and \(w_i\) be problem weights. Then

\[
\Delta\bar p
=
\eta\sum_{i,j}w_iw_j a_i^\top P b_j+O(\eta^2).
\]

Positive diagonal terms \(a_i^\top P b_i\) do not guarantee a positive total when cross-problem terms are negative. [INFER]

The distinguishing prediction is **positive within-problem alignment but nonpositive aggregate held-out alignment**, with negative cross-problem contributions accounting for the difference. Reward ranking, answer-mode calibration, and termination controls can all pass. [SPEC]

**Falsifier.** A sufficiently precise gradient analysis finds that cross-problem contributions are nonnegative and the total agrees with the local improvement prediction. [INFER]

**Evidence and prior.** C-0070 has no stored training or gradient evidence. Prior plausibility is **medium as a mechanism**, with low confidence that it explains this project’s eventual outcome. [OBS:knowledge/claims.jsonl] [INFER]

**Solution space if true.** Mathematically justified approaches to reward transfer across shared parameters. [SPEC]

### H5 — Evaluation, lineage, or accounting artifacts create apparent reward value

**Mechanism.** The apparent signal comes from incorrect recorded labels, mixed execution conditions, or omitted costs. Training against that signal would optimize a measurement artifact rather than the intended accuracy–token objective. This is the required boring hypothesis. [SPEC]

**Model and unique prediction.** Let \(\widetilde Y=Y+e\) be recorded correctness. Then

\[
\operatorname{Cov}(R,\widetilde Y)
=
\operatorname{Cov}(R,Y)+\operatorname{Cov}(R,e).
\]

Let \(m_a\) denote omitted thousands of tokens in arm \(a\). For a method–baseline contrast,

\[
\Delta U_{\rm recorded}-\Delta U_{\rm validated}
=
100\,\Delta\mathbb E[e]+0.5\,\Delta\mathbb E[m].
\]

The distinguishing prediction is that validation or provenance reconciliation removes the apparent advantage **without changing generated trajectories**. [INFER]

**Falsifier.** A contribution-weighted audit bounds label and accounting corrections below the claimed advantage, while matched-lineage comparisons retain the signal. An unweighted defect count is insufficient. [INFER]

**Evidence and prior.** The ledger documents prior grader defects, and E-0040’s audit leaves raw-row validation, duplicate handling, filtering, and missing-field defaults unresolved. Prior plausibility is **high enough to require checking first**, but these limitations do not establish that the shorter-attempt finding is false. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json] [INFER]

**Solution space if true.** A corrected evaluation foundation; no new training mechanism is licensed yet. [INFER]

### Discrimination table

The cells are conditional predictions of each restricted hypothesis, not measured outcomes. [SPEC]

| Hypothesis | Validated, execution-matched reward discrimination | Answer-mode diagnostic | Gradient diagnostic | Label/cost reconciliation |
|---|---|---|---|---|
| H1: transferable correctness signal | Positive residual discrimination | Benefit need not depend on modal correctness | Positive held-out alignment | Advantage survives |
| H2: wrong-mode amplification | Consensus can prefer wrong answers | Wrong-mode correctness falls as concentration rises | Sign follows modal correctness | Failure persists after correction |
| H3: termination proxy | Length advantage vanishes within termination strata | No necessary modal effect | Movement concentrated in stopping/length | Labels can remain valid |
| H4: parameter interference | Positive discrimination can survive | No necessary modal effect | Positive local but negative cross-problem contributions | Advantage remains locally valid |
| H5: measurement artifact | Advantage disappears after validation or lineage matching | Recorded modes may change after normalization repair | Recorded and validated targets disagree | Correction explains apparent benefit |

### Highest information gain per GPU-hour

The first measurement should be **the validated within-problem reward–correctness association, decomposed by execution state, termination state, and answer mode on one frozen stored panel**. It requires no new GPU generation if the necessary rows and audit labels exist. It can challenge H5, distinguish H3 from residual trace information, and expose H2’s wrong-mode risk before a training run; it cannot resolve H4’s gradient mechanism. [INFER]

Claude should perform that measurement; Codex can review its manifest, implementation, existing labels, traces, and report. Missing lineage, complete token accounting, answer normalization, or required audit labels makes the corresponding comparison infeasible rather than negative. [INFER]

No numerical minimum detectable effect is justified by the currently read summaries. Before a prospective run, compute

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n
\]

for the frozen paired endpoint, with problems as clusters and the actual weighting and selection procedure retained. If the detectable effect exceeds the plausible effect, redesign before running. Dependent pairs must not be counted as independent problems, and independent training runs are needed to assess training variability beyond problem-sampling uncertainty. [INFER]

For eventual training comparisons, report the untrained model, gold-answer reinforcement learning with verifiable rewards, and no-check TTRL on the same evaluation problems. Report accuracy, fully charged tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\); disclose training-token cost and any explicit amortization denominator separately from inference cost. A utility gain caused only by shorter outputs is an efficiency result, not evidence of better computation. [INFER]

C-0070 remains open. No training effect, numerical power gate, or novel solution is established here; the proposed hypotheses explain what must be separated before such a claim is warranted. [OBS:knowledge/claims.jsonl] [INFER]
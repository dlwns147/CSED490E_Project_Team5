I propose **four Part A pilots and four Part B pilots**. None uses a checker, a validity judgment, or an assumed self-test. Gold enters only offline evaluation, development-fold calibration where explicitly stated, and the required RLVR control.

The strongest starting points are **A1, B4, and B2**. They directly exploit—or falsify—the distinction between useful trace information and the cost of obtaining it.

Two qualifications apply throughout:

- **Predictions below are conditional model predictions, not measured effects.** Each numerical example specifies what must be measured for that prediction to apply.
- I verified the cited closest work, but **the exact novelty of each proposed extension remains unverified**; these are pilot candidates, not established novelty claims. I excluded the graveyard methods and did not assume any revival condition was met.

The citation mismatch is resolved: [TTRL is arXiv:2504.16084](https://arxiv.org/abs/2504.16084). [2603.02203 is Tool Verification for Test-Time Reinforcement Learning](https://arxiv.org/abs/2603.02203), whose tool evidence is outside the proposed reward setting.

**Common pilot protocol**

Every Part A pilot compares against **ONE, ASC-2, PHP, PROV2, and CONF-TAIL**, measured on its exact evaluation panel. Include GATE-SHORT on MathConstruct. Missing confidence or PHP rows must be generated; they cannot be imputed from another experiment.

Every Part B pilot compares **untrained Qwen3-8B, matched gold-reward RLVR, and TTRL-style majority-reward RL**, with the same rollout and optimizer budgets. Evaluate all checkpoints using ONE and the five-policy inference suite above. Share baseline runs only where training data, decoding, and budgets actually match.

Report accuracy, generated tokens, scoring/prefill tokens, GPU time, and \(U=100A-0.5K\), with all incurred stages charged. Training cost remains separate, with amortization stated. Use problem/family splits, never inference seeds as independent training replications. Budget expiry with an incomplete panel means **inconclusive**, not failure.

---

**A1 — Renewal-optimal answering: abandon unfinished attempts and return the first completed answer. Part A.**

**Method.** Solve a finite-budget renewal problem over completion times, choosing restart cutoffs before inference and stopping at the first parsable completed answer, regardless of its correctness.

**Observation and gap.** E-0040/C-0054 finds shorter attempts informative on MathConstruct; E-0047/C-0058 obtains +1.87 accuracy points but pays for a completed second attempt. The unexplored possibility is to exploit the completion-time distribution **before paying for long failures**. This does not revive longer-runtime replay, G-0002.

Closest work is [Learning Restart Strategies](https://ijcai.org/proceedings/2007/127) and [Expanding LLM Reasoning](https://arxiv.org/abs/2610.05584). Classical restart results concern recognizable success; the latter branches existing reasoning. Here, completion is observable but correctness is not.

**Model and prediction.** Let \(T\) be tokens to completion, \(Y\) correctness, \(F(t)=P(T\leq t)\), and \(G(t)=P(Y=1,T\leq t)\). With at most \(m\) independent attempts, each capped at \(t\),

\[
A_m(t)=\frac{G(t)}{F(t)}[1-(1-F(t))^m],\qquad
E[K_m(t)]=E[\min(T,t)]\sum_{j=0}^{m-1}(1-F(t))^j.
\]

No completion counts as incorrect. For \(F=.8,G=.68,m=2\), accuracy is **81.6%**. If capped mean cost is 3k, expected cost is **3.6k**: approximately **+1.4 points and −1.57k** against E-0047’s MathConstruct ONE, conditional on those quantities replicating.

**Pilot.** **(a), zero GPU initially:** replay complete raw MathConstruct 276×12 rows, optimizing the finite-horizon policy on development families and evaluating on held-out families. Censoring at a fixed generated-token budget requires no invented prefix features. Exclude ambiguous token/finish records under C-0080 rather than zero-filling them. Complete missing comparator measurements in **(b), ≤3 GPU-h**. Include fixed-cap sampling and GATE-SHORT as mechanism controls.

**Stop / kill.** Stop after one frozen cross-fit and the comparator panel. Kill if no restart policy improves the measured frontier, or the apparent gain disappears after termination and missing-cost corrections.

---

**A2 — Optimal coupling of reasoning samples while preserving each sample’s marginal law. Part A.**

**Method.** Couple two attempts through an optimal-transport distribution over early reasoning prefixes, minimizing repeated reasoning modes while keeping each attempt marginally distributed like ordinary sampling.

**Observation and gap.** E-0035 establishes substantial stored selection headroom; E-0040 shows that modest selectors cannot generally pay for independent resampling. C-0052 suggests shared reasoning states as a possible source of misleading agreement, but does not establish that mechanism.

Closest work includes [Arithmetic Sampling](https://proceedings.mlr.press/v202/vilnis23a.html) and [Gumbel-Top-\(k\) sequence sampling](https://arxiv.org/abs/1903.06059). Generic diversity is already known. The proposed contribution is **terminal-mode-informed coupling with unchanged marginals**, followed by an explicit prediction about selected-answer accuracy.

**Model and prediction.** For equal marginal accuracy \(p\), correctness correlation \(\rho\), and symmetric selector accuracy \(r\) on discordant pairs,

\[
A_{\mathrm{selected}}
=p+p(1-p)(1-\rho)(2r-1).
\]

Thus

\[
\Delta A=p(1-p)(\rho_{\rm iid}-\rho_{\rm coupled})(2r-1).
\]

At \(p=.5,r=.75\), reducing correlation by .2 predicts **+2.5 accuracy points at unchanged expected generated tokens**. Reduced answer collision alone does not establish reduced correctness correlation.

**Pilot.** **(b), 3 GPU-h:** gpt-oss-20b, 64 Euler problems selected by ID, split development/evaluation before generation. Sample short prefixes and continuations on development problems; estimate answer-distribution similarity between prefix classes. Solve a small transport problem with fixed marginal constraints, then implement paired prefix draws and ordinary continuations. Controls: IID, arithmetic sampling, and shuffled transport costs. Use the same frozen CONF-TAIL selector for the coupling comparison; also measure the common suite.

**Stop / kill.** Stop at the fixed panel or cap. Kill if marginal distributions shift materially, correctness correlation does not fall, or increased diversity fails to improve selected accuracy at matched tokens. A pass@2-only gain is insufficient.

---

**A3 — Cross-prefix likelihood evidence with the answer prior removed. Part A.**

**Method.** Rank candidate answers by their likelihood under independently generated early reasoning prefixes, subtracting their likelihood under the problem alone.

**Observation and gap.** C-0032 records poor answer-token confidence but useful tail confidence in some Euler comparisons; E-0042 locates substantial headroom in apparently normal wrong answers. This motivates measuring **which answer a reasoning prefix supports**, rather than how confident the whole trace sounds.

Closest work is [Self-Certainty](https://arxiv.org/abs/2502.18581) and [DeepConf](https://arxiv.org/abs/2508.15260). Both motivate internal distributional signals; the proposed distinction is a crossed prefix–answer likelihood matrix with an explicit prior correction.

**Model and prediction.** For candidate \(a\) and independently sampled prefix \(h_j\),

\[
S(a)=\sum_j\left[\log P_\theta(a\mid x,h_j)-\log P_\theta(a\mid x)\right].
\]

This is evidence relative to the model’s answer prior, not a correctness certificate. Under a Gaussian evidence model with correct-minus-wrong mean \(d\), variance \(v\), and \(n\) independent prefixes,

\[
r_n=\Phi\!\left(d\sqrt{n/v}\right),\qquad
\Delta A=P(\text{one-right pair})(r_n-r_{\rm baseline}).
\]

If discordance is .20 and selection improves from .60 to .75, predict **+3 points**, with generation unchanged but additional teacher-forced scoring cost.

**Pilot.** **(b), 2–3 GPU-h:** gpt-oss-120b, 64 Euler problems, two attempts each, retaining prefixes at fixed early token positions. Score each answer under the *other* prefix and under the problem-only context. Charge every scoring pass. Controls: raw answer likelihood, own-prefix likelihood, prior correction alone, and the common suite. Prefix positions and score normalization are frozen on a separate development split.

**Stop / kill.** Kill if the crossed score fails to improve within-problem selection, if improvement comes only from prefixes already explicitly containing the answer, or if scoring cost removes the frontier gain.

---

**A4 — Partially identified latent-channel selection with a conservative fallback. Part A.**

**Method.** Infer candidate reliability from a latent-channel model of several trace signals, and change the answer only when every observationally compatible model favors that change.

**Observation and gap.** E-0040 rejects a difficulty-only explanation on MathConstruct, while E-0042 and C-0050 show that status/provenance measurements can be censored or misleading. Existing signals therefore warrant a model of **measurement error and dependence**, rather than another weighted sum.

Closest work is [Spectral Methods Meet EM](https://arxiv.org/abs/1406.3824), which identifies latent labeling models under channel assumptions, and [Certified Self-Consistency](https://arxiv.org/abs/2510.17472), which certifies agreement with a distributional mode. Neither makes mathematical correctness identifiable without additional assumptions.

**Model and prediction.** For candidate correctness \(Y\) and three signal channels,

\[
P(S_1,S_2,S_3)
=\sum_{y=0}^1\pi_y\prod_{v=1}^3P(S_v\mid Y=y).
\]

Relax conditional independence within a prespecified residual-dependence tolerance, producing a feasible parameter set \(\Theta\). Choose

\[
a^*=\arg\max_a\inf_{\theta\in\Theta}P_\theta(Y_a=1\mid S),
\]

with ONE as fallback when ordering is unidentified. Orientation assumptions must be explicit; unlabeled moments cannot resolve label swapping.

If the rule changes answers on 20% of problems and improves conditional selection by .10, predict **+2 points at the same candidate-generation budget**. Wide identified sets predict exactly zero change.

**Pilot.** **(b), ≤3 GPU-h:** 96 MathConstruct problems across families, gpt-oss-20b, collecting full finish state, length, and confidence. Fit on unlabeled development traces; use E-0040 only to declare—not fit—the shortness orientation. Compare against independence-only EM, a development-calibrated logistic selector, and the common suite.

**Stop / kill.** Kill if channel dependence invalidates the model, orientation is unstable across families, or conservative identification almost always returns ONE. Do not relax the dependence tolerance after seeing accuracy.

---

**B1 — Cross-view information reward against a frozen peer. Part B.**

**Method.** Train the policy to produce answers informative about the current problem to a frozen peer, subtracting the peer’s answer preference on unrelated matched problems.

**Observation and gap.** C-0072/C-0081 predict wrong-mode reinforcement under agreement rewards; C-0076 identifies degenerate-answer collisions. A reward should distinguish problem-specific agreement from globally common answers.

Closest work: [TTRL](https://arxiv.org/abs/2504.16084), [EMPO](https://arxiv.org/abs/2504.05812), and information-based [peer prediction](https://arxiv.org/abs/2608.16838). The proposed gap is contrastive, problem-conditioned reward with a frozen peer—not simply heterogeneous majority voting.

**Model and prediction.**

\[
R(x,a)=\log P_{\rm peer}(a\mid Tx)
-\log E_{x'\sim\mathcal B(x)}P_{\rm peer}(a\mid Tx'),
\]

where \(T\) is a mechanical variable renaming and \(\mathcal B(x)\) matches answer format and problem family. No transformed answer is checked.

For frozen reward and exponential tilting,

\[
\left.\frac{dA}{d\eta}\right|_0=\operatorname{Cov}(Y,R).
\]

Under a two-class constant-reward approximation,

\[
p'=\sigma(\operatorname{logit}p+\eta\gamma).
\]

At \(p=.5,\eta=.2,\gamma=.4\), predict **+2 points**, with approximately unchanged inference tokens.

**Pilot.** **(c), 12 GPU-h total cap:** Qwen3-8B LoRA, 128 OptMATH-Train problems, eight rollouts/problem, short fixed training schedule; evaluate on 128 disjoint OR problems with audited labels. Use a frozen base-model peer. Add uncorrected peer agreement and shuffled-problem reward controls to the common training baselines.

**Stop / kill.** Kill if reward rises while validated accuracy does not, or if the reward mainly learns answer-frequency or problem-identity coding. Problem-dependent wrong reasoning is a direct falsifier of the proposed information-to-correctness link.

---

**B2 — RL on shortness information after removing termination shortcuts. Part B.**

**Method.** Optimize residual within-problem shortness while constraining the update to preserve termination-state frequencies.

**Observation and gap.** E-0040/C-0054 supports shortness discrimination, but C-0073 and C-0080 leave termination confounding unresolved. The method question is whether the residual can improve computation without teaching early abandonment.

Closest work is [ShorterBetter](https://proceedings.neurips.cc/paper_files/paper/2025/file/377ca194437916417e3dbe0dc67254f1-Paper-Conference.pdf). Simply rewarding short outputs is already studied; this proposal separates length information from changes in termination behavior.

**Model and prediction.** Let \(S\) be within-problem shortness rank and \(Z\) termination state. Use a frozen estimate

\[
R=S-E[S\mid x,Z],
\]

and solve

\[
\max_q E_q[R]-\beta\,{\rm KL}(q\Vert\pi_0)
\quad\text{subject to}\quad q(Z\mid x)=\pi_0(Z\mid x).
\]

Under the corresponding local tilt,

\[
\Delta A\approx \eta E[\operatorname{Cov}(Y,S\mid x,Z)].
\]

A measured residual covariance of .04 and \(\eta=.5\) predicts **+2 points**. The accompanying token prediction is computed from \(\eta\operatorname{Cov}(L,R)\), rather than assumed negative.

**Pilot.** **(c), 12 GPU-h:** Qwen3-8B, family-disjoint MathConstruct training/evaluation split, fresh on-policy rollouts. First audit the stored 276×12 rows at zero GPU cost. Arms: constrained residual reward, raw shortness, residual reward without the constraint, and common baselines. Train for at most 20 updates with eight samples/problem.

**Stop / kill.** Kill before training if termination-matched covariance is nonpositive. Kill after training if reward increases primarily through malformed/truncated outputs, or residual covariance predicts a gain that the actual update fails to deliver.

---

**B3 — Kernel-preconditioned RL to prevent cross-problem reward interference. Part B.**

**Method.** Precondition label-free policy updates using the empirical problem-gradient kernel, so the predicted reward improvement on one problem is not cancelled by other problems’ gradients.

**Observation and gap.** C-0074 explicitly raises shared-parameter interference; C-0081’s covariance screen describes local distributional reweighting, not a shared neural network update. Positive reward–correctness covariance need not survive parameter sharing.

Closest work: [PCGrad](https://arxiv.org/abs/2001.06782) and [Gradient-Aligned Rewards](https://arxiv.org/abs/2609.03342). The latter uses expert-anchor gradients. This proposal uses no correctness or expert gradient to construct the update.

**Model and prediction.** Let \(g_i=\nabla_\theta E[R_i]\), \(G=[g_1,\ldots,g_n]\), and \(K=G^\top G\). Choose

\[
d=G(K+\lambda I)^{-1}v,\qquad
\Delta E[R]\approx\eta K(K+\lambda I)^{-1}v.
\]

For correctness gradient \(h_i\), used **only in offline diagnosis**,

\[
\Delta A\approx\frac{\eta}{n}\sum_i h_i^\top d.
\]

If interference removes 60% of a predicted local +2-point gain, ordinary RL predicts +0.8 points; recovering half the lost component predicts **+1.4 points**, or **+0.6 over ordinary RL**, at unchanged inference cost.

**Pilot.** **(c), 16 GPU-h:** Qwen3-8B LoRA, 64 training and 128 held-out MathConstruct problems. Use a frozen label-free reward from B2’s qualifying residual or frozen peer agreement. Compute kernel approximations in LoRA parameter space. Compare ordinary GRPO, PCGrad, kernel preconditioning, and common baselines. Match actual update KL, not merely learning rate.

**Stop / kill.** Stop after ten updates and the fixed evaluation. Kill if reward-gradient geometry fails to predict held-out correctness movement, or the measured gain vanishes after equalizing update size. A reward-only improvement does not count.

---

**B4 — Answer-marginal-preserving RL for cheaper reasoning. Part B.**

**Method.** Shorten reasoning conditionally within each answer class while constraining the overall answer distribution to remain that of the frozen model.

**Observation and gap.** E-0047 shows useful accuracy–token movement without a universal accuracy gain. C-0072 warns that changing answer mass through self-reward can amplify wrong modes. This proposal targets efficiency while making the accuracy-preservation condition explicit.

Closest work is **ShorterBetter** above and [EMPO](https://arxiv.org/abs/2504.05812). The proposed distinction is the answer-marginal constraint and its answer-specific normalizer; a global length penalty lacks that protection.

**Model and prediction.** With answer \(a\), reasoning trace \(z\), and length \(L\),

\[
q_\beta(a,z)
=\pi_0(a)\frac{\pi_0(z\mid a)e^{-\beta L(z)}}{Z_a(\beta)}.
\]

Then, exactly within this distributional model,

\[
q_\beta(a)=\pi_0(a),\qquad
A(q_\beta)=A(\pi_0),\qquad
\frac{dE_{q_\beta}[L]}{d\beta}
=-E_{a\sim\pi_0}\operatorname{Var}_{q_\beta}(L\mid a).
\]

If conditional length variance is \(4\text{ ktok}^2\), a local \(\beta=.25/\text{ktok}\) predicts **−1k tokens and zero accuracy change**.

**Pilot.** **(c), 12 GPU-h:** Qwen3-8B on 128 OptMATH-Train problems, eight baseline samples/problem, 20 updates; evaluate on 128 audited, disjoint OR problems. Implement answer-occupancy constraints with dual variables; preserve an explicit unseen-answer bucket rather than dropping rare answers. Arms: constrained RL, global length penalty, answer-normalizer ablation, and common baselines.

**Stop / kill.** Kill if shortening requires material answer-marginal drift, if rare-answer coverage makes the constraint unestimable at this budget, or if observed token savings are explained by truncation. On held-out problems, preservation is an empirical hypothesis—not guaranteed by training-set constraints.

---

**Ranking by expected information per GPU-hour**

This ranks how cheaply a pilot can distinguish mechanisms, not its probability of producing a publishable gain.

| Rank | Pilot | GPU-h cap | Main information gained |
|---:|---|---:|---|
| 1 | **A1: renewal answering** | 0 replay; ≤3 completion | Whether completion-time selection can move left/up without a second completed attempt |
| 2 | **B2: termination-controlled RL** | 0 screen; 12 training | Whether the strongest local trace signal survives its main confound |
| 3 | **A3: crossed likelihood evidence** | 2–3 | Whether silent failures contain useful answer-specific distributional evidence |
| 4 | **B4: answer-preserving compression** | 12 | Whether efficiency can improve without redistributing answer mass |
| 5 | **A2: optimal coupling** | 3 | Whether changing dependence improves selected accuracy rather than only diversity |
| 6 | **A4: partial identification** | ≤3 | Whether unlabeled trace channels identify actionable reliability at all |
| 7 | **B1: contrastive peer reward** | 12 | Whether problem-specific agreement avoids wrong-mode reinforcement |
| 8 | **B3: kernel-preconditioned RL** | 16 | Whether shared-parameter interference explains failure of local reward predictions |
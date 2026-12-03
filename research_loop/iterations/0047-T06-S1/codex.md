I reviewed the scoped claims, previous synthesis, research ledger, and current Part B plan. The next useful diagnostic is a fresh reward screen that separates completion effects from correctness information; only an actual parameter update can test transfer across families. No fresh-model capability, power, or training benefit is established in the supplied evidence. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md]

The current plan selects **Qwen3-4B**, while C-0101 (label-free efficiency training) and C-0103 (training-family gains accompanied by unseen-family accuracy loss) explicitly name Qwen3-8B. Measurements on 4B must therefore be recorded as a separate model scope, not used to falsify the existing 8B claim. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [OBS:knowledge/claims.jsonl]

## Shared design and admission requirements

These are **Part B diagnostic experiments**, not proposals for new methods. Generation uses the standard no-check setting: no candidate judging, self-tests, or external correctness feedback. Offline correctness evaluation remains separate from generation and label-free reward construction. [OBS:PROMPT.md]

Before either experiment, Claude should complete the planned **10-row end-to-end dry run**, retaining checkpoint and tokenizer revisions, prompts, sampling settings, complete outputs, token log probabilities, termination reasons, parser results, failures, and execution provenance. Use fresh sessions and freeze tool access across arms; the minimal proposed scope is tool-free generation, with conclusions explicitly limited to that setting. The dry run validates instrumentation and throughput; it does not establish reward alignment or transfer. [OBS:prev/decision.yaml] [SPEC]

Freeze a family-disjoint manifest containing training, diagnostic evaluation, and untouched confirmation families. Diagnostic families cannot later become an untouched confirmation set. Specification and grader audits must cover accepted, rejected, and unparsed outputs, including disagreements between arms; Claude performs any new labeling. [INFER]

Report accuracy, input and output tokens, and
\[
U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}.
\]
Charge failed attempts and every generation stage. Also report active-parameter tokens and GPU time, keeping training costs separate and stating a deployment volume before amortizing them. The current plan supplies an accuracy noninferiority margin of **1 percentage point** and a target of **15% fewer tokens**; these are design targets, not measured effects. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md]

For every discriminating endpoint, Claude must supply the paired problem-level standard deviation \(s_D\), independent problem count \(n\), and
\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n
\]
before the substantive run. Resampling must keep each problem’s rollouts together; claims about new families additionally require family-level uncertainty. More attempts on the same problems do not supply more independent families. No numerical MDE is available here, so neither proposal is presently certified as powered. [INFER]

## 1. Fresh reward screen: completion composition versus residual correctness alignment

**Rank:** first by expected information gain per GPU-hour, conditional on the dry run and power check. [SPEC]

**Target.** Address C-0101’s reward-feasibility question on the newly selected model. Coordinate with T01, which owns C-0073 (termination explains shortness) and C-0081 (covariance predicts idealized reward reweighting), rather than repeating its historical metadata audit. This screen cannot decide C-0103’s transfer prediction. [OBS:knowledge/INDEX.md] [INFER]

### Measurement and mathematical prediction

For problem \(x\), let \(Y\) be offline specification-valid correctness, \(K\) fully charged thousands of tokens, and \(Z\) the joint termination/submission/failure state. Use a frozen bounded shortness score \(R\), increasing as generated length decreases, with its normalization fixed before evaluation. [SPEC]

Measure the decomposition
\[
C=\mathbb E_x\operatorname{Cov}(Y,R\mid x)=W+B,
\]
where
\[
W=\mathbb E_{x,Z}\operatorname{Cov}(Y,R\mid x,Z)
\]
and \(B\) is the covariance between state-conditional means. This separates within-state association from association explained by different completion states; it does not identify causal mediation. [INFER]

Under the diagnostic trajectory reweighting
\[
\pi_\eta(\tau\mid x)\propto\pi_0(\tau\mid x)e^{\eta R(\tau)},
\]
the quantitative predictions are
\[
A'(0)=C,\qquad K'(0)=\operatorname{Cov}(K,R),\qquad
U'(0)=100C-0.5K'(0).
\]
These identities concern reweighting trajectories, not low-rank adaptation or an actual reinforcement-learning optimizer. [INFER]

| Competing explanation | Distinguishing prediction |
|---|---|
| Completion composition explains the association. | Raw alignment can be positive, but \(W=0\); changes in termination-state proportions explain the covariance. [INFER] |
| Shortness carries correctness information beyond completion. | \(W>0\), with a confidence interval resolving the prespecified meaningful positive effect. [INFER] |
| Shortness permits accuracy-neutral compression. | \(W\) lies inside a prespecified equivalence band while the token derivative is negative; merely failing to reject \(W=0\) is insufficient. [INFER] |
| Shortness rewards harmful abbreviation. | \(W<0\) with resolved uncertainty, despite a negative token derivative. [INFER] |

### Smallest setup

Use the plan’s **64 problems × 8 fresh rollouts** as a candidate maximum initial screen, not an assertion of adequate power. Freeze problem selection without consulting model success. If termination strata are too sparse to estimate \(W\), report that endpoint as unidentifiable at this design rather than pooling incompatible states. [OBS:~/SJ/POSTECH/nlp/host/rloop/review/PARTB_PLAN.md] [INFER]

The measured baseline is the frozen target model. Report its actual accuracy–tokens point; reweighted estimates must be labeled hypothetical distributions, never deployed-policy performance. Include finish-before-cap-only reward and within-problem shuffled rewards as diagnostic controls. Shuffling gives zero alignment **in expectation over permutations**, not necessarily in one realized permutation. [INFER]

**Known-answer sanity check.** Claude constructs synthetic trajectories where correctness depends only on termination state. The implementation must recover zero within-state covariance and the analytically specified between-state covariance. A second fixture plants positive within-state association; reward permutation must remove it in expectation. [SPEC]

**Estimated cost.** Provisionally **2–4 GPU-hours**, including fresh generation but excluding any later training; throughput remains unmeasured. Use a hard **4 GPU-hour** ceiling and admit the sample only if the dry run predicts completion within it. This is a planning estimate, not a runtime observation. [SPEC]

**Power gate.** The historical small implied accuracy effect cannot certify fresh Qwen3-4B power. If the computed MDE exceeds the scientifically meaningful residual effect, redesign before running; a cap trend or termination count is not a substitute for powering \(W\). [OBS:prev/decision.yaml] [INFER]

**Consequences and next stage.**

- Resolved positive \(W\) justifies designing the actual-update diagnostic, but establishes neither trainability nor transfer. [INFER]
- Resolved equivalence near zero with favorable token reweighting retains neutral compression while weakening a correctness-alignment explanation. [INFER]
- Resolved negative \(W\) removes the justification for proceeding with that shortness reward on the screened population. [INFER]
- Sparse strata or broad intervals leave the mechanisms unresolved; instrumentation failure makes the experiment infeasible as run. [INFER]

Pilot results remain observations without promoting claims. The next stage is S2 to interpret the new evidence and update the scoped gap; a powered update comparison follows only if justified. [OBS:PROMPT.md] [INFER]

## 2. Matched small updates: successful optimization versus harmful family transfer

**Rank:** second, because it directly addresses transfer but requires training and substantially more evaluation. [SPEC]

**Target.** Test the mechanism in C-0103, while retaining its explicit model scope. A 4B experiment can test a separately scoped counterpart; an 8B reference experiment would be needed to address the existing claim literally. [OBS:knowledge/claims.jsonl] [INFER]

### Measurement and mathematical prediction

For a frozen realized update direction \(u\),
\[
\theta_\eta=\theta_0+\eta u,
\]
measure accuracy and token changes on independent evaluation problems from training families and diagnostic unseen families. Define
\[
G_q=\nabla A_q^\top u,\qquad H_q=\nabla K_q^\top u.
\]
Then
\[
\Delta A_q=\eta G_q+O(\eta^2),\qquad
\Delta K_q=\eta H_q+O(\eta^2).
\]
The derivative concerns the actual parameter direction, not the reward-screen covariance. [INFER]

| Competing explanation | Prediction under the same update |
|---|---|
| Family-specific negative transfer | \(G_{\rm train}>0>G_{\rm unseen}\), with both token derivatives negative. [OBS:knowledge/claims.jsonl] |
| Transferable correctness improvement | Both accuracy derivatives are positive and both token derivatives negative. [INFER] |
| Accuracy-neutral compression | Both accuracy changes meet the fixed noninferiority criterion while token costs fall; equivalence requires its own powered test. [INFER] |
| Optimization fails before transfer matters | Training-family improvement is absent or harmful; this does not establish a family-transfer mechanism. [INFER] |

### Smallest setup

Reuse the completed reward screen’s frozen training manifest. Compare the existing termination-controlled shortness objective with finish-before-cap-only, shuffled-reward, and gold-correctness update controls, plus the unchanged checkpoint. These are diagnostic controls drawn from the previous synthesis, not new solution proposals. [OBS:prev/synthesis.md]

Use independent optimizer seeds and fresh evaluation sessions. Evaluate a full and half interpolation along each realized update direction to assess the linear approximation; predeclare the permitted remainder. Match or report achieved Kullback–Leibler divergence from the initial policy so that very different update magnitudes cannot masquerade as reward differences. [INFER]

A positive result here would still require the planned length-reward and majority-reward baseline comparisons before any method claim. [OBS:prev/synthesis.md]

**Known-answer sanity check.** Zero-update checkpoints must reproduce the baseline distribution under the same evaluation procedure. A synthetic parameterized policy with analytically opposite training-family and unseen-family derivatives must yield the correct signs and units. [SPEC]

**Estimated cost.** Provisionally **8–16 GPU-hours total**, including controls and evaluation, with a hard **16 GPU-hour** ceiling. Feasibility is unknown until the dry run establishes training and evaluation throughput; do not silently convert this into 16 GPU-hours per arm. [SPEC]

**Power gate.** Power the unseen-family accuracy contrast, training-versus-unseen contrast, token reduction, and 1-percentage-point noninferiority test separately. A positive transfer gap alone is insufficient: both populations might improve. Conversely, an insignificant accuracy decrease does not establish stability. [INFER]

**Consequences and next stage.** Resolved sign reversal supports the scoped negative-transfer mechanism; resolved gains in both populations contradict its negative-transfer prediction. Failed optimization leaves transfer untested, and broad intervals are imprecise rather than falsifying. Pilots do not change claim status; favorable trade-offs proceed through S2 interpretation and then a full confirmation design against measured baselines. [INFER]

## Why the top proposal beats the others

The reward screen can determine whether shortness contains any usable correctness information beyond completion before paying for several training arms. It also produces the fresh traces needed for grading, accounting, and power decisions. The update experiment is more decisive about transfer, but its interpretation depends on those instruments and on demonstrating successful optimization first. Neither diagnostic revives a graveyard proposal or establishes a method benefit by itself. [INFER]
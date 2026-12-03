The candidates identify several ways label-free reinforcement learning could reduce MathConstruct token use, but none is established for fresh Qwen3-8B training on unseen families. Their strongest common recommendation is a fully logged reward screen followed by small matched updates; the reviews disagree about whether the proposed screen can distinguish mechanisms at its estimated cost. The synthesis retains both accuracy-improving alignment and accuracy-neutral compression, while separating reward quality, optimization, generalization, and measurement error. [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md]

## 1. Convergent

### Scope and evidence

**C-0101 (fresh-model, family-held-out efficiency learning)** asks whether Qwen3-8B with low-rank adaptation (LoRA) can reduce tokens while maintaining MathConstruct accuracy on families excluded from training. This synthesis concerns thread T06 and the standard no-check setting: no candidate judging at answer time; correctness is available only for offline evaluation and explicitly correctness-supervised training baselines. The supplied claim remains open without supporting experiments. [OBS:knowledge/claims.jsonl]

The relevant evidence has three different strengths:

- **C-0054 (historical shorter-attempt discrimination)** is recorded as supported by **E-0040 (stored-trace comparison)**. On 276 MathConstruct problems with 12 stored inference seeds, the problem-weighted, tie-adjusted probability that the shorter member of a correctness-discordant pair was correct was 0.661, compared with chance 0.5, with simultaneous interval [0.545, 0.770]. This supports an association under recorded labels, not fresh-model training transfer. [OBS:knowledge/INDEX.md] [OBS:RESEARCH.md]
- **P01 (historical reward-screen pilot)** reports raw correctness–shortness-rank covariance 0.0103 [0.0047, 0.0162] and termination-adjusted covariance 0.0054 [0.0007, 0.0101]. Its source report was located and read this session. These are unaudited pilot quantities on historical gpt-oss-120b data, not Qwen3-8B results; the report does not define the rank normalization sufficiently to transport numerical thresholds directly. [OBS:~/SJ/POSTECH/nlp/host/rloop/pilots/P01/README.md]
- **E-0050 (stored MathConstruct matching-metadata inventory)** reports no strict eligible pairs among 276 instances × 12 inference seeds, attributing this to absent session records. However, its available audit rejects that conclusion: the implementation supplies an empty session mapping, does not establish provenance for resumed files, and substitutes derived truncation for required explicit metadata. Missing-lineage feasibility therefore remains unresolved rather than established. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0050/exec_stdout.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0050/audit_codex.md]

The last distinction matters to T01, the existing label-free-training thread: fresh logging remains valuable, but E-0050 cannot yet be cited as an audited proof that historical matching is impossible. [INFER]

### Shared mathematical model

For problem \(i\), let \(Y\) be specification-valid correctness, \(K\) fully charged thousands of tokens, \(Z\) the termination/submission/failure state, and \(R\) a frozen reward. Under idealized exponential reweighting,

\[
\pi_{i,\eta}(\tau)
=\frac{\pi_{i,0}(\tau)e^{\eta R(\tau)}}{\mathbb E_i[e^{\eta R}]},
\]

the initial changes satisfy

\[
A_i'=\operatorname{Cov}_i(Y,R),\qquad
K_i'=\operatorname{Cov}_i(K,R),\qquad
U_i'=100A_i'-0.5K_i'.
\]

These are local distributional identities. They are not guarantees for Group Relative Policy Optimization (GRPO) or shared LoRA parameters; rewards derived from sampled groups require a frozen reference group or an explicitly defined expected reward. [INFER]

For an actual update direction \(u_R\), the corresponding accuracy prediction on population \(q\) is

\[
\Delta A_q=\eta\nabla_\theta A_q^\top u_R+O(\eta^2).
\]

The inner product is the predicted initial accuracy change along the actual update. A positive rollout covariance can coexist with an unfavorable parameter update. [INFER]

### Common mechanisms, without duplicating existing claims

**Termination composition — A and B.**  
Both candidates retain **C-0073 (termination explains shortness)** as a relevant mechanism. The decomposition is

\[
\mathbb E_i\operatorname{Cov}_i(Y,R)=W_R+B_R,
\]

\[
W_R=\mathbb E_i\mathbb E_{Z\mid i}\operatorname{Cov}(Y,R\mid i,Z),
\quad
B_R=\mathbb E_i\operatorname{Cov}_{Z\mid i}
\big(\mathbb E[Y\mid i,Z],\mathbb E[R\mid i,Z]\big).
\]

The pure composition explanation predicts \(W_R=0\). If only termination proportions change, then

\[
\Delta A_i=\sum_z(w^1_{i,z}-w^0_{i,z})a^0_{i,z},
\]

where \(w^t_{i,z}\) is the state probability and \(a^0_{i,z}\) baseline state-specific accuracy. A resolved residual association or an update outside the composition prediction contradicts the pure explanation. Conditioning remains descriptive because termination is affected by generation. Prior plausibility is medium; P01 motivates the question but does not establish its answer for Qwen. If true, the relevant solution space concerns completion reliability rather than improved reasoning within comparable completions. [INFER] [SPEC]

**Evaluation and accounting artifacts — A and B.**  
Both retain **C-0075 (reward evaluation and accounting artifacts)**. With recorded correctness \(\widetilde Y=Y+e\) and recorded cost \(\widetilde K=K-m\),

\[
\Delta\widetilde U-\Delta U
=100\Delta\mathbb E[e]+0.5\Delta\mathbb E[m].
\]

The complete-artifact explanation predicts that grading and accounting corrections remove the apparent advantage. An advantage surviving validated grading, fixed denominators, complete costs, and sufficiently small differential error contradicts it. The prior is medium given the project’s evaluation-defect history, without implying a defect in the unrun Qwen comparison. If true, the instrument must be repaired; the artifact itself supplies no method claim. [INFER] [OBS:CHARTER.md]

### Comparison contract

The untrained model, gold-answer reinforcement learning with verifiable rewards, correctness-dependent length training, and majority-derived reward training must be measured on the same declared evaluation population. *ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning* defines its target using the shortest correct response; *L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning* optimizes accuracy and length compliance. Neither is label-free merely because it controls length. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697] [ShorterBetter](https://arxiv.org/abs/2504.21370), [L1](https://arxiv.org/abs/2503.04697)

*TTRL: Test-Time Reinforcement Learning* supplies a majority-derived reward baseline. Training its reward only on training families is a **TTRL-style adaptation**, with the protocol difference stated explicitly. [FACT:arXiv:2504.16084] [TTRL](https://arxiv.org/abs/2504.16084)

Report accuracy, fully charged tokens, and \(U=100\,\mathrm{acc}-0.5\,\mathrm{ktok}\), with accuracy–cost comparisons primary. Report training and reward-generation costs separately, specify any amortization population, and include active-parameter × token cost when comparing model sizes. Stable accuracy requires a prespecified noninferiority margin; a nonsignificant decrease is insufficient. [OBS:process/directives.md] [INFER]

## 2. Divergent

The following contributions survive review with the stated limitations. Existing T01 hypotheses retain their ownership and status.

### A: Correctness-aligned transfer

**C-0071 (correctness-aligned reward transfer)** predicts positive termination-controlled covariance and favorable actual update derivatives on unseen families:

\[
W_R>0,\qquad G_{\rm new}=\nabla A_{\rm new}^{\top}u_R>0,
\qquad H_{\rm new}=\nabla K_{\rm new}^{\top}u_R<0.
\]

A resolved nonpositive residual contradicts the alignment component; harmful held-out updates contradict transfer. Neither rejects accuracy-neutral compression. The prior is medium because historical association exists but neither transfer step has been demonstrated. If true, correctness-aligned label-free efficiency learning becomes motivated. [INFER] [SPEC]

### A: Wrong-mode reinforcement

**C-0072 (agreement reinforces an invalid answer mode)** is distinct from merely sharpening an answer distribution. Let \(q_m\) be the probability of a frozen invalid modal answer and \(A\) total valid-answer probability. For \(R(a)=\mathbf1[a=m]\),

\[
A'=-q_mA,\qquad q_m'=q_m(1-q_m).
\]

The joint prediction is increasing wrong-mode probability and decreasing validity on the affected stratum. Valid modal classes, or resolved small-update behavior inconsistent with those signs, contradict this local explanation. The prior is medium; prevalence on fresh construction outputs is unknown. Answer normalization must distinguish valid alternative constructions and malformed collisions. [INFER] [SPEC]

*Can Large Reasoning Models Self-Train?* reports eventual collapse under prolonged self-reward training, whereas TTRL reports successful majority-derived training. These support conditional risks and opportunities, not universal failure or a fixed training ceiling. [FACT:arXiv:2505.21444] [FACT:arXiv:2504.16084] [Self-training study](https://arxiv.org/abs/2505.21444), [TTRL](https://arxiv.org/abs/2504.16084)

### A: Shared-parameter interference remains parked

**C-0074 (cross-problem gradient interference)** decomposes the training accuracy derivative as

\[
G_{\rm train}
=\sum_{i,j}w_iw_j\nabla A_i^\top M g_{R,j}
=D+O,
\]

where \(M\) is the optimizer’s gradient transformation, \(D\) contains same-problem terms, and \(O\) cross-problem terms. The proposed harmful-interference signature is \(D>0\) and \(O<-D\). Nonnegative cross-problem contribution or a resolved incompatible update contradicts that local explanation. [INFER]

This mechanism has low prior priority because identifying the decomposition is expensive, and a positive covariance screen does not establish \(D>0\). It remains parked; no evidence here warrants changing its status or launching a gradient-decomposition experiment. Its retained value is the warning that reward alignment does not establish trainability. [OBS:knowledge/INDEX.md] [INFER]

### A: Family-specific learning

**C-0103 (efficiency learning fails on unseen families)** is the distinctive hypothesis required by the family-disjoint objective:

\[
G_{\rm train}>0>G_{\rm new},\qquad
H_{\rm train}<0,\quad H_{\rm new}<0.
\]

It predicts improving training accuracy but declining unseen-family accuracy while both become shorter:

\[
\Delta A_{\rm train}-\Delta A_{\rm new}
=\eta(G_{\rm train}-G_{\rm new})+O(\eta^2)>0.
\]

Resolved positive held-out accuracy transfer with reduced tokens contradicts this negative-transfer version. Its prior is medium, based on plausible family-specific procedures rather than observed failure. If true, transferable efficiency becomes the central problem. Diagnostic held-out families must remain separate from final confirmation families. [INFER] [SPEC]

### B: Accuracy-neutral compression

**C-0104 (answer-tail redundancy permits neutral compression)** preserves the possibility missing from a strictly accuracy-improving hypothesis. Write \(K=A+V\), where \(A\) is the token position of the eventual answer’s first appearance and \(V\) the remaining tail. B assumes

\[
V\perp Y\mid(i,A).
\]

The corresponding observational implication is zero conditional covariance given both problem and answer position, not necessarily zero covariance given problem alone. The training claim additionally requires negligible accuracy change and token savings attributable to the tail; conditional independence does not prove that deleting the tail preserves the generated answer. [INFER]

A meaningful test therefore needs a fixed answer-normalization procedure, an accuracy-equivalence margin, and an intervention or matched-update comparison. The answer’s first occurrence is a hindsight diagnostic, not an available online stopping rule. Prior plausibility is medium. If true, answer-preserving compression is the relevant solution space. [INFER] [SPEC]

ShorterBetter reports reduced repetition and excessive self-verification after correctness-informed training. *Concise Reasoning via Reinforcement Learning* attributes verbosity partly to optimization. These motivate the mechanism but do not establish label-free tail removal on MathConstruct. [FACT:arXiv:2504.21370] [FACT:arXiv:2504.05185] [ShorterBetter](https://arxiv.org/abs/2504.21370), [Concise Reasoning](https://arxiv.org/abs/2504.05185)

### B: Difficulty-dependent harm

**C-0086 (difficulty changes the shorter-is-right relationship)** remains an existing open question. B proposes

\[
\operatorname{logit}P(Y=1\mid S,i)
=\alpha_i+\gamma(p_i)S,\qquad
\gamma(p)=\gamma_0+\gamma_1\operatorname{logit}(p),\quad\gamma_1>0,
\]

with negative shortness effects at low success probability \(p\). This predicts difficulty-dependent sign changes, not a globally increasing raw covariance: covariance also depends on outcome variance and the distribution of shortness \(S\). [INFER]

Estimate difficulty independently of the responses used to estimate its association, and examine the within-discordant-pair rate or an appropriately normalized association. A resolved nonnegative association on the prespecified hard stratum contradicts the negative-sign version. The prior is medium. If true, pooled stable accuracy can conceal lost hard-problem coverage. [INFER] [SPEC]

*Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?* reports reduced large-sample coverage in its studied settings, motivating a coverage diagnostic. It does not establish the proposed Qwen3-8B difficulty reversal. Here pass@8 means the probability of at least one valid answer among eight attempts. [FACT:arXiv:2504.13837] [Coverage study](https://arxiv.org/abs/2504.13837)

### B: Answer-mode mediation

**C-0106 (shortness association is mediated by answer mode)** predicts positive association between shortness and modal membership \(M\), with negligible residual correctness association within \(M\):

\[
\operatorname{Cov}(S,M)>0,\qquad
\mathbb E_M[\operatorname{Cov}(Y,S\mid i,M)]\approx0.
\]

A resolved positive residual contradicts complete mediation. This mechanism differs from wrong-mode reinforcement: the modal answer may be valid or invalid. Its prior is low to medium because valid constructions may be highly diverse, leaving insufficient repeated answer classes. [INFER] [SPEC]

A majority-reward arm’s token change and answer-entropy change are useful follow-up measurements, but mediation alone does not derive B’s proposed token-reduction fraction or entropy-correlation threshold. If true, the contribution of shortness must be distinguished from ordinary answer-distribution concentration; it does not automatically make the methods equivalent. [INFER]

### B: Reward-independent optimizer effects

**C-0105 (optimizer dynamics mimic shortness benefits)** retains a within-group shuffled-reward control. Random permutation makes reward–correctness and reward–length covariance zero **in expectation over permutations**, not in every realized sample. Under the idealized tilt, the expected initial change is therefore zero; a replicated departure under the actual optimizer is a diagnostic of behavior outside that model. [INFER]

The control must account for sampling noise, regularization, clipping, and optimizer dynamics before attributing movement to bias. Comparisons matched in Kullback–Leibler divergence—the distributional change from the starting policy—and rollout budget remain candidates for the later design. Prior concern is medium, with transfer to Qwen3-8B explicitly speculative. If true, a shortness-specific explanation must outperform reward-independent controls. [INFER] [SPEC]

*Understanding R1-Zero-Like Training: A Critical Perspective* reports GRPO length bias and introduces Dr. GRPO. *Spurious Rewards: Rethinking Training Signals in RLVR* reports clipping-related gains with uninformative rewards, particularly for Qwen2.5-Math. Neither establishes the magnitude of Qwen3-8B token changes. [FACT:arXiv:2503.20783] [FACT:arXiv:2506.10947] [GRPO study](https://arxiv.org/abs/2503.20783), [Spurious Rewards](https://arxiv.org/abs/2506.10947)

### B: Capability floor

**C-0077 (difficulty limits correctness-directed signal)** supplies a cheap prerequisite check. If success probabilities concentrate near zero, the factor \(\mathbb E[p_i(1-p_i)]\) is small, mixed-correctness groups are rare, and apparent accuracy stability may reflect having little capability to lose. [INFER]

B proposes screening accuracy, all-wrong groups, and this variance factor. Its numerical cutoffs are provisional rather than model-derived gates. Fresh evidence of substantial success and mixed groups would contradict the severe-floor version, but neither zero successes in eight samples nor an imprecise gold-reward update establishes an intrinsic capability floor. Prior plausibility is medium because fresh Qwen performance is unknown. If true, model/population feasibility must be revisited before claiming useful efficiency. [INFER] [SPEC]

## 3. Conflicts

| Conflict | Positions retained | Cheapest resolving action and cost |
|---|---|---|
| Can the historical pilot certify screen power? | R1 treats the pilot-based minimum detectable effect of approximately 0.008 as fatal to detecting the reported residual 0.0054. R2 rejects transport of that uncertainty to fresh Qwen rollouts and family clustering. | Read the pilot’s endpoint definition, rank scale, bootstrap design, and sampling provenance; then Claude computes endpoint-specific planning uncertainty for the fresh design. Source review costs 0 GPU-hours; fresh calibration cost is unknown. The historical concern survives, but the proposed Qwen MDE of approximately 0.010 remains an unverified extrapolation. |
| Do cap trends and tail statistics rescue discrimination? | R1 accepts them as a redesign; R2 notes that their power is uncomputed and the original tail falsifier is invalid. | Specify the corrected estimands and compute their paired uncertainty before treating them as gates. CPU analysis costs 0 GPU-hours once suitable records exist; generation cost remains unmeasured. |
| Is historical session-lineage absence established? | B and R1 describe E-0050 as establishing absence; R2 says the artifacts were unavailable in its bundle. | The report and audit were located here at 0 GPU-hours. The report exists, but the audit explicitly leaves lineage recovery unresolved. Closing the underlying question requires retained source-search and row-provenance evidence, not another assertion. |
| Is shared-parameter interference an active priority? | A retains the mechanism; R1 identifies duplication of a parked T01 hypothesis; R2 emphasizes its expensive identification burden. | Check existing ownership and status at 0 GPU-hours. Preserve the caution without reopening the claim; optimizer-aware gradient evidence would be required to elevate it. |
| Which candidate is the stronger foundation? | R1 prefers B’s concrete screens and controls; R2 prefers A’s separation of distributional alignment, optimization, and generalization. | No vote resolves scientific adequacy. Preserve both contributions and use the endpoint definitions, source checks, and power calculations above. No additional GPU cost arises from merging them. |

These disagreements are recorded rather than resolved by preference or consensus. The source retrieval resolves document availability, not the disputed empirical or power conclusions. [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

## 4. Dropped

| Removed item | Review reason and retained replacement |
|---|---|
| Nonzero \(\operatorname{Cov}(Y,V\mid i)\) as a falsifier of \(V\perp Y\mid(i,A)\). | **Fatal mathematical flaw, R2.** Conditional independence can coexist with marginal covariance through answer position. Retain the correctly conditioned diagnostic and a separate intervention requirement. |
| “Remove the tail for free,” or stop online at the eventual answer’s first occurrence. | **Unsupported causal inference and stage scope, R2.** Retain accuracy-neutral compression as a hypothesis; the first occurrence uses hindsight. |
| A powered claim that one eight-sample, 32k-cap screen discriminates six mechanisms. | **Disputed fatal power flaw.** R1 accepts the redesign; R2 rejects unsupported replacement-endpoint power. Retain the panel as a candidate design, not an executable or decisive experiment. |
| Hard-problem reversal attributed as a published fact to the shorter-chain paper. | **Misattribution, both reviews.** The literature matrix calls it unverified. Retain the reversal as speculation; no fabrication of a paper is alleged. |
| Zero-containing intervals as proof of zero covariance or stable accuracy. | **Statistical flaw, R2.** Require equivalence or noninferiority margins and adequate precision. |
| Exact zero realized covariance under shuffled rewards, with every observed change called optimizer bias. | **Mathematical overstatement, R2.** Retain expectation-level null predictions and replicated controls. |
| Unconditional exactness of retrospective cap simulation. | **Missing conditions, both reviews.** Prefix cutting is valid only when prompts, decoding, tools, finalization, and parsing do not otherwise depend on the cap. |
| Arbitrary numerical gates presented as derived predictions. | **Unsupported thresholds, both reviews.** This includes termination shares, cap ratios, tail fractions, shuffled-control fractions, entropy correlations, capability cutoffs, and singleton cutoffs. Preserve their proposed measurements, but justify thresholds before preregistration. |
| Auditing only parsed rejected answers. | **Incomplete evaluation audit, R2.** Include false acceptances, unparsed outputs, and relevant disagreement strata. |
| Automatic equivalence of every length penalty, or of shortness training and TTRL. | **Unsupported implication, R2.** Shared mediation does not establish identical optimization or outcomes. |
| Immediate difficulty-gated rewards, answer-marginal constraints, early exit, or model switching. | **S3 scope violation.** Retain the mechanisms and resulting solution spaces, without designing methods. |
| New copies of T01 claims or reactivation of parked interference. | **Thread duplication, R1.** Reuse existing claims and preserve their statuses. |

No graveyard entry is revived, and none of these review exclusions is a new experimental refutation. [OBS:knowledge/graveyard.jsonl] [INFER]

## 5. Ranked shortlist

1. **Termination composition versus residual alignment and neutral compression.** These mechanisms most directly distinguish useful shortening from improved completion and preserve the objective of stable, rather than necessarily higher, accuracy. [INFER]
2. **Family-specific learning.** A successful training-family screen cannot answer C-0101 without evaluation on unseen families. [INFER]
3. **Reward-independent optimizer effects.** Shuffled-reward and loss-aggregation controls address a documented alternative to reward-specific explanations. [INFER]
4. **Capability floor and difficulty-dependent harm.** These distinguish meaningful efficiency from near-zero accuracy and from losses hidden by aggregation. [INFER]
5. **Answer-mode mediation and wrong-mode reinforcement.** These determine whether shortness supplies information beyond agreement and whether concentration harms validity. [INFER]
6. **Evaluation and accounting artifacts.** Ranked as an explanatory alternative, but operationally audited before attributing any gain. [INFER]

Shared-parameter interference remains a parked contingency rather than an active shortlist item. [OBS:knowledge/INDEX.md]

### Discrimination table

“Not identified” means the measurement cannot distinguish that mechanism by itself; mechanisms may coexist. Predictions below are conditional mathematical or speculative predictions, not findings. [INFER]

| Mechanism | Fresh, audited rollout panel | Actual matched updates | Family/difficulty evaluation |
|---|---|---|---|
| Transferable alignment | Positive residual correctness covariance. | Accuracy derivative positive; token derivative negative. | Favorable derivatives transfer to unseen families. |
| Termination composition | Between-state term explains the signal. | Accuracy follows the termination-mixture equation. | Benefits track termination changes. |
| Neutral compression | Substantial tails with negligible conditional correctness association. | Tokens fall without accuracy loss; tail attribution requires testing. | Compression survives held-out evaluation. |
| Family-specific learning | Not identified. | Training accuracy improves. | Unseen-family accuracy declines while tokens fall. |
| Optimizer effects | Not identified. | Replicated shuffled rewards or aggregation changes reproduce relevant movement. | Transfer is separately measured. |
| Capability floor | Low success and few mixed-correctness groups. | Correctness-directed effects may be weak or imprecise. | Useful baseline capability must be established. |
| Difficulty-dependent harm | Independently estimated difficulty predicts association sign. | Hard-stratum accuracy or coverage falls. | Pooled stability conceals heterogeneity. |
| Mode mediation / wrong mode | Shortness tracks mode; residual association vanishes, or invalid modes attract reward. | Concentration rises; frozen invalid modes predict declining validity. | Effects depend on valid-answer diversity and mode prevalence. |
| Evaluation/accounting artifact | Grader disagreement, parsing effects, or omitted costs appear. | Corrected gains shrink or disappear. | Apparent transfer may disappear after reconciliation. |

### Highest expected discrimination per GPU-hour

The common first choice remains **one fresh, fully logged Qwen3-8B rollout panel**, reused for capability, termination, reward association, answer-mode, and grading diagnostics. It can screen possibilities economically, but it cannot establish optimizer behavior, family transfer, or causal tail removability without updates. [INFER]

B’s candidate configuration is eight samples per problem with a 32k-token cap, an estimated **2–4 GPU-hours**, and a ten-row throughput dry run. Those are proposed settings and an unmeasured cost estimate, not a committed design or a power guarantee. [OBS:candidates/B.md]

Before a discriminating run, Claude must compute endpoint-specific uncertainty using the paired problem-clustered framework,

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

and compare it with the declared model-derived effect. Family generalization and independent training-run variation need additional treatment; repeated generations or continued sessions are not independent training replications. Cap contrasts, equivalence endpoints, and conditional associations each need their own precision analysis. An underpowered endpoint must be redesigned rather than relabeled decisive. [INFER]

Retain full text, token accounting, sampled-token log probabilities where available, exact finish reasons, explicit truncation, submission and parse status, failures, execution provenance, and session initialization. Claude performs generation, extraction, labeling, and computation; Codex reviews records. Distinguish **infeasible**, **falsified**, and **imprecise** outcomes. No experiment is executed or queued by this S3 synthesis. [OBS:PROMPT.md] [INFER]

## 6. Knowledge updates

Existing cross-thread hypotheses retain their statuses. The additions below capture distinct surviving hypotheses; their operational margins remain a prerequisite for an executable design.

```claims-jsonl
{"op":"update","id":"C-0101","status":"open","notes":"The S3 synthesis separates reward alignment, termination composition, accuracy-neutral compression, optimizer effects, and unseen-family transfer. Historical pilot covariance does not certify fresh Qwen3-8B power. No new training result or method support is established; a fresh screen requires endpoint-specific precision and grading/accounting checks before matched updates."}
{"op":"add","id":"C-0103","kind":"hypothesis","title":"Efficiency learning fails on unseen families","statement":"For fresh Qwen3-8B LoRA training on MathConstruct with family-disjoint evaluation, a shortness-reward update can improve training-family accuracy while reducing unseen-family accuracy even though token use falls in both populations.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["For the actual update direction u_R, the initial accuracy derivatives satisfy G_train > 0 > G_new and token derivatives satisfy H_train < 0 and H_new < 0, giving a positive first-order training-minus-unseen-family accuracy contrast."],"falsified_by":"Resolved positive unseen-family accuracy change together with reduced token use contradicts the negative-transfer version; approximation tolerances and detectable effect sizes must be fixed before testing.","source":"A"}
{"op":"add","id":"C-0104","kind":"hypothesis","title":"Answer-tail redundancy permits neutral compression","statement":"On completed fresh Qwen3-8B MathConstruct responses, redundant text after the eventual answer first appears may permit token reduction without meaningful accuracy loss, although conditional observational independence alone does not establish safe removal.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["Writing total tokens as answer-first-appearance position plus remaining tail, the conditional-independence model predicts zero correctness-tail covariance conditional on problem and answer position; the compression claim additionally predicts reduced tokens with accuracy change inside a prespecified equivalence margin."],"falsified_by":"A resolved conditional association contradicts the conditional-independence component, or a matched compression update causing accuracy loss beyond a prespecified margin contradicts the neutral-compression component; the margin must be fixed before testing.","source":"B"}
{"op":"add","id":"C-0105","kind":"hypothesis","title":"Optimizer dynamics mimic shortness benefits","statement":"In fresh Qwen3-8B MathConstruct reinforcement learning, reward-independent optimizer dynamics may explain part of an apparent shortness-reward benefit, so reward-specific attribution requires replicated within-group shuffled-reward controls.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["Within-group random permutation gives zero expected reward-correctness and reward-length covariance over permutations under the frozen tilt model; reproducible actual-update departures motivate testing optimizer, regularization, and sampling explanations."],"falsified_by":"A replicated comparison that bounds the shuffled-control contribution below a prespecified meaningful fraction of the shortness effect contradicts the substantial reward-independent explanation; the fraction and uncertainty procedure must be justified before testing.","source":"B"}
{"op":"add","id":"C-0106","kind":"hypothesis","title":"Answer mode mediates shortness association","statement":"On fresh Qwen3-8B MathConstruct rollouts with fixed answer normalization and identifiable repeated answer classes, shortness may associate with correctness through membership in the modal answer class rather than through additional correctness information.","status":"hypothesized","evidence":[],"parents":["C-0101"],"predictions":["Shortness and modal membership have positive covariance, while correctness-shortness covariance conditional on problem and modal membership is within a prespecified equivalence region around zero."],"falsified_by":"A resolved positive residual correctness-shortness covariance outside the prespecified equivalence region contradicts complete mode mediation; insufficient repeated answer classes make the comparison infeasible or imprecise rather than false.","source":"B"}
```

```refs-jsonl
{"id":"arXiv:2504.21370","title":"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning"}
{"id":"arXiv:2503.04697","title":"L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning"}
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.21444","title":"Can Large Reasoning Models Self-Train?"}
{"id":"arXiv:2503.20783","title":"Understanding R1-Zero-Like Training: A Critical Perspective"}
{"id":"arXiv:2506.10947","title":"Spurious Rewards: Rethinking Training Signals in RLVR"}
{"id":"arXiv:2504.05185","title":"Concise Reasoning via Reinforcement Learning"}
{"id":"arXiv:2504.13837","title":"Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?"}
```

```matrix-csv
arXiv:2504.21370,"ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning","Reasoning-length training","Correctness information identifies shortest correct response","Length optimization reduces redundant reasoning","Abstract fetched this session","Does not establish label-free Qwen3-8B MathConstruct transfer","Correctness-dependent length baseline"
arXiv:2503.04697,"L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning","Length-controlled reasoning","Accuracy rewards and prompted length constraints","Joint accuracy and length-compliance optimization","Abstract fetched this session","Protocol differs from label-free shortness reward","Correctness-dependent length baseline"
arXiv:2504.16084,"TTRL: Test-Time Reinforcement Learning","Training on unlabeled reasoning inputs","Majority-derived reward","Consensus supplies training feedback","Abstract fetched this session","Family-held-out adaptation differs from test-time training","Required majority-reward comparison"
arXiv:2505.21444,"Can Large Reasoning Models Self-Train?","Prolonged majority self-reward training","Model-generated feedback","Initial improvement followed by reward hacking and collapse","Abstract fetched this session","Does not imply universal immediate failure","Motivates wrong-mode and feedback-risk tests"
arXiv:2503.20783,"Understanding R1-Zero-Like Training: A Critical Perspective","Reasoning reinforcement learning","Specified GRPO optimization","Length bias and Dr. GRPO correction","Abstract fetched this session","Qwen3-8B effect magnitude remains unknown","Motivates optimizer controls"
arXiv:2506.10947,"Spurious Rewards: Rethinking Training Signals in RLVR","Reinforcement learning with uninformative rewards","Model-dependent pretrained behaviors and clipping","Clipping can amplify behavior without informative rewards","Abstract fetched this session","Qwen2.5-Math accuracy results do not establish Qwen3 token effects","Motivates replicated shuffled-reward controls"
arXiv:2504.05185,"Concise Reasoning via Reinforcement Learning","Reasoning verbosity","Specified reinforcement-learning objectives","Incorrect-answer optimization can encourage verbosity","Abstract fetched this session","Does not establish safely removable MathConstruct tails","Supports optimization and compression alternatives"
arXiv:2504.13837,"Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?","Reasoning coverage after training","Large-sample pass-at-k evaluation","Training can improve small-sample success while narrowing coverage","Abstract fetched this session","Does not establish difficulty-dependent shortness reversal","Motivates coverage diagnostics"
```

```threads
threads:
  - problem: C-0101
    key_hypothesis: C-0103
    key_solution: null
    why: "Unseen-family transfer is essential to the stated efficiency objective, and no Qwen3-8B solution is yet supported."
```

~~~brief
**What changed.** We separated useful shortening into correctness-aligned learning, accuracy-neutral compression, and improved completion, with optimization and unseen-family transfer as separate uncertainties.

**Question.** C-0101 (fresh-model efficiency learning) asks whether label-free reinforcement learning can make Qwen3-8B solve MathConstruct with fewer tokens while maintaining accuracy on families excluded from training.

**Result.** Both models favor one fully logged reward screen followed by small matched updates. The screen cannot establish successful training or family transfer by itself.

**Why we think so.** An audited historical experiment supports a shorter-is-right association on MathConstruct. P01 (the historical reward-screen pilot) reports a smaller association after termination adjustment, but is unaudited and uses another model. Verified papers support length-training baselines and optimizer controls. The fresh-model mechanisms remain reasoning or speculation. E-0050 (the stored-metadata inventory) has a failed audit, so its claimed proof of missing session lineage is not established.

**What would prove it wrong.** Precise fresh measurements showing no useful alignment, harmful updates, or accuracy losses on unseen families would reject the corresponding mechanisms. Wide intervals would remain inconclusive.

**Disagreements.** The reviews disagree on whether cap comparisons and tail statistics make the proposed screen sufficiently informative. Endpoint-specific power is unresolved.

**Next.** Review the historical endpoint definitions at zero GPU cost, then have Claude calibrate throughput and precision. The proposed fresh panel costs an estimated 2–4 GPU-hours, not yet measured. We do not know whether that budget can discriminate the mechanisms.
~~~

~~~research-md
# Efficient mathematical generation without answer-time checks — research overview

## Problem

The project seeks methods that maintain or improve mathematical accuracy while reducing computational cost. Part A changes inference-time generation; Part B trains models; Part P addresses hard natural-language proofs. The standard setting excludes external verification, self-tests, and model judging at answer time. Offline grading remains necessary.

Accuracy and fully charged tokens are primary. Utility is U = 100 × accuracy − 0.5 × thousands of tokens. Comparisons across model sizes also report active parameters × tokens, with training costs separate and any amortization explicit.

C-0101 (fresh-model efficiency learning), the current thread’s problem, asks whether label-free reinforcement learning with Qwen3-8B and low-rank adaptation transfers to unseen MathConstruct families. No successful training result is established.

## What is established

- C-0042 (recorded hindsight opportunity), supported by audited E-0035 (stored-attempt hindsight analysis), establishes opportunity under recorded labels and costs, not an implementable policy.
- C-0054 (shorter-attempt discrimination), supported by audited E-0040 (stored-trace comparison), reports a 0.661 shorter-is-right rate against chance 0.5, with simultaneous interval 0.545–0.770, on correctness-discordant MathConstruct attempts from 276 problems and 12 stored inference seeds. This does not establish training transfer.
- C-0058 (token gating with shorter-answer selection), supported by audited E-0047 (stored policy evaluation), meets its scoped MathConstruct efficiency criterion; no Euler improvement is established.
- C-0031 (corrected hint-prompting comparison), supported by audited E-0026 (OR evaluation correction), establishes no utility advantage over the agreement baseline.
- Verified papers provide relevant comparisons: [TTRL: Test-Time Reinforcement Learning](https://arxiv.org/abs/2504.16084) uses majority-derived rewards; [ShorterBetter](https://arxiv.org/abs/2504.21370) and [L1](https://arxiv.org/abs/2503.04697) use correctness information alongside length objectives. These are external results, not project training successes.

P01 (historical covariance pilot) remains unaudited. E-0050 (stored-metadata inventory) has a failed audit; its claimed conclusive absence of recoverable session lineage is not established.

## Current hypotheses

All fresh Qwen mechanisms remain untested hypotheses.

- C-0071 (correctness-aligned reward transfer) predicts favorable reward association and actual updates. C-0073 (termination explains shortness) instead attributes the association to completion states. A powered fresh decomposition and subsequent updates distinguish them.
- C-0104 (neutral answer-tail compression), newly hypothesized, allows tokens to fall without accuracy gains. Conditional tail analysis is only observational; matched updates must demonstrate accuracy preservation.
- C-0103 (unseen-family transfer failure), newly hypothesized, predicts improving training accuracy but declining held-out accuracy while both become shorter. Family-disjoint update evaluation tests it.
- C-0105 (optimizer effects), newly hypothesized, requires replicated shuffled-reward controls. Verified optimization papers motivate the concern, but transfer to Qwen3-8B is speculation.
- C-0106 (answer-mode mediation), newly hypothesized, predicts little residual shortness information after modal membership is controlled. C-0072 (wrong-mode reinforcement) predicts harm when the rewarded mode is invalid; C-0076 (degenerate-answer exploitation) concerns malformed rewarded classes.
- C-0077 (limited correctness signal) and C-0086 (difficulty-dependent shortness), respectively hypothesized and open, require fresh capability and independently stratified difficulty measurements.
- C-0075 (evaluation/accounting artifacts) requires disagreement and cost audits. C-0078 (underpowered training comparison) requires explicit precision planning. C-0074 (shared-parameter interference) remains parked.

Other threads retain C-0060 (Euler selector limitation), C-0050 (censored execution provenance), and C-0100 (Part A baseline frontier). The paused shortcut thread retains C-0053 (confident wrong mode), with logger, selection, route, and grading alternatives. C-0102 (no-check proof generation) belongs to Part P. This synthesis does not replace those threads’ experiments.

## Tried and dropped

The graveyard retains reduction menus, longer timeout replays, operator/witness arms, constraint compilation, zero-inflated explanations, hint-adoption mixtures, lossy hints and provenance-gated prompting, proof-refutation gates, donor-lemma recombination, single-hole repair, numerical-root hints, and the infeasible proof resource ladder. Their recorded failures, imprecision, or instrument limits remain binding until their specific revival conditions are met.

This iteration drops invalid tail falsifiers, unsupported numerical gates, and claims that one screen already has adequate power. No scientific hypothesis is newly refuted.

## Open questions and next step

We do not know whether fresh Qwen shortness carries useful information, whether updates preserve accuracy, or whether benefits transfer across families.

The cheapest next step is source and endpoint review at zero GPU cost, followed by Claude’s throughput and precision calibration. A fully logged rollout panel is estimated at 2–4 GPU-hours, but its power is unresolved. Matched updates follow only an executable design with measured baselines, complete accounting, and meaningful accuracy margins. Infeasible, falsified, and imprecise outcomes remain separate.
~~~
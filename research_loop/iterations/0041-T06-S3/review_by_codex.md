I reviewed both candidates against C-0101—the question of whether label-free reinforcement learning can reduce Qwen3-8B token use while preserving accuracy on unseen MathConstruct families—and checked the disputed literature claims. Candidate A is the stronger foundation because it separates observational reward alignment, actual optimization, and generalization. Candidate B contributes useful alternative explanations and controls, but its proposed discrimination rules contain mathematical errors and unsupported power claims. [OBS:knowledge/claims.jsonl] [INFER]

## Candidate A

### Fatal flaws

None identified at the hypothesis-generation stage. Its covariance identities and parameter-update expansions are appropriately conditional, and it explicitly declines to certify a powered experiment from unavailable fresh-model variance estimates. [OBS:candidates/A.md] [INFER]

### Evidence problems

- **The supervision distinction is supported.** *ShorterBetter: Guiding Reasoning Models to Find Optimal Inference Length for Efficient Reasoning* defines its target from the shortest correct response; *L1: Controlling How Long A Reasoning Model Thinks With Reinforcement Learning* optimizes accuracy and length compliance. A correctly distinguishes these from rewards that never access correctness. [FACT:arXiv:2504.21370] [FACT:arXiv:2503.04697] [ShorterBetter](https://arxiv.org/abs/2504.21370), [L1](https://arxiv.org/abs/2503.04697)
- **Some project evidence is only index-level support.** The index lists unresolved termination matching and shared-parameter interference, but does not supply the underlying measurements or detailed experiment reports. A generally respects that limitation; the synthesis should retain “unresolved” rather than imply that a particular termination mechanism has already been demonstrated. [OBS:knowledge/INDEX.md] [INFER]

### Fixable weaknesses

1. **The main success hypothesis is stronger than the project objective.** H1, “transferable alignment,” predicts positive accuracy and negative token derivatives. C-0101 also permits accuracy-neutral compression, which A mentions but does not develop into a competing mechanism. Consequently, rejecting H1 would not reject the most directly relevant efficiency opportunity. Include a separate mathematical case with negligible accuracy change and reduced tokens. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

2. **The falsifiers need effect magnitudes and equivalence margins.** “Sufficiently precise nonpositive residual covariance” and “accuracy change exceeding the termination-composition prediction” are not yet operational decisions. The synthesis must define a meaningful covariance magnitude, accuracy noninferiority margin, and tolerance for the local approximation before a run can discriminate mechanisms. This is a design prerequisite, not evidence that the present hypotheses are false. [INFER]

3. **The interference hypothesis has an expensive identification burden.** H4 requires estimating same-problem and cross-problem gradient contributions under the actual optimizer. A positive rollout covariance alone cannot establish that its same-problem gradient term is positive. A recognizes the distinction, but should state more explicitly that the inexpensive screen supplies neither the interference decomposition nor its sign. [OBS:candidates/A.md] [INFER]

4. **Termination conditioning remains descriptive.** A correctly warns that termination is affected by generation. Its “residual alignment” should therefore remain a conditional association until an intervention or adequately specified update test distinguishes mechanisms; it is not automatically reasoning efficiency independent of termination. [INFER]

### Unique value

Preserve A’s distinction between exponential reweighting of trajectories and changes to shared LoRA parameters; its separation of harmful training-distribution interference from unseen-family failure; its frozen wrong-mode calculation; and its explicit accounting identity for grading and omitted-cost artifacts. Also retain the warning that a nonsignificant accuracy decrease does not establish stable accuracy. These features prevent a favorable reward screen from being mistaken for successful training. [OBS:candidates/A.md] [INFER]

### Clarity

Define “directional derivative” as the predicted initial change along the actual training update, and explain “preconditioner” as the optimizer’s transformation of the gradient. Clarify whether reported utility includes amortized training costs or deployment tokens, while reporting both cost categories separately. A already raises this accounting question but does not settle the comparison convention. [OBS:candidates/A.md] [INFER]

## Candidate B

### Fatal flaws

1. **The post-answer redundancy model does not imply its proposed falsifier.** H2 assumes \(V\perp Y\mid(x,A)\), where \(A\) is the position of the eventual answer’s first appearance and \(V\) is the remaining tail. It then treats nonzero \(\operatorname{Cov}(Y,V\mid x)\) as falsification. However,
   \[
   \operatorname{Cov}(Y,V\mid x)
   =
   \operatorname{Cov}\!\left(
   \mathbb E[Y\mid x,A],\mathbb E[V\mid x,A]\mid x
   \right)
   \]
   can be nonzero even under the stated conditional independence. The test can therefore reject the model when the model is true. Moreover, lack of observational correctness information in a tail does not establish that removing it preserves the answer-generation process. This invalidates H2’s proposed discrimination rule and “remove \(V\) for free” conclusion. [OBS:candidates/B.md] [INFER]

2. **The recommended screen is not supported as a decisive, adequately powered discriminator.** B extrapolates uncertainty from a different model and sampling design to family-clustered Qwen rollouts, acknowledges inadequate sensitivity for the residual covariance, then asserts that cap trends and descriptive statistics will resolve the hypotheses. No uncertainty calculation is supplied for those replacement endpoints. The proposed run may be useful descriptively, but B has not justified its central claim that it can discriminate six mechanisms at the stated cost. The replacement endpoints require their own detectable-effect analysis before serving as decision gates. [OBS:candidates/B.md] [INFER]

### Evidence problems

- **Several central observations cannot be verified from this bundle.** P01, the historical shortness-covariance pilot; E-0050, the stored-metadata audit; and the cited merged-plan reviews are referenced through files absent from the supplied workspace. The ledger index corroborates the historical shorter-is-right association, but does not establish the quoted residual covariance, complete absence of session lineage, or the precise restart attribution. Treat these as unverified reports pending the source artifacts, not fabricated results. [OBS:knowledge/INDEX.md] [OBS:context/INDEX.md] [OBS:candidates/B.md]

- **A speculative literature-matrix entry becomes a FACT.** B cites the possibility that shorter answers reverse their advantage on hard problems as literature support. The supplied matrix explicitly labels that possibility unverified for the project data. *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* establishes a shorter-chain association and a sampling method in its abstract; that does not establish B’s difficulty-dependent reversal. Retain the reversal as a hypothesis. [OBS:knowledge/literature/matrix.csv] [FACT:arXiv:2505.17813] [Paper](https://arxiv.org/abs/2505.17813)

- **Collapse evidence needs separate attribution.** *Can Large Reasoning Models Self-Train?* reports collapse after prolonged self-reward training. *TTRL: Test-Time Reinforcement Learning* reports successful majority-derived training and improvement beyond the initial majority baseline. Citing both after an undifferentiated collapse statement obscures their different findings. [FACT:arXiv:2505.21444] [FACT:arXiv:2504.16084] [Self-training paper](https://arxiv.org/abs/2505.21444), [TTRL](https://arxiv.org/abs/2504.16084)

- **The optimizer concern has real support, but transfer remains speculative.** *Understanding R1-Zero-Like Training: A Critical Perspective* reports length bias in Group Relative Policy Optimization. *Spurious Rewards: Rethinking Training Signals in RLVR* reports clipping-related gains with uninformative rewards, particularly for Qwen2.5-Math. Neither establishes the magnitude or direction of that effect for the planned Qwen3-8B experiment. [FACT:arXiv:2503.20783] [FACT:arXiv:2506.10947] [Optimization paper](https://arxiv.org/abs/2503.20783), [Spurious rewards paper](https://arxiv.org/abs/2506.10947)

### Fixable weaknesses

1. **Numerical thresholds are asserted rather than derived.** The termination-share, tail-fraction, token-reduction, and entropy-correlation thresholds do not follow from the supplied models. Label them provisional operational hypotheses and justify them before using them as falsifiers. [OBS:candidates/B.md] [INFER]

2. **Several proposed implications are too strong.** A difficulty-dependent logistic coefficient does not imply globally increasing correctness covariance, because covariance also depends on outcome variance and the shortness distribution. Similarly, termination dominance does not imply monotonically decreasing covariance as the cap rises, nor that every length penalty performs equally well. [INFER]

3. **Shuffled rewards provide an expectation-level control.** Random permutation does not make realized reward–length and reward–correctness covariances exactly zero. A finite training run also reflects sampling noise, regularization, and optimizer dynamics. Replicated shuffled controls can expose reward-independent behavior, but any observed movement is not automatically optimizer bias. [INFER]

4. **Retrospective cap simulation is conditionally valid.** Prefix cutting reproduces a hard sampling cutoff only when prompts, decoding, tools, forced-finalization behavior, and parsing are unchanged. The first appearance of the eventual answer also uses hindsight and cannot directly define an online stopping rule. [INFER]

5. **Evaluation safeguards are incomplete.** Confidence intervals containing zero do not establish negligible covariance. Auditing only parsed rejected answers misses false acceptances and unparsed outputs. Difficulty strata estimated from the same eight responses used for outcome comparisons also require safeguards against selection noise. [OBS:candidates/B.md] [INFER]

6. **The comparison contract needs repair.** The setup says rewards are label-free despite including gold-reward and correctness-dependent baselines. B also omits an explicit utility comparison and all-stage token accounting, and moves into method recommendations despite the stage’s request to identify mechanisms rather than design methods. [OBS:candidates/B.md] [INFER]

### Unique value

Retain the accuracy-neutral compression hypothesis, shuffled-reward control, capability-floor check, and possible difficulty-dependent harm. These address important alternatives missing or underdeveloped in A, provided their unsupported thresholds and causal claims are removed. [OBS:candidates/B.md] [INFER]

### Clarity

Define Group Relative Policy Optimization, Kullback–Leibler divergence matching, and pass@8 before using their abbreviations. Replace “Codex’s answer-marginal constraint” with a self-contained explanation. Specify whether the termination share is a ratio of pooled covariances or an average of per-problem ratios; the latter becomes unstable when individual denominators approach zero. [OBS:candidates/B.md] [INFER]

## Head-to-head judgment

Prefer A as the synthesis backbone: its mathematical claims are better scoped, and it treats optimization and family transfer as separate uncertainties. Incorporate B’s neutral-compression, shuffled-control, difficulty, and capability-floor ideas after repairing their tests. Neither candidate establishes that the proposed fresh screen is ready to support decisive mechanism claims. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "The post-answer redundancy falsifier does not follow from its conditional-independence model."
    - "The claimed multi-mechanism discrimination relies on unsupported power extrapolation and unpowered replacement endpoints."
fabrication_suspected:
  A: []
  B: []
```
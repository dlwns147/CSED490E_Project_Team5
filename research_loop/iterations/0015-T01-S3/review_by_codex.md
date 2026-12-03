I reviewed both candidates for C-0070, the open question of whether label-free reinforcement learning improves math computation, against the ledger, the stored trace-discrimination audit, and the cited papers. Candidate A is more useful because it distinguishes selecting correct attempts from producing beneficial training updates. Candidate B contains useful diagnostics, but its learning law, majority-vote ceiling, and proposed training-power gate require substantive correction. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

**Candidate A**

1. **Fatal flaws: none identified.** A explicitly limits its equations to specified idealized dynamics and does not claim that stored selection performance establishes training improvement. Its proposed first diagnostic can investigate reward information without prematurely authorizing training. [OBS:candidates/A.md] [INFER]

2. **Evidence problems.** The qualifications attached to E-0040, the stored-pair trace-discrimination experiment, match its audit: the shorter-attempt result concerns recorded labels and observed correctness-discordant problems, while raw-row validation remained unavailable. This supports A’s caution, not a claim that the signal is already validated for training. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json]

   A correctly distinguishes **TTRL: Test-Time Reinforcement Learning**, arXiv:2504.16084, from **Tool Verification for Test-Time Reinforcement Learning**, arXiv:2603.02203: the former uses majority-derived rewards without gold labels, whereas the latter incorporates external tool evidence. Both citations were verified during this review; neither appears fabricated. [FACT:arXiv:2504.16084] [FACT:arXiv:2603.02203] ([TTRL](https://arxiv.org/abs/2504.16084), [Tool Verification](https://arxiv.org/abs/2603.02203))

3. **Fixable weaknesses.**
   - The conditional-independence hypothesis “correctness is independent of length given problem and termination state” is a useful statistical restriction, but termination is itself an outcome of generation. Conditioning on it cannot, by itself, establish that termination causally explains the length signal. Describe the proposed comparison as testing residual discrimination, and retain the distinction between association and intervention. [INFER]
   - The interference model uses a common weighted problem population, then describes its prediction as “held-out alignment.” For distinct training and evaluation populations, write separate training and evaluation weights; otherwise, “diagonal” contributions have no clear interpretation on disjoint populations. The general gradient-alignment argument survives this repair. [INFER]
   - The frozen-panel diagnostic needs a defined reward, endpoint, and available-field inventory before registration. In particular, E-0040 reports that MathConstruct rows lack tool outputs, so execution matching cannot silently require those fields. This is a feasibility qualification, not a reason to reject the hypothesis stage. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/results.md] [INFER]
   - Positive gradient alignment can be arbitrarily small. A later falsification test must specify the update, effect magnitude, and precision target; testing only its sign does not yet establish practical utility. [INFER]

4. **Unique value.** Preserve the selection-versus-learning distinction, the parameterization-dependent quantitative prediction, the shared-parameter interference hypothesis, and the contribution-weighted accounting audit. Together, these explain why a useful offline preference can fail during training without implying that the original preference measurement was false. [OBS:candidates/A.md] [INFER]

5. **Clarity.** Define “trajectory score” as the gradient of log trajectory probability and explain optimizer preconditioning in plain language. Also distinguish pairwise ranking accuracy from binary reward calibration with separate symbols: A acknowledges the additional assumption, but reusing \(r_i\) makes that warning easy to miss. [OBS:candidates/A.md] [INFER]

**Candidate B**

1. **Fatal flaws.**
   - **The proposed learning law is not derived from the selector identity.** B states that a group-relative policy-gradient update toward correctness is proportional to \(\pi_i(r_i-\tfrac12)\), where \(\pi_i=2p_i(1-p_i)\). That expression describes the two-attempt selection advantage under appropriate sampling assumptions. Actual first-order accuracy change depends on the inner product between the correctness gradient and the reward update, including optimizer effects. Ranking accuracy alone does not specify reward magnitudes, trajectory gradients, or cross-problem interference. Consequently, B’s predicted regression slope and negative-reward-quality stratum are not established training predictions. [OBS:candidates/B.md] [INFER]

   - **The initial majority-vote accuracy is not a general ceiling on trained accuracy.** B transfers a fixed-distribution sampling argument into a claim about a changing policy. **When More Sampling Hurts: The Modal Ceiling and Correlation Ceiling of Test-Time Scaling**, arXiv:2606.28661, analyzes repeated sampling and selection; that does not establish B’s reinforcement-learning ceiling. Moreover, **TTRL: Test-Time Reinforcement Learning**, arXiv:2504.16084, explicitly reports exceeding the initial model’s majority-vote performance. This does not guarantee success here, but it defeats treating B’s bound as general. Restrict the hypothesis to a frozen modal target and specified dynamics; distinguish finite-sample majority accuracy from limiting modal accuracy. [FACT:arXiv:2606.28661] [FACT:arXiv:2504.16084] [INFER] ([sampling paper](https://arxiv.org/html/2606.28661v1), [TTRL](https://arxiv.org/abs/2504.16084))

   - **The stored-row census cannot directly decide training power.** B says its first measurement “directly decides” underpower and whether a training pilot is worthwhile. Stored inference attempts do not identify the paired trained-minus-baseline endpoint variance or independent-training-run variance. Its signal mass also lacks a justified conversion into accuracy points. A minimum detectable effect requires a specified endpoint and defensible variance assumptions; applying the formula to a different contrast cannot clear the training gate. [OBS:candidates/B.md] [INFER]

2. **Evidence problems.**
   - B treats C-0049, the parked hypothesis that trace features mainly distinguish visible failures, as evidence that shortness “is confounded with failure kind.” The ledger records a hypothesis, and E-0040’s audit expressly says its finish/provenance comparisons do not test the visible-versus-silent strata. Rewrite this as an unresolved explanation. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0040/audit.json]
   - C-0039, the parked answer-law model, explicitly assumes that empty answers never collide. It therefore does not establish B’s asserted empty-collision risk. Such collisions are a plausible implementation failure to inspect, not an observation supported by that entry. [OBS:knowledge/claims.jsonl] [INFER]
   - The cited papers exist. The majority-ceiling issue is unsupported extrapolation, not suspected citation fabrication. [FACT:arXiv:2606.28661] [INFER] ([paper](https://arxiv.org/abs/2606.28661))

3. **Fixable weaknesses.**
   - Per-problem reward accuracy is undefined when no correctness-discordant pair is observed. With limited stored attempts, estimated difficulty and modal identity also remain uncertain. The census needs explicit treatment of missing discordance, sampling dependence, and estimation uncertainty before interpreting observed extremes as signal starvation. [INFER]
   - “No label-free reward can produce a gradient” near accuracy zero or one is too strong. Rewards can still distinguish trajectories with the same correctness and produce parameter updates. The narrow conclusion concerns an idealized correctness-directed signal, not all reward gradients. [INFER]
   - Unlabeled test-time adaptation is not automatically leakage: it is the intended setting of TTRL. Specify whether the experiment tests transductive adaptation or held-out generalization; leakage requires forbidden information or an unsupported generalization claim. [FACT:arXiv:2504.16084] [INFER] ([TTRL](https://arxiv.org/abs/2504.16084))
   - Reward hacking need not increase empty outputs; a consistently wrong, well-formatted answer can suffice. Therefore, stable degenerate-answer rates do not falsify reward hacking. Likewise, reduced diversity does not necessarily reduce the probability of obtaining a correct answer within \(k\) samples when single-sample correctness improves. [INFER]
   - Several hypotheses supply directional predictions without derived effect sizes, while the suggested training cost has no throughput evidence. Keep those quantities explicitly unknown and separate resource feasibility from a scientific training experiment. [OBS:candidates/B.md] [INFER]

4. **Unique value.** Preserve explicit monitoring of malformed-answer agreement, the distinction between reward quality and availability of discordant attempts, and independent-training-run variability. These complement A’s mechanisms when presented as diagnostics rather than established explanations or power gates. [OBS:candidates/B.md] [INFER]

5. **Clarity.** Define pass@1, pass@k, and maj@N on first use, including the sampling protocol and \(N\). Explain the stored-attempt recipe names and attach experiment descriptions to ledger IDs. Report whether accuracy differences are percentage points and whether costs include training, inference, or an explicit amortized combination. [OBS:candidates/B.md] [INFER]

**Head-to-head judgment.** Prefer A: its mathematical qualifications preserve a defensible path from offline discrimination to training tests. Incorporate B’s malformed-answer and difficulty diagnostics, but discard its unrestricted modal ceiling and automatic training-power decision. Neither candidate establishes a training benefit or licenses a powered reinforcement-learning run yet. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "The selector advantage is asserted as a policy-gradient learning law without the required gradient and optimizer assumptions."
    - "The initial majority-vote accuracy is incorrectly treated as a general ceiling on reinforcement-learning performance."
    - "Stored inference rows are claimed to decide training power without identifying the training endpoint variance or effect."
fabrication_suspected:
  A: []
  B: []
```
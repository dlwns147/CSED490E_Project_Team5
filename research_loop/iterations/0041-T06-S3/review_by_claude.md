**Summary.** I read both candidate answers to the S3 (competing-hypotheses) task for C-0101. C-0101 is the Part B question: can label-free reinforcement learning (RL) on fresh Qwen3-8B LoRA rollouts cut MathConstruct tokens at stable accuracy, with problem families kept disjoint between training and test? I checked each candidate's evidence tags against the bundle and the project records, and re-checked the less familiar citations on arXiv. Candidate B is more useful for the next step. It is quantitative, it builds on the measured pilot data, it computes a detectable effect, and it adds two "boring" explanations that matter for a Qwen GRPO run: a capability floor and an optimizer artifact. Candidate A's mathematics is sound and it makes points B misses, mainly that ShorterBetter and L1 are not label-free and that transfer across families is a hypothesis in its own right. But A's chosen measurement is underpowered by the project's own numbers, and A never computes the minimum detectable effect (MDE) that would show it. My confidence is moderate to high on the problems found in the evidence, and moderate on the ranking.

---

## Candidate A

### 1. Fatal flaws

- **The measurement A picks as most discriminating is underpowered, and A does not compute the MDE when it could.**
  - A's headline measurement is the within-problem covariance between reward and correctness, split by termination state. The residual within-termination part, W_R, is what separates H1 (correctness-aligned transfer) from H2 (termination composition).
  - A says "the supplied evidence does not provide the fresh variance or effect needed". That is not true. Pilot P01 is the stored-row reward screen in `host/rloop/pilots/P01/README.md`, and it reports on gpt-oss-120b MathConstruct:
    - raw covariance 0.0103 [0.0047, 0.0162];
    - residual covariance 0.0054 [0.0007, 0.0101].
  - The P01 interval implies MDE ≈ 2.8 × 0.0029 ≈ 0.008 on the shortness-rank scale. That is larger than the only plausible residual effect (0.0054). Rule 11 says such a design must be redesigned, not run.
  - A's single recommended measurement therefore cannot decide its main contrast, H1 against H2, at any realistic sample size A specifies. A never says so.
- **(Serious, short of fatal) A largely restates hypotheses another thread already owns, and does not name them.**
  - Five of A's six hypotheses match thread T01's existing hypothesis set:
    - H1 = C-0071 (correctness-aligned reward transfer);
    - H2 = C-0073 (termination explains shortness);
    - H3 = C-0072 (wrong-mode reinforcement);
    - H4 = C-0074 (shared-parameter reward interference, parked);
    - H6 = C-0075 (reward evaluation and accounting artifacts).
  - A mentions only that T01 "catalogued" training questions. The common rules say not to redo another thread's work and to read its claims instead. The information gained beyond T01 is mainly H5 (family-specific learning).

### 2. Evidence problems
- No fabricated citations. ShorterBetter (arXiv:2504.21370), L1 (arXiv:2503.04697) and TTRL (arXiv:2504.16084) are real.
  - A's statement that ShorterBetter's target is the shortest *correct* response is confirmed by the abstract ("Sample Optimal Length … the length of the shortest correct response").
- Several `[OBS:knowledge/INDEX.md]` tags support statements such as "historical shorter-is-right association" but give no numbers. The relevant figures are in the ledger: 0.661 [0.545, 0.770] in C-0054 (audited stored-trace comparison), plus the P01 covariances. Leaving them out makes the priors unquantified.

### 3. Fixable weaknesses
- **Shallow on boring explanations.**
  - A has no capability-floor hypothesis. If Qwen3-8B without tools rarely solves MathConstruct, then E[p(1−p)] ≈ 0 and every correctness covariance vanishes trivially. That is the first thing a Qwen3-8B screen can reveal.
  - A has no optimizer-artifact hypothesis, although GRPO's length bias and Qwen-specific spurious-reward gains are documented closest work (arXiv:2503.20783, arXiv:2506.10947).
  - A's only boring hypothesis is H6 (grading or accounting).
- **Predictions are mostly signs, not quantities.** W_R > 0, D > 0 with O < −D, and G_train > 0 > G_new are directions with no thresholds. Rule 12 asks for a derived quantitative prediction that a PoC can contradict.
- **H4 and H5 need quantities that cannot be measured cheaply.** H4 needs per-problem gradient inner products (the D and O terms) under the real optimizer. A admits the screen cannot address either hypothesis but gives no cheap discriminating measurement for them.
- **The discrimination table is loose.** Many cells say "Unrestricted" or "Advantage survives", and there is no cost column, so the "per GPU-hour" ranking is asserted rather than shown.

### 4. Unique value (should survive into the synthesis)
- **Supervision accounting.** ShorterBetter uses the shortest correct response, and L1 optimizes accuracy plus length compliance. Both need gold correctness, so neither is a label-free baseline. B does not note this.
- **H5, family-specific learning,** written as G_train > 0 > G_new with token derivatives negative in both populations. It is the only hypothesis in either candidate that addresses the defining "families disjoint" clause of C-0101.
- **A positive covariance screen can coexist with a harmful parameter update.** A separates the tilt-model derivative Cov_i(Y,R) from the real update derivative ∇A_qᵀu_R. This caveat is the reason small matched updates must follow the screen.
- **The H3 derivation is correct.** For R = 1[a = m] with m an invalid modal answer, A′ = −q_m·A and q_m′ = q_m(1 − q_m).
- **Protocol points:**
  - Training on training families only is a TTRL-style *adaptation*, not TTRL itself, and should be labelled that way.
  - Keep a diagnostic held-out split separate from the confirmation split.
  - Report training and reward-generation cost separately, with an explicit amortization population.

### 5. Clarity
- There are no section headings, and the hypotheses run as dense prose with heavy LaTeX. An outsider cannot quickly find the conclusion.
- The symbols Z, M, w_i and u_R are defined inline once and then used heavily.
- "Unrestricted" in the table is defined only in passing.
- Numbers are absent throughout, so the reader cannot judge the size of anything.

---

## Candidate B

### 1. Fatal flaws
None found. B's most worrying point is underpowering, but B states it openly. B computes MDE ≈ 0.010 against the 0.0054 residual, says the screen "cannot resolve" the residual, and moves the H1/H2 decision to paired, high-precision measurements:
- the trend in covariance across caps on the same traces;
- the post-answer fraction φ.

That is the redesign rule 11 asks for, not a hidden flaw.

### 2. Evidence problems
- **One misattributed FACT tag.** H3 cites `[FACT:arXiv:2505.17813]` (Don't Overthink It) for "short-m@k may reverse on hard problems 'where short means giving up'".
  - That sentence comes from the project's own literature matrix (`knowledge/literature/matrix.csv`), where it is marked "(unverified for our data)" as a limitation note.
  - It is not a reported finding of the paper. It should be tagged `[SPEC]` or cited to the matrix.
- **MathConstruct "about 54%" is version-dependent.** The v1 abstract says 54%, and B links v1. The current abstract says 60%. This is not wrong, but the version should be named.
- **Verified against the records:**
  - the P01 covariances (0.0103 raw, 0.0054 residual) in `host/rloop/pilots/P01/README.md`;
  - "+0.27 accuracy points at η = 0.5" in `host/rloop/review/review_codex.md`;
  - "138 of 1,020 never-finished first attempts" in `host/rloop/review/review_claude.md`;
  - E-0050's result that 0 of 3,312 stored rows carry session lineage, in `experiments/E-0050/exec_stdout.md`;
  - E-0004's verifier AUROC of 0.44 → 0.83 in CHARTER §6.
- **Verified on arXiv this session:** ShorterBetter's 50–80% length reduction at maintained accuracy (arXiv:2504.21370), and *Can Large Reasoning Models Self-Train?* reporting majority-vote self-reward that improves and then collapses (arXiv:2505.21444).
- **H5's "medium-high" prior goes beyond its evidence.** Spurious Rewards (arXiv:2506.10947) shows the effect mainly for Qwen2.5 and Qwen2.5-Math, and for accuracy, not length. Carrying it over to Qwen3-8B and to token changes is speculation and should be labelled as such.

### 3. Fixable weaknesses
- **No hypothesis on transfer across families.** C-0101 requires disjoint training and test families, but none of B's seven hypotheses predicts a gap between training and held-out families. A's H5 should be added.
- **The thresholds are stipulated, not derived.** Examples: β_T ≥ 0.8; covariance at 32k at most half its 8k value; finish-only reward reaching ≥ 80% of the shortness effect; φ ≥ 0.3; ≥ 70% of tokens from the tail V. Rule 12 wants them to follow from the model. For example, H1's cap-trend ratio should come from the τ_x(1−τ_x)·ΔY·ΔS expression evaluated at the measured truncation rates.
- **The H3 test is mechanically confounded.**
  - c_x = Cov_x(Y,S) has a built-in p̂(1−p̂) envelope and is exactly 0 when p̂ ∈ {0, 1}.
  - p̂ is estimated from the same 8 samples, so regressing c_x on p̂ mixes the envelope with the hypothesized sign change.
  - At G = 8 the bottom tercile holds problems with only 1 or 2 correct samples, so c_x there is extremely noisy.
  - Fix: normalize by p̂(1−p̂), or use the within-pair rate r, and estimate p̂ on a split of samples held out from c_x.
- **"Exact" post-hoc truncation needs a condition.** Cutting 32k traces at 8k or 16k reproduces a real 8k cap only if the prompt does not state the budget, and only if nothing else (for example a thinking-budget instruction) depends on the cap. That condition should be fixed in the design.
- **Supervision accounting is missing.** ShorterBetter and L1 are listed as length-RL comparisons without noting that both use gold correctness.
- **Overlap with T01 is only partly acknowledged.** H1 ≈ C-0073 and H6 ≈ C-0077 are mentioned. H7 ≈ C-0075 is not.

### 4. Unique value (should survive into the synthesis)
- **The capability-floor hypothesis (H6),** with concrete screen criteria: accuracy below 10%, at least 60% of problems at 0/8, and E[p̂(1−p̂)] below 0.03. It is the cheapest go/no-go check for all of Part B.
- **The optimizer-artifact hypothesis (H5),** tested by a within-group shuffled-reward control and by Dr. GRPO loss aggregation. These should be mandatory controls in any matched-update arm.
- **H1, escape from the token cap,** made testable on one run by post-hoc truncation across caps, plus a finish-before-cap-only reward arm. This links to RESTART in thread T05 (the Part A frontier thread).
- **H2, redundant re-verification after the answer appears,** modelled as L = A + V with the tail V independent of Y given the problem and A.
- **H4, mode sharpening,** with a stated untestability condition: modal classes are singletons in more than 70% of groups.
- **A computed MDE taken from P01,** with a frank note that the residual covariance is unresolvable at G = 8.
- **A cost estimate (2–4 GPU-hours)** with a 10-row throughput dry run first.
- **Cross-thread effects stated:** C-0086 (does shorter-is-right depend on difficulty?) and C-0073, given E-0050's finding that stored rows have no session lineage.

### 5. Clarity
Generally good, with a summary, headings, defined notation and numbers that carry intervals. Problems:
- The ten-column discrimination table is hard to read. Several cells ("φ is irrelevant", "clean") need a word of explanation.
- "B2 in its review" and "Codex's answer-marginal constraint" refer to a file an outsider has not seen.
- The P01 covariances are on a "shortness-rank scale" that is never defined, for example whether S is normalized to [0, 1].

---

## Head-to-head
B is more useful for the next step. It anchors every hypothesis to measured project numbers. It computes the detectable effect and redesigns around it. It covers the two boring explanations most likely to dominate a first Qwen3-8B GRPO run, the capability floor and the optimizer or spurious-reward artifact. And its screen tests most hypotheses on one logged run. A's chosen measurement, the residual reward–correctness covariance, is underpowered by B's own P01-based arithmetic, and most of A's hypotheses restate T01's C-0071 to C-0075. The synthesis should take B's structure and add three things from A: family-transfer H5, the supervision accounting for ShorterBetter and L1, and the warning that a positive screen does not imply a good update.

```verdict
preferred: B
fatal:
  A: ["Chosen most-discriminating measurement (termination-residual reward-correctness covariance) is underpowered: P01 implies MDE about 0.008 versus a plausible residual of 0.0054, and A never computes the MDE although the pilot data exist (rule 11)"]
  B: []
fabrication_suspected:
  A: []
  B: ["misattribution: 'short means giving up on hard problems' tagged FACT:arXiv:2505.17813 but it is the project's own unverified matrix note, not a finding of that paper"]
```
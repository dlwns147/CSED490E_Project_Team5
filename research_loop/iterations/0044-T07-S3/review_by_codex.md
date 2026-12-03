Candidate A is the stronger basis for the next step on C-0102, the open question of improving natural-language proof generation without answer-time checking. Both candidates correctly distinguish hypotheses from demonstrated improvements, but B makes invalid transitions from proof-yield models to policy guarantees and direction-level ceilings. A needs sharper identification assumptions; B needs substantive mathematical repairs before its proposed screening rules can guide decisions. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Candidate A

### Fatal flaws

None identified. A presents restrictive models as hypotheses, acknowledges coexistence and confounding, and does not claim that its proposed audit establishes a useful generation policy. [OBS:candidates/A.md] [INFER]

### Evidence problems

- **The temporary-workspace citation is not reproducible.** A cites `/tmp/fl_df_2sago` to support missing artifacts. Replace that location with the supplied artifact inventory and describe the limitation as “not supplied,” rather than implying that relevant records do not exist elsewhere. The proof record identified by `context/INDEX.md` is accessible and contains earlier proof-selection results. [OBS:candidates/A.md] [OBS:context/INDEX.md] [OBS:~/SJ/POSTECH/nlp/host/PROOF.md]
- **The cited papers exist and support the broad dataset distinctions.** I verified [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*](https://arxiv.org/abs/2506.21621), arXiv:2506.21621; [*Reliable Fine-Grained Evaluation of Natural Language Math Proofs*](https://arxiv.org/abs/2510.13888), arXiv:2510.13888; and [*Towards Robust Mathematical Reasoning*](https://arxiv.org/abs/2511.01846), arXiv:2511.01846. No citation fabrication is indicated. [FACT:arXiv:2506.21621] [FACT:arXiv:2510.13888] [FACT:arXiv:2511.01846]

### Fixable weaknesses

1. **Shared-prefix covariance needs an explicit sampling hierarchy.** The expression \(\pi_i(1-\pi_i)(q_{i1}-q_{i0})^2\) describes covariance after averaging across sampled shared prefixes/routes. Conditional on one fixed prefix and independent suffix sampling, that mixture covariance is absent. Specify independent parent prefixes, repeated suffixes within each parent, and problem-level clustering; otherwise the proposed estimator can target the wrong quantity. [INFER]

2. **The discrimination table overstates what rival models exclude.** A local-error process can produce dependent sibling outcomes when an irreversible error already lies in the shared prefix. Likewise, the difficulty model’s condition \(Y\perp K\mid i\) does not itself exclude prefix effects. Replace “no excess dependence” with “unrestricted” unless additional assumptions exclude shared inherited errors and other prefix properties. [INFER]

3. **First-error survival requires an operational definition.** “Necessary inference” can change with proof presentation, and a naturally completed proof’s length can depend on earlier mistakes. Define the annotation unit, distinguish submitted-proof dependencies from abandoned reasoning, and state the assumptions connecting first-error survival to validity conditional on proof length. A already recognizes part of this issue, but the mathematical model needs the same qualification. [OBS:candidates/A.md] [INFER]

4. **The proposed joint audit is useful but does not identify all mechanisms.** Error locations can distinguish descriptive patterns; they cannot alone establish route lock-in or the causal benefit of changing length. Preserve A’s explicit statement that branching is a subsequent test, and freeze a precision target before treating the capability panel as evidence against a mechanism. [OBS:candidates/A.md] [INFER]

5. **Cost reporting is incomplete for model comparisons.** Add active parameters × charged tokens alongside accuracy, tokens and utility. The supplied project context explicitly requests this computation-cost proxy, which matters if the screen includes different model sizes. [OBS:process/directives.md] [INFER]

### Unique value

Preserve A’s separate **recoverable truncation** and **problem-difficulty composition** hypotheses. They prevent interpreting every long failed attempt as wasted reasoning. Also retain its explicit accounting-artifact equation, its separation of research grading expense from deployment cost, and its distinction between infeasible, falsified and imprecise outcomes. [OBS:candidates/A.md] [INFER]

### Clarity

Define “coupled generation caps” as comparing different caps on the same sampled trajectory, and explain that the prefix-covariance calculation averages across parent prefixes. Replace “necessary inferential exposure” with a concrete annotation definition. These changes make the proposed comparisons understandable without reconstructing the assumptions. [INFER]

## Candidate B

### Fatal flaws

1. **The restart criterion optimizes a different endpoint from submitted-proof accuracy.** B states that cap-and-restart beats one attempt at equal tokens *if and only if*
   \[
   \frac{P(V=1,T\le b)}{E[\min(T,b)]}>
   \frac{P(V=1)}{E[T]}.
   \]
   These ratios concern valid outputs produced per token. They do not specify which proof a no-check system submits, whether it stops at the first completion, or what happens when the finite budget expires. Increased valid-output yield therefore does not establish increased accuracy of the submitted proof. The criterion and optimal-cap claim require a defined submission policy and a finite-budget derivation. [OBS:candidates/B.md] [INFER]

2. **A fixed-distribution, two-attempt bound becomes an unsupported ceiling on generation methods.** B’s capability-floor hypothesis concludes that “accuracy-raising methods are closed” when \(E[p(1-p)]\) is small. The displayed bound concerns a restricted two-attempt selection model; it does not bound training, changed generation budgets, altered conditional generation distributions, or general multi-attempt allocation. Low discordance in the baseline screen cannot justify closing those directions. [OBS:candidates/B.md] [INFER]

3. **The central route-versus-local-error discriminator is not exclusive.** B says no other hypothesis predicts substantial early prefix-explained variance. Its local-error model can also produce that signal: prefixes containing an irreversible error have low continuation validity, while error-free prefixes retain positive validity. Therefore a large early variance fraction does not identify route lock-in. Because the proposed branching measurement uses this exclusivity to distinguish the hypotheses, its decision logic is invalid as written. [INFER]

### Evidence problems

- **The historical results are traceable, but remain historical records.** The accessible proof record supports B’s reported stored-pool accuracy, mixed-problem counts and proof-selector comparison; the merged plan supports its quoted Euler restart contrast. Those records do not establish performance of newly generated natural-language proofs or validate B’s prospective mechanism thresholds. [OBS:~/SJ/POSTECH/nlp/host/PROOF.md] [OBS:~/SJ/POSTECH/nlp/host/rloop/review/MERGED_PLAN.md] [INFER]
- **The additional papers exist.** I verified [*Lost at the Beginning of Reasoning*](https://arxiv.org/abs/2506.22058), arXiv:2506.22058; [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*](https://arxiv.org/abs/2505.17813), arXiv:2505.17813; and [*Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection*](https://arxiv.org/abs/2511.13027), arXiv:2511.13027. Their broad descriptions support B’s related-work discussion, not its numerical predictions for this proof population. [FACT:arXiv:2506.22058] [FACT:arXiv:2505.17813] [FACT:arXiv:2511.13027]
- **The prediction thresholds are assumptions, not derived consequences.** Early-prefix variance, mixedness, truncation and answer-plurality thresholds are introduced without calibration or derivation. They may become prespecified practical alternatives, but should carry speculation labels and should not populate other hypotheses’ table cells as mathematical necessities. [OBS:candidates/B.md] [INFER]

### Fixable weaknesses

1. **The local-error model predicts linear log probability, not linear log odds.** From \(p(L)=e^{-\lambda L}\),
   \[
   \frac{d}{dL}\operatorname{logit}p(L)
   =-\frac{\lambda}{1-e^{-\lambda L}},
   \]
   which is not generally \(-\lambda\). Early first errors are also compatible with constant hazard when cumulative exposure is large, so B’s first-error median cutoff cannot universally falsify that model. [INFER]

2. **The grader-artifact equation omits the true composition effect.** B’s mixture expression is the change in measured accuracy under fixed stratum rates. The spurious component must subtract the change in true accuracy:
   \[
   \sum_\ell\Delta\pi_\ell
   \left[f_\ell+(s_\ell-f_\ell)a_\ell-a_\ell\right].
   \]
   Without that subtraction, genuine changes in the validity mix are incorrectly counted as grading artifacts. [INFER]

3. **Historical calibration does not validate fresh-generator labels.** A length-stratified audit on existing Open Proof Corpus proofs is useful, but does not establish calibration on the target generators’ styles and failure modes. Retain independent adjudication of fresh disagreements. Having Claude run an evaluator does not make its judgments independent ground truth. [INFER]

4. **The proposed power check targets only part of the screen.** Precision for \(E[p(1-p)]\) does not establish power for the hazard, length-slope or prefix-variance contrasts. A small execution dry run can establish feasibility while leaving those uncertainty estimates unresolved. State which endpoints are descriptive and which have a computed decision gate. [OBS:candidates/B.md] [INFER]

5. **Cost notation is internally inconsistent.** B defines \(T\) as thinking tokens but uses it in an “all tokens charged” utility. Separate thinking tokens, submitted-proof tokens, discarded generations and research evaluation costs; add the model-size cost proxy. [OBS:candidates/B.md] [INFER]

### Unique value

Preserve B’s distinction between thinking duration and final proof length, its answer-correctness/justification decomposition on answer-type problems, and its explicit use of independently sampled attempts within problems. Its historical evidence table and proposed length-stratified grader audit also provide useful context once their transfer limitations are retained. [OBS:candidates/B.md] [INFER]

### Clarity

Define the prefix-variance statistic in plain language, distinguish probability gains from percentage-point gains, and explain whether a “10% prefix” is indexed by thinking tokens or total output. A percentage of eventual trajectory length is a retrospective diagnostic, not an online stopping signal. Also distinguish a sampled problem with no successful attempts from a problem with zero underlying success probability. [INFER]

## Head-to-head judgment

Prefer **A**: its conditional models and uncertainty boundaries provide a sounder starting point for the capability screen. [INFER]  
Retain B’s thinking-versus-proof-length distinction and answer-channel decomposition, but discard its unrestricted capability ceiling and unsupported restart guarantee. [INFER]  
Neither candidate establishes a method gain; the next comparison needs valid fresh-proof evaluation, a defined submission policy and fully charged costs. [INFER]

```verdict
preferred: A
fatal:
  A: []
  B:
    - "The restart criterion equates valid-output yield per token with submitted-proof accuracy without defining a no-check submission policy."
    - "The capability-floor conclusion extends a restricted two-attempt bound to generation changes and training that the bound does not cover."
    - "The proposed prefix-variance discriminator cannot uniquely distinguish route lock-in from inherited local errors."
fabrication_suspected:
  A: []
  B: []
```
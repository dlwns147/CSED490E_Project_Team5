I reviewed the candidate against the supplied ledger and previous decision, and verified its three cited papers. The constant-hazard derivation and grader-noise warning are useful, but the claimed separation of mechanisms remains unsupported. The fork experiment and broad artifact falsification need repair before their proposed ledger updates are accepted. [INFER]

### 1. Fatal flaws

**The exposure adjustment does not repair the fork test.** For H4, the constant-hazard hypothesis, the stated sibling-correlation formula is valid when every trajectory has a fixed total number of inference steps and the fork occurs at the stated fraction of those steps. The proposed experiment instead forks at a fraction of the problem’s median **token** length, while remaining inference exposure varies across prefixes. These are different models. [INFER]

Specifically, for prefix \(x\), let \(S(x)\) indicate that no absorbing error has occurred and let \(L\) be the remaining step count. Under the proposed hazard model, continuation validity is

\[
q(x)=S(x)\,\mathbb E[e^{-\lambda L}\mid x].
\]

The candidate replaces the conditional expectation with a function of mean remaining length. In general, \(\mathbb E[e^{-\lambda L}\mid x]\ne e^{-\lambda\mathbb E[L\mid x]}\): prefixes with equal mean remaining length can have different continuation validity because their remaining-length distributions differ. Consequently, residual sibling correlation after the proposed regression need not indicate route lock-in. [INFER]

Moreover, C-0106 (constant-hazard errors in submitted-proof inference steps) concerns the final proof, whereas forks can occur during thinking. An erroneous intermediate thought need not survive into the submitted proof. The candidate must establish the connection between these exposure units before applying the numerical correlation thresholds. The previous decision explicitly required this repair; the candidate acknowledges the assumption but does not resolve it. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml]

**The “origin swap” predictions do not follow from the mechanisms.** H3, early route lock-in, specifies different validity probabilities for different routes but does not specify route-dependent completion times. Routes can strongly determine validity while having identical completion-time distributions. In that case, prefixes from early and late finishers have equal continuation validity despite genuine lock-in. [INFER]

Conversely, under H2, thinking-length degradation, an early prefix can predict how long future continuations will run without already determining correctness. Prefixes from late finishers can then produce less-valid fresh continuations because those continuations also run longer. Inherited deficits therefore do not uniquely establish lock-in. A joint model of prefix, route, completion time and validity is needed; the proposed 8- and 15-percentage-point distinctions are stipulated rather than derived. [INFER]

These counterexamples invalidate the claim that the screen separates five mechanisms and leaves only lock-in unresolved. They do not invalidate collecting the screen as a descriptive pilot. [INFER]

**Mixedness agreement cannot falsify the broad artifact hypothesis.** H6 combines grading bias and omitted costs, but its proposed falsifier only examines mixedness and repeated-reading disagreement. Missing costs can reverse a utility comparison without changing either statistic. Systematic grading errors can also repeat consistently, and matching the scalar \(Q=\mathbb E[p_i(1-p_i)]\) does not establish accurate labels or unbiased arm comparisons. [INFER]

C-0110 (apparent proof-method gains caused by grading or accounting artifacts) already requires adjudication of the arm contrast and complete cost reconciliation. The candidate’s caveat acknowledges the broader problem but contradicts its own falsification rule. Retain the proposed tests as diagnostics for restricted grading mechanisms, not as rejection criteria for H6. [OBS:knowledge/claims.jsonl] [INFER]

### 2. Evidence problems

- **The citations exist and broadly support the reported findings.** [*Lost at the Beginning of Reasoning*, arXiv:2506.22058](https://arxiv.org/abs/2506.22058v3) reports first-step effects and reward-model-assisted sampling. It supports considering early-prefix mechanisms, but does not establish the candidate’s proof-specific correlation thresholds. [FACT:arXiv:2506.22058] [INFER]

- [*Don’t Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/abs/2505.17813) reports within-question associations between shorter chains and correctness. That association does not by itself identify the causal claim that additional thinking damages validity independently of prefix origin. The candidate should replace “the effect is documented” with a statement about the observed association. [FACT:arXiv:2505.17813] [INFER]

- **The proof-grader statistic needs its evaluation protocol.** [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621](https://arxiv.org/html/2506.21621v3) reports GPT-5 judgment accuracy of 90.8% using majority voting over five evaluations, versus 89.3% for one evaluation, on 292 test proofs. The candidate’s number is supported, but omitting the aggregation protocol obscures the comparison with its two-reading grader. [FACT:arXiv:2506.21621]

- **The local grader results have ledger-level provenance only in this bundle.** C-0111 (length-dependent offline-grader errors) records the cited agreement figures, but the underlying `host/PROOF.md` and verdict rows are not included. Describe these as ledger-reported observations, without implying that their underlying evaluations were independently audited here. [OBS:knowledge/claims.jsonl] [OBS:context/INDEX.md]

### 3. Fixable weaknesses

**Power estimates are planning illustrations, not executable gates.** The late-versus-early calculation explicitly ignores clustering, whereas the target is a weighted within-problem contrast. Total completion counts do not determine how many problems contribute both groups or the variance of their contrasts. Likewise, the proposed fork-family count uses an unvalidated correlation standard-error approximation for clustered binary siblings. Neither calculation establishes the required problem-clustered minimum detectable effect. Keep the warning about inadequate precision, but defer sample-size sufficiency to the registered estimator and clustering structure. [INFER]

**The low-mixedness conclusion exceeds its mathematical scope.** H5 concludes that “accuracy cannot be bought by reallocating attempts.” C-0109 (limited opportunity for two-attempt reselection) explicitly restricts its bound to two independent attempts from an unchanged generation distribution and a symmetric selector. It excludes changed budgets, changed generation distributions and allocation over more attempts. Restore those restrictions; low mixedness does not establish the broader impossibility claim. [OBS:knowledge/claims.jsonl] [INFER]

**The grader-noise example needs its assumptions attached.** The full mixedness identity is useful, but \(f(1-f)\) alone is not the total noise contribution; the prevalence-dependent term can offset it. Likewise, squaring the false-accept rate under an AND rule requires conditional independence between readings. Present these as sensitivity scenarios, not corrections guaranteed by repeated grading. [INFER]

**The preferred measurement lacks a concrete connection to method performance.** The screen can characterize completion and grading behavior, but its readouts do not themselves establish improved submitted-proof accuracy or utility. Carry forward explicit submission policies and measured baselines, reporting accuracy, total tokens, active-parameter tokens, and \(U=100\,acc-0.5\,ktok\). The previous synthesis contains policy comparisons that the candidate’s recommendation leaves implicit. [OBS:prev/synthesis.md] [INFER]

### 4. Unique value to preserve

- The fixed-exposure constant-hazard derivation provides a useful analytical reference, provided its assumptions remain explicit. [INFER]
- The warning that repeated grading and requiring two accepts do not automatically identify true mixedness should survive. [INFER]
- Fresh sibling continuations avoid reusing original outcomes conditioned on the mixed-problem selection event, although conclusions still concern the selected population. [INFER]
- The candidate usefully challenges the previous late-completion precision assumptions and consistently keeps answer-time judging outside the headline no-check setting. [OBS:candidate.md]

### 5. Clarity

The synthesis should distinguish thinking tokens, total generated tokens, submitted-proof tokens and annotated inference steps throughout. Those quantities currently change roles inside the mechanism comparisons. [OBS:candidate.md]

Define “exposure-adjusted correlation” as an estimator, including its conditioning variables and weighting; the raw sibling-correlation derivation does not automatically define that adjusted statistic. Specify whether equivalence margins concern a point estimate or an entire confidence interval. Finally, replace “0-GPU annotation” with a cost description that includes annotator effort or model tokens, since zero local GPU usage does not mean zero cost. [INFER]

```verdict
fatal:
  - "The proposed exposure adjustment does not identify route lock-in against variable-exposure constant-hazard errors."
  - "The origin-swap predictions do not follow from the stated mechanisms, invalidating the claimed discrimination."
  - "Mixedness agreement and repeated-reading agreement cannot falsify broad grading or cost-accounting artifacts."
fabrication_suspected: []
unique_value:
  - "The fixed-exposure constant-hazard sibling-correlation derivation is useful under explicit assumptions."
  - "Repeated grading and an AND acceptance rule do not automatically identify true mixedness."
  - "Fresh sibling continuations avoid reusing selection-conditioned original outcomes."
  - "The late-completion power calculation flags a precision risk without supplying a valid clustered gate."
```
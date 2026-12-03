I reviewed C-0102 (efficient natural-language proof generation without answer-time checking), the competing hypotheses, and the rejected diagnostic design. The supplied record establishes no fresh result for this thread, so none of the mechanisms is currently supported. [OBS:knowledge/claims.jsonl] [OBS:prev/decision.yaml] Six restricted models remain worth distinguishing; the cheapest useful next measurement is a fresh, fully logged coupled-cap screen with audited offline grading, while prefix branching still needs an identifiable exposure model. [INFER]

**Scope and interpretation**

All hypotheses concern hard natural-language proofs generated without answer-time judging. Offline grading measures outcomes and never feeds back into generation. These are proposed hypothesis repairs, not claim-status changes or an admitted experiment.

The mechanisms can coexist. A prediction is distinguishing only against the stated restrictions of competing models; no single correlation uniquely identifies a causal mechanism. In particular, positive sibling covariance does not establish early route lock-in, and a negative length–validity association does not establish that additional thinking causes errors. [INFER]

Let \(i\) index problems, \(V\) denote validity of a completed proof, \(T\) its natural completion position in generated tokens, \(H\) thinking tokens, and \(L\) submitted-proof tokens. At total-generation cap \(b\), define \(Y_b=V\mathbf1\{T\le b\}\), with missing complete submissions scored as failures under a frozen submission rule. Let \(K_b\) be all charged inference tokens in thousands, including input, discarded work and retries; then
\[
A(b)=E[Y_b],\qquad U(b)=100A(b)-0.5E[K_b].
\]
Accuracy, tokens and active-parameter-weighted tokens must accompany utility; valid outputs per token are not interchangeable with accuracy of the single submitted proof. [INFER]

**1. Completion censoring — C-0104 (valid proofs cut off by the generation cap)**

- **Mechanism.** Some attempts fail only because generation stops before submission. The restricted model assumes \(V\perp T\mid i\), giving \(A_i(b)=p_iF_i(b)\), where \(p_i=P(V=1\mid i)\) and \(F_i(b)=P(T\le b\mid i)\). [INFER]
- **Distinguishing quantitative prediction.** For two caps \(b_1<b_2\) on the same trajectories, define early and late completion probabilities \(e_i=P(T\le b_1\mid i)\) and \(\ell_i=P(b_1<T\le b_2\mid i)\), with corresponding validity rates \(p_{Ei},p_{Li}\). Pure censoring predicts
  \[
  p_{Li}-p_{Ei}=0,\qquad
  A_i(b_2)-A_i(b_1)=\ell_i p_{Ei}.
  \]
  This is an exact completion-adjusted prediction, rather than a prediction that accuracy merely increases with the cap. [INFER]
- **Falsifier.** A sufficiently precise, grading-robust within-problem late–early validity difference in either direction contradicts the independence assumption. An interval containing zero is inconclusive unless it also establishes equivalence within a prespecified practical margin. [INFER]
- **Evidence for/against.** The ledger identifies censoring as an unresolved concern but contains no fresh natural-language proof measurement for the target generator. Earlier formal-proof failures cannot establish independence of completion time and validity here. [OBS:knowledge/claims.jsonl]
- **Prior plausibility: medium.** Censoring is plausible, but independence of validity and completion time is a strong restriction. [SPEC]
- **Solution space if true.** Completion-aware resource allocation becomes relevant; the useful gain must still exceed its fully charged cost. [INFER]

**2. Persistent early route state — C-0105 (an early choice constrains later proof success)**

- **Mechanism.** An early prefix commits to a promising or unpromising route before containing an explicit material error. Independent continuations inherit that route, so their success probabilities differ across otherwise comparable prefixes. [SPEC]
- **Distinguishing quantitative prediction.** For error-free parent prefixes with the same prospectively defined remaining exposure, let \(Z\sim\mathrm{Bernoulli}(\pi_i)\) and let suffix validity probabilities be \(q_{i1}\) and \(q_{i0}\). Conditional independence of sibling suffixes then gives
  \[
  \operatorname{Cov}(V_1,V_2\mid i,\text{controlled exposure})
  =\pi_i(1-\pi_i)(q_{i1}-q_{i0})^2.
  \]
  The restricted homogeneous local-error model predicts zero residual covariance under those same conditions. The distinguishing prediction is therefore **excess covariance after exposure and existing-error control**, not raw sibling covariance. [INFER]
- **Falsifier.** With adequate precision, residual covariance below a preregistered meaningful minimum contradicts a materially strong route effect. Covariance explained by existing prefix errors or remaining exposure contradicts the proposed interpretation, even when raw covariance is positive. [INFER]
- **Evidence for/against.** [*Lost at the Beginning of Reasoning*, arXiv:2506.22058](https://arxiv.org/abs/2506.22058) reports strong first-step effects and uses a reward model to select beginnings; it does not establish error-free route lock-in for no-check natural-language proofs. [FACT:arXiv:2506.22058] The previous review demonstrated that variable remaining exposure can produce positive sibling covariance without an early route variable. [OBS:prev/synthesis.md]
- **Prior plausibility: medium.** The mechanism is plausible, but the available proposed statistic is confounded. [SPEC]
- **Solution space if true.** Generation control before route commitment becomes relevant, provided deployable signals do not judge candidate correctness. [INFER]

**Identification limitation.** Matching on realized suffix length is not a sufficient repair: length is generated after the fork and can depend on errors and stopping. A later branching registration needs prospective exposure control or a justified joint model of exposure, completion and validity. Without that, the experiment estimates prefix predictiveness, not this mechanism. [INFER]

**3. Homogeneous local error accumulation — C-0106 (each necessary inference introduces comparable risk)**

- **Mechanism.** Invalidity accumulates through local unsupported inferences, without a persistent prefix-specific quality state. Under a fixed annotation unit and constant conditional error probability \(\epsilon_i\), survival through \(m\) inference opportunities is
  \[
  S_i(m)=(1-\epsilon_i)^m=e^{-\lambda_i m},
  \quad \lambda_i=-\log(1-\epsilon_i).
  \]
  This is a model of inference exposure, not token length. [INFER]
- **Distinguishing quantitative prediction.** The model implies the memoryless identity
  \[
  \frac{S_i(m+d)}{S_i(m)}=S_i(d),
  \]
  together with constant first-error hazard and zero residual sibling covariance after error-free prefixes at controlled exposure. A persistent mixture of prefix quality generally violates this joint signature. [INFER]
- **Falsifier.** A held-out survival curve that systematically violates the calibrated constant-hazard prediction, or residual prefix dependence under valid exposure control, contradicts the restricted model. Annotation disagreement or informative stopping that cannot be modelled makes this test unidentified, rather than falsified. [INFER]
- **Evidence for/against.** The historical proof record motivates examining the first material error because subsequent errors can cascade; it does not establish constant hazard on natural-language proofs. [OBS:CHARTER.md] The previous synthesis correctly requires valid proofs to enter the risk set and treats them as censored at completion. [OBS:prev/synthesis.md]
- **Prior plausibility: low to medium.** Local errors are plausible; equal hazard across substantive inference steps is a demanding simplification. [SPEC]
- **Solution space if true.** Reducing necessary inference exposure while preserving complete justification becomes relevant. [INFER]

**Identification limitation.** Regressing validity on the final annotated step count alone is insufficient. That count may itself change after an error, and completion can censor the error process informatively. The exponential model requires an explicit exposure and stopping assumption before its parameters receive a mechanistic interpretation. [INFER]

**4. Unproductive thinking tail — C-0107 (thinking-related waste), separated from C-0120 (lower validity of late completions)**

- **Mechanism.** Among comparable attempts, additional thinking increasingly occurs in unsuccessful searches, independently of how long the submitted proof is. This is a predictive mechanism hypothesis; an observational association does not establish that extra thinking damages a proof. [SPEC]
- **Distinguishing quantitative prediction.** A restricted model for completed attempts is
  \[
  P(V=1\mid i,x,H=h,M=m)
  =q_i(x)e^{-\gamma_i(h-h_0)},\qquad \gamma_i>0,
  \]
  for \(h\ge h_0\), where \(x\) describes the fixed prefix and \(M\) is annotated inference exposure. It predicts a validity ratio \(e^{-\gamma_i d}\) for \(d\) additional thinking tokens, with no remaining \(M\)-dependence under this pure model. The pure local-error model instead predicts an exposure effect \(e^{-\lambda_i\Delta m}\); pure route lock-in predicts no further thinking-length effect after route and exposure are controlled. These are conditional restrictions, not automatically identifiable regressions. [INFER]
- **Falsifier.** A well-powered held-out comparison establishing a negligible thinking-length effect at fixed exposure contradicts this restricted version. A submitted-proof exposure effect with no thinking effect favors local-error accumulation instead. Failure to observe the required conditioning variables leaves the mechanisms unresolved. [INFER]
- **Evidence for/against.** [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*, arXiv:2505.17813](https://arxiv.org/abs/2505.17813) reports within-question advantages for shorter chains on its reasoning tasks. That evidence does not establish full-proof validity or the conditional model above. [FACT:arXiv:2505.17813] The previous review also established that higher yield per token can coexist with equal early and late validity. [OBS:prev/synthesis.md]
- **Prior plausibility: medium for a predictive association; low for a causal interpretation.** Related evidence exists, but transfer and confounding remain unresolved. [SPEC]
- **Solution space if true.** Thinking-budget allocation becomes relevant, separately from shortening submitted proofs. [INFER]

**Necessary endpoint repair.** A total-token cap measures completion censoring. It does not directly implement a thinking-token intervention. The screen should record both channels and report total-cap effects separately from thinking-specific associations. C-0107’s yield inequality and C-0120’s late-validity gap remain different predictions. [INFER]

**5. Limited two-attempt opportunity — C-0109 (low within-problem variability in validity)**

- **Mechanism.** Under an unchanged generation distribution, most problems rarely change validity outcome between independent attempts. This limits the opportunity for a rule that chooses between two attempts, regardless of its sophistication. [SPEC]
- **Distinguishing quantitative prediction.** Let
  \[
  Q=E_i[p_i(1-p_i)].
  \]
  Independent attempts disagree in validity with probability \(2Q\). For a symmetric selector with common correctness probability \(r\) on discordant pairs,
  \[
  \Delta A=Q(2r-1),\qquad
  \Delta U=100Q(2r-1)-0.5E[K_{\rm extra}].
  \]
  The ledger’s provisional \(Q\le0.04\) hypothesis therefore bounds even perfect two-attempt selection by four accuracy percentage points before additional cost; this is an algebraic ceiling, not a measurement. [INFER]
- **Falsifier.** The existing contrast—true \(Q\ge0.08\), with a problem-clustered lower confidence bound above \(0.04\)—contradicts the low-opportunity hypothesis on the tested population. Recorded-label mixedness alone cannot do so without sufficient grading calibration. [OBS:knowledge/claims.jsonl] [INFER]
- **Evidence for/against.** The ledger reports 28 mixed problems among 60 in one historical o4-mini proof panel, but the attempt count and independence provenance are unspecified. This weighs against the subsidiary low-mixed-problem prediction without determining \(Q\) for the target generator. [OBS:knowledge/claims.jsonl]
- **Prior plausibility: low to medium.** Strong difficulty heterogeneity is plausible, but the supplied historical observation does not favor the strongest polarization claim. [SPEC]
- **Solution space if true.** Changing the generation distribution becomes more relevant than unchanged-distribution two-attempt reselection; the bound says nothing about the benefit of such changes. [INFER]

For \(m\) independent attempts with \(S_i\) valid outputs,
\[
\widehat Q_i=\frac{S_i(m-S_i)}{m(m-1)}
\]
is unbiased for \(p_i(1-p_i)\). Using grader labels makes it an estimator of recorded-label opportunity under the corresponding independence assumptions. No beta-binomial shape fit or claim about exactly unsolvable problems is needed. [INFER] This avoids reviving G-0005, the graveyard entry for an unidentified zero-success component. [OBS:knowledge/graveyard.jsonl]

**6. Evaluation or accounting artifacts — C-0110 (an apparent efficiency advantage without better true performance)**

- **Mechanism.** Grading errors depend on the arm’s output distribution, or costs are omitted unequally. An apparent advantage can then arise without improved true proof validity or complete-cost utility. [SPEC]
- **Distinguishing quantitative prediction.** For arm \(a\), let \(B_a=p'_a-p_a\) be grading bias and \(m_a=K_a-K'_a\) omitted mean cost in thousands of tokens. For two arms,
  \[
  \Delta U_{\rm recorded}-\Delta U_{\rm true}
  =100(B_a-B_b)+0.5(m_a-m_b).
  \]
  The artifact-only explanation predicts that correcting labels and accounting on unchanged outputs removes the apparent advantage. This is a measurement intervention; the generation mechanisms do not require such a correction effect. [INFER]
- **Falsifier.** An advantage that remains materially positive after rubric-aligned adjudication, complete cost reconciliation and propagated uncertainty contradicts the artifact-only explanation for that contrast. Agreement on mixedness, or absence of length-dependent false accepts, does not test the full claim. [INFER]
- **Evidence for/against.** The project ledger records earlier grading and specification failures, making this a substantive alternative. [OBS:knowledge/claims.jsonl] [*The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs*, arXiv:2506.21621](https://arxiv.org/abs/2506.21621) distinguishes final-answer correctness from full-proof validity. [FACT:arXiv:2506.21621] [*Reliable Fine-Grained Evaluation of Natural Language Math Proofs*, arXiv:2510.13888](https://arxiv.org/abs/2510.13888) studies expert-calibrated proof scoring, but its scoring results do not certify binary validity labels for this generator. [FACT:arXiv:2510.13888]
- **Prior plausibility: high as a threat, unknown as an explanation of a future gain.** No target-thread gain has yet been established to explain. [SPEC] [OBS:prev/decision.yaml]
- **Solution space if true.** A corrected evaluation establishes which generation improvements are real; the correction itself is not the intended methods contribution. [INFER]

**Discrimination table**

The cells describe predictions of the restricted models above. “Unrestricted” means the hypothesis supplies no distinguishing prediction for that measurement. [INFER]

| Hypothesis | Coupled-cap late–early validity | Error-free prefix forks with controlled exposure | Thinking versus inference exposure | Independent-attempt mixedness | Label and cost reconciliation |
|---|---|---|---|---|---|
| Completion censoring | The gap is zero. | Unrestricted. | Validity is independent of completion position. | Unrestricted. | The zero-gap prediction survives correction. |
| Early route state | Either sign is possible if routes differ in duration. | Residual covariance is positive under the nondegenerate route model. | Prefix effects remain after exposure control. | Unrestricted. | The prefix effect survives correction. |
| Local error accumulation | The gap follows differences in inference exposure. | Residual covariance is zero under the homogeneous model. | Survival is exponential in inference steps with constant hazard. | Unrestricted. | The survival law survives correction. |
| Unproductive thinking tail | The gap is negative when late completion entails more thinking at comparable exposure. | Covariance alone is not diagnostic. | Validity falls with thinking at fixed prefix and inference exposure. | Unrestricted. | The thinking association survives correction. |
| Limited two-attempt opportunity | Unrestricted. | Unrestricted. | Unrestricted. | True \(Q\le0.04\) under the provisional claim. | Calibration preserves the low-\(Q\) conclusion. |
| Evaluation/accounting artifacts | Recorded and corrected gaps can differ. | Correlated grading errors can mimic covariance. | Recorded slopes can change after correction. | Recorded \(Q'\) can differ from true \(Q\). | Correction accounts for the apparent arm advantage. |

**Highest-value next measurement**

My single choice is the **completion-adjusted validity contrast from fresh coupled trajectories**, with offline grading audited before interpretation. This is a qualitative information-per-GPU-hour ranking; throughput and grading cost are not available, so a numerical efficiency ranking would be invented. [INFER]

A useful primary contrast is
\[
W=E_i\!\left[e_i\ell_i(p_{Li}-p_{Ei})\right].
\]
Unlike a mean restricted to problems with observed early and late successes, this defines an endpoint over the frozen problem population. Pure censoring predicts \(W=0\); worse late completions predict \(W<0\) where both completion strata have positive probability. [INFER]

It also admits an estimator without estimating per-problem validity ratios. Let \(E_{ij}\) and \(L_{ij}\) indicate early and late completion of attempt \(j\). For \(m\) independent attempts,
\[
\widehat W_i=
\frac{1}{m(m-1)}
\sum_{j\ne k}
\left[L_{ij}V_{ij}E_{ik}-E_{ij}V_{ij}L_{ik}\right].
\]
Its expectation is \(e_i\ell_i(p_{Li}-p_{Ei})\); products are evaluated across distinct attempts. Sparse early or late completion reduces sensitivity, which must enter the power calculation. [INFER]

The same trajectories can supply secondary recorded mixedness, channel-specific lengths, accuracy and fully charged costs. They cannot by themselves resolve route lock-in versus local errors. [INFER]

Before execution, the next design should resolve these concrete points:

- **Freeze population and endpoint.** Use one declared problem population, generator and rubric. The earlier proposed caps of 16,000 and 48,000 generated tokens are design candidates, not validated settings; changing the population to meet a budget requires a new power calculation. [OBS:prev/synthesis.md]
- **Verify coupling and provenance.** Resume exact prefixes without prompt or decoding changes, and retain token IDs, available logits or log probabilities, channel boundaries, finish reasons, truncation, retries and session lineage. A continuation is part of one trajectory, not a new independent seed.
- **Audit grading.** Check specification and rubric alignment, and sample both grader disagreements and agreements. A sole model adjudicator does not provide independent ground truth; unresolved grading uncertainty must remain in the result.
- **Compute power before the inferential run.** For the paired problem-level contrast \(D_i\), use
  \[
  \mathrm{MDE}\approx2.80\,s_D/\sqrt n
  \]
  with problem-clustered resampling. The plausible effect for \(W\) must include early and late completion probabilities; it cannot inherit a 15-percentage-point conditional validity threshold unchanged. Neither \(s_D\) nor that plausible weighted effect is presently known. [INFER]
- **Keep economic and mechanistic endpoints separate.** Report each cap’s single-submission accuracy, total tokens, active-parameter-weighted tokens and \(U\), alongside measured relevant baselines. A favorable yield ratio alone establishes neither a useful submission policy nor superiority over the baseline frontier. [INFER]

Execution failure is **infeasible**; a sufficiently precise contradiction is **falsified**; an executed comparison with inadequate precision is **imprecise**. Pilot results do not promote ledger claims.

```brief
The supplied record contains no fresh result establishing how to make our model’s natural-language proofs more accurate per token. Six explanations remain plausible: completion cutoffs, early route choices, accumulating inference errors, unproductive thinking, limited variation between attempts, and grading or accounting artifacts.

The main progress is mathematical clarification, not experimental evidence. Correlated continuations do not prove route lock-in, and better valid-proof yield per token does not imply that late proofs are less valid.

We do not know yet which mechanism matters. The cheapest useful next measurement is a fresh comparison of early and late completions from the same trajectories, with complete token accounting and audited offline grading. Prefix branching should wait until remaining inference exposure can be handled convincingly. Before running the comparison, Claude must establish instrument feasibility and compute whether the plausible effect is detectable.
```

```vote
next: S1
focus: [C-0102, C-0104, C-0105, C-0106, C-0107, C-0109, C-0110]
reason: "Prepare one fresh coupled-cap pilot for C-0102, the question of efficient no-check natural-language proof generation. The completion-adjusted validity endpoint separates pure censoring from completion-related quality differences without claiming to identify their cause. Compute power, audit grading, and reconcile costs before interpreting results. Keep prefix branching deferred until remaining inference exposure is identifiable."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The previous fresh-screen design remains unapproved; its endpoint, grading sequence, population and power calculation must be made consistent before execution."
  - "The prefix-branching design cannot identify early route lock-in while remaining inference exposure and existing prefix errors are uncontrolled."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```
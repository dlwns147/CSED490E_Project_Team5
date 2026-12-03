I reviewed the proposed Qwen3-4B training and continuation pilots against the retained experiment records. Neither is ready for queue admission: the forced-answer intervention has an execution defect, several mechanism interpretations exceed what the measurements identify, and the power calculations do not cover the registered decisions. These are design objections, not evidence that the hypotheses are false. [INFER]

### C-0124 — Finish-only reward preserves finished-attempt precision

The decomposition
\[
\Delta A_x=\pi_{0x}\Delta f_x+f_{1x}\Delta\pi_x
\]
is valid when correctness implies a finished submission. However, the draft estimates its precision term only on problems with an observed frozen finisher, while its applicability thresholds and prediction bands use finish-rate changes without consistently specifying that same population. Comparing quantities from different populations breaks the proposed test. [OBS:draft.md] [INFER]

**Counter-proposal:** Freeze the eligible problem set from the baseline data and calculate \(D\), \(\overline{\Delta f}\), prediction bands, and uncertainty on that identical set with identical problem weights. Report whole-panel accuracy, tokens, and utility separately. Call the complementary set “zero observed frozen finishers,” not “all-capped”: normal but unparsed attempts also have \(F=0\). Finite samples with no finishers do not establish a population finish probability of zero. [INFER]

The proposed “new-finisher length density”
\[
\frac{f_1p_1(t)-f_0p_0(t)}{\Delta f}
\]
can be negative and does not identify which updated trajectories would previously have failed to finish. Independent frozen and trained samples do not supply that counterfactual pairing. The previous synthesis explicitly acknowledged this identification problem for the accuracy-to-finish-change ratio. [OBS:prev/synthesis.md] [INFER]

**Counter-proposal:** Report this quantity, if retained, as a **signed change in finished-length mass**, without a new-finisher interpretation. Test the observable conditional length distributions directly; treat agreement with completion transfer as consistency with a distributional model, not identification of transferred trajectories. [INFER]

### C-0125 — Efficiency training learns premature forced answering

**The forced-answer baseline is implemented incorrectly in the preregistration.** At the 16,384-token grid point, the rule “if \(L\le t\), reuse the outcome” also retains capped attempts unchanged. For attempts whose thinking has already closed but whose answer is still being generated, cutting at \(\min(t,\text{closing position})\) discards an existing answer prefix. Neither operation implements the stated intervention. [OBS:draft.md] [INFER]

**Counter-proposal:** Specify the following state-based behavior:

- Reuse an outcome only when generation actually terminated naturally by the cut.
- If thinking is still open, retain the exact prefix through the cut, append the registered closing tokens, and generate the answer.
- If thinking has already closed, preserve the answer prefix and continue under a fixed answer-budget rule.
- Treat a cap stop as eligible for intervention, including at the final grid point.

Add fixtures for each branch and retain injected tokens, finish reasons, answer truncation, and complete costs. Budget forcing itself is established in *s1: Simple test-time scaling*, arXiv:2501.19393; that paper does not validate this draft’s particular branching logic. [FACT:arXiv:2501.19393] [Source](https://arxiv.org/abs/2501.19393)

The predicted population also changes between the hypothesis and the experiment: the claim refers to originally capped trajectories, while the proposed curve includes every trajectory still thinking at the cut, including trajectories that would naturally finish later. Substituting pooled precision when a problem lacks eligible prefixes introduces another unregistered exchangeability assumption. Moreover, forced-answer **accuracy** is not finished-answer **precision** when the forced answer can itself truncate or fail to parse. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

**Counter-proposal:** Keep the deployable budget-forcing curve on all attempts, but estimate the mechanism predictor separately on originally capped prefixes. Report forced completion probability and correctness conditional on forced completion separately. Do not replace missing problem-specific predictors with a pooled value; use bounds or declare that component unidentifiable. Freeze interpolation and out-of-grid behavior before training. [INFER]

The claimed separation condition based on an ordinary pooled precision gap is insufficient. With consistent weights, define
\[
m=\overline{\Delta f},\qquad
d=\overline{(\pi_{\mathrm{forced},x}-\pi_{0x})\Delta f_x}.
\]
The proposed bands are disjoint only when \(|d|>0.25m\), for \(m>0\). An unweighted precision difference need not satisfy this condition because finish-rate changes vary across problems and can have different signs. [INFER]

**Counter-proposal:** Assess separation using the weighted predictions and jointly propagate uncertainty in \(D\), \(d\), \(m\), and the estimated stopping position. If precise results exclude both bands, report failure of both registered approximations; reserve “imprecise” for uncertainty that prevents discrimination. [INFER]

### C-0126 — Shortness changes precision among finished attempts

The full reward shuffle tests dependence on the complete trajectory–reward association. It does not isolate shortness beyond termination. Comparing finish-only reward with finish-times-shortness also changes the reward magnitude assigned to finishers. The previous synthesis retained a within-termination-stratum shuffle for this specific reason, but the draft drops it. [OBS:prev/synthesis.md] [OBS:draft.md] [INFER]

**Counter-proposal:** For the three requested targets, use finish-only, finish-times-shortness, and **finish-times-shortness shuffled within completion strata**, with matched training schedules and independent training seeds. This preserves the realized completion-stratum reward distributions while removing the within-stratum length association. Defer C-0128 (token change under a full reward shuffle) if retaining its separate control exceeds the budget. [INFER]

The local model predicts a derivative of **conditional mean length**, whereas the power gate and principal prediction concern **medians**. A negative mean derivative does not guarantee a strict median decrease. The sign prediction also requires the same problem weights for baseline conditional covariances and updated precision changes; a pooled covariance or completion-weighted covariance is not interchangeable with an equally weighted mean conditional precision change. [INFER]

**Counter-proposal:** Make conditional mean length the model-linked primary endpoint, keep quantiles descriptive, and explicitly match covariance and outcome weights on a frozen eligible population. Describe exponential reweighting as an approximation to the parameter update and register a local-update validity criterion before treating its failure as a mechanism falsification. [INFER]

The optimizer controls remain worthwhile: *Understanding R1-Zero-Like Training: A Critical Perspective*, arXiv:2503.20783, identifies a GRPO length bias, while *Spurious Rewards: Rethinking Training Signals in RLVR*, arXiv:2506.10947, documents effects of uninformative rewards and clipping. Neither establishes the magnitude of those effects for this Qwen3-4B setup. [FACT:arXiv:2503.20783] [FACT:arXiv:2506.10947] [Sources](https://arxiv.org/abs/2503.20783), [Spurious Rewards](https://arxiv.org/abs/2506.10947)

### Shared admission issues and concrete repairs

**The draft’s evidence snapshot is stale.** The retained calibration report contains 80 attempts across 10 problems and 9 clusters, rather than only the ten single-attempt dry-run rows. It records passing calibration gates, but that does not establish an audited completed experiment. Its projected cluster count is 42, whereas the draft uses 41 competition-source clusters. The job record also assigns zero GPUs to the calibration generation job, so it cannot directly certify GPU-hour accounting. [OBS:experiment/results/calibration.json] [OBS:experiment/results/jobs.jsonl]

**Counter-proposal:** Have Claude reconcile the calibration, execution provenance, cluster key, and grader-audit status before completing either registration. Preserve the historical dry-run observation separately. Do not reuse the calibration’s covariance power result as evidence of power for training endpoints. [INFER]

**The simulation does not generate all required endpoints.** Simulating only finish probability and finished precision supplies no length distribution for token or median-length power. The arbitrary 1.25 multiplier does not estimate between-training-run variation, and the registered gates test individual changes rather than all required equivalence bands, arm contrasts, and ratios. [OBS:draft.md] [INFER]

**Counter-proposal:** Simulate complete problem-group records, preserving lengths and completion states, and explicitly model training-run variation through a preregistered sensitivity analysis. Resample whole training runs across their problem panels. Calculate power for the actual joint decision inequalities, including uncertainty in the frozen predictor. A gate for detecting a nonzero effect must not substitute for power to establish equivalence. [INFER]

**Execution and budget are not yet demonstrated.** The step-count formula omits the explicitly charged baseline-shortfall cost and substitutes a fixed reserve for measured setup and failure costs. The draft has no retained training dry run demonstrating the proposed rollout batch, backward pass, adapter serving, or projected total GPU-hours. Its “two minibatch updates” also leaves rollout reuse and reward-permutation timing ambiguous. [OBS:draft.md]

**Counter-proposal:** Supply one executable configuration and retained dry-run report. Freeze minibatch composition, optimizer-step count, old-policy log-probabilities, and whether shuffled rewards remain fixed during rollout reuse. Replace the requirement that individual trajectory log-probabilities move in their advantage direction with a known-answer gradient fixture; shared parameters need not satisfy that per-trajectory sign requirement. Compute costs from measured batch execution, including every prerequisite, and retain the 16 GPU-hour cap unless a computed detectable effect justifies the exception. [INFER]

### Companion continuation pilot

C-0129 (low correct-completion yield from continuing capped frozen attempts) remains a useful narrow question. However, Bernoulli variance maximization per attempt does not bound variance under arbitrary within-source dependence. The decision must also include uncertainty in the baseline finished precision. Finally, low frozen continuation yield does not imply that training gains mainly tokens rather than accuracy. [OBS:draft.md] [INFER]

**Counter-proposal:** Gate and analyze the joint contrasts \(q-0.5\pi_0\) and \(q-0.8\pi_0\), where \(q\) is correct-completion yield, using paired source-cluster resampling and an explicit dependence sensitivity analysis. Restrict conclusions to the frozen checkpoint and continuation budget. Decouple the non-thinking baseline from this gate so an uninformative continuation test cannot cancel a useful baseline measurement. [INFER]

C-0103 (unseen-family accuracy loss) and C-0127 (performance beyond the frozen policy class) remain deferred; the proposed training-panel evaluation cannot resolve either claim. No strong ledger status change is justified. [OBS:draft.md] [INFER]

```verdict
pass: false
issues:
  - issue: "Blocking: C-0124, finish-only precision preservation, uses inconsistently scoped populations and interprets a signed distribution difference as identifiable newly finishing trajectories."
    counter_proposal: "Freeze one baseline-eligible problem set and use identical weights for the precision term, finish-rate change, and prediction bands. Report zero observed finishers separately and replace new-finisher density claims with observable conditional distributions or explicitly signed mass differences."
  - issue: "Blocking: C-0125, premature forced answering, has incorrect intervention branches and mismatched predictor populations."
    counter_proposal: "Reuse only naturally terminated attempts, force still-thinking prefixes including cap stops, and preserve already generated answer prefixes. Separate the deployable budget curve from originally capped-prefix mechanism estimates, distinguish forced completion from conditional precision, and remove pooled substitutions for missing problem-specific predictors."
  - issue: "Blocking: The completion-transfer and forced-answer separation gate ignores finish-change weights and uncertainty in the prediction bands."
    counter_proposal: "Evaluate the weighted band separation using the same population as the precision endpoint. Jointly propagate uncertainty in finish changes, forced precision, and stopping position. Distinguish precise rejection of both models from imprecision."
  - issue: "Blocking: C-0126, shortness-driven precision reordering, lacks the control that isolates shortness beyond termination and tests medians using a conditional-mean derivative."
    counter_proposal: "Prioritize finish-only, real shortness, and completion-stratified shuffled shortness arms. Use conditional mean length as the model-linked endpoint, align problem weights for covariance and precision changes, and preregister the local-update approximation criterion."
  - issue: "Blocking: The draft overlooks retained calibration data and has unresolved clustering and GPU-accounting provenance."
    counter_proposal: "Reconcile the retained calibration report, manifest cluster keys, execution records, and grader audit before admission. Separate historical dry-run observations from calibration and compute endpoint-specific planning quantities from the reconciled records."
  - issue: "Blocking: The proposed power simulation omits length distributions and defensible training-run variation, and does not test the actual joint decision rules."
    counter_proposal: "Simulate complete clustered records with explicit training-run variance sensitivity, resample whole trained models across problems, and gate the registered equivalence and arm-contrast decisions rather than isolated nonzero effects."
  - issue: "Blocking: The training configuration and total budget are not demonstrated by a retained dry run."
    counter_proposal: "Provide executable configuration and dry-run evidence for rollout, update, and adapter serving; freeze minibatch and reward-reuse semantics; use a known-answer gradient fixture; include prerequisite and failure costs in the step-count calculation; retain the default cap unless computed power justifies an exception."
  - issue: "Blocking for the companion pilot: Continuation power omits cluster dependence and baseline-precision uncertainty, while the interpretation exceeds frozen-policy evidence."
    counter_proposal: "Analyze joint yield-minus-baseline contrasts with source clustering and dependence sensitivity, restrict conclusions to the frozen continuation policy, and give the non-thinking baseline an independent execution gate."
endorse: []
```
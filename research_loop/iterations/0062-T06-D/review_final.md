I reviewed the proposed pilots against E-0102 (the frozen Qwen3-4B capability and reward screen), its retained calibration, and the claim ledger. The added shuffle control and explicit budget limits improve the design, but the training pilot still has biased or changing estimands, and neither pilot has a fully specified power calculation. I would not queue the designs unchanged; the findings below are mathematical and documentary review, with no new measurements. [OBS:draft.md] [OBS:experiment/results/calibration.json] [INFER]

### C-0126 — Shortness reward reorders precision among finished attempts

**Major: the precision contrast does not consistently use its registered population.** The draft promises equal weighting over \(E_\pi\), the problems with at least two frozen finishers, but defines precision change using problems with finishers in both samples. Updated completion is affected by the reward, so this rule can select different problems for the real-shortness and shuffled-shortness arms. Their difference can then reflect population composition rather than precision reordering. [OBS:draft.md] [INFER]

**Counter-proposal:** Freeze \(E_\pi\) once and use it for both arms. For any problem with no updated finisher, retain its weight and bound its conditional precision in \([0,1]\); do not delete it. Propagate those bounds through the contrast and declare the precision prediction unresolved when they prevent a verdict. Apply an explicit missing-completion rule to conditional length as well. Keep whole-panel accuracy and tokens as directly estimable outcomes. [INFER]

**Major: effective sample size does not establish the proposed mathematical regime.** The covariance prediction follows from exponential reweighting by shortness. A small shared-parameter update need not follow that direction. High importance-weight effective sample size establishes overlap on the sampled trajectories, not alignment with the shortness reward. [INFER]

For an actual parameter direction \(v\), define
\[
h_v(\tau,x)=v^\top\nabla_\theta\log p_\theta(\tau\mid x).
\]
The conditional first-order prediction is
\[
\left.\frac{d\pi_x}{d\epsilon}\right|_0
=\operatorname{Cov}(Y,h_v\mid F=1,x),
\]
which reduces to the shortness covariance only under an additional alignment assumption. [INFER]

**Counter-proposal:** Keep the shortness-covariance sign as the hypothesis being tested, but describe the effective sample size threshold only as an overlap diagnostic. If the experiment claims a quantitative prediction for the actual optimizer, have Claude register the update-direction prediction and its approximation tolerance before counted training. Any importance ratios must also specify whether they refer to the actual temperature/top-p/top-k sampling distribution or to an explicitly approximate model distribution. [INFER]

The within-finisher shuffle is a useful control for reward–trajectory association. Deferring the separate full-shuffle drift experiment is reasonable; that deferral is not a blocker. [INFER]

### C-0124 — Finish-only reward transfers mass at base precision

**Major: the selection-bias correction has the wrong direction and is not identified as specified.** Let \(K\sim\mathrm{Binomial}(n,f)\) count frozen finishers. Selecting problems with \(K>0\) gives
\[
\mathbb E[K/n\mid K>0]=\frac{f}{1-(1-f)^n}>f.
\]
For an independent unchanged-policy evaluation,
\[
\mathbb E[\widehat f_1-\widehat f_0\mid K>0]
=-\frac{f(1-f)^n}{1-(1-f)^n}<0.
\]
Thus selection biases the measured finish-rate change downward, contrary to the draft’s positive-bias statement. A “simulated null correction” also requires unknown per-problem finish probabilities; resampling the selected observations does not identify those probabilities. [OBS:draft.md] [INFER]

**Counter-proposal:** Use E-0102 solely to freeze eligibility. Generate an independent frozen-policy evaluation on the selected problems and compare updated finish rates against that evaluation. Charge the additional sampling and recompute power. If the budget cannot accommodate independent estimation, retain the selected-sample contrast as descriptive and remove population-level mechanism verdicts based on its corrected denominator. [INFER]

The draft also changes the ledger’s finished-length prediction from per-problem quantiles to a conditional mean, then omits the length condition from the principal verdict rule. Passing the precision condition alone does not establish the full registered claim. **Fix:** either test the original length prediction or explicitly register a narrower precision-only test whose conclusion leaves length preservation unresolved. [OBS:knowledge/claims.jsonl] [OBS:draft.md]

Finally, zero *observed* frozen finishers does not imply zero advantage in future rollout groups. Restricting training to the eligible set is a legitimate selected-population design, but the rationale should be “observed completion eligibility,” not that excluded problems cannot provide gradients. [INFER]

### C-0125 — Efficiency training learns premature forced answering

**Major: the predictor mixes the end of thinking with the end of the complete response.** The draft defines the forcing cut using updated median finished length, which includes the final answer. The proposed mechanism concerns when thinking closes. On constructive tasks, answer length can contribute substantially to total length, so these are different intervention positions. [OBS:draft.md] [INFER]

**Counter-proposal:** Define the mechanism predictor using the updated thinking-close token position. Specify its aggregation across problems and training runs, and re-estimate it inside resampling. Keep total finished length as a separate cost endpoint. Register an explicit out-of-grid outcome rather than extrapolating the forcing curve. [INFER]

The prediction also needs an executable rule for negative per-problem finish-rate changes. Its interpretation as transferring additional finishing mass is not automatic when some problems lose completion probability. **Fix:** either register the formula as a signed descriptive approximation, with interval bounds propagated according to each coefficient’s sign, or state the additional monotonicity assumption and how violations are reported. Neither interpretation should identify individual “new finishers.” [INFER]

### Shared power and execution requirements

**Major: the training power gate is a specification outline, not yet an executable calculation.** It leaves unspecified how the planted aggregate finish-rate increase is allocated across problems, how the forcing position is generated before training, and how the shortness/shuffle worlds generate the registered precision and length contrasts. Empirical exponential tilting cannot create an unobserved completion state in a problem’s sample. Run-to-run variation is modeled only through finishing odds, although precision and length are also primary outcomes. Different implementations could therefore produce different admission decisions. [OBS:draft.md] [INFER]

**Counter-proposal:** Before admission, Claude should retain one deterministic simulator defining those distributions, handling unsupported states and missing precision, and applying the exact final decision table. Include boundary and null worlds, uncertainty in both arms, and the chosen cost rung. Report endpoint-specific minimum detectable effects alongside simulated verdict probabilities. Undefined or unsupported planted worlds must fail the gate rather than receive silently imputed outcomes. [INFER]

**Major: the dry run and budget enforcement remain future promises.** The draft says a training dry run cannot exist before design lock, but an excluded engineering run can validate rollout, update, adapter serving, and accounting without contributing scientific evidence. The supplied pre-flight specifically flags unresolved cumulative-budget enforcement in E-0102. A projected cost ladder alone does not repair that execution risk. [OBS:draft.md] [OBS:experiment/results/preflight_codex.md]

**Counter-proposal:** Retain the bounded engineering cycle before queue admission, with its outputs excluded from hypothesis testing. Freeze executable entry points, configuration, and resource accounting; enforce cumulative GPU-hours across parallel jobs, prerequisites, failures, and cleanup. Complete the reconciliation before additional generation. The supplied model/tokenizer hash files are useful evidence already present, but their association with the calibration execution still needs reconciliation. [OBS:experiment/results/model_provenance.txt] [OBS:experiment/results/model_sha256_ref.txt] [INFER]

### Companion pilot — C-0129, low correct-completion yield after continuation

**Major: the proposed continuation power calculation requires outcomes that have not been observed.** Frozen capped-attempt records contain no continuation yield, so their bootstrap cannot by itself estimate the variance of the continuation-yield contrast. Specifying an intraclass-correlation grid does not supply the missing outcome distribution. [OBS:draft.md] [INFER]

**Counter-proposal:** Use an explicit prospective clustered binary-outcome model over a registered yield grid, jointly propagating uncertainty in frozen finished precision. Alternatively, use conservative variance bounds. State whether yield and precision are attempt-weighted or problem-weighted; if precision is pooled over observed finishers, distinguish that estimand from an equally weighted average of per-problem precision with missing values. [INFER]

Keep the non-thinking baseline independently executable after instrumentation and grading checks. Make reconciliation a shared prerequisite artifact rather than a dependency on successful training. This preserves a useful measured accuracy–tokens comparison even if the mechanism experiments fail their gates. [INFER]

```verdict
pass: false
issues:
  - issue: "Major: C-0126 changes the precision-analysis population according to post-update completion, so the real-shortness and shuffled-shortness arms can be compared on different problems."
    counter_proposal: "Freeze the same eligible problem set for both arms, retain every problem's weight, propagate bounds for undefined conditional precision, and specify missing-completion handling for conditional length."
  - issue: "Major: Importance-weight effective sample size does not establish that a shared-parameter update follows exponential reweighting by shortness."
    counter_proposal: "Use effective sample size only as an overlap diagnostic. Treat shortness-covariance alignment as the hypothesis, or register an actual update-direction prediction and approximation tolerance before counted training; specify the probability distribution used for importance ratios."
  - issue: "Major: C-0124's finish-rate selection correction has the wrong bias direction and depends on unspecified unknown per-problem finish probabilities."
    counter_proposal: "Freeze eligibility using E-0102, estimate baseline finish rates with independent frozen-policy evaluation, charge the added sampling, and recompute power. Retain the original length prediction or explicitly narrow the tested claim."
  - issue: "Major: C-0125 uses total response length to locate a thinking-termination intervention and leaves negative per-problem finish-rate changes ambiguous."
    counter_proposal: "Use the registered thinking-close position for the mechanism predictor, propagate its uncertainty and out-of-grid cases, and specify signed prediction bounds or an explicit monotonicity assumption."
  - issue: "Major: The training power simulator does not fully define its planted distributions, unsupported states, or precision and length variation across training runs."
    counter_proposal: "Retain a deterministic simulator covering the exact decision rules, null and boundary worlds, missing-data rules, all primary endpoints, and the selected budget rung; report minimum detectable effects and fail unsupported worlds explicitly."
  - issue: "Major: Queue admission lacks a retained training engineering cycle and demonstrated cumulative budget enforcement."
    counter_proposal: "Complete an excluded engineering dry run and provenance reconciliation before admission, freeze executable configurations, and enforce cumulative GPU-hour limits across prerequisites, parallel jobs, failures, and cleanup."
  - issue: "Major: C-0129's continuation power gate attempts to estimate uncertainty from records without continuation outcomes, and its weighting convention remains ambiguous."
    counter_proposal: "Specify a prospective clustered outcome model or conservative variance bounds, propagate baseline-precision uncertainty under explicit weights, and retain the non-thinking baseline as an independently gated component."
endorse: []
```
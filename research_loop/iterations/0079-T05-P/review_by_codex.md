I reviewed the draft, the relevant ledger entries, the previous decision, and the solver source. The three-way distinction between directly observed, conditionally replayable, and unresolved outcomes is a sound correction, but the proposed audit bound and power gate still overstate what the design establishes. [OBS:draft.md] [INFER] I recommend three specific revisions; none requires expanding the instrument run or completing the full efficacy design now. [INFER]

### C-0117 — Baseline mixtures explain apparent frontier gain

C-0117 asks whether randomized mixtures of measured baselines match a restart policy’s accuracy at the same expected token cost. The following issues affect that comparison and its supporting instrument, C-0160 (conditional replay of capped runs). [OBS:knowledge/claims.jsonl]

**1. Major: the randomized audit does not yet justify the claimed unconditional bound.**

The draft proposes estimating a replay-violation rate with a problem-clustered bootstrap and using its upper bound to replace unidentified outcome weight. If the audit observes no violations, ordinary bootstrap resamples also contain no violations; their upper percentile cannot account for violations among unaudited cases. Random sampling supports statistical inference, but does not turn unaudited outcomes into directly identified outcomes. [OBS:draft.md] [INFER]

There is also a mismatch between the audit unit and the conclusion. An attempt-level final-answer mismatch rate does not automatically bound a complete restart-policy contrast, its token cost, or a frontier selected among several arms. For two policies, define their direct and replayed correctness contrasts as \(D_i^{\mathrm{dir}}\) and \(D_i^{\mathrm{rep}}\). Then

\[
|\Delta^{\mathrm{dir}}-\Delta^{\mathrm{rep}}|
\leq E\!\left[|D_i^{\mathrm{dir}}-D_i^{\mathrm{rep}}|\right],
\qquad
|D_i^{\mathrm{dir}}-D_i^{\mathrm{rep}}|\leq 2.
\]

Consequently, the draft’s single attempt-level violation rate needs an explicit propagation argument before it bounds a policy contrast. Correctness agreement alone supplies no bound on token-cost disagreement. [INFER]

**Counter-proposal:** Keep the instrument run descriptive. Remove the assertion that the proposed audit already supplies an unconditional identification interval from the analysis, decision table, and claim notes. At full-bank design review, specify a randomized audit of complete policy outputs and costs, with known inclusion probabilities. Use a design-valid upper confidence bound that remains nonzero when no errors are observed; propagate arm-specific accuracy and cost uncertainty jointly through the matched-cost frontier. Allocate confidence error across audit uncertainty and outcome sampling. Until that procedure is validated, retain the existing worst-case unidentified-weight interval or use directly executed policies. [INFER]

This preserves the proposed audit as a promising design option without treating its coverage as established. [INFER]

**2. Major: the power formula cannot serve as the proposed admission gate.**

For C-0146 (cross-fitted cutoff restart with answer fallback), the draft divides an individual paired-outcome variance bound by the number of seeds. That omits variation in policy effects across problems—the variation retained by the specified problem-clustered inference. [OBS:draft.md] [INFER]

Let \(D_{ij}\) be the correctness difference between two directly executed policies on problem \(i\), seed \(j\). Define \(\mu_i=E[D_{ij}\mid i]\) and \(\sigma_i^2=\operatorname{Var}(D_{ij}\mid i)\). With \(k\) conditionally independent seeds,

\[
\operatorname{Var}(\bar D_i)
=
\operatorname{Var}_i(\mu_i)
+
\frac{E_i[\sigma_i^2]}{k}.
\]

Additional seeds reduce the second term, not the first. Shared randomness may reduce \(\sigma_i^2\), but prefix agreement does not determine either term. [INFER]

The draft explicitly labels its inputs speculative, yet uses the resulting calculation to exclude independent-seed designs and admit paired designs. Its reach-probability argument also requires common trajectories before policy divergence; it cannot be applied unchanged when that condition fails. [OBS:draft.md] [INFER]

**Counter-proposal:** Retain the calculation only as an illustrative sensitivity analysis. Remove “shared samples are needed” and the current formula-based admission branches. Before efficacy admission, have the executing agent obtain fresh calibration outcomes for the actual policy contrast and estimate

\[
\mathrm{MDE}\approx 2.80\,s_{\bar D}/\sqrt n,
\]

where \(s_{\bar D}\) is the standard deviation of problem-level mean differences. For the selected cutoff and baseline frontier, calibrate the complete estimator with selection repeated inside the problem-clustered bootstrap. Preserve separate criteria for superiority and any maintained-accuracy claim. The instrument run can report prefix agreement and reach probabilities without claiming that full-bank power is established. [INFER]

The serving experiment itself is reasonable: current [vLLM batch-invariance documentation](https://docs.vllm.ai/en/stable/features/batch_invariance/) lists gpt-oss-120b among tested models, although installed-version compatibility remains unverified. Documentation about reproducibility is not evidence of policy-level statistical power. [OBS:https://docs.vllm.ai/en/stable/features/batch_invariance/] [INFER]

**3. Major: the instrument and the registered method use different cutoff semantics.**

C-0144 (late Euler submissions versus restarting) and C-0146 describe cutoffs at completed-request boundaries. The new instrument instead executes `solve()` with `T.CAP = τ`. In the inspected solver, that cap changes the next request’s `max_tokens`; a response ending with `finish_reason == "length"` exits before tool execution. A hard cap inside a request can therefore suppress a submission that a policy allowing the request to finish would execute. [OBS:knowledge/claims.jsonl] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]

This difference changes both answers and charged tokens. Validating hard-cap replay does not, by itself, validate the completed-request-boundary policy in the ledger. [INFER]

**Counter-proposal:** Adopt hard-cap semantics explicitly for this instrument and its intended method: set `T.CAP = τ`, retain the solver’s existing length-stop behavior, and apply the frozen restart/fallback rule afterward. Update C-0144 and C-0146’s statements, predictions, and notes before efficacy execution, without changing their hypothesized status. Include a deterministic fixture where a tool submission would occur beyond the hard cap, demonstrating that the hard-cap and completed-request policies differ. Alternatively, retain the boundary policy and define its stopping transition precisely, using that same policy as the direct-run oracle. [INFER]

The checked baseline papers remain appropriate comparators: [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813)](https://arxiv.org/abs/2505.17813) introduces short-m@k, and [*Deep Think with Confidence* (arXiv:2508.15260)](https://arxiv.org/abs/2508.15260) introduces confidence-based filtering during or after generation. Neither establishes the proposed replay audit’s coverage. [FACT:arXiv:2505.17813] [FACT:arXiv:2508.15260] [INFER]

### C-0113 — Within-problem submission hazard declines

Nothing new establishes or contradicts a declining within-problem submission hazard; retain the descriptive logging plan and hypothesized status. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

### C-0114 — Problem heterogeneity explains pooled hazard

Nothing new distinguishes a practically negligible within-problem slope from a pooled decline caused by differing problem propensities; retain the separate sign and equivalence criteria. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

The corrected instrument remains useful within its proposed 1.5 GPU-hour ceiling. Admission should depend on executable instrumentation and coherent policy definitions; the full-bank audit and efficacy calculations can remain deferred, provided their currently unsupported conclusions are removed. [INFER]

```verdict
pass: false
issues:
  - issue: "The randomized replay audit is described as supplying an unconditional identification bound, but an ordinary bootstrap of an audit with zero observed violations cannot bound unseen violations, and an attempt-level correctness mismatch rate does not automatically bound complete-policy accuracy contrasts, token costs, or a selected baseline frontier."
    counter_proposal: "Keep Stage 0 descriptive and remove the claimed audit-based unconditional bound from the analysis, decision table, and claim notes. At full-bank design review, specify a randomized audit of complete policy outputs and costs with known inclusion probabilities, a design-valid upper confidence bound that handles zero observed errors, and simultaneous propagation of accuracy and cost uncertainty through the frontier. Until validated, use worst-case unidentified-weight bounds or directly executed policies."
    severity: major
  - issue: "The proposed power gate divides individual paired variance by the seed count while omitting between-problem treatment-effect variation, and it treats speculative prefix-coupling inputs as sufficient to admit or exclude efficacy designs."
    counter_proposal: "Label the current calculation illustrative and remove its efficacy-admission branches. Before efficacy admission, use fresh direct policy calibration to estimate the variance of problem-level mean contrasts, including between-problem variation. Calibrate selected-cutoff and frontier estimators with problem-clustered resampling that repeats selection, and retain endpoint-specific superiority or maintained-accuracy criteria. Stage 0 should report prefix agreement and reach probabilities descriptively."
    severity: major
  - issue: "The ledger defines restart cutoffs at completed-request boundaries, whereas the instrument's direct oracle sets T.CAP to the cutoff and can truncate a response before its tool submission executes, changing the policy being validated."
    counter_proposal: "Freeze one cutoff definition before execution. Prefer the instrument's explicit hard-cap semantics, update C-0144 and C-0146 statements and predictions without promoting their status, and add a fixture where a submission beyond the hard cap distinguishes hard-cap stopping from completed-request stopping. If completed-request stopping is retained instead, implement that exact transition in both replay and the direct oracle."
    severity: major
endorse: []
```
The revised draft appropriately limits the next step to PSCREEN-PREP, a preparation run capped at 1.5 GPU-hours, and leaves scientific claim statuses unchanged. [OBS:draft.md] I would not admit it as written: the execution contract remains incomplete, and its proposed power gate can declare adequate precision without adequate evidence. [INFER] These are repairable design problems; they do not falsify the restart method. [INFER]

**C-0138 — development-selected restart cutoff**

The renewal identity is valid under independent, identically distributed fresh attempts within each problem, and removing the estimated-sign falsifier was appropriate. [INFER] Building the instrument through a bounded preparation ticket is also a reasonable response to the missing implementation; I do not require a completed experiment before permitting instrument development. [INFER]

However, the ticket promises to freeze configurations without specifying several configurations that determine what is run: the offline judges, their prompts and rubric, the smaller model’s reasoning effort, and the parallel baseline’s replay clock and cancellation accounting. Its reference to completion rules “as in the draft” is not a standalone specification. [OBS:draft.md] These choices affect accuracy, costs and reproducibility, so they must become explicit configuration fields before fresh generation starts. [INFER]

The power calculation is the more consequential problem. Multiplying the observed standard deviation across ten problems by 1.47 is a normal-model calculation, not a distribution-free upper confidence bound for sparse, bounded proof-policy contrasts. A synthetic selection-inflation factor is likewise not established as transferable to the real problem population. [INFER] In particular, observing no accuracy discordances in a small preparation sample does not establish zero population variance. [INFER]

The cheapest fix is to make PREP produce **planning estimates**, with power admission deferred to the subsequent design review. That review should distinguish detecting a positive effect, exceeding a useful-effect threshold, and establishing accuracy non-inferiority. For a non-inferiority margin \(m\), the planning distance is \(\Delta_A^{\mathrm{plan}}+m\), not automatically \(m\); the proposed calculation implicitly assumes no accuracy loss. [INFER]

The audit correction is useful in principle, but its weights need an explicit normalization. If \(q_{\pi,ia}\) is the probability that policy \(\pi\) submits attempt \(a\) on problem \(i\), a fixed-policy correction is

\[
\widehat A_\pi=
\frac1n\sum_i\left[
\sum_a q_{\pi,ia}J_{ia}
+\sum_{a\in S_i}
\frac{q_{\pi,ia}(H_{ia}-J_{ia})}{\rho_{ia}}
\right],
\]

where \(J\) is the original judge label, \(H\) is the audit label, and \(\rho\) is the audit inclusion probability. Missing submissions contribute zero. [INFER] This estimates accuracy under the audit labels; it does not make a second model reading independent ground truth. [INFER]

The draft alternates between intervals conditional on selected policies and bootstraps that repeat policy selection. [OBS:draft.md] These are different inferential targets. Audit sampling restricted to attempts selected by the original policies may not cover attempts selected in bootstrap repetitions. [INFER] The preparation run should implement one explicit target, with positive audit inclusion probability wherever its estimator needs labels. [INFER]

**C-0107 — long thinking wastes tokens**

Keeping this readout descriptive is appropriate, but the proposed event and risk set remain inconsistent: the event is whole-proof completion, while eligibility requires still being in the thinking channel. [OBS:draft.md] Attempts already writing can subsequently complete, so excluding them does not define the ordinary whole-proof completion hazard. [INFER]

Use cumulative generated tokens and all unfinished attempts for whole-proof completion, or use thinking-token count and transition out of thinking for thinking duration. Log writing duration separately, and distinguish administrative truncation from errors and refusals. Neither readout alone identifies wasted reasoning. [INFER]

**C-0139 — forcing a proof at a thinking cap**

The revised population bound is valid when forcing changes only still-thinking attempts, both policies share the prefix, and future token costs are nonnegative. [INFER] It bounds forcing against continuation only; it does not establish superiority or inferiority against restart. [INFER]

The finite-sample exclusion rule needs qualification. An ordinary empirical bootstrap can give a degenerate interval when the ten sampled problems contain no eligible still-thinking attempts, despite an unknown nonzero population frequency. [INFER] Retain the bound as a descriptive preparation readout; reserve population exclusion for a prespecified upper confidence procedure that remains valid in sparse-event cases. [INFER]

**Related targets**

C-0140 (medium-effort generation), C-0141 (a small-to-large completion-gated cascade), and C-0142 (the valid-proof yield maximum) can remain secondary preparation readouts. Their scientific decisions should remain deferred, with accuracy, tokens and active-parameter tokens reported together. [INFER] No supported, refuted or killed status change is warranted by this design review. [INFER]

```verdict
pass: false
issues:
  - issue: "PSCREEN-PREP leaves execution-defining choices unspecified, including the offline judges and rubric, the smaller model's reasoning effort, and the parallel baselines' replay and cancellation contracts. Freezing unspecified choices during execution does not make the ticket reproducible. [OBS:draft.md]"
    counter_proposal: "Make PREP begin with a mandatory configuration artifact containing exact model revisions, prompts, grading rubric, label parsing, reasoning effort, deterministic seed mapping, token units, completion and failure rules, tuple replay, and parallel scheduling semantics. Require CPU accounting tests to pass before fresh generation. Charge cancellation overrun to deployed policy cost, retain offline grading and retry overhead separately, and report the total project cost."
    severity: major
  - issue: "The main-screen admission gate treats a normal-model standard-deviation multiplier from ten problems and an inflation factor from synthetic populations as sufficient evidence of power. It also substitutes the accuracy margin for the distance between the planned effect and the non-inferiority boundary. These assumptions can admit an underpowered screen. [INFER]"
    counter_proposal: "Have PREP return descriptive spread estimates and sensitivity projections rather than a powered-admission verdict. In the subsequent main-screen preregistration, state the planned effect and null boundary for each contrast, include audit uncertainty, and evaluate the actual selection procedure under heterogeneous and sparse-discordance scenarios. Treat zero observed discordance as unresolved variance rather than zero required sample size."
    severity: major
  - issue: "The audit specification mixes inference conditional on the selected policies with inference that repeats selection, while audit eligibility covers only attempts weighted by the original selected policies. The normalized estimator and coverage of newly selected attempts are not specified. [OBS:draft.md]"
    counter_proposal: "For PREP, implement and test a normalized fixed-policy audit correction with explicit per-problem submission weights and known positive inclusion probabilities. Report uncertainty conditional on those frozen policies and distinguish audit-label accuracy from ground-truth accuracy. Defer selection-aware inference to the main design, or expand audit eligibility to every attempt that any resampled candidate policy can submit and validate the complete two-phase estimator."
    severity: major
  - issue: "The long-thinking diagnostic uses whole-proof completion as its event but still-thinking attempts as its risk set, mixing thinking duration with whole-proof duration. This can misstate the completion hazard. [OBS:draft.md]"
    counter_proposal: "Define whole-proof completion on cumulative generated tokens with all unfinished attempts at risk. Separately define thinking termination on thinking-token count with still-thinking attempts at risk. Record writing duration and distinguish administrative censoring from errors, refusals and other terminal failures; keep all readouts descriptive."
    severity: major
  - issue: "The forcing population bound is valid, but a bootstrap upper limit from ten problems is not an assumption-free population exclusion rule, particularly when no eligible still-thinking attempts are observed. [INFER]"
    counter_proposal: "Keep the forcing bound as a descriptive PREP output without parking the population claim. Before using the bound to exclude a useful forcing effect, specify a conservative upper confidence procedure that handles rare or unobserved eligibility events and the intended cutoff-selection rule."
    severity: major
endorse: []
```
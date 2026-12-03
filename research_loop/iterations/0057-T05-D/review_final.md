The revision improves the design by separating restart value from claims about why attempts deteriorate, but neither preregistration is ready for queue admission. The remaining blockers concern endpoint validity, power calculations, boundary semantics, and missing instrument validation; these conclusions follow from the supplied design and ledger, without new measurements. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

## C-0118 — Evaluation artifacts explain apparent utility gain

**The Euler accuracy test cannot decide the utility-artifact hypothesis.** A corrected accuracy advantage can coexist with a nonpositive utility advantage after charging additional tokens. Calling the result “refuted for Euler accuracy” does not justify changing C-0118, whose statement concerns utility; retain an accuracy-only audit result as a note and leave the utility claim unresolved until its corrected utility interval decides it. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

The asserted lower bound on Euler’s utility minimum detectable effect is also invalid. Let \(D_A\) be the paired accuracy difference in fractional units and \(D_K\) the paired difference in thousands of tokens. Then
\[
\operatorname{Var}(100D_A-0.5D_K)
=10000\operatorname{Var}(D_A)+0.25\operatorname{Var}(D_K)
-100\operatorname{Cov}(D_A,D_K).
\]
The covariance can reduce utility variance below the accuracy-only variance. Consequently, accuracy uncertainty alone establishes neither a lower bound on utility uncertainty nor that the utility test is underpowered. **Counter-proposal:** have the executor compute the paired utility contrast directly from fresh calibration clusters, propagate grading uncertainty, and report utility power as unknown until that calculation exists. [INFER]

**The MathConstruct power gate targets the wrong effect.** Its expression
\[
\pi_{\mathrm{ns}}(a_{\mathrm{fresh}}-a_{\mathrm{fallback}})
\]
uses unconditional fresh-attempt accuracy, whereas restarting is purchased on problems whose first attempt failed to submit. It also omits the requirement that the replacement submit, and it predicts a difference against ONE rather than against the baseline frontier. [OBS:draft.md] [INFER]

Under the draft’s answer semantics, the exact accuracy difference against ONE is
\[
\Delta A
=
E\!\left[(1-S_1)
\left(S_2Y_2-Y_{1,\mathrm{any}}\right)\right],
\]
where \(S_j\) indicates submission, \(Y_2\) indicates replacement correctness, and \(Y_{1,\mathrm{any}}\) indicates correctness of the first answer including fallback answers. This expectation preserves problem heterogeneity and lost fallback credit. **Counter-proposal:** use this paired quantity for the ONE comparison; separately specify a plausible frontier effect and compute precision for the actual frontier gap, and for corrected utility if utility is a gate. Keep fractions and percentage points explicit. [INFER]

The MathConstruct gate also uses observed pilot effects while retaining those observations in the final interval. An ordinary bootstrap of the final rows does not automatically account for this selection. **Counter-proposal:** use the pilot only for planning and evaluate on held-out source clusters, or validate an inference procedure that reproduces the complete adaptive gate. For a pilot-only report, explicitly make the resulting intervals descriptive and permit no claim changes. [OBS:draft.md] [INFER]

## C-0113 — Within-problem submission hazard declines

**Residual submission probability is a useful endpoint, but it does not establish the ledger’s attempt-level runaway mechanism.** The draft itself supplies a fixed fast/slow attempt-type counterexample that produces a declining within-problem contrast without deterioration. Adding notes does not remove “attempt-level runaway” from the existing claim statement. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

The bridge condition—non-submission terminations below 2% of branches—does not establish that competing terminations are negligible within every problem or that survivor selection has disappeared. **Counter-proposal:** report the endpoint strictly as residual submission probability on the specified survivor population, keep C-0113 hypothesized, and make the restart-versus-continue comparison the actionable primary pilot endpoint. Do not promote a hazard mechanism from that comparison. [INFER]

**The promised equal continuation window is not guaranteed.** A completed-message landmark can overshoot its nominal threshold; the design provides no bound ensuring that the realized landmark plus the additional window remains below the overall cap. The two nominal landmarks can also coincide when a completion crosses both thresholds. Applying `min(overall_cap, landmark + window)` then silently shortens some continuation windows while restart receives the full window. [OBS:draft.md] [INFER]

**Counter-proposal:** freeze eligibility to require distinct realized landmarks and sufficient remaining budget for the entire continuation window. Report excluded prefixes and their reasons. Define capped fresh attempts using the same stopping mechanics as continuation; slicing a stored completion’s first tokens is insufficient unless a fixture establishes equivalent submission and cost semantics. If this population is too small, simplify to a fresh full-policy restart-versus-ONE pilot. [INFER]

## C-0114 — Problem heterogeneity explains pooled hazard

**The proposed composition attribution needs a common population and explicit weights.** The within-problem contrast includes only problems with a late survivor, whereas the pooled contrast is described as covering all attempts. Their difference therefore combines changes in problem inclusion and weights; it is not automatically a pure between-problem composition effect. [OBS:draft.md] [INFER]

**Counter-proposal:** define one common eligible problem set, landmark-specific weights \(w_{it}\), and residual submission probabilities \(p_{it}\). Use an explicit decomposition such as
\[
\sum_i w_{i2}p_{i2}-\sum_i w_{i1}p_{i1}
=
\sum_i w_{i2}(p_{i2}-p_{i1})
+\sum_i(w_{i2}-w_{i1})p_{i1}.
\]
Report any contribution from problems outside that common set separately. A near-zero equal-weight contrast does not establish that every problem’s hazard is constant, because opposing changes can cancel. Therefore an equivalence result should be described as compatible with the restricted composition explanation, not sufficient to support C-0114’s full statement. [INFER]

## Execution and ledger fixes

The supplied draft proposes a resumption function and future dry-run checks but supplies no completed dry-run artifact. The project context calls for a dry run before review; promising a later pre-flight does not demonstrate queue readiness. **Counter-proposal:** first produce the instrument fixtures, request-accounting reconciliation, and bounded fresh dry-run artifacts, then submit one executable pilot with no claim promotion. The expensive early-versus-late branching diagnostic can remain optional rather than blocking the method comparison. [OBS:draft.md] [OBS:CHARTER.md] [OBS:process/directives.md] [INFER]

There is also a concrete snapshot conflict: the supplied ledger already assigns **C-0122 (output size may reverse shortness alignment)** to a different question, while the draft assigns it to late restart. **Counter-proposal:** preserve the existing claim, allocate a verified unused identifier during synthesis, and update every dependent reference before applying ledger changes. [OBS:knowledge/claims.jsonl] [OBS:knowledge/INDEX.md]

```verdict
pass: false
issues:
  - issue: "Euler's corrected accuracy result cannot support or refute C-0118, which concerns utility, and the claimed utility MDE lower bound ignores accuracy-cost covariance."
    counter_proposal: "Leave C-0118 unresolved on accuracy-only evidence. Have the executor compute paired corrected utility and its problem-clustered uncertainty directly from fresh calibration, including grading uncertainty."
  - issue: "The MathConstruct power gate uses unconditional replacement accuracy and a ONE-comparison effect to gate a frontier endpoint; its effect-dependent pilot is then retained without selection-aware inference."
    counter_proposal: "Use the paired submission-aware rescue-minus-fallback identity for the ONE comparison, specify endpoint-specific plausible effects for frontier and utility, and use held-out evaluation clusters or a validated procedure reproducing the adaptive gate."
  - issue: "A declining residual submission probability does not identify C-0113's runaway mechanism, and the aggregate competing-termination threshold does not establish a hazard interpretation."
    counter_proposal: "Keep residual submission probability descriptive, leave C-0113 hypothesized, and make charged restart-versus-continue performance the primary pilot endpoint without mechanism promotion."
  - issue: "Completed-message overshoot can collapse the two landmarks or shorten continuation windows relative to restart."
    counter_proposal: "Require distinct realized landmarks and enough remaining budget for the full continuation window, report exclusions, and validate identical capped-generation semantics for fresh and continued attempts."
  - issue: "C_pool minus C is not a defined composition decomposition, and equivalence of an average contrast does not establish constant within-problem hazards."
    counter_proposal: "Freeze a common problem population and explicit landmark weights, decompose pooled change into within-problem and composition terms, and report equivalence as compatibility rather than support for the full C-0114 claim."
  - issue: "Queue readiness depends on a resumption instrument and dry-run evidence that are not supplied, while the Euler diagnostic allows claim promotion outside the proposed pilot route."
    counter_proposal: "Complete the bounded instrument dry run and accounting fixtures first, then submit one executable fresh method pilot with measured baselines and no claim promotion; defer the branching diagnostic if it delays that comparison."
  - issue: "The proposed late-restart claim collides with C-0122, which already identifies an output-size question in the supplied ledger."
    counter_proposal: "Preserve the existing C-0122 and allocate a verified unused identifier for late restart during synthesis, updating all references before applying changes."
endorse: []
```
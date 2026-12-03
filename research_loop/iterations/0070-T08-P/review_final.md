I reviewed the revised proposal, the claim ledger, and the available generator and parser source. The corrected token identity and separation of parsing effects from invalid merges are sound improvements, but the experiment is not ready for admission: its power rule, audit interpretation, and hypothesis decision rules still permit unsupported conclusions. These are design findings, not new experimental measurements. [OBS:draft.md] [INFER]

### C-0133 — Text equality splits identical constructions

Let \(A_T\) and \(A_G\) denote agreement under the text and reference-free readers. The revised identity
\[
K_G-K_T=(A_T-A_G)K_3
\]
correctly includes both gained and lost stops, provided \(K_3\) includes the complete charged cost of the third attempt. Sound extra agreements alone do not guarantee preserved accuracy, because stopping also changes the selected answer. [INFER]

**Major: the power gate remains inconsistent with the prediction.** The draft predicts a plausible stop-rate increase of 0.10 but admits minimum detectable effects up to 0.12. Its “realistic case” also substitutes average cluster size for unequal-cluster effective sample size; \(N/\bar n\) is the cluster count, not a lower bound on effective sample size. Reading the agreement indicators already observes the primary endpoint, even if correctness labels remain hidden. [OBS:draft.md] [INFER]

**Counter-proposal:** retain 0.10 as the prospective detectable-effect ceiling and use independent calibration with the actual instance weights and source-family clustering. Remove the average-cluster-size shortcut. If the existing panel is used to estimate its own standard error, describe that calculation as achieved precision, not a prospective power gate; do not condition whether its results are reported on that calculation. [INFER]

**Major: incomplete outputs do not support exact full-output policy replay.** The inspected generator grades the complete answer and then stores its last 3,000 characters. Consequently, a retained grade can refer to content unavailable to the replay reader. Allowing a small censored fraction and replacing those strings with `FAIL` in one scenario does not establish identification. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py:87] [INFER]

**Counter-proposal:** attach the primary comparison to a fully logged panel. For any secondary analysis of these stored rows, label the estimand explicitly as a policy acting on stored suffixes. Alternatively, bound the full-output contrast over all affected policy decisions and permit a conclusion only when those bounds preserve it. Keep output-only utility separate from fully charged utility. [INFER]

### C-0134 — Distinct valid constructions make agreement rare

**Major: the revised nomination rule no longer tests the registered multiplicity prediction.** The ledger requires at least half of eligible instances to contain at least three distinct valid objects; the draft only requires the endpoint to be “reported.” Moreover, distinct parser keys can represent equivalent objects, and pooled agreement precision can exceed pooled accuracy because easier instances agree more often. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

**Counter-proposal:** restore the registered numerical multiplicity threshold and its eligible-population denominator. Separate three findings: rare observed agreement, pooled precision enrichment, and specification-level diversity. Nominate the full mechanism only when the diversity audit supports genuinely different constructions; otherwise report key diversity alone. Retain the within-instance lift with explicit weighting and empty-denominator conventions to assess the difficulty-composition alternative. [INFER]

The benchmark’s construction-task motivation is verified in *MathConstruct: Challenging LLM Reasoning with Constructive Proofs*, arXiv:2502.10197. It does not establish that this reader identifies equivalent constructions. [Source](https://arxiv.org/abs/2502.10197) [FACT:arXiv:2502.10197] [INFER]

### C-0135 — Invalid merges or changes in parseability

**Major: unresolved audit cases can make the reader appear sound.** The draft counts only adjudicated inequivalence against the merge criterion. Unresolved cases and grading failures without resolved semantic identity therefore need an explicit treatment. Exact hypergeometric bounds apply to a uniform sample of finite binary audit units; they do not automatically bound an event-weighted rate with unequal rotation multiplicities. [OBS:draft.md] [INFER]

**Counter-proposal:** freeze simple random sampling without replacement within each declared finite stratum. For soundness certification, compute a conservative upper bound counting every unresolved semantic identity as potentially inequivalent. Report unique-pair and event-weighted estimands separately; obtain event-weighted bounds using the actual sampling probabilities and multiplicities, rather than attaching an ordinary hypergeometric interval to the weighted estimate. Specify how the extraction and canonicalization substrata share the audit allocation. [INFER]

**Major: the missed-equivalence audit cannot establish reader adequacy.** A low equivalence rate among pairs that both readers split measures
\[
P(\text{equivalent}\mid\text{both readers split}),
\]
not the fraction of all equivalent pairs that the new reader misses. A reader could miss every true equivalence while passing this criterion when equivalences are rare. The decision-table conclusion “R_G not missing equivalences” therefore does not follow. [OBS:draft.md] [INFER]

**Counter-proposal:** replace that conclusion with “missed equivalences are uncommon within the sampled jointly split population.” Do not certify reader fairness or close the broader reader question on that basis. If recall is required, combine probability-weighted audits across merged and split populations to estimate the fraction of true equivalences missed, with uncertainty. Also rewrite C-0135’s statement to match its narrowed invalid-merge prediction; its current statement still includes parseability-mediated gains. [INFER]

### C-0136 — Degenerate wrong answers attract plurality

The negative-covariance requirement is a useful correction, and keeping this screen descriptive avoids claiming reinforcement-learning benefit from an inference panel. [OBS:draft.md] [INFER]

**Minor, with a concrete fix:** the reference-free reader rejects nonnumeric non-existence strings, but the claim includes declared non-existence among plurality attractors. Freeze the screen’s population to parsed objects and report non-existence strings separately, or define a deterministic textual class before execution. Restate the covariance normalization, zero-denominator handling, and treatment of failed parses in this preregistration. [OBS:draft.md] [INFER]

### Shared admission and scope issues

**Major: queue readiness and the primary data source remain unresolved.** The draft itself records missing executable validation and proposes moving to analysis before a ticket is admitted. The supplied latest directive says “Fresh generation only, no more stored-row diagnostics,” whereas the draft relies on an earlier permission to use existing generation. [OBS:draft.md] [OBS:process/directives.md] [OBS:prev/decision.yaml]

**Counter-proposal:** make this reader comparison a bounded analysis attached to T05’s next fully logged generation panel. Require Claude’s frozen command, source/configuration manifest, passing implementation tests, and end-to-end dry-run artifact before admission. Remain at design/preflight until those artifacts exist; a promised dependency is not evidence that it passed. This preserves the reader question without launching another historical-data recovery effort. [INFER]

**Major: scope labels contradict the disclosed format assistance.** The inspected parser derives expected structure from the reference solution, and the generator can return parser errors to the answering model. Disclosure is appropriate, but `setting: no_check` and unqualified standard-setting claim statements still overstate what this panel establishes. Whether this assistance is called a validity check does not remove its reference dependence. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py:59] [INFER]

**Counter-proposal:** label existing results consistently as conditional on reference-derived format assistance. For the standard-setting panel, disable answer-time reference-derived feedback and verify that the emitted prompt also contains only permitted information. Keep benchmark parsing and validity checks offline. [INFER]

The prior-work positioning is reasonable: *Let’s Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs*, arXiv:2305.11860, establishes adaptive agreement-based sampling. Here, the proposed contribution is validation of the equality function within an existing baseline, not a new adaptive-sampling method. [Source](https://arxiv.org/abs/2305.11860) [FACT:arXiv:2305.11860] [INFER]

```verdict
pass: false
issues:
  - issue: "The power gate permits a minimum detectable effect of 0.12 despite a plausible effect of 0.10, uses an invalid average-cluster-size shortcut, and treats observation of the primary endpoint as prospective calibration."
    counter_proposal: "Use independent calibration with actual cluster weights and a 0.10 detectable-effect ceiling. Remove the average-cluster-size shortcut. Report any same-panel standard error as achieved precision without suppressing results based on that calculation."
    severity: major
  - issue: "Stored suffixes paired with full-output grades do not identify the intended full-output reader-policy comparison."
    counter_proposal: "Use a fully logged panel for the primary comparison. Label stored-suffix replay as secondary, or bound every decision affected by missing content and require conclusions to survive those bounds."
    severity: major
  - issue: "C-0134's nomination rule drops its registered distinct-valid-object threshold and can confuse parser-key diversity or pooled difficulty enrichment with the proposed mechanism."
    counter_proposal: "Restore the at-least-half multiplicity threshold and eligible denominator, audit specification-level diversity, and report pooled enrichment separately from the explicitly defined within-instance lift."
    severity: major
  - issue: "The merge audit does not conservatively handle unresolved semantic identities, and ordinary hypergeometric bounds do not establish uncertainty for unequal-multiplicity event-weighted rates."
    counter_proposal: "Freeze uniform sampling within finite strata, count unresolved identities as potentially inequivalent for certification, and derive separate event-weighted bounds using sampling probabilities and rotation multiplicities."
    severity: major
  - issue: "A low equivalence rate among jointly split pairs does not establish reader recall or justify declaring the reader adequate; C-0135's statement also remains broader than its revised prediction."
    counter_proposal: "Restrict the missed-equivalence conclusion to its sampled population, remove the reader-adequacy closure rule, and rewrite C-0135 around invalid merges. Estimate recall across merged and split strata only if recall is needed."
    severity: major
  - issue: "Executable validation is absent, the draft advances to analysis prematurely, and its standalone stored-row diagnostic conflicts with the latest supplied directive."
    counter_proposal: "Attach the comparison to T05's next fully logged panel and remain at design/preflight until Claude supplies the frozen executable, manifest, passing tests, and dry-run evidence."
    severity: major
  - issue: "Unqualified standard no-check labels conflict with the generator's reference-derived format feedback."
    counter_proposal: "Label existing results as conditional on reference-derived format assistance. Disable that feedback and verify prompt provenance for the standard-setting panel, keeping benchmark parsing and grading offline."
    severity: major
  - issue: "C-0136 includes non-existence strings that the proposed reader excludes, and its statistical conventions are not fully restated."
    counter_proposal: "Restrict the plurality screen to parsed objects and report non-existence strings separately, while freezing covariance normalization, failed-parse handling, and zero-denominator conventions."
    severity: minor
endorse: []
```
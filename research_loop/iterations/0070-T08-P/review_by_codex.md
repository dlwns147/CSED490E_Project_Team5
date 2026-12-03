I reviewed the draft, the claim ledger, the previous rejection, and the underlying generator, reader and grader code. The three-reader comparison is useful, but the proposed experiment is not ready for admission: its source-code premise has exceptions, its power calculation assumes away lost agreements, and its audit and accounting cannot support several registered conclusions. These findings come from source inspection and mathematical reasoning; I ran no experiments or measurements. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**C-0133 — Text equality splits identical MathConstruct answers**

The proposed readers separate three relevant operations: existing boxed-text extraction \(R_T\), balanced extraction \(R_B\), and reference-free object parsing \(R_G\). Keeping agreement and fallback readers independently manipulable is a useful way to distinguish stopping changes from selection changes. [OBS:draft.md] [INFER]

However, the new competing hypothesis C-0149, that code-built submissions are already nearly canonical, rests on an inaccurate description of the generator. The acceptance branch is `err is None or len(fmt_log) > FMT_TRIES`: a submission can be accepted despite a parser error after retries are exhausted. Separate fallback paths also retain final-channel text or an earlier submission when normal submission did not finish. Successful parsing, moreover, does not require a unique textual representation. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

**Counter-proposal:** correct the draft and ledger statements to describe these branches, and retain C-0149 as a hypothesis about the *specified reader contrast*. A small \(R_G-R_T\) effect establishes that this implementation changes little; it does not establish that text equality identifies equivalent constructions. Before closing the thread on a null result, have Claude audit a bounded sample of text-unequal pairs that \(R_G\) also separates or cannot parse, to check whether the proposed reader simply misses the relevant equivalences. [INFER]

The minimum detectable effect calculation is not a worst-case bound for the registered design. Let \(A_G,A_T\) indicate agreement under the two readers, \(Z=A_G-A_T\), \(\Delta=E[Z]\), and \(\lambda=P(Z=-1)\). Then

\[
\operatorname{Var}(Z)=\Delta+2\lambda-\Delta^2.
\]

The draft’s variance bound assumes \(\lambda=0\), although its design explicitly permits lost agreements. Unequal source-family sizes also prevent the raw number of families from automatically being the effective sample size for an equally instance-weighted estimator. [OBS:draft.md] [INFER]

**Counter-proposal:** replace the “at least 71 clusters” admission rule with a calculation for the actual weighted estimator that includes both gained and lost agreements. Claude should supply a justified planning variance or a conservative bound, then report \(\mathrm{MDE}\approx2.80\,\mathrm{SE}_{\mathrm{cluster}}\) against the declared plausible effect. [INFER]

The same omission affects the token prediction. For attempt costs \(K_j\), the exact paired cost difference is

\[
K_G-K_T=(A_T-A_G)K_3.
\]

Thus more stops on average do not guarantee fewer tokens when lost agreements occur on expensive attempts. Even without lost agreements, savings depend on third-attempt cost **conditional on a new stop**, not the unconditional mean cost. [INFER]

**Counter-proposal:** use the event-weighted identity above for the token prediction and analysis, and retain the four-policy decomposition for accuracy. Treat the draft’s estimated utility stake as an illustration contingent on cost and switching assumptions. [INFER]

**C-0134 — Distinct valid constructions make agreement rare, not misleading**

The benchmark motivation is sound: [*MathConstruct: Challenging LLM Reasoning with Constructive Proofs*](https://arxiv.org/abs/2502.10197), arXiv:2502.10197, evaluates constructed mathematical objects through their properties. That establishes the possibility of multiple valid answers, not their frequency or the informativeness of agreement in this panel. [FACT:arXiv:2502.10197]

The revised draft still needs an explicit precision estimator. Averaging each instance’s conditional agreement precision gives a different quantity from dividing total agreement-correct events by total agreement events. Saying “events are averaged within an instance” does not distinguish them. The decision table also nominates the multiplicity explanation without requiring its ledger prediction about distinct valid objects. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**Counter-proposal:** freeze the pooled endpoint as

\[
\widehat P_{\mathrm{agree}}
=\frac{\sum_i\overline{A_{ir}Y_{i2r}}}
       {\sum_i\overline{A_{ir}}},
\]

where \(i\) indexes instances, \(r\) indexes the five overlapping seed rotations, and bars average rotations within an instance. Compare it with equally instance-weighted one-attempt accuracy; resample source families and recompute the complete ratio. Keep the within-instance lift separate, and declare precision unestimable when there are no agreements. Report the distinct-valid-object prediction before attributing scarce agreement to construction diversity; pooled precision alone does not identify that mechanism. [INFER]

**C-0135 — Reader gains arise from false merges or changed parseability**

The revised primary audit population correctly targets pairs newly merged by \(R_G\) relative to \(R_T\). The remaining audit problem is the relationship between its sampling unit and the policy conclusion. Deduplicating globally by text can combine pairs with different meanings under different problem statements, while an unweighted fraction of unique pairs need not describe the frequency or utility contribution of invalid policy decisions. [OBS:draft.md] [INFER]

A differing offline grader verdict also does not establish semantic inequivalence. It may reveal a grader, parser or timeout defect—the very alternatives the project requires auditing before attribution. [OBS:knowledge/claims.jsonl] [INFER]

**Counter-proposal:** identify audit units by problem instance and unordered complete-output pair, retaining each unit’s rotation multiplicity. Report the finite-population bound on unique-pair error separately from event-weighted error and policy impact. Route grader disagreements to specification-based adjudication with distinct labels for inequivalence, grading failure and unresolved cases. Fix a total audit budget across new merges, lost agreements and sorted-reader-only merges; the current mandatory censuses do not guarantee the stated item cap. [INFER]

The parseability decision rule also fails for signed effects: “fallback contribution exceeds half the signed accuracy change” can hold when the fallback contribution is zero and total accuracy falls. It additionally replaces the ledger’s existing attribution threshold without an explicit revision. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

**Counter-proposal:** report the signed agreement and fallback contributions directly. Use a fraction-of-gain interpretation only for a positive, sufficiently resolved total gain, and otherwise report attribution as unresolved. Synchronize the statement, predictions, falsifier and decision table for every changed claim; C-0133’s ledger prediction still contains the accuracy-equivalence requirement that the draft removes from its statement. [INFER]

**C-0136 — Degenerate wrong answers attract plurality**

The draft improves the descriptive screen by separating parse failure from a parsed empty object and by distinguishing overall covariance from covariance on degenerate-plurality instances. However, its decision table drops the negative-covariance condition while still interpreting the result as degenerate wrong-answer attraction. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

**Counter-proposal:** retain negative covariance on degenerate-plurality instances as a necessary condition for that interpretation. Otherwise report only the measured degeneracy frequency and overall reward-correctness covariance ratio. Preserve the restriction that this screen cannot establish reinforcement-learning benefit or transfer to another model. [INFER]

**Shared admission issues**

The draft records a useful discovery, C-0150: the generator’s format feedback can depend on reference-derived type and nesting depth. Moving reference dependence out of \(R_G\) does not remove it from attempts already generated with that feedback. A shared scaffold supports comparisons conditional on that scaffold; it does not establish performance under the stipulated problem-and-traces-only setting. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py] [INFER]

**Counter-proposal:** label existing-row results as conditional on reference-derived format assistance. For the standard-setting comparison, have Claude use a generator whose runtime formatting information comes only from the supplied problem and public formatting instructions, with reference-dependent parsing confined to offline evaluation. This affects T05, the inference-time frontier thread, because its baseline classification depends on the same generator. [INFER]

Missing costs remain consequential. A lower bound on each arm’s token total does **not** generally give a lower bound on their difference. Unknown costs may cancel for shared attempts, but can enter with either sign when readers change acquisition. Omitting input tokens likewise prevents the reported output-token utility from being presented as fully charged \(U=100\,acc-0.5\,ktok\). [OBS:draft.md] [INFER]

**Counter-proposal:** cancel shared unknown costs algebraically, then bound remaining terms using defensible usage limits or mark the contrast unidentified. Label output-only metrics explicitly and do not use them to certify the fully charged accuracy–cost frontier. Treat the 3,000-character condition as *possible storage censoring*; setting affected outputs to `FAIL` is one sensitivity scenario, not a bound on every possible full-output replay. [INFER]

Finally, the proposed replay lacks an executable manifest and dry-run evidence, and the draft invokes an earlier permission to reuse rows without addressing the later project record stating “Fresh generation only, no more stored-row diagnostics.” E-0101, the fresh MathConstruct restart experiment, also lacks a demonstrated connection here between its execution configuration and the inspected source version. [OBS:process/directives.md] [OBS:draft.md]

**Counter-proposal:** attach the reader comparison to T05’s next fresh, fully logged panel and make implementation validation an explicit dependency. Claude supplies the frozen command, source/configuration manifest, passing synthetic tests and end-to-end dry run before admission. Keep the thread in design until those artifacts exist; a future step-0 failure condition does not establish present queue readiness. [INFER]

The literature supports treating this as baseline validation: [*Let’s Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs*](https://arxiv.org/abs/2305.11860), arXiv:2305.11860, already studies agreement-dependent sampling. The proposed contribution is testing the answer reader inside that policy, with no demonstrated new method benefit yet. [FACT:arXiv:2305.11860] [INFER]

```verdict
pass: false
issues:
  - issue: "Major: C-0149's source premise is inaccurate because the generator can accept parser-invalid submissions after exhausting retries and has fallback output paths; a null contrast for one incomplete reader would not establish canonical text equality."
    counter_proposal: "Correct the generator description in every output block, scope C-0149 to the specified reader contrast, and have Claude audit a bounded sample of text-unequal pairs that the new reader separates or cannot parse before interpreting a null result as reader adequacy."
    severity: major
  - issue: "Major: The power gate assumes no lost agreements and treats the raw source-family count as sufficient for an equally instance-weighted estimator; the token prediction also ignores the costs of gained and lost stopping events."
    counter_proposal: "Compute the admission MDE for the actual source-clustered weighted estimator with gained and lost agreements represented. Use the exact token contrast E[(A_T-A_G)K3] rather than the stop-rate difference times unconditional mean third-attempt cost."
    severity: major
  - issue: "Major: C-0134's pooled precision estimator remains ambiguous, and its nomination rule omits the distinct-valid-object prediction needed to assess the construction-diversity explanation."
    counter_proposal: "Define pooled precision as the ratio of instance-averaged agreement-correct events to instance-averaged agreement events, recompute that ratio in each source-family bootstrap, keep within-instance lift separate, and report the registered distinct-valid-object endpoint before making a multiplicity interpretation."
    severity: major
  - issue: "Major: C-0135's deduplicated audit does not preserve problem-specific meaning or policy-event weights, treats grader disagreement as semantic inequivalence, and leaves mandatory census work outside the stated audit cap."
    counter_proposal: "Use problem-instance and unordered-output-pair audit units with retained multiplicities. Report unique-pair and event-weighted conclusions separately, adjudicate grader disagreements against the specification, and freeze a bounded sampling allocation across every audit stratum."
    severity: major
  - issue: "Major: The signed fallback-attribution rule can misclassify accuracy losses, claim updates leave contradictory prediction fields, and C-0136's decision rule omits its negative-covariance requirement."
    counter_proposal: "Report signed agreement and fallback contributions directly, use fraction-of-gain statements only for resolved positive gains, synchronize all changed claim fields, and require negative covariance on degenerate-plurality instances before attributing plurality misalignment to degenerate wrong answers."
    severity: major
  - issue: "Major: Reference-free replay readers do not remove reference-derived format assistance from the generator, so the existing attempts do not establish the claimed problem-and-traces-only comparison."
    counter_proposal: "Scope existing-row findings to the format-assisted generator. Use statement-derived formatting information and offline-only reference parsing for the standard-setting fresh comparison, and notify the inference-time frontier thread of the baseline-setting limitation."
    severity: major
  - issue: "Major: Unknown costs do not generally produce one-sided bounds on paired token contrasts, input-token omissions prevent fully charged utility claims, and the censoring sensitivity is not an identification bound."
    counter_proposal: "Cancel shared unknown costs explicitly, bound remaining signed terms using defensible usage limits or mark the contrast unidentified, label output-only utility separately, and propagate possible full-output censoring into endpoint bounds or use fully logged fresh outputs."
    severity: major
  - issue: "Major: Queue readiness is unsupported by executable validation or execution provenance, and the stored-row proposal does not address the latest recorded prohibition on further stored-row diagnostics."
    counter_proposal: "Attach the reader comparison to the inference-time frontier thread's next fresh fully logged panel. Make Claude's frozen command, source/configuration manifest, passing synthetic tests and end-to-end dry run explicit admission dependencies, and retain the design stage until those dependencies are satisfied."
    severity: major
endorse: []
```
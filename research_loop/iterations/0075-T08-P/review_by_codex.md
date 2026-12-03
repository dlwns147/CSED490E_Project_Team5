I recommend **`pass: false`**: the source confirms reference-dependent reward parsing, but the proposed comparison does not yet distinguish reference information, ordinary format enforcement, and grading artifacts. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py] [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py] The total-covariance bound is useful under fixed shortness scores, but it cannot alone settle the within-state or majority-reward conclusions. [INFER] I reviewed code and existing records without running experiments or producing new labels; the empirical effect remains unknown.

For **C-0135 (canonical readers create false merges or change parseability)**, the proposed reference-free reader is not a sufficiently controlled replacement. `ParsePrimitive.parse(..., primitive_type=None)` permits arbitrary strings and evaluates some expressions through floating-point arithmetic; `parse_answer` also removes outer brackets and unwraps singletons. Consequently, replacing the benchmark parser changes accepted syntax, numerical representation, and structure simultaneously. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py] The draft’s assertion that every reader rejects `\ldots` is therefore unestablished, and the calibration-based preference for “immaterial leakage” should be withdrawn pending fixtures. [INFER]

The concrete fix is to compare the reference parser with a reader whose allowed types and structure come exclusively from the public problem and formatting specification, while keeping the parsing backend fixed. Retain the unrestricted reader as a descriptive ablation. This supplies a missing alternative: reference-derived metadata may merely duplicate information already given to the model. The generation client explicitly includes the benchmark’s answer-format specification. [OBS:~/SJ/POSTECH/nlp/poc/e0102_gen.py] [OBS:~/SJ/POSTECH/nlp/poc/run_compute.py] For each schema field, Claude should record its public source before inspecting answer outcomes; unsupported fields remain unspecified. A further reference-dependent contrast would then identify dependence beyond that public schema, although correctness attribution would still require an audit. [INFER]

C-0135’s audit also needs separate rules for evidence and certification. Counting unresolved pairs as inequivalent is conservative when certifying a reader’s safety, but it cannot establish that false merges occurred. The present decision table permits that promotion. [OBS:draft.md] For a census of \(N\) pairs with \(e\) confirmed inequivalent and \(u\) unresolved pairs, use the identification interval
\[
q_{\mathrm{invalid}}\in[e/N,\,(e+u)/N].
\]
For sampled strata, apply finite-population uncertainty separately to these lower and upper quantities. Support the registered false-merge magnitude only when the lower bound reaches its threshold; certify a small error rate only when the upper bound falls below its threshold. Empty merge strata provide no conditional error-rate estimate. [INFER]

For **C-0134 (distinct valid constructions make agreement rare but precise)**, the proposed distinct-key endpoint does not establish the full claim. A problem can have several valid constructions while still producing frequent agreement, and unequal parser keys need not denote unequal mathematical objects. An aggregate sample of pairs also does not automatically certify that each qualifying instance contains three distinct valid constructions. [INFER]

Counter-proposal: narrow the Qwen3 claim to construction multiplicity, or restore explicit agreement-frequency and agreement-precision criteria. For multiplicity, Claude should certify a triplet of valid, pairwise inequivalent constructions for each counted instance, or report lower and upper instance shares reflecting unresolved cases. Retain the original gpt-oss claim separately; evidence from **E-0102 (the fresh Qwen3-4B capability and reward screen)** does not test its model-specific prediction. [OBS:knowledge/claims.jsonl] [INFER]

For **C-0133 (text equality splits equivalent gpt-oss MathConstruct answers)**, there is no new test in this proposal. Keeping the Qwen3 text-versus-object comparison descriptive, with no status change to C-0133, is appropriate. [OBS:draft.md] Parking **C-0149 (a negligible reader contrast on the earlier gpt-oss panel)** is also reasonable; parking records a feasibility decision, not falsification. [INFER]

For the new **C-0152 (reference-derived structure enters reward computation)** and **C-0154 (that dependence materially increases correctness alignment)**, the code supports the former observation but not yet the latter mechanism. The same reference parser supplies both reward eligibility and the recorded correctness label: parsing failure returns `correct=False` before mathematical checking. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py] Thus, the proposed positive “leakage term” partly measures agreement with the grading implementation. It need not represent alignment with specification-valid correctness. [INFER]

Let \(D^+\) contain attempts finished under the reference-free reader only, \(D^-\) those finished under the reference reader only, and \(Y^*\) denote independently adjudicated correctness. The general identity is
\[
\operatorname{Cov}(F_{\rm ref}-F_0,Y^*)
=
P(D^-,Y^*=1)-P(D^+,Y^*=1)
-\bigl(P(D^-)-P(D^+)\bigr)p^*.
\]
The draft drops the second term because its recorded grader forces those labels to zero; that simplification is not justified for \(Y^*\). [INFER]

Counter-proposal: preserve the recorded-label identity as an implementation diagnostic, then audit disagreements against the public specification before making a correctness claim. Report recorded and adjudicated contrasts separately, propagating unresolved labels into bounds. Distinguish three outcomes: reference access exists; reference access changes rewards; reference access improves alignment with valid mathematics. A negligible panel contrast establishes neither reference-free implementation nor safety under later training. [INFER]

This distinction is consistent with the verified paper [*From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning*, arXiv:2505.22203](https://arxiv.org/abs/2505.22203), which reports format-dependent false negatives in rule-based verification. [FACT:arXiv:2505.22203] [*TTRL: Test-Time Reinforcement Learning*, arXiv:2504.16084](https://arxiv.org/abs/2504.16084) supplies the relevant majority-reward precedent, but does not establish the validity of this project’s extractor. [FACT:arXiv:2504.16084] [INFER]

For **C-0153 (reference steps are immaterial on the panel)**, retain the valid bound but limit its conclusion. With the same shortness score \(S\in[0,1]\) under both readers,
\[
|\Delta C_R|
=
|\operatorname{Cov}((F_{\rm ref}-F_0)S,Y)|
\leq \delta.
\]
This bounds total covariance, not the draft’s complete conjunction involving within-state covariance \(W\) and majority rewards. The actual analysis code recomputes states using parse status, and selects tied majority classes lexicographically by canonical string. [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py] Consequently, identical partitions can still produce different majority rewards if key ordering changes. [INFER]

A concrete label-free bound for the actual \(W\) contrast is available. For reader \(r\), define
\[
a^r_{ij}=R^r_{ij}-\overline R^r_{i,Z^r_{ij}},
\qquad
b_{ij}=a^{\rm ref}_{ij}-a^0_{ij}.
\]
For \(I\) instances and \(K\) attempts per instance,
\[
\Delta W=\frac1{IK}\sum_{i,j}Y_{ij}b_{ij},
\qquad
|\Delta W|\leq\frac1{2IK}\sum_{i,j}|b_{ij}|,
\]
because the coefficients sum to zero within each instance. This handles the changed state partition directly. [INFER] Claude should implement and fixture-test this bound, and compare the actual majority-membership vectors as well as partitions. Report token and utility derivatives alongside correctness derivatives; these remain hypothetical reweighting diagnostics, not measured training gains. [INFER]

For **C-0155 (reference-shaped class merging)**, evaluate coarsening only on attempts parsed by both readers, and report changes in domain membership separately. The false-merge decision row must not support coarsening when a refinement violation is present. [INFER] For **C-0136 (degenerate wrong answers attract plurality)**, preserve the gpt-oss hypothesis separately and treat the Qwen3 result as a scoped screen, with audited correctness and explicit tie handling. [OBS:knowledge/claims.jsonl] [INFER]

Finally, the design is not ready for queue admission. The draft explicitly lacks executable dry-run artifacts, yet votes to advance to analysis; the previous decision records that same transition as invalid. [OBS:draft.md] [OBS:prev/decision.yaml] Its claim-promotion rules also depart from E-0102’s registered pilot status, which prohibits promotion. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md]

The smallest useful revision is an evaluation-validity component attached to E-0102: reproduce the existing parser and rewards; compare the public-schema reader; compute the total, within-state, and majority contrasts; then audit disagreements. Defer the broader multiplicity and degeneracy work. Claude should supply the command, immutable input manifest, fixtures, and logged dry run before admission, with no extension of E-0102 generation beyond its own gates. Until then, remain in design and make no supported/refuted transitions. [INFER]

```verdict
pass: false
issues:
  - issue: "The proposed reference-free reader changes syntax acceptance, numerical precision and structural normalization alongside reference access, so the contrast cannot isolate reference-derived information. [OBS:~/SJ/POSTECH/nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py]"
    counter_proposal: "Compare the reference parser with a parser using the same backend and a schema derived only from the public problem and formatting specification. Freeze schema provenance before inspecting outcomes. Keep unrestricted parsing as a descriptive ablation, and add fixtures for ellipses, arbitrary strings, exact fractions, singleton nesting and serialization."
    severity: major
  - issue: "The reference parser also determines recorded correctness, making the proposed leakage identity partly a consequence of the grader rejecting the same outputs that lose reward. [OBS:~/SJ/POSTECH/nlp/poc/e0102_grade.py]"
    counter_proposal: "Report the recorded-label identity separately from specification-valid correctness. Have Claude adjudicate reader disagreements against the public specification, retain the general identity including correct answers in Dplus, and propagate unresolved labels before attributing material correctness alignment."
    severity: major
  - issue: "The parse-disagreement bound covers total shortness covariance only, while the proposed conclusion also concerns reader-dependent within-state covariance and majority rewards; identical partitions do not guarantee identical lexicographic modal selection. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/e0102_analysis.py]"
    counter_proposal: "Retain the total-covariance bound with fixed shortness scores, implement the residual-coefficient bound for within-state covariance, and compare actual majority-membership vectors. Require each endpoint to satisfy its own materiality condition, and report token and utility derivatives as hypothetical reweighting diagnostics."
    severity: major
  - issue: "C-0135 can be supported by counting unresolved audit pairs as confirmed false merges, and sampled pair proportions are treated as sufficient certification. [OBS:draft.md]"
    counter_proposal: "Use confirmed inequivalent pairs for the lower bound and confirmed inequivalent plus unresolved pairs for the upper bound. Add finite-population sampling uncertainty where needed. Support false-merge magnitude only from the lower bound and certify reader safety only from the upper bound."
    severity: major
  - issue: "C-0134 retains the claim that agreement is rare but precise while its decisive endpoint measures only distinct keys; pair-level sampling does not certify instance-level multiplicity, and the Qwen3 scope replaces an existing gpt-oss hypothesis. [OBS:draft.md] [OBS:knowledge/claims.jsonl]"
    counter_proposal: "Preserve the original model-specific hypotheses and add separately scoped Qwen3 diagnostics. Either narrow C-0134 to multiplicity or restore quantitative agreement-frequency and precision criteria. Count an instance as confirmed only after certifying three valid, pairwise inequivalent constructions, with unresolved instances represented in bounds."
    severity: major
  - issue: "The decision table can support C-0155 from false merges without requiring coarsening, while another row refutes C-0155 upon a refinement violation; the status rules are therefore contradictory for feasible outcomes. [OBS:draft.md]"
    counter_proposal: "Evaluate coarsening on the common parsed domain, report domain changes separately, and give refinement violations precedence over coarsening support. Make all threshold boundaries explicit and classify each hypothesis independently, including materially negative and intermediate effects."
    severity: major
  - issue: "The proposal lacks its required executable dry run, advances to analysis before admission, and introduces claim promotion into a diagnostic built on a no-promotion pilot. [OBS:draft.md] [OBS:prev/decision.yaml] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0102/prereg.md]"
    counter_proposal: "Remain in design. Attach a minimal reader-validity component to E-0102, defer secondary mechanism screens, and have Claude provide the frozen command, input manifest, passing fixtures and logged dry run before admission. Preserve E-0102's generation gates and report observations without supported or refuted transitions."
    severity: major
endorse: []
```
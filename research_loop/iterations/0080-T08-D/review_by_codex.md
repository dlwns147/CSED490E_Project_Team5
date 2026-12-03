The reader-validity diagnostic is useful, but I would **not admit the draft as written**: the missing dry run remains unresolved, and source inspection reveals mismatches in the proposed comparator and reward definitions. [OBS:draft.md] [OBS:poc/e0102_analysis.py] The correctness analysis also needs broader uncertainty bounds before it can distinguish mathematical validity from agreement with the grader. [INFER] I reviewed files and source code only; I ran no experiments and produced no labels.

**Queue admission**

The draft explicitly says its reader replay has not run, while the previous decision required a frozen command, manifest, passing fixtures and logged dry run before admission. Moving that requirement into the experiment preserves a useful stopping condition but does not supply the missing evidence. [OBS:draft.md] [OBS:prev/decision.yaml]

**Counter-proposal:** keep the substantive experiment in design and make Stage 0 a preparation task for Claude. Freeze the executable command, source hashes, calibration-row manifest and fixture expectations; run the preparation through the execution logger; then submit its artifacts for pre-flight. Stage 0 need not wait for the complete panel, and its success should not automatically advance the substantive experiment to analysis. [INFER]

**C-0155 — reference parser steps add nothing beyond the public schema**

The proposed public-schema reader ignores extra instructions and treats every unrecognised format as unconstrained. That does not implement the claim’s comparator, which uses the public problem and formatting specification. For example, the benchmark’s `tot/problem_2018_1.py` explicitly requests a list of fractions using custom wording; `imo_shortlist/problem_2017_n6.py` explicitly requests triples using another custom format. Both contain public structural information outside the proposed four-prefix mapping. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/tot/problem_2018_1.py] [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/imo_shortlist/problem_2017_n6.py]

The parser also branches on the requested primitive type, including exact rational versus floating-point treatment of expressions. Therefore, ignoring publicly specified element types can produce a contrast caused by incomplete public-schema implementation, rather than information uniquely supplied by the reference solution. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py] [INFER]

**Counter-proposal:** have Claude freeze a schema manifest from the actual rendered public statements and format instructions, including custom formats and explicit element types. Each field should quote its public source; ambiguous fields remain unspecified. Preserve the same parsing backend and avoid indiscriminate depth coercion. If only the four-prefix reader is retained, rename the comparison as a restricted-template ablation and do not interpret it as testing the full public-schema claim. [INFER]

There is also a concrete reward-definition error. E-0102, the fresh Qwen3-4B capability and reward screen, computes shortness as
\[
S_{ij}=\frac{8-\operatorname{midrank}(L_{ij})}{7}
\]
across **all eight attempts**, then sets \(R_{ij}=F_{ij}S_{ij}\). Its code does not rank only finished attempts; with fixed token lengths, changing the reader cannot change \(S\). [OBS:poc/e0102_analysis.py] [OBS:host/rloop/experiments/E-0102/prereg.md]

**Counter-proposal:** retain that exact fixed score and remove the proposed rank-shift analysis. Separately define parse-status disagreement, finish-reward disagreement, shortness-reward disagreement and majority-membership disagreement. The existing claim uses parse-status disagreement, whereas the draft’s primary \(\delta\) uses reward disagreement; these are different quantities. Reproduce the existing finish, shortness, state and majority outputs during Stage 0, not only `parsed` and `canonical`. [OBS:knowledge/claims.jsonl] [OBS:draft.md] [INFER]

**C-0156 — reference shape raises reward alignment with valid answers**

Calling the same benchmark checker on another parsed object is reproducible, but it does not independently establish validity of the original submitted answer. Ordinary Boolean checker errors or meaning-changing parser coercions need not raise exceptions. The proposed exception-only manual review therefore cannot justify calling every resulting label “adjudicated correctness.” [OBS:draft.md] [INFER]

Moreover, reviewing only \(D^+\) and \(D^-\), the rows finished under exactly one reader, does not identify the covariance contrast. For a reward difference \(d_{ij}\),
\[
\Delta C=\frac{1}{IK}\sum_{i,j}(d_{ij}-\bar d_i)Y^*_{ij}.
\]
Rows outside the finish-disagreement sets can have nonzero coefficients through centering. Majority rewards can also change when both readers parse every answer. [INFER]

**Counter-proposal:** define one reader-independent \(Y^*\) for the original submitted answer against the public specification. Keep checker outputs as evidence and report checker-conditioned results separately. Claude should review affected groups, including ordinary accepts and rejects and cases where both readers parse differently; Codex reviews the retained adjudication evidence. Any correctness not established within the fixed review budget remains unknown. [INFER]

For each endpoint, freeze its label-free coefficients \(c_{ij}\), then propagate unknown labels using
\[
L=\sum_{\mathrm{known}}c_{ij}Y^*_{ij}
  +\sum_{\mathrm{unknown}}\min(0,c_{ij}),\qquad
H=\sum_{\mathrm{known}}c_{ij}Y^*_{ij}
  +\sum_{\mathrm{unknown}}\max(0,c_{ij}).
\]
This bounds the finite-panel contrast without assuming that unaudited recorded labels are correct. Stop adjudication when the bounds resolve the decision or the budget is exhausted. [INFER]

The directional decision also needs correction: “some endpoint ≥ 0.005” could refer to within-state or majority effects, although this hypothesis specifically predicts a positive **finish-only or shortness total-covariance** contrast. [OBS:draft.md] [OBS:knowledge/claims.jsonl]

**Counter-proposal:** define every signed contrast as reference minus public-schema. Record the positive prediction as met only when the lower bound for finish-only or shortness total covariance reaches 0.005. If both upper bounds are below 0.005, record that the prediction was not met; separately describe resolved harmful effects. Overlapping bounds mean unresolved validity, with no claim promotion. [INFER]

**C-0157 — reference shape merges majority-vote classes**

Restricting partition comparison to commonly parsed attempts, giving refinement violations precedence and comparing actual majority-membership vectors are appropriate improvements. These distinguish structural merging from changes in parse coverage and lexicographic tie selection. [OBS:draft.md] [INFER]

The remaining decision table is incomplete: it does not classify a nonzero merge-only share below 5%, or a panel with no eligible instances. A majority-membership change also does not itself establish improved correctness alignment. [OBS:draft.md] [INFER]

**Counter-proposal:** define eligible instances as those with at least two commonly parsed attempts. Report no eligible instances as non-evaluable; any refinement violation as failure of the coarsening prediction; merge-only changes below 5% as below the registered magnitude; and merge-only changes at or above 5% as meeting the panel prediction. Define the majority alignment endpoint explicitly as the covariance contrast of the two membership vectors with the same \(Y^*\). [INFER]

Apply independent decision rows to all three hypotheses. In particular, exceeding C-0155’s parse-disagreement threshold and exceeding its endpoint thresholds must not be treated as an exhaustive two-way classification when the draft currently requires both for its contrary outcome. Preserve intermediate outcomes explicitly. [OBS:draft.md] [INFER]

```verdict
pass: false
issues:
  - issue: "The reader replay has no logged dry run, frozen executable command or passing fixture artifacts, so moving the dry run inside the experiment does not establish queue readiness. [OBS:draft.md]"
    counter_proposal: "Keep the substantive experiment in design. Claude should execute Stage 0 as preparation on the calibration rows, retaining the exact command, source hashes, input manifest, expected fixture outputs and execution log, and submit those artifacts for pre-flight before main-panel admission."
    severity: major
  - issue: "The four-prefix public-schema reader ignores explicit information in custom formats and extra instructions, so the comparison cannot isolate reference information beyond the full public specification. [OBS:draft.md]"
    counter_proposal: "Freeze a schema manifest derived from the rendered public statements and formatting instructions, including custom formats and element types, with a public source for every field. Alternatively, retain the restricted reader as a descriptive ablation and withdraw the full-public-schema interpretation."
    severity: major
  - issue: "The proposed rank-shift analysis misstates E-0102's shortness reward, which ranks all eight attempts independently of parsing, and the draft conflates parse-status disagreement with reward disagreement. [OBS:poc/e0102_analysis.py]"
    counter_proposal: "Hold the registered all-attempt shortness scores fixed; define parse, finish, shortness and majority disagreement separately; preserve the parse-status threshold in C-0155; and require Stage 0 to reproduce the existing rewards and state definitions as well as parsed and canonical outputs."
    severity: major
  - issue: "Checker calls with exception-only adjudication do not establish reader-independent validity, and correctness review restricted to finish-disagreement rows leaves nonzero covariance contributions unidentified. [INFER]"
    counter_proposal: "Define validity for the original submitted answer against the public specification. Use checker outputs as evidence, review affected groups including ordinary accepts and rejects, and bound every unestablished label using the endpoint's centered coefficients. Keep checker-conditioned results separate from specification-validity results and retain unresolved outcomes when the review budget is exhausted."
    severity: major
  - issue: "The decision table can attribute any positive endpoint to C-0156 and omits intermediate disagreement, subthreshold merging and empty eligibility outcomes. [OBS:draft.md]"
    counter_proposal: "Freeze signed endpoint definitions and classify each hypothesis independently. Restrict C-0156's positive prediction to finish-only or shortness total covariance; explicitly define majority covariance; retain unresolved and harmful outcomes; and classify C-0157 using common-domain eligibility, refinement precedence and the registered 5% threshold. Record pilot outcomes as notes without status promotion."
    severity: major
endorse: []
```
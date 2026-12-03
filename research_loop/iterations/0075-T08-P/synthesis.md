## Summary

I answered the seven major issues in the gate review and I accept all seven, three of them with changes of my own. The reader replay of E-0102 (the running Part B screen: fresh Qwen3-4B MathConstruct rollouts, 64 problems × 8 attempts, full text logged) was a good diagnostic, but it was over-reaching. It claimed to isolate reference leakage, to settle the majority-vote reward, to promote claims, and to cover multiplicity and degeneracy. The final version is a small evaluation-validity component attached to E-0102. It uses a reader built only from the public problem and format specification, bounds every reward contrast with its own label-free inequality, and adjudicates reader disagreements against the public specification. It makes no claim transitions.

The thread stays in design. A text-only stage cannot produce the dry run, so Claude must supply the frozen command, input manifest, passing fixtures and a logged dry run before queue admission.

I am sure of the code facts only as far as I read the source, and the identities are algebra. Every effect size is reasoning only. The one claim I withdraw is that every reader rejects `\ldots`.

## Responses to the review

**1. The reference-free reader changes syntax, precision and structure along with reference access.** I accept. The draft's ρ_0 (`primitive_type=None`) accepts arbitrary strings and evaluates some expressions in floating point. `parse_answer` also removes outer brackets and unwraps singletons. A contrast against it therefore mixes syntax acceptance, numeric representation, structure and reference access. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py]
- The primary contrast is now ρ_ref against ρ_S. ρ_S uses the same backend, with allowed types and nesting taken only from the public problem statement and the answer-format text that the generator already shows the model. [OBS:poc/e0102_gen.py] [OBS:poc/run_compute.py]
- The source of each schema field is written to a frozen file before any outcome is read. A field with no public source stays unspecified, and ρ_S then applies no constraint to it.
- ρ_0 stays as a descriptive ablation.
- Fixtures cover ellipses (`\ldots`), arbitrary strings, exact fractions against floats, singleton nesting and serialization.
- I withdraw the statements that every reader rejects `\ldots` and that the leakage is "immaterial" on calibration grounds. The 80 calibration rows are unaudited and only motivate the prior.
- A further contrast, ρ_ref against ρ_S, identifies reference dependence beyond the public schema. If the public schema already carries the same information, the contrast is zero by construction. That is a finding, not a failure.

**2. The reference parser also sets the recorded label, so the "leakage identity" partly measures the grader.** I accept. `grade()` returns `correct=False` when parsing fails, so a recorded-label covariance contrast partly measures agreement with the grader. [OBS:poc/e0102_grade.py]
- I use the review's general identity with independently adjudicated correctness Y\*: Cov(F_ref − F_S, Y\*) = P(D⁻, Y\*=1) − P(D⁺, Y\*=1) − (P(D⁻) − P(D⁺))p\*. Here D⁺ holds the rows finished only under ρ_S, D⁻ the rows finished only under ρ_ref, and p\* is the instance mean of Y\*.
- The recorded-label version is reported separately as an implementation diagnostic.
- Claude adjudicates every D⁺ and D⁻ row against the public specification, and unresolved rows propagate into bounds.
- Three outcomes are kept apart: reference access exists (code fact, C-0154), reference access changes rewards, and reference access improves alignment with valid mathematics.
- A negligible panel contrast says nothing about safety under later training.

**3. The bound covers total covariance only, not within-state covariance or majority rewards.** I accept and add an alternative. For fixed shortness scores, the total-covariance bound |ΔC_R| ≤ δ stays, where δ is the share of rows whose reward differs. The review's residual-coefficient bound handles the within-state term W. For reader r let a^r_ij = R^r_ij − mean of R^r over the state of (i,j), and b_ij = a^ref_ij − a^S_ij. Then ΔW = (1/IK)·Σ Y_ij·b_ij and |ΔW| ≤ (1/2IK)·Σ|b_ij|, because the b_ij sum to zero within each instance. I add two points.
- The shortness score S is a rank among finished rows, so it changes when F changes. The total bound is stated "for fixed S", and the actual S-shift is computed exactly and reported.
- The majority reward is checked on the actual membership vectors with lexicographic tie-breaking, not only on partitions.
- Each endpoint (total, within-state, majority) must meet its own materiality condition. Token and utility derivatives are reported as hypothetical reweighting diagnostics, not training gains.

**4. C-0135 counts unresolved pairs as false merges.** I accept. For a census of N pairs with e confirmed inequivalent and u unresolved, q_invalid lies in [e/N, (e+u)/N]. For sampled strata the finite-population (hypergeometric) bound is applied to each end separately. Magnitude is supported only from the lower bound, and reader safety is certified only from the upper bound. An empty merge stratum gives no conditional rate.

**5. C-0134 conflates rarity of agreement with the multiplicity endpoint, and the Qwen3 scope overwrote the gpt-oss claim.** I accept and add an alternative. The original gpt-oss claims C-0133, C-0134 and C-0136 stay unchanged, with notes only. Qwen3 diagnostics become new scoped claims, C-0158 (multiplicity) and C-0159 (degenerate plurality), and they are deferred. The multiplicity claim counts an instance only after Claude certifies three valid, pairwise inequivalent constructions, and unresolved instances enter lower and upper shares. Agreement frequency and precision are not claimed. The deferral also means E-0102's rows are not spent on secondary screens until the validity component has reported.

**6. The decision table is contradictory for C-0157.** I accept. Coarsening is evaluated on the common parsed domain, and domain changes are reported separately. A refinement violation takes precedence and blocks any coarsening or false-merge support. Every threshold boundary is explicit, and each hypothesis is classified independently, including materially negative and intermediate effects.

**7. There is no dry run, the draft advances to analysis, and it promotes claims in a no-promotion pilot.** I accept. The thread stays in design (vote D). The component is attached to E-0102. Its registered generation gates are untouched, and E-0102 remains a pilot with no promotion. [OBS:host/rloop/experiments/E-0102/prereg.md] Nothing here changes any status to supported or refuted. Observations are recorded as notes. Claude must supply the frozen command, input manifest, passing fixtures and a logged dry run on E-0102's 80 calibration rows before admission.

```response
- issue: "Reference-free reader changes syntax, precision and structure along with reference access, so it cannot isolate reference-derived information"
  decision: accept
  reason: "The primary contrast becomes the reference parser versus a same-backend reader whose schema comes only from the public problem and format text, with provenance frozen before outcomes; unrestricted parsing is a descriptive ablation and fixtures cover ellipses, strings, fractions, singletons and serialization."
- issue: "The reference parser also defines recorded correctness, so the leakage identity partly measures the grader"
  decision: accept
  reason: "The recorded-label identity becomes an implementation diagnostic; the correctness claim uses the general identity with independently adjudicated labels, including correct answers in D+, and unresolved labels propagate into bounds."
- issue: "The label-free bound covers total covariance but not within-state covariance or lexicographic majority selection"
  decision: alternative
  reason: "I adopt the residual-coefficient bound for within-state covariance and compare majority membership vectors, and add that the shortness score is itself a rank that moves with finish status, so the total bound is stated for fixed scores and the actual shift is computed exactly."
- issue: "C-0135 counts unresolved audit pairs as confirmed false merges"
  decision: accept
  reason: "The invalid-merge share is an identification interval [e/N, (e+u)/N] with finite-population bounds applied to each end; magnitude is supported from the lower end only and safety certified from the upper end only."
- issue: "C-0134 claims rare-but-precise agreement but measures only distinct keys, and the Qwen3 scope replaces the gpt-oss hypothesis"
  decision: alternative
  reason: "The gpt-oss claims stay untouched; Qwen3 multiplicity becomes a new scoped claim that certifies triplets of valid inequivalent constructions, and the agreement-frequency and precision claims are dropped, with the whole multiplicity and degeneracy work deferred behind the validity component."
- issue: "Decision rows are contradictory for C-0157 (false merges support coarsening while a refinement violation refutes it)"
  decision: accept
  reason: "Coarsening is evaluated on the common parsed domain with domain changes reported separately, refinement violations take precedence, and thresholds and intermediate outcomes are explicit."
- issue: "No dry run, advancing to analysis, and claim promotion inside a no-promotion pilot"
  decision: accept
  reason: "The thread stays in design with a component attached to E-0102, no status transitions are proposed, and Claude must provide the frozen command, manifest, passing fixtures and logged dry run before admission."
```

## Analysis

### What I checked (code and files, read-only)
- **Reference dependence of `Problem.parse`.** It reads the reference solution's primitive type and list depth, then calls `match_list_depth`. This wraps scalars, unwraps singletons, joins strings, or raises "Failed to match correct depth". [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337] [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
- **E-0102's rewards.** The finish-only reward F, the shortness reward R = F·S and the majority classes all derive from `parsed` and `canonical` via that parser. The recorded correctness label comes from the same parse. [OBS:poc/e0102_grade.py:34-73] [OBS:poc/e0102_analysis.py:100-104]
- **Majority ties.** The analysis breaks ties lexicographically by canonical string, so equal partitions can still give different majority rewards if the key ordering changes. [OBS:poc/e0102_analysis.py]
- **Public format text.** The generation client shows the model the benchmark's answer-format specification. [OBS:poc/e0102_gen.py] [OBS:poc/run_compute.py]
- **Answer texts are complete** (everything after `</think>`), so a replay is exact. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]
- **Calibration rows** (80 rows, unaudited, part of a running experiment): 46 of 80 hit the 16,384-token cap, 8 did not parse and 26 parsed. The 8 parse failures are on one instance and contain a literal `\ldots`. Whether other readers also reject `\ldots` is unestablished and is a fixture. These rows give only a weak prior. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model
For instance i with K = 8 rollouts, reward r through reader ρ, and adjudicated correctness Y\*, the first-order accuracy change from reweighting is S(r) = mean_i Cov_i(r, Y\*), with denominator-K moments as in E-0102. [INFER] Let F_ρ be the finish-only reward under reader ρ.
- **Finish-only identity (general).** With D⁺ the rows finished only under ρ_S and D⁻ the rows finished only under ρ_ref, the difference Cov_i(F_ref − F_S, Y\*) equals P_i(D⁻, Y\*=1) − P_i(D⁺, Y\*=1) − (P_i(D⁻) − P_i(D⁺))·p\*_i. [INFER] No term is dropped.
- **Recorded-label version.** Because the recorded grader forces Y = 0 on rows it cannot parse, the D⁺ correct term vanishes. This is a diagnostic of the grader, not of correctness.
- **Total covariance, fixed S.** For R = F·g with g ∈ [0,1] the same under both readers, |Cov_i(ΔR, Y)| ≤ P_i(ΔR ≠ 0), so |ΔC_R| ≤ δ with δ the panel share of rows whose reward differs. When S is a rank among finished rows it shifts with F, so the exact S-shift is computed and reported. [INFER]
- **Within-state covariance.** With the residuals a and b defined in response 3, |ΔW| ≤ (1/2IK)·Σ|b_ij|. [INFER]
- **Majority.** The actual majority-membership vectors are compared, not only the partitions. A coarsening statement applies only on the common parsed domain, and a split by ρ_ref of a pair ρ_S merges is a refinement violation and blocks any coarsening conclusion. [INFER]

### Hypotheses (all remain `hypothesized`; this stage proposes no transitions)
| ID | Mechanism | Unique prediction | Falsified by | Prior |
|---|---|---|---|---|
| C-0155 (boring: reference steps add nothing beyond public schema) | Public format text already tells the model the shape; Qwen3-4B answers rarely differ from it | parse-status difference share δ ≤ 2/512; total, within-state and majority endpoints each below their own 0.005 materiality | δ ≥ 3/512 with any endpoint at or above 0.005, adjudicated | moderate (reasoning, weak calibration prior) |
| C-0156 (reward leakage) | Reference shape rejects some valid answers and the rewards then reflect it | adjudicated Cov shift ≥ 0.005 from the Y\* identity | adjudicated shifts below 0.005, or D⁺ and D⁻ empty | low to moderate (reasoning) |
| C-0157 (reference-shaped merging) | `match_list_depth` merges different-shape answers into one class | on the common parsed domain, partitions differ on ≥ 5% of eligible instances by merges only | identical partitions, or any refinement violation | low to moderate (reasoning) |
| Evaluation artifact (grader) | The recorded label disagrees with adjudicated correctness on reader-disagreement rows | the recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | they agree within 0.005 | unknown |

**Discrimination.** The cheapest measurement is the label-free row-level reward difference (δ plus the b-coefficients) at 0 GPU-hours. It cannot say whether a difference is valid, so the adjudication of D⁺ and D⁻ rows is the second step.

### Power (rule 11)
The primary quantities are exact panel values and deterministic bounds, not sampling tests, so no power gate applies to them. Generalising beyond this panel would be underpowered. With δ = 0.02 spread over 2 of 64 instances, s_D ≈ 0.11 and MDE ≈ 2.80·0.11/√64 ≈ 0.039, above the 0.005 materiality threshold. [INFER] Every statement is therefore scoped to E-0102's 64 development instances (rule 16). Problem-clustered bootstrap intervals are reported as achieved precision only, and none of the decisions depends on them.

### Prior work and the precise delta
- **TTRL** (arXiv:2504.16084) uses majority-vote pseudo-labels as the reward on unlabeled data. [FACT:arXiv:2504.16084] Its label-free status presupposes an extractor that uses no reference information. It does not establish the validity of this project's extractor. [INFER]
- **From Accuracy to Robustness** (arXiv:2505.22203) reports format-dependent false negatives of rule-based verifiers. [FACT:arXiv:2505.22203] It studies gold-answer verifiers. Our question is reference information entering a reward that is supposed to be label-free.
- **MathConstruct** verifies constructions rather than fixed answers. [FACT:arXiv:2502.10197]

## Open questions
- **Does E-0102 finish with all 64 instances graded?** If not, the component is infeasible as designed and goes back to D.
- **Will T06's training reward code reuse `e0102_grade.py`?** Unknown. The cheapest check is to read T06's code when it exists. The answer decides which reader T06 must freeze.
- **Does the public schema fix every field of type and depth?** Unknown. The schema-provenance file answers this before any outcome is read.
- **C-0133 on gpt-oss-120b** still needs a fully logged panel generated without format feedback (thread T05's decision). **Static panel:** it bounds only initial reward misalignment, not training dynamics.

## Ranked shortlist
1. **Reader-validity component attached to E-0102** (0 GPU-hours): reproduce the parser and rewards, compare ρ_ref with the public-schema reader ρ_S, compute the three bounded contrasts, then adjudicate disagreements. This is the only design carried forward.
2. **Disclosure to T06 (C-0154):** its rewards depend on a parser that reads the reference shape.
3. **Deferred:** Qwen3 multiplicity (C-0158) and degenerate plurality (C-0159).
4. **Parked:** C-0149.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0154","kind":"observation","title":"E-0102 label-free rewards use reference-shaped parser","statement":"The running Part B screen E-0102 (fresh Qwen3-4B MathConstruct rollouts, 64 instances by 8 seeds) computes parse status, the finish-only reward F, the termination-controlled shortness reward R = F times the rank shortness score, and majority-vote answer classes with the benchmark parser Problem.parse, which reads the reference solution's primitive type and list depth and coerces or rejects answers to that shape, so these nominally label-free rewards receive reference-derived structural information at reward time, and the same parser also sets the recorded correctness label.","status":"observed","evidence":[{"type":"log","ref":"poc/e0102_grade.py:34-73 (o.parse on answer text; parsed, canonical, F and the recorded label derive from it)"},{"type":"log","ref":"poc/e0102_analysis.py:100-104 (majority classes from canonical, lexicographic ties)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337 (type and depth from config.original_solution)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40 (match_list_depth coercion)"}],"parents":["C-0024","C-0150"],"predictions":["A replay of E-0102's answer texts through a reader built only from the public problem and format specification changes parse status or majority classes on at least one row, or shows that it changes none."],"falsified_by":"E-0102's grading code is shown to call a parser that does not read config.original_solution, or the reward definitions do not use the parsed field.","source":"A"}
{"op":"add","id":"C-0155","kind":"hypothesis","title":"Reference parser steps add nothing beyond public schema","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, replacing the benchmark parser by a same-backend reader whose types and nesting come only from the public problem and format specification changes the parse status of at most 2 of 512 rows, so the shifts of the shortness reward's total covariance, its within-state covariance and its majority-membership reward with adjudicated correctness are each below 0.005 in magnitude, half of E-0102's registered meaningful effect of 0.010.","status":"hypothesized","evidence":[{"type":"log","ref":"host/rloop/experiments/E-0102/results/graded.jsonl (80 calibration rows, unaudited; 8 parse failures on one instance containing a literal ellipsis command)"}],"parents":["C-0024","C-0154"],"predictions":["At most 2 of 512 rows differ in parse status between the benchmark parser and the public-schema reader, and the total-covariance, within-state-covariance and majority-membership contrasts are each below 0.005 in magnitude on the panel, with adjudicated labels and unresolved labels propagated into bounds."],"falsified_by":"At least 3 of 512 rows differ in parse status and at least one of the three contrasts, computed with adjudicated labels and with unresolved labels set against the claim, is at least 0.005 in magnitude.","source":"A"}
{"op":"add","id":"C-0156","kind":"hypothesis","title":"Reference shape raises reward alignment with valid answers","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, the benchmark parser's reference-derived type and depth steps reject some answers that a public-schema reader accepts, and when those rows are adjudicated against the public specification the finish-only or shortness reward under the benchmark parser has at least 0.005 higher covariance with valid correctness than under the public-schema reader, so reference access improves alignment with valid mathematics and not only with the recorded grader.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337"}],"parents":["C-0024","C-0154"],"predictions":["On the adjudicated general identity Cov(F_ref - F_S, Y*) = P(D-, Y*=1) - P(D+, Y*=1) - (P(D-) - P(D+))p*, the panel contrast is at least 0.005 for the finish-only or shortness reward, in the lower-bound reading where unresolved rows count against the claim."],"falsified_by":"The adjudicated contrast is below 0.005 in magnitude in the reading that is most favourable to the claim, or both D+ and D- are empty.","source":"A"}
{"op":"add","id":"C-0157","kind":"hypothesis","title":"Reference shape merges majority-vote classes","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, restricted to attempts parsed by both readers, the benchmark parser's reference primitive type and list-depth coercion merge answers that the public-schema reader keeps apart, so its majority partition is a coarsening of the public-schema partition and differs from it on at least 5% of instances with two or more commonly parsed attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40"}],"parents":["C-0024","C-0154"],"predictions":["On the common parsed domain the two partitions differ on at least 5% of eligible instances, only through merges, with no pair split by the benchmark parser and merged by the public-schema reader."],"falsified_by":"The partitions are identical on every eligible instance, or at least one pair is split by the benchmark parser but merged by the public-schema reader.","source":"A"}
{"op":"update","id":"C-0024","notes":"Iteration 75 P (thread T08), after the gate review: the standalone replay of E-0101's stored gpt-oss-120b rows is dropped after three gate rejections (stored suffixes, reference-derived format feedback, the fresh-generation directive). The reader question is reduced to a validity component attached to E-0102's fully logged Qwen3-4B panel: reproduce the benchmark parser, compare it with a same-backend reader whose schema comes only from the public problem and format text, bound the total, within-state and majority reward contrasts, and adjudicate disagreements against the public specification. Hypotheses C-0155, C-0156 and C-0157 stay hypothesized; no status transitions are proposed. C-0149 is parked."}
{"op":"update","id":"C-0133","notes":"Iteration 75 P (thread T08): no test inside T08. The gpt-oss-120b ASC-2 question needs a fully logged gpt-oss MathConstruct panel generated without format feedback (thread T05's decision). The claim and its predictions are unchanged."}
{"op":"update","id":"C-0134","notes":"Iteration 75 P (thread T08): statement unchanged and still gpt-oss-specific. A Qwen3 multiplicity diagnostic is deferred as the separate claim C-0158 and would not test this claim's agreement-frequency and agreement-precision predictions."}
{"op":"update","id":"C-0135","notes":"Iteration 75 P (thread T08): statement unchanged. Any audit of newly merged pairs reports the identification interval [e/N, (e+u)/N] (e confirmed inequivalent, u unresolved, N pairs), with finite-population bounds on each end; magnitude is supported only from the lower end and reader safety certified only from the upper end."}
{"op":"update","id":"C-0136","notes":"Iteration 75 P (thread T08): statement unchanged and still gpt-oss-specific. A Qwen3 degenerate-plurality screen is deferred as the separate claim C-0159."}
{"op":"add","id":"C-0158","kind":"hypothesis","title":"Qwen3 valid constructions are multiple per instance","statement":"On fresh tool-free Qwen3-4B MathConstruct rollouts (E-0102, 8 per instance) in the no-check setting, on instances with at least 3 correct attempts at least half contain three valid, pairwise inequivalent constructions that Claude certifies against the public specification, with unresolved instances reported in lower and upper shares.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2502.10197"}],"parents":["C-0134"],"predictions":["Among at least 10 eligible E-0102 instances, the certified lower share with three valid pairwise inequivalent constructions is at least 0.5."],"falsified_by":"The upper share of instances with certified triplets is below 0.5, or fewer than 10 instances are eligible, which makes it infeasible.","source":"A"}
{"op":"add","id":"C-0159","kind":"hypothesis","title":"Qwen3 wrong answers collide on degenerate objects","statement":"On fresh tool-free Qwen3-4B MathConstruct rollouts (E-0102, 8 per instance) in the no-check setting, the plurality class under the public-schema reader is a degenerate parsed object (empty object, scalar zero, all-equal elements) on at least 5% of instances with two or more parsed attempts, with ties handled explicitly and correctness audited.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"C-0136 scoped to the Qwen3 panel"}],"parents":["C-0136"],"predictions":["Degenerate plurality on at least 5% of eligible instances, with negative covariance with audited correctness there."],"falsified_by":"The degenerate share is below 5% with audited correctness, or fewer than 10 mixed instances make it infeasible.","source":"A"}
{"op":"update","id":"C-0149","status":"parked","notes":"Iteration 75 P (thread T08): parked as a feasibility decision, not a falsification. Its population (E-0101's stored gpt-oss-120b rows with reference-derived format feedback and stored suffixes) is outside the standard setting. Revive if thread T05 produces a fully logged gpt-oss-120b MathConstruct panel generated without format feedback."}
```

```refs-jsonl
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.22203","title":"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
```

```matrix-csv
arXiv:2504.16084,"TTRL: Test-Time Reinforcement Learning","RL on unlabeled test data, math benchmarks","majority answer over N samples is a usable pseudo-label; answers comparable by rule-based extraction","majority-vote reward drives self-improvement without labels","empirical, Qwen-family models, AIME/AMC/MATH","answer equality ill-defined for structured construction answers; extractor may use reference information","Part B baseline; our delta: the construction-answer reader behind its majority classes reads the reference shape"
arXiv:2505.22203,"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning","verifiers for RL with verifiable rewards in math","gold answers available; verifier compares response to gold","rule-based verifiers give format false negatives; model-based verifiers are hackable","empirical static and RL training studies","verifier precision and recall vary with format and policy strength","closest work on reader errors in RL rewards; our delta is reference information in nominally label-free rewards and separating it from format enforcement"
```

```concept
flowchart LR
  G["E-0102 rollouts (64 x 8, full text)"] --> X[answer text after think]
  X --> P["benchmark parser: reference type + depth"]
  X --> S["public-schema reader, same backend (changed)"]
  X --> U[unrestricted reader, descriptive]
  P --> R1[F, R = F*S, majority membership]
  S --> R2["F, R, majority membership (changed)"]
  R1 --> D["bounds: dC_R, dW, majority vectors"]
  R2 --> D
  D --> A["adjudicate D+ / D- vs public spec"]
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): reader-validity component attached to E-0102 (T08)

- Type: diagnostic (exact panel-level evaluation-validity check; Part B, standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157 (observations recorded as notes; no status transitions); reports C-0154.
- Question (one sentence): On E-0102's fresh, fully logged Qwen3-4B MathConstruct rollouts, does replacing the benchmark parser, which reads the reference solution's shape, with a same-backend reader whose schema comes only from the public problem and format specification change the label-free rewards (finish-only F, shortness R = F·S, majority membership), and is any change aligned with valid mathematics rather than with the recorded grader?
- Depends on: E-0102 (running). It adds no generation and does not alter E-0102's registered gates. Pilot status: observations only, no promotion.
- Scope: Qwen3-4B, E-0102's 64 development instances × 8 seeds, 16,384-token cap. Panel-level statements only.
- Admission requirement: before queue admission Claude supplies the frozen command, an immutable input manifest (code commit, parser repository revision, row hashes), passing fixtures, and a logged dry run on E-0102's 80 calibration rows. Codex reviews them; until then the thread stays in design.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0155 no effect beyond public schema | δ ≤ 2/512; total, within-state and majority contrasts each below 0.005 in magnitude (adjudicated, unresolved propagated) | δ ≥ 3/512 and some contrast ≥ 0.005 |
| C-0156 reference access improves alignment with valid mathematics | adjudicated finish-only or shortness contrast ≥ 0.005 in the lower-bound reading | adjudicated contrast below 0.005 in the favourable reading, or D⁺ and D⁻ empty |
| C-0157 reference-shaped merging | on the common parsed domain partitions differ on ≥ 5% of eligible instances by merges only | identical partitions, or any refinement violation (which takes precedence) |
| Grader artifact | recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | agree within 0.005 |
| Infrastructure artifact | a fixture fails or ρ_ref does not reproduce stored `parsed` and `canonical` exactly | none |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 development panel, 64 instances x 8 seeds)
tier: diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: row_level_reward_difference_share_delta
bound_total: "|dC_R| <= delta for fixed shortness scores; the shift of S itself is computed exactly"
bound_within: "|dW| <= (1/(2IK)) * sum |b_ij|, b_ij = a_ref_ij - a_S_ij, a = reward minus its state mean"
materiality: 0.005 per endpoint (half of E-0102's registered W effect 0.010)
C-0155: {delta_rows_lte: 2, abs_dC_R_lt: 0.005, abs_dW_lt: 0.005, abs_dMAJ_lt: 0.005}
C-0156: {adjudicated_dS_gte: 0.005, falsified_if_Dplus_and_Dminus_rows: 0}
C-0157: {partition_change_share_gte: 0.05, refinement_violations: 0}
```

## Design
- **Manipulated variable: the reader.**
  - ρ_ref: E-0102's `o.parse`. It must reproduce the stored `parsed` and `canonical` on all rows.
  - ρ_S (primary comparison): the same balanced last-box extraction and the same parsing backend, with allowed primitive types and nesting depth taken only from a frozen schema file. Each field lists its public source (problem statement or answer-format text shown to the model), recorded before any outcome is read. A field without a public source is left unspecified and unconstrained.
  - ρ_0 (descriptive ablation): `parse_answer(s, primitive_type=None)`, which accepts arbitrary strings and evaluates some expressions in floating point.
  - ρ_T (descriptive): whitespace-stripped last balanced box text.
- **Controlled variables.** Identical rows and answer texts, finish reasons, think closure, token lengths, and E-0102's rank score S unless it must be recomputed after F changes (reported both ways). States Z are built with each reader's own submission status. The recorded offline grader is read after all reader outputs are fixed.
- **Strongest simple baseline.** The status-quo ρ_ref rewards as E-0102 computes them, paired row by row.
- **Seeds and bootstrap.** Generation seeds are E-0102's 8 per instance. Bootstrap seed 20261207, B = 20,000, clustered by source family, as achieved precision only.
- **Fixtures (Stage 0, on the 80 calibration rows, before the main panel is read):**
  1. ρ_ref reproduces stored `parsed` and `canonical` on all 80 rows.
  2. Planted shape mismatch: a flat list is rejected or coerced by ρ_ref and parsed by ρ_S when the schema allows it.
  3. Fixtures for the ellipsis command, arbitrary strings, exact fractions against floats, singleton nesting and unwrapping, outer-bracket removal, and serialization.
  4. 10⁴ synthetic panels: the general identity holds to 1e-12; |ΔC_R| ≤ δ holds with fixed S; the ΔW residual bound holds on every panel.
  5. ρ_S runs with `config` replaced by an object that raises on any attribute access.
  6. Permuting Y leaves δ, D⁺ and D⁻ membership, partitions and majority vectors unchanged.
  7. Set-order test: `\{1,2\}` and `\{2,1\}` are separate under ρ_ref and ρ_S.
  8. Majority fixture: identical partitions with a different key order give different lexicographic ties, and the membership-vector comparison detects it.
  9. End-to-end dry run on the 80 rows with `jobs.jsonl` and the manifest.

  Any failure stops the run as infeasible.

## Metrics
- **Primary (label-free, computed first).** δ (share of 512 rows whose reward differs), the D⁺ and D⁻ counts, the b-coefficient sum for ΔW, and the majority membership vector differences.
- **Secondary (labels read afterwards).** Recorded-label contrasts (implementation diagnostic) and adjudicated contrasts for total covariance, within-state covariance and majority membership, with unresolved labels propagated into lower and upper values. Token and utility derivatives are reported as hypothetical reweighting diagnostics, not training gains.
- **Traces.** Finish reasons, cap share, think closure, parse error messages by reader, and eligible-instance counts.
- **Audit (Claude labels, Codex audits the labels).** Strata: (a) all D⁺ and D⁻ rows, with the rejected answer checked against the public specification; (b) pairs merged by ρ_ref and not by ρ_S. Each stratum is a census if it has ≤ 60 items, otherwise a uniform sample of 60 without replacement (seed 20261207). Labels are equivalent, inequivalent, grading failure and unresolved. The invalid-merge share is reported as [e/N, (e+u)/N] with finite-population bounds on each end.

## Decision rule
All outcomes are recorded as observations in claim notes. No claim moves to supported or refuted from this pilot.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Fixture fails, or E-0102 incomplete | infeasible | none | D |
| δ ≤ 2/512 and all three endpoints below 0.005 in the adjudicated and recorded readings | no material reference effect on this panel | none (note on C-0155) | tell T06 the panel shows no material difference; recommend freezing ρ_S anyway |
| Recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | grader artifact | none | tell T06 to repair the grader before using recorded labels |
| Some endpoint ≥ 0.005 in the adjudicated reading | reference access changes rewards in a way aligned with valid mathematics | none (note on C-0156) | T06 reports both readers; later design |
| Some endpoint ≥ 0.005 in the recorded reading only | alignment with the grader, not with valid mathematics | none | T06 freezes ρ_S |
| Refinement violation present | type-dependent parsing, not coarsening | none (note on C-0157); precedence over merge outcomes | A analyses the violating pairs |
| Partitions differ on ≥ 5% by merges only, no violation | reference-shaped merging | none (note on C-0157) | T06's majority arm reports both readers |
| Contrasts straddle a threshold | imprecise | none | record as imprecise |
| Fewer than 10 eligible instances for any secondary screen | infeasible on this panel | none | report only |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: under 1 CPU-hour for the replay plus the audit (≤ 120 items), within 4 hours of E-0102's completion.

## Pseudocode
```
stage0: load 80 calibration rows; run fixtures 1-9; any fail -> STOP INFEASIBLE
step1: assert E-0102 graded.jsonl has 512 rows and full generations exist; write manifest
step2: freeze schema file with the public source per field BEFORE reading any outcome
step3: per row: rho_ref (re-derived), rho_S, rho_0, rho_T -> parsed flag, canonical key, F, R, majority membership
step4: label-free: delta, D+, D-, b-coefficient bound, membership vectors, refinement violations, eligible counts
step5: read recorded labels: recorded contrasts; Claude adjudicates strata (a),(b); Codex audits; adjudicated contrasts with bounds
step6: results.md (readers side by side), jobs.jsonl, manifest; cleanup
```
~~~

~~~brief
**What changed.** The reader question is now a small validity check attached to the running Part B screen, after the review showed the earlier design could not separate reference leakage from format enforcement or grader artifacts.
**Question.** Do the label-free rewards in Part B's screen (finish-only, shortness, majority vote) depend on the reference solution's answer shape, and is any such dependence aligned with valid mathematics?
**Result.** The benchmark parser used for those rewards reads the reference solution's answer type and nesting, and the same parser sets the recorded correctness label. We propose a zero-GPU replay of E-0102 (fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts). It compares that parser with a reader built only from the public problem and format text. Label-free bounds limit how much each reward can change, and a manual audit against the public specification checks whether changes are valid. Multiplicity and degenerate-answer questions are deferred.
**Why we think so.** Code reading and algebra only. The 80 unaudited calibration rows give a weak hint that the effect is small.
**What would prove it wrong.** Three or more rows differ and an adjudicated reward-correlation shift of at least 0.005 appears (the reference matters), or the recorded and adjudicated results disagree (the grader is the problem).
**Disagreements.** None remaining on direction. We adopted the reviewer's seven fixes, two with changes of our own. No claim status changes.
**Next.** Stay in design. Claude must supply the frozen command, manifest, passing tests and a logged dry run; then about 1 CPU-hour plus a small audit, 0 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not a policy.
- **C-0054 (shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct (audited E-0047). It falls back to one attempt on Euler and word problems.
- **C-0031.** On corrected word-problem evaluation, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:** shorter thinking chains are preferred for final-answer math (arXiv:2505.17813); adaptive stopping of self-consistency (arXiv:2305.11860); MathConstruct verifies constructions rather than fixed answers (arXiv:2502.10197); majority-vote test-time reinforcement learning, TTRL (arXiv:2504.16084); rule-based verifiers give format-dependent false negatives (arXiv:2505.22203).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** The unaudited fresh run E-0100 recorded the existing restart rule at 53.3% accuracy for 14.28 thousand tokens, one attempt at 50.7% for 10.53 thousand, and ASC-2 (stop when two answers agree, otherwise buy a third) at 54.1% for 27.09 thousand. Live hypotheses (reasoning only): C-0144 (late answers are less precise than restarts), C-0145 (failures are mostly early stops), and C-0113 and C-0114 (declining versus constant submission hazard). The method candidate is C-0146, a cross-fitted cutoff restart.

**Thread T08 (C-0024: the answer reader is part of the policy or reward).**
- **Code observation, C-0154.** The Part B screen E-0102 computes its finish-only, shortness and majority-vote rewards, and its recorded correctness label, with the benchmark parser, which reads the reference solution's answer type and list depth.
- **Competing explanations (reasoning only).** C-0155: reference steps add nothing beyond the public format text. C-0156: reference access improves alignment with valid mathematics. C-0157: reference shape merges majority classes. A grader artifact is a fourth possibility.
- **Test.** A zero-GPU replay of E-0102 comparing the benchmark parser with a same-backend reader built from public information, with label-free bounds and an audit of disagreements against the public specification. No status changes are proposed.
- **Earlier code observations.** The gpt-oss MathConstruct generator feeds reference-derived format errors back to the model (C-0150), and its stored answers may be truncated at 3,000 characters (C-0151).

**Part B (thread T06, C-0101: label-free training of Qwen3-4B).** The untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138 (restart at a cutoff). The rivals are C-0140 (lower reasoning effort) and C-0141 (a smaller-model-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds Euler reduction menus and longer runtimes; operator or witness interventions and constraint compilation on MathConstruct; unidentifiable zero-inflated failure models; hint-adoption mixtures and provenance-gated hints; proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints; and the infeasible Lean resource ladder. Stored-row diagnostics in threads T01, T02 and T04 were stopped for missing metadata. C-0137 (the reader inside the word-problem hint loop) is parked. C-0149 (a negligible reader contrast on stored gpt-oss rows) is parked as a feasibility decision: those rows carry format feedback and truncation, and it returns only with a fully logged gpt-oss panel generated without format feedback. A standalone replay of those stored rows was dropped after three gate rejections.
## Open questions and next step
- **Do Part B's label-free rewards use reference information, and does it help or only match the grader?** We don't know yet. The cheapest check is the zero-GPU replay on E-0102's rows after Claude supplies the frozen command, fixtures and a logged dry run.
- **Does ASC-2's text reader handicap it on gpt-oss-120b?** We don't know yet. The cheapest test is the same replay on a fully logged gpt-oss panel generated without format feedback, if T05 produces one.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0155
    key_solution: null
    why: "Whether Part B's label-free rewards depend on the reference answer shape, and whether that helps or only matches the grader, is the first thing to settle; the boring explanation (no effect beyond the public format text) is the one to beat."
```

## Vote
The review's central point holds. The previous design asked one replay to separate reference leakage, format enforcement, grader artifacts, multiplicity and majority effects, and it did so without a dry run. The reduced component answers a narrower question with bounds that match each endpoint. It cannot be admitted until Claude supplies the frozen command, manifest, fixtures and a logged dry run, so the correct next stage is a redesign (D), not analysis (A). Priority stays normal, because T06's training has not started and the check costs no GPU time.

```vote
next: D
focus: [C-0155, C-0156, C-0157]
reason: "Redesign is needed before admission: Claude must supply the frozen command, input manifest, passing fixtures and a logged dry run for the reader-validity component attached to the running Part B screen E-0102, which compares the benchmark parser (reads the reference answer shape) with a public-schema reader and adjudicates disagreements."
est_cost_gpu_h: 0
unresolved_fatal: ["No frozen command, input manifest, passing fixtures or logged dry run exist yet for the reader-validity component; Claude must supply them before admission"]
kill: []
park: [C-0149]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "Design reviews keep rejecting this thread because a text-only stage cannot produce a dry run. Please let Claude run the fixtures and a dry run on E-0102's 80 calibration rows (CPU only, minutes) before the next gate. Also note that E-0102's label-free rewards and its recorded correctness label come from a parser that reads the reference solution's answer shape, which matters for every label-free arm in thread T06."
```
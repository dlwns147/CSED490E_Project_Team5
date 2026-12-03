I'm finalizing the Stage P answer for thread T08. I checked `get_depth` in the benchmark's `utils.py` first. The reviewer is right that it measures recursive container nesting, so I'm accepting all five issues and writing the revised design now.

## Summary

This is the final Stage P for thread T08. T08 asks whether the "label-free" rewards in E-0102 (the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts) quietly use the reference solution's answer shape. The reviewer raised two major and three minor issues. I checked the major depth point against the source and accept all five.

- **Depth rule.** `get_depth` returns 0 for a non-container, and for a list or tuple it returns 1 plus the common depth of its elements. It returns `None` for mixed depths. One tuple of scalars therefore has depth 1, and a list of such tuples has depth 2. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py:45-55] The draft's "pairs, tuples, matrix or grid → 2" conflated entry count with nesting. The manifest depth is now defined recursively, with fixtures frozen before the manifest is built.
- **All-fields-match branch.** When every type and depth field matches explicitly, the primary contrast is exactly zero. That excludes the registered positive and negative effects, so it counts as failed predictions, not "non-evaluable".
- **Smaller fixes.** "Per-flip bound" becomes "upper sensitivity bound". Unknown-label uncertainty is reported as a width. Adjudication outcomes and sign disagreement are frozen. The semantic audit of merged pairs is dropped.

The evidence is source reading and derivation only, and no numbers were produced. Confidence that the design is executable as written is moderate-to-high. Whether the replay gates pass is exactly what P0 measures.

## Responses to the gate review

**Issue 1 (major): manifest depth conflates entry count with nesting.** I accept. I verified `get_depth` in the source. The public reader built from the draft's rule would have produced artificial conflicts, so any "effect" could have been a manifest error.
- **New rule.** A scalar answer has depth 0. Each explicitly required container (list, set, sequence, tuple, pair) adds one level.
- **Pair versus collection.** A single pair or tuple has depth 1. A collection of pairs or tuples has depth 2.
- **Matrices and grids.** Depth follows the stated serialization: a list of rows has depth 2, and a flat string has depth 0.
- **Ambiguity.** Empty, mixed-depth or unstated representations are marked unspecified, which mirrors `get_depth` returning `None`.
- **Fixtures.** The fixtures `(1,2)→1`, `[(1,2),(3,4)]→2`, `[[1,2],[3,4]]→2`, `{1,2,3}→1`, `5→0`, `[]→unspecified` and `[1,[2]]→unspecified` are written and hashed before the manifest is built. P0 fails if the manifest rule disagrees with the recursive rule on any of them.

**Issue 2 (major): the all-fields-match branch contradicts the registered predictions.** I accept. With identical extraction and parsing code and identical shape arguments, every reward is identical and the primary contrast is exactly 0. The registered falsifiers then apply:
- **C-0155.** Its empirical prediction is met.
- **C-0156 and C-0163.** Each has both upper bounds below τ = 0.005, which is the registered falsifier, so each is failed on this panel.
- **C-0157.** Identical partitions give a merge-only share of 0, below 5%, so it fails when eligible instances exist. With no eligible instance it is non-evaluable.
- **Statuses.** All ledger statuses stay `hypothesized`, because this is pilot tier with no claim promotion. The conclusion needs no correctness labels.

**Issue 3 (minor): power paragraph.** I accept. The 0.0017 figure is an upper sensitivity bound per flipped row. Contributions can be smaller or cancel. The deterministic identification width is H_E − L_E = Σ over unknown rows of |c^E_ij|. It is reported before adjudication and after each review batch. Reviewed-but-unresolved answers stay unknown.

**Issue 4 (minor): grader-artefact rule.**
- I accept the reviewer's proposal. Adjudications take exactly one of valid, invalid or unresolved, and unresolved rows stay in [L, H].
- A sign disagreement between the recorded-label and Y\* contrasts requires intervals that exclude zero on opposite sides.
- A grader repair directed at T06 requires a demonstrated discrepancy with retained specification-based evidence, which Codex audits. An unresolved interval is not sufficient.

**Issue 5 (minor): the semantic audit of merged pairs has no estimand.** I accept the first option. Semantic pair adjudication is omitted. C-0157 is decided by the exact structural partition test, and any semantic reading of the merges is left to future work. The merge audit is removed from P1, and the 160-answer review cap applies only to Y\* adjudication.

```response
- issue: "P0 assigns depth 2 to pairs and tuples, although the benchmark measures recursive container nesting, so the public comparator can manufacture the effects attributed to reference shape."
  decision: accept
  reason: "I verified that get_depth returns 1 plus the common element depth and None for mixed depths, so one tuple of scalars is depth 1; the manifest depth is now recursive, separates a single pair from a collection of pairs, marks ambiguous representations unspecified, and its fixtures are frozen and hashed before the manifest is built."
- issue: "The all-fields-match branch calls the signed-effect claims non-evaluable although identical reader operations give exact zero contrasts, and identical partitions contradict the merge prediction."
  decision: accept
  reason: "Exact zero contrasts by construction meet C-0155's empirical prediction, fail C-0156 and C-0163 on this panel and fail C-0157 when eligible instances exist (non-evaluable otherwise), with all statuses kept hypothesized under the pilot rule and no labels needed."
- issue: "The power paragraph treats an upper per-flip sensitivity bound as a detectable resolution."
  decision: accept
  reason: "The quantity is renamed an upper sensitivity bound, the identification width is reported as the sum of absolute coefficients over unknown rows, and reviewed-but-unresolved answers stay unknown."
- issue: "The grader-artefact rule does not define sign disagreement for partially identified contrasts or preserve unresolved adjudications."
  decision: accept
  reason: "Adjudications are frozen as valid, invalid or unresolved, sign disagreement requires intervals excluding zero on opposite sides, and a grader repair requires retained specification-based evidence audited by Codex."
- issue: "The semantic audit of newly merged pairs has no frozen sampling rule, estimand or allocation within the review cap."
  decision: accept
  reason: "Semantic pair adjudication is omitted from this pilot and C-0157 is decided by the exact structural partition comparison only, so the 160-answer cap covers Y* adjudication alone."
```

## Analysis

### Code facts (source reading)
- **Where the shape comes from.** `Problem.parse` takes the primitive type from `get_primitive_type()`, which defaults to `cls.config.original_solution`. It takes the depth from `get_depth(cls.config.original_solution)`, then runs `parse_answer` and `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337,365-367]
- **E-0102 grades variations of the original.** Its instances are re-parameterised variations whose config, and so `original_solution`, stays the original problem's. [OBS:poc/run_compute.py:186-201]
- **Coercion is lossy.** At depth 0, a flat multi-element list with type `str` or `None` is joined into one string. One level below the target depth, the answer is wrapped losslessly. With depth `None`, the answer passes through unchanged. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
- **Depth is recursive.** [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py:45-55]
- **Import hazards.** `e0102_analysis.py` reads `sys.argv` and dispatches a mode at module scope. `e0102_grade.py` reads `sys.argv[1]` and starts a 16-process pool at import. [OBS:poc/e0102_analysis.py:15,249] [OBS:poc/e0102_grade.py:16-17,79-84]
- **Stored fields.** `graded.jsonl` keeps `finish_reason`, `think_closed`, `answer_text`, `parsed`, `canonical`, `failure_kind`, `F`, `L` and the label fields. S, R, Z and majority membership are derived by `shortness`, `zkey` and `majority`. [OBS:poc/e0102_grade.py:60-73] [OBS:poc/e0102_analysis.py:95-118]
- **State of E-0102.** Only the 80 calibration rows are graded. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]
- **Single finished state.** The grader sets F = 1 only for `finish_reason == "stop"`, closed thinking and a parsed answer. Its `failure_kind` then evaluates to `"none"`, so every F = 1 row shares Z = `stop|closed=True|parsed=True|none`. [OBS:poc/e0102_grade.py:71-72] The same holds for the public readers because they reuse the extracted expressions. [INFER]

### Mathematical model
Notation: I = 64 instances, K = 8 attempts. Y\*_ij is the validity of attempt j on instance i against the public specification, independent of the reader. For reader q and reward X ∈ {F, R, M} (M = majority membership):
- **Total covariance:** T_X^q = (1/I)Σ_i (1/K)Σ_j Y\*_ij (X^q_ij − X̄^q_i).
- **Within-state covariance:** W_R^q is the same quantity with R centred within reader-q states.
- **Linearity.** Every contrast is ΔE = Σ c^E_ij Y\*_ij. The coefficients use no labels, so they are frozen and hashed before any label is read. [INFER]
- **Upper sensitivity bound.** One row whose F differs between readers moves T_F, T_R or W_R by at most (7/8)/512 ≈ 0.0017. This is a ceiling, not a resolution, and actual contributions can be smaller or cancel. T_M has no such bound. [INFER]
- **Bounds with unknown labels.** L_E = Σ_known c·Y\* + Σ_unknown min(0, c) and H_E = Σ_known c·Y\* + Σ_unknown max(0, c). The identification width is H_E − L_E = Σ_unknown |c|.
- **Classification with τ = 0.005:** negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; unresolved otherwise.

### Readers
| Reader | Extraction and parsing | Type and depth source |
|---|---|---|
| ρ_ref | E-0102's own parser | reference solution |
| ρ_S^coerce (primary comparator) | identical code, including `match_list_depth` coercion | public manifest, `None` where unspecified |
| ρ_S^valid (secondary) | identical extraction and `parse_answer`; never joins or reduces | public manifest; accepts if depth is unspecified, equal to the manifest depth, or one below with a lossless wrap; otherwise "shape mismatch" |

The manifest is written from `str(obj)` and `get_formatting()` only, with a verbatim quote for every field. Any access to `original_solution` from manifest or public-reader code raises an error.

### Competing hypotheses
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (no material effect) | The public text fixes the same type and depth almost everywhere, and many rows hit the token cap. | ≤ 2 parse disagreements, and T_R, W_R and T_M all negligible | Moderate-high [SPEC] |
| C-0156 (positive contrast) | Reported by stratum, not part of the prediction: reference shape rejects malformed, mostly invalid answers. | One of T_F, T_R has L ≥ τ, and both have L > −τ | Low-moderate [SPEC] |
| C-0163 (negative contrast) | Candidate attributions: explicit conflict or a parameter change in the variation. | One of T_F, T_R has H ≤ −τ, and both have H < τ | Low [INFER] |
| C-0157 (majority merge) | Depth-0 joining and type coercion map distinct answers onto one class. | ≥ 5% of eligible instances change by merges only, with no refinement violation | Low-moderate [SPEC] |
| C-0162 (boring: comparator sensitivity) | Validation versus coercion at a fixed public schema. | \|D_v \ D_c\| / \|D_v\| ≥ 0.80 given \|D_v\| ≥ 5 | Moderate [SPEC] |

### Discrimination table
| Hypothesis | (a) P0 field-status table (label-free) | (b) P1 parse-disagreement counts (label-free) | (c) P1 [L, H] (≤160 labels) | (d) D_v vs D_c |
|---|---|---|---|---|
| C-0155 | all-match ⇒ met by construction | ≤ 2 | all negligible | — |
| C-0156 | all-match ⇒ failed (zero contrast); needs non-match fields otherwise | ≥ 3 | positive-only | — |
| C-0163 | all-match ⇒ failed (zero contrast); needs non-match fields otherwise | ≥ 3 | negative-only | — |
| C-0157 | all-match ⇒ failed if eligible instances exist | — (structural partition test) | T_M sign | — |
| C-0162 | — | — | — | share ≥ 0.80 |

The highest information per cost is measurement (a). It costs about 15 CPU-minutes. If every field matches, it settles C-0155, C-0156, C-0157 and C-0163 on this panel. Otherwise it decides which strata P1 must label.

### Power (rule 11)
All primary quantities are exact values on this fixed panel with deterministic bounds, so a sampling MDE does not apply. The identification width Σ_unknown |c| is reported before any label is read. The 0.0017 figure is only an upper per-flip sensitivity bound. Nothing here licenses a population claim (rule 16), and no reader changes generation or token counts, so the accuracy–tokens trade-off is unaffected. [INFER]

### Sceptic's check
- **Graveyard.** No entry concerns answer readers. C-0149 (a gpt-oss-120b reader contrast) stays parked, and its revive condition is not met.
- **Manifest bias.** The manifest author must not see reference values, access raises an error, and Codex audits that no field was copied.
- **Judge of Y\*.** Claude alone adjudicates Y\*, with unresolved kept as a third outcome. Checker outputs are separate evidence. Y\* is conditional on that adjudication and is not independent ground truth.
- **Weak null.** If many fields are unspecified, the C-0155 test is weak, and the result will say so.
- **Literature.** The closest verified work motivates the question but supplies no evidence for these panel-specific predictions.
  - TTRL (arXiv:2504.16084) uses majority voting for label-free rewards. [FACT:arXiv:2504.16084]
  - MathConstruct (arXiv:2502.10197) supplies the constructive problems and automated verification. [FACT:arXiv:2502.10197]
  - A study of rule- and model-based verifiers (arXiv:2505.22203) documents format-related verifier errors. [FACT:arXiv:2505.22203]

## Open questions
- **Field-status split.** How many of the 64 instances have every field matching, with explicit conflicts, or with unspecified fields? Unknown. The cheapest check is P0's label-free table (about 15 CPU-minutes).
- **Import safety of `run_compute`.** Unknown. P0 checks it by importing in a scratch directory with a file-write audit.
- **Main-panel grading.** When will E-0102's main panel be graded? Unknown. P1 waits for it.

## Ranked shortlist
1. **P0, preparation and dry run** (0 GPU-hours, about 15 CPU-minutes). It yields the replay gates, the recursive-depth fixtures and the field-status table. In the all-match branch it settles four claims' empirical predictions on this panel.
2. **P1, reader comparison** (0 GPU-hours, ≤ 1 CPU-hour plus ≤ 160 adjudicated answers). It depends on E-0102's main panel and on P0 passing Codex's pre-flight.
3. **Tell T06** that E-0102's rewards and recorded label use the original problem's solution shape.
4. **Deferred:** C-0158 (several valid constructions per instance) and C-0159 (wrong answers collide on degenerate objects).

## Parking lot
If a public-schema reader is validated, make it the default reader for every Part B majority-vote reward arm. This is T06's decision.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0155","notes":"Iteration 83 (thread T08, final): equality of the benchmark parser and the coercing public-schema reader holds by construction only when every instance's type and depth fields explicitly match the reference, where the manifest depth is recursive container nesting as in the benchmark's get_depth (one tuple of scalars is depth 1); in that case the empirical prediction is met on the panel by exact zero contrasts. Otherwise all registered contrasts are computed with unspecified-field contributions retained. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 higher than the same reward computed with a coercing public-schema reader, while neither contrast is materially negative; the proposed explanation, that reference shape rejects malformed and mostly invalid answers, is reported by manifest stratum and is not part of the prediction.","predictions":["At least one of the finish-only and shortness total-covariance contrasts (benchmark parser minus coercing public reader) has a lower bound of at least 0.005, and both have lower bounds above -0.005."],"falsified_by":"Both contrasts have upper bounds below 0.005 (material positive effect excluded, which includes the case where every type and depth field matches and the contrast is exactly zero), or either is resolved negative with an upper bound of -0.005 or less; bounds straddling the threshold leave the claim unresolved.","notes":"Iteration 83 (thread T08, final): an exact zero contrast in the all-fields-match case now counts as a failed prediction on this panel, not as non-evaluable; the ledger status stays hypothesized under the pilot rule."}
{"op":"update","id":"C-0157","notes":"Iteration 83 (thread T08, final): the claim is decided by the exact structural partition comparison on commonly parsed attempts only; semantic adjudication of newly merged pairs is omitted from the pilot. Identical partitions fail the prediction when eligible instances exist and make it non-evaluable otherwise. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0162","title":"Comparator sensitivity: validation versus coercion","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, at a fixed publicly derived answer schema, most rows whose parse status differs between the benchmark parser and a validating public-schema reader stop differing when the public-schema reader instead applies the benchmark's own coercion code, so those disagreements are sensitive to the comparator's operation; a smaller share is read only as residual disagreement between the reference-shaped parser and the public reader, attributed by manifest stratum, not as proof that public text lacks the information.","predictions":["Given at least 5 rows in the validating-reader disagreement set, at least 80% of them are absent from the coercing-reader disagreement set; rows newly introduced by coercion are reported separately."],"falsified_by":"Fewer than 80% of the validating-reader disagreement rows disappear under the coercing public-schema reader, given at least 5 such rows; fewer than 5 rows makes the claim non-evaluable.","notes":"Iteration 83 (thread T08, final): operational comparator-sensitivity hypothesis; runs in every branch of the design. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0163","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, while neither contrast is materially positive; explicit schema conflicts and parameter-induced schema changes are candidate attributions reported separately, not part of the prediction.","predictions":["At least one of the finish-only and shortness total-covariance contrasts (benchmark parser minus coercing public reader) has an upper bound of at most -0.005, and both have upper bounds below 0.005."],"falsified_by":"Both contrasts have lower bounds above -0.005 (material negative effect excluded, which includes the case where every type and depth field matches and the contrast is exactly zero), or either is resolved positive with a lower bound of 0.005 or more; bounds straddling the threshold leave the claim unresolved.","notes":"Iteration 83 (thread T08, final): an exact zero contrast in the all-fields-match case now counts as a failed prediction on this panel; mechanisms stay attributions only. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 83 (thread T08, final): gate review accepted in full. The public-reader manifest depth is defined recursively as in the benchmark's get_depth, with frozen fixtures; the all-fields-match branch yields exact zero contrasts and decides the registered predictions without labels; identification width, adjudication outcomes and sign disagreement are frozen; semantic audit of merged pairs omitted. poc/e0102_analysis.py and poc/e0102_grade.py execute at import, so pure functions are extracted by AST with hash checks. No status change."}
```

```refs-jsonl
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2505.22203","title":"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning"}
```

```concept
flowchart LR
  G["E-0102 graded rows (answer_text, finish, L)"] --> W[whitelist loader: no labels]
  W --> P["rho_ref: reference type + depth"]
  W --> C["rho_S coerce: public type + recursive depth (changed)"]
  W --> V["rho_S valid: validate only (changed)"]
  X["t08_pure.py: AST-extracted shortness, zkey, majority"] --> R
  P --> R["F, R=F*S, Z, majority"]
  C --> R
  V --> R
  R --> K["frozen coefficients for T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
```

~~~prereg
# Preregistration — P0: preparation and dry run for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure, fixtures, label-free tables; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation; no correctness label is read)
- Question: Can E-0102's parser and reward functions be replayed import-safely and exactly on its 80 stored calibration rows, do two public-schema readers pass pre-written fixtures, and for how many of the 64 panel instances do the public type and recursive depth fields explicitly match, explicitly conflict with, or leave unspecified the reference shape?
- Depends on: E-0102 (running; reads only its 80 graded calibration rows with correct/detail dropped, its instance manifest, and rendered public prompts)

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| Replay executable as frozen | Gate (a): rho_ref reproduces stored parsed, canonical, failure_kind, F on 80/80. Gate (b): S, R, Z, majority from replayed fields equal those from stored fields under the isolated functions, 80/80. Isolated functions reproduce the original fixtures-mode output. All fixtures pass, including the recursive-depth fixtures. | Any mismatch: infeasible, stage D |
| Primary contrast identically zero | Every type and depth field of all 64 instances is an explicit match | Any unspecified or conflicting field: P1 computes contrasts with stratum contributions |
| Single finished state (regression) | All F = 1 rows have Z = stop/closed/parsed/none under each reader | Violation = implementation mismatch, repair before P1 (stage D) |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 calibration rows and 64-instance manifest)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: gate_a_stored_field_reproduction_and_gate_b_derived_function_agreement
gate_a: "rho_ref parsed, canonical, failure_kind, F equal stored on 80/80"
gate_b: "S, R, Z, majority from replayed fields equal those from stored fields on 80/80; isolated functions equal original fixtures-mode output"
fixtures: all_pass
depth_rule: "recursive container nesting as in get_depth; single pair or tuple of scalars = 1; collection of pairs = 2; ambiguous = unspecified"
single_finished_state_violation: implementation_mismatch_repair_before_P1
secondary_metric: instance_counts_by_field_status_all_match_explicit_conflict_unspecified
all_fields_match_consequence: "exact zero contrasts; C-0155 empirical prediction met; C-0156 and C-0163 predictions failed on panel; C-0157 failed if eligible instances exist, else non-evaluable; statuses stay hypothesized"
```

## Design
- Manipulated variable: none (preparation).
- Import safety: `poc/t08_pure.py` is generated by `ast` extraction of midrank, shortness, decomp, zkey and majority from `poc/e0102_analysis.py`, and of the parse branch of `grade` plus the failure_kind/F expressions from `poc/e0102_grade.py`. Neither module is imported. Each extracted segment's SHA-256 is recorded and asserted equal to the segment in the file. The original `python poc/e0102_analysis.py <scratch> fixtures` runs as a subprocess in an empty scratch directory, and its `fixtures.json` must equal the isolated functions' output. `run_compute` is imported in a scratch working directory with a file-write audit, and any file created fails the gate. Instances are built as the grader does (`RC.problems("mcong")`, `RC._MC[id]`).
- Label isolation: the loader whitelists id, seed, finish_reason, think_closed, answer_text, parsed, canonical, failure_kind, F and L. It asserts that `correct` and `detail` are absent after loading. `check()` is never called.
- Readers: rho_ref is `o.parse`, unchanged. rho_S^coerce uses the identical `parse_answer` and `match_list_depth` with manifest type and depth (None where unspecified). rho_S^valid validates without joining. Each reader's failure_kind and F use the extracted grader expressions on its own parse result.
- Manifest depth rule (frozen before the manifest is built): a scalar answer is depth 0; each explicitly required container (list, set, sequence, tuple, pair) adds one level; a single pair or tuple of scalars is depth 1 and a collection of pairs or tuples is depth 2; matrices and grids follow the stated serialization (list of rows = 2, flat string = 0); empty, mixed-depth or unstated representations are unspecified. Type: integer → int; rational or fraction → Fraction; real → float; string or word → str; else unspecified. Every field carries a verbatim quote from `str(obj)` or `get_formatting()`. Any access to `config.original_solution` from manifest or public-reader code raises. The manifest is hashed before the field-status table is computed.
- Label-free outputs: the field-status table per instance (all match / explicit conflict / unspecified, for type and depth separately); an original-versus-variation public-schema comparison where the original prompt renders from public text alone; calibration disagreement counts per public reader (no equality gate).
- Strongest simple baseline: E-0102's stored graded fields.
- Seeds: deterministic; synthetic panels use seed 20261207.
- Known-answer tests (expected outputs written to fixtures.json before running):
  1. Gates (a) and (b) above, including the instance with the literal ellipsis command (8 stored parse failures).
  2. Recursive-depth fixtures: `5→0`, `(1,2)→1`, `{1,2,3}→1`, `[(1,2),(3,4)]→2`, `[[1,2],[3,4]]→2`, `[]→unspecified`, `[1,[2]]→unspecified`. The manifest rule must agree with the recursive rule on each.
  3. One fixture per schema kind (int, Fraction, float, str, depth-1 list, depth-2 tuples, matrix, set, unspecified) for both public readers.
  4. With a manifest equal to the reference shape, rho_S^coerce equals rho_ref on every input.
  5. A flat list at depth 0 with type str is joined by rho_ref and rho_S^coerce and rejected by rho_S^valid; a depth-0 answer under depth 1 is wrapped by all three readers.
  6. On 10^4 synthetic panels, the coefficient identities for T_F, T_R, W_R and T_M hold to 1e-12, and [L, H] contains the true contrast for every completion of the unknown labels.
  7. Permuting labels leaves coefficients and partitions unchanged.
  8. Equal partitions with different canonical strings are flagged as a tie-rule-only difference.
  9. Regression: every F = 1 row shares one Z under each reader, and the insertion identity ΔW_i = (1/IK)(m/(m+1))(Y_k − Ȳ)(S_k − S̄) holds on synthetic panels.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gates pass and Codex's substantive pre-flight passes | executable as frozen | none | P1 runs once E-0102's main panel is graded |
| Pre-flight finds a definition error | repairable | none | D |
| Any gate (a)/(b) mismatch, fixture failure, depth-rule disagreement, import side effect or single-state violation | infeasible / implementation mismatch | none | D |
| Every type and depth field is an explicit match | primary contrast exactly zero by construction | none (stay hypothesized): C-0155 empirical prediction met; C-0156 and C-0163 predictions failed on this panel; C-0157 failed if eligible instances exist, else non-evaluable | P1 runs only the C-0162 secondary contrast |
| Any field unspecified or conflicting | contrasts not determined | none | P1 computes all contrasts with stratum contributions |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 15 CPU-minutes plus manifest writing for 64 instances; run through `python -m rloop job` with jobs.jsonl.

## Pseudocode
```
write depth fixtures and expected outputs; hash
extract pure functions via ast -> t08_pure.py; assert segment hashes
subprocess: original e0102_analysis.py <scratch> fixtures -> compare with isolated output
scratch-cwd import of run_compute with file-write audit; build instances
load 80 rows with whitelist; assert no correct/detail
write manifest (no original_solution access); check depth rule vs fixtures; hash
gate a: rho_ref replay vs stored parsed/canonical/failure_kind/F
gate b: derived S, R, Z, majority from stored vs replayed fields
fixtures 3-9; field-status table; original-vs-variation schema; calibration disagreement counts
write stage0.log, hashes, tables; STOP for Codex pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163; reports on C-0154
- Question: On E-0102's 512 Qwen3-4B MathConstruct attempts, does taking type and recursive depth from the public text instead of the reference (same code otherwise) change the finish, shortness and majority rewards, and is any change aligned with valid answers, against them, or sensitive only to the comparator's operation?
- Depends on: E-0102 (main panel graded). Precondition: P0 passed its gates and Codex's pre-flight; otherwise P1 stops as infeasible. If P0 found every field an explicit match, the primary contrast is exactly zero and only the C-0162 and structural sections run.
- Scope: E-0102's panel only; no population claim and no claim of training benefit. Y* is conditional on Claude's adjudication and is not independent ground truth.

## Frozen endpoints
T_F, T_R, W_R, T_M. Primary contrast: rho_ref minus rho_S^coerce. The secondary contrast against rho_S^valid is label-free only and uses no review budget. τ = 0.005: negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; else unresolved. Before any label is read, the identification width H − L = Σ_unknown |c| is reported per endpoint.

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Fails when |
|---|---|---|
| C-0155 | parse disagreements ≤ 2 of 512, and T_R, W_R, T_M all negligible | ≥ 3 disagreements, or any of T_R, W_R, T_M resolved positive or negative |
| C-0156 | one of T_F, T_R has L ≥ τ and both have L > −τ | both H < τ (includes exact zero), or either resolved negative |
| C-0163 | one of T_F, T_R has H ≤ −τ and both have H < τ | both L > −τ (includes exact zero), or either resolved positive |
| C-0157 | ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) change by merges only, with no refinement violation | identical partitions, any violation, or share < 5%; non-evaluable if no eligible instance |
| C-0162 | given \|D_v\| ≥ 5, \|D_v \ D_c\| / \|D_v\| ≥ 0.80 | share < 0.80 (read only as residual reference-versus-public disagreement) |
| Grader artefact | recorded-label and Y* contrasts agree | intervals exclude zero on opposite sides |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 panel, 64 instances x 8 attempts)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_contrast: rho_ref minus rho_S_coerce
endpoints: [T_F, T_R, W_R, T_M]
tau: 0.005
classification: {negligible: "L > -tau and H < tau", positive: "L >= tau", negative: "H <= -tau", else: unresolved}
adjudication_outcomes: [valid, invalid, unresolved]
unresolved_handling: kept_unknown_in_L_H
C-0155: {parse_disagreement_rows_lte: 2, T_R: negligible, W_R: negligible, T_M: negligible}
C-0156: {positive_only: "any L>=tau among T_F,T_R and both L>-tau"}
C-0163: {negative_only: "any H<=-tau among T_F,T_R and both H<tau", mechanisms: attribution_only}
C-0157: {merge_only_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2, method: structural_partition_only}
C-0162: {min_Dv: 5, share_Dv_minus_Dc_gte: 0.80, below_threshold_reading: residual_disagreement_only}
upper_sensitivity_bound: "one F flip moves T_F, T_R or W_R by at most 0.875/512 = 0.0017 (ceiling, not a resolution)"
```

## Design
- Manipulated variable: the reader (P0 artifacts, with hashes asserted).
- Controlled: identical rows and texts. S is held fixed over all 8 attempts; R = F·S; Z per reader from the extracted zkey; majority on each reader's full parsed domain with E-0102's tie rule.
- Strongest simple baseline: rho_ref rewards as E-0102 computes them, paired row by row.
- Known-answer test: gates (a) and (b) are re-run on all 512 rows (any mismatch: infeasible); P0's synthetic identities and recursive-depth fixtures are re-run.
- Coefficients (frozen and hashed before any label is read): c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK) for X ∈ {F, R, M}; c^W_ij = (a^ref_ij − a^S_ij)/(IK).
- Y*: validity of the submitted answer against the public specification, adjudicated by Claude as valid, invalid or unresolved; unresolved rows stay unknown in [L, H]. Checker outputs are kept as separate evidence, and Codex audits the retained specification-based evidence.
- Review: rows with any nonzero primary coefficient, ordered by max_E |c|, tie-break (instance, seed), at most 160 rows. Unreviewed rows enter [L, H]. The cap covers Y* adjudication only.
- Attribution: every disagreement and coefficient mass is reported by stratum (explicit match / explicit conflict / unspecified) and by whether the original and variation public schemas differ.
- Merge test: exact structural partition comparison on commonly parsed attempts; no semantic adjudication of merged pairs.

## Metrics
- Primary (label-free first): disagreement counts; the sets D_v, D_c, D_v \ D_c and D_c \ D_v; tie-only differences; refinement violations; coefficient mass and identification width per endpoint and stratum.
- Secondary: [L, H] and the class of each endpoint; recorded-label contrasts; checker-conditioned contrasts.
- Traces: finish reasons, cap share, thinking closure, per-reader parse errors.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| P0 not passed, replay mismatch, or panel incomplete | infeasible | none | D |
| C-0155 all components pass | met on this panel (a covariance statement, not reward equality) | note | tell T06 |
| C-0155 any component violated | failed on this panel | note | T06 reports rewards under both readers |
| C-0156 positive-only met | positive empirical contrast | note | T06 reports both readers |
| C-0163 negative-only met | negative empirical contrast; attributions reported | note | T06 switches to rho_S^coerce |
| T_F and T_R resolved with opposite signs | mixed | note | A |
| Any endpoint unresolved at 160 labels | imprecise | note | record |
| C-0157 met / violated / below 5% / no eligible instance | as stated | note / note / note / none | T06 majority arm reports both readers if met |
| C-0162 share ≥ 0.80 / < 0.80 / \|D_v\| < 5 | comparator-sensitive / residual disagreement only / non-evaluable | note / note / none | none |
| Grader artefact: recorded-label and Y* intervals exclude zero on opposite sides, with retained specification evidence audited by Codex | recorded labels misaligned with valid answers | note on C-0154 | T06 repairs the grader |
| Grader artefact: unresolved or overlapping intervals | no demonstrated discrepancy | none | record |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows

## Pseudocode
```
assert P0 passed + hashes; load 512 rows via whitelist loader
gates a/b on 512 rows -> mismatch STOP INFEASIBLE
per reader: parsed, canonical, failure_kind, F, R, Z, majority
label-free: D_v, D_c, partitions, strata; coefficients; widths; hash
review top rows by max|c| (cap 160) -> Y* in {valid, invalid, unresolved}; [L,H]; decision rows; results.md
```
~~~

~~~brief
**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes every problem the latest design review found. Nothing has been measured yet.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change when type and depth come only from the public problem text, and does any change favour or hurt valid answers?
**Result.** A zero-GPU preparation run replays the parser on 80 stored rows without importing the existing scripts, which execute code on import. It builds a public-text description of each problem's answer shape, now with nesting depth counted the way the benchmark counts it. A single pair has depth 1 and a list of pairs has depth 2. It then counts, per problem, whether the public shape matches the reference, conflicts with it or is unspecified. If every problem matches, the reward difference is exactly zero. That would count as "no effect" holding and the "better" and "worse" predictions failing on this panel. Otherwise a comparison bounds each reward's shift in alignment with hand-checked validity.
**Why we think so.** Source-code reading and reasoning only. No experiment has run.
**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005. For "comparator sensitivity": more than 20% of the differences remain when the public reader uses the benchmark's own reshaping code.
**Disagreements.** None open. All five review objections were accepted.
**Next.** Queue the preparation run (about 15 CPU-minutes). Then run the comparison after Codex's pre-flight and once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
We look for methods that keep or raise accuracy on mathematical computation and proofs while lowering cost. The project has three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-written test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines. Evaluation validity comes first, because grader and gold-answer defects carried much of the earlier apparent signal.
## What is established
- C-0042 (hindsight opportunity): the audited experiment E-0035 shows large hindsight headroom over fixed baselines on Project Euler, word problems and MathConstruct. This is an opportunity, not an implementable policy.
- C-0054 (shorter attempt tends to be correct): in the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% by chance.
- C-0058 (token-gated keep-the-shorter selection): met its efficiency criterion on MathConstruct in the audited E-0047; it falls back to a single attempt on Euler and word problems.
- C-0031: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- C-0002: the stored Lean baseline proved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Code observations (source reading, not experiments): C-0154, E-0102's label-free rewards use the benchmark parser, which takes answer type and nesting depth from the original problem's solution; C-0150, the gpt-oss MathConstruct runner feeds that parser's format errors back to the model.
## Current hypotheses
**Part A (thread T05; C-0100, restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 recorded one attempt at 50.7% accuracy with 10.5 thousand tokens, restart at 53.3% with 14.3 thousand, and ASC-2 at 54.1% with 27.1 thousand. Failed-run costs were not charged. The method candidate is C-0146, a capped first attempt followed by a restart. An instrument check comes first. Reasoning only.

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Thread T08 checks whether E-0102's rewards depend on the reference answer shape by comparing the benchmark parser with readers built from the public problem text. The candidates are:
- no material effect (C-0155);
- a positive alignment contrast (C-0156);
- a negative alignment contrast (C-0163);
- merged majority classes (C-0157);
- comparator sensitivity, validation versus coercion (C-0162).

All are reasoning only. If every problem's public shape matches the reference, the reward difference is exactly zero, which would meet the "no effect" prediction and fail the two signed-effect predictions on this panel. A zero-GPU preparation run, revised after two design reviews, comes first.

**Part P (thread T07; C-0102, proof generation without checks).** The lead candidate is C-0138, a restart at a cutoff chosen on half the problems. No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Parked: C-0132 (restart beats continuing over a fixed window), C-0149 (gpt-oss reader contrast) and C-0137 (word-problem reader feedback). Threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part B.** On how many E-0102 problems does the public format leave the answer shape unspecified or in conflict with the reference? We don't know yet. The cheapest check is T08's preparation run (about 15 CPU-minutes). The reader comparison follows once E-0102's main panel is graded.
- **Part A.** The instrument check on hard caps comes next.
- **Part P.** Continues on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0155
    key_solution: null
    why: "Whether E-0102's label-free rewards secretly use the reference answer shape decides which reader Part B's reward arms may use."
```

## Vote
All five review objections are resolved against the source. The depth rule now follows the benchmark's recursive definition, and the all-fields-match branch decides four claims' predictions without labels. P0 replays the scripts without importing them. Both experiments cost 0 GPU-hours, and P0 can run on stored calibration rows as soon as it is queued. P1 waits for Codex's pre-flight and E-0102's main panel, so the thread should analyse their results next.

```vote
next: A
focus: [C-0155, C-0156, C-0157, C-0162, C-0163]
reason: "The check of whether Part B's running screen E-0102 uses the reference answer shape in its label-free rewards is now a safely replayable zero-GPU preparation run plus a bounded comparison, so the thread should wait for and analyse their results."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "This thread's design has been rejected at the gate several times without any measurement. If this revision is rejected again, please allow the 15-minute CPU-only preparation run (a replay on E-0102's 80 stored rows, with no correctness labels read) to run as a pilot, so that the next review sees real data. For thread T06: E-0102's rewards and recorded labels take answer type and nesting depth from the original problem's solution, while the graded problems are re-parameterised variations."
```
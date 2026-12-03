## Summary

This is the final version of Stage P for thread T08. T08 asks whether E-0102's "label-free" rewards secretly use information from the reference answer. E-0102 is the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts. The reviewer raised three major and two minor issues. I accept all five. I add one alternative: for the within-state covariance bound, the proof depends on a fixture check, so I make the bound conditional on that check. Nothing in this answer is a new measurement. The evidence is source reading and derivation, and no new numbers were produced. Confidence is moderate that the revised design is executable as written.

## Responses to the review

**C-0155 conjunction.** The reviewer is right. The prediction has several components, and one demonstrated failure must count as failure.
- Components are evaluated separately: parse disagreements ≤ 2, and T_R, W_R and T_M each negligible.
- The joint prediction is met only if all pass, failed if any component demonstrably fails, and unresolved otherwise.
- A resolved non-negligible T_M or W_R counts as failure even with zero parse disagreements, because canonical objects can change without a parse-status change.
- "The benchmark parser is safe" is replaced by "the registered covariance contrasts are negligible on this frozen panel". That is a statement about covariance, not about reward equality or about the parser's reference access.
- If P0 shows the manifest reproduces the reference fields, the public-source reader is deployed to remove the dependency by construction.

**Signed rules for C-0156 and C-0163.** I accept the reviewer's rule with τ = 0.005, applied to the two endpoints T_F and T_R.
- Positive-only is met if at least one lower bound is ≥ τ and both lower bounds are > −τ.
- Negative-only is met if at least one upper bound is ≤ −τ and both upper bounds are < τ.
- Material positive effects are excluded if both upper bounds are < τ. Material negative effects are excluded if both lower bounds are > −τ.
- Other combinations keep their component classes without declaring the joint prediction met.
- Unreviewed and reviewed-but-unresolved labels stay in the bounds.
- C-0163's `falsified_by` is rewritten to use lower bounds.

**C-0162 and C-0163 identification.** I accept the reviewer's definitions.
- D_v is the set of rows whose parse status differs between the benchmark reader and the validating public reader. D_c is the same for the coercing public reader.
- The test is |D_v \ D_c| / |D_v|, with |D_v| ≥ 5. D_c \ D_v, the disagreements coercion introduces, is reported separately.
- P0 stratifies every instance field as explicit match, explicit conflict or unspecified, and reports contributions from each stratum. Unspecified fields are not read as proof that the information is unavailable publicly.
- C-0163 is renamed as a negative empirical reader contrast. A claim about parameter-induced change would also need the public schema of the original problem compared with that of the variation. P0 attempts that comparison label-free wherever the original-parameter prompt can be rendered from public text without touching `original_solution`.

**Within-state covariance bound.** The reviewer's identity is accepted: adding one finished row k to a finished group of size m changes the instance's W_R contribution by (1/IK)·(m/(m+1))·(Y_k − Ȳ)(S_k − S̄). I accept it with one condition. It requires every F = 1 row to share one state, and the state key Z includes `failure_kind`, which I have not seen constant on finished rows. I therefore add a P0 fixture that asserts a single F = 1 state and verifies the identity on synthetic panels. The per-flip bound of 0.875/512 = 0.0017 applies to W_R only if the assertion holds on the stored rows. Majority membership stays the endpoint without a bound.

**Endpoint manifest.** I accept the reviewer's fix. The frozen endpoints are T_F, T_R, W_R and T_M, where T_M is the total covariance of majority membership. The contrast ρ_ref versus ρ_S^coerce is primary. Secondary contrasts (ρ_ref versus ρ_S^valid) are label-free only and consume none of the review budget. Row review is ordered by max over the four endpoints of |c| and capped at 160 rows.

```response
- issue: "C-0155's conjunction can fail while the decision table reports only a partial result, and negligible covariance contrasts do not certify parser safety or reference-free rewards."
  decision: accept
  reason: "Components are evaluated separately, any demonstrated component failure (including resolved W_R or T_M with zero parse disagreements) marks the conjunction failed, the safety wording becomes a frozen-panel covariance statement, and the public reader is deployed if the manifest reproduces the reference fields."
- issue: "C-0156 and C-0163 can satisfy their signed predictions while the other endpoint remains unresolved, and C-0163's upper-bound falsifier does not exclude a material negative effect."
  decision: accept
  reason: "The positive-only and negative-only rules use the reviewer's lower-bound and upper-bound conditions on both endpoints, and C-0163's falsifier is rewritten with lower bounds."
- issue: "C-0162's total-count ratio does not measure disappearance of the same disagreements, and neither C-0162 nor C-0163 identifies its full proposed mechanism from the registered contrasts."
  decision: accept
  reason: "C-0162 uses |D_v minus D_c| / |D_v| with newly introduced rows reported separately; fields are stratified into explicit match, explicit conflict and unspecified; C-0163 becomes a negative reader contrast, with a label-free original-versus-variation public-schema comparison added to P0 where renderable."
- issue: "The statement that within-state covariance lacks the finish-flip bound is incorrect for the inspected reward and state implementation."
  decision: alternative
  reason: "The insertion identity is correct if all finished rows share one state, but the state key includes failure_kind, so I make the bound conditional on a P0 fixture that asserts a single finished state on the stored rows instead of asserting it from the code."
- issue: "The review refers to five endpoints but defines four, and the inclusion of secondary-contrast endpoints in the review budget is ambiguous."
  decision: accept
  reason: "The endpoints are frozen as T_F, T_R, W_R and T_M before coefficient ordering, and secondary-contrast coefficients are label-free and consume no review budget."
```

## Analysis

### Code facts (source read in the previous iteration; unchanged)
- **Reference shape is class-level.** `Problem.parse` takes `primitive_type` and `depth` from `cls.config.original_solution`, then applies `parse_answer` and `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337]
- **E-0102 grades re-parameterised instances.** It builds `C[name](**params)` (new variations) while type and depth still come from the original solution. [OBS:poc/run_compute.py:186-201]
- **Coercion is lossy.** `match_list_depth` with depth `None` returns its input unchanged. With depth 0 it joins a multi-element list into one string when the type is `str` or `None`. One level below the target it wraps losslessly. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
- **Grading and rewards.** F = stop ∧ closed ∧ parsed. S = (8 − midrank length)/7 over all 8 attempts, and R = F·S. The state key Z = (finish_reason, closed, parsed, failure_kind). The majority is the most frequent canonical string among parsed attempts, with ties to the lexicographically smallest string and an all-zero vector if nothing parsed. [OBS:poc/e0102_grade.py:34-73] [OBS:poc/e0102_analysis.py:31-45,95-118]
- **State of E-0102.** Only the 80 calibration rows are graded. The main 512-attempt panel is not yet in `graded.jsonl`. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model
Notation: I = 64 instances, K = 8 attempts, Y\*_ij is the reader-independent validity of the submitted answer against the public specification. For reader q and reward X ∈ {F, R, M}:
- **Total covariance:** T_X^q = (1/I)Σ_i(1/K)Σ_j Y\*_ij (X^q_ij − X̄^q_i). [INFER]
- **Within-state covariance:** W_R^q = (1/I)Σ_i(1/K)Σ_j Y\*_ij a^q_ij, where a^q_ij is R^q_ij centred on its reader-q state mean. [INFER]
- **Every contrast is linear in Y\*:** ΔE = Σ c^E_ij Y\*_ij. The coefficients use no label, so they are frozen and hashed before any label is read. [INFER]
- **Per-flip bound (F-disagreement).** One row whose F differs between readers moves T_F or T_R by at most (7/8)/512 = 0.0017. At least 3 aligned flips are needed to reach 0.005. [INFER]
- **W_R bound.** If all F = 1 rows of an instance share one reader-q state, then adding one finished row changes W_R by (1/IK)·(m/(m+1))·(Y_k − Ȳ)(S_k − S̄), the same per-flip bound. This is conditional on the P0 single-state assertion. T_M has no such bound, since one parse flip can change the modal class of up to 8 rows. [INFER]
- **Bounds with unreviewed labels:** L_E = Σ_known c·Y\* + Σ_unknown min(0, c), and H_E = Σ_known c·Y\* + Σ_unknown max(0, c). These are deterministic identification bounds on this panel, not confidence intervals. Endpoint classification with τ = 0.005: negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; otherwise unresolved. [INFER]

### Three readers
- **ρ_ref:** E-0102's `o.parse`, unchanged.
- **ρ_S^coerce (primary comparator):** the identical extraction, `parse_answer` and `match_list_depth` code, with type and depth from a frozen public-schema manifest (`None` where unspecified). It differs from ρ_ref only in the information source. [INFER]
- **ρ_S^valid (secondary):** the same extraction and `parse_answer`, then validation only. It accepts if depth is unspecified, if `get_depth(res)` equals the manifest depth, or if the parsed depth is one below the target with a lossless wrap. Otherwise it reports "shape mismatch". It never joins or reduces. [INFER]

Manifest rules are frozen before running, each field quoting `str(obj)` or `get_formatting()` verbatim:
- depth 0 for "single integer, number or value";
- depth 1 for "list, set or sequence of numbers";
- depth 2 for pairs, tuples, matrices or grids;
- deeper only if stated;
- otherwise unspecified.

Types are integer → `int`, rational or fraction → `Fraction`, real → `float`, string or word → `str`, otherwise unspecified. Each field is stratified as explicit match, explicit conflict or unspecified, and the unspecified share is reported.

**Execution gate.** Only ρ_ref must reproduce the stored `parsed`, `canonical`, F, R, Z and majority fields on 80/80 calibration rows. Both public readers must pass pre-written fixtures, and their calibration disagreements are recorded with no equality gate. After P0, a substantive Codex pre-flight of the manifest, readers and coefficient definitions must pass before P1 is released.

### Competing hypotheses
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (no effect beyond public schema) | The public text fixes the same type and depth as the reference almost everywhere, and 46 of 80 calibration rows hit the token cap, so few rows can differ. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] | ≤ 2 parse disagreements, and T_R, W_R and T_M all negligible. | Moderately high [SPEC] |
| C-0156 (reference shape helps alignment) | Reference type and depth reject or reshape malformed answers that a public reader accepts, and those are mostly invalid. | Positive-only rule met on T_F and T_R; ≥ 3 F-disagreeing rows. | Low to moderate [SPEC] |
| C-0163 (negative reader contrast on variations) | Variations differ from the original problem's shape, so the reference reader rejects or garbles valid answers. | Negative-only rule met; F-disagreeing rows sit on explicit-conflict instances. | Low [INFER] |
| C-0157 (reference shape merges majority classes) | Depth-0 string joining and type coercion map distinct answers onto one canonical object. | On the common parsed domain, ≥ 5% of eligible instances show merge-only partition changes with no refinement violation. | Low to moderate [SPEC] |
| C-0162 (boring: comparator operation, not information) | Differences come from validation versus coercion or from unspecified fields. | \|D_v \ D_c\| / \|D_v\| ≥ 0.80 given \|D_v\| ≥ 5. | Moderate [SPEC] |

A grader-artefact check is kept: recorded-label and Y\* contrasts of different sign, or with intervals disjoint by ≥ 0.005, mean T06 must repair the grader before using recorded labels.

### Discrimination
Measurement (a), the count of explicit-conflict instances, is label-free and takes CPU-minutes. If it is 0 and few fields are unspecified, the primary contrast is identically zero. C-0155 then holds by construction for that contrast, and C-0156, C-0157 and C-0163 are non-evaluable on it. P0 produces (a), so it has the best information per unit cost.

### Power (rule 11)
Every primary quantity is an exact panel value with deterministic bounds, so a sampling MDE does not apply. The scope is E-0102's panel only (rule 16). The detectable effect is the per-flip resolution of 0.0017 for T_F, T_R and (conditionally) W_R. Tokens and generation are unchanged by any reader, so the accuracy–tokens trade-off is not directly affected. The result must not be read as evidence of training benefit or population equivalence. [INFER]

### Sceptic's check
- No graveyard entry concerns readers. C-0149 stays parked and its revive condition is unmet.
- **Manifest author bias.** The manifest is written without opening `original_solution` values, the reader raises on access, and Codex audits that no field was copied.
- **Y\* is judged by Claude alone.** It is not independent ground truth, so checker outputs are reported separately.
- **Weakly tested null.** If almost every field is unspecified, ρ_S^coerce ≈ "no coercion" and C-0155 is weakly tested. That is recorded.

## Open questions
- **How many of the 64 instances have explicit-conflict fields?** Unknown. The cheapest check is P0's label-free table (about 15 CPU-minutes).
- **Do all finished rows share one state?** Unknown. The P0 single-state assertion decides whether the W_R bound applies.
- **When will E-0102's main panel be graded?** Unknown. P1 waits for it.

## Ranked shortlist
1. **P0, preparation** (0 GPU-hours, about 15 CPU-minutes). It yields the conflict count and the single-state check, either of which can change P1.
2. **P1, reader comparison** (0 GPU-hours, ≤ 1 CPU-hour plus ≤ 160 review rows). It depends on E-0102's main panel and P0's pre-flight.
3. **Tell T06** that E-0102's rewards and recorded label use the original problem's solution shape.
4. **Deferred:** C-0158 (several valid constructions per instance on Qwen3) and C-0159 (wrong Qwen3 answers collide on degenerate objects).

## Parking lot
- Once a validated public-schema reader exists, use it as the default reader for any Part B majority-vote reward arm (T06's decision).

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0162","kind":"hypothesis","title":"Reader differences come from comparator, not reference","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, parse-status differences between the benchmark parser and a validating public-schema reader arise mainly from the comparator's validation-instead-of-coercion operation and from public format fields left unspecified, not from the reference solution's type and depth, so at least 80% of those differing rows disappear when the public-schema reader instead applies the benchmark's own coercion code with publicly derived type and depth.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40 (match_list_depth coerces; depth None is identity)"}],"parents":["C-0024","C-0154"],"predictions":["Among rows whose parse status differs between the benchmark parser and the validating public-schema reader (set D_v, at least 5 rows), at least 80% no longer differ between the benchmark parser and the coercing public-schema reader (|D_v minus D_c| / |D_v| >= 0.80); rows that newly differ under coercion are reported separately."],"falsified_by":"More than 20% of the validating-reader disagreement rows still differ under the coercing public-schema reader, given at least 5 such rows; fewer than 5 makes the claim non-evaluable.","source":"A"}
{"op":"add","id":"C-0163","kind":"hypothesis","title":"Benchmark parser lowers alignment versus public reader","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser, which takes answer type and list depth from the original problem's solution, has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, possibly because variations built with new parameters have public formats that differ from the original solution's shape.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-333 (type and depth from cls.config.original_solution)"},{"type":"log","ref":"poc/run_compute.py:186-201 (E-0102 instances are re-parameterised variations)"}],"parents":["C-0024","C-0154"],"predictions":["At least one of the finish-only and shortness total-covariance contrasts (benchmark parser minus coercing public reader) has an upper bound of at most -0.005 and neither has an upper bound of 0.005 or more; the finish-disagreeing rows lie on instances whose public manifest explicitly conflicts with the reference type or depth."],"falsified_by":"Either contrast has a lower bound above -0.005 for both endpoints (material negative effect excluded), or no instance has a public-schema field explicitly conflicting with the reference type or depth; a parameter-induced mechanism additionally needs the original and varied public schemas to differ, otherwise only the empirical contrast is claimed.","source":"A"}
{"op":"update","id":"C-0155","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, replacing the reference-derived answer type and list depth with ones read from the public problem text, using the benchmark's own parsing code, changes at most 2 of 512 attempts' parse status and leaves the registered covariance contrasts of the finish, shortness and majority-membership rewards with adjudicated validity negligible (bounds within -0.005 and +0.005).","predictions":["Parse disagreements are at most 2 of 512 rows, and the total-covariance contrast of the shortness reward, the within-state contrast and the majority-membership contrast are each negligible; the joint prediction fails if any component is demonstrably violated, including a resolved non-negligible majority or within-state contrast with zero parse disagreements."],"falsified_by":"Three or more parse disagreements, or any of the shortness, within-state or majority-membership contrasts resolved as positive or negative with bounds beyond 0.005 in magnitude; bounds that straddle the threshold leave the claim unresolved.","notes":"Iteration 82 final (thread T08): components are evaluated separately; the conclusion is a frozen-panel covariance statement, not parser safety or reward equality; if the public manifest reproduces the reference fields the public reader is deployed to remove the dependency by construction. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","notes":"Iteration 82 final (thread T08): positive-only prediction is met only if at least one of T_F and T_R has lower bound >= 0.005 and both have lower bound > -0.005; material negative effects are excluded only if both lower bounds exceed -0.005; at least 3 finish-disagreeing rows with aligned sign are needed by the per-flip bound 0.0017. The opposite direction is C-0163. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 82 final (thread T08): the common parsed domain is used only for the coarsening test; operational majority membership uses each reader's full parsed domain with E-0102's tie rule; tie-rule-only differences are reported separately; merge audit reports a sample-only bound and a population bound counting unsampled pairs as unknown. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 82 final (thread T08): both rounds of review accepted. Endpoints are frozen as T_F, T_R, W_R and T_M; the within-state per-flip bound is conditional on a single finished state asserted in the preparation run; instance fields are stratified as explicit match, explicit conflict or unspecified; hypotheses C-0162 and C-0163 added. No status change."}
```

```concept
flowchart LR
  G["E-0102 rollouts (64 x 8, full text)"] --> X[answer text after think]
  X --> P["rho_ref: reference type + depth, coerce"]
  X --> C["rho_S coerce: public type + depth, same code (changed)"]
  X --> V["rho_S valid: public schema, validate only (changed)"]
  P --> R["parse, F, R=F*S (S fixed), Z, majority"]
  C --> R
  V --> R
  R --> K["label-free coefficients c_ij for T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
  M["P0: manifest + fixtures + 80-row replay"] -.Codex pre-flight.-> K
```

~~~prereg
# Preregistration — P0: Stage 0 preparation for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure and fixtures; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation only; no correctness label is read)
- Question (one sentence): Can E-0102's benchmark parser be replayed exactly on its 80 stored calibration rows, can two public-schema readers built from a frozen public-text manifest pass pre-written fixtures, and on how many of the 64 panel instances does the manifest explicitly conflict with, match, or leave unspecified the reference type and depth?
- Depends on: E-0102 (running; only its 80 calibration rows, its instance manifest and the rendered public prompts are read)

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Replay executable as frozen | rho_ref reproduces stored parsed, canonical, F, R, Z and majority membership on 80/80 rows; all fixtures pass for rho_S^coerce and rho_S^valid | any rho_ref mismatch or fixture failure: infeasible, redesign |
| Primary contrast testable (precondition for C-0156, C-0157, C-0163) | at least one of 64 instances has a manifest field in explicit conflict with the reference shape | zero explicit conflicts: the primary contrast is zero except where fields are unspecified; C-0155 holds by construction there, and C-0156, C-0157, C-0163 are non-evaluable on it |
| W_R per-flip bound applies | on the 80 calibration rows, every F = 1 row of an instance shares one state Z | more than one finished state in some instance: the bound is dropped for W_R and recorded |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 calibration rows and 64-instance manifest)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: rho_ref_reproduction_rate_and_fixture_pass_count
stage0_gate: rho_ref reproduces 80/80 on parsed, canonical, F, R, Z, majority; all frozen fixtures pass for all three readers
secondary_metric: counts_of_instances_by_field_status_explicit_match_explicit_conflict_unspecified
```

## Design
- Manipulated variable: none (preparation). Three readers are built: rho_ref (E-0102's o.parse); rho_S^coerce (identical extraction, parse_answer and match_list_depth code, with type_S and depth_S from the manifest, None where unspecified); rho_S^valid (parse_answer with type_S, accepted only if depth_S is unspecified, get_depth equals depth_S, or the parsed depth is one below depth_S with a lossless wrap; otherwise "shape mismatch").
- Controlled variables: stored answer texts, finish reasons, thinking closure and token lengths; E-0102's S, R, Z and majority code (poc/e0102_analysis.py) imported unchanged.
- Manifest: one entry per instance, from str(obj) and get_formatting() only, each field with a verbatim quote. Depth rules: "single integer/number/value" gives 0; "list/set/sequence of numbers" gives 1; "list of pairs/tuples/lists", matrix or grid gives 2; deeper only if stated; otherwise unspecified. Type rules: integer gives int; rational or fraction gives Fraction; real gives float; string or word gives str; otherwise unspecified. Any access to config.original_solution from manifest or public-reader code raises. After the manifest is hashed, a label-free table classifies each field of each instance as explicit match, explicit conflict or unspecified against (type_ref, depth_ref).
- Original-versus-variation public schema (label-free): where the original-parameter prompt can be rendered from public text without touching original_solution, compare its manifest with the variation's; record instances whose public schema differs.
- Strongest simple baseline: E-0102's stored graded fields (exact match required of rho_ref only).
- Model / data: no generation; 80 calibration rows; 64 instance prompts.
- Seeds: not applicable (deterministic); synthetic panels use seed 20261207.
- Known-answer / sanity tests (expected outputs written to fixtures.json before running; any failure means infeasible):
  1. rho_ref reproduces stored fields on 80/80 rows, including the instance with the literal ellipsis command (8 stored parse failures).
  2. One fixture per schema kind (scalar int, Fraction, float, string, list depth 1, list of tuples depth 2, matrix, set, unspecified) for rho_S^coerce and rho_S^valid.
  3. Information isolation: on synthetic instances whose manifest equals the reference shape, rho_S^coerce equals rho_ref on every input.
  4. A flat list under depth 0 with type str is joined by rho_ref and rho_S^coerce and rejected by rho_S^valid; a depth-0 answer under depth 1 is wrapped by all three.
  5. 10^4 synthetic panels: each coefficient identity (T_F, T_R, W_R, T_M) holds to 1e-12, and [L, H] contains the true contrast for every completion of unknown labels.
  6. Permuting labels leaves coefficients, partitions and membership vectors unchanged.
  7. A fixture with equal partitions but different canonical strings is flagged as a tie-rule-only difference.
  8. Single finished state: on the stored rows and on synthetic panels, assert all F = 1 rows of an instance share one state Z, and verify the insertion identity ΔW_i = (1/IK)(m/(m+1))(Y_k − Ȳ)(S_k − S̄).
- Calibration disagreements of rho_S^coerce and rho_S^valid with rho_ref are recorded label-free, with no equality gate.

## Metrics
- Primary: rho_ref reproduction per stored field (target 80/80); fixture pass count (target all).
- Secondary: instance counts by field status (explicit match, explicit conflict, unspecified) for type and depth; instances whose original and variation public schemas differ; single-finished-state result; label-free calibration disagreement counts per public reader.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gate passes and Codex substantive pre-flight of manifest, readers and coefficients passes | executable as frozen | none | P1 may run once E-0102's main panel is graded |
| Gate passes, pre-flight finds a definition error | repairable | none | D (fix before P1) |
| Any rho_ref mismatch or fixture failure | infeasible as designed | none | D |
| Zero explicit conflicts | primary contrast zero apart from unspecified fields | note on C-0155, C-0156, C-0157, C-0163 | P1 runs the secondary rho_S^valid contrast (C-0162) and the unspecified-field strata |
| Almost all fields unspecified | public readers nearly unconstrained; C-0155 weakly tested | note | P1 runs with that caveat |
| Several finished states in some instance | W_R per-flip bound does not hold | note | P1 reports W_R without the bound |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 15 CPU-minutes plus manifest writing for 64 instances

## Pseudocode
```
load 80 calib rows, E-0102 manifest, 64 rendered prompts
write schema manifest with quotes (no original_solution access); hash
write fixtures.json expectations; hash
run via python -m rloop job: rho_ref replay -> compare stored fields; fixtures 1-8; synthetic panels
label-free: field-status table (match / conflict / unspecified); original-vs-variation schema comparison; calibration disagreement counts per public reader
write stage0.log, hashes, tables; STOP and request Codex substantive pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (outcomes recorded as notes); reports on C-0154
- Question (one sentence): On E-0102's 512 fresh Qwen3-4B MathConstruct attempts, does replacing reference-derived type and depth with publicly derived ones (same code otherwise) change the finish, shortness and majority rewards, and is any change aligned with valid answers, against valid answers, or produced only by the comparator?
- Depends on: E-0102 (main panel graded). Precondition: P0 (registered in this same synthesis) has passed its gate and Codex's substantive pre-flight; if not, P1 stops as infeasible.
- Scope: E-0102's panel only (64 instances × 8 attempts, 16,384-token cap); no population claim, and no claim of training benefit.

## Frozen endpoint manifest (hashed before coefficients are ordered)
Endpoints: T_F, T_R, W_R and T_M (total covariance of majority membership). Primary contrast: rho_ref minus rho_S^coerce. Secondary contrast rho_ref versus rho_S^valid is label-free only and consumes no review budget. Each endpoint has interval [L, H] with τ = 0.005: negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; else unresolved.

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Joint prediction fails when |
|---|---|---|
| C-0155 | parse disagreement ≤ 2 of 512 rows, and T_R, W_R and T_M all negligible | any component demonstrably violated (≥ 3 parse disagreements, or any of T_R, W_R, T_M positive or negative); otherwise unresolved |
| C-0156 (positive-only) | at least one of T_F, T_R has L ≥ τ and both have L > −τ | both H < τ, or any endpoint negative-resolved |
| C-0163 (negative-only) | at least one of T_F, T_R has H ≤ −τ and both have H < τ; finish-disagreeing rows on explicit-conflict instances | both L > −τ, or any endpoint positive-resolved |
| C-0157 | on the common parsed domain, ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) change by merges only, no refinement violation | identical partitions, or any refinement violation |
| C-0162 | given \|D_v\| ≥ 5, \|D_v minus D_c\| / \|D_v\| ≥ 0.80 | share < 0.80 given \|D_v\| ≥ 5 (newly introduced rows D_c minus D_v reported separately) |
| Grader artefact | recorded-label and Y* contrasts differ in sign, or intervals disjoint by ≥ 0.005 | they agree |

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
C-0155: {parse_disagreement_rows_lte: 2, T_R: negligible, W_R: negligible, T_M: negligible, any_component_resolved_nonnegligible: fails}
C-0156: {positive_only: "any L>=tau among T_F,T_R and both L>-tau"}
C-0163: {negative_only: "any H<=-tau among T_F,T_R and both H<tau"}
C-0157: {merge_only_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2}
C-0162: {min_Dv: 5, share_Dv_minus_Dc_gte: 0.80}
derived_bound: "one F flip moves T_F or T_R by at most 0.875/512 = 0.0017; W_R likewise if P0 single-finished-state assertion holds"
```

## Design
- Manipulated variable: the reader (rho_ref, rho_S^coerce, rho_S^valid), all from P0 with hashes asserted.
- Controlled variables: identical rows, texts, finish reasons, closure, token lengths. S = (8 − midrank L)/7 over all eight attempts is held fixed; R = F·S; F = stop ∧ closed ∧ parsed; each reader's own Z for W_R; E-0102's majority tie rule on each reader's full parsed domain.
- Strongest simple baseline: rho_ref rewards exactly as E-0102 computes them, paired row by row.
- Model / data: no generation; E-0102's stored full texts.
- Seeds: E-0102's 8 generation seeds per instance; deterministic analysis; merge-audit sampling seed 20261207.
- Known-answer / sanity test: rho_ref must re-reproduce stored fields on all 512 main-panel rows (any mismatch: infeasible); P0's synthetic identity checks rerun on the frozen code.
- Coefficients (frozen and hashed before any label is read): c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK) for X ∈ {F, R, M}; c^{W}_ij = (a^ref_ij − a^S_ij)/(IK), with a^q_ij = R^q_ij minus the mean of R^q over rows in the same reader-q state.
- Validity Y*: validity of the original submitted answer against the public specification, judged by Claude; checker outputs on each reader's parsed object are kept as separate evidence; Codex audits retained evidence.
- Review: union over the four endpoints of rows with any nonzero primary-contrast coefficient, ordered by max_E |c^E_ij| with tie-break (instance id, seed), at most 160 rows; stop when every endpoint used by a decision row is resolved. All unreviewed or unresolved rows enter L and H.
- Merge audit: census if N ≤ 60 newly merged pairs; otherwise uniform sample n = 60, reporting the sample bound [e/n, (e+u)/n] and the population bound [e/N, (e+u+N−n)/N].

## Metrics
- Primary (label-free, computed first): parse, F, R, Z and majority-membership disagreement counts per contrast; sets D_v, D_c, D_v minus D_c and D_c minus D_v; tie-rule-only differences; refinement violations; eligible-instance count; coefficient mass Σ|c| per endpoint; disagreement location by field status (explicit match, explicit conflict, unspecified).
- Secondary (labels read afterwards): [L, H] and classification for T_F, T_R, W_R and T_M; recorded-label contrasts; checker-conditioned contrasts; token derivative of reweighting (CK) as a diagnostic only.
- Traces: finish reasons, cap share, thinking closure, parse error message per reader, manifest fields per instance.

## Decision rule (outcome → next action)
Rows are evaluated independently per hypothesis; no claim moves to supported or refuted from this pilot.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| P0 not passed, rho_ref mismatch, or E-0102 panel incomplete | infeasible | none | D |
| C-0155 all components pass | prediction met on this frozen panel (covariance contrasts negligible; not reward equality) | note | tell T06; deploy the public reader anyway if P0 showed it reproduces the reference fields |
| C-0155 any component demonstrably violated | prediction failed on this panel | note | T06 reports rewards under both readers |
| C-0155 otherwise | unresolved | note | record the component classes |
| C-0156 positive-only met | reference shape helps alignment on this panel | note | T06 reports both readers |
| C-0163 negative-only met | benchmark parser lowers alignment on this panel | note | T06 switches to rho_S^coerce; the parameter-induced mechanism is claimed only if P0 found differing original and variation public schemas |
| T_F and T_R of opposite resolved signs | mixed effect | note on C-0156, C-0163 | A analyses the rows driving each |
| Both T_F and T_R negligible | neither direction | note | none |
| Any endpoint unresolved at the budget limit | imprecise | note | record |
| C-0157 no eligible instance | non-evaluable | none | none |
| C-0157 any refinement violation | coarsening prediction failed | note | A analyses violating pairs |
| C-0157 merge-only share < 5% | below registered magnitude | note | none |
| C-0157 merge-only share ≥ 5%, no violation | met on this panel; alignment judged by T_M | note | T06 majority arm reports both readers |
| C-0162 \|D_v\| < 5 | non-evaluable | none | none |
| C-0162 share ≥ 0.80 | comparator operation drives validating-reader differences | note | none |
| C-0162 share < 0.80 | information also differs | note | none |
| Grader artefact detected | recorded labels misaligned with valid answers | note on C-0154 | T06 repairs the grader before using recorded labels |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows, within 4 hours of E-0102's main panel being graded

## Pseudocode
```
assert P0 gate + pre-flight passed; assert manifest, reader and fixture hashes; assert 512 graded main rows with full texts
per row and reader: parsed, canonical, F, R (S fixed), Z, majority membership on own parsed domain
rho_ref vs stored fields -> any mismatch STOP INFEASIBLE
label-free: disagreement counts, D_v, D_c, tie-only diffs, refinement violations, eligibility, location by field status
coefficients for T_F, T_R, W_R, T_M (primary contrast); hash; secondary contrast label-free only
review union of nonzero-coefficient rows by max |c| (cap 160) -> Y*; checker evidence kept separately
[L, H] and classification per endpoint; merge audit with both bounds; apply decision rows
write results.md (readers side by side), jobs.jsonl
```
~~~

~~~brief
**What changed.** The plan to check whether Part B's "label-free" rewards depend on the reference answer shape now has stricter pass and fail rules and a comparator that changes only where the answer's type and nesting come from.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads answer type and nesting from the original problem's solution. Do those rewards change when type and nesting come only from the public problem and format text, and does any change favour or hurt valid answers?
**Result.** A zero-GPU preparation run freezes a public-text schema, tests three readers, replays 80 stored rows and counts the problems where the public shape explicitly conflicts with the reference. A comparison then computes each reward's shift in alignment with hand-checked validity, with lower and upper bounds for unchecked answers. The reviewer's corrections are adopted: a "no effect" claim fails if any one component fails, and a direction is claimed only when both rewards exclude the opposite effect. A derived bound says two or fewer changed rows cannot move the finish or shortness reward by the 0.005 threshold.
**Why we think so.** Source-code reading and reasoning only. Nothing has been replayed, so there are no new numbers.
**What would prove it wrong.** For "no effect": three or more answers change status, or a reward-validity shift of at least 0.005 appears. For "comparator artefact": more than 20% of the differences remain when the comparator uses the benchmark's own reshaping code.
**Disagreements.** None open. All five review objections were accepted, one with an added check.
**Next.** Queue the preparation run (about 15 CPU-minutes), then the comparison after Codex checks the preparation and E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
We look for methods that keep or raise accuracy on mathematical computation and proofs while lowering cost. The project has three parts:
- **Part A:** inference-time answering.
- **Part B:** reinforcement-learning training.
- **Part P:** hard natural-language proofs.

In the standard setting nothing checks an answer at answer time: no external verifier, no self-written test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines. Evaluation validity comes first, because grader and gold defects carried much of the earlier apparent signal.
## What is established
- **C-0042 (hindsight opportunity).** The audited experiment E-0035 shows large hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. This is an opportunity, not an implementable policy.
- **C-0054 (shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% by chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct in the audited E-0047, and falls back to a single attempt on Euler and word problems.
- **C-0031.** On corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline proved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Code observations (source reading, not experiments):**
  - C-0154: E-0102's label-free rewards use the benchmark parser, which takes answer type and nesting from the original problem's solution.
  - C-0150: the gpt-oss MathConstruct runner feeds that parser's format errors back to the model.
## Current hypotheses
**Part A (thread T05; C-0100, restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 (C-0143) recorded:
- one attempt: 50.7% at 10.5 thousand tokens;
- restart: 53.3% at 14.3 thousand tokens;
- ASC-2: 54.1% at 27.1 thousand tokens.

Failed-run costs were not charged in that run. The method candidate is C-0146: a first attempt hard-capped at a cross-fitted cutoff, then a restart. It is compared with Progressive-Hint Prompting, short-1@2, DeepConf, ASC-2 and a provenance-gated second attempt. An instrument check (at most 1.5 GPU-hours) comes first. All reasoning only.

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 are reasoning only. Thread T08 checks whether E-0102's rewards depend on the reference answer shape, by comparing the benchmark parser with a reader built from the public format text that uses the same code. The candidate explanations are:
- no effect on the registered covariance contrasts (C-0155);
- helps alignment with valid answers (C-0156);
- the benchmark parser lowers alignment on re-parameterised problems (C-0163);
- merges majority classes (C-0157);
- a comparator artefact (C-0162).

All are reasoning only. A zero-GPU preparation run and a comparison are queued.

**Part P (thread T07; C-0102, proof generation without checks).** The lead candidate is C-0138, a restart at a cutoff chosen on half the problems, against C-0140 (lower reasoning effort) and C-0141 (a gpt-oss-20b-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

C-0132 (restart beats continuing over a fixed window) is parked. So are C-0149 (gpt-oss reader contrast; its population had reference-derived format feedback) and C-0137 (word-problem reader feedback). Threads T01, T02 and T04 were stopped for missing metadata.
## Open questions and next step
- **Part A.** Is replay correct under hard caps, and is the server deterministic? Next: the instrument check, then the full-bank design.
- **Part B.** On how many E-0102 problems does the public format explicitly conflict with the reference shape? We don't know yet. The cheapest check is the T08 preparation run (about 15 CPU-minutes). The reader comparison follows once E-0102's main panel is graded.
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
All five review issues are resolved in the final design. Both experiments cost 0 GPU-hours. The preparation run can execute on stored calibration rows now. The comparison waits for Codex's substantive pre-flight and for E-0102's main panel. The thread should wait for and analyse their results.

```vote
next: A
focus: [C-0155, C-0156, C-0157, C-0162, C-0163]
reason: "The reader-validity check on Part B's running screen E-0102 (whether its label-free rewards use the reference answer shape) is now a zero-GPU preparation run plus a comparison with explicit pass, fail and unresolved rules, so the thread should wait for and analyse their results."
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
escalate_reason: "For thread T06: E-0102's rewards and recorded label take answer type and nesting from the original problem's solution, while the graded problems are re-parameterised variations. The preparation run (CPU only, about 15 minutes) must go through the experiment queue because in-session reads of E-0102 rows were not approved."
```
# Stage P, thread T08: reader-validity check for E-0102's label-free rewards (iteration 82)

## Summary
Thread T08 asks whether the "label-free" rewards in E-0102 secretly use information from the reference answer. E-0102 is the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts. Its rewards come from the benchmark parser, which takes the answer's element type and list depth from the class-level reference solution. At iteration 80 the reviewer rejected the redesign on five major issues. I re-read the code this session (the repo is reachable now). I accept all five issues and fix them below.

The main structural change is a third reader that separates **information** from **operation**. One public-schema reader applies the benchmark's own coercion with depth and type read from the public text. A second public-schema reader only validates. This lets the primary contrast isolate reference information. I also add two hypotheses: a "boring" one, that the comparator itself causes any difference, and one where the reference shape *hurts*. A bound I derived shows that two or fewer differing rows cannot move the finish or shortness endpoints past 0.005. All of this is reasoning and source reading. My attempt to replay the 80 calibration rows was again not approved, so no numbers are new.

## Analysis

### Code facts (verified by reading source this session)
- **Reference shape is class-level.** `Problem.parse` sets `primitive_type, depth = cls.get_primitive_type(), get_depth(cls.config.original_solution)`. It then calls `parse_answer(match, primitive_type)` and `match_list_depth(res, depth, primitive_type)`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337]
- **E-0102 grades re-parameterised instances.** It grades `mcong` instances `C[name](**params)`, which are new variations, while the type and depth still come from the original problem's solution. [OBS:poc/run_compute.py:186-201]
- **The prompt the model sees is `str(obj)` + "Format your reply as follows:" + `obj.get_formatting()`.** This is the public specification. [OBS:poc/run_compute.py:200]
- **Coercion is lossy.** `match_list_depth` with `depth=None` returns its input unchanged. With depth 0 it joins a multi-element list into one string when the type is `str`/`None`. With the parsed depth one below the target, it wraps the answer losslessly. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
- **Grading path.** `e0102_grade.py` grades the text after the last `</think>` through `o.parse([...])` (list path to `cls.parse`). It sets `parsed`, `canonical = json.dumps(a, sort_keys=True, default=str)` and `F = stop ∧ closed ∧ parsed`, and the same parse feeds the checker that sets `correct`. [OBS:poc/e0102_grade.py:34-73]
- **Rewards and states.** S = (8 − midrank L)/7 is computed over all 8 attempts, and R = F·S. The state key Z = (finish_reason, closed, parsed, failure_kind) depends on `parsed`, so states are reader-specific. The majority takes the most frequent `canonical` among parsed attempts. Ties go to the lexicographically smallest canonical string, and if nothing parsed the vector is all zeros. W = Σ_z (n_z/8)·cov_z with denominators equal to stratum size, and the panel score is the plain mean over problems. [OBS:poc/e0102_analysis.py:31-45,95-104,107-118]
- **State of E-0102.** Only the 80 calibration rows are graded, and the main panel is not yet in `graded.jsonl`. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model
Notation: I = 64 instances, K = 8 attempts. Y\*_ij is the reader-independent validity of the submitted answer against the public specification. For reader q and reward X ∈ {F, R, M}:

- **Total covariance:** T_X^q = (1/I)Σ_i (1/K)Σ_j Y\*_ij (X^q_ij − X̄^q_i). The step is exact because Σ_j (X_ij − X̄_i) = 0.
- **Within-state covariance:** W_R^q = (1/I)Σ_i (1/K)Σ_j Y\*_ij a^q_ij, where a^q_ij = R^q_ij − R̄^q_{i, z_q(i,j)} is centred on the reader-q state mean. This follows from the stratum-size denominators in `decomp`. [INFER]
- **Contrasts are linear in Y\*.** Each is ΔE = E^ref − E^S = Σ_ij c^E_ij Y\*_ij. The coefficients are:
  - c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK)
  - c^{W}_ij = (a^ref_ij − a^S_ij)/(IK)
  
  None of them uses a label, so they can be frozen before any Y\* is read. [INFER]
- **Resolution bound (derived).** Suppose one row's F flips between readers. Then d = 1 on that row, d̄_i = 1/8 and |ΔT_F| ≤ (7/8)/(IK) = 0.0017. R ≤ F row by row, so the same bound holds for T_R. It follows that |ΔT_F| and |ΔT_R| ≥ 0.005 need **at least 3** F-disagreeing rows with aligned sign (0.005·512/0.875 = 2.93). This matches C-0155's "≤ 2 rows" threshold. W_R and M have no such bound: one parse flip can move a row between states or change the modal class of a whole instance, which affects up to 8 rows. [INFER]
- **Bounds with unreviewed labels.** L_E = Σ_known c·Y\* + Σ_unknown min(0, c) and H_E = Σ_known c·Y\* + Σ_unknown max(0, c). These are deterministic identification bounds for this panel, not confidence intervals. [INFER]
- **Classification, with τ = 0.005 (the reviewer's rule, adopted):**
  - *negligible* if L > −τ and H < τ;
  - *positive* if L ≥ τ;
  - *negative* if H ≤ −τ;
  - otherwise *unresolved*.

### Three readers (fixes for issues 1 and 2)
- **ρ_ref.** This is E-0102's `o.parse`, unchanged.
- **ρ_S^coerce (primary comparator).** It uses the same `extract_last_boxed_content`, `parse_answer` and `match_list_depth` code as ρ_ref, but takes `(type_S, depth_S)` from a frozen public-schema manifest. An unspecified field becomes `None`, and the code then applies no coercion for it. This reader differs from ρ_ref **only in the information source**. By construction it agrees with ρ_ref on every instance whose manifest has (type_S, depth_S) equal to (type_ref, depth_ref). [INFER]
- **ρ_S^valid (secondary).** It runs the same extraction and `parse_answer(·, type_S)`, then validates instead of coercing. The answer is accepted if depth_S is unspecified, if `get_depth(res) == depth_S`, or if the parsed depth is one below depth_S, in which case the answer is wrapped losslessly. Any other result is the parse failure "shape mismatch". The answer is never joined into a string and never reduced recursively.

**Manifest rules (frozen before running).** Each field quotes `str(obj)` or `get_formatting()` verbatim:
- **Depth:**
  - "a single integer / number / value" → depth 0;
  - "a list / set / sequence of numbers" → depth 1;
  - "a list of pairs / tuples / lists", or any matrix or grid → depth 2;
  - deeper nesting only if the text states it;
  - otherwise unspecified.
- **Element type:**
  - integer → `int`;
  - rational or fraction → `Fraction`;
  - real → `float`;
  - string or word → `str`;
  - otherwise unspecified.

Each schema kind gets a fixture with expected outputs written in advance. Conclusions are scoped to the fields the manifest represents, and the share of unspecified fields is reported.

**Execution gate (issue 1).** Only ρ_ref must reproduce the stored `parsed`, `canonical`, F, R, Z and majority fields on 80/80 calibration rows. Both public readers are checked against their frozen fixtures, and their disagreements on the calibration rows are recorded with no equality gate. When P0 completes, it triggers a **substantive** Codex pre-flight of the frozen manifest, readers and coefficient definitions. P1 is not released automatically.

### Endpoint and domain definitions (fixes for issues 3, 4 and 5)
- **C-0155 endpoints.** T_R, W_R and M, consistently everywhere, on the primary contrast ρ_ref − ρ_S^coerce.
- **C-0156 / C-0163 endpoints.** T_F and T_R, each classified separately, so a mixed sign is possible.
- **Majority.** Each reader's operational membership vector M^q is built on **that reader's full parsed domain** with E-0102's rules: lexicographic tie-break on that reader's canonical string, and all-zero vector if nothing parsed. Three things are reported separately:
  - tie-rule-only differences (same partition, different modal class because canonical strings differ);
  - the coarsening test, which alone is restricted to attempts parsed by both readers;
  - refinement violations, which are checked first.
- **Review set and order.** The review set is the union over all five endpoints of rows with any nonzero coefficient. Rows are ordered by max_E |c^E_ij|, with ties broken by (instance id, seed). Review stops when every endpoint relevant to a decision row is resolved, or after 160 rows.
- **Merge audit.** If there are at most 60 newly merged pairs, all are audited. Otherwise a uniform sample of n = 60 (seed 20261207) is audited and two bounds are reported. The sample-only bound is [e/n, (e+u)/n]. The population bound counts every unsampled pair as unknown: [e/N, (e+u+N−n)/N].

### Competing hypotheses
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (null: no effect beyond the public schema) | The public text fixes the same type and depth as the reference on almost every instance, and 57.5% of calibration rows hit the cap, so few rows can differ. | ρ_ref vs ρ_S^coerce: ≤ 2 parse disagreements, and T_R, W_R and M all negligible. | Moderately high: [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] 46/80 rows capped. [SPEC] |
| C-0156 (reference shape helps alignment with valid answers) | Reference type and depth reject or reshape malformed answers that a public reader accepts, and those answers are mostly invalid. | T_F or T_R positive, none negative; ≥ 3 F-disagreeing rows. | Low to moderate [SPEC] |
| C-0163 (new: reference shape hurts) | E-0102 grades variations, but the shape comes from the original parameters. Where the variation's public format differs from the original solution's type or depth, the reference reader rejects or garbles valid answers. | T_F or T_R negative, none positive. The F-disagreeing rows sit on instances whose manifest differs from (type_ref, depth_ref). | Low: depth rarely changes with parameters, and `match_list_depth` wraps singletons. [INFER] |
| C-0157 (reference shape merges majority classes) | Depth-0 string joining and type coercion map distinct answers onto one canonical object. | On the common parsed domain, ≥ 5% of eligible instances have merge-only partition changes and no refinement violation. | Low to moderate [SPEC] |
| C-0162 (new, boring: the comparator itself causes the difference) | Disagreements between ρ_ref and a public reader come from validation-versus-coercion or from unspecified manifest fields, not from reference information. | ≥ 80% of ρ_ref vs ρ_S^valid parse disagreements vanish in ρ_ref vs ρ_S^coerce. | Moderate [SPEC] |

The grader-artefact check is also kept: recorded-label and Y\* contrasts that differ in sign, or have intervals disjoint by ≥ 0.005, mean T06 must repair the grader before using recorded labels.

### Discrimination table (all measurements cost 0 GPU-hours)
| Hypothesis | (a) Manifest ≠ reference fields, count (label-free, P0) | (b) Parse-disagreement count and location (label-free) | (c) Signs of T_F and T_R with Y\* | (d) Merges and refinement violations | (e) Share of ρ_S^valid disagreements gone under ρ_S^coerce |
|---|---|---|---|---|---|
| C-0155 | small | ≤ 2 rows | negligible | ~none | any |
| C-0156 | > 0 | ≥ 3, on mismatch instances | positive | any | any |
| C-0163 | > 0, variation-specific | ≥ 3, on mismatch instances | negative | any | any |
| C-0157 | > 0 | any | any | ≥ 5%, merge-only | any |
| C-0162 | any | concentrated where fields are unspecified | any | any | ≥ 80% |

**Best information per unit cost.** Measurements (a) and (b) together are label-free and take CPU-minutes. Field mismatch, (a), is a necessary condition for any primary-contrast disagreement. If (a) is 0, then C-0156, C-0157 and C-0163 cannot be tested on the primary contrast and C-0155 holds by construction for it. P0 produces (a).

### Power (rule 11)
Every primary quantity is an exact panel value with deterministic bounds, so a sampling MDE does not apply. The scope is E-0102's panel only (rule 16). The resolution bound above gives the detectable effect: T_F or T_R can only reach ±0.005 with at least 3 aligned row flips. Tokens and generation are unchanged by any reader, so accuracy-versus-tokens is not affected directly. The token derivative of reweighting (CK) is reported as a diagnostic only. [INFER]

### Sceptic's check
- No graveyard entry concerns readers. C-0149 stays parked and its revive condition is unmet.
- **Manifest author bias.** Claude has read the reference-shape code but writes the manifest without opening `original_solution` values. The reader raises on access to that attribute, and Codex audits that no field was copied.
- **Y\* is judged by Claude alone.** It is not independent ground truth (see C-0110, the hypothesis that grading and cost-accounting artefacts produce apparent proof-method gains), so checker outputs are reported separately.
- **Weakly tested null.** If almost every field is unspecified, ρ_S^coerce ≈ "no coercion". C-0155 is then weakly tested, and that is recorded.

## Open questions
- **How many instances have public fields that differ from the reference shape?** Unknown. The cheapest check is P0's label-free manifest-versus-reference table (CPU-minutes).
- **Can the replay run?** Unknown. My in-session read of the 80 calibration rows was not approved again, so the run must go through the queue executor.
- **When will E-0102's main panel be graded?** Unknown. P1 waits for it.

## Ranked shortlist
1. **P0, preparation** (0 GPU-hours, about 15 CPU-minutes). It produces the field-mismatch count, which alone can make the main comparison trivial.
2. **P1, reader comparison** (0 GPU-hours, ≤ 1 CPU-hour plus ≤ 160 review rows). It depends on E-0102's main panel and on P0's pre-flight.
3. **Tell T06** that E-0102's rewards and recorded label use the original problem's solution shape.
4. **Deferred:** C-0158 (several valid constructions per instance on Qwen3) and C-0159 (wrong Qwen3 answers collide on degenerate objects).

## Parking lot
- Once a validated public-schema reader exists, use it as the default reader for any Part B majority-vote reward arm (T06's decision).

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0162","kind":"hypothesis","title":"Reader differences come from comparator, not reference","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, parse-status differences between the benchmark parser and a validating public-schema reader arise mainly from the comparator's validation-instead-of-coercion operation and from public format fields left unspecified, not from the reference solution's type and depth, so at least 80% of those differing rows disappear when the public-schema reader instead applies the benchmark's own coercion code with publicly derived type and depth.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40 (match_list_depth coerces; depth None is identity)"}],"parents":["C-0024","C-0154"],"predictions":["The number of rows whose parse status differs between the benchmark parser and the coercing public-schema reader is at most 20% of the number differing between the benchmark parser and the validating public-schema reader, with at least 5 rows in the latter set."],"falsified_by":"More than 20% of the benchmark-versus-validating-reader parse differences remain under the coercing public-schema reader, given at least 5 such differences; fewer than 5 makes the claim non-evaluable.","source":"A"}
{"op":"add","id":"C-0163","kind":"hypothesis","title":"Original-solution shape misreads re-parameterised variations","statement":"Because E-0102 grades MathConstruct variations built with new parameters while the benchmark parser takes element type and list depth from the original problem's solution, on instances where the variation's public format implies a different type or depth the parser rejects or reshapes valid answers, so the finish-only or shortness reward under the benchmark parser has at least 0.005 lower covariance with adjudicated validity than under a public-schema reader on E-0102's 64-instance panel.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-333 (type and depth from cls.config.original_solution)"},{"type":"log","ref":"poc/run_compute.py:186-201 (E-0102 instances are re-parameterised variations)"}],"parents":["C-0024","C-0154"],"predictions":["The upper bound of the finish-only or shortness total-covariance contrast (benchmark parser minus coercing public-schema reader) is at most -0.005, neither endpoint has a lower bound of at least +0.005, and all finish-disagreeing rows lie on instances whose public-schema manifest differs from the reference type or depth."],"falsified_by":"Both endpoints have upper bounds above -0.005 after review, or no instance has a public-schema field that differs from the reference type or depth.","source":"A"}
{"op":"update","id":"C-0155","notes":"Iteration 82 P (thread T08): the primary contrast is now the benchmark parser versus a coercing public-schema reader that runs the identical extraction, parse_answer and match_list_depth code with type and depth from the frozen public manifest (unspecified fields give no coercion), so the contrast isolates reference information; a validating public-schema reader is secondary. Endpoints are fixed to T_R, W_R and M throughout; an endpoint is negligible only if its bounds satisfy L > -0.005 and H < 0.005. Derived bound: two or fewer finish-disagreeing rows cannot move T_F or T_R by 0.005 (one flip moves them by at most 0.875/512 = 0.0017), but can move W_R and M. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","notes":"Iteration 82 P (thread T08): T_F and T_R are classified separately as negligible, positive (lower bound >= 0.005), negative (upper bound <= -0.005) or unresolved; the positive prediction is met only if at least one is positive and none is negative, and needs at least 3 finish-disagreeing rows with aligned sign by the derived single-flip bound. The opposite direction is now the separate claim C-0163 (original-solution shape misreads re-parameterised variations). Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 82 P (thread T08): the common parsed domain is used only for the coarsening test; operational majority-membership vectors are built on each reader's full parsed domain with E-0102's lexicographic tie rule and an all-zero vector when nothing parses, and tie-rule-only differences are reported separately. The merge audit reports a sample-only bound and a population bound that counts every unsampled pair as unknown. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 82 P (thread T08): the five gate objections of iteration 80 are addressed: only the benchmark parser must reproduce stored fields in the preparation run; public-schema readers are fixture-tested with frozen rules for every type and nesting kind; a coercing public-schema reader isolates reference information; interval decision rules and within-state coefficients are explicit; and majority domains and merge-audit bounds are defined. Two hypotheses were added: C-0162 (comparator artefact) and C-0163 (original-solution shape misreads variations). No status change."}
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
  R --> K["label-free coefficients c_ij per endpoint"]
  K --> Y["Y* review by max abs c, bounds L,H"]
  M["P0: manifest + fixtures + 80-row replay"] -.Codex pre-flight.-> K
```

~~~prereg
# Preregistration — P0: Stage 0 preparation for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure and fixtures; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation only; no correctness label is read)
- Question (one sentence): Can E-0102's benchmark parser be replayed exactly on its 80 stored calibration rows, and can two public-schema readers built from a frozen public-text manifest be executed and pass pre-written fixtures, and on how many of the 64 panel instances does the manifest's type or depth differ from the reference shape?
- Depends on: E-0102 (running; only its 80 calibration rows, its instance manifest and the rendered public prompts are read)

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Replay executable as frozen | rho_ref reproduces stored parsed, canonical, F, R, Z and majority membership on 80/80 rows; all fixtures for rho_S^coerce and rho_S^valid pass | any rho_ref mismatch or fixture failure: infeasible, redesign |
| Primary contrast testable (precondition for C-0156, C-0157, C-0163) | at least one of 64 instances has manifest (type, depth) different from (type_ref, depth_ref) | zero instances differ: the primary contrast is identically zero, C-0155 holds by construction for it, and C-0156, C-0157 and C-0163 are non-evaluable on it |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 calibration rows and 64-instance manifest)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: rho_ref_reproduction_rate_and_fixture_pass_count
stage0_gate: rho_ref reproduces 80/80 on parsed, canonical, F, R, Z, majority; all frozen fixtures pass for all three readers
secondary_metric: count_of_instances_with_manifest_field_differing_from_reference_shape
```

## Design
- Manipulated variable: none (preparation). Three readers are built: rho_ref (E-0102's o.parse); rho_S^coerce (identical extraction, parse_answer and match_list_depth code, with type_S and depth_S from the manifest and None where unspecified); rho_S^valid (parse_answer with type_S, then accepted only if depth_S is unspecified, get_depth equals depth_S, or the parsed depth is one below depth_S with a lossless wrap; otherwise "shape mismatch").
- Controlled variables: stored answer texts, finish reasons, thinking closure and token lengths; E-0102's S, R, Z and majority code (poc/e0102_analysis.py) imported unchanged.
- Manifest: one entry per instance, built from str(obj) and get_formatting() only, each field with a verbatim quote. Depth rules: "single integer/number/value" gives 0; "list/set/sequence of numbers" gives 1; "list of pairs/tuples/lists", matrix or grid gives 2; deeper nesting only if stated; otherwise unspecified. Type rules: integer gives int; rational or fraction gives Fraction; real gives float; string or word gives str; otherwise unspecified. Any access to config.original_solution from manifest or public-reader code raises. After the manifest is hashed, a label-free table compares (type_S, depth_S) with (type_ref, depth_ref).
- Strongest simple baseline: E-0102's stored graded fields (exact match required of rho_ref only).
- Model / data: no generation; 80 calibration rows; 64 instance prompts.
- Seeds: not applicable (deterministic); synthetic panels use seed 20261207.
- Known-answer / sanity tests (expected outputs written to fixtures.json before running; any failure means infeasible):
  1. rho_ref reproduces stored fields on 80/80 rows, including the instance with the literal ellipsis command (8 stored parse failures).
  2. One fixture per schema kind (scalar int, scalar Fraction, scalar float, string, list depth 1, list of tuples depth 2, matrix, set, unspecified) for rho_S^coerce and rho_S^valid.
  3. Information isolation: on synthetic instances whose manifest equals the reference shape, rho_S^coerce equals rho_ref on every input.
  4. A flat list under depth 0 with type str is joined by rho_ref and rho_S^coerce and rejected by rho_S^valid; a depth-0 answer under depth 1 is wrapped by all three.
  5. 10^4 synthetic panels: each coefficient identity (T_F, T_R, W_R, M) holds to 1e-12, and [L, H] contains the true contrast for every completion of unknown labels.
  6. Permuting labels leaves coefficients, partitions and membership vectors unchanged.
  7. A fixture with equal partitions but different canonical strings is flagged as a tie-rule-only difference.
- Calibration disagreements of rho_S^coerce and rho_S^valid with rho_ref are recorded label-free, with no equality gate.

## Metrics
- Primary: rho_ref reproduction per stored field (target 80/80); fixture pass count (target all).
- Secondary: number of instances with manifest field different from the reference shape; share of instances with each field unspecified; label-free calibration disagreement counts per public reader.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gate passes and Codex substantive pre-flight of manifest, readers and coefficients passes | executable as frozen | none | P1 may run once E-0102's main panel is graded |
| Gate passes, pre-flight finds a definition error | repairable | none | D (fix before P1) |
| Any rho_ref mismatch or fixture failure | infeasible as designed | none | D |
| Zero instances with a differing manifest field | primary contrast identically zero | note on C-0155, C-0156, C-0157, C-0163 | P1 runs only the secondary rho_S^valid contrast (C-0162) |
| Almost all fields unspecified | public readers nearly unconstrained | note | P1 runs with that caveat |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 15 CPU-minutes plus manifest writing for 64 instances

## Pseudocode
```
load 80 calib rows, E-0102 manifest, 64 rendered prompts
write schema manifest with quotes (no original_solution access); hash
write fixtures.json expectations; hash
run via python -m rloop job: rho_ref replay -> compare stored fields; fixtures 1-7; synthetic panels
label-free: manifest-vs-reference field table; calibration disagreement counts per public reader
write stage0.log, hashes, tables; STOP and request Codex substantive pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (outcomes recorded as notes); reports on C-0154
- Question (one sentence): On E-0102's 512 fresh Qwen3-4B MathConstruct attempts, does replacing reference-derived type and depth with publicly derived ones (same code otherwise) change the finish, shortness and majority rewards, and is any change aligned with valid answers, against valid answers, or produced only by the comparator?
- Depends on: E-0102 (main panel graded). Precondition: P0 (registered in this same synthesis) has passed its gate and Codex's substantive pre-flight; if not, P1 stops as infeasible.
- Scope: E-0102's panel only (64 instances × 8 attempts, 16,384-token cap); no population claim.

## Hypotheses under test & predictions
Primary contrast: rho_ref minus rho_S^coerce. Each endpoint interval [L, H] with τ = 0.005: negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; else unresolved.
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0155 | parse disagreement ≤ 2 of 512 rows, and T_R, W_R and M all negligible | parse disagreement ≥ 3 and at least one of T_R, W_R, M positive or negative |
| C-0156 | T_F or T_R positive, neither negative | both T_F and T_R negligible or negative |
| C-0163 | T_F or T_R negative, neither positive; all finish-disagreeing rows on manifest-mismatch instances | neither negative after review |
| C-0157 | on the common parsed domain, ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) change by merges only, no refinement violation | identical partitions, or any refinement violation |
| C-0162 (secondary contrast rho_ref vs rho_S^valid) | given ≥ 5 differing rows, ≥ 80% of them vanish under rho_S^coerce | > 20% remain |
| Grader artefact | recorded-label and Y* contrasts differ in sign, or intervals disjoint by ≥ 0.005 | they agree |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 panel, 64 instances x 8 attempts)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_contrast: rho_ref minus rho_S_coerce
tau: 0.005
classification: {negligible: "L > -tau and H < tau", positive: "L >= tau", negative: "H <= -tau", else: unresolved}
C-0155: {parse_disagreement_rows_lte: 2, T_R: negligible, W_R: negligible, M: negligible}
C-0156: {any_of_T_F_T_R: positive, none_of_T_F_T_R: negative}
C-0163: {any_of_T_F_T_R: negative, none_of_T_F_T_R: positive}
C-0157: {merge_only_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2}
C-0162: {min_secondary_disagreements: 5, vanish_share_gte: 0.80}
derived_bound: "one F flip moves T_F or T_R by at most 0.875/512 = 0.0017"
```

## Design
- Manipulated variable: the reader (rho_ref, rho_S^coerce, rho_S^valid), all from P0 with hashes asserted.
- Controlled variables: identical rows, texts, finish reasons, closure, token lengths. S = (8 − midrank L)/7 over all eight attempts is held fixed; R = F·S; F = stop ∧ closed ∧ parsed; each reader's own Z for W_R; E-0102's majority tie rule on each reader's full parsed domain.
- Strongest simple baseline: rho_ref rewards exactly as E-0102 computes them, paired row by row.
- Model / data: no generation; E-0102's stored full texts.
- Seeds: E-0102's 8 generation seeds per instance (≥ 3); deterministic analysis; merge-audit sampling seed 20261207.
- Known-answer / sanity test: rho_ref must re-reproduce stored fields on all 512 main-panel rows (any mismatch: infeasible); P0's synthetic identity checks rerun on the frozen code.
- Coefficients (frozen and hashed before any label is read): c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK) for X ∈ {F, R, M}; c^{W}_ij = (a^ref_ij − a^S_ij)/(IK), with a^q_ij = R^q_ij minus the mean of R^q over rows in the same reader-q state.
- Validity Y*: validity of the original submitted answer against the public specification, judged by Claude; checker outputs on each reader's parsed object are kept as separate evidence; Codex audits retained evidence.
- Review: union of rows with any nonzero coefficient, ordered by max_E |c^E_ij| with tie-break (instance id, seed), at most 160 rows; stop when every endpoint used by a decision row is resolved. Unreviewed rows enter L and H.
- Merge audit: census if N ≤ 60 newly merged pairs; otherwise uniform sample n = 60, reporting the sample bound [e/n, (e+u)/n] and the population bound [e/N, (e+u+N−n)/N].

## Metrics
- Primary (label-free, computed first): parse, F, R, Z and majority-membership disagreement counts per contrast; sets D+ (finished only under the public reader) and D−; tie-rule-only differences; refinement violations; eligible-instance count; coefficient mass Σ|c| per endpoint; location of disagreements (manifest-mismatch versus unspecified-field instances).
- Secondary (labels read afterwards): [L, H] and classification for T_F, T_R, W_R and M; recorded-label contrasts; checker-conditioned contrasts; token derivative of reweighting (CK) as a diagnostic only.
- Traces: finish reasons, cap share, thinking closure, parse error message per reader, manifest fields per instance.

## Decision rule (outcome → next action)
Rows are evaluated independently per hypothesis; no claim moves to supported or refuted from this pilot.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| P0 not passed, rho_ref mismatch, or E-0102 panel incomplete | infeasible | none | D |
| C-0155: ≤ 2 parse disagreements and T_R, W_R, M negligible | prediction met on this panel | note | tell T06 the benchmark parser is safe for these rewards on this panel |
| C-0155: ≥ 3 disagreements and one of T_R, W_R, M positive or negative | prediction failed on this panel | note | T06 reports rewards under both readers |
| C-0155: any other combination | partial or unresolved | note | record the combination |
| C-0156 met (some positive, none negative) | reference shape helps alignment with valid answers on this panel | note | T06 reports both readers |
| C-0163 met (some negative, none positive) | reference shape hurts on variations | note | T06 switches to rho_S^coerce |
| T_F and T_R of opposite resolved signs | mixed effect | note on C-0156 and C-0163 | A analyses the rows driving each |
| T_F and T_R both negligible | neither direction | note on C-0156 and C-0163 | none |
| Any endpoint unresolved at the budget limit | imprecise | note | record |
| C-0157: no eligible instance | non-evaluable | none | none |
| C-0157: any refinement violation | coarsening prediction failed | note | A analyses violating pairs |
| C-0157: merge-only share < 5% | below registered magnitude | note | none |
| C-0157: merge-only share ≥ 5%, no violation | prediction met on this panel; alignment judged by M | note | T06 majority arm reports both readers |
| C-0162: < 5 secondary disagreements | non-evaluable | none | none |
| C-0162: ≥ 80% vanish under rho_S^coerce | comparator operation, not information, drives validating-reader differences | note | none |
| C-0162: > 20% remain | information also differs | note | none |
| Grader artefact detected | recorded labels misaligned with valid answers | note on C-0154 | T06 repairs the grader before using recorded labels |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows, within 4 hours of E-0102's main panel being graded

## Pseudocode
```
assert P0 gate + pre-flight passed; assert manifest, reader and fixture hashes; assert 512 graded main rows with full texts
per row and reader: parsed, canonical, F, R (S fixed), Z, majority membership on own parsed domain
rho_ref vs stored fields -> any mismatch STOP INFEASIBLE
label-free: disagreement counts, D+/D-, tie-only diffs, refinement violations, eligibility, location vs manifest
coefficients per endpoint for primary and secondary contrasts; hash
review union of nonzero-coefficient rows by max |c| (cap 160) -> Y*; checker evidence kept separately
[L, H] and classification per endpoint; merge audit with both bounds; apply decision rows
write results.md (readers side by side), jobs.jsonl
```
~~~

~~~brief
**What changed.** The check of whether Part B's "label-free" rewards depend on the reference answer shape now has a comparator that changes only where the answer's type and nesting come from. Two competing explanations were added: the reference shape may hurt on re-parameterised problems, or any difference may come from how the comparator is built.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads answer type and nesting from the original problem's solution. Do those rewards change when type and nesting come only from the public problem and format text? If so, does the change favour valid answers?
**Result.** We propose a preparation run and then a comparison. The preparation run freezes a public-text schema, tests three readers, replays 80 stored rows and counts how many problems have a public shape that differs from the reference. The comparison computes each reward's shift in alignment with hand-checked validity, with lower and upper bounds for answers not checked. A derived bound says two or fewer changed rows cannot move the finish or shortness reward by the 0.005 threshold.
**Why we think so.** Source-code reading and reasoning only. Nothing has been replayed yet, because the replay was again not approved in this session.
**What would prove it wrong.** For the "no effect" view: three or more answers change status and a reward-validity shift of at least 0.005 appears. For the "comparator artefact" view: most differences remain when the comparator uses the benchmark's own reshaping code.
**Disagreements.** None open. All five review objections were accepted.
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

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 are reasoning only. Thread T08 checks whether E-0102's rewards depend on the reference shape. It compares the benchmark parser with a reader built from the public format text, using the same code with only the type and depth source changed. The candidate explanations are:
- no effect (C-0155);
- helps alignment with valid answers (C-0156);
- hurts on re-parameterised problems (C-0163);
- merges majority classes (C-0157);
- a comparator artefact (C-0162).

All are reasoning only. A zero-GPU preparation run and comparison are proposed.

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
- **Part B.** On how many E-0102 problems does the public format imply a different answer shape than the reference? We don't know yet. The cheapest check is the T08 preparation run (about 15 CPU-minutes). Then comes the reader comparison, after E-0102's main panel is graded.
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
The design now addresses each of the five gate objections:
- only the reference reader must reproduce stored fields;
- every public type and nesting kind has frozen rules and fixtures;
- interval decision rules are explicit;
- within-state coefficients are defined;
- majority domains and merge-audit bounds are defined.

The new coercing public-schema reader isolates reference information, and the boring comparator-artefact explanation is now its own claim. Both experiments cost 0 GPU-hours. The preparation run can execute on stored calibration rows now. The comparison waits for E-0102's main panel and Codex's substantive pre-flight. Once they are queued, the thread should wait for and analyse their results. I escalate (non-blocking) because in-session reads of E-0102 rows were again not approved.

```vote
next: A
focus: [C-0155, C-0156, C-0157, C-0162, C-0163]
reason: "The reader-validity check on Part B's running screen E-0102 (whether its label-free rewards use the reference answer shape) is now a zero-GPU preparation run plus a comparison that isolates reference information, so the thread should wait for and analyse their results."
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
escalate_reason: "A read-only look at E-0102's 80 stored calibration rows was again not approved in this session, so the preparation run (CPU only, about 15 minutes) must go through the experiment queue. For thread T06: E-0102's rewards and recorded label take answer type and nesting from the original problem's solution, while the graded problems are re-parameterised variations."
```
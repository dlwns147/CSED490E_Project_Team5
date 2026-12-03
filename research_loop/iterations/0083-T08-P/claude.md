## Summary

This is a revised Stage P for thread T08. T08 asks whether the "label-free" rewards in E-0102 quietly use information from the reference solution. E-0102 is the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts. The iteration-82 design was rejected at the gate with three major issues and one minor one. I checked each against the source and accept all four.

The fixes:
- **Unsafe import.** `poc/e0102_analysis.py` and `poc/e0102_grade.py` both run code at import time. They are now isolated by extracting their pure functions from the source with hash checks, instead of importing the modules.
- **Two kinds of gate.** Fields stored in `graded.jsonl` and quantities derived from them are now checked by separate gates.
- **"Zero by construction" narrowed.** It now holds only when every type and depth field explicitly matches the reference.
- **C-0163 rewritten.** Its empirical outcome is decided by the signed endpoint rules alone, and the proposed mechanisms are reported separately.
- **C-0162 rewritten.** It becomes an operational comparator-sensitivity hypothesis.
- **Single finished state.** It is now derived from the code, and a violation always sends the design back for repair.

The evidence is source reading and derivation only. No new numbers were produced. Confidence is moderate-to-high that the revised design is executable as written.

## Responses to the gate review

**Major 1: unsafe import, and stored versus derived fields.** I verified both points.
- At module scope, `e0102_analysis.py` runs `OUT, MODE = sys.argv[1], sys.argv[2]` and then dispatches a mode (lines 15 and 249). [OBS:poc/e0102_analysis.py:15,249]
- `e0102_grade.py` likewise reads `sys.argv[1]` and starts a 16-process grading pool at import. [OBS:poc/e0102_grade.py:16-17,79-84]
- `graded.jsonl` stores only primitive fields: `finish_reason`, `think_closed`, `answer_text`, `parsed`, `canonical`, `failure_kind`, `F`, `L` and the label fields. S, R, Z and majority membership are computed by `shortness`, `zkey` and `majority`. [OBS:poc/e0102_grade.py:60-73] [OBS:poc/e0102_analysis.py:95-118]

The revision handles this as follows:
- **Isolated functions.** P0 builds `poc/t08_pure.py` by extracting `midrank`, `shortness`, `decomp`, `zkey` and `majority` from `e0102_analysis.py` with `ast`, never executing its module body. It does the same for the `grade` body's parse branch and the `failure_kind`/`F` expressions of `e0102_grade.py`. The extracted source text of each function is hashed and must equal the text in the file.
- **Faithfulness check.** The original `e0102_analysis.py fixtures` mode runs as a subprocess with `OUT` set to an empty scratch directory. Its `fixtures.json` must match the isolated functions' output on the same three synthetic panels.
- **Gate (a), stored fields.** ρ_ref's `parsed`, `canonical`, `failure_kind` and `F` must equal the stored values on 80/80 calibration rows.
- **Gate (b), derived functions.** S, R, Z and majority membership are computed twice with the frozen isolated functions, once from stored fields and once from replayed fields, and must agree on 80/80.
- **No label access.** The P0 loader keeps a whitelist of fields and drops `correct` and `detail` (the checker verdict text). It asserts that both are absent. `check()` is never called.

**Major 2: zero conflicts do not imply a zero contrast.** Accepted. An unspecified field passes `primitive_type=None` or `depth=None` to the parser, which changes how it parses: `match_list_depth(x, None)` is the identity, and type `None` changes `parse_answer`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-20]
- **When equality holds by construction.** Only when every instance's type and depth fields are an explicit match and extraction is identical (fixture 3). In that case the primary contrast is identically zero.
- **Otherwise.** P1 computes every registered contrast and keeps the contributions of unspecified fields as their own stratum.
- **C-0163.** Its empirical outcome is now decided only by the negative-only endpoint rule. "Explicit conflict" and "parameter change" are reported as candidate attributions of the residual, never as falsifiers.

**Major 3: C-0162 over-interprets the residual.** Accepted. C-0162 is renamed an operational comparator-sensitivity hypothesis. Its statistic is unchanged: |D_v \ D_c| / |D_v| given |D_v| ≥ 5, where:
- D_v is the set of rows whose parse status differs between the benchmark parser and the validating public reader;
- D_c is the same set for the coercing public reader.

A share below 0.80 is read only as "residual disagreement between the reference parser and the public reader". The residual is attributed by manifest stratum (explicit match, explicit conflict, unspecified). It is never read as proof that the public text lacks the information.

**Minor: single finished state.** Accepted. The grader sets `F = 1` only when `finish_reason == "stop"`, thinking is closed and the answer parsed. Under those conditions its `failure_kind` expression evaluates to `"none"`. So every F = 1 row has Z = `stop|closed=True|parsed=True|none`. [OBS:poc/e0102_grade.py:71-72] Both public readers compute `failure_kind` and F with the same extracted expressions, using their own parse result, so the same holds for them. [INFER]

The assertion remains as a regression check. A violation counts as an implementation mismatch in both the gate and the decision table: it must be repaired before P1 (stage D). The W_R per-flip bound is therefore derived from the code rather than left conditional.

```response
- issue: "P0 requires an unchanged import of e0102_analysis.py, which reads command-line arguments and executes a mode at import time, and treats derived rewards, state keys and majority memberships as stored fields."
  decision: accept
  reason: "Pure functions are extracted by AST with source-hash checks and validated against the original fixtures mode run in a scratch directory; stored-field reproduction (parsed, canonical, failure_kind, F) and derived-function agreement (S, R, Z, majority) are separate gates; correctness fields are dropped by a whitelist loader and check() is never called."
- issue: "Zero explicit conflicts does not imply a zero primary contrast when fields are unspecified, and C-0163 used absence of conflicts as a falsifier."
  decision: accept
  reason: "Equality by construction is asserted only when every type and depth field explicitly matches; otherwise all contrasts are computed with unspecified-field contributions kept as a stratum, and C-0163 is decided only by its signed endpoint rule with mechanisms reported as attributions."
- issue: "C-0162 interprets residual disagreement as proof that information differs."
  decision: accept
  reason: "C-0162 becomes an operational comparator-sensitivity hypothesis; a below-threshold share is read only as residual reference-versus-public-reader disagreement, attributed by manifest stratum."
- issue: "The single-finished-state assertion is both a mandatory fixture and a soft condition."
  decision: accept
  reason: "F = 1 implies failure_kind = none and an identical state key in the grader code; the assertion is a regression check whose violation is an implementation mismatch requiring repair before P1, everywhere in the design."
```

## Analysis

### Code facts (all from source reading)
- **Where the shape comes from.** `Problem.parse` takes the primitive type from `get_primitive_type()`, which defaults to `cls.config.original_solution`. It takes the depth from `get_depth(cls.config.original_solution)`. It then runs `parse_answer` and `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337,365-367]
- **What E-0102 grades.** Its instances are re-parameterised variations, but the config, and with it `original_solution`, stays the original problem's. [OBS:poc/run_compute.py:186-201]
- **Coercion is lossy.** At depth 0, a flat multi-element list with type `str` or `None` is joined into one string. One level below the target depth, the answer is wrapped losslessly. With depth `None`, the answer passes through unchanged. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
- **Answer text is stored.** `graded.jsonl` keeps `answer_text` (the text after the last `</think>`), so P0 can replay the parser without opening the generation files. [OBS:poc/e0102_grade.py:66-67]
- **State of E-0102.** Only the 80 calibration rows are graded. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model (unchanged except where noted)
Notation: I = 64 instances, K = 8 attempts per instance. Y\*_ij is the validity of attempt j on instance i, judged against the public specification and independent of the reader. For reader q and reward X ∈ {F, R, M} (M = majority membership):
- **Total covariance:** T_X^q = (1/I)Σ_i (1/K)Σ_j Y\*_ij (X^q_ij − X̄^q_i).
- **Within-state covariance:** W_R^q is the same quantity, with R centred within reader-q states.
- **Contrasts are linear in Y\*.** Every contrast has the form ΔE = Σ c^E_ij Y\*_ij. The coefficients use no labels, so they are frozen and hashed before any label is read. [INFER]
- **Per-flip bound.** One row whose F differs between readers moves T_F or T_R by at most (7/8)/512 ≈ 0.0017. The same bound holds for W_R, because every finished row shares one state (shown above). Insertion identity: ΔW_i = (1/IK)·(m/(m+1))·(Y_k − Ȳ)(S_k − S̄). T_M has no such bound. [INFER]
- **Bounds for unreviewed rows.** L_E = Σ_known c·Y\* + Σ_unknown min(0, c), and H_E = Σ_known c·Y\* + Σ_unknown max(0, c).
- **Classification with τ = 0.005:**
  - negligible if L > −τ and H < τ;
  - positive if L ≥ τ;
  - negative if H ≤ −τ;
  - unresolved otherwise.

### Readers (unchanged)
| Reader | Extraction and parsing | Where type and depth come from |
|---|---|---|
| ρ_ref | E-0102's own parser | reference solution |
| ρ_S^coerce (primary comparator) | identical code, including `match_list_depth` coercion | public manifest, `None` where unspecified |
| ρ_S^valid (secondary) | identical extraction and `parse_answer`; never joins or reduces | public manifest; accepts if depth is unspecified, equals the manifest depth, or is one below with a lossless wrap; otherwise "shape mismatch" |

The manifest is written from `str(obj)` and `get_formatting()` only, with quoted text for every field. Any access to `original_solution` from manifest or public-reader code raises an error.

### Competing hypotheses
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (no material effect) | The public text fixes the same type and depth almost everywhere, and many rows hit the token cap. | ≤ 2 parse disagreements, and T_R, W_R and T_M all negligible | Moderate-high [SPEC] |
| C-0156 (positive empirical contrast) | Proposed explanation, reported by stratum and not part of the prediction: the reference shape rejects malformed, mostly invalid answers. | Positive-only rule: one of T_F, T_R has L ≥ τ, and both have L > −τ | Low-moderate [SPEC] |
| C-0163 (negative empirical contrast) | Candidate attributions: explicit conflict, or a parameter change in the variation. | Negative-only rule: one of T_F, T_R has H ≤ −τ, and both have H < τ | Low [INFER] |
| C-0157 (majority merge) | Depth-0 joining and type coercion map distinct answers onto one class. | ≥ 5% of eligible instances change by merges only, with no refinement violation | Low-moderate [SPEC] |
| C-0162 (boring: comparator sensitivity) | Validation versus coercion at a fixed public schema. | \|D_v \ D_c\| / \|D_v\| ≥ 0.80 given \|D_v\| ≥ 5 | Moderate [SPEC] |

A grader-artefact check is kept. If the recorded-label and Y\* contrasts differ in sign, or their intervals are disjoint by ≥ 0.005, T06 must repair the grader before using recorded labels.

### Discrimination table
| Hypothesis | (a) P0 field-status table (label-free, CPU-min) | (b) P1 parse-disagreement counts (label-free) | (c) P1 [L, H] on T_F/T_R/W_R/T_M (≤160 labels) | (d) D_v vs D_c sets |
|---|---|---|---|---|
| C-0155 | all-match ⇒ met by construction | ≤ 2 | all negligible | — |
| C-0156 | needs non-match fields | ≥ 3 | positive-only | — |
| C-0163 | needs non-match fields | ≥ 3 | negative-only | — |
| C-0157 | needs non-match fields | — (partition test) | T_M sign | — |
| C-0162 | — | — | — | share ≥ 0.80 |

Measurement (a) has the highest information per unit cost. If every field matches, the whole primary arm reduces to a statement that holds by construction. If not, (a) decides which strata P1 must label.

### Power (rule 11)
All primary quantities are exact values on this panel with deterministic bounds, so a sampling MDE (minimum detectable effect) does not apply. The detectable resolution is 0.0017 per flipped row for T_F, T_R and W_R. The scope is E-0102's panel only, so nothing here licenses a population claim (rule 16). No reader changes generation or token counts, so the accuracy–tokens trade-off is unaffected. [INFER]

### Sceptic's check
- **Graveyard.** No entry concerns answer readers. C-0149 (an earlier reader-contrast hypothesis on gpt-oss-120b attempts) stays parked, and its revive condition is not met.
- **Bias in the manifest.** The manifest author must not see reference values. Access raises an error, and Codex audits that no field was copied.
- **Who judges Y\*.** Claude alone adjudicates Y\*, so checker outputs are reported separately as evidence.
- **Weak null.** If most fields are unspecified, the C-0155 test is weak, and the result will say so.

## Open questions
- **How many of the 64 instances have every field matching, and how many have explicit conflicts or unspecified fields?** Unknown. The cheapest check is P0's label-free table (about 15 CPU-minutes).
- **Is `run_compute` import-safe?** Unknown. P0 checks it by importing in a scratch directory and asserting that no file is written.
- **When will E-0102's main panel be graded?** Unknown. P1 waits for it.

## Ranked shortlist
1. **P0, preparation and dry run** (0 GPU-hours, about 15 CPU-minutes). It yields the field-status table and the replay gates.
2. **P1, reader comparison** (0 GPU-hours, ≤ 1 CPU-hour plus ≤ 160 labels). It depends on E-0102's main panel and on P0 passing pre-flight.
3. **Tell T06** that E-0102's rewards and recorded label use the original problem's solution shape.
4. **Deferred:** C-0158 (several valid constructions per instance) and C-0159 (wrong answers collide on degenerate objects).

## Parking lot
- If a public-schema reader is validated, make it the default reader for every Part B majority-vote reward arm. This is T06's decision.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0155","notes":"Iteration 83 (thread T08): equality of the benchmark parser and the coercing public-schema reader holds by construction only when every instance's type and depth fields explicitly match the reference; otherwise all registered contrasts are computed with unspecified-field contributions retained. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 higher than the same reward computed with a coercing public-schema reader, while neither contrast is materially negative; the proposed explanation, that reference shape rejects malformed and mostly invalid answers, is reported by manifest stratum and is not part of the prediction.","predictions":["At least one of the finish-only and shortness total-covariance contrasts (benchmark parser minus coercing public reader) has a lower bound of at least 0.005, and both have lower bounds above -0.005."],"falsified_by":"Both contrasts have upper bounds below 0.005 (material positive effect excluded), or either is resolved negative with an upper bound of -0.005 or less; bounds straddling the threshold leave the claim unresolved.","notes":"Iteration 83 (thread T08): empirical contrast separated from its proposed explanation. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0162","title":"Comparator sensitivity: validation versus coercion","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, at a fixed publicly derived answer schema, most rows whose parse status differs between the benchmark parser and a validating public-schema reader stop differing when the public-schema reader instead applies the benchmark's own coercion code, so those disagreements are sensitive to the comparator's operation; a smaller share is read only as residual disagreement between the reference-shaped parser and the public reader, attributed by manifest stratum, not as proof that public text lacks the information.","predictions":["Given at least 5 rows in the validating-reader disagreement set, at least 80% of them are absent from the coercing-reader disagreement set; rows newly introduced by coercion are reported separately."],"falsified_by":"Fewer than 80% of the validating-reader disagreement rows disappear under the coercing public-schema reader, given at least 5 such rows; fewer than 5 rows makes the claim non-evaluable.","notes":"Iteration 83 (thread T08): renamed as an operational comparator-sensitivity hypothesis after gate review. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0163","statement":"On E-0102's 64-instance Qwen3-4B MathConstruct panel, the finish-only or shortness reward computed with the benchmark parser (answer type and list depth from the original problem's reference solution) has covariance with adjudicated validity at least 0.005 lower than the same reward computed with a coercing public-schema reader, while neither contrast is materially positive; explicit schema conflicts and parameter-induced schema changes are candidate attributions reported separately, not part of the prediction.","predictions":["At least one of the finish-only and shortness total-covariance contrasts (benchmark parser minus coercing public reader) has an upper bound of at most -0.005, and both have upper bounds below 0.005."],"falsified_by":"Both contrasts have lower bounds above -0.005 (material negative effect excluded), or either is resolved positive with a lower bound of 0.005 or more; bounds straddling the threshold leave the claim unresolved.","notes":"Iteration 83 (thread T08): the absence of explicit conflicts is no longer a falsifier; mechanisms are attributions only. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 83 (thread T08): gate review accepted in full. poc/e0102_analysis.py and poc/e0102_grade.py execute at import, so preparation extracts their pure functions by AST with source-hash and fixture-equivalence checks; stored-field and derived-function reproduction are separate gates; F = 1 implies failure_kind none and one finished state in the grader code, kept as a regression assertion whose failure requires repair. No status change."}
```

```concept
flowchart LR
  G["E-0102 graded rows (answer_text, finish, L)"] --> W[whitelist loader: no labels]
  W --> P["rho_ref: reference type + depth"]
  W --> C["rho_S coerce: public type + depth (changed)"]
  W --> V["rho_S valid: validate only (changed)"]
  X["t08_pure.py: AST-extracted shortness, zkey, majority (changed)"] --> R
  P --> R["F, R=F*S, Z, majority"]
  C --> R
  V --> R
  R --> K["frozen coefficients for T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
```

~~~prereg
# Preregistration — P0: preparation and dry run for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure, fixtures, label-free tables; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation only; no correctness label is read)
- Question: Can E-0102's parser and reward functions be replayed import-safely and exactly on its 80 stored calibration rows, do two public-schema readers pass pre-written fixtures, and for how many of the 64 panel instances do the public type and depth fields explicitly match, explicitly conflict with, or leave unspecified the reference shape?
- Depends on: E-0102 (running; reads only its 80 graded calibration rows with correct/detail dropped, its instance manifest, and rendered public prompts)

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| Replay executable as frozen | Gate (a): rho_ref reproduces stored parsed, canonical, failure_kind, F on 80/80. Gate (b): S, R, Z, majority membership from replayed fields equal those from stored fields under the isolated functions, 80/80. Isolated functions reproduce the original fixtures-mode output. All fixtures pass. | Any mismatch: infeasible, stage D |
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
single_finished_state_violation: implementation_mismatch_repair_before_P1
secondary_metric: instance_counts_by_field_status_all_match_explicit_conflict_unspecified
by_construction_zero_only_if: every_type_and_depth_field_explicit_match
```

## Design
- Manipulated variable: none (preparation).
- Import safety: `poc/t08_pure.py` is generated by `ast` extraction of midrank, shortness, decomp, zkey and majority from `poc/e0102_analysis.py`, and of the parse branch of `grade` plus the failure_kind/F expressions from `poc/e0102_grade.py`. Neither module is imported. Each extracted source segment's SHA-256 is recorded and asserted equal to the segment in the file. The original `python poc/e0102_analysis.py <scratch> fixtures` runs as a subprocess in an empty scratch directory, and its `fixtures.json` must equal the isolated functions' output. `run_compute` is imported in a scratch working directory with a file-write audit, and any file created fails the gate. Instances are built exactly as the grader does (`RC.problems("mcong")`, `RC._MC[id]`).
- Label isolation: the loader whitelists id, seed, finish_reason, think_closed, answer_text, parsed, canonical, failure_kind, F and L. It asserts that `correct` and `detail` are absent after loading. `check()` is never called.
- Readers: rho_ref is `o.parse`, unchanged. rho_S^coerce uses the identical `parse_answer` and `match_list_depth` with manifest type and depth (None where unspecified). rho_S^valid validates without joining. Each reader's failure_kind and F use the extracted grader expressions on its own parse result.
- Manifest: one entry per instance, built from `str(obj)` and `get_formatting()` with verbatim quotes. Depth: single value → 0; list, set or sequence of numbers → 1; pairs, tuples, matrix or grid → 2; deeper only if stated; else unspecified. Type: integer → int; rational or fraction → Fraction; real → float; string or word → str; else unspecified. Any access to `config.original_solution` from manifest or public-reader code raises. The manifest is hashed before the field-status table is computed.
- Label-free outputs: the field-status table per instance (all match / explicit conflict / unspecified, for type and depth separately); an original-versus-variation public-schema comparison where the original prompt renders from public text alone; calibration disagreement counts per public reader (no equality gate).
- Strongest simple baseline: E-0102's stored graded fields.
- Seeds: deterministic; synthetic panels use seed 20261207.
- Known-answer tests (expected outputs written to fixtures.json before running):
  1. Gates (a) and (b) above, including the instance with the literal ellipsis command (8 stored parse failures).
  2. One fixture per schema kind (int, Fraction, float, str, depth-1 list, depth-2 tuples, matrix, set, unspecified) for both public readers.
  3. With a manifest equal to the reference shape, rho_S^coerce equals rho_ref on every input.
  4. A flat list at depth 0 with type str is joined by rho_ref and rho_S^coerce and rejected by rho_S^valid; a depth-0 answer under depth 1 is wrapped by all three readers.
  5. On 10^4 synthetic panels, the coefficient identities for T_F, T_R, W_R and T_M hold to 1e-12, and [L, H] contains the true contrast for every completion of the unknown labels.
  6. Permuting labels leaves coefficients and partitions unchanged.
  7. Equal partitions with different canonical strings are flagged as a tie-rule-only difference.
  8. Regression: every F = 1 row shares one Z under each reader, and the insertion identity ΔW_i = (1/IK)(m/(m+1))(Y_k − Ȳ)(S_k − S̄) holds on synthetic panels.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gates pass and Codex's substantive pre-flight passes | executable as frozen | none | P1 runs once E-0102's main panel is graded |
| Pre-flight finds a definition error | repairable | none | D |
| Any gate (a)/(b) mismatch, fixture failure, import side effect or single-state violation | infeasible / implementation mismatch | none | D |
| Every type and depth field is an explicit match | primary contrast identically zero | note: C-0155 met by construction; C-0156, C-0157, C-0163 non-evaluable on the primary contrast | P1 runs only the secondary validating-reader contrast (C-0162) |
| Any field unspecified or conflicting | contrasts not determined | none | P1 computes all contrasts with stratum contributions |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 15 CPU-minutes plus manifest writing for 64 instances; run through `python -m rloop job` with jobs.jsonl.

## Pseudocode
```
extract pure functions via ast -> t08_pure.py; assert segment hashes
subprocess: original e0102_analysis.py <scratch> fixtures -> compare with isolated output
scratch-cwd import of run_compute with file-write audit; build instances
load 80 rows with whitelist; assert no correct/detail
write manifest (no original_solution access); hash; write fixtures.json; hash
gate a: rho_ref replay vs stored parsed/canonical/failure_kind/F
gate b: derived S, R, Z, majority from stored vs replayed fields
fixtures 2-8; field-status table; original-vs-variation schema; calibration disagreement counts
write stage0.log, hashes, tables; STOP for Codex pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163; reports on C-0154
- Question: On E-0102's 512 Qwen3-4B MathConstruct attempts, does taking type and depth from the public text instead of the reference (same code otherwise) change the finish, shortness and majority rewards, and is any change aligned with valid answers, against them, or sensitive only to the comparator's operation?
- Depends on: E-0102 (main panel graded). Precondition: P0 passed its gates and Codex's pre-flight; otherwise P1 stops as infeasible. If P0 found every field an explicit match, only the C-0162 and secondary sections run.
- Scope: E-0102's panel only; no population claim and no claim of training benefit.

## Frozen endpoints
T_F, T_R, W_R, T_M. Primary contrast: rho_ref minus rho_S^coerce. The secondary contrast against rho_S^valid is label-free only and uses no review budget. τ = 0.005: negligible if L > −τ and H < τ; positive if L ≥ τ; negative if H ≤ −τ; else unresolved.

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Fails when |
|---|---|---|
| C-0155 | parse disagreements ≤ 2 of 512, and T_R, W_R, T_M all negligible | ≥ 3 disagreements, or any of T_R, W_R, T_M resolved positive or negative |
| C-0156 | one of T_F, T_R has L ≥ τ and both have L > −τ | both H < τ, or either resolved negative |
| C-0163 | one of T_F, T_R has H ≤ −τ and both have H < τ | both L > −τ, or either resolved positive |
| C-0157 | ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) change by merges only, with no refinement violation | identical partitions, any violation, or share < 5% |
| C-0162 | given \|D_v\| ≥ 5, \|D_v \ D_c\| / \|D_v\| ≥ 0.80 | share < 0.80 (read only as residual reference-versus-public disagreement) |
| Grader artefact | recorded-label and Y* contrasts agree | different sign, or intervals disjoint by ≥ 0.005 |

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
C-0155: {parse_disagreement_rows_lte: 2, T_R: negligible, W_R: negligible, T_M: negligible}
C-0156: {positive_only: "any L>=tau among T_F,T_R and both L>-tau"}
C-0163: {negative_only: "any H<=-tau among T_F,T_R and both H<tau", mechanisms: attribution_only}
C-0157: {merge_only_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2}
C-0162: {min_Dv: 5, share_Dv_minus_Dc_gte: 0.80, below_threshold_reading: residual_disagreement_only}
derived_bound: "one F flip moves T_F, T_R or W_R by at most 0.875/512 = 0.0017 (single finished state from grader code)"
```

## Design
- Manipulated variable: the reader (P0 artifacts, with hashes asserted).
- Controlled: identical rows and texts. S is held fixed over all 8 attempts; R = F·S; Z per reader from the extracted zkey; majority on each reader's full parsed domain with E-0102's tie rule.
- Strongest simple baseline: rho_ref rewards as E-0102 computes them, paired row by row.
- Known-answer test: gates (a) and (b) are re-run on all 512 rows (any mismatch: infeasible); P0's synthetic identities are re-run.
- Coefficients (frozen and hashed before any label is read): c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK) for X ∈ {F, R, M}; c^W_ij = (a^ref_ij − a^S_ij)/(IK).
- Y*: validity of the submitted answer against the public specification, judged by Claude. Checker outputs are kept as separate evidence, and Codex audits the retained evidence.
- Review: rows with any nonzero primary coefficient, ordered by max_E |c|, tie-break (instance, seed), at most 160 rows. Unreviewed rows enter [L, H].
- Attribution: every disagreement and coefficient mass is reported by stratum (explicit match / explicit conflict / unspecified) and by whether the original and variation public schemas differ.
- Merge audit: a census if N ≤ 60 newly merged pairs; otherwise a sample of n = 60, reporting both the sample bound and the population bound.

## Metrics
- Primary (label-free first): disagreement counts; the sets D_v, D_c, D_v \ D_c and D_c \ D_v; tie-only differences; refinement violations; coefficient mass per endpoint and stratum.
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
| Grader artefact | recorded labels misaligned with valid answers | note on C-0154 | T06 repairs the grader |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows

## Pseudocode
```
assert P0 passed + hashes; load 512 rows via whitelist loader
gates a/b on 512 rows -> mismatch STOP INFEASIBLE
per reader: parsed, canonical, failure_kind, F, R, Z, majority
label-free: D_v, D_c, partitions, strata; coefficients; hash
review top rows by max|c| (cap 160) -> Y*; [L,H]; decision rows; results.md
```
~~~

~~~brief
**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes all four problems the last design review found. Nothing has been measured yet.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting from the original problem's solution. Do those rewards change when type and nesting come only from the public problem text, and does any change favour or hurt valid answers?
**Result.** A zero-GPU preparation run replays the parser on 80 stored rows. Because the existing analysis scripts run code on import, their functions are now extracted and checked against the originals instead of being imported. The run also tests two public-text readers and counts, per problem, whether the public shape matches the reference, conflicts with it, or is left unspecified. "No difference by construction" is now claimed only when every field matches. A comparison then bounds each reward's shift in alignment with hand-checked validity.
**Why we think so.** Source-code reading and reasoning only.
**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005. For "comparator sensitivity": more than 20% of the differences remain when the public reader uses the benchmark's own reshaping code.
**Disagreements.** None open. All four review objections were accepted.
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
- Code observations (source reading, not experiments): C-0154, E-0102's label-free rewards use the benchmark parser, which takes answer type and nesting from the original problem's solution; C-0150, the gpt-oss MathConstruct runner feeds that parser's format errors back to the model.
## Current hypotheses
**Part A (thread T05; C-0100, restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 recorded one attempt at 50.7% accuracy with 10.5 thousand tokens, restart at 53.3% with 14.3 thousand, and ASC-2 at 54.1% with 27.1 thousand. Failed-run costs were not charged. The method candidate is C-0146, a capped first attempt followed by a restart. An instrument check comes first. Reasoning only.

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Thread T08 checks whether E-0102's rewards depend on the reference answer shape by comparing the benchmark parser with readers built from the public problem text. The candidates are:
- no material effect (C-0155);
- a positive alignment contrast (C-0156);
- a negative alignment contrast (C-0163);
- merged majority classes (C-0157);
- comparator sensitivity, validation versus coercion (C-0162).

All are reasoning only. A zero-GPU preparation run, revised after design review to replay the scripts safely, comes first.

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
All four gate objections are fixed against the actual source. P0 now replays the scripts without importing them, and its gates separate stored fields from derived quantities. Both experiments cost 0 GPU-hours. P0 can run on stored calibration rows as soon as it is queued. P1 waits for Codex's pre-flight and E-0102's main panel. Once the preregs are queued, the thread should analyse their results.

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
escalate_reason: "This thread's design has been rejected at the gate several times without any measurement. If this revision is rejected again, please allow the 15-minute CPU-only preparation run (a replay on E-0102's 80 stored rows, with no correctness labels read) to run as a pilot, so that the next review sees real data. For thread T06: E-0102's rewards and recorded labels take answer type and nesting from the original problem's solution, while the graded problems are re-parameterised variations."
```
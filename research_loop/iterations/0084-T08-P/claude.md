Verified the reviewer's points against the source; now writing the revised Stage P answer.

## Summary

This is Stage P for thread T08, revised a second time after the last gate review. T08 asks whether the "label-free" rewards in E-0102 quietly use the reference solution's answer shape. E-0102 is the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts. The previous gate review raised three issues: two major and one minor. I checked each against the source code and accept all three.

- **Depth fixtures.** In the benchmark's `get_depth`, a Python set returns depth 0, and an empty list raises `IndexError`. The draft fixtures expected `{1,2,3} → 1` and `[] → unspecified`, so they could never pass. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/utils.py:45-55] The fixtures are now split into two named contracts. A benchmark-object contract keeps the source's behaviour. A public-schema contract follows the serialization the problem text quotes.
- **Tie rule.** Equal answer classes with different canonical strings do not by themselves change which class wins a majority vote. "Tie-rule-only" is now defined as a change in majority membership that comes only from how lexical ordering breaks a tie.
- **Stage transition.** This answer votes to stay in P until the preparation run is admitted to the queue. It does not vote A.

The source check found one consequence that matters for the science. `get_primitive_type` handles sets, but `get_depth` does not. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:365-374] Suppose an original solution is stored as a Python set. Then the benchmark parser expects depth 0, so a multi-element integer answer raises `ValueError` and gets F = 0. The parser itself normalizes `\{…\}` into list notation. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-31,47-48] Such instances are a genuine explicit-conflict stratum, not a manifest error. [INFER]

All of the evidence is source reading and derivation; no numbers were produced. I am moderately to highly confident the design runs as written.

## Responses to the gate review

**Issue 1 (major): the depth fixtures mix public serialization with Python-object behaviour.** I accept. I verified that only `list` and `tuple` enter the recursive branch of `get_depth`. A `set` falls through to `return 0`, and `[]` reaches `depths[0]` and raises `IndexError`. Two contracts are now frozen and hashed before the manifest is built:
- **Benchmark-object contract (contract B).** This is the exact output of `get_depth` and `get_primitive_type` on Python objects. Fixtures:
  - `5→0`
  - `(1,2)→1`
  - `[(1,2),(3,4)]→2`
  - `[[1,2],[3,4]]→2`
  - `{1,2,3}→0`
  - `[1,[2]]→None`
  - `[]→IndexError`

  Contract B describes how ρ_ref behaves. It is used only when the reference shape is computed for the field-status table, after the manifest is hashed. When the reference depth raises, the instance's status is "reference-undefined". In that case ρ_ref fails every row of the instance, and that is reported as its own stratum.
- **Public-schema contract (contract S).** This is the depth of the serialization quoted from the public formatting text. A scalar has depth 0, and each required container level adds 1. A set written as `\{…\}` or as a list has depth 1, because `normalize_string` turns `\{ \}` into parentheses. A single pair has depth 1, and a list of pairs has depth 2. A matrix serialized as a list of rows has depth 2. Anything empty, mixed or unstated is unspecified. Fixtures are given as quoted-instruction → depth: "a set of integers"→1, "a list of pairs (a,b)"→2, "a single integer"→0, "a matrix as a list of rows"→2, no stated format→unspecified. "Unspecified" is a manifest policy; it does not assert anything about what `get_depth` returns.
- **Equality requirement.** The two contracts must agree only where they describe the same representation: Python lists and tuples of scalars or uniformly nested lists, and their list serializations. On sets and empty objects they are expected to differ, and those cases go into the field-status table as conflict or reference-undefined, not as gate failures.

**Issue 2 (minor): tie-rule-only differences can be overreported.** I accept. P0 and P1 report three categories separately:
- **Canonical renaming.** The parsed domains and partitions are equal, but the class labels differ.
- **Tie-rule-only.** The parsed domains and partitions are equal, the maximum-frequency classes are tied, and the majority-membership vectors differ because `sorted(...)[0]` picks a different tied class.
- **Partition change.** The partitions themselves differ.

**Issue 3 (major): the vote for A repeats a rejected transition.** I accept. The vote is `next: P`. Both preregistrations are submitted for queue admission, and P1 depends on P0 passing and on E-0102's main panel being graded. Queue admission is reported separately from scientific approval. A becomes appropriate once results exist.

```response
- issue: "The preparation gate requires depth fixtures to reproduce get_depth, but the source returns depth zero for a Python set and raises IndexError for an empty list."
  decision: accept
  reason: "Verified in utils.py:45-55; fixtures are split into a benchmark-object contract that reproduces get_depth exactly (set→0, []→IndexError, mixed→None) and a public-schema contract derived from quoted serialization (set written as a list→1, ambiguous→unspecified), equality is required only on shared representations, and both contracts are frozen and hashed before the manifest is built; reference-undefined instances form their own stratum."
- issue: "Different canonical strings under equal partitions do not necessarily change the lexical-tie majority."
  decision: accept
  reason: "Canonical renaming, tie-rule-only (equal domains and partitions, tied maxima, different majority-membership vectors) and partition change are reported as three separate categories."
- issue: "The draft proposes next: A with no admitted experiment or results for this thread."
  decision: accept
  reason: "The vote is P; P0 is submitted for queue admission and P1 depends on P0 passing and on E-0102's main panel being graded."
```

## Analysis

### Code facts (source reading)
- **Where the shape comes from.** `Problem.parse` takes the primitive type from `get_primitive_type()` and the depth from `get_depth(cls.config.original_solution)`. It then calls `parse_answer` and `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337]
- **Sets are handled inconsistently.** `get_primitive_type` recurses into sets, but `get_depth` gives a set depth 0. [OBS:problem.py:365-374] [OBS:utils.py:45-55]
- **Coercion at depth 0.** A multi-element flat list is joined into one string when the type is `str` or `None`. Otherwise it raises `ValueError`. [OBS:parsing.py:23-31]
- **Set notation in answers.** `normalize_string` maps `\{ \}` and `[ ]` to parentheses, so a set written in an answer is parsed as a list. [OBS:parsing.py:42-48]
- **Variations.** E-0102 grades re-parameterised variations, but `original_solution` stays the original problem's solution. [OBS:poc/run_compute.py:186-201]
- **Majority rule.** Classes are counted over parsed canonical strings, and ties go to the lexically first string. [OBS:poc/e0102_analysis.py:99-104]
- **Import side effects.** `e0102_analysis.py` and `e0102_grade.py` run code when imported, so pure functions are extracted by AST with hash checks. [OBS:poc/e0102_analysis.py:15,249] [OBS:poc/e0102_grade.py:16-17,79-84]
- **Grading status.** Only E-0102's 80 calibration rows are graded so far. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model (unchanged)
I = 64 instances and K = 8 attempts. Y\*_ij is the adjudicated validity of attempt j on instance i against the public specification. For a reader q and a reward X ∈ {F, R, M}, the total covariance is T_X^q = (1/I)Σ_i(1/K)Σ_j Y\*_ij(X^q_ij − X̄^q_i). Here F is the finish-only reward, R = F·S is the shortness reward and M is majority membership. W_R^q is the same quantity with R centred within reader states.

Every contrast between readers has the form ΔE = Σ c^E_ij Y\*_ij. The coefficients need no labels, so they are frozen before any label is read. With unknown labels the contrast lies in bounds [L, H], and the identification width is H − L = Σ_unknown |c|. With τ = 0.005, an endpoint is:
- negligible if L > −τ and H < τ;
- positive if L ≥ τ;
- negative if H ≤ −τ;
- unresolved otherwise.

One row whose F flips between readers moves T_F, T_R or W_R by at most (7/8)/512 ≈ 0.0017. That is an upper sensitivity bound, not a resolution. [INFER]

New prediction under contract B: on any instance whose original solution is a Python set with integer elements, ρ_ref rejects every multi-element answer. On that stratum, all F differences between readers have ρ_ref = 0. [INFER]

### Competing hypotheses (unchanged statements)
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (no material reader effect) | The public text fixes the same type and depth almost everywhere. | ≤ 2 parse disagreements; T_R, W_R and T_M all negligible | Moderate. Lowered from moderate-high, because set-typed originals would produce systematic disagreements. [SPEC] |
| C-0156 (reference shape raises alignment) | The reference shape rejects malformed answers, which are mostly invalid. | One of T_F, T_R has L ≥ τ, and both have L > −τ | Low-moderate [SPEC] |
| C-0163 (reference shape lowers alignment) | Explicit conflicts, such as set-depth-0 originals or parameter changes, reject valid answers. | One of T_F, T_R has H ≤ −τ, and both have H < τ | Low-moderate. Raised from low for the same reason. [INFER] |
| C-0157 (majority merge) | Depth-0 joining and type coercion merge distinct answers into one class. | ≥ 5% of eligible instances change by merges only | Low-moderate [SPEC] |
| C-0162 (boring: comparator sensitivity) | Validation versus coercion at a fixed public schema. | \|D_v \ D_c\| / \|D_v\| ≥ 0.80, given \|D_v\| ≥ 5 | Moderate [SPEC] |

### Discrimination table
| Hypothesis | (a) P0 field-status table, including reference-undefined and set strata (label-free) | (b) P1 disagreement counts | (c) P1 [L, H] (≤ 160 labels) | (d) D_v vs D_c |
|---|---|---|---|---|
| C-0155 | all match ⇒ met by construction | ≤ 2 | all negligible | — |
| C-0156 | all match ⇒ failed | ≥ 3 | positive only | — |
| C-0163 | all match ⇒ failed; set-depth-0 conflicts make it plausible | ≥ 3 | negative only | — |
| C-0157 | all match ⇒ failed if eligible instances exist | — | structural partition | — |
| C-0162 | — | — | — | share ≥ 0.80 |

Measurement (a) has the highest information per unit cost: about 15 CPU-minutes and 0 GPU-hours.

### Power (rule 11)
The endpoints are exact values on a fixed panel, with deterministic bounds, so a sampling MDE (minimum detectable effect) does not apply. The identification width is reported before any label is read. No population claim follows (rule 16). The readers do not change generation, so the accuracy–tokens trade-off is unaffected. [INFER]

### Sceptic's check
- **Graveyard.** No graveyard entry concerns answer readers. C-0149 (a gpt-oss-120b reader contrast) stays parked; its revive condition is not met.
- **Manifest bias.** The manifest code raises an error if it accesses `original_solution`. Contract B is evaluated only after the manifest hash is recorded.
- **Adjudication.** Claude adjudicates Y\* as valid, invalid or unresolved, so Y\* is not independent ground truth.
- **Literature.** The verified papers motivate the question and supply no panel-specific evidence:
  - TTRL uses majority-vote rewards. [FACT:arXiv:2504.16084]
  - MathConstruct is the benchmark. [FACT:arXiv:2502.10197]
  - A study of rule- and model-based verifiers documents verifier format errors. [FACT:arXiv:2505.22203]

## Open questions
- **Set-typed or empty reference solutions.** How many of the 64 instances have one? We don't know yet. P0's field-status table gives the count in about 15 CPU-minutes.
- **Grading of the main panel.** When will E-0102's main panel be graded? That is up to T06's queue, and P1 waits for it.

## Ranked shortlist
1. **P0, preparation and dry run.** 0 GPU-hours and about 15 CPU-minutes. It checks that the replay is safe and exact, checks the two fixture contracts, and builds the field-status table with set and reference-undefined strata.
2. **P1, reader comparison.** 0 GPU-hours, ≤ 1 CPU-hour and ≤ 160 adjudicated answers. It depends on P0 passing and on E-0102's main panel being graded.
3. **Tell T06** that a set-typed original solution makes the benchmark parser reject multi-element answers, which may bias E-0102's labels and rewards on those instances.
4. **Deferred:** C-0158 (several valid constructions per instance) and C-0159 (degenerate plurality).

## Parking lot
If the public-schema reader is validated, it could become the default reader for Part B's reward arms. That decision belongs to T06.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0155","notes":"Iteration 84 (thread T08): fixtures split into a benchmark-object contract (exact get_depth: set→0, empty list→IndexError, mixed→None) and a public-schema contract (depth of the quoted serialization; a set written as a list has depth 1); because get_depth gives Python sets depth 0 while get_primitive_type recurses into them, set-typed original solutions make the benchmark parser reject multi-element answers, which is an explicit-conflict stratum that lowers the prior of this claim. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 84 (thread T08): canonical renaming, tie-rule-only differences (equal parsed domains and partitions, tied maxima, different majority-membership vectors from lexical tie resolution) and partition changes are reported as three separate categories; only partition changes count toward the 5% merge prediction. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0163","notes":"Iteration 84 (thread T08): source reading shows that an original solution stored as a Python set gets depth 0 from get_depth, so the benchmark parser raises on any multi-element answer to that instance and sets the finish reward to 0, a candidate mechanism for a negative alignment contrast reported by stratum only. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 84 (thread T08): third gate review accepted in full: two frozen fixture contracts (benchmark-object and public-schema) with equality only on shared representations, reference-undefined and set-typed strata in the field-status table, a strict tie-rule-only definition, and a vote to stay in P until the zero-GPU preparation run is admitted to the queue. No status change."}
```

```refs-jsonl
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2505.22203","title":"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning"}
```

```concept
flowchart LR
  G["E-0102 graded rows (answer_text, finish, L)"] --> W[whitelist loader: no labels]
  W --> P["rho_ref: reference type + get_depth (contract B)"]
  W --> C["rho_S coerce: public type + depth (contract S, changed)"]
  W --> V["rho_S valid: validate only (changed)"]
  P --> R["F, R=F*S, Z, majority"]
  C --> R
  V --> R
  R --> T["field-status strata: match / conflict / set / ref-undefined / unspecified"]
  R --> K["frozen coefficients T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
```

~~~prereg
# Preregistration — P0: preparation and dry run for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure, fixtures, label-free tables; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation; no correctness label is read)
- Question: Can E-0102's parser and reward functions be replayed import-safely and exactly on its 80 stored calibration rows? Do two public-schema readers pass fixture contracts frozen in advance? For how many of the 64 panel instances do the public type and depth fields match the reference shape, conflict with it (including set-typed originals), leave it unspecified, or face an undefined reference depth?
- Depends on: E-0102 (running; reads only its 80 graded calibration rows with `correct` and `detail` dropped, its instance manifest and the rendered public prompts)

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| Replay executable as frozen | Gate (a): rho_ref reproduces stored parsed, canonical, failure_kind and F on 80/80. Gate (b): S, R, Z and majority from replayed fields equal those from stored fields, 80/80. Isolated functions reproduce the original fixtures-mode output. Both fixture contracts pass. | Any mismatch: infeasible, stage D |
| Primary contrast identically zero | Every type and depth field of all 64 instances is an explicit match, with no set or reference-undefined instance | Otherwise P1 computes contrasts with stratum contributions |
| Single finished state (regression) | All F = 1 rows have Z = stop/closed/parsed/none under each reader | Violation = implementation mismatch, repair before P1 (D) |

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
fixture_contract_B: {"5": 0, "(1,2)": 1, "[(1,2),(3,4)]": 2, "[[1,2],[3,4]]": 2, "{1,2,3}": 0, "[1,[2]]": null, "[]": IndexError}
fixture_contract_S: {"a single integer": 0, "a set of integers": 1, "a list of pairs (a,b)": 2, "a matrix as a list of rows": 2, "no stated format": unspecified}
contract_equality: "required only on lists/tuples of scalars or uniformly nested lists and their list serializations"
single_finished_state_violation: implementation_mismatch_repair_before_P1
secondary_metric: instance_counts_by_stratum_match_conflict_set_typed_reference_undefined_unspecified
all_fields_match_consequence: "exact zero contrasts; C-0155 empirical prediction met; C-0156 and C-0163 failed on panel; C-0157 failed if eligible instances exist, else non-evaluable; statuses stay hypothesized"
```

## Design
- Manipulated variable: none (preparation).
- Import safety: `poc/t08_pure.py` is produced by `ast` extraction of `midrank`, `shortness`, `decomp`, `zkey` and `majority` from `poc/e0102_analysis.py`, plus the parse branch and the failure_kind/F expressions from `poc/e0102_grade.py`. Neither module is imported. The SHA-256 of each extracted segment is asserted. The original `python poc/e0102_analysis.py <scratch> fixtures` runs as a subprocess in an empty scratch directory, and its output must equal the isolated output. `run_compute` is imported in a scratch working directory with a file-write audit, and any file created fails the gate.
- Label isolation: a whitelist loader reads id, seed, finish_reason, think_closed, answer_text, parsed, canonical, failure_kind, F and L, and asserts that `correct` and `detail` are absent. `check()` is never called.
- Readers:
  - rho_ref = `o.parse`, unchanged (contract B).
  - rho_S^coerce = the same `parse_answer` + `match_list_depth`, with the manifest type and the contract-S depth (None where unspecified).
  - rho_S^valid = validate without joining or reducing.
- Manifest: written from `str(obj)` and `get_formatting()` only, with a verbatim quote per field. Any access to `config.original_solution` from manifest or public-reader code raises an error. The manifest is hashed. Only after that is the reference shape computed under contract B (catching IndexError as reference-undefined), and the field-status table built with the strata explicit match / explicit conflict / set-typed original / reference-undefined / unspecified, separately for type and depth.
- Strongest simple baseline: E-0102's stored graded fields.
- Seeds: deterministic; synthetic panels use seed 20261207.
- Known-answer tests (expected outputs written to fixtures.json before running):
  1. Gates (a) and (b), including the instance whose answers contain a literal ellipsis command (8 stored parse failures).
  2. Contract B fixtures equal `get_depth` exactly; contract S fixtures equal the manifest rule; the two contracts agree on every shared representation.
  3. A set-typed synthetic original with integer elements: rho_ref raises on `\boxed{\{1,2,3\}}` and rho_S^coerce at depth 1 parses it.
  4. With a manifest equal to the reference shape (non-set, defined), rho_S^coerce equals rho_ref on every input.
  5. At depth 0 with type str, a flat list is joined by rho_ref and rho_S^coerce and rejected by rho_S^valid. A depth-0 answer under depth 1 is wrapped by all three readers.
  6. On 10^4 synthetic panels, the coefficient identities hold to 1e-12, and [L, H] contains the true contrast for every completion of the unknown labels.
  7. Permuting labels leaves the coefficients and partitions unchanged.
  8. Majority categories: canonical renaming with a unique maximum leaves membership unchanged and is not tie-rule-only. A tied maximum whose lexical order flips is tie-rule-only. A different partition is a partition change.
  9. Every F = 1 row shares one Z under each reader.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gates pass, Codex pre-flight passes | executable as frozen | none | P1 once E-0102's main panel is graded |
| Pre-flight finds a definition error | repairable | none | D |
| Any gate, fixture, contract-equality, import or single-state failure | infeasible / implementation mismatch | none | D |
| All fields explicit match (no set or reference-undefined instance) | zero contrast by construction | none: C-0155 met; C-0156 and C-0163 failed on panel; C-0157 failed if eligible, else non-evaluable | P1 runs only C-0162 |
| Any other stratum present | contrasts not determined | none | P1 full, by stratum |

## Budget
- Max GPU-hours: 0
- Max wall-clock: about 15 CPU-minutes plus manifest writing for 64 instances, via `python -m rloop job` with jobs.jsonl.

## Pseudocode
```
write contract-B and contract-S fixtures + expected outputs; hash
ast-extract pure functions -> t08_pure.py; assert segment hashes
subprocess original fixtures mode in scratch; compare
scratch-cwd import of run_compute with write audit; build instances
whitelist-load 80 rows; assert no correct/detail
write manifest (original_solution access raises); check contract S; hash
compute reference shape under contract B (IndexError -> reference-undefined); strata table
gates a, b; KATs 3-9; calibration disagreement counts; write logs; STOP for pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163; reports on C-0154
- Question: On E-0102's 512 Qwen3-4B MathConstruct attempts, does taking type and depth from the public text instead of the reference (same code otherwise) change the finish, shortness and majority rewards? If so, is the change aligned with valid answers, against them, or sensitive only to the comparator's operation?
- Depends on: P0 (passed with Codex pre-flight) and E-0102's main panel being graded. If P0 found every field an explicit match, only the C-0162 and structural sections run.
- Scope: E-0102's panel only; no population or training-benefit claim. Y* is conditional on Claude's adjudication.

## Frozen endpoints
T_F, T_R, W_R, T_M. The primary contrast is rho_ref − rho_S^coerce; the secondary contrast against rho_S^valid is label-free only. τ = 0.005, with the classification negligible / positive / negative / unresolved as defined above. The identification width Σ_unknown |c| per endpoint is reported before any label is read.

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Fails when |
|---|---|---|
| C-0155 | ≤ 2 of 512 parse disagreements; T_R, W_R, T_M negligible | ≥ 3 disagreements, or any of these resolved non-negligible |
| C-0156 | one of T_F, T_R has L ≥ τ; both L > −τ | both H < τ (includes exact zero), or either resolved negative |
| C-0163 | one of T_F, T_R has H ≤ −τ; both H < τ | both L > −τ (includes exact zero), or either resolved positive |
| C-0157 | ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) show a partition change by merges only, with no refinement violation | identical partitions, any violation or share < 5%; non-evaluable if no eligible instance |
| C-0162 | given \|D_v\| ≥ 5, \|D_v \ D_c\|/\|D_v\| ≥ 0.80 | share < 0.80 |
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
C-0157: {partition_change_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2, separately_reported: [canonical_renaming, tie_rule_only]}
C-0162: {min_Dv: 5, share_Dv_minus_Dc_gte: 0.80}
strata: [explicit_match, explicit_conflict, set_typed_original, reference_undefined, unspecified]
```

## Design
- Manipulated variable: the reader (P0 artifacts, hashes asserted). Identical rows and texts. S is fixed over all 8 attempts, R = F·S, Z comes from the extracted zkey, and majority uses E-0102's lexical tie rule over each reader's parsed domain.
- Strongest simple baseline: the rho_ref rewards as E-0102 computes them, paired row by row.
- Known-answer test: gates (a) and (b) are re-run on all 512 rows, and any mismatch is infeasible. P0's fixtures and synthetic identities are re-run.
- Coefficients are frozen and hashed before any label is read: c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK); c^W_ij = (a^ref_ij − a^S_ij)/(IK).
- Y* review: rows with a nonzero primary coefficient, ordered by max_E |c| with tie-break (instance, seed), at most 160 rows. Unreviewed and unresolved rows enter [L, H]. Checker outputs are kept as separate evidence. A grader repair directed at T06 requires retained specification evidence audited by Codex.
- Attribution: every disagreement and every unit of coefficient mass is reported by stratum and by whether the public schemas of the original and the variation differ.
- Majority: canonical renaming, tie-rule-only and partition changes are counted separately. Only partition changes enter C-0157.

## Metrics
- Primary (label-free first): disagreement counts; D_v, D_c and their differences; the majority categories; coefficient mass and identification width per endpoint and stratum.
- Secondary: [L, H] and class per endpoint; recorded-label contrasts.
- Traces: finish reasons, cap share, thinking closure, parse-error kinds per reader.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| P0 not passed, replay mismatch or panel incomplete | infeasible | none | D |
| C-0155 all components pass | met on panel | note | tell T06 |
| C-0155 violated | failed on panel | note | T06 reports both readers |
| C-0156 positive-only met | positive contrast | note | T06 reports both readers |
| C-0163 negative-only met | negative contrast; strata reported | note | T06 switches to rho_S^coerce |
| T_F, T_R resolved with opposite signs | mixed | note | A |
| Any endpoint unresolved at 160 labels | imprecise | note | record |
| C-0157 met / violated / < 5% / no eligible instance | as stated | note / note / note / none | T06 majority arm reports both readers if met |
| C-0162 ≥ 0.80 / < 0.80 / \|D_v\| < 5 | comparator-sensitive / residual only / non-evaluable | note / note / none | none |
| Grader artefact demonstrated (opposite-sign intervals, audited evidence) | labels misaligned | note on C-0154 | T06 repairs the grader |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows

## Pseudocode
```
assert P0 passed + hashes; whitelist-load 512 rows
gates a/b on 512 -> mismatch STOP INFEASIBLE
per reader: parsed, canonical, failure_kind, F, R, Z, majority
label-free: D_v, D_c, majority categories, strata, coefficients, widths; hash
review top rows by max|c| (cap 160) -> Y* in {valid, invalid, unresolved}; [L,H]; decisions; results.md
```
~~~

~~~brief
**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape now fixes the last review's problems. It also found, by reading the benchmark code, a concrete way the shape can hurt: problems whose stored solution is a Python set. Nothing has been measured yet.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change if the shape comes only from the public problem text, and does any change favour or hurt valid answers?
**Result.** A zero-GPU preparation run replays the parser on 80 stored rows. It tests two separate sets of fixtures. One reproduces the benchmark's own depth function exactly: a set counts as depth 0 and an empty list raises an error. The other follows the problem text's stated format: a set written as a list has depth 1. The run then counts problems by category: match, conflict, set-typed solution, undefined reference depth or unspecified. On set-typed problems the benchmark parser rejects every multi-element answer, so a reward shift against valid answers is now more plausible.
**Why we think so.** Source-code reading only.
**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005.
**Disagreements.** None open. All three review objections were accepted.
**Next.** Admit the preparation run to the queue (about 15 CPU-minutes, 0 GPU-hours). Then run the comparison once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels).
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
We look for methods that keep or raise accuracy on mathematical computation and proofs while lowering cost. The project has three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-written test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines. Evaluation validity comes first, because grader and gold-answer defects carried much of the earlier apparent signal.
## What is established
- C-0042 (hindsight opportunity): the audited experiment E-0035 shows large hindsight headroom over fixed baselines on Project Euler, word problems and MathConstruct. This is an opportunity, not an implementable policy.
- C-0054 (shorter attempt tends to be correct): in the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% by chance.
- C-0058 (token-gated keep-the-shorter selection): met its efficiency criterion on MathConstruct in the audited E-0047. It falls back to a single attempt on Euler and word problems.
- C-0031: on corrected word-problem grading, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- C-0002: the stored Lean baseline proved 17 of 120 G1 statements and 0 of 116 G2 statements.
- Code observations (source reading, not experiments):
  - C-0154: E-0102's label-free rewards use the benchmark parser, which takes answer type and nesting depth from the original problem's solution. That depth function gives a Python set depth 0, so multi-element answers to set-valued problems are rejected.
  - C-0150: the gpt-oss MathConstruct runner feeds that parser's format errors back to the model.
## Current hypotheses
**Part A (thread T05; C-0100, restart policies on the accuracy–cost frontier).** The unaudited fresh run E-0100 recorded:
- one attempt: 50.7% accuracy with 10.5 thousand tokens;
- restart: 53.3% with 14.3 thousand;
- ASC-2: 54.1% with 27.1 thousand.

Failed-run costs were not charged. The method candidate is C-0146, a capped first attempt followed by a restart. An instrument check comes first. Reasoning only.

**Part B (thread T06; C-0101, label-free training of Qwen3-4B on MathConstruct).** The untrained screen E-0102 is running. Thread T08 checks whether E-0102's rewards depend on the reference answer shape. It compares the benchmark parser with readers built from the public problem text. The candidates, all reasoning only, are:
- no material effect (C-0155);
- a positive alignment contrast (C-0156);
- a negative alignment contrast (C-0163), now more plausible because of set-valued solutions;
- merged majority classes (C-0157);
- comparator sensitivity, validation versus coercion (C-0162).

A zero-GPU preparation run comes first. It has been revised after three design reviews.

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
- **Part B.** How many E-0102 problems have a set-valued or undefined reference shape, or a public format that conflicts with the reference? We don't know yet. T08's preparation run will tell us in about 15 CPU-minutes. The reader comparison follows once E-0102's main panel is graded.
- **Part A.** The instrument check on hard caps comes next.
- **Part P.** Continues on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0163
    key_solution: null
    why: "Set-valued reference solutions make the benchmark parser reject multi-element answers, so whether Part B's rewards are biased against valid answers is now the question to watch."
```

## Vote
All three review objections are fixed and checked against the source. The fixture contracts now reproduce `get_depth` exactly, the tie-rule category is strict, and the transition follows the reviewer's instruction. Both experiments cost 0 GPU-hours. A is invalid until P0 is admitted, so I vote to stay in P while the preparation run goes through queue admission. Once it runs, the engine pauses this thread's idea work, and A follows when results exist. I set escalate because this thread has been rejected at the gate several times with no measurement.

```vote
next: P
focus: [C-0155, C-0156, C-0157, C-0162, C-0163]
reason: "Stay in Propose until the zero-GPU preparation run (an exact replay of E-0102's parser on 80 stored rows plus a public-schema field table) is admitted to the queue; analyse once results exist."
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
escalate_reason: "Thread T08 has had its 15-minute CPU-only preparation run rejected at the gate several times without any measurement; this revision accepts all three latest objections. For thread T06: when an original MathConstruct solution is stored as a Python set, the benchmark parser expects depth 0 and rejects multi-element answers, which may bias E-0102's labels and rewards on those problems."
```
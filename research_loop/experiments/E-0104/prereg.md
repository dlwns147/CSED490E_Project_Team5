# Preregistration — P0: preparation and dry run for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure, fixtures, label-free tables; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163 (preparation; no correctness label is read)
- Question: Can E-0102's parser and reward functions be replayed import-safely and exactly on its 80 stored calibration rows? Do the two public-schema readers pass fixture contracts frozen in advance? For how many of the 64 panel instances do the public type and depth fields match the reference shape, conflict with it, leave it unspecified, or face an undefined reference depth, and what primitive type does each integer-set or depth-0 reference carry?
- Depends on: E-0102 (running; reads only its 80 graded calibration rows with `correct` and `detail` dropped, its instance manifest and the rendered public prompts)

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| Replay executable as frozen | Gate (a): rho_ref reproduces stored parsed, canonical, failure_kind and F on 80/80. Gate (b): S, R, Z and majority from replayed fields equal those from stored fields, 80/80. Isolated functions reproduce the original fixtures-mode output. Both fixture contracts and the validator fixtures pass. | Any mismatch: infeasible, stage D |
| Primary contrast identically zero | Every type and depth field of all 64 instances is an explicit match, with no integer-set, depth-0 str/None or reference-undefined instance | Otherwise P1 computes contrasts with stratum contributions |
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
primitive_type_mapping: "frozen table from the quoted formatting phrase to int | float | str | None; unstated or ambiguous maps to None and is flagged unspecified; written with a verbatim quote per instance and hashed with the fixtures before any disagreement is inspected"
validator_rules: "same extraction, normalization and typed parse_answer as the coercing reader; unspecified depth keeps the parsed object; exact depth match accepted; parsed depth equal to required depth minus one accepted by the benchmark's initial one-level wrapping rule only; every other mismatch rejected with no joining, unwrapping or recursive repair; parsing or depth exceptions count as parse failures"
contract_equality: "required only on lists/tuples of scalars or uniformly nested lists and their list serializations"
single_finished_state_violation: implementation_mismatch_repair_before_P1
secondary_metric: instance_counts_by_stratum_match_conflict_int_set_depth0_str_or_none_reference_undefined_unspecified
all_fields_match_consequence: "exact zero contrasts; C-0155 empirical prediction met; C-0156 and C-0163 failed on panel; C-0157 failed if eligible instances exist, else non-evaluable; statuses stay hypothesized"
```

## Design
- Manipulated variable: none (preparation).
- Import safety: `poc/t08_pure.py` is produced by `ast` extraction of `midrank`, `shortness`, `decomp`, `zkey` and `majority` from `poc/e0102_analysis.py`, plus the parse branch and the failure_kind/F expressions from `poc/e0102_grade.py`. Neither module is imported. The SHA-256 of each extracted segment is asserted. The original `python poc/e0102_analysis.py <scratch> fixtures` runs as a subprocess in an empty scratch directory and its output must equal the isolated output. `run_compute` is imported in a scratch working directory with a file-write audit, and any created file fails the gate.
- Label isolation: a whitelist loader reads id, seed, finish_reason, think_closed, answer_text, parsed, canonical, failure_kind, F and L, and asserts that `correct` and `detail` are absent. `check()` is never called.
- Readers, with identical extraction, normalization and typed parse:
  - rho_ref = `o.parse`, unchanged (contract B).
  - rho_S^coerce = `parse_answer` + `match_list_depth` with the manifest type and the contract-S depth (None where unspecified).
  - rho_S^valid = the frozen validator above.
- Manifest: written from `str(obj)` and `get_formatting()` only, with a verbatim quote per field and the frozen primitive-type mapping. Any access to `config.original_solution` from manifest or public-reader code raises. The manifest, mapping, validator rules and fixtures are hashed before any panel disagreement is inspected. Only afterwards is the reference shape computed under contract B (IndexError → reference-undefined), and the field-status table built. Its strata are explicit match, explicit conflict, integer-set original (type int, depth 0: parsed multi-element lists rejected), depth-0 reference with type str or None (lists concatenated), reference-undefined and unspecified, separately for type and depth, with the reference primitive type retained.
- Strongest simple baseline: E-0102's stored graded fields.
- Seeds: deterministic; synthetic panels use seed 20261207.
- Known-answer tests (expected outputs written to fixtures.json before running):
  1. Gates (a) and (b), including the instance whose answers contain a literal ellipsis command (8 stored parse failures).
  2. Contract B fixtures equal `get_depth` exactly; contract S fixtures equal the manifest rule; the contracts agree on every shared representation. The benchmark's one-level wrapping rule is read from the source and checked against the validator's wrapping fixtures.
  3. Integer-set synthetic original: rho_ref raises on `\boxed{\{1,2,3\}}` and rho_S^coerce at depth 1 parses it. A depth-0 reference with type str concatenates the same list instead.
  4. With a manifest equal to the reference shape (non-set, defined), rho_S^coerce equals rho_ref on every input.
  5. Validator fixtures: exact depth accepted; depth one below accepted by wrapping; depth two below, a deeper object, and a mixed-depth object rejected; unspecified depth keeps the object; an exception is a parse failure.
  6. On 10^4 synthetic panels, the coefficient identities (including the within-state coefficient a^q_ij) hold to 1e-12, and [L, H] contains the true contrast for every completion of the unknown labels.
  7. Permuting labels leaves the coefficients and partitions unchanged.
  8. Majority categories: canonical renaming with a unique maximum leaves membership unchanged and is not tie-rule-only. A tied maximum whose lexical order flips is tie-rule-only. A different partition is a partition change.
  9. Every F = 1 row shares one Z under each reader.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Gates pass, Codex pre-flight passes | executable as frozen | none | P1 once E-0102's main panel is graded |
| Pre-flight finds a definition error | repairable | none | D |
| Any gate, fixture, contract-equality, import or single-state failure | infeasible / implementation mismatch | none | D |
| All fields explicit match (no integer-set, depth-0 str/None or reference-undefined instance) | zero contrast by construction | none: C-0155 met; C-0156 and C-0163 failed on panel; C-0157 failed if eligible, else non-evaluable | P1 runs only C-0162 |
| Any other stratum present | contrasts not determined | none | P1 full, by stratum |

## Budget
- Max GPU-hours: 0
- Max wall-clock: about 15 CPU-minutes plus manifest writing for 64 instances, via `python -m rloop job` with jobs.jsonl.

## Pseudocode
```
write contract-B and contract-S fixtures, primitive-type mapping, validator rules + expected outputs; hash
ast-extract pure functions -> t08_pure.py; assert segment hashes
subprocess original fixtures mode in scratch; compare
scratch-cwd import of run_compute with write audit; build instances
whitelist-load 80 rows; assert no correct/detail
write manifest (original_solution access raises); check contract S; hash everything
compute reference shape + primitive type under contract B (IndexError -> reference-undefined); strata table
gates a, b; KATs 3-9; calibration disagreement counts; write logs; STOP for pre-flight
```

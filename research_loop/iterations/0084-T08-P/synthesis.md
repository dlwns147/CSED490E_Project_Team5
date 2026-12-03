Final Stage P answer for thread T08, revised after the gate review.

## Summary

This is the final Stage P answer for thread T08. T08 asks whether the "label-free" rewards in E-0102 depend on the reference solution's answer shape. E-0102 is the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts. The reviewer raised four issues (two major, two minor). I accept all four, because each names a real gap I can check against the draft.

- The validating reader is now fully specified.
- The decision table no longer switches the training thread T06 to a public reader.
- The set-depth mechanism is stated only for the verified case.
- The within-state coefficient is defined.

No numbers were produced. Everything here is source reading and derivation, so I am moderately confident the design runs as written. I could not re-read the benchmark's `parsing.py` in this session because of a path restriction, so the wrapping rule below is taken from the reviewer's description and the earlier draft's citation. P0 verifies it against the source before anything is frozen. [INFER]

## Responses to the gate review

**Issue 1 (major): the validating reader is underspecified.** I accept the counter-proposal. Both public readers now share one frozen pipeline: the same boxed extraction, the same `normalize_string`, and the same typed `parse_answer`. They differ only in the depth step.
- ρ_S^coerce uses `match_list_depth` with the contract-S depth.
- ρ_S^valid replaces it with a frozen validator:
  - If depth is unspecified, keep the parsed object.
  - If depth is specified and the parsed depth equals it, accept.
  - If the parsed depth equals the required depth minus one, accept by the benchmark's initial one-level wrapping rule, and only that rule.
  - Reject every other mismatch. There is no joining, unwrapping or recursive repair.
  - A parsing or depth-evaluation exception counts as a parse failure.
- The public text-to-primitive-type mapping is restored in the preregistration: a frozen table from the quoted formatting phrase to one of `int`, `float`, `str` or `None`, with unstated or ambiguous cases mapped to `None` and flagged unspecified. It is written with a verbatim quote per instance, hashed, and frozen together with all fixtures before any disagreement is inspected.
- D_v and D_c are defined as the rows whose parse-status Boolean differs from the reference reader's, under the validating and coercing public readers respectively.

**Issue 2 (major): "T06 switches to ρ_S^coerce" is not supported.** I accept. A covariance contrast on a fixed 512-attempt panel does not show that either reader is correct. It also does not show that training on a reward from either reader improves utility. The reviewer's local derivative shows why: for a reward X under exponential reweighting, dU/dη = 100·Cov(Y\*, X) − 0.5·Cov(L_ktok, X), so an accuracy covariance alone omits the token-cost term. [INFER] This is an idealized surrogate, not an observed RL outcome. The decision rows now say: T06 receives both reward definitions, the identification bounds and any audited specification evidence, and a public-reader variant becomes a candidate for T06's matched training comparison. A parser repair needs a separately documented, demonstrated specification defect with regression fixtures, and the covariance sign is not a justification.

**Issue 3 (minor): the set mechanism is overgeneralized.** I accept. The verified case is narrow. A nonempty Python set of integers supplies primitive type `int` and depth 0 under `get_depth`, so a parsed multi-element flat list is rejected. At depth 0 with primitive type `str` or `None`, a flat list is concatenated instead. I qualified the statement everywhere: brief, research overview, ledger notes and the escalation text. P0 now keeps the primitive type next to the set flag and reports four separate outcomes: rejection (integer set), concatenation (`str` or `None`), reference-undefined, and no set.

**Issue 4 (minor): the within-state coefficient is undefined.** I accept. For reader q, let a^q_ij = R^q_ij − mean of R^q over the attempts of instance i that share the state Z^q_ij. The synthetic coefficient-identity check stays.

```response
- issue: "The validating public-schema reader is not specified completely enough to reproduce C-0162 (the claim that validation versus coercion explains parse disagreements); the primitive-type mapping and the acceptance rules are missing."
  decision: accept
  reason: "Both public readers now share identical extraction, normalization and typed parsing and differ only in the depth step; the validator keeps unspecified-depth objects, accepts exact depth matches and the benchmark's one-level wrapping rule, rejects everything else without repair, and counts exceptions as parse failures; the public-text-to-primitive-type mapping is restored and frozen with fixtures before disagreements are inspected, and D_v and D_c are defined as parse-status disagreement sets."
- issue: "The decision table switches the Part B training thread T06 to the public reader on a negative covariance contrast, which establishes neither reader correctness nor a training or utility benefit."
  decision: accept
  reason: "A fixed-panel accuracy covariance omits the token-cost term of the local utility derivative and is not an RL outcome; the rows now deliver both reward definitions, bounds and audited specification evidence to T06 as a candidate for its matched comparison, and any parser repair requires a separately documented specification defect with regression fixtures."
- issue: "The set-depth mechanism is overgeneralized to all set-valued reference solutions, although depth-zero parsing concatenates multi-element answers when the primitive type is str or None."
  decision: accept
  reason: "The rejection statement is restricted to nonempty integer-set references and multi-element flat parsed lists everywhere it appears, and P0 reports primitive type next to the set flag so rejection, concatenation and reference-undefined cases are separated."
- issue: "The within-state covariance coefficient a^q_ij is used without a definition."
  decision: accept
  reason: "a^q_ij is the reward R^q_ij minus the mean reward among attempts of the same instance and reader-defined state, and the synthetic coefficient-identity check is kept."
```

## Analysis

### Code facts (source reading)
- **Where the shape comes from.** `Problem.parse` takes the primitive type from `get_primitive_type()` and the depth from `get_depth(cls.config.original_solution)`, then calls `parse_answer` and `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337]
- **Sets are handled inconsistently.** `get_primitive_type` recurses into sets, but `get_depth` returns 0 for a set and raises `IndexError` for an empty list. [OBS:problem.py:365-374] [OBS:utils.py:45-55]
- **Coercion at depth 0.** A multi-element flat list is joined into one string when the type is `str` or `None`, and otherwise raises `ValueError`. [OBS:parsing.py:23-31]
- **Set notation in answers.** `normalize_string` maps `\{ \}` and `[ ]` to parentheses, so a set written in an answer is parsed as a list. [OBS:parsing.py:42-48]
- **Variations.** E-0102 grades re-parameterised variations, but `original_solution` stays the original problem's solution. [OBS:poc/run_compute.py:186-201]
- **Majority rule.** Classes are counted over parsed canonical strings, and ties go to the lexically first string. [OBS:poc/e0102_analysis.py:99-104]
- **Import side effects.** `e0102_analysis.py` and `e0102_grade.py` run code when imported, so pure functions are extracted by AST with hash checks. [OBS:poc/e0102_analysis.py:15,249] [OBS:poc/e0102_grade.py:16-17,79-84]
- **Grading status.** Only E-0102's 80 calibration rows are graded so far. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]

### Mathematical model
There are I = 64 instances and K = 8 attempts. Y\*_ij is the adjudicated validity of attempt j on instance i against the public specification. For reader q and reward X ∈ {F, R, M}, the total covariance is T_X^q = (1/I)Σ_i(1/K)Σ_j Y\*_ij(X^q_ij − X̄^q_i).
- F is the finish-only reward.
- R = F·S is the shortness reward.
- M is majority membership.
- W_R^q is the within-state covariance of R: the same sum with X replaced by a^q_ij = R^q_ij − mean of R^q over attempts of instance i in the same reader-defined state Z^q_ij.

Every contrast between readers is ΔE = Σ c^E_ij Y\*_ij with coefficients c that need no labels, so they are frozen and hashed before any label is read. With unknown labels the contrast lies in [L, H], and the identification width is H − L = Σ_unknown |c|. With τ = 0.005, an endpoint is negligible if L > −τ and H < τ, positive if L ≥ τ, negative if H ≤ −τ, and unresolved otherwise. A single row whose F flips moves T_F, T_R or W_R by at most (7/8)/512 ≈ 0.0017, an upper sensitivity bound and not a resolution. [INFER]

Narrowed prediction: on an instance whose original solution is a nonempty set of integers, ρ_ref rejects every parsed multi-element flat list and so gives F = 0 to those answers, while on a `str`- or `None`-typed depth-0 reference it concatenates them instead. [INFER]

### Competing hypotheses
| Claim | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0155 (no material reader effect) | The public text fixes the same type and depth almost everywhere. | ≤ 2 parse disagreements; T_R, W_R and T_M all negligible | Moderate. Integer-set originals would produce systematic disagreements. [SPEC] |
| C-0156 (reference shape raises alignment) | The reference shape rejects malformed answers, which are mostly invalid. | One of T_F, T_R has L ≥ τ, and both have L > −τ | Low-moderate [SPEC] |
| C-0163 (reference shape lowers alignment) | Explicit conflicts, such as integer-set originals or parameter changes, reject valid answers. | One of T_F, T_R has H ≤ −τ, and both have H < τ | Low-moderate [INFER] |
| C-0157 (majority merge) | Depth-0 joining and type coercion merge distinct answers into one class. | ≥ 5% of eligible instances show a partition change by merges only | Low-moderate [SPEC] |
| C-0162 (boring: comparator sensitivity) | Validation versus coercion at a fixed public schema. | \|D_v \ D_c\| / \|D_v\| ≥ 0.80, given \|D_v\| ≥ 5 | Moderate [SPEC] |

### Discrimination table
| Hypothesis | (a) P0 field-status table (label-free) | (b) P1 disagreement counts | (c) P1 [L, H] (≤ 160 labels) | (d) D_v vs D_c |
|---|---|---|---|---|
| C-0155 | all match ⇒ met by construction | ≤ 2 | all negligible | — |
| C-0156 | all match ⇒ failed | ≥ 3 | positive only | — |
| C-0163 | all match ⇒ failed; integer-set conflicts make it plausible | ≥ 3 | negative only | — |
| C-0157 | all match ⇒ failed if eligible instances exist | — | structural partition | — |
| C-0162 | — | — | — | share ≥ 0.80 |

Measurement (a) has the highest information per unit cost: about 15 CPU-minutes and 0 GPU-hours.

### Power (rule 11)
The endpoints are exact values on a fixed panel with deterministic bounds, so a sampling MDE does not apply. The identification width is reported before any label is read. No population claim follows (rule 16), and the readers do not change generation. [INFER]

### Sceptic's check
- **Graveyard.** Nothing in it concerns answer readers. C-0149 (a gpt-oss-120b reader contrast) stays parked and its revive condition is not met.
- **Manifest bias.** Manifest code raises if it touches `original_solution`. The reference shape is computed only after the manifest hash is recorded.
- **Adjudication.** Y\* is Claude's adjudication, not independent ground truth.
- **Utility.** The reader contrast covers accuracy-side covariance only. The token term is reported separately, and no utility benefit of any reader is claimed.
- **Literature.** The verified papers motivate the audit and supply no panel-specific evidence:
  - TTRL uses majority-vote rewards. [FACT:arXiv:2504.16084]
  - MathConstruct is the benchmark. [FACT:arXiv:2502.10197]
  - A study of rule- and model-based verifiers documents verifier format errors. [FACT:arXiv:2505.22203]

## Open questions
- **Reference shapes.** How many of the 64 instances have an integer-set, `str`/`None` depth-0, empty or otherwise undefined reference shape? We don't know yet. P0's table answers this in about 15 CPU-minutes.
- **Main-panel grading.** When will E-0102's main panel be graded? That is up to T06's queue, and P1 waits for it.
- **Training benefit.** Does any reader change what RL learns, or the utility after training? A fixed-panel contrast cannot say. It would need T06's matched training comparison.

## Ranked shortlist
1. **P0, preparation and dry run.** 0 GPU-hours and about 15 CPU-minutes. It checks replay safety and exactness, freezes both fixture contracts, the primitive-type mapping and the validator, and builds the field-status table with primitive type.
2. **P1, reader comparison.** 0 GPU-hours, ≤ 1 CPU-hour and ≤ 160 adjudicated answers. It depends on P0 passing and on E-0102's main panel being graded.
3. **Tell T06** that a nonempty integer-set original makes the benchmark parser reject parsed multi-element flat answers, and that both reward definitions will be delivered as candidates for its matched comparison.
4. **Deferred:** C-0158 (several valid constructions per instance) and C-0159 (degenerate plurality).

## Parking lot
If a public-schema reader is later justified by a documented specification defect, adopting it in Part B's reward arms is T06's decision.

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0155","notes":"Iteration 84 (thread T08), final after gate review: both public readers share identical extraction, normalization and typed parsing and differ only in the depth step; fixtures, the public-text-to-primitive-type mapping and the validating reader's rules are frozen before disagreements are inspected; set-typed originals with integer elements make the benchmark parser reject parsed multi-element flat answers, which lowers the prior of this claim. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 84 (thread T08): canonical renaming, tie-rule-only differences (equal parsed domains and partitions, tied maxima, different majority-membership vectors from lexical tie resolution) and partition changes are reported separately; only partition changes count toward the 5% merge prediction. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0162","notes":"Iteration 84 (thread T08): the validating reader is now fully specified (unspecified depth keeps the parsed object, exact depth match or the benchmark's one-level wrapping is accepted, every other mismatch is rejected without repair, exceptions count as parse failures), and the comparator sets D_v and D_c are the rows whose parse-status Boolean differs from the reference reader's. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0163","notes":"Iteration 84 (thread T08): the mechanism is restricted to a nonempty integer-set original solution, whose primitive type is int and whose depth is 0 under get_depth, so a parsed multi-element flat list is rejected; at depth 0 with primitive type str or None the list is concatenated instead. A negative covariance contrast on the panel would not by itself validate any reader or show a training benefit. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 84 (thread T08): fourth gate review accepted in full: a fully specified validating reader and frozen primitive-type mapping, no automatic switch of the Part B training thread (both reward definitions, bounds and audited specification evidence go to it as a candidate for its matched comparison), the set mechanism restricted to nonempty integer-set originals, and a defined within-state coefficient. No status change."}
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
  W --> V["rho_S valid: exact depth or one-level wrap, else reject (changed)"]
  P --> R["F, R=F*S, Z, majority"]
  C --> R
  V --> R
  R --> T["field-status strata: match / conflict / int-set / str-or-None depth 0 / ref-undefined / unspecified"]
  R --> K["frozen coefficients T_F, T_R, W_R, T_M"]
  K --> Y["Y* review by max abs c, bounds L,H"]
```

~~~prereg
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
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: discriminative (pilot tier; exact panel-level evaluation-validity check; Part B; standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157, C-0162, C-0163; reports on C-0154
- Question: On E-0102's 512 Qwen3-4B MathConstruct attempts, does taking type and depth from the public text instead of the reference (same code otherwise) change the finish, shortness and majority rewards? If so, is the change aligned with valid answers, against them, or sensitive only to the comparator's operation? The question concerns this panel's reward–validity covariance only; it does not ask which reader is correct or which trains better.
- Depends on: P0 (passed with Codex pre-flight) and E-0102's main panel being graded. If P0 found every field an explicit match, only the C-0162 and structural sections run.
- Scope: E-0102's panel only; no population or training-benefit claim. Y* is conditional on Claude's adjudication.

## Frozen endpoints
T_F, T_R, W_R, T_M. The primary contrast is rho_ref − rho_S^coerce; the secondary contrast against rho_S^valid is label-free only. τ = 0.005, with the classification negligible / positive / negative / unresolved as defined in the model above. The identification width Σ_unknown |c| per endpoint is reported before any label is read. The token term of utility is reported alongside: Cov(L_ktok, X) per reader, with no utility claim.

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Fails when |
|---|---|---|
| C-0155 | ≤ 2 of 512 parse disagreements; T_R, W_R, T_M negligible | ≥ 3 disagreements, or any of these resolved non-negligible |
| C-0156 | one of T_F, T_R has L ≥ τ; both L > −τ | both H < τ (includes exact zero), or either resolved negative |
| C-0163 | one of T_F, T_R has H ≤ −τ; both H < τ | both L > −τ (includes exact zero), or either resolved positive |
| C-0157 | ≥ 5% of eligible instances (≥ 2 commonly parsed attempts) show a partition change by merges only, with no refinement violation | identical partitions, any violation or share < 5%; non-evaluable if no eligible instance |
| C-0162 | given \|D_v\| ≥ 5, \|D_v \ D_c\|/\|D_v\| ≥ 0.80, with D_v and D_c the rows whose parse-status Boolean under the validating or coercing public reader differs from rho_ref's | share < 0.80 |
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
within_state_coefficient: "a_ij = R_ij minus mean of R over attempts of the same instance and reader-defined state Z_ij"
tau: 0.005
classification: {negligible: "L > -tau and H < tau", positive: "L >= tau", negative: "H <= -tau", else: unresolved}
adjudication_outcomes: [valid, invalid, unresolved]
unresolved_handling: kept_unknown_in_L_H
C-0155: {parse_disagreement_rows_lte: 2, T_R: negligible, W_R: negligible, T_M: negligible}
C-0156: {positive_only: "any L>=tau among T_F,T_R and both L>-tau"}
C-0163: {negative_only: "any H<=-tau among T_F,T_R and both H<tau", mechanisms: attribution_only}
C-0157: {partition_change_share_gte: 0.05, refinement_violations: 0, eligible_min_common_parsed: 2, separately_reported: [canonical_renaming, tie_rule_only]}
C-0162: {min_Dv: 5, share_Dv_minus_Dc_gte: 0.80, set_definition: "parse-status Boolean differs from reference reader"}
strata: [explicit_match, explicit_conflict, int_set_original, depth0_str_or_none, reference_undefined, unspecified]
```

## Design
- Manipulated variable: the reader (P0 artifacts, hashes asserted). Identical rows and texts. S is fixed over all 8 attempts, R = F·S, Z comes from the extracted zkey, and majority uses E-0102's lexical tie rule over each reader's parsed domain.
- Strongest simple baseline: the rho_ref rewards as E-0102 computes them, paired row by row.
- Known-answer test: gates (a) and (b) are re-run on all 512 rows, and any mismatch is infeasible. P0's fixtures, validator fixtures and synthetic identities are re-run.
- Coefficients are frozen and hashed before any label is read: c^{T_X}_ij = [(X^ref_ij − X̄^ref_i) − (X^S_ij − X̄^S_i)]/(IK); c^W_ij = (a^ref_ij − a^S_ij)/(IK).
- Y* review: rows with a nonzero primary coefficient, ordered by max_E |c| with tie-break (instance, seed), at most 160 rows. Unreviewed and unresolved rows enter [L, H]. Checker outputs are kept as separate evidence.
- Attribution: every disagreement and every unit of coefficient mass is reported by stratum (including primitive type) and by whether the public schemas of the original and the variation differ.
- Majority: canonical renaming, tie-rule-only and partition changes are counted separately. Only partition changes enter C-0157.

## Metrics
- Primary (label-free first): disagreement counts; D_v, D_c and their differences; the majority categories; coefficient mass and identification width per endpoint and stratum.
- Secondary: [L, H] and class per endpoint; recorded-label contrasts; the token covariance term.
- Traces: finish reasons, cap share, thinking closure, parse-error kinds per reader.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| P0 not passed, replay mismatch or panel incomplete | infeasible | none | D |
| C-0155 all components pass | met on panel | note | report to T06 |
| C-0155 violated | failed on panel | note | T06 receives both reward definitions, bounds and the stratum table |
| C-0156 positive-only met | positive contrast on this panel | note | T06 receives both reward definitions, bounds and the stratum table |
| C-0163 negative-only met | negative contrast on this panel; strata reported | note | T06 receives both reward definitions, bounds and audited specification evidence; a public-reader variant is a candidate for its matched training comparison |
| T_F, T_R resolved with opposite signs | mixed | note | A |
| Any endpoint unresolved at 160 labels | imprecise | note | record |
| C-0157 met / violated / < 5% / no eligible instance | as stated | note / note / note / none | T06's majority arm reports both readers if met |
| C-0162 ≥ 0.80 / < 0.80 / \|D_v\| < 5 | comparator-sensitive / residual only / non-evaluable | note / note / none | none |
| A specification defect is demonstrated by audited, retained specification evidence | the benchmark parser rejects specified-valid answers | note on C-0154 | T06 may repair the grader, citing the defect and regression fixtures and not the covariance sign |

## Budget
- Max GPU-hours: 0
- Max wall-clock: ≤ 1 CPU-hour plus ≤ 160 review rows

## Pseudocode
```
assert P0 passed + hashes; whitelist-load 512 rows
gates a/b on 512 -> mismatch STOP INFEASIBLE
per reader: parsed, canonical, failure_kind, F, R, Z, a, majority
label-free: D_v, D_c (parse-status disagreement), majority categories, strata, coefficients, widths; hash
review top rows by max|c| (cap 160) -> Y* in {valid, invalid, unresolved}; [L,H]; decisions; results.md
```
~~~

~~~brief
**What changed.** The plan to check whether Part B's label-free rewards secretly depend on the reference answer's shape was tightened again after review. The check no longer implies that the training thread should switch readers. Nothing has been measured yet.
**Question.** E-0102 is the running Part B screen: fresh Qwen3-4B attempts on MathConstruct, 64 problems × 8 attempts. Its finish, shortness and majority-vote rewards use a parser that reads the answer type and nesting depth from the original problem's solution. Do those rewards change if the shape comes only from the public problem text, and does any change favour or hurt valid answers?
**Result.** A zero-GPU preparation run replays the parser on 80 stored rows. It freezes the fixtures, the mapping from problem text to answer type, and the exact rules of a strict "validating" reader before any disagreement is inspected. It then counts problems by category. One concrete risk is known: when the stored solution is a set of integers, the benchmark parser expects depth 0 and rejects multi-element list answers. When the type is text or untyped, it joins them instead. A second run compares the readers once the main panel is graded.
**Why we think so.** Source-code reading and reasoning only.
**What would prove it wrong.** For "no effect": three or more answers change parse status, or a reward–validity shift of at least 0.005.
**Disagreements.** None open. All four review objections were accepted. The comparison alone cannot show which reader is right or whether training with it helps. The training thread receives both reward definitions to test in its own matched comparison.
**Next.** Admit the preparation run (about 15 CPU-minutes, 0 GPU-hours). Then run the comparison once E-0102's main panel is graded (about 1 CPU-hour plus up to 160 manual labels).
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
  - C-0154: E-0102's label-free rewards use the benchmark parser, which takes answer type and nesting depth from the original problem's solution. For a nonempty set of integers that depth function gives depth 0, so parsed multi-element flat answers are rejected. With a text or untyped reference at depth 0 they are joined instead.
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
- a negative alignment contrast (C-0163), more plausible because of integer-set solutions;
- merged majority classes (C-0157);
- comparator sensitivity, validation versus coercion (C-0162).

A zero-GPU preparation run comes first. It has been revised after four design reviews. Even a clear contrast on E-0102's fixed panel would not show which reader is correct or that training with it helps. T06 would receive both reward definitions to test in its own matched comparison.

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
- **Part B.** How many E-0102 problems have an integer-set, text/untyped depth-0, undefined or conflicting reference shape? We don't know yet. T08's preparation run will tell us in about 15 CPU-minutes. The reader comparison follows once E-0102's main panel is graded. Whether any reader trains better is for T06's matched comparison.
- **Part A.** The instrument check on hard caps comes next.
- **Part P.** Continues on fresh generation.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0163
    key_solution: null
    why: "Integer-set reference solutions make the benchmark parser reject multi-element answers, so whether Part B's rewards are biased against valid answers is the question to watch."
```

## Vote

All four review objections are fixed. The validating reader and the primitive-type mapping are frozen before any disagreement is seen. The automatic switch of T06 is replaced by delivery of both reward definitions, bounds and audited evidence. The set mechanism is qualified, and the within-state coefficient is defined. Both experiments cost 0 GPU-hours. A is invalid until P0 is admitted and has results, so I vote to stay in P.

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
escalate_reason: "Thread T08's 15-minute CPU-only preparation run has been rejected at the gate several times without any measurement; this revision accepts all four latest objections. For thread T06: when an original MathConstruct solution is stored as a nonempty set of integers, the benchmark parser expects depth 0 and rejects parsed multi-element list answers (with a text or untyped reference it joins them instead), which may bias E-0102's labels and rewards on those problems."
```
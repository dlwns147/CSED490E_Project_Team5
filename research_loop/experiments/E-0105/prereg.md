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

# Preregistration — Grader-artifact audit of the 25 proved-true geometry "errors"

**In plain words:** E-0187 found 25 of the 27 lattice-missed wrong geometry translations are true theorems. Before any veto is credited, we check whether some are only restatements of the reference (split conjunctions, symmetric predicates) that the structural grader marked wrong. A solver compares each case with its reference in each direction. Five or more certified equivalents means those labels need regrading. Fewer than five, even if every unresolved case were equivalent, means the errors are real.

- Type: discriminative
- Target claims: C-0349
- Code change: new
- Depends on: none
- Actions: win → regrade the E-0187 wrong labels and C-0329's counts before crediting any method, and tell the T18/T20 threads; kill → the 25 stand as genuine errors, keep the labels, run the guard veto on them.
- Retry because: none (the earlier draft of this audit was never queued)
- Rival mechanism: All cases are genuine drifts, so a certified witness separates candidate from reference on the shared domain (at most 4 equivalent). The artifact account predicts at least 5 equivalent on the same cases.
- Threshold basis: n = 25 fixed cases, so the comparison is a count. A rate of 0.2 has SE ≈ 0.08 and MDE ≈ 2.80·0.08 ≈ 0.22, about 5 to 6 cases. Regrading labels is only worth the work at 5 or more, because a smaller share would not change any rate in the thread.
- Size: 25 selected cases, 17 theorem clusters, no population claim. Solver noise is the unresolved count (E-0187 left 2 of 27 undecided). Units per arm: 25
- Inputs: `E-0187/results/per_candidate.jsonl`, `E-0187/results/units.jsonl`, `E-0187/code/prove_real.py`, `E-0187/code/geo_fragment.py`, `E-0178/inputs/manifest.json`, `E-0178/inputs/audit.json`
- Start from: `E-0187/code/prove_real.py` (reuse encode, two routes, certify_model); add three directional queries.
- One-item command: none (new code; the smoke step runs G01-2e4a5b561e and the 2 fixtures)
- Expected fields: `unit_id`, `theorem_id`, `mapping` (identity or unresolved_mapping), `q1_ref_not_cand`, `q2_cand_not_ref`, `q3_conclusion_xor`, `status` (equivalent | separated | unresolved)
- Question (one sentence): How many of the 25 proved-true wrong translations are certified equivalent to their reference?

```predictions
- claim: C-0349
  role: win
  metric: n_equivalent_of_25
  group: audit
  direction: above
  threshold: 4.5
  why: "At least 5 certified equivalents means grading artifacts are a material share of the blind spot."
  p: 0.1
- claim: C-0349
  role: win
  metric: n_fixture_pass_of_2
  group: audit
  direction: above
  threshold: 1.5
  why: "Both planted fixtures (split-conjunction restatement equivalent; swapped point role separated) must come out right, or the pipeline is not valid."
  p: 0.85
- claim: C-0349
  role: kill
  metric: n_equivalent_plus_unresolved
  group: audit
  direction: below
  threshold: 4.5
  why: "Even counting every unresolved case as equivalent, fewer than 5 means the grader-artifact account cannot reach the bar."
  p: 0.55
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0349 artifacts | ≥5 certified equivalent | equivalent + unresolved ≤4; others have certified witnesses |

## Design
- Manipulated variable: comparison method (directional witness queries).
- Controlled: same 25 cases, same prover routes, 120 s per route per query, one retry at 240 s on unknown only.
- Strongest simple baseline: the E-0187 structural-grader label.
- Mapping: identity on declared names; a case whose declared names differ from the manifest `names` is `unresolved_mapping`, and E-0178 `audit.json` is read only as a cross-check.
- Known-answer test: planted split-conjunction restatement must be equivalent; planted swapped-point-role candidate must be separated.

## Metrics
- Primary: `n_equivalent_of_25`, `n_equivalent_plus_unresolved`. Secondary: counts of separated by q1 only, q2 only, both, q3 only; unresolved.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| equivalent ≥5, fixtures pass | Artifacts material | C-0349 stays hypothesized, regrade requested | A |
| equivalent + unresolved ≤4 | Genuine errors | C-0349 killed | A, then guard veto |
| otherwise or fixture fails | Imprecise or infeasible | unchanged | D |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1.5 CPU-hours

## Pseudocode
```
for u in frozen_25: m = identity_map(u)
  q1 = sat(A_ref & ~A_cand); q2 = sat(A_cand & ~A_ref)
  q3 = sat(A_ref & A_cand & (Q_ref xor Q_cand))
  equivalent iff q1,q2,q3 all unsat on both routes; separated iff any q has a certified model
```

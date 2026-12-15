# Preregistration — Source-guard veto screen with replay preflight, geometry

**In plain words:** Lattice search misses 27 wrong geometry translations, and 25 are true theorems, so no truth check catches them. We test a veto that uses only guards stated in the English source, for example "triangle ABC" meaning A, B, C are not collinear. It fires when the translation's premises are satisfiable but provably exclude every figure meeting the guard. It is scored on what it adds beyond the ordinary vacuity screens and on the 40 stored references it must spare. A pass tells us whether a matched-token replay is feasible. It does not credit a frontier win.

- Type: discriminative
- Target claims: C-0348
- Code change: new
- Depends on: none
- Actions: win → read the preflight counts and the computed replay MDE, then preregister a paired matched-token replay (fresh generation, scaled theorem set) against first survivor plus vacuity screens; kill → drop the guard veto and record that source-guard satisfiability does not explain the geometry blind spot.
- Retry because: none (the earlier draft was never queued)
- Rival mechanism: The wrong-but-true cases have ordinary models that meet every source guard, so the veto fires on almost none of them and only on already-vacuous ones. The guard account predicts at least 5 fires outside the 6 vacuity-caught cases.
- Threshold basis: Fixed panel of 25, count rule. A rate of 0.2 has SE ≈ 0.08 and MDE ≈ 0.22, about 5 cases. Fewer than 5 fires cannot support a replay, since the best case on 40 theorems is 12.5 points against a replay MDE of about 14.6 (2.80·0.33/√40). Two false vetoes in 40 references are 5%, the largest tolerable loss of faithful statements.
- Size: 25 cases (19 outside ordinary vacuity: 4 contradictory hypotheses and 2 trivially true conclusions are excluded) and 40 references, once each. Units per arm: 25
- Inputs: `E-0187/results/per_candidate.jsonl`, `E-0187/results/units.jsonl`, `E-0187/code/prove_real.py`, `E-0187/code/geo_fragment.py`, `E-0178/inputs/manifest.json`, `E-0178/inputs/audit.json`, `E-0178/results/stage1/sample_rows.json`
- Start from: `E-0187/code/prove_real.py` (encode, routes, certify_model); add guard extractor and two satisfiability queries.
- One-item command: none (new code; smoke runs 2 cases and the 3 fixtures)
- Expected fields: `unit_id`, `kind` (target | reference), `guards`, `guard_entailed`, `premises_sat`, `premises_guard_unsat`, `vacuity_caught`, `veto_fired`, `status` (fired | not_fired | unresolved)

```predictions
- claim: C-0348
  role: win
  metric: n_incremental_fires_of_25
  group: guard_veto
  direction: above
  threshold: 4.5
  why: "At least 5 fires on cases that ordinary vacuity misses means the guard adds reach."
  p: 0.2
- claim: C-0348
  role: win
  metric: n_false_vetoes_of_40_refs
  group: guard_veto
  direction: below
  threshold: 1.5
  why: "At most 1 of 40 references vetoed means faithful statements are spared."
  p: 0.8
- claim: C-0348
  role: win
  metric: n_fixture_pass_of_3
  group: guard_veto
  direction: above
  threshold: 2.5
  why: "Planted collinear-premise case fires, consistent control does not, entailed guard is dropped; otherwise the screen is infeasible, not informative."
  p: 0.85
- claim: C-0348
  role: kill
  metric: n_fires_plus_unresolved_of_25
  group: guard_veto
  direction: below
  threshold: 2.5
  why: "Even if every unresolved case fired, fewer than 3 means no usable reach."
  p: 0.4
- claim: C-0348
  role: kill
  metric: n_false_vetoes_of_40_refs
  group: guard_veto
  direction: above
  threshold: 2.5
  why: "Three or more vetoed references make the veto cost more faithful statements than it can help."
  p: 0.07
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0348 guard veto | ≥5 incremental fires, ≤1 false veto | fires + unresolved ≤2, or ≥3 false vetoes |

## Design
- Manipulated variable: veto rule (guard satisfiability vs ordinary vacuity: contradictory hypotheses or goal true without hypotheses, stored in E-0187).
- Controlled: shared geometry semantics (all named points distinct, strict predicates) and prover; 120 s per route, one retry at 240 s on unknown only. Guard extractor hashed before statuses are read; guards entailed by the shared semantics (z3 check) are dropped and counted.
- Fixtures: F1 premises force a, b, c collinear with guard "triangle abc" (must fire); F2 consistent premises, same guard (must not fire); F3 guard "A and B distinct" (must be dropped as entailed).
- Preflight outputs: `n_theorems_with_ordered_stream` from the stored E-0178 draws, and the replay MDE from the observed fire pattern.

## Metrics
- Primary: the integer counts above. Secondary: unresolved count, guards dropped as entailed, solver CPU-seconds.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| all win rows | Reach without false vetoes | stays hypothesized | P (replay design) |
| a kill row | No reach or too costly | C-0348 killed | P |
| otherwise or fixture fails | Imprecise or infeasible | unchanged | D |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 CPU-hours

## Pseudocode
```
g = extract_guards(english); g = [x for x in g if sat(distinct & ~x)]
fire = certified_sat(distinct & hyps) and unsat_both_routes(distinct & hyps & g)
incremental = fire and not (vacuous or goal_trivial)
```

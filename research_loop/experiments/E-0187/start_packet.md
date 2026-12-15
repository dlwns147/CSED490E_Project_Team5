# Start packet — E-0187 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: discriminative
- Target claims: C-0329
- Code change: new
- Depends on: none
- Actions: win → stop sampler work for the geometry veto, record its recall ceiling (41.3% lattice, at most 50.0% for any search), and preregister a reference-free criterion for true-but-different translations (solver-proven implication against a second independent translation); kill → replace the lattice search by a real-algebraic witness search (z3 nlsat model or numeric multistart with exact re-check) and preregister an equal-CPU paired comparison against the lattice veto on the 46 candidates.
- Retry because: none (first run of this claim; the failed E-0178 targeted a different claim, C-0321)
- Rival mechanism: lattice incompleteness. If the 27 misses are false statements whose witnesses need irrational coordinates (such as 60° angles) or large denominators (such as 9/25 of a side of a 3-4-5 triangle), then the real solver returns certified witnesses for at least 5 of 27, concentrated in the predicates uangle, eqangle, eqratio and cyclic (for example the five G25 variants). C-0329 predicts the opposite on the same units: proofs (unsatisfiable), or vacuity, for at least 23 of 27 and no certified witness.
- Threshold basis: the 5-of-27 kill margin equals 10.9 points of the 46 candidates. That matches the 10-point margin the E-0178 prereg set for a gain worth changing a builder's veto budget, and it is five candidates. The 23-of-27 win margin is the claim's derived ceiling: recall for any sampler is at most (19 + witnessed + unknown)/46, so at most 41.3% + 4/46 = 50.0%, an increase of 8.7 points over the lattice. The statistic is deterministic. Its noise is label error from the hand audit and solver timeouts, handled by the reproducibility rule below.
- Size: 27 target candidates (the lattice-missed unfaithful translations), grouped into about 22 theorem clusters. Controls are 19 lattice-detected unfaithful candidates, 53 faithful candidates, 40 hand-written reference statements and 6 planted fixtures. With a per-unit indicator SD of about 0.3, MDE ≈ 2.80·0.3/√27 ≈ 0.16 on a share. The decision margin is much larger: a proved share of 0.85 or more versus a witnessed share of 0.185 or more, about 0.67 apart. Cluster bootstrap intervals by theorem are reported, and the result is panel-level only.
- Start from: `E-0178/code/geo_fragment.py` (parse, exact evaluator). New: `prove_real.py` (encoding into real polynomial constraints, queries, certification), `analyze329.py`.
- One-item command: none (new code; smoke runs 3 units first: G04-fe660ebd22 must be proved, G02-e98b03f447 must give a witness, G07-8eac7772f5 must be flagged vacuous).
- Expected fields: per candidate `{unit_id, group, split, vacuous, status: proved|witness|unknown, solver_seconds, witness_certified, witness_margin, route_agreement, predicates_used, lattice_found}`.
```predictions
- claim: C-0329
  role: win
  metric: n_proved_true
  group: real_prover
  direction: above
  threshold: 22.5
  why: "At least 23 of the 27 lattice-missed errors are provably true (the claim's derived threshold), capping recall at about 50 percent."
  p: 0.45
- claim: C-0329
  role: win
  metric: n_refs_proved
  group: real_prover
  direction: above
  threshold: 33.5
  why: "The prover is calibrated: it proves at least 34 of the 40 true references, so unproved items are not just prover weakness."
  p: 0.7
- claim: C-0329
  role: win
  metric: n_soundness_violations
  group: real_prover
  direction: below
  threshold: 0.5
  why: "The encoding agrees with E-0178's exact evaluator: no proof of a statement that has a lattice witness and no witness against a faithful translation."
  p: 0.85
- claim: C-0329
  metric: n_real_witness
  group: real_prover
  direction: below
  threshold: 0.5
  why: "Shown only: the claim says real-valued search certifies none (not a win row, since 1 to 2 witnesses would not change the action)."
  p: 0.4
- claim: C-0329
  role: kill
  metric: n_real_witness
  group: real_prover
  direction: above
  threshold: 4.5
  why: "At least 5 of 27 (10.9 points of 46) have a certified real counterexample, so the lattice, not the veto, was the limit."
  p: 0.2
```

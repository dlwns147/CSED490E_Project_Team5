# Preregistration — Can any sampler catch the 27 geometry errors that lattice search misses? (real-arithmetic prover test)

**In plain words.** In E-0178, a cheap search for counterexamples on an integer grid caught 19 of 46 hand-audited wrong geometry translations and missed 27. We ask whether those 27 are true theorems that merely differ from the intended one, so that no counterexample search could catch them. The alternative is that they are false, but their counterexamples need irrational or large coordinates that the grid cannot hold. A real-arithmetic decision procedure answers this for each statement. It runs on stored statements, uses no model tokens and no GPU, and caps the CPU cost at 12 CPU-hours. The result tells us whether to stop improving samplers for geometry or to switch to a real-valued witness search.

- Type: discriminative
- Target claims: C-0329
- Code change: new
- Depends on: none
- Actions: win → stop sampler work for the geometry veto, record its recall ceiling (41.3% lattice, at most 50.0% for any search), and preregister a reference-free criterion for true-but-different translations (solver-proven implication against a second independent translation); kill → replace the lattice search by a real-algebraic witness search (z3 nlsat model or numeric multistart with exact re-check) and preregister an equal-CPU paired comparison against the lattice veto on the 46 candidates.
- Retry because: none (first run of this claim; the failed E-0178 targeted a different claim, C-0321)
- Rival mechanism: lattice incompleteness. If the 27 misses are false statements whose witnesses need irrational coordinates (such as 60° angles) or large denominators (such as 9/25 of a side of a 3-4-5 triangle), then the real solver returns certified witnesses for at least 5 of 27, concentrated in the predicates uangle, eqangle, eqratio and cyclic (for example the five G25 variants). C-0329 predicts the opposite on the same units: proofs (unsatisfiable), or vacuity, for at least 23 of 27 and no certified witness.
- Threshold basis: the 5-of-27 kill margin equals 10.9 points of the 46 candidates. That matches the 10-point margin the E-0178 prereg set for a gain worth changing a builder's veto budget, and it is five candidates. The 23-of-27 win margin is the claim's derived ceiling: recall for any sampler is at most (19 + witnessed + unknown)/46, so at most 41.3% + 4/46 = 50.0%, an increase of 8.7 points over the lattice. The statistic is deterministic. Its noise is label error from the hand audit and solver timeouts, handled by the reproducibility rule below.
- Size: 27 target candidates (the lattice-missed unfaithful translations), grouped into about 22 theorem clusters. Controls are 19 lattice-detected unfaithful candidates, 53 faithful candidates, 40 hand-written reference statements and 6 planted fixtures. With a per-unit indicator SD of about 0.3, MDE ≈ 2.80·0.3/√27 ≈ 0.16 on a share. The decision margin is much larger: a proved share of 0.85 or more versus a witnessed share of 0.185 or more, about 0.67 apart. Cluster bootstrap intervals by theorem are reported, and the result is panel-level only.
- Inputs (all verified to exist now): `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0178/inputs/units_unfaithful.jsonl` (46 candidates with statement text and hand-audit grade), `.../inputs/units_faithful.jsonl` (53 faithful candidates), `.../inputs/units_all.jsonl`, `.../inputs/fixtures.jsonl` (6 planted fixtures), `.../inputs/manifest.json` (40 theorems and reference statements), `.../inputs/audit.json` (hand-audit overrides), `.../results/per_unit.jsonl` (lattice outcome per candidate; defines the 27), `.../results/grid_oracle.json`, `.../results/verify_refs.json`, `.../code/geo_fragment.py` (parser and exact integer evaluator that fixes the semantics), `.../code/theorems.py`. A Python environment with `z3-solver` is installed by the run into its own venv; if no solver can be installed, the run is infeasible.
- Start from: `E-0178/code/geo_fragment.py` (parse, exact evaluator). New: `prove_real.py` (encoding into real polynomial constraints, queries, certification), `analyze329.py`.
- One-item command: none (new code; smoke runs 3 units first: G04-fe660ebd22 must be proved, G02-e98b03f447 must give a witness, G07-8eac7772f5 must be flagged vacuous).
- Expected fields: per candidate `{unit_id, group, split, vacuous, status: proved|witness|unknown, solver_seconds, witness_certified, witness_margin, route_agreement, predicates_used, lattice_found}`.
- Question (one sentence): Of the 27 unfaithful geometry translations that integer-lattice search misses, how many are provably true over the reals, how many have a certified real counterexample, and how many stay undecided?

## Machine-readable predictions
Metrics are computed over the 27 lattice-missed candidates unless stated. Definitions in `metrics.json` under group `real_prover`: `n_proved_true` counts candidates for which hypotheses plus negated goal are unsatisfiable and both solver routes agree; `n_real_witness` counts candidates with a certified witness; `n_unknown` counts timeouts and disagreements; `n_refs_proved` counts the 40 references proved; `n_soundness_violations` counts proved-true results among the 19 lattice-detected candidates plus certified witnesses among the 53 faithful ones. A timeout is never a kill (imprecise, rule 15).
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

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0329: the 27 misses are mostly true theorems that differ from the reference | at least 23 proved (some vacuous), 0 to 2 certified witnesses, at most 4 unknown; recall ceiling at most 50.0% | at least 5 certified real witnesses, mostly in the predicates uangle, eqangle, eqratio and cyclic |
| Rival: lattice incompleteness | n/a | witnessed items include the G25 group (5 candidates) and would also be found by a numeric real-valued search |

## Design
- Manipulated variable: the decision procedure for each statement (integer lattice, as in E-0178, versus real-arithmetic solver).
- Controlled variables: statements and parser (E-0178 `geo_fragment.parse`), semantics (distinct names are distinct points; para includes the same line; strict between, inside, convex; ncoll means not collinear), solver timeout 120 s per query, two solver routes with different random seeds and tactics.
- Strongest simple baseline: E-0178's integer-lattice countermodel search at 12 CPU-s (41.3%, 19 of 46). The prover is also compared with a numeric multistart least-squares search on real coordinates (12 CPU-s per candidate); the numeric search is a cross-check only and cannot prove.
- Model / data: stored statements only; zero model tokens and zero GPU.
- Seeds / independent items: 27 target units; deterministic solver, two routes per query; 46 candidates cluster into about 40 theorems.
- Known-answer / sanity tests (all computed by code; counts are exact, tolerance 0):
  1. Translation equivalence: for each of the 99 candidates and 40 references, 1,000 random integer assignments in [-10,10]². The solver's evaluation of the hypotheses and goal must equal the exact integer evaluator's answer in every case (0 disagreements allowed). Units with predicates that cannot be encoded are marked unsupported and excluded as infeasible, not counted as proved.
  2. The 4 planted boundary-only fixtures and 2 generic fixtures must return certified witnesses (6 of 6).
  3. All 19 lattice-detected candidates must return a witness and none proved true.
  4. The 53 faithful candidates must return no certified witness (the hand-verified 20 are a subset).

## Metrics
- Primary: n_proved_true, n_real_witness, n_unknown over the 27; the vacuous share of the proved ones; recall ceiling = (19 + n_real_witness + n_unknown)/46 with the theorem-cluster bootstrap 95% interval.
- Secondary: proved share by lattice-miss subtype (10 example copies, "candidate hypotheses stronger than the reference", "different goal", "trivial conclusion"); solver seconds; route agreement.
- Token plane (rule 10): zero model tokens; the result bounds how much a zero-token veto can add on the accuracy-tokens plane at any sample count.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Both win rows 1 and 2 met, soundness row met, witnessed at most 4 | The veto's blind spot is mostly true theorems; recall ceiling at most about 50% for any sampler | C-0329 to supported (audit endorses) | design reference-free criterion for true-but-different translations; park sampler work |
| n_real_witness at least 5 | Lattice incompleteness explains the misses; a real-valued witness search raises recall | C-0329 refuted | preregister equal-CPU real-valued search versus lattice |
| Fewer than 23 proved, fewer than 5 witnessed, more than 4 unknown | Imprecise: the prover is too weak or too slow for these items | stays hypothesized | one redesign with longer timeouts or a Gröbner route; the engine parks it afterwards |
| Soundness violation or equivalence disagreement | Encoding bug; infeasible, not falsified | no change | fix encoding and rerun smoke |
| n_refs_proved below 34 | Prover uncalibrated; the proved count is uninterpretable | no change | as the imprecise row |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 3 h on 16 CPU shards (at most 12 CPU-h)

## Pseudocode
```
units = load(units_unfaithful 46, units_faithful 53, refs 40, fixtures 6)
for u in units:
    pts, hyps, goal = geo_fragment.parse(u.dsl)
    C = encode_real(pts, hyps)        # distinct points, strict order predicates, uangle via cos equality with sign guard
    G = encode_real_goal(goal)
    translation_test(C, G, 1000 random integer assignments vs geo_fragment evaluator)
    vac = (solve(C) == unsat)
    for route in (default_seed1, nlsat_seed2):
        r[route] = solve(C and not G, timeout=120)
    status = proved if both unsat; witness if both sat and certify(model, 60 digits); else unknown
    numeric_crosscheck(u, 12 CPU-s multistart)    # only to flag disagreements
report counts for the 27 missed, 19 detected, 53 faithful, 40 refs; bootstrap by theorem
```

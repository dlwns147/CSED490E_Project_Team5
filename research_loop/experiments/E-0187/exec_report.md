# E-0187 exec report: real-arithmetic prover on the 27 lattice-missed geometry translations

A real-arithmetic solver (z3 5.5.0, nonlinear real arithmetic) decided the 145 stored geometry statements of E-0178
(the geometry countermodel-sampler experiment): of the 27 wrong translations the integer-lattice search missed, 25 are
proved true over the reals (4 of them because their hypotheses are contradictory), 0 have a certified real witness and 2
stay undecided (a real counterexample is not ruled out for those 2; recall ceiling = upper bound 45.7%, not the 41.3% lattice baseline). All registered known-answer tests passed on the final run (0 encoding disagreements in 904,940 checks,
6/6 fixtures and 19/19 lattice-detected errors get certified counterexamples, 40/40 references proved, 0 certified witnesses
against faithful translations, 4 faithful undecided). A first full run with a weaker route A failed known-answer test 3; it is kept and reported below.

## Question
Of the 27 unfaithful geometry translations that E-0178's integer-lattice search misses, how many are provably true over
the reals, how many have a certified real counterexample, and how many stay undecided?

## What was run
- Units (`results/units.jsonl`, built by `code/build_units.py` from E-0178 inputs): 27 target = hand-audited
  unfaithful candidates with no lattice witness in any E-0178 sampler arm (`witness_found_rate` = 0 in E-0178
  `results/per_unit.jsonl`); controls 19 lattice-detected unfaithful, 53 faithful, 40 reference statements
  (`manifest.json`), 6 planted fixtures. Statements parsed with E-0178 `geo_fragment.parse` (copied unchanged to
  `code/geo_fragment.py`, sha256 ea2ae0e8...).
- Encoding (`code/prove_real.py`): every predicate becomes polynomial sign conditions mirroring `geo_fragment.ev`
  exactly (distinct points; strict between / inside / convex; non-zero vectors for para / perp / eqangle / uangle;
  uangle as equal squared cosines with a sign guard; cyclic with its first three points non-collinear).
- Per statement: translation test; vacuity (distinct and hypotheses unsatisfiable); query = distinct and hypotheses and
  not goal on two routes, 120 s each, in a child process with a hard kill:
  route A = z3 default solver, random_seed 1, similarity-normalised on the last two declared points;
  route B = tactic simplify / propagate-values / tseitin-cnf / nlsat, seed 2, similarity-normalised on the first two
  points (all predicates are invariant under translation, rotation and positive scaling).
  Status: proved if both routes unsat; witness if both sat and the model is certified; else unknown.
  Certification: z3 exact evaluation of the full formula on the model is True, AND an independent 90-digit mpmath
  re-evaluation decides every sign condition unambiguously (|e| < 1e-40 for zero, > 1e-25 otherwise), AND, for
  rational models, E-0178's exact Fraction certifier `geo_fragment.certify` accepts it.
  Also: goal-trivial check (distinct and not goal unsatisfiable, 60 s) and a numeric multistart L-BFGS search,
  12 CPU-s per statement, cross-check only.
- Analysis: `code/analyze329.py`; figures: `code/make_figs.py`.
- Compute: Slurm CPU nodes, profile `cpu`, 16 shards, no GPU, zero model tokens.

## Commands (from the repository root `host/rloop`)
```
python3 experiments/E-0187/code/build_units.py experiments/E-0187/results/units.jsonl
# z3 venv: python3 -m venv ~/venvs/z3; pip install z3-solver mpmath numpy scipy  (z3 5.5.0, scipy 1.13.1)
JOB="~/venvs/rloop/bin/python -m rloop --root $PWD job --exp E-0187"
$JOB --profile cpu --name e0187_smoke_v2 -- ~/venvs/z3/bin/python experiments/E-0187/code/prove_real.py \
   --units experiments/E-0187/results/units.jsonl --only G04-fe660ebd22,G02-e98b03f447,G07-8eac7772f5,G01-2e4a5b561e,G37-305a614640 \
   --out experiments/E-0187/results/raw/smoke.jsonl          # + REF-G25,FX1 in e0187_smoke_v2b
python -m rloop precheck --exp E-0187 --smoke                # OK
for i in 0..15: $JOB --profile cpu --detach --name e0187_v2_s$i -- ~/venvs/z3/bin/python \
   experiments/E-0187/code/prove_real.py --units experiments/E-0187/results/units.jsonl --shard $i --nshards 16 \
   --out experiments/E-0187/results/raw/shard_$i.jsonl
~/venvs/z3/bin/python experiments/E-0187/code/analyze329.py
~/venvs/geo/bin/python experiments/E-0187/code/make_figs.py
```

## Known-answer / sanity tests (final run, `results/summary.json` `known_answer`)
| Test (registered) | Required | Observed |
|---|---|---|
| Smoke: G04-fe660ebd22 proved, G02-e98b03f447 witness, G07-8eac7772f5 vacuous | all 3 | all 3 (`results/smoke/v2/`) |
| 1. Translation equivalence, 1,000 random integer assignments in [-10,10]^2 per statement, all 145 | 0 disagreements | 0 of 904,940 atom checks (z3 substitution) and 0 for the exact tree; added up to 300 hypothesis-satisfying lattice draws per statement |
| 2. Fixtures | 6/6 certified witnesses | 6/6 |
| 3. Lattice-detected candidates | 19/19 witness, 0 proved | 19/19 witness, 0 proved |
| 4. Faithful candidates | 0 certified witnesses | 0 (49 proved, 4 unknown) |

## Results (one deterministic run; no seeds; files under `results/`)
| Metric (group real_prover) | Predicted | Observed | Source |
|---|---|---|---|
| n_proved_true (of 27), win | above 22.5 | 25 | metrics.json |
| n_refs_proved (of 40), win | above 33.5 | 40 | metrics.json |
| n_soundness_violations (19 detected + 53 faithful), win | below 0.5 | 0 | metrics.json |
| n_real_witness (of 27), shown | below 0.5 | 0 | metrics.json |
| n_real_witness (of 27), kill | above 4.5 | 0 | metrics.json |
| n_unknown (of 27) | at most 4 (table) | 2 | metrics.json |

Further numbers (`results/summary.json`, `results/per_candidate.jsonl`):
- Of the 25 proved: 4 vacuous (contradictory hypotheses: G05-95c6c1779a, G07-8eac7772f5, G25-2d8a8af26a,
  G25-69d9a80147), 2 with a conclusion that holds without hypotheses (G04-fe660ebd22, G04-5872fe65db), 19 non-trivial.
- Unknown: G07-1257a992de (route A unsat, route B cancelled at 120 s), G37-6493819634 (both routes timed out). No route
  found a model for either; numeric multistart found no approximate counterexample for either.
- No route certified a witness for any of the 27 (any-route count 0). Numeric multistart found an approximate
  counterexample for 0 of 27 and disagreed with no proved statement among all 145.
- By kind (assigned by code): example copy 9 proved / 1 unknown of 10; hypotheses differ 13/13 proved; goal differs
  3 proved / 1 unknown of 4.
- Recall ceiling (an upper bound; the 2 undecided targets count as catchable) for any countermodel search over the 46 unfaithful: (19 + 0 witnessed + 2 unknown)/46 = 45.7%,
  theorem-cluster bootstrap 95% interval [31.1%, 60.4%] (26 theorem clusters, 10,000 resamples).
- Route agreement (both decided, same answer): 95.9% of 145 statements. Faithful unknowns: G18-46475a766d,
  G18-d97d9ca87c (route B timeout), G39-16c0b6d8b5, G39-95f75d2ac5 (route A timeout); in each the other route was unsat.
- Cost: solver CPU 1,110 s, all steps (translation test, solver, numeric) 3,269 CPU-s for the final run; run v1
  7,182 CPU-s; measured job time over all E-0187 jobs 11,349 s (`results/jobs.jsonl`), below the 12 CPU-h cap.
  0 GPU-h, 0 model tokens.

## Run v1 (failed known-answer test, kept in `results/run_v1_translation_norm/`)
The first full run normalised route A by translation only (p0 at the origin). Route A then timed out on many
statements that route B decided in under a second. Known-answer test 3 failed (18/19 lattice-detected witnessed;
G37-305a614640 route A timeout). v1 counts: 11 proved, 0 witness, 16 unknown of 27; 33/40 references proved;
0 soundness violations; 0 translation disagreements. A route probe (`code/probe_routes.py`, log
`results/logs_txt/20261205-121535_49a783_e0187_probe.txt`) had shown the frame, not the tactic, decides this:
on G01-2e4a5b561e every tactic timed out (20 s) in the translation-only frame and every nlsat-based one proved it in
0.01 s in the similarity frame. Fix: route A uses the similarity frame on the last two declared points (route B keeps
the first two), so the routes still differ in solver, tactic, seed and coordinate frame. Everything was rerun from
scratch (v2, the reported run).

## Deviations
- Route A coordinate frame changed after v1 failed known-answer test 3 (see above). The registered design fixes two
  routes with different seeds and tactics and a 120 s timeout, which v2 keeps; the frame was not registered.
- per_unit.jsonl values are indicator x N (N = 27 targets, 40 references, 72 soundness controls), so the mean over
  units equals the registered count in metrics.json; each line also carries the 0/1 `indicator`.
- Translation test: the 1,000 random assignments as registered, plus up to 300 hypothesis-satisfying lattice draws per
  statement so that true hypotheses are also exercised.
- The 46 unfaithful candidates span 26 theorem clusters (17 for the 27 targets); the prereg estimated about 22.
- Kinds of error are assigned by code; "candidate hypotheses stronger than the reference" was not tested for strength
  and is reported as "hypotheses differ".
- Vacuity is checked on route A (route B only if A is undecided). The soundness count for faithful candidates uses a
  certified witness from either route (stricter than status = witness).
- Numeric cross-check acceptance thresholds (equalities within 1e-9, strict signs beyond 1e-3, points at least 0.05
  apart, after fixing two points at distance 1) were set by the executor.
- Handling incident: during the v2 run I moved the partly written shard files once (for the smoke analysis) and merged
  them back afterwards; the merged files hold 145 distinct units with no duplicates.

## Fix round 1 (audit wording)
figures.yaml and this report no longer say that none of the 27 has a real counterexample: they state 0 certified
witnesses and 2 undecided targets (faithful controls: 0 certified witnesses, 4 undecided), and that the recall ceiling
is the reported upper bound 45.7%, not the 41.3% lattice baseline. Text only, from stored results; no reruns.

## Files
`results/metrics.json`, `results/per_unit.jsonl`, `results/per_candidate.jsonl` (expected fields per candidate),
`results/summary.json`, `results/raw/shard_*.jsonl` (full records incl. models, query logs, translation tests),
`results/units.jsonl`, `results/smoke/`, `results/run_v1_translation_norm/`, `results/figures/`,
`results/logs_txt/` (plain-text copies of every job log).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0187/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - what: route A coordinate frame
    registered: "two solver routes with different random seeds and tactics, 120 s per query (frame not specified)"
    ran: "v1 route A translation-only frame failed known-answer test 3 (18/19); v2 route A similarity frame on the last two points, all units rerun; v2 reported, v1 kept"
    affects_decision: false
  - what: per_unit.jsonl scaling
    registered: "counts in metrics.json"
    ran: "per-unit value = indicator x N so the unit mean equals the count"
    affects_decision: false
  - what: translation test assignments
    registered: "1000 random integer assignments"
    ran: "1000 random plus up to 300 hypothesis-satisfying lattice draws per statement"
    affects_decision: false
  - what: subtype labels
    registered: "example copies, stronger hypotheses, different goal, trivial conclusion"
    ran: "code-assigned example_copy / hyps_differ / different_goal plus a solver goal-trivial flag; strength not tested"
    affects_decision: false
changed_files_outside_experiment: []
summary: "z3 real-arithmetic prover: of the 27 lattice-missed unfaithful translations 25 proved true (4 vacuous), 0 certified real witnesses, 2 unknown; refs 40/40, soundness violations 0; all known-answer tests pass (v1 with a weaker route A failed test 3 and was rerun); final run 3,269 CPU-s (both runs 10,451), 0 GPU, 0 tokens"
```

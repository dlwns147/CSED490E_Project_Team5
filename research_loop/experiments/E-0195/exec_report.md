# E-0195 exec report: source-guard veto on the 25 lattice-missed, true-but-wrong geometry translations

The veto rejects a translation whose premises are satisfiable but, together with the non-degeneracy guards stated in
the English source (for example "triangle ABC" means A, B, C are not collinear), have no model. It fired on 1 of the 25
wrong-but-true translations (G40-96d88c8479). That case lies outside the 6 that the ordinary vacuity screens already
catch. It vetoed 0 of the 40 references and 0 of the 53 faithful candidates. All 3 fixtures passed, and no target was
left unresolved. The registered kill row (fires + unresolved < 2.5 of 25) is met: 1 of 25. The first win row
(≥ 5 incremental fires) is not met.

## Question
Do guards stated in the English source let a satisfiability veto catch wrong-but-true geometry translations that the
countermodel veto and the vacuity screens miss, without vetoing faithful references?

## What was run
- **Units** (`results/units.jsonl`, built by `code/build_units.py` from the read-only E-0187 files):
  - 25 targets: the E-0187 (real-arithmetic prover) translations that were lattice-missed and proved true. This is the
    registered panel; 6 of them are vacuity-caught (4 with contradictory hypotheses, 2 with a goal that is true without
    hypotheses).
  - 40 references: the registered panel for false vetoes.
  - Secondary units, not in any registered metric: 2 E-0187-undecided targets, 19 lattice-detected candidates and
    53 faithful candidates. They were run for the replay preflight.
  - 3 fixtures (`code/fixtures.jsonl`).
- **Guard extractor** (`code/extract_guards.py`): a rule-based extractor that reads only the English source field of
  E-0178 `inputs/manifest.json`. It ran and was hashed before any veto status existed: extractor sha256 158400489f…,
  guards sha256 edda43cb16… (`results/guards.json`). Its rules:
  - R1: triangle XYZ gives `ncoll`.
  - R2: a named quadrilateral or parallelogram with "convex" in the same sentence gives `convex`.
  - R3: "X, Y, Z not collinear" gives `ncoll`.
  - R4: "X a point strictly between Y and Z" gives `between y x z`.
  - R5: "two points" or "different from" gives distinctness.

  Metric and incidence relations (equal lengths, parallel, perpendicular, midpoint, circle) are hypotheses and are not
  extracted. The extractor gave 44 guards over 43 sources.
- **Veto** (`code/guard_veto.py`): starts from E-0187 `prove_real.py` (copied unchanged with `geo_fragment.py`) and
  uses its encoding, two routes, child process with hard kill, and certification rule. The reference DSL is never
  read. Per unit:
  - A guard that names a point the candidate does not declare is dropped as unmapped (3 of 160 guard instances).
  - A guard entailed by the shared semantics (distinct & not g is unsat) is dropped (17 instances, all distinctness
    guards).
  - `premises_sat`: distinct & hyps has a certified model, route A first, then route B.
  - `premises_guard_unsat`: distinct & hyps & active guards is unsat on both routes. It is false when either route
    gives a certified model.
  - fire = premises_sat and premises_guard_unsat.
  - Each query runs for 120 s, with one 240 s retry on unknown only.
- **Analysis** (`code/analyze.py`):
  - Counts with Clopper–Pearson 95% intervals.
  - Baselines on the same units: the countermodel veto alone (E-0178 lattice witness) and the vacuity screens
    (E-0187 `vacuous` or `goal_trivial`; used for scoring only, the veto never reads them).
  - Replay preflight on the stored E-0178 draws (`results/stage1/sample_rows.json`): the first survivor per theorem
    in sample order under each screen set. Faithful means E-0187 group `faithful`.
- Figure: `code/make_figs.py`.

## Commands (from `host/rloop`)
```
python3 experiments/E-0195/code/build_units.py experiments experiments/E-0195/results/units.jsonl
~/venvs/z3/bin/python experiments/E-0195/code/extract_guards.py experiments/E-0178/inputs/manifest.json \
   experiments/E-0195/results/guards.json --fixtures experiments/E-0195/code/fixtures.jsonl
J="~/venvs/rloop/bin/python -m rloop --root $PWD job --exp E-0195"
$J --smoke --profile cpu --name e0195_smoke -- ~/venvs/z3/bin/python experiments/E-0195/code/guard_veto.py \
   --units experiments/E-0195/results/units.jsonl --guards experiments/E-0195/results/guards.json \
   --only F1,F2,F3,G40-96d88c8479,G01-2e4a5b561e --out experiments/E-0195/results/smoke/smoke.jsonl   # + REF-G40 (e0195_smoke_ref)
$J --smoke --profile cpu --name e0195_smoke_an2 -- .../analyze.py --raw 'experiments/E-0195/results/smoke/smoke.jsonl' --outdir experiments/E-0195/results --smoke
python -m rloop precheck --exp E-0195 --smoke        # OK
for i in 0..7: $J --profile cpu --detach --name e0195_s$i -- ~/venvs/z3/bin/python experiments/E-0195/code/guard_veto.py \
   --units ... --guards ... --shard $i --nshards 8 --out experiments/E-0195/results/raw/shard_$i.jsonl
$J --profile cpu --name e0195_analyze -- ~/venvs/z3/bin/python experiments/E-0195/code/analyze.py --raw 'experiments/E-0195/results/raw/shard_*.jsonl' --outdir experiments/E-0195/results
$J --profile cpu --name e0195_figs -- ~/venvs/geo/bin/python experiments/E-0195/code/make_figs.py
```
Environment: Slurm CPU nodes (profile `cpu`), z3 5.5.0 (venv `~/venvs/z3`), 0 GPU, 0 model tokens.

## Known-answer tests (fixtures; `results/summary.json` `fixture_pass`)
| Fixture | Required | Observed |
|---|---|---|
| F1: premises force a, b, c collinear; source guard "triangle ABC" | fires | fired |
| F2: consistent premises (AB = AC); same guard | does not fire | not fired (certified model meets the guard on both routes) |
| F3: guard "A and B be two points" (distinct a b) | dropped as entailed | dropped (distinct & a = b unsat), not fired |

Smoke check (2 targets, 3 fixtures and REF-G40) gave identical statuses to the full run; precheck `--smoke` returned OK.

## Results (one deterministic run, no seeds; `results/metrics.json`, `results/summary.json`)
| Metric (group guard_veto) | Role | Predicted | Observed | 95% interval (count) |
|---|---|---|---|---|
| n_incremental_fires_of_25 | win | above 4.5 | 1 (G40-96d88c8479) | [0.03, 5.09] |
| n_false_vetoes_of_40_refs | win | below 1.5 | 0 | [0, 3.52] |
| n_fixture_pass_of_3 | win | above 2.5 | 3 | — |
| n_fires_plus_unresolved_of_25 | kill | below 2.5 | 1 (1 fire, 0 unresolved) | [0.03, 5.09] |
| n_false_vetoes_of_40_refs | kill | above 2.5 | 0 | [0, 3.52] |

The screens compared on the same units (`summary.json` `screens`, figure `results/figures/screens.png`):

| Units | Countermodel veto alone | Vacuity screens | Guard veto | Vacuity or guard |
|---|---|---|---|---|
| 25 targets (caught) | 0 | 6 | 1 | 7 |
| 40 references (vetoed) | 0 | 0 | 0 | 0 |
| 53 faithful candidates (vetoed) | 0 | 0 | 0 (95% [0, 3.56]) | 0 |
| 19 lattice-detected (caught) | 19 | 0 | 0 | 0 |
| 2 E-0187-undecided targets | 0 | 0 | 0 | 0 |

Why the guard veto did not fire on the other 24 targets (`results/per_unit_veto.jsonl`):

| Reason | Count | Breakdown |
|---|---|---|
| A certified model meets every active guard | 14 | 7 hypotheses differ, 5 copies of the in-prompt example, 2 with a different goal |
| No active guard | 7 | The source states no guard (G21, G28, G37), or its only guards were distinctness, which the semantics entail (G07, G13 ×2, G14) |
| Premises unsatisfiable | 3 | These are vacuity cases |

The one fire, G40-96d88c8479, writes `between a b d; between a c e`; the source puts D strictly between A and B (and E
strictly between A and C).

**Replay preflight** (`summary.json` `preflight`; secondary):
- `n_theorems_with_ordered_stream` = 40. All 40 theorems have sample indices 0..11 with token counts.
- First-survivor faithful rate on the stored order, out of 40 theorems:
  - countermodel alone: 34
  - countermodel + vacuity: 35
  - countermodel + vacuity + guard: 35
  - countermodel + guard: 34
- Adding the guard changes the first survivor on 0 theorems, so 0 are discordant. The candidate it vetoes, G40-96d88c8479,
  is never ahead of an earlier survivor in its stream. The paired SD of the differences is 0, so the replay MDE from the
  observed fire pattern is undefined. The prereg's assumed MDE was 14.6 points.
- Mean prompt + output tokens up to the first survivor: 2,503.8 (countermodel alone) and 2,779.3 (+ vacuity); unchanged
  with the guard.

**Cost:**
- Solver CPU: 355.9 s in total. 1.61 s of it on the 25 targets and 2.53 s on the 40 references. 320.3 s was one 8-point
  control (G23-6ab11d0f18), which had the only unknown query.
- Measured job time: 366 s over 14 jobs (`results/jobs.jsonl`), against the 2 CPU-hour wall-clock cap.
- 0 GPU-h, 0 model tokens.

## Deviations
- **Extra units.** Secondary units (2 undecided targets, 19 lattice-detected, 53 faithful) were run, beyond the
  registered 25 + 40. They feed only the replay preflight and the faithful-control false-veto count. Not
  decision-affecting.
- **Smoke set.** The smoke run added one reference (REF-G40) to the registered 2 cases + 3 fixtures. Without it,
  precheck `--smoke` could not evaluate the false-veto rows.
- **Executor-set rules.** These are not specified in the prereg:
  - Guard scope: non-degeneracy and ordering only (R1–R5).
  - Unmapped guards (naming undeclared points) are dropped. A fresh point can always satisfy them, so this cannot
    change a fire.
  - Entailment checks use route A first, then route B.
  - The first-survivor definition and the faithful labels (E-0187 groups) used by the preflight.
- **Metric reading.** `n_fires_plus_unresolved_of_25` is read literally over all 25 targets. Restricted to the 19
  non-vacuity targets it is also 1.
- **per_unit.jsonl.** Values are indicator × N, as in E-0187, so the unit mean equals the registered count. Each line
  also carries the 0/1 `indicator`.

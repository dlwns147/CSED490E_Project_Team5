# E-0178 exec report: boundary-stratified versus ordinary counterexample sampling (geometry translations)

Question: at equal CPU time, does reserving 30% of countermodel draws for admissible boundary configurations certify witnesses for more real unfaithful geometry translations than ordinary constructive sampling?

## What ran
- 40 hand-written plane-geometry theorems (code/theorems.py, inputs/manifest.json), each with a hand-written reference in the teammate's declarative geometry language (copied prompt/language, code/teammate_d5cb40a_geo, commit d5cb40a, minus uconst/rconst). References verified true and non-vacuous: no witness under 10 CPU-s of each sampler and exhaustive search on grids [-2,2]^2 / [-3,3]^2 (results/verify_refs.json, 40/40).
- Qwen3-4B thinking, T 0.6, 12 samples per theorem (480 + 12 discarded samples of the replaced G38; 515,801 completion + 527,040 prompt tokens, all charged), Slurm RTX3090 (profile gpu24), vLLM lane. 458/480 parsed; 99 distinct candidates after symmetry-normalised dedup.
- Grading (code/grade.py + hand audit, inputs/audit.json): normal-form identity, else pointwise agreement with the reference on exhaustive [-2,2]^2 enumeration, 3000 draws and strata draws per side; trivial conclusions flagged. I read every non-identical candidate. Grade/audit disagreements: G37-9b6d (grader faithful, audit unfaithful: different conclusion) and G39-d8b5 (grader unfaithful, audit faithful: extra circumcentre point, grid artifact). Result: 46 real unfaithful, 53 faithful, 20 of them hand-verified with a written justification each (audit.json). Stage-1 gate (>=20 real unfaithful) passed.
- Exact integer-grid evaluator ([-10,10]^2), independent Fraction-based certifier, witness = all hypotheses true, goal false, distinct points.
- Samplers (same code, same CPU budget 12 s of process time per run incl. certification, 5 seeds): ordinary = uniform-over-consistent-cells constructive draws with a generic filter (collinear triples not required by hypotheses rejected; the prereg's sanity condition "ordinary <= 5%" implies a generic sampler); boundary = same, but 30% of CPU time on boundary draws cycling through shuffled strata (collinear triple, right angle, isosceles apex, parallel pair, concyclic quadruple; the generic filter is lifted on those draws); ordinary_raw = secondary, ordinary without the filter. Overshoot of the last draw: max 0.008 s.
- Known-answer fixtures (inputs/fixtures.jsonl): 4 planted missing-ncoll translations (witness only when A, B, C collinear) + 2 controls with generic witnesses, 10 seeds.

## Commands
`rloop job --exp E-0178 --profile gpu24 [--detach] --name gen<k> -- bash poc/slurm/job.sh host/rloop/experiments/E-0178/code/gpu_lane.sh E-0178 gen.py inputs/manifest.json results/gen_<k>.jsonl 0 12 --tag E0178 --only <ids>`; `rloop job --profile cpu` for verify_refs.py, sampler_run.py (units_all.jsonl, 12 s, seeds 0-4 as shards main_s0..4; fixtures 10 seeds; oracle_long seeds 100,101, 30 s, boundary + ordinary_raw), grid_oracle.py; grade.py, make_units.py, analyze.py (geo venv) on the login node briefly (grading ran 1.7 min on 4 CPUs).

## Results (results/summary.json, metrics.json, per_unit.jsonl)
| quantity | ordinary | boundary | ordinary_raw |
|---|---|---|---|
| witness_found_rate, 46 real unfaithful, 5 seeds | 0.370 | 0.413 | 0.413 |
| paired gap boundary - ordinary (candidate bootstrap 95%) | | +0.043 [0.000, 0.109]; boundary better on 2 candidates (G12-de87, G26-5f0d), worse on 0 | |
| on the 19 candidates that have a countermodel (grid or any search) | 0.895 | 1.000 | 1.0 |
| 27 unfaithful with no countermodel found (true but unfaithful; 10 are copies of an in-prompt example) | 0 | 0 | 0 |
| false rejections of 53 faithful (20 hand-verified), 265 runs per sampler | 0 | 0 | 0 |
| total CPU s on the 99 units, 495 runs | 4934.7 | 4822.2 | 4809.0 |
Predicted: win gap >= 0.25 (p 0.3), kill gap < 0.10 (p 0.45); observed gap 0.043, so the registered kill row (below 0.10) holds. Boundary-arm witnesses came from strata: perp 11, coll 10, cong 6, cyclic 4, para 1 (the rest from ordinary draws). No countermodel exists that both arms missed (oracle: grid R=2,3 plus 2 x 30 CPU-s runs). Sanity: boundary 40/40 and ordinary 0/40 on boundary-only fixtures, both 20/20 on controls (ordinary_raw 40/40 on boundary-only, i.e. it would fail the prereg's <=5% condition, which is why the filtered sampler is the registered "ordinary"). Median CPU to first witness: 0.015 s ordinary, 0.037 s boundary. Tokens: translation 515,801 completion tokens.

## Deviations
- G38 replaced before any sampler run (reference used an `inside` goal, outside the language); its 12 first samples dropped, 12 new generated (tokens counted). Not decision-affecting.
- Lean not run (the witness comparison needs none; prereg: no change to guard or Lean). Not decision-affecting.
- Engine bug: jobs.jsonl rc/secs/gpu_h are 0 for the window 05:05-06:15; job logs were read instead. First verifyrefs job failed (G38 ParseError), rerun under the same name after fixing; all other jobs succeeded per logs. GPU-h estimated from lane logs: about 0.4 h (smoke 2 min, 4 gen jobs about 4-5 min each, gen5 3 min, plus server start); CPU about 5.5 CPU-h (sampler runs 14.5k + fixtures/oracle 3.8k + reference checks 0.8k CPU-s + grading).
- smoke: generation smoke on 2 theorems and sampler smoke on 3 units ran before the full runs; analyze.py was first run on partial data (not on the smoke rows).

## Fix round 1 (audit: comparator)
The audit objected that the primary contrast used a collinearity-filtered ordinary sampler while boundary draws lift the filter. No new runs: analyze.py now labels the measured unfiltered constructive sampler (formerly `ordinary_raw`) as the primary `ordinary` group and keeps the filtered one as the labelled secondary `ordinary_filtered`; metrics.json, per_unit.jsonl, summary.json, figure and figures.yaml are regenerated. Primary result: witness_found_rate boundary 0.413 vs ordinary (unfiltered) 0.413, gap 0.000 [0.000, 0.000] over 46 candidates x 5 seeds (kill row, gap < 0.10, holds); on the 19 candidates with a countermodel both find 1.00. Secondary: filtered ordinary 0.370, gap +0.043 [0.000, 0.109]. Consequence for the known-answer test: the unfiltered comparator finds the planted collinear-only witnesses in 40/40 runs, so the registered condition "ordinary <= 5%" fails for it (it holds only for the filtered sampler, 0/40); the boundary sampler (40/40, controls 20/20) and false-rejection (0) checks pass. Deviation: comparator change (affects_decision false, kill unchanged).

## Fix round 2: marked infeasible
The registered known-answer condition (ordinary finds at most 5% of planted boundary-only witnesses) fails for the registered unfiltered comparator (40/40), so sanity_test_passed stays false. The planted collinear-only witnesses are reachable by unfiltered sampling on an integer grid, which shows the design cannot separate the two samplers; infeasible: true with exactly that reason. All measured numbers above are descriptive (boundary 0.413, unfiltered ordinary 0.413, gap 0.0; filtered secondary 0.370). No new runs. Suggested redesign: a detector for true-but-unfaithful translations (27 of 46 unfaithful candidates had no countermodel).

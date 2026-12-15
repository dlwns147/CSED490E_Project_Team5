# E-0194 exec report: grader-artifact audit of the 25 proved-true geometry "errors"

z3 compared each of the 25 wrong translations that E-0187 (real-arithmetic prover test) proved true with its reference
statement, in both directions. 2 of 25 are equivalent to the reference, 13 are separated by a certified witness and 10
stay unresolved (9 because the candidate uses different point names, 1 solver timeout). Both planted fixtures came out
as designed. Neither the win row (at least 5 equivalent) nor the kill row (equivalent plus unresolved at most 4) is met.

## Question
How many of the 25 proved-true wrong translations are certified equivalent to their reference?

## What was run
- Units (`results/units.jsonl`): the 25 targets with status proved in `E-0187/results/per_candidate.jsonl`
  (read-only), references from `E-0178/inputs/manifest.json`, plus 2 planted fixtures on theorem G01:
  FXE1 = split-conjunction restatement (midp m a b written as coll a m b and cong a m m b; argument orders swapped),
  must be equivalent; FXS1 = swapped point role (midp a m b instead of midp m a b), must be separated.
- Mapping: identity on declared names when the candidate's point-name set equals the manifest `names` (lower-cased);
  otherwise `unresolved_mapping` (no queries, status unresolved).
- Queries (`code/audit_equiv.py`, reusing E-0187 `prove_real.py` encode / distinct_tree / to_z3 / norm_subst / ev_tol
  read-only), all points distinct (D): q1 = D and H_ref and not H_cand; q2 = D and H_cand and not H_ref;
  q3 = D and H_ref and H_cand and (Q_ref xor Q_cand). Routes as in E-0187: A = z3 default solver, seed 1, frame on the
  last two points; B = simplify / propagate-values / tseitin-cnf / nlsat, seed 2, frame on the first two; 120 s each,
  one retry at 240 s on unknown. Equivalent iff all three unsat on both routes; separated iff some query has a
  certified model (z3 exact model evaluation, 90-digit mpmath sign check, and for rational models an exact Fraction
  re-check with E-0178 `geo_fragment.ev`); otherwise unresolved.
- Environment: Slurm CPU node (profile cpu), `~/venvs/z3` (z3 5.5.0); one job, no shards.

## Commands (repository root `host/rloop`)
```
JOB="~/venvs/rloop/bin/python -m rloop --root $PWD job --exp E-0194"
$JOB --smoke --profile cpu --name e0194_smoke -- ~/venvs/z3/bin/python experiments/E-0194/code/audit_equiv.py \
  --units experiments/E-0194/results/units.jsonl --only G01-2e4a5b561e,FXE1,FXS1 --out experiments/E-0194/results/raw_smoke.jsonl
python experiments/E-0194/code/aggregate.py smoke/raw_smoke.jsonl; python -m rloop precheck --exp E-0194 --smoke   # OK
$JOB --profile cpu --name e0194_full -- ~/venvs/z3/bin/python experiments/E-0194/code/audit_equiv.py \
  --units experiments/E-0194/results/units.jsonl --out experiments/E-0194/results/raw/audit.jsonl
~/venvs/z3/bin/python experiments/E-0194/code/aggregate.py; ~/venvs/geo/bin/python experiments/E-0194/code/make_fig.py
```

## Known-answer test
FXE1 equivalent (q1, q2, q3 unsat on both routes); FXS1 separated (q1 and q2 certified). n_fixture_pass_of_2 = 2.
Smoke (G01-2e4a5b561e + both fixtures) gave the same fixture results (`results/smoke/`).

## Results (one deterministic run; `results/metrics.json`, `results/summary.json`)
| Metric (group audit) | Predicted | Observed |
|---|---|---|
| n_equivalent_of_25 (win) | above 4.5 | 2 |
| n_fixture_pass_of_2 (win) | above 1.5 | 2 |
| n_equivalent_plus_unresolved (kill) | below 4.5 | 12 |

- Equivalent: G04-fe660ebd22, G04-5872fe65db. Both have the reference's hypotheses; their conclusions
  (uangle b a c c a b, uangle b c a b c a) hold without hypotheses (E-0187 goal_trivial), while the reference concludes
  uangle a b c a c b. q3 only asks whether the two conclusions differ where both hypothesis sets hold; there both
  conclusions are true, so q3 is unsat.
- Separated (13): by q1 only 7, q2 only 5, q1 and q2 1; q3 separated none.
- Unresolved (10): 9 `unresolved_mapping` (G01-2e4a5b561e, G13-e95f4e601e, G13-a55a1aaf53, G14-b064bd830b,
  G24-d0c7f06232, G25-5540b956c4, G27-f4887d4bfe, G28-646290fcad, G31-187bd5d138; all are E-0187 example copies with
  points a b c p); 1 solver (G37-00cc699b6d: q1, q2 unsat, q3 unknown on both routes after the 240 s retry). E-0178
  `audit.json` labels G37-00cc699b6d unfaithful because its conclusion (angle BAC = angle DAC) is a different claim
  from the reference's (angle ABC = angle ADC), both following from the hypotheses.
- Cost: solver CPU 366 s in total (`summary.json`), 0 GPU-h, 0 model tokens; 17 theorem clusters.

## Deviations
- per_unit.jsonl values are indicator x N (N = 25 targets, 2 fixtures) so the unit mean equals the registered count;
  each line also carries the 0/1 `indicator`.
- The two fixtures were written by the executor (the prereg names them but gives no text); texts in `results/units.jsonl`.
- Name-set comparison (not order) decides identity mapping: G31-37b3b8c3bb declares the same names in a different
  order and is mapped by identity.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0194/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - what: per_unit.jsonl scaling
    registered: "counts in metrics.json"
    ran: "per-unit value = indicator x N so the unit mean equals the count"
    affects_decision: false
  - what: fixture texts
    registered: "planted split-conjunction restatement and swapped point role"
    ran: "FXE1 / FXS1 written by the executor on theorem G01 (texts in results/units.jsonl)"
    affects_decision: false
changed_files_outside_experiment: []
summary: "z3 equivalence audit of the 25 proved-true wrong translations: 2 equivalent, 13 separated by certified witnesses, 10 unresolved (9 point-name mismatch, 1 timeout); fixtures 2/2; win (>=5) and kill (eq+unres <=4) rows both not met; 366 solver CPU-s, 0 GPU, 0 tokens"
```

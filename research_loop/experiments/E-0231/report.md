status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0231 · why no-example cheap OR programs fail (descriptive; D-036)

**Rows:** 5,342 stored CHEAP-N rows (problem x seed) on the E-0230 eval ids, graded with run_nlopt.correct. Only the reused files whose rows cover every eval id were used (results/inputs.json). No E-0230 shard output was on disk.
**Absent:** all Qwen3-32B-AWQ BWOR / LogiOR / optc rows, MAMO seeds 2-3 for every model, and optc s3 for Qwen3-8B and gpt-oss-20b.
**Pairing:** each row is paired with E-0228 formx (CHEAP-M) and formxt (THINK-M) on the same problem and seed; every row has both.

## Failure causes, % of all rows (results/failure_table.md; tokens per row and per correct row are there too)
| model (rows) | acc | A API | B env | C status | D output | E wrong value | X own-code crash |
|---|---|---|---|---|---|---|---|
| Qwen3-8B (2,040) | 29.0% | **45%** | 0% | 4% | 1% | 16% | 6% |
| gpt-oss-20b (2,040) | 62.3% | 11% | 2% | 7% | 1% | 15% | 3% |
| Qwen3-32B-AWQ (1,262; OptiBench + MAMO only) | 63.9% | 13% | 5% | 4% | 0% | 14% | 1% |

**Type E, split by cause (793 rows, 3 models):**
- E-other (formulation): 595
- constant-offset candidates: 76
- integrality: 99 in total. 41 are proven by re-run (integer version = gold). 6 are the reverse (LP relaxation = gold). 52 are static only (fractional value with an integer gold).
- scale / units: 14
- objective sense: 9 (flip = gold); no value equals -gold

**Re-run check:** 779 programs were re-run in the project sandbox. 779 of 779 reproduced the stored value. The flip was applicable to 599, relax to 330 and integer to 182.

## Facts each model lacks (results/api_errors.md, libraries.md)
- **Qwen3-8B: the pywraplp API.**
  - 72% of its programs use pywraplp, and 45% of all its rows are API errors. Top errors (rows):
    - `MPSolver::MakeRowConstraint` overload: 152
    - `.Value()` on a sum expression (`SumArray.Value`): 80
    - `Constraint.SetCoefficient` with a non-number: 53
    - `Objective.Minimize`: 47
    - `Objective_SetCoefficient`: 34
    - `from ortools.constraint_solver import pywraplp`: 16
  - In cvxpy: `from cvxpy import ones` (43), `sum_entries` (31), non-DCP expressions (56).
  - Also 27 syntax errors and 55 KeyError / IndexError crashes in its own code.
- **gpt-oss-20b: few name errors, mostly expressiveness rules.**
  - `SumArray.Value`: 42
  - var * var in pywraplp: 35
  - float coefficients in CP-SAT: 30
  - 139 rows (7%) print 'No Best Solution' when the gold has an optimum; this is the largest C share of the 3 models.
- **Qwen3-32B-AWQ: environment and modelling-rule errors.**
  - It imports `pulp`, which is not in the sandbox: 68 rows (11% of OptiBench).
  - non-DCP cvxpy: 36; var * var in pywraplp: 28; strict `<`/`>` in pywraplp: 16.
  - 6 of its 30 sampled E-other rows are scipy `linprog` calls that pass ">=" rows as `A_ub` without negating them. This is a silent API misuse: the program runs and prints 0 or a wrong value.

## What the paired formx / formxt row fixes (share of failing rows that become correct; results/fixes.md)
| model | A | C | E | X | baseline: F stays correct |
|---|---|---|---|---|---|
| Qwen3-8B formx / formxt | 44% / 61% | 31% / 59% | 37% / 57% | 30% / 52% | 85% / 91% |
| gpt-oss-20b | 46% / 60% | 29% / 35% | 28% / 40% | 48% / 67% | 90% / 92% |
| Qwen3-32B-AWQ | 52% / 65% | 48% / 59% | 45% / 55% | 43% / 71% | 92% / 93% |

- B (environment) rows are fixed at 25-47% (formx). In those rows the formx program switches library in 88-100% of cases.
- Overall, formx uses a different library than the failing no-example program in 28-43% of A rows.

## E-other read by the executor (an LLM; 30 per model, random.Random(0); results/eother_labels.md, each with a quote)
| label | Qwen3-8B | gpt-oss-20b | Qwen3-32B-AWQ |
|---|---|---|---|
| wrong coefficient / data reading | 4 | 5 | 8 |
| missing constraint | 10 | 5 | 0 |
| misread question | 3 | 4 | 7 |
| wrong objective | 7 | 4 | 2 |
| wrong variable domain | 1 | 1 | 2 |
| silent API misuse (added label) | 2 | 0 | 6 |
| gold questionable / unclear / other (added labels) | 3 | 11 | 5 |

**Notes on the labels:**
- The 2 Qwen3-8B silent API misuses create a new `solver.Constraint(...)` for each coefficient, which splits one resource row into one-variable rows.
- Qwen3-8B "missing constraint" is mainly the facility-location link between flow and opening (4 of 10).
- Ratio objectives (cost per energy, average per team) are coded as plain sums in 5 rows.
- Labels on rows whose code was cut at 1,100 characters are marked low confidence.

## Milestones
- [x] code: code/classify.py (static, selftest 13/13), rerun.py + rerun_lane.sh + submit_cpu.sh (CPU re-run), tables.py, labels_table.py
- [x] sanity: the unchanged re-run reproduces the stored value 5/5 (smoke) and 779/779 (full)
- [x] run: E-0231-rerun (Slurm 1740019, CPU, done rc 0, 135 s)
- [x] done (no score.py / verdict: descriptive prereg, no decision rule; brief says finish with status done)

## Calls
- 2026-12-06 exec_1 · classified the stored CHEAP-N rows, ran the CPU re-run of 779 wrong-value programs, built the tables, and labelled 90 E-other rows · files changed: experiments/E-0231/{report.md, jobs.jsonl, code/*, results/*} only

## Deviations from the prereg
- **Category X added** (crash in own code: KeyError, IndexError, syntax, NameError of an own variable). The registered list had no slot for these. 174 rows.
- **Category A has an extra subtype, "modelling rule":** cvxpy non-DCP; var*var, strict or boolean use of a linear expression in pywraplp / CP-SAT; float coefficients in CP-SAT. 352 rows. It is reported separately, so it can be moved out of A.
- **E-other labels:** the reading added "silent API misuse", "gold questionable", "heuristic solve", "output truncated" and "unclear".
- **Smoke and full re-run ran in one Slurm job,** gated on a smoke check of at least 4 of 5 reproduced values. After the run, only API-key strings in classify.py changed; the E rows fed to the re-run are byte-identical (checked with cmp). Hashes are in results/smoke/smoke.md.
- **Integrality and sense are auto-checked only by a one-token swap:**
  - pywraplp IntVar/BoolVar/NumVar; cvxpy integer=True
  - Maximize/Minimize names; scipy is excluded from the flip
  - Rows that cannot be swapped stay "integrality? (static)" or E-other.
- **"Constant offset" is a candidate label only:** |pred - gold| equals a number written in the problem.

## Problems / what a fix round needs
- The analysis covers no Qwen3-32B-AWQ BWOR / LogiOR / optc rows, only MAMO seed 1, and optc seeds 1-2 for Qwen3-8B and gpt-oss-20b. Re-run `code/classify.py` then `code/tables.py` once the E-0230 N files are complete.
- Stored stderr is only the last 300 characters, so some API keys are coarse. Example: `call: pybind overload` (14 CP-SAT rows).

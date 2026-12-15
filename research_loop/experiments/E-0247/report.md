status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0247 · tool fact extractor v2 (CPU, stored failures)

**gate: pass, per Nemotron task verified-informative v1 -> v2: optibench 4.7 -> 84.6 (+79.9), mamo 80.9 -> 81.7 (+0.8), bwor 4.6 -> 76.9 (+72.3), logior 4.4 -> 83.3 (+78.8), optc 14.1 -> 84.8 (+70.8); 4 of 5 tasks >= +20 pt; 0 of 40 cells lose (0 rows lost anywhere).**
The gate also passes for the prereg's literal overload source (v2off; see Deviations). Nemotron's gain comes from import facts, so the overload deviation does not affect the gate.
E-0248 can use `code/feedback_v2.py` (`set_version("v2")`, index `results/module_index.json.gz` via $FB_V2_INDEX default).

## Milestones
- [x] code written: code/feedback_v1.py (unedited copy of E-0239/code/feedback.py; cmp-identical), code/feedback_v2.py (drop-in: same function names, `set_version("v1"|"v2")`, `set_overloads("dispatcher"|"off")`; v1 mode delegates every call to feedback_v1), code/rules.py, collect.py, extract.py, verify.py, tok.py, analyze.py, xpkg.py, selftest_v2.py, pipeline.sh, cpu.sbatch, finalize.sh. Copies from E-0245: common.py (2 marked changes: feedback = feedback_v1 alias, DATA from $POC_DATA), e0232_build.py, e0228/, e0231/ (unchanged).
- [x] sanity (prereg): v1 re-rendered from stored fb_meta == stored fact text: 50/50 for each of the 8 models; also on every row: 15,609/15,609 (results/sanity.md). Added: v2's v1 fields (v2 symbols minus the v2-only keys) == stored v1 symbols: 96.9-100% per cell (info_v1_v2.md "Reproduction"). The rest are rows where the stored prompt shows only the last 1,500 stderr chars.
- [x] smoke E-0247-smoke2 (Slurm CPU job 1749630, exit 0; 60 rows): per_unit.jsonl written; score.py runs (results/smoke/smoke.md). Smoke 1 found a sandbox state leak that would have inflated v2, fixed before smoke 2 (below).
- [x] full run E-0247-full1 (Slurm CPU job 1749640, exit 0, 265 s incl. image cleanup; 15,609 rows, 1,416 distinct symbol-query lists, 0 introspection failures).
- [x] done: finalize.sh ok (per_unit 46,827 = 3 x 15,609); verdict.json written by score.py (verdict "none": the prereg has no `predictions` block; lock_ok true, prereg sha256 b42c98ad...). The registered gate is computed in code/analyze.py (results/metrics.json "gate").

Code hash (find code -type f | sort | xargs sha256sum | sha256sum): ea02c464a940b8d6880358e15d6b57c53303af903f271c1ff531023789d02f0a. That is the full-run hash 6249faf2... plus code/xpkg.py, a report-only script added after the run that reads results only.

## What was run
- Rows: every CHEAP visible failure of category A or B (E-0231 classifier, E-0245 loading and filter, 3 seeds) for 8 models x 5 tasks, with the FB-1 repair row's delivered fact. v1 = the stored delivered fact (fb_meta + prompt text). v2 = feedback_v2 run on the same program and stderr. These are parsed from the stored repair prompt; the stored CHEAP row keeps only 300 stderr chars.
- Sandbox: the Slurm project image, POC_PYTHON = /root/venvs/llm_algo_poc (same packages as gpu-server's e0232_sbx: no pulp / gurobipy). Solver list in the contract line = ortools, cvxpy, scipy, highspy, numpy.
- Module index (built once in the sandbox): 9,472 module paths from importlib.metadata files of all installed distributions, plus pkgutil.walk_packages over the 5 solver packages (759 modules imported; 5,928 exported names).
- Scoring (review 1): import failures are credited iff an import statement in the delivered text, run in a fresh sandbox process, binds the missing name N to an object whose final name is N. That object must also have every attribute the failing program uses on N that exists on any installed candidate. Other keys use E-0245's key-matched rule with v2's shown names and overloads re-checked. Each distinct fact is validated once in its own process and the verdict mapped to its rows: 1,207 import/names facts and 3 overload symbols.

## (a) Verified informative share, per task x model (paired over the same rows; 95% CI = bootstrap over rows, 2,000 resamples)

| task | model | rows | v1 % | v2 % | gain pt [95% CI] | rows won | rows lost |
|---|---|---|---|---|---|---|---|
| optibench | nemo4b | 557 | 4.7 | 84.6 | +79.9 [+76.5, +83.3] | 445 | 0 |
| optibench | gemma3b | 358 | 52.2 | 57.0 | +4.7 [+2.5, +7.0] | 17 | 0 |
| optibench | phi4mini | 354 | 9.0 | 31.4 | +22.3 [+18.1, +26.8] | 79 | 0 |
| optibench | llama8b | 287 | 49.5 | 65.5 | +16.0 [+12.2, +20.2] | 46 | 0 |
| optibench | granite8b | 481 | 74.4 | 74.6 | +0.2 [+0.0, +0.6] | 1 | 0 |
| optibench | q17b | 523 | 34.0 | 54.1 | +20.1 [+16.8, +23.5] | 105 | 0 |
| optibench | q4b | 381 | 70.6 | 72.2 | +1.6 [+0.5, +2.9] | 6 | 0 |
| optibench | q8b | 308 | 28.6 | 66.9 | +38.3 [+32.8, +44.2] | 118 | 0 |
| mamo | nemo4b | 1358 | 80.9 | 81.7 | +0.8 [+0.4, +1.3] | 11 | 0 |
| mamo | gemma3b | 364 | 51.6 | 92.0 | +40.4 [+35.4, +45.3] | 147 | 0 |
| mamo | phi4mini | 487 | 51.5 | 69.0 | +17.5 [+14.4, +21.1] | 85 | 0 |
| mamo | llama8b | 1363 | 59.9 | 61.9 | +2.0 [+1.3, +2.8] | 27 | 0 |
| mamo | granite8b | 703 | 91.5 | 91.5 | +0.0 [+0.0, +0.0] | 0 | 0 |
| mamo | q17b | 1711 | 89.0 | 89.8 | +0.9 [+0.5, +1.3] | 15 | 0 |
| mamo | q4b | 1247 | 96.1 | 96.2 | +0.2 [+0.0, +0.4] | 2 | 0 |
| mamo | q8b | 555 | 65.6 | 95.0 | +29.4 [+25.6, +33.2] | 163 | 0 |
| bwor | nemo4b | 195 | 4.6 | 76.9 | +72.3 [+66.2, +78.5] | 141 | 0 |
| bwor | gemma3b | 138 | 42.8 | 53.6 | +10.9 [+5.8, +15.9] | 15 | 0 |
| bwor | phi4mini | 185 | 4.3 | 19.5 | +15.1 [+10.3, +20.5] | 28 | 0 |
| bwor | llama8b | 130 | 63.1 | 73.8 | +10.8 [+6.2, +16.2] | 14 | 0 |
| bwor | granite8b | 152 | 65.8 | 65.8 | +0.0 [+0.0, +0.0] | 0 | 0 |
| bwor | q17b | 198 | 39.9 | 75.3 | +35.4 [+28.8, +41.9] | 70 | 0 |
| bwor | q4b | 146 | 72.6 | 76.0 | +3.4 [+0.7, +6.8] | 5 | 0 |
| bwor | q8b | 110 | 44.5 | 72.7 | +28.2 [+20.0, +36.4] | 31 | 0 |
| logior | nemo4b | 203 | 4.4 | 83.3 | +78.8 [+72.9, +84.2] | 160 | 0 |
| logior | gemma3b | 172 | 25.0 | 34.3 | +9.3 [+5.2, +14.0] | 16 | 0 |
| logior | phi4mini | 166 | 10.2 | 28.3 | +18.1 [+12.7, +24.1] | 30 | 0 |
| logior | llama8b | 172 | 58.7 | 65.7 | +7.0 [+3.5, +11.0] | 12 | 0 |
| logior | granite8b | 173 | 53.8 | 53.8 | +0.0 [+0.0, +0.0] | 0 | 0 |
| logior | q17b | 216 | 30.1 | 56.9 | +26.9 [+21.3, +32.9] | 58 | 0 |
| logior | q4b | 185 | 51.4 | 60.0 | +8.6 [+4.9, +12.4] | 16 | 0 |
| logior | q8b | 169 | 32.0 | 59.2 | +27.2 [+20.7, +34.3] | 46 | 0 |
| optc | nemo4b | 277 | 14.1 | 84.8 | +70.8 [+65.7, +76.2] | 196 | 0 |
| optc | gemma3b | 249 | 17.7 | 37.8 | +20.1 [+15.3, +24.9] | 50 | 0 |
| optc | phi4mini | 218 | 8.3 | 28.0 | +19.7 [+14.7, +25.7] | 43 | 0 |
| optc | llama8b | 217 | 41.0 | 50.2 | +9.2 [+5.5, +13.4] | 20 | 0 |
| optc | granite8b | 186 | 47.3 | 47.3 | +0.0 [+0.0, +0.0] | 0 | 0 |
| optc | q17b | 242 | 38.4 | 58.7 | +20.2 [+15.7, +25.2] | 49 | 0 |
| optc | q4b | 261 | 30.3 | 37.9 | +7.7 [+4.6, +11.1] | 20 | 0 |
| optc | q8b | 212 | 36.3 | 46.7 | +10.4 [+6.6, +14.2] | 22 | 0 |

Historical E-0245 rule (primary / key-matched), same rows: v2 = v1 in all 40 cells (e.g. nemo4b optibench 11.5 / 4.8 both versions). The historical rule cannot score import paths or overloads, which is what review 1 issue 1 predicted. Table: results/info_v1_v2.md.

By failure type, all tasks pooled within a model (verified %, v1 -> v2; per task x model x type: info_v1_v2.md "By failure type"):

| model | import (n) | attribute (n) | signature (n) | other (n) |
|---|---|---|---|---|
| nemo4b | 0 -> 89 (1061) | 99 -> 99 (1001) | 39 -> 41 (479) | 8 -> 8 (49) |
| gemma3b | 0 -> 29 (279) | 73 -> 73 (513) | 27 -> 75 (343) | 38 -> 38 (146) |
| phi4mini | 0 -> 26 (870) | 98 -> 98 (232) | 24 -> 40 (238) | 61 -> 61 (70) |
| llama8b | 0 -> 59 (111) | 99 -> 99 (691) | 38 -> 43 (1206) | 55 -> 55 (161) |
| granite8b | 0 -> 0 (5) | 99 -> 99 (1183) | 31 -> 31 (294) | 7 -> 7 (213) |
| q17b | 0 -> 51 (542) | 95 -> 95 (1366) | 67 -> 69 (929) | 25 -> 25 (53) |
| q4b | 0 -> 16 (266) | 99 -> 99 (1708) | 20 -> 23 (185) | 33 -> 33 (61) |
| q8b | 0 -> 84 (128) | 98 -> 98 (504) | 9 -> 61 (522) | 46 -> 46 (200) |

- Where v2 adds nothing: attribute facts were already credited under v1 (the top-5 ranking keeps them credited). "Other" keys (DCP errors, operator errors, SystemError) are unchanged by design. Import failures stay uncredited where no installed module carries the name: `from ortools.linear_solver.pywraplp import LpProblem` (482 rows, a PuLP name), `library absent (pulp)` (226), `library absent (or_tools)` (105), `import ortools.sat.python_sat` (93), `pywraplbp` typo (53), `Pywraplp` case (35), gurobipy (30).
- Signature gains come almost only from `ortools C++ signature (MPSolver::MakeRowConstraint)`: q8b 273 rows and gemma3b 163 rows go 0 -> 100. These depend on the dispatcher deviation; v2off shows 0 there.

## (b) Correctness (results/correctness.md, audit_sample.md, read30.md, import_xpkg.md)
- Import facts: 1,744 of 3,262 import-failure rows get an import statement in v2 (v1: 0). 1,743 bind the intended object; 522 of 523 distinct facts pass. The failing one: `cp` -> `from cvxpy.expressions.expression import cp`, which binds cvxpy. It was still shown to the model, since v2's own check only requires that the name binds.
- "Closest public names" facts: 684 of 684 distinct facts list only names that exist on their owner.
- Overloads: 10 distinct generic-signature symbols. **0 of 10 docstrings contain a typed prototype.** The 3 with dispatcher prototypes show 4 + 2 + 4 accepted forms (pywraplp Solver.Constraint 4/4, Solver.Solve 2/2, pywrapcp Solver.IntVar 4 of 6, capped at 4). pywrapcp Solver.Solve: all 6 forms rejected ("no value for type DecisionBuilder *"), so none are shown. All 3 symbols are identical on a fresh re-run.
- 200-fact audit sample (report only; changed facts, stratified per model x key, Random(0)): 200 drawn, 197 with a checkable change, 197 pass the automated check.
- Executor reading of 30 sampled facts (results/read30.md; the reader is the Claude executor, an LLM): useful 13, neutral 14 (correct, but no real replacement exists in either list), **loses 2**, **misleading 1**. The losses are cases where top-5 difflib drops the real fix that v1's full list showed: Objective.SetSense loses SetMinimization/SetOptimizationDirection, and Objective.Add loses SetCoefficient. The misleading one: `import ortools.math` -> "from scipy._lib.cobyqa.utils import math"; the index has no stdlib.
- Cross-package import facts (verified by binding but outside the package the failing import named): 73 of 1,743 credited import rows. Examples: `import ortools.model` -> `from cffi import model; from openai.types import model`, and `...import solver` -> `from fontTools.varLib.instancer import solver`. Most are q8b optibench (42; mostly `from cvxpy import ones` -> `from numpy import ones`). Nemotron: 1 of 941, so the gate is unaffected.

## (c) Length of the fact block (results/length.md; model's own tokenizer, header + symbol text; mean / p95)
- v2 is shorter in most cells because the full public-name list becomes the top 5. Examples: nemo4b mamo 133/238 -> 59/107 tokens; granite8b optibench 166/252 -> 73/181; q4b mamo 101/191 -> 60/65.
- v2 is longer where import paths or overload lines are added: nemo4b optibench 46/219 -> 56/150, bwor 31/36 -> 43/48, logior 36/77 -> 48/65. It is also longer where overload forms are added: gemma3b mamo 143/226 -> 157/295 and q8b mamo 101/164 -> 121/269, because v2 keeps v1's docstring after the forms. Max v2 p95 is 319 tokens (llama8b optibench).
- phi4mini: no local tokenizer under /SSD/huggingface (microsoft/Phi-4-mini-instruct absent), so only characters are reported (e.g. optibench 424/675 -> 257/366 chars). This is a gap.

## Breakdown and outputs
- score.py per-level table: none. The prereg has no predictions rows, so score.py reports no checks (verdict.json). The per-level breakdown is in results/info_v1_v2.md, by task x model, failure type, category A/B and top keys. per_unit.jsonl carries by {task, model, ftype, cat} for v1 / v2 / v2off.
- Outputs: results/outputs.jsonl (one line per row: key, failure type, verified flags v1/v2/v2off, historical flags, chars, tokens, symbol kinds, verify verdicts, fact ids, FB-1 fix), results/facts.jsonl.gz (fact texts), rows / v2 / verify .jsonl.gz. Signals: no generation in this experiment (no logits). The recorded signals are verifier verdicts and token counts.
- Examples (quoted from outputs):
  - v2 win, import (nemo4b optibench-0 s1, `import pywraplp: ModuleNotFoundError`, 938 such rows in E-0245): v1 "- pywraplp: unresolved (not importable)" (26 tok) -> v2 "- pywraplp: unresolved (not importable). pywraplp is importable as: from ortools.linear_solver import pywraplp" (48 tok); binding verified.
  - v2 win, overloads (gemma3b mamo, `ortools C++ signature (MPSolver::MakeRowConstraint)`): v1 "signature (self, *args) / doc: *Overload 1:* Creates a linear constraint with given bounds. ..." -> v2 adds "overloads accepted in this environment: Constraint(double, double): Creates a linear constraint with given bounds. ... / Constraint(): ... / Constraint(double, double, std::string const &): ... / Constraint(std::string const &): ...". Each form was called on a SCIP solver with typed arguments in the sandbox.
  - v2 no gain (nemo4b optibench-51 s3, `library absent (pulp)`): v1 = v2 = "- pulp: unresolved (not importable)" (22 tok); no installed module named pulp.
  - v2 credited but questionable (nemo4b optibench-387 s3, `from cvxpy import optimize: ImportError`): v2 "...optimize is importable as: from scipy import optimize; from fontTools.otlLib import optimize; ..." (89 tok vs v1 281). Credited because `from scipy import optimize` binds a module named optimize; the fontTools path is noise.
  - v2 loses information (read30 #1, Objective.SetSense): v1 listed SetMinimization / SetMaximization / SetOptimizationDirection; v2 top-5 "SetOffset, SetCoefficient, Offset, offset, GetCoefficient". It is still credited under the rule (non-existence + names).

## Deviations from the prereg
1. **Overload source.** Registered: overloads "from the object's docstring (SWIG puts Overload 1/2/... C++ prototypes there) or from the wrapper module source". In this environment (ortools 9.15) the docstrings carry "*Overload k:*" prose only (0 of 10 generic symbols have a typed prototype). The wrapper source is `return _pywraplp.Solver_Constraint(self, *args)`. Under the literal source, no shown form can be validated (review 1 issue 2), so none is shown. **Ran:** v2 reads the prototypes from the SWIG dispatcher's own TypeError, raised by calling the low-level wrapper with no arguments. This is library text, deterministic, and involves no hand-written per-symbol text. The docstring prose line is paired with each form when the counts match. v2off = the literal variant (no overloads). Both are reported. **Effect on the gate:** none (v2off: Nemotron +79.7 / +0.0 / +72.3 / +78.8 / +70.8, no cell loses: pass). It changes signature-key gains for gemma3b and q8b (MakeRowConstraint 0 -> 100 only under v2).
2. **Import binding rule details (review 1 left these open).** The intended object is defined as: final name == N, and it has every attribute the program uses on N that exists on some installed candidate. When the program uses no attribute on N, any module or object named N passes. This is why cross-package facts pass (73 rows; listed above).
3. **Sample audit.** The prereg's original arity check on a dummy solver is superseded by review 1 (every shown form is probed at generation and every distinct fact validated). The 200-sample audit reports those verdicts for the sample (report only), plus 30 readings.
4. **Batching.** Smoke 1 introspected many rows' queries in one sandbox process. A prior query's import then made `dir(ortools.linear_solver)` list submodules, so v1's "Public names: (none)" became "python, pywraplp" (an artifact). Production runs one failure per call, so the full run uses one sandbox process per distinct row query list and one per verified fact.
5. Tokens for phi4mini: not measured (no local tokenizer); characters only.

## Problems / what a fix round needs
- v2 import facts are not restricted to the failing package or the stdlib. Generic names (model, solver, math, optimize) get paths from unrelated distributions (cffi, openai, fontTools, scipy private modules); 73 rows. The v2 check also shows the rare `cp` -> cvxpy alias fact (binds the name, wrong object). Restricting candidates to the solver packages plus the stdlib, or preferring the failing import's top package, would remove these. Changing that now would be a new rule.
- Top-5 difflib can drop the real replacement that v1's full list carried (2 of 30 read). The registered rule cannot see this because it credits any non-existence + names.
- v2 keeps v1's docstring after the overload lines (+14 to +20 mean tokens where shown).
- E-0248 note: on stored data, v2 changes the delivered text but not v1's symbol selection (reproduction 96.9-100%).

## Calls
- 2026-12-07 · exec_1: implemented and ran E-0247 end to end (smoke1 with a state-leak finding, smoke2, full1; finalize; score) · files: experiments/E-0247/{report.md, jobs.jsonl, verdict.json, code/*, results/*} only; nothing outside E-0247 changed.

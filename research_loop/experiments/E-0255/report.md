status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0255 · Why STORM-4B and PEARL-4B are wrong, per task (descriptive, CPU)

## Milestones
- [x] code written: code/fail255.py (rows, categories, trajectory, cross-seed, trace self-check, tables), code/extra255.py (per-seed,
  logprobs, overlaps), code/read255.py (reading list), code/finalize.sh. Stored rows only; nothing generated; no job launched.
- [x] sanity test: E-0235 STORM and E-0240 PEARL stored cells reproduced exactly, 10/10 cells (accuracy tol 1e-9, category counts exact):
  results/sanity.txt "ALL OK".
- [x] smoke (--limit 2) through the production scorer: score.py verdict "none", only problem "no ```predictions block" (descriptive
  prereg; no win / kill rows). Re-smoked after each code change (3 times); final code hash
  21c82ec8e6645142acbd2a02f586c69ce8e48093d7715aa2e977119724a2ec92 (results/smoke/smoke.md).
- [x] full run (foreground, ~10 s): finalize.sh -> 8,446 rows (STORM 3,480, PEARL 3,480, E-0253 STORM-NP 1,449, NP+R 37) ->
  results/{rows, per_unit, outputs, sample}.jsonl, fail.md, extra.md, read_rows.md, finalize.done; verdict.json (verdict none, lock_ok true).
- [x] reading: results/read.md (200 rows, 20 per task x model; LLM reader = this executor) + results/read_rows.md (quotes).

## Main facts (per task; STORM = E-0235 3 seeds, PEARL = E-0240 3 seeds; rows = problem x seed)

### STORM-4B (wrong rows: optibench 144/606, mamo 119/1,968, bwor 116/246, logior 137/276, optc 159/384)
| fact | optibench | mamo | bwor | logior | optc |
|---|---|---|---|---|---|
| E (wrong boxed number) / D (no boxed number) | 137 / 7 | 91 / 28 | 114 / 2 | 136 / 1 | 154 / 5 |
| E sub-label: sense / scale / integrality (static) / other (formulation) | 0/0/12/125 | 0/5/11/75 | 0/1/8/105 | 0/0/8/128 | 0/0/4/150 |
| gold printed by some tool output, final answer wrong | 35 | 33 | 15 | 5 | 18 |
| wrong number printed by NO tool (model's own number), of wrong rows with a number | 27/137 | 29/91 | 22/114 | 43/136 | 76/154 |
| (right rows: answer printed by a tool) | 95% | 99% | 88% | 91% | 88% |
| placeholder values (1234.37, 1234.56, 123456, ...) | 0 | 0 | 5 | 5 | 19 |
| answered although the last tool call failed (re / tle) | 9 | 1 | 6 | 14 | 29 |
| D rows ending in a self-written ```output block (no box) | 2 of 7 | 21 of 28 | 1 of 2 | 1 of 1 | 1 of 5 |
| wrong rows with >= 1 failed tool call [right] | 20% [7%] | 11% [2%] | 18% [5%] | 27% [17%] | 34% [20%] |
| mean tool turns wrong [right] | 1.59 [1.35] | 1.55 [1.32] | 1.65 [1.19] | 1.81 [1.53] | 2.06 [1.71] |
| problems wrong on 3/3 seeds; share of wrong rows from them | 39; 81% | 11; 28% | 32; 83% | 35; 77% | 32; 60% |
| in+out tokens per row wrong [right] | 27.5k [17.3k] | 23.8k [17.9k] | 42.9k [28.2k] | 45.0k [32.2k] | 53.0k [39.2k] |
Length cuts: 1 wrong row in total (bwor). Most frequent failed-call types: pulp "Non-constant expressions cannot be multiplied"
(optibench 44, logior 19, optc 68 failed calls), NameError (missing `import pulp` in a later cell: 7-18 per task), KeyError / IndexError (bwor).
Of the 33 mamo "gold printed then lost" rows, 25 have no boxed answer (the text ends in a self-written ```output block).

### PEARL-4B (wrong rows: optibench 165/606, mamo 195/1,968, bwor 132/246, logior 140/276, optc 259/384)
| fact | optibench | mamo | bwor | logior | optc |
|---|---|---|---|---|---|
| stored categories A / B / C / D / E / X (E-0240) | 4/0/111/29/19/2 | 12/0/53/20/103/7 | 9/3/60/39/17/4 | 17/3/50/47/21/2 | 36/3/75/108/30/7 |
| C and E after the regex fix (below) | C 1, E 129 | C 1, E 155 | C 4, E 73 | C 0, E 71 | C 13, E 92 |
| E sub-labels (fixed, rows with an answer): integrality / scale / NBS printed / other | 9/1/1/119 | 21/12/1/122 | 4/3/4/66 | 2/1/0/68 | 7/1/13/84 |
| wrong rows that hit the 8-tool-turn cap without an answer [right rows at 8 turns] | 5 [0] | 18 [0] | 25 [0] | 23 [0] | 84 [0] |
| wrong rows with >= 1 failed tool call [right] | 22% [10%] | 29% [6%] | 61% [21%] | 64% [18%] | 75% [37%] |
| answer printed by a tool (wrong rows with a number) [right] | 95% [99%] | 98% [97%] | 75% [88%] | 66% [87%] | 66% [65%] |
| gold printed by some tool output, final answer wrong | 35 | 30 | 19 | 7 | 53 |
| mean tool turns wrong [right] | 1.96 [1.29] | 2.37 [1.29] | 3.62 [1.54] | 3.54 [1.43] | 4.73 [2.06] |
| problems wrong on 3/3 seeds; share of wrong rows from them | 39; 71% | 32; 49% | 32; 73% | 37; 79% | 58; 67% |
| in+out tokens per row wrong [right] | 12.7k [5.0k] | 13.5k [5.4k] | 33.2k [10.9k] | 38.3k [9.8k] | 48.3k [21.4k] |
Failed-call types over all failed calls of wrong rows (top): optc: Pyomo indexed-rule arity "takes 2 positional arguments but 5 were
given" 390, "No value for uninitialized VarData" 186, KeyError 91; bwor / logior / mamo: "No value for uninitialized" 123 / 99 / 113;
mamo AttributeError 64. Length cuts: logior 16, optc 16 wrong rows (0 right).

### Classifier bug found (affects stored C / E counts of E-0231-based tables)
E-0231 classify_ok flags "value printed for a non-optimal status" with `status[: =]+(?!optimal|0\b|4\b)`; `[: =]+` backtracks to ":" so
the lookahead sees " optimal" and "Status: optimal" MATCHES. All 330 PEARL rows with that subtype have no non-optimal status under a
non-backtracking regex; they are wrong values from optimal solves (E). The same function is used by the E-0235 / E-0240 / E-0238 /
E-0249 / E-0232 tables for every model whose stdout prints "Status: optimal" (STORM's own categories do not use it). Not corrected in
those experiments (read-only here); corrected column `cat_fix` in results/rows.jsonl, table fail.md (1b).

### Cross-model overlap of systematic errors (problems wrong on 3/3 seeds; extra.md)
optibench 29 of 39 / 39 shared; mamo 6 (STORM 11, PEARL 32); bwor 22 of 32 / 32; logior 29 (35 / 37); optc 24 (32 / 58). PEARL-3/3
problems that STORM solves on >= 1 seed: optibench 10, mamo 26, bwor 10, logior 8, optc 34; the reverse: 10, 5, 10, 6, 8.

### Self-check behaviour (E-0253 instrumented traces; arm NP = STORM no-think-prompted TIR, NOT the E-0235 FULL arm; partial shards, snapshot of 12-07)
Per row, consecutive programs identical after comment/whitespace normalisation ("re-run same") vs changed, wrong [right]: optibench 0.19 / 0.77
[0.17 / 0.37], mamo 0.17 / 0.65 [0.12 / 0.18], bwor 0.23 / 0.82 [0.20 / 0.61], logior 0.25 / 0.84 [0.16 / 0.88], optc 0.15 / 1.18 [0.09 / 0.91].
Out tokens after the first printed number, mean wrong [right]: 1,808 [1,053], 2,174 [1,050], 2,514 [1,592], 2,461 [1,624], 2,644 [2,175];
in+out after it: 12.1k [6.2k], 9.4k [5.1k], 20.4k [13.1k], 19.2k [13.7k], 16.7k [16.4k]. Final answer not among the first printed
output's numbers, wrong [right]: 4% [3%], 19% [1%], 31% [17%], 21% [6%], 22% [14%]. NP+R has 37 rows only (not read further).
Logprob signals (extra.md): median lp_mean and lp_min of wrong and right NP rows differ by <= 0.02 and <= 0.11 on every task (no separation seen).

## Facts a method could target (shares and counts only)
- STORM, wrong value from a solver run that the model reported faithfully (tool-printed answer, no placeholder, last call ok): the largest
  group in the read sample on all tasks (10/20, 9/20, 12/20, 13/20, 6/20); E "other (formulation)" = 125 / 75 / 105 / 128 / 150 rows; sense
  0 rows on every task; scale <= 5; static integrality 4-12.
- STORM, answer not printed by any tool: 27 / 29 / 22 / 43 / 76 wrong rows (20% / 32% / 19% / 32% / 49%), vs 1-12% of right rows.
  Placeholders 0 / 0 / 5 / 5 / 19; answered after a failed last call 9 / 1 / 6 / 14 / 29.
- STORM, gold value printed by a tool and then not boxed: 35 / 33 / 15 / 5 / 18 rows (mamo: 25 of them have no boxed answer at all).
- STORM, systematic: 60-83% of wrong rows come from problems wrong on all 3 seeds (mamo 28%).
- PEARL, no answer at the 8-turn cap: 5 / 18 / 25 / 23 / 84 wrong rows (0 right rows reach 8 turns); repeated Pyomo error types
  (indexed-rule arity, uninitialized variable values).
- PEARL, wrong values from optimal solves (E after the fix): 129 / 155 / 73 / 71 / 92 rows; integrality (static) 9 / 21 / 4 / 2 / 7 (mamo diet LPs).
- Tokens: wrong rows cost more than right rows on every task for both models (STORM 1.2-1.6x, PEARL 2.3-3.9x).

## Breakdown and outputs
- score.py: no predictions block (descriptive) -> no per-level checks; every table above and in results/fail.md / extra.md is per model x task;
  per-seed wrong counts in extra.md (STORM seeds differ by <= 9 wrong rows on every task, e.g. logior 48 / 40 / 49; PEARL optc 88 / 78 / 93).
- Recorded per unit and model: results/outputs.jsonl (answer, category, E sub-label, finish, in/out tokens, lp_mean / lp_min where E-0253
  stored them, quote of last tool output and text tail). STORM E-0235 and PEARL E-0240 rows carry no logprobs.
- Examples (results/read.md has more):
  - STORM loss, wrong quantity: optibench-453 s3 tool "Optimal price: 75 | Optimal revenue: 28125" (gold 28125) -> \boxed{75}.
  - STORM loss, override: mamo_complex-62 s3 tool "Optimal cost: 50.0" (= gold) -> \boxed{127}.
  - STORM loss, placeholder: optc-110 s1 pulp "Non-constant expressions cannot be multiplied" -> \boxed{1234.37}.
  - STORM win contrast: bwor-BWOR-017 s1 tool "Optimal profit: 300.0" -> "the code prints: Optimal profit: 300.0 ... \boxed{300}" (gold 300).
  - PEARL loss, cap: optc-41 s1, 8 turns, last "TypeError: sequence_rule() takes 2 positional arguments but 5 were given", no answer.
  - PEARL loss, LP: mamo_complex-10 s3 "Optimal cost = 17.398" (gold 18).
  - PEARL win contrast: bwor-BWOR-013 s1 "Status: optimal | Total profit = 67.5" -> 67.5 (gold 67.5).
  - E-0253 NP trace optc-8 s1 (gold 1062): "Wait, that's a very low number" -> identical program re-run -> 736 -> \boxed{736}; lp_mean / lp_min
    are not separated by correctness (table above).

## Deviations from the prereg
- E-0253 FULL traces do not exist (E-0253 re-used E-0235's stored FULL rows; its instrumented arms are NP and NP+R). Measure (3) is
  computed on NP / NP+R, a different prompt (no-think prefix) from E-0235 STORM; it does not describe the FULL arm. E-0253 was still
  writing rows (1,449 NP rows read at finalize; 1,404 at first run), so (3) is a snapshot.
- E sub-labels: no re-run (STORM E-0235 rows store no program code); integrality is a static proxy (|answer - gold| <= 25% of |gold| and
  exactly one of the two integral); "NBS printed" for STORM = boxed "No Best Solution" (0 rows).
- STORM "gold printed by a tool" reads only the stored last 300 chars per output (lower bound), and a number equal to gold may be a
  non-objective quantity.
- Added (not registered): corrected category (cat_fix), answer provenance, placeholder values, tool-error types, 3/3 overlap.

## Problems / what a fix round needs
- The E-0231 classify_ok status regex bug (above) shifts C -> E for every model printing "Status: optimal" in prior tables (E-0235 /
  E-0240 / E-0238 / E-0249 / E-0232 lineage). Fix: `status[: =]+(?![: =])(?!optimal|0\b|4\b)`; re-run those builders (PI decision).

## Calls
- 2026-12-07 exec_1: wrote code/{fail255.py, extra255.py, read255.py, finalize.sh}; sanity, 3 smokes, full run, reading; status done.
  Files changed: only under experiments/E-0255/ (report.md, code/*, results/*, verdict.json). No job, no GPU; jobs.jsonl not created (no jobs).

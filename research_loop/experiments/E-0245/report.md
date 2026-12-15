status: done

# Report E-0245 · why non-Qwen small models do not repair with the facts (descriptive; stored rows, CPU only)

## Milestones
- [x] code: code/common.py (loading, E-0244 filter and failure_key), sanity.py, analyze.py, finalize.sh, job.sbatch (+ copied feedback.py, e0232_build.py, e0228/build.py, e0231/classify.py, unchanged)
- [x] sanity: 70 cell checks (5 non-Qwen + 3 Qwen3 models; every published row): CHEAP visible-failure counts and FB-1 / SD-1 / SYM-C-1 / RESAMPLE-1 fix % equal table_e0244 / e0242 / e0239 in every cell (0 mismatches, tolerance 0; results/smoke/sanity.md)
- [x] score.py / per_unit.jsonl: not applicable (prereg has no decision rule or predictions block); smoke.md holds code hash 1d1413151f9cfd9518a35d285befad85e81ce657fd9c63820b27bddba3d8d9be
- [x] full run: Slurm CPU job E-0245-analysis3 (id in jobs.jsonl), exit 0; results/finalize.done

Code hash (find code -type f | sort | xargs sha256sum | sha256sum): 1d1413151f9cfd9518a35d285befad85e81ce657fd9c63820b27bddba3d8d9be

## Files
results/chain.md (a, c; every arm, three views), results/fact_info.md (b, top-10 keys per model), results/examples.md, results/outputs.jsonl.gz (one line per failure x arm: outcome, error key, tokens, finish, last line, fact kinds), results/smoke/sanity.md.

## Method facts
- Rows: stored raw rows. The fact text is the stored repair-row `fb_meta.symbols` (what the prompt carried), rendered with feedback.symbol_text; not re-rendered.
- Failure = CHEAP row with no answer under the contract (visible). 3 seeds counted as separate rows; no problem was dropped (0 incomplete problems).
- (a) precedence: correct > empty/no code > near-identical to CHEAP (normalized text, difflib ratio >= 0.95) > same error key > different category > runs-but-wrong (E). Error key: A = failing call + error class, D = contract form, B/C/X = E-0231 subtype + error class (from the stored last 300 stderr chars).
- (b) informative = some delivered symbol has named parameters, a zero-argument signature, or "does not exist" + real names. Uninformative = only `(self, *args)` / `(*args, **kwargs)`, no signature, unresolved, or no symbol at all. Added (not in the prereg): a key-matched variant that requires the symbol to be the failing call (fact_info.md).
- Measured: Qwen3-1.7B/4B/8B are the contrast rows. No pooled numbers.

## (a) FB-1 repair outcome on CHEAP visible failures (% of rows; n = failures)

| model | task | n | correct | near-identical | same error | other error (A-D/X) | runs, wrong |
|---|---|---|---|---|---|---|---|
| gemma3b | optibench | 385 | 1 | 87 | 8 | 3 | 1 |
| phi4mini | optibench | 542 | 0 | 67 | 13 | 20 | 1 |
| llama8b | optibench | 438 | 2 | 25 | 24 | 43 | 6 |
| granite8b | optibench | 503 | 25 | 44 | 7 | 20 | 4 |
| nemo4b | optibench | 585 | 8 | 8 | 6 | 72 | 6 |
| q17b | optibench | 601 | 0 | 54 | 18 | 28 | 0 |
| q4b | optibench | 435 | 21 | 40 | 9 | 24 | 6 |
| q8b | optibench | 372 | 30 | 38 | 11 | 16 | 4 |
| gemma3b | mamo | 639 | 8 | 85 | 2 | 3 | 2 |
| phi4mini | mamo | 1751 | 2 | 79 | 9 | 10 | 0 |
| llama8b | mamo | 1757 | 6 | 46 | 18 | 30 | 1 |
| granite8b | mamo | 753 | 39 | 52 | 2 | 6 | 2 |
| nemo4b | mamo | 1516 | 13 | 51 | 7 | 28 | 2 |
| q17b | mamo | 1954 | 0 | 77 | 10 | 13 | 0 |
| q4b | mamo | 1380 | 41 | 35 | 4 | 17 | 3 |
| q8b | mamo | 908 | 55 | 23 | 6 | 14 | 2 |
| gemma3b | bwor | 164 | 0 | 84 | 10 | 6 | 1 |
| phi4mini | bwor | 245 | 0 | 64 | 17 | 18 | 0 |
| llama8b | bwor | 201 | 0 | 31 | 27 | 39 | 2 |
| granite8b | bwor | 186 | 3 | 44 | 10 | 37 | 6 |
| nemo4b | bwor | 227 | 3 | 6 | 7 | 76 | 8 |
| q17b | bwor | 244 | 0 | 48 | 25 | 27 | 0 |
| q4b | bwor | 201 | 4 | 35 | 12 | 40 | 9 |
| q8b | bwor | 162 | 10 | 42 | 16 | 23 | 9 |
| gemma3b | logior | 222 | 0 | 80 | 13 | 6 | 1 |
| phi4mini | logior | 270 | 0 | 53 | 21 | 25 | 0 |
| llama8b | logior | 248 | 0 | 26 | 21 | 50 | 3 |
| granite8b | logior | 225 | 5 | 51 | 13 | 27 | 4 |
| nemo4b | logior | 243 | 1 | 8 | 14 | 73 | 5 |
| q17b | logior | 275 | 0 | 44 | 24 | 32 | 0 |
| q4b | logior | 250 | 5 | 46 | 17 | 30 | 2 |
| q8b | logior | 216 | 4 | 46 | 19 | 28 | 4 |
| gemma3b | optc | 310 | 0 | 86 | 10 | 3 | 1 |
| phi4mini | optc | 372 | 0 | 54 | 22 | 23 | 1 |
| llama8b | optc | 358 | 0 | 41 | 23 | 35 | 1 |
| granite8b | optc | 280 | 8 | 54 | 11 | 22 | 5 |
| nemo4b | optc | 347 | 1 | 17 | 14 | 63 | 4 |
| q17b | optc | 383 | 0 | 43 | 27 | 30 | 0 |
| q4b | optc | 351 | 2 | 58 | 9 | 30 | 2 |
| q8b | optc | 293 | 8 | 53 | 10 | 24 | 5 |

## (b) category-A failures under FB-1: share with an uninformative fact; FB-1 fix % when informative / uninformative

| model | task | A rows | uninformative % | fix, informative (n) | fix, uninformative (n) |
|---|---|---|---|---|---|
| gemma3b | optibench | 338 | 23 | 1% (259) | 0% (79) |
| phi4mini | optibench | 347 | 8 | 0% (320) | 4% (27) |
| llama8b | optibench | 283 | 29 | 2% (200) | 1% (83) |
| granite8b | optibench | 479 | 5 | 27% (456) | 13% (23) |
| nemo4b | optibench | 512 | 88 | 2% (64) | 9% (448) |
| q17b | optibench | 512 | 59 | 0% (208) | 0% (304) |
| q4b | optibench | 374 | 9 | 19% (342) | 9% (32) |
| q8b | optibench | 306 | 21 | 26% (243) | 21% (63) |
| gemma3b | mamo | 364 | 45 | 4% (202) | 1% (162) |
| phi4mini | mamo | 486 | 34 | 4% (323) | 2% (163) |
| llama8b | mamo | 1333 | 38 | 3% (832) | 13% (501) |
| granite8b | mamo | 703 | 7 | 42% (656) | 15% (47) |
| nemo4b | mamo | 1358 | 18 | 11% (1117) | 21% (241) |
| q17b | mamo | 1709 | 10 | 0% (1543) | 0% (166) |
| q4b | mamo | 1247 | 3 | 44% (1209) | 24% (38) |
| q8b | mamo | 555 | 34 | 59% (368) | 29% (187) |
| gemma3b | bwor | 121 | 41 | 0% (71) | 0% (50) |
| phi4mini | bwor | 181 | 3 | 0% (175) | 0% (6) |
| llama8b | bwor | 130 | 32 | 0% (88) | 0% (42) |
| granite8b | bwor | 152 | 25 | 4% (114) | 3% (38) |
| nemo4b | bwor | 153 | 93 | 0% (10) | 2% (143) |
| q17b | bwor | 193 | 58 | 0% (82) | 0% (111) |
| q4b | bwor | 144 | 19 | 5% (117) | 0% (27) |
| q8b | bwor | 106 | 42 | 8% (61) | 9% (45) |
| gemma3b | logior | 119 | 46 | 0% (64) | 0% (55) |
| phi4mini | logior | 165 | 8 | 1% (152) | 0% (13) |
| llama8b | logior | 170 | 31 | 0% (118) | 0% (52) |
| granite8b | logior | 173 | 28 | 6% (124) | 2% (49) |
| nemo4b | logior | 180 | 92 | 0% (15) | 1% (165) |
| q17b | logior | 215 | 67 | 0% (70) | 0% (145) |
| q4b | logior | 184 | 38 | 7% (114) | 0% (70) |
| q8b | logior | 168 | 56 | 1% (74) | 0% (94) |
| gemma3b | optc | 144 | 55 | 0% (65) | 0% (79) |
| phi4mini | optc | 217 | 8 | 0% (200) | 0% (17) |
| llama8b | optc | 213 | 46 | 0% (116) | 0% (97) |
| granite8b | optc | 185 | 39 | 9% (113) | 3% (72) |
| nemo4b | optc | 268 | 81 | 0% (52) | 1% (216) |
| q17b | optc | 238 | 55 | 0% (106) | 0% (132) |
| q4b | optc | 257 | 64 | 1% (92) | 2% (165) |
| q8b | optc | 211 | 39 | 9% (129) | 4% (82) |

## (c) contract (D) failures: repair's last stdout line identical to CHEAP's (D rows with a stored line; - = no D row)

| model | task | D rows | with a line | same last line % | FB-1 fix % |
|---|---|---|---|---|---|
| gemma3b | optibench | 1 | 1 | 0 | 0 |
| phi4mini | optibench | 122 | 122 | 54 | 0 |
| llama8b | optibench | 99 | 98 | 17 | 1 |
| granite8b | optibench | 2 | 2 | 50 | 0 |
| nemo4b | optibench | 1 | 0 | - | 0 |
| q17b | optibench | 39 | 39 | 77 | 0 |
| q4b | optibench | 41 | 35 | 31 | 39 |
| q8b | optibench | 54 | 53 | 15 | 57 |
| phi4mini | mamo | 978 | 978 | 82 | 0 |
| llama8b | mamo | 280 | 276 | 40 | 2 |
| nemo4b | mamo | 5 | 4 | 50 | 0 |
| q17b | mamo | 19 | 14 | 57 | 0 |
| q4b | mamo | 83 | 81 | 32 | 7 |
| q8b | mamo | 323 | 320 | 11 | 69 |
| gemma3b | bwor | 2 | 1 | 0 | 0 |
| phi4mini | bwor | 11 | 10 | 50 | 0 |
| llama8b | bwor | 40 | 39 | 36 | 0 |
| granite8b | bwor | 2 | 2 | 50 | 0 |
| nemo4b | bwor | 1 | 0 | - | 0 |
| q17b | bwor | 13 | 11 | 91 | 0 |
| q4b | bwor | 24 | 21 | 24 | 4 |
| q8b | bwor | 26 | 25 | 8 | 19 |
| phi4mini | logior | 12 | 11 | 36 | 0 |
| llama8b | logior | 20 | 17 | 12 | 0 |
| nemo4b | logior | 1 | 0 | - | 0 |
| q17b | logior | 13 | 9 | 67 | 0 |
| q4b | logior | 29 | 25 | 28 | 7 |
| q8b | logior | 23 | 18 | 17 | 30 |
| phi4mini | optc | 11 | 11 | 36 | 0 |
| llama8b | optc | 30 | 28 | 32 | 0 |
| granite8b | optc | 1 | 0 | - | 0 |
| nemo4b | optc | 6 | 1 | 100 | 0 |
| q17b | optc | 20 | 11 | 64 | 0 |
| q4b | optc | 24 | 23 | 30 | 4 |
| q8b | optc | 16 | 13 | 69 | 12 |

## Findings (read from the tables above and results/*.md)
1. **Near-identical repairs dominate the non-Qwen failures that the facts cannot fix.** FB-1 output is >= 95% similar to the CHEAP program in 80-87% of gemma-3-4b rows (all five tasks), 53-79% of phi4mini rows, 25-46% of llama8b rows; Qwen3-8B 23-53%. Normalized-exact unchanged programs: gemma 57-72% (mamo 72, optc 65, logior 61, bwor 57, optibench 66) vs Qwen3-8B 3-11%. For gemma, SD-1 and SYM-C-1 look the same (e.g. mamo 79% / 83% near-identical), so the unfixed rows are not caused by the fact text. Output was not length-truncated (0-5% finish=length) and never empty / no code (0 rows in any cell).
2. **H1 (error chain), per model.** Among rows that got past the original error (correct + new error + E), the share that is correct is low for phi4mini (optibench 1%, mamo 15%, bwor/logior/optc 0-1%), llama8b (3%, 16%, 1%, 0%, 0%), nemo4b (10%, 31%, 3%, 1%, 2%) and gemma (optibench 20%, mamo 60%, others 0%; past-n 11-20 on four tasks, 86 on mamo). For Qwen3-8B it is 59% (optibench), 78% (mamo), 24%, 10%, 21%; granite8b behaves like Qwen3-4B/8B on optibench / mamo (51%, 84%). So the chain exists for phi4mini, llama8b, nemo4b (the new error is mostly category A again, e.g. llama8b mamo A:309 of 645 past) while for gemma the main fact is that it mostly does not move past the error at all. Qwen3-1.7B also rarely moves past (past/all 167/601) and fixes 0-1%. Granite8b and nemo4b are E-0242 models; nemo4b fix on mamo 13% with 66% of the past rows hitting a new error.
3. **H2 (uninformative fact), per model.** The share of A failures with an uninformative fact is large only where the same failing call recurs with `(self, *args)` / unresolved: nemo4b (optibench 88%, bwor 93%, logior 92%, optc 81%, mamo 18%; the top key is `import pywraplp` ModuleNotFoundError, 938 rows, fact "unresolved (not importable)"), gemma (23-55%). It is small for phi4mini (3-34%) and granite8b (5-39%). The informative split does not separate fix rates for gemma, phi4mini, llama8b: informative fix is 0-4% in all 15 of their cells, as for the uninformative rows (cells above; mamo llama8b is the exception, uninformative 13% vs informative 3%, n 501 / 832). So for phi4mini and gemma an informative fact (e.g. `LpProblem` does not exist + real names, 482 rows, FB fix 0%, same/identical 85%; `Solver_IntVar (self, lb, ub, name)`, 63 rows, fix 0%) was delivered and not used. Qwen3-8B itself has fix 21-29% when the fact is uninformative on mamo (29%) and optibench (21%), so on those rows its repairs do not depend on the fact being informative.
4. **(c) contract failures.** Only phi4mini (978 D rows on mamo) and llama8b (280) have many. Last line identical to CHEAP: phi4mini 82% on mamo (54% optibench), llama8b 40% mamo / 17% optibench; Qwen3-8B 11% mamo (fix 69%), 15% optibench (fix 57%). FB-1 fixes 0% (phi4mini) and 2% (llama8b) of these rows.
5. Where this fails: nemo4b and llama8b make real edits (exact-unchanged 0-16%), so near-identical does not explain them; their loss is the new-error chain (finding 2). gemma bwor/logior/optc have 11-16 rows past the error, too few for a rate. Key-matched informativeness (the stricter variant) is lower in most cells (e.g. llama8b optibench 76% uninformative) because several delivered symbols are not the failing call.

## Breakdown and outputs
Per task x model x arm tables for all four arms are in results/chain.md (three views: precedence outcome for all / A / D failures; error-only view; past-the-error view with new-error categories, length-truncation %, mean output tokens) and results/fact_info.md (primary and key-matched; symbol-fact kinds per cell; top 10 failure keys per model with counts by task, informative %, FB fix %, same/identical %, fact text first 120 chars). Examples (5 FB-1 pairs per non-Qwen model, Random(0); one win and one loss per arm): results/examples.md. Examples show the signature case, e.g. gemma mamo-579: failing line `x = solver.IntVar(0, None, 'Residential')`, fact `Solver.IntVar (self, lb, ub, name)`, repaired line unchanged, same error again, 367 output tokens, finish stop. A win: nemo4b mamo-587 SYM-C-1 `obj = solver.ObjectiveValue()` -> `obj = solver.Objective().Value()`, correct, 17000.0, 317 tokens.

## Calls
- 2026-12-07 · exec_1: wrote code, sanity (0 mismatches), one login-node attempt (killed at the 590 s tool limit, job E-0245-analysis failed), then Slurm CPU jobs E-0245-analysis2 (superseded by a code change adding the error-only view) and E-0245-analysis3 (final) · files: everything under experiments/E-0245/ (code/, results/, jobs.jsonl, report.md); nothing outside it.

## Deviations from the prereg
- Near-identical is part of the (a) precedence, so a repair that restates the failing call counts as "near-identical" even when the error is the same; the error-only view (chain.md) is added to separate the two. A key-matched informativeness variant is added beside the registered one. Neither changes the registered outputs.
- The fact text is the stored `fb_meta` (not re-rendered); stated in Method facts.
- Error keys for B/C/X failures are built from the stored last 300 stderr chars, so they are coarser than A keys.

## Problems / what a fix round needs
- Near-identical (ratio >= 0.95) is a loose test for long programs: many correct repairs are one-line edits that also pass it (granite8b mamo: 264 of about 294 correct repairs), which is why correct takes precedence; the near-identical column therefore means "not correct and almost unchanged".
- Same-key comparison for B/C/X uses a truncated stderr; "same error again" there may be under- or over-counted.

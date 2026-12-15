status: done              # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0241

## Milestones
- [x] code written: code/feedback.py (copy of E-0232), code/classify.py (copy of E-0231), code/fbplus.py (FB+ rules 1-4, fix-target extractor), code/analyze.py, code/aggregate.py, code/sanity.py, code/run.sh, code/sbatch_run.sh, code/finalize.sh
- [x] sanity: 5 / 5 (results/smoke/sanity.json): fix-target extractor on 5 hand-written failure / fix pairs (A non-existent, A overload, A modelling, B, D), expected targets hand-read, exact match. Fixtures are synthetic, not stored rows.
- [x] smoke: E-0241-smoke2 (Slurm CPU, rc 0), 30 stored items through analyze.py -> aggregate.py; score.py runs (prereg has no predictions block: verdict "none", lock_ok true; no win / kill rows). Smoke code hash ba837c34c49248cd469cf073503640038d1eaef11740de63116034fa1377899d (results/smoke/smoke.md)
- [x] full run: E-0241-full (Slurm 1743743, CPU, rc 0): 4,223 cheap visible failures (problem x seed) read, 245 have a later correct program and an extractable fix target
- [x] done: code/finalize.sh rc 0 (results/finalize.done); results/actionability.md, per_unit.jsonl, metrics.json; scripts/score.py -> verdict.json (verdict none, descriptive)

## Results (facts; full tables per model x task x subtype: results/actionability.md; input files: results/full/inputs.txt)
Share of failures whose feedback text contains the fix target (n = failures with a target):
| model x task | n | SD | SYM-C | FB | FB+ |
|---|---|---|---|---|---|
| Qwen3-8B mamo (A non-existent) | 126 | 1% | 0% | 76% | 84% |
| Qwen3-8B optibench (A non-existent) | 73 | 5% | 0% | 15% | 21% |
| Qwen3-8B bwor (A non-existent) | 14 | 29% | 0% | 57% | 57% |
| Qwen3-8B logior (A non-existent) | 8 | 38% | 0% | 75% | 75% |
| Qwen3-8B optc (A non-existent) | 6 | 0% | 0% | 33% | 33% |
| Qwen3-1.7B mamo (A non-existent) | 8 | 0% | 0% | 75% | 75% |
| Qwen3-1.7B mamo (A signature) | 4 | 0% | 0% | 0% | 0% |
| Qwen3-8B A signature (optibench 1, logior 1) / B (bwor 1, logior 1, optibench 2) | 1-2 each | 0% | 0% | 0% | 0% |
- Mean feedback tokens (chars/4 estimate): SD ~65-75, SYM-C ~5, FB ~270-340, FB+ ~280-460 (FB+ adds 20-120 tokens only where a rule fires).
- Qwen3-8B top-3 failing calls: `Objective.Minimize` n=72 (SD 1%, FB 89%, FB+ 89%; target SetMinimization 64 of 72), `SetMinimize` n=28 (FB 86%, FB+ 86%; SetMinimization 24), `.Value` n=24 (SD 17%, FB 42%, FB+ 42%). 10 example pairs in results/actionability.md.
- FB+ differs from FB in containment only in Qwen3-8B mamo (+8 pt, 126 rows), optibench (+6 pt) and one-row cells; on the three top-3 calls it is equal to FB.
- Overload (pybind) rows: 0 rows with an extractable overload target in the Qwen3-8B data (MakeRowConstraint not among extracted targets); rules (1), (3), (4) could not be compared with FB on containment.
- Coverage: of the failures with a later correct program, 713 / 839 (Qwen3-8B mamo), 174 / 671 (optibench), 66 / 81 (bwor), 83 / 93 (logior), 130 / 136 (optc) have no aligned library-call change (difflib line alignment finds no replaced block containing the failing symbol; mostly a THINK / resample rewrite). Qwen3-1.7B: only mamo has repair rows (E-0236 raw, seeds 1, 3): 19 failures with a correct program, 12 with a target. Qwen3-4B: E-0236 raw has only free / freet rows (bwor listed): 0 failures with a later correct program, no cell.

## Calls
- 2026-12-07 · exec_1: wrote code, sanity, smoke, full CPU run (E-0241-smoke, -smoke2, -full), aggregate / finalize · files changed: only experiments/E-0241/** (report.md, jobs.jsonl, code/, results/, verdict.json); nothing outside

## Deviations from the prereg
- Feedback tokens are chars/4 estimates (the Qwen3 tokenizer was not available offline in the container). Does not change containment shares.
- FB text = the stored detail of the E-0232 / E-0236 repfb1 row (same builder, no re-introspection); SD = last 1,500 stderr characters of the failing row (stored err); SYM-C = the named symbols' labels only. FB+ = FB + rules (1)-(4), introspected in the sandbox.
- Correct program per failure = first correct row in the order freet, reptfb1, reptfb2, resample, reprevise1, repplain1, repfb1-3, react (neutral to FB; fixed in code before reading rows). Source arm is in results/full/rows.json (`arm`). Target names = call / attribute names in the aligned correct block not occurring anywhere in the failing program, minus a fixed builtin list; some targets are noise (`main`, `infinity`, `Objective`), which can make SD / FB contain them by chance (e.g. bwor `main` rows, SD 29%).
- Failures considered = free-row failures only (first attempt); later-turn failures are not rows of the estimand's denominator. Overload-arity check is implemented but no overload target occurred.
- Source arm of the correct program (245 target rows): freet 189, reptfb1 22, resample 11, repfb1 9, repplain1 7, reptfb2 5, repfb2 1, reprevise1 1 (E-0234 react files matched by the name pattern are in inputs.txt).

## Problems / what a fix round needs
- The main limit is target coverage: most later-correct programs are full rewrites, so the difflib alignment yields no target (83-97% of correct-later failures in Qwen3-8B except optibench 26%). A target defined from the repair arm that fixed the row (FB / PLAIN repair, same program edited) would cover more rows.
- Qwen3-4B needs repair-arm rows (E-0236 raw has none yet) for a cell.

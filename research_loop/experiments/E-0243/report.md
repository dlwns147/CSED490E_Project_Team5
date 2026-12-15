status: done

# Report E-0243

## Milestones
- [x] code written (code/build243.py imports E-0239's build239.py unchanged; code/finalize.sh)
- [x] sanity test: selftest of the routing on 5 hand-made rows, 5/5 PASS (results/selftest.txt)
- [x] smoke through the production scorer: 2 problems x 15 cells, results/smoke/ (smoke.md, code hash 676e779681664b07...); score.py shows values, no problems
- [x] full run: foreground CPU, run E-0243-full (jobs.jsonl), 10 s, rc 0
- [x] done: results/per_unit.jsonl (3,480 units), metrics.json, table_e0243.md, verdict.json

## Result (facts)
- 30 tests (FB-1>T, FB-1-AGREE x 15 cells), studentized max-t c_lo 2.53, c_hi 3.55, 2,000 draws, seed 0, hull rebuilt per draw.
- cells_won = 2; cells_not_futile = 10 (score.py: win row met, kill row not met; verdict.json says "promote"). Prereg call: WIN.
- Winning cells (both FB-1>T; none for FB-1-AGREE):
  - Qwen3-4B x mamo: gain +2.26 pt, lcb +0.46, ucb +4.80; vs SYM-C-1>T paired lcb +0.20 -> fact credit yes.
  - Qwen3-8B x mamo: gain +3.89 pt, lcb +1.70, ucb +6.96; vs SYM-C-1>T paired lcb -0.61 -> no fact credit.
- Per cell accuracy, correct, mean in+out tokens per arm, hull gain and bounds, counterpart diffs: results/table_e0243.md.
- Win is stated against one-repair and single-pass comparators only (SD-10 / OPTIMIND-5 removed by D-054).

## Calls
- 2026-12-07 · fix round 1: added FB-1 to HULL, reran build243.py and score.py · files: experiments/E-0243/{code/build243.py, results/*, verdict.json, report.md, results_before_fix1/ (copy of old outputs)}.
- 2026-12-07 · wrote code, selftest, smoke, full run, scoring, report · files: experiments/E-0243/{code/build243.py, code/finalize.sh, results/*, jobs.jsonl, verdict.json, report.md}. No files outside experiments/E-0243 changed.

## Fix round 1
audit_1 (nonblocking): the decision hull omitted standalone FB-1. Change: `HULL = BASE + CONTROL_NEW + ["FB-1"]` in code/build243.py (ARMS now `TESTED + HULL`; docstring/table header text updated). The same HULL feeds the observed and the paired-bootstrap hulls. Nothing else changed. Rerun on the existing rows (rc 0), then scripts/score.py (no problems, lock_ok true). Old outputs: results_before_fix1/ (results/, verdict.json, code/).

- cells_won: 2 -> 2 (met). cells_not_futile: 10 -> 10 (not met). Call: win, unchanged. Studentized max-t c_lo 2.531 -> 2.509, c_hi 3.551 -> 3.617.
- Winning cells: Qwen3-4B x mamo hull acc 59.4% -> 59.5%, gain +2.26 -> +2.14 pt, lcb +0.46 -> +0.52, ucb +4.80 -> +4.47; Qwen3-8B x mamo hull acc 77.4% -> 78.2%, gain +3.89 -> +3.15 pt, lcb +1.70 -> +1.72, ucb +6.96 -> +5.21. Counterpart diffs vs SYM-C-1>T and fact credit unchanged (4B yes, +1.32 [+0.20, +2.39]; 8B no, +0.20 [-0.61, +0.97]).
- All other cells: gains unchanged; bounds moved by at most 0.15 pt (lcb/ucb); no win/futile flag changed.
- Every cell (before vs after; also results/fix1_cells.md):

| cell | policy | before gain [lcb, ucb] win | after gain [lcb, ucb] win |
|---|---|---|---|
| Qwen3-1.7B x optibench | FB-1>T | -1.70 [-2.62, -0.41] False | -1.70 [-2.61, -0.39] False |
| Qwen3-1.7B x optibench | FB-1-AGREE | -1.78 [-2.69, -0.51] False | -1.78 [-2.68, -0.49] False |
| Qwen3-4B x optibench | FB-1>T | -1.18 [-3.22, +1.67] False | -1.18 [-3.19, +1.72] False |
| Qwen3-4B x optibench | FB-1-AGREE | -6.57 [-9.95, -1.83] False | -6.57 [-9.92, -1.74] False |
| Qwen3-8B x optibench | FB-1>T | +0.11 [-1.80, +2.80] False | +0.11 [-1.78, +2.84] False |
| Qwen3-8B x optibench | FB-1-AGREE | -0.36 [-2.41, +2.51] False | -0.36 [-2.39, +2.56] False |
| Qwen3-1.7B x mamo | FB-1>T | -0.20 [-0.46, +0.16] False | -0.20 [-0.46, +0.17] False |
| Qwen3-1.7B x mamo | FB-1-AGREE | -0.44 [-0.70, -0.08] False | -0.44 [-0.70, -0.07] False |
| Qwen3-4B x mamo | FB-1>T | +2.26 [+0.46, +4.80] True | +2.14 [+0.52, +4.47] True |
| Qwen3-4B x mamo | FB-1-AGREE | -12.02 [-14.34, -8.76] False | -12.02 [-14.32, -8.70] False |
| Qwen3-8B x mamo | FB-1>T | +3.89 [+1.70, +6.96] True | +3.15 [+1.72, +5.21] True |
| Qwen3-8B x mamo | FB-1-AGREE | -0.38 [-1.71, +1.49] False | -0.38 [-1.70, +1.53] False |
| Qwen3-1.7B x bwor | FB-1>T | -0.64 [-1.94, +1.17] False | -0.64 [-1.92, +1.20] False |
| Qwen3-1.7B x bwor | FB-1-AGREE | -0.96 [-1.93, +0.40] False | -0.96 [-1.92, +0.42] False |
| Qwen3-4B x bwor | FB-1>T | -5.00 [-10.44, +2.64] False | -5.00 [-10.39, +2.77] False |
| Qwen3-4B x bwor | FB-1-AGREE | -0.74 [-3.74, +3.46] False | -0.74 [-3.72, +3.54] False |
| Qwen3-8B x bwor | FB-1>T | -1.53 [-6.93, +6.04] False | -1.53 [-6.82, +6.09] False |
| Qwen3-8B x bwor | FB-1-AGREE | -3.94 [-8.19, +2.00] False | -3.94 [-8.15, +2.11] False |
| Qwen3-1.7B x logior | FB-1>T | -0.98 [-1.89, +0.31] False | -0.98 [-1.89, +0.33] False |
| Qwen3-1.7B x logior | FB-1-AGREE | -1.38 [-2.68, +0.43] False | -1.38 [-2.66, +0.47] False |
| Qwen3-4B x logior | FB-1>T | -3.02 [-6.99, +2.55] False | -3.02 [-6.95, +2.65] False |
| Qwen3-4B x logior | FB-1-AGREE | -4.51 [-6.65, -1.51] False | -4.51 [-6.63, -1.45] False |
| Qwen3-8B x logior | FB-1>T | -8.18 [-13.66, -0.50] False | -8.18 [-13.61, -0.35] False |
| Qwen3-8B x logior | FB-1-AGREE | -2.93 [-5.44, +0.58] False | -2.93 [-5.42, +0.65] False |
| Qwen3-1.7B x optc | FB-1>T | -0.33 [-0.79, +0.30] False | -0.33 [-0.79, +0.32] False |
| Qwen3-1.7B x optc | FB-1-AGREE | -0.48 [-1.12, +0.43] False | -0.48 [-1.12, +0.45] False |
| Qwen3-4B x optc | FB-1>T | -1.57 [-3.52, +1.16] False | -1.57 [-3.50, +1.21] False |
| Qwen3-4B x optc | FB-1-AGREE | -3.89 [-5.90, -1.07] False | -3.89 [-5.88, -1.02] False |
| Qwen3-8B x optc | FB-1>T | -2.73 [-6.72, +2.86] False | -2.73 [-6.68, +2.96] False |
| Qwen3-8B x optc | FB-1-AGREE | -4.67 [-7.63, -0.52] False | -4.67 [-7.60, -0.44] False |

## Deviations from the prereg
- Interpretations (prereg silent): (a) [fix round 1: FB-1 alone is now in the hull] the tested policies are not in the hull; hull = CHEAP, THINK, SC-3, DIFF, RESAMPLE-1, SD-1, SD+C-1, SYM-C-1, DOC-1, CHEAP>T and the >T / AGREE controls of SD, SD+C, SYM-C, RESAMPLE. (b) A cell is futile iff both policies' ucb < +0.01; cells_not_futile counts the others. (c) Bootstrap draws one index set per task shared by its cells, as in E-0239. (d) DOC-1 kept in the hull as an E-0239 one-repair arm. None changes the win / kill rows' definition.
- E-0242 cells not added (E-0242 not done at this call).

## Problems / what a fix round needs
- None. Tokens: any in_tokens missing in stored rows are counted in metrics.json cells[].unmeasured_in.

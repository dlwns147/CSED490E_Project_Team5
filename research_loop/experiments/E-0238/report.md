status: done           # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0238 — small-model failure causes from stored rows (descriptive, CPU only)

## Milestones
- [x] code written: code/classify238.py (strict contract + E-0231 classifier, copied as classify231.py), code/tables238.py, code/rerun231.py (E-0231 copy), code/rerun_lane.sh, code/submit_cpu.sh, code/finalize.sh
- [x] sanity 0: classifier vs E-0231 labels on stored Qwen3-8B OptiBench third rows (results/sanity0.json): 18 of 20 random rows (Random(0)) have the same category; the 2 differ only because the strict last-line contract turns E-0231's loose reader's F / E into D (all 606 overlapping rows: 53 differ in category, those by the same reader change).
- [x] static classification of all stored rows (23,555 rows; results/rows.jsonl, results/inputs.json lists every file and row count; stored `gold` of each row, no OR_CLEAN filter; stored stdout is the last 300 chars, 0 rows undecidable)
- [x] re-run of the 2,764 wrong-value (E) rows to split E into sense / integrality / other: job E-0238-rerun (Slurm CPU, running; log results/logs/E-0238-rerun.log; its smoke step had not finished at the end of this call)
- [x] after the job: `bash code/finalize.sh` -> final results/failure_table.md, api_errors.md, think_vs_cheap.md, then the 20 E-other rows per small model labelled by reading (results/eother_sample.json = the sample ids) -> results/eother_labels.md. No per_unit.jsonl / verdict (descriptive, no win rows).

## Preliminary (static, before the re-run; the E column is not yet split) — per model x set, % of rows (A API misuse / D contract / E wrong value / F correct)
Full table: results/failure_table.md (already written from the static pass; api_errors.md and think_vs_cheap.md also present, E sub-labels "?" pending).
| set | model | acc | A | D | E | F |
|---|---|---|---|---|---|---|
| OptiBench full 605 | Qwen3-1.7B | 0.2% | 85% | 6% | 0% | 0% |
| | Qwen3-4B | 12.8% | 60% | 9% | 12% | 13% |
| | Qwen3-8B | 22.0% | 52% | 8% | 14% | 22% |
| OptMATH original | Qwen3-1.7B | 0.0% | 67% | 2% | 0% | 0% |
| | Qwen3-4B | 0.3% | 52% | 14% | 6% | 0% |
| X6 cheap (mip) | Qwen3-1.7B | 0.0% | 90% | 1% | 0% | 0% |
| | Qwen3-4B | 9.1% | 66% | 11% | 10% | 9% |
| | Qwen3-8B | 22.6% | 37% | 20% | 13% | 23% |
(Other models / sets: see results/failure_table.md. No number is pooled across sets.)


## Final (after the re-run; job E-0238-rerun done rc 0, 2,764 rows re-run, finalize.sh ran, results/finalize.done)
Final tables: results/failure_table.md (E sub-labels), api_errors.md, think_vs_cheap.md. Descriptive only: no per_unit.jsonl / verdict.
E rows (all sets, counts only for orientation; tables stay per set): E-other (formulation) 2,314 (+2 re-run differs), E-other (gold: no optimum) 54, integrality missing 312, integrality imposed 122, sense 20, scale/units 63.
E-other hand reading (LLM labeller, 3 q17 + 20 q4b rows; Qwen3-8B not sampled): results/eother_labels.md. Counts of 23: objective/constraint formulation 8, constraint direction 4, missing constraint/objective 3, solver stuck at start 2, data misread unverifiable 3, sense 1, integer unconfirmed 1, unclear 1.

### Share of wrong answers per category (wrong = rows - correct; row = 100%); file results/wrong_shares.md
Tool-fixable = A+B+D, formulation = E, other = C+X. Table per model x set (no pooling across sets):

| set | model | rows | wrong | A | B | D | C | X | E | tool-fixable (A+B+D) | formulation (E) | other (C+X) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| X6-cheap(mip) | Qwen3-1.7B | 1035 | 1035 | 90.3% | 0.0% | 0.9% | 0.2% | 8.6% | 0.0% | 91.2% | 0.0% | 8.8% |
|  | Qwen3-4B | 1035 | 941 | 72.1% | 0.0% | 11.7% | 2.8% | 2.0% | 11.5% | 83.7% | 11.5% | 4.8% |
|  | Qwen3-8B | 1035 | 801 | 47.4% | 0.0% | 26.0% | 6.0% | 3.6% | 17.0% | 73.4% | 17.0% | 9.6% |
|  | Qwen3-32B-AWQ | 1035 | 358 | 28.8% | 0.0% | 0.0% | 15.9% | 5.3% | 50.0% | 28.8% | 50.0% | 21.2% |
|  | gpt-oss-20b | 1035 | 337 | 21.1% | 0.0% | 5.9% | 13.9% | 3.3% | 55.8% | 27.0% | 55.8% | 17.2% |
| X6-think | Qwen3-1.7B | 1035 | 1025 | 86.5% | 0.0% | 6.3% | 2.1% | 4.7% | 0.3% | 92.9% | 0.3% | 6.8% |
|  | Qwen3-4B | 1035 | 606 | 66.5% | 0.0% | 8.3% | 6.4% | 0.8% | 18.0% | 74.8% | 18.0% | 7.3% |
|  | Qwen3-8B | 1035 | 337 | 22.8% | 0.0% | 16.9% | 10.4% | 5.3% | 44.5% | 39.8% | 44.5% | 15.7% |
|  | Qwen3-32B-AWQ | 1035 | 497 | 68.2% | 0.0% | 4.4% | 3.2% | 0.8% | 23.3% | 72.6% | 23.3% | 4.0% |
|  | gpt-oss-20b | 1035 | 300 | 16.3% | 0.0% | 7.0% | 9.0% | 2.3% | 65.3% | 23.3% | 65.3% | 11.3% |
| optibench-full605 | Qwen3-1.7B | 1815 | 1812 | 85.1% | 2.3% | 5.7% | 0.6% | 6.1% | 0.2% | 93.1% | 0.2% | 6.7% |
|  | Qwen3-4B | 1815 | 1583 | 68.4% | 1.9% | 10.4% | 3.3% | 2.2% | 13.8% | 80.7% | 13.8% | 5.5% |
|  | Qwen3-8B | 1815 | 1415 | 66.3% | 0.6% | 10.2% | 2.5% | 2.3% | 18.1% | 77.0% | 18.1% | 4.9% |
|  | Qwen3-32B-AWQ | 1815 | 1003 | 34.4% | 18.8% | 0.1% | 8.9% | 2.2% | 35.6% | 53.3% | 35.6% | 11.1% |
|  | gpt-oss-20b | 1815 | 748 | 32.2% | 5.3% | 6.0% | 13.1% | 0.9% | 42.4% | 43.6% | 42.4% | 14.0% |
| optibench-third202 | Qwen3-1.7B | 606 | 606 | 82.8% | 2.5% | 7.4% | 0.5% | 6.4% | 0.3% | 92.7% | 0.3% | 6.9% |
|  | Qwen3-4B | 606 | 536 | 68.3% | 1.3% | 10.1% | 3.4% | 1.5% | 15.5% | 79.7% | 15.5% | 4.9% |
|  | Qwen3-8B | 606 | 477 | 64.2% | 0.4% | 11.3% | 2.9% | 2.1% | 19.1% | 75.9% | 19.1% | 5.0% |
|  | Qwen3-32B-AWQ | 606 | 368 | 36.7% | 18.5% | 0.3% | 9.8% | 1.1% | 33.7% | 55.4% | 33.7% | 10.9% |
|  | gpt-oss-20b | 606 | 259 | 35.9% | 3.5% | 3.5% | 13.5% | 1.5% | 42.1% | 42.9% | 42.1% | 15.1% |
| optmath-original | Qwen3-1.7B | 300 | 300 | 67.3% | 0.0% | 1.7% | 0.0% | 31.0% | 0.0% | 69.0% | 0.0% | 31.0% |
|  | Qwen3-4B | 300 | 299 | 52.5% | 0.3% | 14.0% | 9.7% | 17.1% | 6.4% | 66.9% | 6.4% | 26.8% |
|  | Qwen3-8B | 100 | 100 | 51.0% | 0.0% | 21.0% | 9.0% | 11.0% | 8.0% | 72.0% | 8.0% | 20.0% |
|  | Qwen3-32B-AWQ | 300 | 256 | 32.8% | 1.2% | 0.0% | 21.1% | 12.1% | 32.8% | 34.0% | 32.8% | 33.2% |
|  | gpt-oss-20b | 100 | 68 | 10.3% | 4.4% | 0.0% | 35.3% | 5.9% | 44.1% | 14.7% | 44.1% | 41.2% |

Note: OptiBench third202 is a subset of full605 (shown separately, not added).

## Calls
- 2026-12-07 · exec_2 (finish): ran code/finalize.sh, wrote code/dump_eother.py, code/wrong_shares.py, results/eother_dump.txt, eother_labels.md, wrong_shares.md, finalize.done, report.md; tables regenerated (failure_table.md, api_errors.md, think_vs_cheap.md, rows_final.jsonl)
- 2026-12-07 · exec_1: wrote the code, classified all stored rows, launched the E re-run job E-0238-rerun · experiments/E-0238/{code/*, results/*, jobs.jsonl, report.md}

## Deviations from the prereg
- Offset-candidate check of E-0231 (needs problem texts) is not done: such rows stay "E-other (formulation)".
- Rows with `finish`/stdout tail were all decidable from the stored 300-char tail, so no row was re-executed for the contract; the re-run is only for E sub-labels.

## Problems / what a fix round needs
- none open. Limits: problem texts are not stored, so the 23 E-other labels rest on code, output and gold only; Qwen3-8B E-other rows were not sampled (the sample file lists q17 and q4b).

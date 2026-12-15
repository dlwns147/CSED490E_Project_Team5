status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0236 · Why small models fail on OR program synthesis (descriptive)

The prereg is descriptive and has no predictions block, so score.py returns verdict "none" with one problem: "no predictions block" (verdict.json;
lock_ok true). Every number below is per model x task. A row is one problem x seed (seeds 1-3). The Qwen3-1.7B and Qwen3-4B rows were
generated here. The Qwen3-8B and Qwen3-32B-AWQ rows are E-0232's, read only. THINK is capped at 32,000 tokens for 32B and at 16,000 for
the other models. Answers are read with the strict contract (E-0232 feedback.answer_of) and graded against the current gold key. The full
tables are in results/failure_table.md, fix_table.md, api_errors.md, size_trend.md and eother_labels.md. Compact copies of tables 1-2 are
in results/report_tables.md.

## Results (facts)

### 1. Failure mix (% of rows; CHEAP = non-thinking, THINK = thinking; tokens = mean output tokens per row)
| model | task | CHEAP acc | CHEAP A / B+C+D+X (%) | CHEAP E | CHEAP out tok | THINK acc | THINK A | THINK E | THINK T | THINK out tok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.7B | optibench | 0% | 84 / 15 | 0% | 676 | 12% | 68% | 7% | 4% | 8056 |
| 1.7B | mamo | 0% | 87 / 13 | 0% | 618 | 1% | 89% | 0% | 3% | 7869 |
| 1.7B | bwor | 0% | 78 / 21 | 0% | 1264 | 4% | 48% | 5% | 31% | 12230 |
| 1.7B | logior | 0% | 78 / 22 | 0% | 1729 | 4% | 44% | 5% | 30% | 13075 |
| 1.7B | optc | 0% | 62 / 38 | 0% | 2151 | 3% | 35% | 6% | 50% | 14051 |
| 4B | optibench | 13% | 62 / 13 | 13% | 516 | 33% | 47% | 12% | 1% | 7816 |
| 4B | mamo | 21% | 63 / 10 | 5% | 438 | 40% | 47% | 6% | 2% | 7741 |
| 4B | bwor | 4% | 59 / 29 | 8% | 992 | 24% | 35% | 12% | 18% | 11497 |
| 4B | logior | 1% | 67 / 28 | 5% | 1269 | 18% | 38% | 12% | 21% | 11646 |
| 4B | optc | 1% | 67 / 31 | 2% | 1323 | 9% | 60% | 4% | 20% | 12304 |
| 8B | optibench | 21% | 50 / 13 | 15% | 414 | 55% | 17% | 19% | 3% | 7780 |
| 8B | mamo | 43% | 28 / 21 | 7% | 472 | 78% | 7% | 10% | 2% | 7582 |
| 8B | bwor | 9% | 43 / 29 | 20% | 915 | 38% | 13% | 15% | 24% | 11577 |
| 8B | logior | 7% | 61 / 22 | 10% | 1089 | 35% | 27% | 10% | 19% | 11377 |
| 8B | optc | 6% | 55 / 29 | 10% | 1167 | 29% | 29% | 10% | 17% | 11927 |
| 32B-AWQ | optibench | 39% | 22 / 18 | 20% | 356 | 50% | 31% | 16% | 0% | 6350 |
| 32B-AWQ | mamo | 86% | 4 / 2 | 7% | 371 | 72% | 20% | 8% | 0% | 6659 |
| 32B-AWQ | bwor | 29% | 23 / 26 | 22% | 604 | 35% | 46% | 13% | 0% | 8826 |
| 32B-AWQ | logior | 19% | 32 / 31 | 18% | 825 | 36% | 45% | 8% | 0% | 9220 |
| 32B-AWQ | optc | 28% | 21 / 25 | 26% | 998 | 33% | 51% | 11% | 0% | 9803 |

C also counts silent "No Best Solution" answers. failure_table.md has input+output tokens, tokens per correct row and the E sub-labels
(integrality, sense, scale, offset, other) for each cell. size_trend.md has each category's rate against model size, per task.

### 2. One repair of each CHEAP visible failure vs THINK on the same problem x seed (all visible categories pooled; each category separately in fix_table.md)
| model | task | CHEAP visible n | FEEDBACK | PLAIN | REVISE | RESAMPLE | THINK same item | tok in+out FB / RS / THINK |
|---|---|---|---|---|---|---|---|---|
| 1.7B | optibench | 601 | 0% | 0% | 0% | 0% | 11% | 1600 / 1007 / 8337 |
| 1.7B | mamo | 1954 | 0% | 0% | 0% | 0% | 1% | 1712 / 995 / 8236 |
| 1.7B | bwor | 244 | 0% | 0% | 0% | 0% | 4% | 2518 / 1715 / 12704 |
| 1.7B | logior | 275 | 0% | 0% | 0% | 0% | 4% | 3453 / 2415 / 13595 |
| 1.7B | optc | 383 | 0% | 0% | 0% | 0% | 3% | 4594 / 3178 / 15141 |
| 4B | optibench | 435 | 21% | 15% | 8% | 7% | 31% | 1640 / 877 / 8507 |
| 4B | mamo | 1380 | 41% | 37% | 16% | 16% | 40% | 1685 / 812 / 7990 |
| 4B | bwor | 201 | 4% | 2% | 0% | 3% | 21% | 2603 / 1495 / 12223 |
| 4B | logior | 250 | 5% | 4% | 2% | 1% | 18% | 3164 / 2060 / 12260 |
| 4B | optc | 351 | 2% | 3% | 1% | 1% | 8% | 3853 / 2402 / 13494 |
| 8B | optibench | 372 | 30% | 22% | 11% | 15% | 51% | 1544 / 727 / 8408 |
| 8B | mamo | 908 | 55% | 18% | 8% | 37% | 77% | 1653 / 871 / 7994 |
| 8B | bwor | 162 | 10% | 4% | 4% | 9% | 30% | 2513 / 1449 / 12720 |
| 8B | logior | 216 | 4% | 2% | 1% | 5% | 31% | 2925 / 1586 / 12375 |
| 8B | optc | 293 | 8% | 10% | 4% | 5% | 27% | 3706 / 2182 / 13083 |
| 32B-AWQ | optibench | 208 | 39% | 39% | 17% | 20% | 48% | 1508 / 743 / 7728 |
| 32B-AWQ | mamo | 93 | 31% | 31% | 22% | 37% | 33% | 2656 / 1500 / 8114 |
| 32B-AWQ | bwor | 96 | 28% | 29% | 18% | 20% | 42% | 2093 / 1191 / 9959 |
| 32B-AWQ | logior | 152 | 16% | 12% | 7% | 13% | 32% | 2595 / 1374 / 10441 |
| 32B-AWQ | optc | 143 | 16% | 15% | 9% | 14% | 31% | 3556 / 2187 / 11502 |

- Qwen3-1.7B: 3 of its 13,828 repairs (3,457 visible failures x 4 kinds) give a correct answer. All 3 are FEEDBACK repairs: 1 on
  optibench and 2 on mamo. 92-100% of its repairs fail visibly again (fix_table.md, "still visible" column).
- The design triggers no repair on CHEAP silent wrong values (E). On those same items, THINK is correct 15-57% of the time for 4B, 8B and
  32B, depending on the cell (fix_table.md). 1.7B has 1 such CHEAP row.

### 3. API errors (api_errors.md)
- Rate of API errors (A) among CHEAP rows, and the number of distinct wrong-call keys, per task (1.7B / 4B / 8B / 32B):
  - optibench: 84 / 62 / 50 / 22% (130 / 53 / 48 / 25 keys)
  - mamo: 87 / 63 / 28 / 4% (115 / 80 / 37 / 14)
  - bwor: 78 / 59 / 43 / 23% (67 / 43 / 41 / 30)
  - logior: 78 / 67 / 61 / 32% (77 / 64 / 58 / 45)
  - optc: 62 / 67 / 55 / 21% (97 / 68 / 43 / 34)
- Overlap of the wrong-call sets (Jaccard of distinct keys): 1.7B-4B 0.09, 1.7B-8B 0.10, 4B-8B 0.11, 8B-32B 0.17. Share of the smaller
  model's A rows whose key also occurs in the larger model's set: 1.7B->4B 24%, 4B->8B 29%, 8B->32B 65%.
- Top wrong calls (all pywraplp):
  - 1.7B: `Solver_NumVar` signature (440 rows), `Objective.SetMinValue` (209), `pywraplp.SolverStatus` (206), `import pywraplp` (192).
  - 4B: `Objective.SetObjectiveExpression` (265), `SumArray.Evaluate` (253), `Solver.INFINITY` (233).

### 4. E-other labels (results/eother_labels.md; labeller = a fresh Claude LLM call, not a human)
The sample is up to 30 CHEAP E-other rows per model, drawn with seed 0. Qwen3-1.7B has only 1 such row.
| label | 1.7B | 4B | 8B | 32B-AWQ |
|---|---|---|---|---|
| missing constraint | 1 | 2 | 9 | 3 |
| wrong coefficient / data reading | 0 | 8 | 11 | 14 |
| wrong variable domain | 0 | 0 | 2 | 1 |
| wrong objective | 0 | 16 | 5 | 4 |
| misread question | 0 | 0 | 1 | 1 |
| unclear | 0 | 4 | 2 | 7 |
In 8 of the 16 4B "wrong objective" rows, the program maximises the flow on the direct source-sink arc rather than the total flow into the
sink. All 8 are mamo max-flow problems.

## Milestones
- [x] Code written.
  - Copied from E-0232: code/gen.py, feedback.py, lane.sh, wrap.sh, submit.sh and gpu-server_*.sh. lane.sh was changed to run models q17b / q4b,
    CHEAP s -> {FEEDBACK, PLAIN, REVISE, RESAMPLE} x 1 turn, and THINK s (16k), with vLLM memory fraction 0.80.
  - Copied from E-0231: code/e0231/{classify,rerun,tables}.py. Only the import path and argv handling were changed.
  - code/e0228/build.py is E-0232's copy of E-0228's build.py.
  - New: code/classify236.py, tables236.py, analysis_lane.sh, finalize.sh, launch_full.sh, report_tables.py.
- [x] Sanity 0: the classifier reproduces E-0231's labels on 20 stored Qwen3-8B rows (seeded sample, stratified over categories): 20/20
  (results/smoke/sanity0.json).
- [x] Smoke: 1.7B and 4B x bwor, optc x 5 problems, seed 1, every stage, through the production path. The analysis was smoked again
  after a fix (results/smoke/smoke.md). score.py: verdict "none", problem "no predictions block", lock_ok true.
- [x] Full run: 14 shards, all exit 0 (jobs.jsonl).
  - Run ids: E-0236-full-{q17b,q4b}-mamo-s{1,2,3} and E-0236-full-{q17b,q4b}-{optibench,optc,logior,bwor}-s123.
  - Hardware: 1.7B mamo-s1 ran on gpu-server GPU 0. Seven shards ran on Slurm. The PI moved six q4b shards from the Slurm queue to gpu-server GPUs,
    under the same run ids.
  - Raw rows: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0236/raw (180 files).
  - Coverage (finalize.done): every model x task x seed has CHEAP and THINK rows for every eval id, and every CHEAP visible failure has
    all four repair rows.
- [x] Analysis: E-0236-finalize-r2 (Slurm 1745992) exit 0. It covered 27,840 CHEAP / THINK rows and re-ran 2,098 E rows. Outputs:
  results/finalize.done, per_unit.jsonl (58,068 lines) and metrics.json. verdict.json was written.
- Code hashes:
  - Full generation run: b92756976961c4643338c6087bbdadbf4324cd66fbb30ba29bec887e20d7b7dc.
  - Analysis (after the tables236.py / analysis_lane.sh fix): fb9bbdebeb95ec55bc9df41f73ec0f1e512a5e3f564c161ea5db90c1a6e8c01c.
  - Final, with report_tables.py added (formatting only): 03bb7f3e37919c065ce43902651dfab05a2d8f1fe2e8cc4bcb417b1d5ffde38b.

## Calls
- 2026-12-07 exec_1: code, sanity 0, smoke, full run (14 shards), analysis, tables, E-other labelling (fresh Claude LLM call), report.
  Files changed: only inside experiments/E-0236/. No file in poc/, E-0228, E-0231, E-0232 or the kit was edited.

## Deviations from the prereg
- GPU budget: the prereg allows 10 GPU-h. The 14 generation shards used 20.6 GPU-h of wall time (sum of shard START-EXIT, smoke not
  included). The 1.7B optc and 4B mamo-s1 shards ran on A6000 nodes and took 201 and 149 min.
- E-other labels: the prereg says the executor labels them. Following the site rule that labelling is a fresh Claude call, a fresh Claude
  LLM call (not a human) labelled them from results/eother_sample.md. Qwen3-1.7B has only 1 CHEAP E-other row, so its sample is 1, not 30.
  The sample uses CHEAP rows only. The labeller added an "unclear" label (13 rows).
- Categories:
  - T (THINK truncated at the cap) applies only when the truncated row has no answer.
  - Under the strict contract, a row that ran but has no bare number on its last line is D. It is C ("solver diagnostic without an
    answer") when that last line names a non-optimal status.
  - X (crash in own code) is the category E-0231 added; it is kept.
- None of these changes a decision row (the prereg has none).

## Problems / what a fix round needs
- The first 1.7B smoke on gpu-server GPU 0 failed: vLLM ran out of CUDA memory at sampler warm-up with memory fraction 0.92. The rerun with
  0.80 passed.
- The first full analysis job failed: E-0231's resolve() got a non-numeric re-run value. This was fixed and the analysis smoked again
  (smoke.md).
- In E-0232's Qwen3-32B-AWQ mamo rows, THINK (72%) scores below CHEAP (86%), and 20% of the THINK rows have A errors. This is reported
  as read and was not re-checked here.

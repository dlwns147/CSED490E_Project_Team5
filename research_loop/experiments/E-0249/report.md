status: done

# Report E-0249

Descriptive, CPU-only analysis of stored rows; no generation and no win/kill rows. Units are problem × seed rows of E-0239 (3 seeds). They are replayed through E-0243's `route_seed`, which is imported unchanged. The gap is THINK − FB-1>T in points of rows and equals L1% + L2% − G1%. L3 rows add 0 because FB-1>T returns THINK's own answer on them. Full tables: `results/decomp.md`, `results/signals.md`, `results/read.md`, `results/extra.md`. Per-row data: `results/rows.jsonl`.

## Milestones
- [x] code written: `code/decomp249.py` (the decomposition, signals, E sub-labels, reading sample, per_unit). Copied unchanged from E-0238: `code/classify238.py`, `code/classify231.py`, `code/rerun231.py`. Also `code/rerun_lane.sh`, `code/finalize.sh`, and `code/extra249.py` (post-processing of rows.jsonl).
- [x] sanity tests:
  - selftest: 12/12 PASS.
  - Replay identity against E-0243 `metrics.json`: FB-1>T and THINK accuracy and in+out tokens, 15 cells. Max abs diff 1.5e-15.
  - Gap identity asserted per cell.
  - Re-run reproduces the stored status on 344/344 E? programs (`orig` status ok).
- [x] smoke: `--limit 2` gives 90 rows. score.py reports verdict `none` with one problem: "no ```predictions block" (expected for a descriptive prereg). Lock ok. Details in `results/smoke/smoke.md`; smoke code hash `a4e41378…8e23`.
- [x] full run:
  - Stage 1 ran in the foreground (11 s).
  - The E? re-run ran as `E-0249-rerun-full` (gpu-server sj_nlp, CPU, pid 668120, rc 0, 72 s).
  - `finalize.sh` then merged it, and `results/finalize.done` was written.
  - Final code hash `3c06a223…98d7`. The change since the smoke is only the added `finalize.sh` and `extra249.py`; `decomp249.py` is unchanged since the smoke.
- [x] verdict.json written (verdict `none`: there are no predictions rows by design).

## Breakdown and outputs

### Decomposition per task x model
Columns:
- Rows = problems × 3 seeds.
- Gap = THINK − FB-1>T (points).
- L1 = CHEAP's answer accepted and wrong, while THINK is right.
- L2 = FB-1 repair answered and wrong, while THINK is right.
- L3 = escalated to THINK and THINK wrong (adds 0 to the gap).
- G1 = FB-1>T right and THINK wrong.
- Tok = mean in+out tokens per row in that part, written as FB-1>T / THINK.

| model | task | rows | FB-1>T | THINK | gap | L1 | L2 | L3 | G1 (cheap/repair) | tok L1 | tok L2 | tok L3 | tok G1 | tok all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.7B | optibench | 606 | 11.4 | 11.9 | +0.5 | 0.5% | 0.0% | 87.0% | 0.0% (0/0) | 674/6137 | - | 11206/8571 | - | 10730/8344 |
| 1.7B | mamo | 1968 | 1.3 | 1.2 | -0.1 | 0.0% | 0.0% | 96.8% | 0.1% (0/2) | - | - | 10965/8255 | 2364/7510 | 10770/8237 |
| 1.7B | bwor | 246 | 4.5 | 4.5 | 0.0 | 0.4% | 0.0% | 94.3% | 0.4% (1/0) | 1221/12472 | - | 17189/12876 | 1690/16702 | 16754/12720 |
| 1.7B | logior | 276 | 4.0 | 4.0 | 0.0 | 0.0% | 0.0% | 95.7% | 0.0% | - | - | 19532/13727 | - | 19248/13605 |
| 1.7B | optc | 384 | 2.6 | 2.6 | 0.0 | 0.0% | 0.0% | 96.9% | 0.0% | - | - | 23249/15345 | - | 22897/15131 |
| 4B | optibench | 606 | 38.9 | 33.2 | -5.8 | 4.1% | 1.8% | 33.5% | 11.7% (35/36) | 552/6630 | 1851/7008 | 12040/9079 | 1294/7116 | 5924/8104 |
| 4B | mamo | 1968 | 61.6 | 40.5 | -21.1 | 2.4% | 3.4% | 18.9% | 26.9% (214/316) | 1032/8856 | 2719/8431 | 10844/8114 | 1609/8212 | 4503/8109 |
| 4B | bwor | 246 | 18.3 | 24.0 | +5.7 | 4.5% | 4.5% | 54.5% | 3.3% (5/3) | 1006/10104 | 3409/10268 | 16731/12536 | 1853/12467 | 11525/11987 |
| 4B | logior | 276 | 16.7 | 18.1 | +1.4 | 1.4% | 2.5% | 66.7% | 2.5% (2/5) | 1084/10319 | 3341/9017 | 18635/13151 | 2602/11039 | 14471/12176 |
| 4B | optc | 384 | 8.6 | 8.6 | 0.0 | 1.0% | 0.3% | 74.7% | 1.3% (2/3) | 2496/11218 | 6739/12631 | 19975/13747 | 4188/11787 | 16970/13384 |
| 8B | optibench | 606 | 54.3 | 54.8 | +0.5 | 6.1% | 3.0% | 17.0% | 8.6% (24/28) | 723/8146 | 2031/6878 | 13763/10777 | 1507/8359 | 4476/8068 |
| 8B | mamo | 1968 | 81.3 | 78.5 | -2.8 | 5.5% | 1.7% | 4.4% | 10.1% (120/78) | 1151/8391 | 3062/8613 | 14491/10347 | 1396/8238 | 3038/7950 |
| 8B | bwor | 246 | 28.5 | 37.8 | +9.3 | 11.4% | 2.4% | 30.5% | 4.5% (5/6) | 1291/10798 | 4190/13056 | 19020/14422 | 2333/10616 | 8849/12067 |
| 8B | logior | 276 | 26.8 | 34.8 | +8.0 | 6.2% | 4.7% | 48.9% | 2.9% (6/2) | 1221/8349 | 4076/9626 | 18996/13887 | 1727/9817 | 12324/11907 |
| 8B | optc | 384 | 24.5 | 28.9 | +4.4 | 5.7% | 4.9% | 40.6% | 6.2% (13/11) | 2774/12480 | 5150/12081 | 19846/13735 | 3282/12143 | 12145/13007 |

Facts per cell:
- **L1 versus L2 share of the loss** (L1 / (L1+L2)):
  - 8B: BWOR 82%, optibench 67%, LogiOR 57%, optc 54%; MAMO 76%.
  - 4B: BWOR 50%, LogiOR 36%, optibench 69%, optc 80%; MAMO 41%.
- **CHEAP path accuracy versus THINK on the same rows**:
  - 8B BWOR, rows where CHEAP answered: CHEAP 25.0% vs THINK 52.4%.
  - 8B LogiOR, same comparison: 31.7% vs 50.0%.
  - 8B optc: 25.3% vs 35.2%.
  - 8B optibench: 55.1% vs 60.7%.
  - 8B MAMO: 80.6% vs 79.4%.
- **Where G1 is small relative to L1+L2**:
  - 8B BWOR / LogiOR / optc: G1 4.5 / 2.9 / 6.2% against L1+L2 13.8 / 10.9 / 10.6%.
  - 8B optibench: 8.6% against 9.1%, so near balance.
  - MAMO: G1 exceeds L1+L2 on both 4B and 8B.
  - 4B optibench: G1 exceeds L1+L2.
- **1.7B**: L3 makes up 87-97% of rows and the gap is about 0. FB-1>T almost always escalates (CHEAP answers on ≤ 1% of non-MAMO rows), so there is nothing to decompose.
- **Tokens**:
  - L3 rows cost FB-1>T more than THINK in every cell (C + repair + T), for example 8B BWOR 19.0k vs 14.4k.
  - L1 rows cost about 1k vs about 8-12k.
  - Cell totals: FB-1>T is cheaper than THINK on 8B BWOR (8.8k vs 12.1k) and on 8B optc (12.1k vs 13.0k). It is more expensive than THINK on 8B LogiOR (12.3k vs 11.9k) and on 4B LogiOR / optc.

### E sub-labels of L1 / L2 answers
Labels come from E-0238's classifier, with the re-run of 344 E? programs. Full table in `results/decomp.md`.
- **"E-other (formulation)" is the largest label** in every 8B and 4B non-MAMO cell:
  - 8B: L1 45-79%, L2 47-83%.
  - Sense, integrality and scale together account for ≤ 6% of 8B L1 in each task.
- **"No Best Solution" printed while gold has an optimum** (classifier category C, outside E) is the second-largest label:
  - 8B L1: optibench 8/37, MAMO 29/108, BWOR 6/28, LogiOR 7/17, optc 11/22.
  - 8B L2: optc 10/19.
- **Integrality missing** appears only on 4B:
  - optibench L1 24% / L2 45%.
  - MAMO L1 26% / L2 46%.
  - 0 on 8B.
- **Sense** (re-run flip or −gold) is ≤ 6% in every cell.

### Label-free signals
Recall is measured on L1 and false alarm on CHEAP-right rows. Full table in `results/signals.md`.

| 8B task | L1 n | a status | b int | c sense | d DIFF (incl. Cn failed) | d DIFF (Cn answered) | answer == NBS (extra) |
|---|---|---|---|---|---|---|---|
| optibench | 37 | 0/0% | 0/0% | 0/0% | 73/55% | 27/13% | 22/0% |
| MAMO | 108 | 0/0% | 2/1% | 0/0% | 56/42% | 17/3% | 27/0% |
| BWOR | 28 | 0/0% | 4/5% | 0/0% | 82/71% | 46/14% | 21/5% |
| LogiOR | 17 | 0/0% | 0/0% | 0/0% | 88/63% | 41/21% | 41/0% |
| optc | 22 | 0/0% | 0/0% | 0/0% | 82/70% | 14/13% | 50/0% |

Values are recall / false-alarm rate.

- **(a) never fires**: the stored stdout of answered rows never has a non-optimal status line before the number.
- **(c) never fires** on L1 in any cell.
- **(b) on 4B MAMO** fires on 60% of L1 but also on 94% of CHEAP-right rows. Those programs declare `NumVar` for integer-worded problems, and the LP optimum happens to be integral.
- **(d)** flags most L1 rows, but at a 42-71% false-alarm rate on 8B.
- **"answer == NBS"** (not one of the registered signals; from `results/extra.md`) flags 21-50% of 8B L1 rows with 0% false alarm on 4 of 5 tasks (BWOR 1/21).

### Quoted examples
Sampled with Random(0), Qwen3-8B. Each is: id seed | gold vs answer | label | signals | objective line of the program.
- L1 (loss), BWOR: `bwor-BWOR-029 s3 | gold 4240.0 vs 8000.0 | E-other (formulation) | sig d_diff | objective = solver.Objective()`. The CHEAP call cost about 1.3k tokens and THINK was right.
- L1 (loss), BWOR: `bwor-BWOR-050 s1 | gold 126.2 vs No Best Solution | C | sig - | result = linprog(c, A_eq=A_eq, b_eq=b_eq, ...)`.
- L2 (loss), LogiOR: `logior-prob_044 s3 | gold 5252000.0 vs 10110000.0 | E-other | solver.Maximize(total_profit)`.
- L2 (loss), LogiOR: `logior-prob_053 s1 | gold 48.0 vs NBS | C`.
- G1 (win), BWOR: `bwor-BWOR-010 s1 path cheap | gold 425.0 | FB-1>T 425.0 (1008 tok) | THINK 1120.0 (7356 tok, finish stop)`.
- G1 (win), LogiOR: `logior-prob_042 s1 path cheap | FB-1>T 730.0 (703 tok) | THINK no value (10154 tok, stop)`.

There are 20 L1 + 20 L2 per task in `results/read.md`; BWOR has only 6 L2 rows and optibench 18, so all of those are listed. Logits, margins and probabilities are not stored in the E-0239 rows, so no signal values from them are reported. Finish reasons are reported instead: THINK finish=length on L3 rows for 8B is 10 / 11 / 39 / 43 / 51 for optibench / MAMO / BWOR / LogiOR / optc (`results/extra.md`).

## Deviations from the prereg
- **E sub-labels "constraint missing" and "data misread"**: E-0238's classifier has no rule for "constraint missing". Those rows stay inside "E-other (formulation)". "Data misread" is reported as the classifier's "scale / units" label only. Rows outside E (C "No Best Solution", D) are shown under their classifier category. This changes no counts, only the label names.
- **Signal (b)**: the returned variable values are not stored (stdout is only the objective). (b) is therefore "integer wording AND (no integer variable declared OR non-integer answer)", with both components reported.
- **Signal (c)**: uses only maximi[sz]e / minimi[sz]e wording. scipy programs are treated as "sense unknown".
- **Signal (d)**: uses C_s' with s' = s%3+1, the same pairing as E-0243's DIFF.
- **Rows read**: only `nlp_data/rloop_raw/E-0239/raw` (which E-0243 uses; replay identity is exact). The host_gpu-server copies were not needed.
- **Re-run location**: Slurm CPU nodes were all draining, so the re-run ran in gpu-server sj_nlp (CPU). Its sandbox.py and run_nlopt.py are identical (sha256) to the host's.
- **Extra fact**: "answer == NBS" is reported as an additional fact, not one of the registered signals.

## Problems / what a fix round needs
- None blocking.
- `jobs.jsonl` holds an `E-0249-rerun-smoke` row that was never launched because the staging command failed before launch. A follow-up `not_launched` line records this, and it was relaunched as `E-0249-rerun-smoke2`.
- The gpu-server staging copy at `/NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0249` (code, rerun_in, rerun_out, logs) remains; `process/gpu-serverq/clean_host.sh E-0249` cleans it when the experiment is closed.

## Calls
- 2026-12-07 · exec_1:
  - Implemented and ran E-0249 end to end: stage 1 decomposition, E? re-run on gpu-server, finalize, score.
  - Files: `experiments/E-0249/{report.md, jobs.jsonl, verdict.json, code/*, results/*}` and gpu-server `/NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0249/` (staging).
  - No files changed elsewhere in the project.

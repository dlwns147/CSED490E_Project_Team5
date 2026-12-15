# E-0127 LENGRADE-R: execution report

E-0127 asks whether the proof grader (gpt-oss-120b) accepts longer proofs of the same problem more often than shorter ones, within each human-label class. It ran a CPU analysis of 3,496 stored verdicts (4 sets, 660 problems with >=3 proofs) and a fresh arm of 450 strict 0-7 judgments (S3+S4). The planted-gap, join, permutation-null and parser unit tests passed. The fresh-parser rate test (>=95%) failed with E-0114's parser (94.4%) and passed after a documented parser v2 (100%). Two of the three decision contrasts have MDE above 10 pp (estimated before any verdict was read), so they are descriptive only.

All numbers below come from `results/stored.json`, `results/feasibility.json`, `results/kat.json`, `results/fresh_analysis.json` (parser v2), `results/fresh_analysis_v1.json` (parser v1) and `results/metrics.json`. One run, one seed (sampling seed 127, judge seeds crc32(pid|j)); no seed replication. "d" = acceptance of the longest third minus the shortest third within problem, averaged over common-support problems, 95% bootstrap CI (2,000 draws over problems), in percentage points (pp).

## Commands
- CPU: `rloop job --exp E-0127 --gpus 0 -- srun ... lengrade.py --stage cpu` (one-item check: `--limit-problems 1 --out results/onitem/lg1.json`)
- GPU: `rloop job --exp E-0127 --name e0127 -- bash poc/slurm/job.sh .../code/e0127_lane.sh` (RTXPro6000, node n95, gpt-oss-120b, vLLM, max_model_len 65536). Lane: server up (135 s), `--stage fresh --n 1` (one-item), then the full 450 with an issue deadline at lane start + 1500 s.
- `lengrade.py --stage final --parser v2` (and `--parser v1` for the sensitivity), `code/figs.py`, `rloop precheck --exp E-0127` (passed).
- Files: code/lengrade.py, code/e0127_lane.sh, code/figs.py. Logs: results/logs_txt/.

## Design as implemented
- Problem key = (set, pid); strata inside a problem by characters (ties by j): k = round(n/3); S = k shortest, L = k longest, M = rest; problems with n<3 excluded (13 of 673; 660 used). Estimator: per class, mean over problems that have a resolved proof in both S and L of (mean accept L - mean accept S); null verdicts excluded from the mean, with bounds (null=reject / null=accept) reported.
- Generator field exists (`model`). Problem-by-generator cells with >=3 proofs: 60 (all from S1, o4-mini-high, 8 proofs each); all other cells have 1 proof. The within-cell contrast therefore covers S1 only.
- Fresh sample (labels, lengths, sanity-set exclusion only; 40 E-0114 sanity proofs excluded): 150 human-valid and 75 human-invalid problems, one S and one L proof each = 450 judgments, random submission order. E-0114's strict prompt, medium effort, temperature 0.7, max 16,000 tokens. ge5 = score >= 5; strict7 = score == 7.

## Known-answer tests
| Test | Result |
|---|---|
| 1 planted gap (0.10 S vs 0.25 L, 50 synthetic reps) | mean d = 14.8 pp (target 15 +/- 4): pass |
| 2 permutation null (20 within-problem length permutations) | CI covers 0 in 20/20 (needs >=18): pass |
| 3a join integrity | every stored (pid,j) matches exactly one item, no duplicates, all files fully covered: pass |
| 3b fresh parser >= 95% rows scored | parser v1 (E-0114's): 425/450 = 94.4% FAIL; parser v2: 450/450 = 100% pass |
| parser unit test | pass |

## Feasibility (computed before any verdict was read; assumed false-accept 0.12, valid accept 0.85, P(7/7)=0.60, rho 0-0.5; MDE = 2.8 x bootstrap SD)
| Contrast | Worst-case MDE (pp) | Confirmatory (<=10)? |
|---|---|---|
| stored paired false-accept gap (373 problems) | 5.5 | yes |
| within-cell false-accept gap (49 problems, S1 only) | 12.7 | no, descriptive |
| fresh threshold interaction, human-valid (150 problems) | 14.1 | no, descriptive |

## Results
| Quantity | Predicted (win / kill) | Observed | Seeds |
|---|---|---|---|
| STORED_MED abs paired d false-accept (invalid class), pp | win >10, kill <5 | 1.30 (signed d = -1.30, CI -4.92 to +2.50, 373 problems) | 1 |
| FRESH_STRICT abs threshold interaction, valid class, pp | win >10, kill <5 | 0.67 (d7 - d5 = +0.67, CI -5.33 to +6.67, 150 problems) | 1 |

Other numbers (stored medium effort unless stated):
- Valid class, stored: d = +2.06 pp (CI -2.83 to +6.63, 259 problems). Pooled descriptive gaps: invalid -1.05, valid +2.77 pp. Null verdicts: 1 of 3,236 rows in S/M/L; bounds change d by at most 0.14 pp.
- Low-effort stored (S1, S3, S4): invalid d = -5.76 pp (CI -9.89 to -1.63, 327 problems); valid d = -11.64 pp (CI -18.08 to -4.80, 212 problems). Medium effort on the same subset: -1.17 and +1.81 pp.
- Within-cell (S1, o4-mini-high only): invalid d = +1.36 pp (CI -7.82 to +10.88, 49 problems); valid d = +1.96 pp (CI -16.69 to +19.61, 17 problems). Generator confound across the whole corpus (C-0210) is unresolved: other cells have 1 proof.
- Problem-fixed-effects slope per doubling of length, stored medium: invalid +0.22 pp (CI -0.30 to +0.79); valid +4.84 pp (CI +1.51 to +8.30).
- Fresh arm, parser v2, d5 / d7 (pp): valid +4.67 (CI +0.67 to +8.67) / +5.33 (CI -2.00 to +12.00); invalid -5.33 (CI -17.33 to +5.33) / 0.00 (CI -9.33 to +9.33); invalid-class interaction +5.33 (CI -4.00 to +13.37). Rates (S / L): valid >=5 94.0 / 98.7%, 7/7 84.0 / 89.3%; invalid >=5 29.3 / 24.0%, 7/7 14.7 / 14.7%.
- Same 450 proofs under the stored medium-effort judge: valid d = +2.67 (CI -4.00 to +9.33), invalid d = +2.67 (CI -6.67 to +12.00).
- Fresh traces: 450/450 finish_reason = stop, 0 errors, 0 length truncations (cap 16,000). Mean completion tokens: S invalid 1,546, S valid 1,507, L invalid 1,720, L valid 1,590. Score histogram (v2): 0:33, 1:21, 2:30, 3:18, 4:19, 5:22, 6:25, 7:282. Stored judge output tokens (mean): S 928, M 1,035, L 958; stored finish reasons and requested limits were not saved.
- Parser v1 sensitivity (25 rows unscored, dropped): valid interaction -0.69 pp (CI -6.25 to +4.86, 144 problems), invalid +7.02 (CI -3.51 to +17.54).

## Deviations from the prereg
1. The prereg parser (E-0114's, with the C-0202 fix) scored 94.4% of fresh rows, below the 95% KAT 3. The 25 misses are formats such as "Score (0 - 7):** 3/7", "Total: **0/7**", "\boxed{6/7}". I added a fallback parser v2 (reads N/7 or "N out of 7" in the final channel, prefers lines with total/score/overall/earn/mark/grade, ignores "perfect ... 7/7") and re-scored the saved responses with no new generation. I read all 25 fallback scores against the response tails and they match the stated scores. The v2 verdict regex also gained a word boundary (one row "\boxed{\text{VALIDITY: INVALID}}" had read as VALID; verdict does not enter ge5 or strict7). The v1 results are in results/fresh_analysis_v1.json. metrics.json uses v2.
2. Two of three decision contrasts have MDE > 10 pp, which the prereg decision table maps to "underpowered, redesign before more fresh judging". The prereg's own budgeted 450-judgment fresh arm was run as written (0.17 GPU-h) and is reported descriptively; no further fresh judging was done.
3. The prereg said "about 450 judgments"; exactly 450 were run. P(7/7 | valid) = 0.60 in the feasibility step is my planning assumption.
4. A note on the one-item check: the first CPU one-item run wrote to node-local /tmp and was lost; it was rerun to results/onitem/ (kat_pass false there is expected with 1 problem).

## Resources
Slurm job 1714590 (RTXPro6000, 1 GPU): 618 s elapsed, gpu_h = 0.172 (measured, results/jobs.jsonl), under the 0.75 cap; the server was stopped and the container removed by the job's cleanup. CPU jobs: seconds. Figures: results/figures/length_gap.png, results/figures/judge_tokens.png (listed in results/figures.yaml).

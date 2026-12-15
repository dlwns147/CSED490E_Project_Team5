# E-0131 LENGRADE-R2: execution report (stopped at known-answer test 2; infeasible as written)

E-0131 is the follow-up to E-0127 (rubric-matched length test of the proof grader): the same stored gpt-oss-120b verdicts, restricted to label-aligned proofs without gemini-pro-2.5, plus a within-problem family-affinity contrast. It is CPU only. The run stopped before any stored verdict was analysed because known-answer test 2 (planted length gap) failed its second criterion, which makes the outcome "infeasible" under the prereg's decision rule. No length or family estimate was computed or read. GPU-h used: 0.

Numbers below come from `results/kat_gate.json`, `results/scan_summary.json`, `results/kat2_diag.json`, `results/misalign_reads.json`.

## What ran
- `code/lengrade2.py` imports `E-0127/code/lengrade.py` (load_items, assign_strata, struct, est, boot, synth, analyse). Stages: `scan` (alignment scan), `cpu` (join check, KATs, power gate, then the stored-verdict analysis).
- Commands (all through `rloop job --exp E-0131 --gpus 0 -- srun -J nlp_<name> -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=8G .../lengrade2.py ...`): names lg2scan, lg2one (one-item, `--limit-problems 1`, ran without error), lg2cpu (full run, exit code 2 at the KAT stop), lg2diag (diagnostic).
- Inputs confirmed by listing: sel_items.json, opc.jsonl, E-0127 proofs.json and lengrade.py, E-0128 prereg.md (E-0114 judge.jsonl for the PPV step). `opc.jsonl` has `solution`, `label`, `model_id` but no `score` list, so alignment rule (c) was not applied ("source unavailable"), as the prereg allows.

## Alignment scan (verdict-independent)
- 3,262 proofs (sets S1, S2test, S3, S4); 155 flagged (rule a, under 400 characters: 115; rule b, failure-notice regex: 56); 14 flagged are human-valid.
- KAT 1 passed: S3 matharena_hmmt/hmmt_feb_2025_14 attempt j=2 (qwen3_235b_a22b, 141 characters, "The model was unable to solve this problem...") is flagged (rules a and b).
- I read all 14 flagged human-valid proofs (heads, tails and the regex matches). 1 is confirmed misaligned (that qwen row); 13 are confirmed fine (full proofs that contain the phrase "no solution(s)" in the mathematics). Record: results/misalign_reads.json.

## Known-answer tests and power gate (structure on ALIGNED_NOGEM; synthetic verdicts)
| Test | Result |
|---|---|
| 1 alignment flags the known row | pass |
| 2 planted length gap (200 reps, Bernoulli 0.10 / 0.25) | mean 15.20 pp (within 15 +/- 2: pass); replication SD 3.12 pp vs gate SD 2.28 pp, ratio 1.37 (needs within 25%): FAIL |
| 3 planted family effect (0.08 vs 0.14) | mean risk ratio 1.76 (target 1.75 +/- 0.3): pass |
| 4 nulls (20 length permutations, 20 family-label permutations) | covers 0 in 19/20 and 20/20: pass |
| 5 join integrity | pass (3,262 of 3,262 rows match one item, no label mismatch); 470 low-effort rows missing |
| Power gate (worst case over rho 0, 0.25, 0.5; MDE = 2.8 x bootstrap SD) | length 6.4 pp, family 5.3 pp: both feasible (limit 10) |

## Why this is reported as infeasible, and the exact fix
The prereg requires every known-answer test to pass before any result is read and maps a failure to "Infeasible; next stage D (repair the failing test)". The only failing criterion is the replication-SD check, which compares the SD of the planted-gap estimates (rates 0.10 / 0.175 / 0.25) with the gate's bootstrap SD, which is computed at a single null rate of 0.11. Those two SDs measure different variances. Diagnostic (`code/kat2_diag.py`, structure only, not a prereg test): at the planted rates the bootstrap SD is 2.78 pp against a replication SD of 2.66 pp (ratio 0.96), and the mean estimate is 15.19 pp. Suggested change for the prereg owner: compute the comparison SD at the planted rates (or state the 25% tolerance against that SD). Nothing else in the design needs to change. I did not edit the prereg, relax the test myself or read any result.

## Deviations
- Stopped at KAT 2; the length contrast, family contrast, implied PPV shortfall and sensitivity analyses were not run on stored verdicts (code for them is written in lengrade2.py and ran only on the 1-problem one-item check, which had no usable data).
- KAT 4 uses the stored verdicts under permuted labels (no unpermuted estimate was formed); the prereg pseudocode lists KATs before loading verdicts.
- `results/metrics.json` was not written (no prediction metric was computed). `stored.json` holds only the alignment, join, gate and KAT output.

GPU-h: 0 (no GPU job). CPU jobs: seconds each.

status: running        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0214

Bank launched as 8 detached Slurm shards (RTXPro6000), all PENDING (Priority) at 2026-12-05 18:46 KST:
E-0214-bank-s0 … s7 = slurm 1732947, 1732948, 1732949, 1732950, 1732951, 1732952, 1732953, 1732954 (rows in `jobs.jsonl`,
logs `results/logs/E-0214-bank-s<i>.log`). When all 8 have ended with rc 0, run `bash code/finalize.sh`. It scores the bank and writes `verdict.json`.
The `verdict.json` now on disk is stale, left over from the earlier infeasible round. finalize.sh overwrites it.

## Placement update (PI brief, 2026-12-05 ~19:05 KST)
Shards s6 and s7 moved from Slurm (PENDING) to gpu-server GPU 7 only. Slurm 1732953 and 1732954 cancelled after the s6 gpu-server run started (rows marked `cancelled`).
- gpu-server container sj_nlp, pid 3429217 (`code/gpu-server_shards.sh`: s6 then s7, same `code/lane.sh bank <i> 8`, START/EXIT stamps in `results/logs/E-0214-bank-s{6,7}.log` on gpu-server).
- s6 started 1796466210 (server ready, 390 requests, par 64). s7 follows s6 in the same script. Other Slurm shards s0-s5 unchanged.
- Inputs pushed to the gpu-server workdir: `code/`, `results/bank_bank.jsonl` (sha256 matches), `results/sizing.json`. Model from /SSD in the container.
- Detached login-node watcher `code/gpu-server_pull.sh` (pid 1534241): when each shard's EXIT stamp appears it pulls the log, `results/export/bank_a16k_s<i>.jsonl.gz` and `results/gen_stats_bank_a16k_s<i>.json` to the same paths the Slurm shards use,
  appends the jobs.jsonl end row (where ssh:gpu-server gpu 7), then deletes that shard's files on gpu-server. lane.sh itself stops the server and frees the GPU at each end.
- Not yet verified: the pull step has not run yet.

## Milestones
- [x] code written: `code/lpbank.py`, `code/gen.py`, `code/lane.sh`, `code/wrap.sh`, `code/score.py`, `code/test_fixtures.py` (engine era, unchanged);
  new this call: `code/score_pilot.sh`, `code/launch_bank.sh`, `code/sbatch_E-0214-bank-s{0..7}.sh`, `code/finalize.sh` (rewritten)
- [x] sanity tests:
  - (0) bank: PASS (`results/sanity_bank.json`).
  - (1) fixtures: PASS, 33/33 (`results/fixtures.json`).
  - (2) smoke at cap 16,384, 4 instances: rc 0. The 52 rows are parsed and token counts are recorded.
- [x] smoke through the production scorer:
  - `results/per_unit.jsonl` and `results/metrics.json` come from the cap-16,384 smoke (17:09). Code is unchanged since then.
  - `python scripts/score.py experiments/E-0214` runs (`results/score_smoke_kit.json`) and `lock_ok` is true.
  - The win row and the kill row both have a value (best_crossview_gain/ours = 0.25, n = 4). The smoke verdict is hold because units_short is 4 of 80.
- [x] pilot (sanity 3) scored and sizing written before the bank. Details below.
- [x] full run launched (run ids above, in jobs.jsonl)
- [ ] done (finalize.sh → per_unit.jsonl, verdict.json)

## Pilot (24 instances, disjoint from the bank, not in the decision)
Sources: `code/score_pilot.sh` → `results/summary_pilot.json`, `results/sizing.json`, `results/score_pilot.log`.
There were 6 shards at cap 16,384 and par 64, all rc 0. All 312/312 rows are present, with 0 errors and 0 retries.

**Problem outcomes**
- Eligible: 9/24 (e = 0.375).
- All-correct: 8.
- All-wrong: 7.

**Per view**

| view | sample accuracy | missing-answer rate | mean generated tokens |
|---|---|---|---|
| primal | 0.483 | 0.483 | 13,739 |
| dual | 0.552 | 0.427 | 13,500 |
| explicit | 0.458 | 0.542 | 13,945 |

**Pilot within-problem AUROC (9 eligible problems; pilot only, not in the decision)**

| reward | wAUC |
|---|---|
| r_X | 0.889 |
| r_W | 0.778 |
| r_P | 0.889 |

From these: gain_X = gain_P = 0.111, dual_vs_explicit = 0.0. Pooled AUROC: X−P = 0.009, X−W = 0.0.

**Throughput**
- 1,055 generated tok/s per GPU (pooled tokens over pooled generation seconds; 4.28M tokens in total).
- 178.5k generated tokens per instance.

## Sizing (`results/sizing.json`, written before the bank)
- N = ceil(90 / 0.375) = **240**, below the cap of 400. Expected eligible = 90.
- The generation need is 11.28 GPU-h. The budget is 14 GPU-h, so the run is **not blocked**.
- The 8 bank shards take 30 instances each.
- Note: score.py's overhead term came out as 0. It compares one pilot job's wall time (777 s) with the longest pilot generation time (869 s), so the subtraction went negative.
  - Measured pilot shard overhead (wall time minus generation time; vLLM start/stop) is about 2–4 min per job.
  - With 8 shards this adds about 0.3–0.5 GPU-h, for an estimated total of about 11.6–11.8 GPU-h. That is still under 14.

## Deviations from the prereg
- The cap of 16,384 and the 14 GPU-h budget follow the prereg amendment (`prereg_changes.jsonl`).
- Concurrency is 64 per server, as the amendment allows.
- The bank runs on Slurm RTXPro6000 only; no gpu-server GPU ids were assigned in this brief.
- None of these change what the win and kill rows compare.

## Problems / what a fix round needs
- If any shard ends with rc ≠ 0 or rc 3 (rows with errors), rerun the same shard with the same sbatch script. gen.py resumes and keeps the finished rows.
- If the completed bank gives fewer than 80 eligible problems, the result is HOLD (prereg rule).
- No files outside `experiments/E-0214/` were changed. Raw rows go to `~/SJ/POSTECH/nlp_data/rloop_raw/E-0214/gen/`, and the pilot raw files were copied there.

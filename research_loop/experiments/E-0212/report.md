status: running

## What was run
- Earlier executor (not redone): sanity fixtures, smoke, smoke_ipp jobs all rc 0; `results/smoke_check.json`, `results/sanity.json` exist.
- tausel job `20261205-163033_a70f19_tausel` finished (60 lp files, 20 units per tau). Frozen `results/tau.json`: tau = 8000 (exact acc on 10 engineering problems x seeds 211,212: tau2000 0.10, tau4000 0.15, tau8000 0.20; mean gen tokens 14996 / 14392 / 13883).
- Full run started detached, `--profile gpu` (gpu-server first, then Slurm RTXPro6000), 8 jobs, one per shard of the 4 eval shards in the E-0185 manifest:
  fork_0..fork_3 (prefix + 6 fork arms) and comp_0..comp_3 (RESTART-T tau=8000 + SHORT-1@2), seeds 211,212, via `bash experiments/E-0212/code/e212_lane.sh {fork|comp} k/4`.
  Job names carry the timestamp prefix `20261205-1654xx_*_{fork,comp}_k`; logs in `results/jobs/`, records in `results/jobs.jsonl`.
- `code/finalize.sh` (already written): moves raw rows to ~/SJ/POSTECH/nlp_data/rloop_raw/E-0212 and runs `e212_analyze.py` to write `results/metrics.json`, `results/per_unit.jsonl`, `results/analysis.json`.

## Deviations
- Sharding is fixed at 4 eval shards by the manifest (not more GPUs per arm); 8 jobs = 4 fork + 4 comp. No change to units, arms, seeds, or budget.
- Starting jobs: the first `python -m rloop` try used system Python 3.9 (syntax error in engine), re-run with ~/venvs/rloop/bin/python. No effect.

## Sanity / smoke
- Smoke check passed earlier (`results/smoke_check.json`); sanity outputs in `results/sanity.json`. Not re-run.

## Changed files outside the experiment
None.

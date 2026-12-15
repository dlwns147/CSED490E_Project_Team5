status: infeasible
# Report E-0266
## Close (PI, 12-14): stopped at probe p1, before review 1
Probe p1 (results/probes/p1.md, development IDs only, not audited) measured the feasibility facts the prereg asked for.
WIN (+3.0 pt over E in a MAMO cell) is unreachable on the measured facts:
- False flags on correct runs 46-82% (single arms, MAMO cells; P+S up to 95%); recall on silent wrong 30-58%.
- Retry smoke: P recovered 1 of 18 flagged-wrong runs (4 cells), blind A 0/18; damage P 1/17 (q4b MAMO), 1/18 (q8b MAMO);
  retries left no answer in 35-80% of runs.
- Bound (PI arithmetic, recovery upper 95% Clopper-Pearson of 1/18 = 0.27, measured damage): max gain vs E =
  UB x 0.27 - flagged-correct share x damage: q4b MAMO P +0.5, S +0.5, P+S +0.6 pt; q8b MAMO all arms < 0. Below +3.0.
- D not built (slot binding 28/40 = 70% < 90%). FB-1>T base rows recoverable (O5 fallback not needed).
Decision: abandon before review 1 (every reachable outcome is HOLD or KILL -> FB-1>T stays); Codex review spend avoided.
Limit: the recovery bound pools the 18 flagged-wrong retry runs of four cells (per-cell counts 0/3, 0/8, 0/2, 1/5).
## Breakdown and outputs
results/probes/p1.md sections 1-6 (per model x task).
## Against published work
Not reached. NEMO's loop fixed 11/15 flagged solutions with o3 (published); Qwen3-4B/8B here 1/18.
## Cleanup
Executor removed gs07 copies and servers (GPUs 4-7 at 1 MiB); kept code/ and results/probes/.

## Calls (p5)
- 2026-12-14 probe p5 (gpt-oss-20b THINK with reasoning saved, gs07 GPUs 6/7): wrote code/p5_*.py, p5_run.sh; results/probes/p5.md, p5_rows.jsonl, p5_tables.md, p5_units*.jsonl, p5_mech.json; jobs.jsonl lines; nlp_data/rloop_raw/E-0266_p5 (outside).

## Calls (p7)
- 2026-12-14 probe p7 (Qwen3-4B/8B THINK with reasoning saved, all CHEAP silent-wrong units, gs07 GPUs 4/5/6/7, stopped at the 4 GPU-h cap with 288 of 926 units missing): wrote code/p7_*.py, p7_run.sh; results/probes/p7.md, p7_rows.jsonl, p7_tables.md, p7_classes.json, p7_units.jsonl, p7_in_*.jsonl, p7_digest_*.txt, p7_analyze.out, p7_mech.json; jobs.jsonl lines (4 runs, stopped_at_gpu_hour_cap); nlp_data/rloop_raw/E-0266_p7 (outside, 15 MB). Deleted gs07:/SSD/sj_nlp/probe_e266_p7.

## Calls (p8)
- 2026-12-14 probe p8 (finish p7's missing Qwen units, gs07 GPUs 4-7, 4 x 22.8 min = 1.5 GPU-h cap): wrote code/p8_split.py, p8_run.sh, p8_analyze.py, p8_classes.py; results/probes/p8.md, p8_tables.md, p8_rows_all.jsonl, p8_classes.json, p8_in_*.jsonl, p8_analyze.out, p8_classes.out; jobs.jsonl lines. 200 of 288 units generated; 88 still missing.

## Calls (p9)
- 2026-12-14 probe p9 (THINK with reasoning saved on BWOR, LogiOR, optc; gpt-oss complete 362 units, Qwen 187 of 335 units, gs07 GPUs 4-7, generators killed by pid at the 3 GPU-h cap; no Slurm): wrote code/p9_*.py, p9_run_*.sh, p9_chain.sh; results/probes/p9.md, p9_rows.jsonl, p9_tables.md, p9_classes.json/.out, p9_analyze*.out, p9_units*.jsonl, p9_in_*.jsonl, p9_digest_*.txt, p9_mech.json; jobs.jsonl lines (8 runs); nlp_data/rloop_raw/E-0266_p9 (outside). Deleted gs07:/SSD/sj_nlp/probe_e266_p9.

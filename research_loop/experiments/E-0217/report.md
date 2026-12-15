status: running

# E-0217 report (panel = 5 tasks per the PI amendment)

## Running (main seeds, kit era)
| run_id | where | seeds | log |
|---|---|---|---|
| E-0217-main_qwen_s2_5 | slurm:1732800 (RTXPro6000) | 2,3,4 | results/logs/E-0217-main_qwen_s2_5.log |
| E-0217-main_oss_s2_5 | slurm:1732801 (RTXPro6000) | 2,3,4 | results/logs/E-0217-main_oss_s2_5.log |
| E-0217-main_qwen_s5_8 | slurm:1732802 (RTXPro6000) | 5,6,7 | results/logs/E-0217-main_qwen_s5_8.log |
| E-0217-main_oss_s5_8 | slurm:1732803 (RTXPro6000) | 5,6,7 | results/logs/E-0217-main_oss_s5_8.log |

- Submitted 2026-12-05 ~18:03 KST by `code/launch_main_kit.sh` (sbatch scripts in `code/sbatch/`, code_rev 3bb12db6b0f384a8). At submission check all 4 were PENDING (reason: Priority); none had started yet, so no START stamp existed at hand-off.
- Raw: nlp_data/rloop_raw/E-0217/main_{qwen,oss}_s{2_5,5_8}.jsonl. Seeds 2..7 (6 seeds x 2 modes x 5 tasks); pilot seeds 0,1 not reused.
- When all 4 end with rc 0: run `code/finalize.sh` (CPU Slurm job: `-p cpu-max16,cpu-max10,cpu-max24 --qos=nogpu --gres=none`) -> `results/metrics.json`, `results/per_unit.jsonl`, `results/main_analysis.json`; then `python scripts/score.py experiments/E-0217 --out experiments/E-0217/verdict.json`.

## Pilot (seeds 0,1; jobs pilot_qwen slurm:1732709, pilot_oss slurm:1732710, both rc 0)
- Scored by `E-0217-pilot_score` (slurm:1732796, cpu, rc 0; `code/pilot_score.sbatch` -> `code/pilot_score.sh`): 100 generation rows processed. Output: `results/pilot_analysis.json`, `results/pilot_analysis_traj.json`, `results/sizing.json`.
- Pilot arms (5 tasks x 2 seeds x 2 modes = 20 trajectories per arm; success / mean charged tokens):

| arm | success | tokens |
|---|---|---|
| OURS | 0.75 | 3774 |
| TEAM | 0.20 | 2456 |
| OSS-1 | 0.40 | 1952 |
| LEAN-FIRST-4 | 0.85 | 4177 |
| GUARD-4 | 0.75 | 3774 |

- Hull weights at OURS' tokens: {GUARD-4: 1.0}. Pilot gain vs hull 0.0, CI [0.0, 0.0]; per-task gain 0.0 on all 5 tasks.
- OURS selected the same draw as GUARD-4 in 20/20 pilot trajectories (identical success and tokens per trajectory): the countermodel veto changed no selection in the pilot.
- OURS per-task success: expanded_left_cover_bound 0.5, matching_projections 0.5, submatching_cover_bound 1.0, submatching_projections 0.75, weak_duality 1.0.

## Sizing (`results/sizing.json`, code/sizing217.py, 150 sims x 150 inner bootstraps)
- p_decide = 1.0 at n = 6, 9 and 12 -> chosen_n_seeds = 6 (smallest n reaching >= 0.7, the registered rule).
- sd_gain ~ 0 (2.8e-17) at every n, because OURS == GUARD-4 in every pilot trajectory, so resampled gain has no noise.
- Fact about the simulation output: with true gain set to exactly 0.15, every simulated replicate was counted as KILL (p_win 0.0, p_kill 1.0), i.e. the point gain landed at the 0.15 boundary and the floating-point comparison fell on the kill side. p_decide (win or kill) is 1.0 either way, so the chosen n is unaffected.

## Earlier milestones
- Stage 0 inventory (5/5 scorable, amended gate), sanity (0) reference backend 5/5 b_t=1, (1) 18/18 stored teammate verdicts agree, (3) planted unfaithful refuted 5/5: `results/inventory.json`, `sanity0_reference_backend.json`, `sanity_cpu.json`.
- Smoke (matching_projections, seed 0): smoke_qwen, smoke_oss, smoke_score rc 0; success ours 0.5 @3452 tok, team 0.0 @4656, oss1 0.5 @1829, lean4 0.5 @4272, guard4 0.5 @3452 (`results/smoke_analysis.json`). `results/metrics.json` / `per_unit.jsonl` currently hold the smoke numbers. finalize.sh overwrites them.
- Fix round: the first pilot attempt failed (rc 1) because lane217.sh ran outside the project docker image. The fix was to wrap it in `poc/slurm/job.sh`.

## Notes
- Kit era: `code/launch_main_kit.sh` replaces the engine-era `code/launch_main.sh`. It uses the same lane217.sh / gen217.py args and seed rule, with sbatch on RTXPro6000 per the brief, START/EXIT stamps, and kit jobs.jsonl rows. `code/finalize.sh` now globs only main_{qwen,oss}_s*.jsonl. The analysis code is unchanged.
- GPU budget used so far (pilot): ~0.11 GPU-h (+ smoke).
- No deviations from the (amended) prereg. No files changed outside experiments/E-0217/.

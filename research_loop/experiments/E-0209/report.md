status: done

# E-0209 report (pilot stopped at the precision gate: HOLD)

**Outcome.** The registered precision gate failed on the 24 development theorems, so the 128-theorem eval panel was NOT run (per prereg: "otherwise stop as HOLD (pilot) and report the projected size needed"). `results/metrics.json` / `per_unit.jsonl` hold the 24 dev theorems (metric `gain_vs_hull`, group `ours`, plus `success` / `tokens` per arm); `code/finalize.sh` regenerates them.

**Gate numbers (dev, 24 theorems x 2 wordings x 4 fresh draws, `results/dev_summary.json`).**
- Paired SD of per-theorem gain_vs_hull: 0.2346; projected 95% half-width at n=128: 1.96*SD/sqrt(128) = 0.0406 (> 0.03 required). Bootstrap-SE version (hull recomputed per resample): 0.0390. Gate fails either way.
- Theorems needed for half-width <= 0.03: about 235 (1.96*SD/0.03)^2. The E-0171 split has only 128 eval and 24 dev theorems, so a larger panel needs new theorems.
- Dev point estimate (not the decision metric, only n=24): mean gain 0.161, bootstrap 95% CI [0.079, 0.251]. Ours success 0.958 at 3,949 mean charged tokens. Hull at that cost mixes guard-4 (0.876) and majority-4 (0.124), weights from the dev panel.
- Arms (success / mean charged tokens): guard1 0.667 / 2,488; guard2 0.771 / 2,942; guard3 0.771 / 3,045; guard4 0.792 / 3,099; majority4 0.833 / 9,951.
- Veto firing rate among guard-passing draws: 0.189. Faithful share among survivors: 0.992 (Lean-verified share also 0.992). Wrong one-shot (draw 1) submissions: 16 of 48; 9 fail the structure guard, 7 are vetoed (refutable), 0 are guard-passing and unvetoed (consistent-but-different). All 192 draws finished with `stop` (no truncation).
- I did not run the simulation of decision probabilities for the win and kill rules that the prereg mentions ("checked by simulation from the dev SD"). The gate decision comes from the half-width formula alone.

**Sanity tests.** (1) PASS: panel frozen in `results/panel.json` (128 eval ids x 2 wordings, hash recorded, expected stored draw-1 success 182/256 recorded before replay); replay of E-0171's stored draw 1 (`E_oss_*`, sample 0) gave exactly 182/256 with 0 per-item disagreements, exact panel membership (`results/panel_replay.json`). (2) PASS: all 60 planted false statements vetoed (genuine countermodel), 0 exceptions, 0 references vetoed (`results/sanity_planted.json`). Smoke check: `rloop smoke E-0209` printed OK (2 dev theorems x 2 wordings x 4 draws).

**What was run (jobs in `results/jobs.jsonl`).** `panel_replay`, `sanity_planted` (cpu); `smoke_gen` (gpu48), `smoke_proc` (cpu); `gen_dev` (gpu48, 192 draws, seeds sha256("E209oss|id|wording|draw")); `proc_dev` (cpu). Code: `code/{common,panel,sanity2,gen209,oss_lane209.sh,proc209,analyze209}.py`, `finalize.sh`. Raw draws and candidate records: `~/SJ/POSTECH/nlp_data/rloop_raw/E-0209/` (`dev_gen.jsonl`, `dev_cand.jsonl`, `dev_grp.jsonl`, class cache copied from E-0171).

**Deviations / notes.**
- Eval generation and the 128-theorem decision not run (registered gate stop). The win / kill rows are therefore not evaluated on the registered panel; `metrics.json` is dev data (24 units).
- Hull: upper concave hull of the 5 baseline points, flat beyond its best point (my reading of "upper concave hull" for a cost above the best point; here ours' cost lies between guard4 and majority4, so this does not matter for dev).
- Guard-only selection: the first guard-passing draw among 1..k, else draw 1 (as registered).
- The first `smoke_gen` submission (job 1731302) outlived my timed-out foreground call and finished normally. I resubmitted it by mistake (job 1731398) and cancelled it with `scancel`; the output file has 16 unique rows.
- Smoke metrics were overwritten by the dev run.

**Changed files outside experiment:** none. Engine note: `python -m rloop` fails under the system python 3.9 (f-string syntax in `rloop/jobs.py:286`); I used the rloop venv python.

status: blocked        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0225

**Blocked before the full run.** The smoke now runs end to end and the scorer checks pass, but two registered conditions fail at the
smoke: (a) sanity test (1), mixed groups >= 30% per arm: **CHECK-RL got 26.6% / 25.0%** in its 2 rounds; (b) the projected cost
(~10 GPU-h for training alone, ~20+ GPU-h total) exceeds the 12 GPU-h budget. The full run was **not launched**. It is ready as
`bash experiments/E-0225/code/launch_full.sh`, so the PI can start it if they accept (a) and (b).

## Fix round (exec_2)
- Smoke 1 (**E-0225-smoke**, slurm 1734003, A6000 n46) ended rc 1. The reward test (53/53) and scorer check (20/20) passed and GOLD
  trained 2 rounds. Then copying the final adapter to $POC_DATA failed: `shutil.copytree` -> `copystat` calls chmod/utime on the
  destination, and the localio stage shim does not redirect those calls. The files themselves were written.
- Fix (`code/lane.sh` only): the adapter is copied with plain `shutil.copyfile` per file. No arm, reward or setting changed. Smoke 1 raw
  output moved to rloop_raw/E-0225/smoke_try1_1734003.
- Smoke 2 (**E-0225-smoke2**, slurm 1734106, A6000 n46, code_rev e34fc8ab95e22ce3) ended **rc 0** (13:20-14:24 UTC, 1.06 GPU-h).
  Log: `results/logs/E-0225-smoke2.log`.

## Smoke 2 results
Sanity (0): reward tests **53/53 pass**. Sanity (2): scorer **20/20 stored rows reproduce** (pred, correct); fact source the same 20/20.

Sanity (1): 2 training rounds per arm (Qwen3-4B, A6000; 64 problems x 8 samples per round):

| arm | round | reward | right (monitor) | runs | **mixed** | rollout tok | cut@1536 | s sample / exec / train |
|---|---|---|---|---|---|---|---|---|
| gold | 1 | 0.162 | 0.162 | 0.303 | 0.438 | 391,815 | 15 | 192 / 20 / 166 |
| gold | 2 | 0.113 | 0.113 | 0.266 | 0.391 | 388,729 | 22 | 193 / 24 / 134 |
| check | 1 | 0.105 | 0.188 | 0.344 | **0.266** | 394,894 | 14 | 189 / 19 / 88 |
| check | 2 | 0.078 | 0.154 | 0.268 | **0.250** | 393,276 | 26 | 199 / 19 / 94 |
| maj | 1 | 0.260 | 0.178 | 0.342 | 0.781 | 391,336 | 16 | 182 / 20 / 299 |
| maj | 2 | 0.209 | 0.152 | 0.275 | 0.641 | 387,688 | 23 | 185 / 21 / 228 |

-> GOLD and MAJ pass the registered threshold (mixed >= 0.30). **CHECK fails it in both rounds.** Rollout tokens per round are about
equal across arms (388-395k).

Sanity (3) / production scorer: 2 units (optibench, bwor; seed 1, plus seed 11 for the gate) x 4 arms + BASE-THINK went through
eval_form.py -> analyze.py. That wrote per_unit.jsonl (68 rows) and metrics.json (both now kept as `results/smoke/per_unit_smoke.jsonl`,
`metrics_smoke.json`, and removed from results/ so the full run starts clean). `python scripts/score.py experiments/E-0225` ran
(lock_ok true, verdict hold, units_short 376 required). **Every win / kill row shows a value**: gain_vs_hull 0.5, quick_gain_vs_base 0.5,
quick_gain_vs_maj 0.5, kill quick_gain_vs_base 0.5 (n = 2, meaningless; `results/smoke/score_smoke.json`, `analyze_smoke.txt`).
Smoke deployment: 18 rows, 0 failed requests, 0 retries. finish=length on 5 rows: 4 QUICK rows hit the 8,192 cap (base x2, gold x1,
maj x1) and BASE-THINK on bwor hit 16,000.

## Budget projection (registered: 12 GPU-h)
- Training, 32 rounds x mean s/round on A6000 (incl. exec): gold 365 s -> 3.2 h; check 304 s -> 2.7 h; maj 468 s -> 4.2 h. Total about
  **10.1 GPU-h** (RTXPro6000 may be faster; not measured).
- Deployment: the smoke's 18 single-problem requests took 20.5 min, dominated by the length-capped rows. Full deployment is 376 x 6
  QUICK samples per trained arm (2,256 rows), plus per base seed 752 QUICK + 376 THINK rows (up to 16k tokens). Using the smoke's
  observed rollout rate (~2k tok/s at 256 sequences), and 16 workers being slower than that, this is estimated at several GPU-h more.
  The total is likely **~15-25 GPU-h**. The earlier estimate (0.5 h eval per arm) was not measured.

## Milestones
- [x] code written (code_rev e34fc8ab95e22ce3 for smoke 2; launch_full.sh added after it, so the full-run rev differs only by that file)
- [x] sanity (0) 53/53, (2) 20/20; [ ] sanity (1): **CHECK mixed 0.266 / 0.250 < 0.30 (fail)**; GOLD / MAJ pass
- [x] smoke through the production scorer (per_unit.jsonl written; score.py shows every win / kill row)
- [ ] full run launched: **not launched** (blocked: sanity (1) CHECK + budget)
- [ ] done

## What the PI must decide (smallest changes)
1. Sanity (1) for CHECK. Choose one:
   - Accept 25-27% as close enough and launch unchanged: `cd host/rloop && bash experiments/E-0225/code/launch_full.sh`. It appends 6
     jobs.jsonl lines and sbatches E-0225-train-{gold,check,maj} and E-0225-base-s{1,2,3}; after they end, run
     `bash experiments/E-0225/code/finalize.sh`.
   - Or amend the prereg. Changing the CHECK reward itself (e.g. the partner rule) would change the registered arm.
2. Budget: raise it to ~20-25 GPU-h, or cut deployment (e.g. fewer seeds). The latter changes registered units / seeds, so it needs a
   prereg amendment.

## Code (all in experiments/E-0225/code; nothing outside the experiment folder changed; poc/ not edited)
- `wp_train.py`: copy of poc/wp_train.py; main() rewritten as WP-RL's loop with `--reward gold|check|maj` (LoRA r16, GRPO with no std
  normalisation, 8 samples, 64 problems per round, lr 2e-5, no KL, cap 1,536), Qwen3-4B, 2,048 problems (= 32 rounds, the first 2,048
  of wp_train_items.jsonl in Random(0) order, the same for every arm), logs reward / right (monitoring only) / runs / mixed / rollout tokens per round.
- `rewards.py`: gold = run_nlopt.correct vs gold; check = frozen production gate G (both programs ran, printed a value that is not
  'No Best Solution', same value at run_nlopt tolerance = analyze_ho.ok_ + analyze_hopa.same_word) on a partner drawn uniformly from the
  other 7 group samples; maj = group plurality value among programs that printed a value (ties -> earliest sample). check / maj take no gold.
- `test_rewards.py`: sanity (0) incl. the planted-label test (CHECK / MAJ rewards identical under right / wrong / nonsense gold).
- `run_nlopt.py`, `run_form.py`, `cv_train.py`, `analyze_wprl.py`: copies of poc/ (run_nlopt: RES pinned to the project results/x3, read
  only; others unchanged; analyze_wprl kept for reference, analysis is `analyze.py`).
- `eval_form.py`: deployment = run_form's formx prompt (P_FREE + the frozen label-free fact from the stored pool, selector() unchanged);
  quick (non-thinking, 8,192 max) / think (16,000 max); 16 workers; 3 attempts per request, retries counted per row.
- `check_scorer.py`: sanity (2): 20 stored Qwen3-4B OptiBench formx rows re-run -> same pred and correct; also the fact source matches.
- `analyze.py` (finalize): per_unit.jsonl + metrics.json (both verdicts, hull, gate precision, finish reasons, per set, OR_CLEAN subset).
- `lane.sh` (modes smoke / train <arm> / base <seed>), `sbatch_e0225.sh` (rule-6 stamps + jobs.jsonl line), `finalize.sh`.

## Planned full run (to launch after the smoke passes; 6 jobs, 1 GPU each, -p RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n63)
- E-0225-train-gold / -check / -maj: `sbatch ... code/sbatch_e0225.sh <run_id> train <arm>`: vLLM (0.40 of the GPU) + trainer on
  one GPU, 32 rounds; then the arm's QUICK samples, seeds 1-3 (QUICK) and 11-13 (the gate's second sample), on the 376.
- E-0225-base-s1 / -s2 / -s3: `... base <seed>`: BASE QUICK (seed, seed+10) and BASE-THINK (seed) on the 376.
- Raw rows: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0225/{train,eval}; then `bash experiments/E-0225/code/finalize.sh`.

## Deviations from the prereg
1. Units / OR_CLEAN: OR_CLEAN has no corrected keys; it only drops OptiBench rows outside the expert audit (127 of the 202 kept). The
   prereg's 376 units need all 202, so the decision uses all 376 with the shipped keys; the OR_CLEAN subset (127 + 82 + 92 = 301) is
   reported in metrics.json, not decided. Changes what the rows compare only if the PI prefers the 301 subset.
2. gain_vs_hull: scripts/score.py cannot rebuild the hull per resample. per_unit rows use the full-sample hull weights (and the
   full-sample best CHECK policy); metrics.json also gives the interval with the hull and best policy rebuilt per resample (the prereg's
   rule), and analyze.py's TRAINING verdict uses that one. Hull rule frozen in analyze.py: best mixture of two baselines with mean tokens
   <= CHECK's; below the cheapest baseline, the cheapest baseline's accuracy (no zero-token policy added).
3. "Equal rollout tokens": implemented as the same rounds, problems, group size and 1,536-token cap for every arm (the same rollout
   budget); actual generated rollout tokens per arm are logged and reported, not equalised.
4. GATED's escalation is always the BASE model's thinking with the fact (as the prereg says), for every arm; BASE-THINK rows are shared.

## Next call
- If the PI accepts / amends: `bash experiments/E-0225/code/launch_full.sh` (rules 4-6 built in), then set status running with the run
  ids. After all 6 jobs end: `bash experiments/E-0225/code/finalize.sh`.
- Files changed in this round: `code/lane.sh` (adapter copy), `code/launch_full.sh` (new). Nothing outside experiments/E-0225.

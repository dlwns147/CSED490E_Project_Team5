# Start packet — E-0185 (engine-written; read this first)

Open a file only for what you need next (grep, or Read with offset / limit at the lines below); do not read whole logs (tail / grep them).

## Prereg, operative lines

- Type: diagnostic
- Target claims: C-0290
- Code change: small
- Depends on: none
- Actions: win → release the audited Euler points and their supported matched-cost intervals for later Part A comparisons; kill → record the failed integrity or load condition and keep the affected reference point unavailable.
- Retry because: E-0159, the infeasible Part A frontier run, combined static closure with full-vocabulary entropy probes. The new contrast directly executes static closure and one unforced attempt on gpt-oss-20b. It removes every entropy request and remote tokenizer call and exercises both paths at the intended concurrency before scaling.
- Rival mechanism: Closing reasoning saves charged tokens when the rest of the natural continuation costs more than the forced final response. Boundary overshoot and final-context replay can absorb the saving. The two explanations predict positive versus nonpositive paired token savings on the same problems and seeds.
- Threshold basis: Zero paired gross token savings is the boundary for crediting a cheaper reference. Complete cost and outcome coverage is the acceptance gate. Accuracy intervals describe the reference points. This ticket makes no adoption or non-inferiority decision.
- Size: Use ten engineering problems chosen by ascending SHA-256 hash of `B0-close|<id>` within Euler development. Evaluate on the other 160 of the 170 Euler problems, with seeds 181 and 182 in every arm. The independent unit is the problem. Average paired outcomes over seeds within problem. Before scaling, use the ten dry-run problems and both seeds to estimate paired noise \(s_D\) by problem-clustered bootstrap. Report the projected minimum detectable accuracy difference \(2.80s_D/\sqrt{160}\) and the analogous value for token cost. Relevant paired noise is currently unknown. The conservative planning bound \(s_D\le 1\) for a population accuracy contrast gives an approximate worst-case detectable effect of 22 percentage points versus the unforced arm. The dry-run estimate is uncertain. The panel is sized for reference coverage and precision reporting, with any weakly resolved ordering left open.
- Inputs: `~/SJ/POSTECH/nlp/poc/`, `experiments/E-0159/code/`, `experiments/E-0152/results/model_provenance.json`, `~/SJ/POSTECH/nlp_data/compute/euler_dev.json`, `~/SJ/POSTECH/nlp_data/compute/euler_test.json`, `/SSD/huggingface/openai/gpt-oss-20b` (execution host only). The source and manifests exist locally. A prior serving log confirms the checkpoint path on gpu-server. Verify the assigned lane’s checkpoint and tokenizer against the saved fingerprint before smoke. Use fresh generations.
- Start from: Copy `poc/tir_native.py`'s native Euler generation and grading loop into the ticket's runner. Reuse the request ledger and the final-channel boundary serialization from E-0159's code. Add the two static triggers, local tokenizer, and the CLI below.
- One-item command: From the project root with the lane’s `POC_BASE_URL`, `POC_DATA` and `B0_EXPDIR` set, run `python "$B0_EXPDIR/code/b0_static.py" --mode smoke --items 1 --seeds 181 --workers 1 --arms one,close4000,close8000`.
- Expected fields: Problem, split, seed, arm, checkpoint and tokenizer fingerprints, request IDs, tool-turn boundaries and outputs, per-call prompt, cached and generated tokens, sampled-token log probabilities, finish reason, truncation, final answer, offline grade and failure type.
```predictions
- claim: C-0290
  metric: incomplete_or_unreconciled_keys
  group: heldout
  direction: below
  threshold: 1
  why: "Every scheduled problem–seed–arm key must have a terminal outcome and a reconciled usage ledger."
```

## Earlier attempts

Audit feedback:

# Blocking issues from audit round 1

- The forced call opens the final channel but stops only on the return token, then grades the returned text up to that token without checking subsequent channel transitions. See experiment/code/b0_core.py lines 42–51. The full raw shard 2 file at results/raw_local/full_shard2of4/rows.jsonl line 45 shows that Project Euler problem 984, seed 182, in the 4,000-token arm emitted an analysis-channel Python message inside a response recorded as closed. This violates the preregistered final-only intervention and can change both gross-token savings and accuracy at matched cost. Enforce the final-channel boundary, add a fixture that attempts to reopen analysis or call Python, rerun the affected forced policies, and regenerate the paired estimates. [OBS:experiment/prereg.md] [OBS:experiment/code/b0_core.py] [OBS:experiment/results/raw_local/full_shard2of4/rows.jsonl]
- The disagreement sample identifies an accuracy error in the offline grader. For Project Euler problem 120, the source statement asks for the sum and the stored gold is 333082500. The 8,000-token arm at seed 181 boxed an equality ending in that exact integer with LaTeX digit spacing, and the string matcher marked it wrong. See poc/tir_native.py line 156, poc/run_compute.py lines 224–230, and experiment/results/analysis.json lines 447–462. The exploratory relaxed scorer already changes eight labels, and its input is the extracted box, so it cannot recover an answer that the box parser failed to extract. Complete the disagreement audit against statements, gold labels and retained responses, validate a narrow parser for the accepted answer forms across arms, and regenerate the accuracy and matched-cost intervals with exact-format compliance reported separately. [OBS:experiment/results/analysis.json] [OBS:experiment/code/b0_analyze.py] [OBS:poc/run_compute.py]

## Jobs so far

- `20261205-064222_3f567b_pre` rc=0 1364s gpu_h=0.379009 executor=ssh log=`results/jobs/20261205-064222_3f567b_pre.log`
- `20261205-081525_bec5bf_shard_1` rc=0 3348s gpu_h=0.929994 executor=ssh log=`results/jobs/20261205-081525_bec5bf_shard_1.log`
- `20261205-081525_8d101e_shard_2` rc=1 3561s gpu_h=0.989094 executor=slurm log=`results/jobs/20261205-081525_8d101e_shard_2.log`
  ```
    160/240 keys, 1965s
    170/240 keys, 2175s
    180/240 keys, 2266s
    190/240 keys, 2356s
    200/240 keys, 2506s
    210/240 keys, 2627s
    220/240 keys, 2666s
    230/240 keys, 2792s
    240/240 keys, 2886s
  E185 done full: rows 240, correct 73, reconciled 240, unresolved 0, requests 3050, latency median 2.24s max 146.96s; server usage {'gen_server': 1962919.0, 'prompt_server': 18219586.0, 'gen_ledger_this_run': 1962919, 'rows_total': 240, 'prompt_ledger_this_run': 18219586, 'cached_ledger_this_run': 18037200}
  lane end exit 0; gpu 0 mem 0 MiB 2026-12-05T00:14:12
  lane exit 0 end 2026-12-05 00:14:12 UTC
  script/cleanup.sh activated
  [stage] moved to /home1 and removed /local-data/user/user_nlp_1726677_19979
  user_nlp_1726677_19979
  user_nlp_1726677_19979
  Total reclaimed space: 0B
  Total reclaimed space: 0B
  staged outputs moved to /home1 2026-12-05 00:14:42 UTC
  RLOOP_END_EPOCH 1796429683
  ```
- `20261205-081525_f8a234_shard_3` rc=1 3802s gpu_h=1.056159 executor=slurm log=`results/jobs/20261205-081525_f8a234_shard_3.log`
  ```
    160/240 keys, 2258s
    170/240 keys, 2397s
    180/240 keys, 2482s
    190/240 keys, 2647s
    200/240 keys, 2774s
    210/240 keys, 2847s
    220/240 keys, 2951s
    230/240 keys, 2996s
    240/240 keys, 3103s
  E185 done full: rows 240, correct 40, reconciled 240, unresolved 0, requests 2866, latency median 2.4s max 146.75s; server usage {'gen_server': 2117228.0, 'prompt_server': 17847282.0, 'gen_ledger_this_run': 2117228, 'rows_total': 240, 'prompt_ledger_this_run': 17847282, 'cached_ledger_this_run': 17669680}
  lane end exit 0; gpu 0 mem 0 MiB 2026-12-05T00:18:00
  lane exit 0 end 2026-12-05 00:18:00 UTC
  script/cleanup.sh activated
  [stage] moved to /home1 and removed /local-data/user/user_nlp_1726679_5755
  user_nlp_1726679_5755
  user_nlp_1726679_5755
  Total reclaimed space: 0B
  Total reclaimed space: 0B
  staged outputs moved to /home1 2026-12-05 00:18:29 UTC
  RLOOP_END_EPOCH 1796429910
  ```
- `20261205-081525_02848c_shard_0` rc=1 6533s gpu_h=1.814647 executor=slurm log=`results/jobs/20261205-081525_02848c_shard_0.log`
  ```
    160/240 keys, 2059s
    170/240 keys, 2169s
    180/240 keys, 2317s
    190/240 keys, 2372s
    200/240 keys, 2505s
    210/240 keys, 2563s
    220/240 keys, 2721s
    230/240 keys, 2830s
    240/240 keys, 3082s
  E185 done full: rows 240, correct 55, reconciled 240, unresolved 0, requests 3127, latency median 2.3s max 103.63s; server usage {'gen_server': 2036156.0, 'prompt_server': 18913566.0, 'gen_ledger_this_run': 2036156, 'rows_total': 240, 'prompt_ledger_this_run': 18913566, 'cached_ledger_this_run': 18703536}
  lane end exit 0; gpu 0 mem 0 MiB 2026-12-05T01:02:27
  lane exit 0 end 2026-12-05 01:02:27 UTC
  script/cleanup.sh activated
  [stage] moved to /home1 and removed /local-data/user/user_nlp_1726680_5232
  user_nlp_1726680_5232
  user_nlp_1726680_5232
  Total reclaimed space: 0B
  Total reclaimed space: 0B
  staged outputs moved to /home1 2026-12-05 01:04:14 UTC
  RLOOP_END_EPOCH 1796432655
  ```
- `20261205-100503_b3586e_analyze` rc=0 1s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-100503_b3586e_analyze.log`
- `20261205-100535_2c16bc_analyze2` rc=0 0s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-100535_2c16bc_analyze2.log`
- `20261205-081525_8d101e_shard_2` rc=0 0s gpu_h=0 executor=None log=`results/jobs/`
- `20261205-081525_f8a234_shard_3` rc=0 0s gpu_h=0 executor=None log=`results/jobs/`
- `20261205-081525_02848c_shard_0` rc=0 0s gpu_h=0 executor=None log=`results/jobs/`
- `20261205-100736_fc4101_sanity_rerun` rc=0 0s gpu_h=0.0 executor=slurm log=`results/jobs/20261205-100736_fc4101_sanity_rerun.log`

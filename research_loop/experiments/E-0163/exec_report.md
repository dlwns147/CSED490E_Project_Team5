# E-0163 execution report: paired Part P proof baseline suite (judge-only; efficacy on HOLD)

E-0163 (paired proof baseline suite) ran gpt-oss-120b (high effort, 131,072-token context) on 280 held-out hard natural-language proof problems: single attempts at 16k/32k/48k/96k caps (exact token-prefix replay of one 96k attempt), one critique plus one rewrite (refinement), and best-of-two with a generative verifier. All numbers below are strict-judge validity (E-0114 judge, no human labels yet); the registered human-calibrated bounds are therefore not measured (HOLD). Known-answer tests 6/6 and smoke passed.

## Results (results/summary.json, 280 problems, 1 seed per problem, 95% paired problem-bootstrap, 2000 draws)
| Arm | Judge-valid | Mean charged tokens (in+out) | Completion |
|---|---|---|---|
| single 16k | 0.289 [0.236, 0.343] | 14,302 [13,885, 14,691] | 0.33 |
| single 32k | 0.429 [0.371, 0.489] | 23,180 [21,993, 24,320] | 0.54 |
| single 48k | 0.518 [0.461, 0.579] | 29,033 [27,098, 30,917] | 0.70 |
| single 96k | 0.561 [0.504, 0.618] | 35,579 [32,660, 38,589] | 0.99 |
| refinement (draft 32k + critique 8k + rewrite 32k) | 0.475 [0.418, 0.536] | 31,401 [30,216, 32,587] | 0.54 |
| best-of-two + verifier | 0.496 [0.436, 0.554] | 49,633 [47,573, 51,566] | 0.63 |
| second seed live at 32k (extra) | 0.446 [0.389, 0.504] | 23,011 [21,860, 24,118] | 0.57 |

Matched-cost contrast (judge only, baseline = best single anchor or two-anchor mixture refit in each draw): refinement minus baseline = -0.058 [-0.106, -0.012] (baseline: 0.638 weight on 48k, rest 96k, accuracy 0.533 at 31.4k tokens). Best-of-two costs 49.6k tokens, above the largest measured single-attempt cost (35.6k): off-frontier, no directional verdict.
- Refinement stages: drafts completed within 32k 151 of 280 (129 incomplete drafts end with no submission, score zero); critique completed 151; rewrite completed 144 (7 truncated at 32k). Draft to final transitions (judge): valid to valid 115, invalid to valid 18, valid to invalid 5, invalid to invalid 13.
- Single attempt at 96k: 278 of 280 complete, 2 truncated; median completed length 28.1k tokens. Judge-valid among completed gen0 proofs by length: <=16k 81/89, 16-32k 39/59, 32-48k 25/44, >48k 12/77. Mean tail log-prob of the last 1000 tokens: -0.198 completed, -0.485 truncated.
- Failures: judge grading failures 11 of 581 judged proofs (recorded as grading failures, not invalid); 0 retries; second-seed 32k attempts truncated 121 of 280.
- Active-parameter tokens = mean charged tokens x 5.1e9 (in summary.json). Judge usage (2.45M tokens) is reported separately from arm charges.
- Precision: paired s_D about 0.417 gives a judge-only minimum detectable effect 0.070 at n = 280 (planning resolution 0.07). The human-labelled two-phase precision cannot be projected until labels exist.

## Judge error rates (as in E-0149; E-0137 human labels still pending)
Fixture of 40 human-labelled proofs (results/sanity_judge.json): true accepts 17/20, false accepts 3/20 (balanced accuracy 0.85, 0 ungraded). The historical E-0114 reading was 17/20 and 2/20.

## Replay check (10 dry problems, results/dry_replay.json)
Live cap-32k direct vs replayed 96k prefix vs same-cap repeat: completion agreement 0.9 (replay vs direct), 0.7 (direct vs repeat), 0.8 (replay vs repeat); median first divergence 156 vs 169 tokens. Same-seed runs do not reproduce token-for-token, so replays are labelled conditional on C-0167.

## Blind packet
results/packet (66 problems sampled, capacity 60, stratified by judge disagreement; inclusion probabilities 0.53 draft/rewrite flips, 0.41 seed disagreements / grading failures, 0.15 all-agree strata; 2 problems with no proof need no label). Proofs shuffled, arm and judge metadata removed, identical texts deduplicated. Key (mode 600): ~/SJ/POSTECH/nlp_data/rloop_raw/E-0163/key.json, pointer in results/packet/key_location.txt. Human-calibrated bounds (the two registered metrics) are null until labels exist.

## Commands
`analyze.py tests`; smoke+dry `lane.sh smokedry`; shards `lane.sh shard i/5` (5 shards x 56 problems, ordered by seeded permutation 20261205, first 10 = dry); `analyze.py full ... --draws 2000`. Raw: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0163 (symlinks results/raw_*).

## GPU-hours
- Recorded by the job engine (wall clock including queue wait): total 24.34; failed jobs 5.15 (the first Slurm shards 1-4, which started after about 76 minutes in the queue and failed within seconds because lane.sh ran outside the container); net of failed jobs 19.19 (0.87 smoke/dry + 3.00 shard0 + 15.32 resubmitted shards, the latter also including queue wait).
- Lane-measured (server start to stop, from the lane logs): smoke/dry 0.86 + shards 2.99 + 2.69 + 2.59 + 3.12 + 3.39 = 15.65 GPU-h, within the 16 cap. The recorded figures exceed it only through queue wait counted as GPU time.
- Why the failed jobs "ran 77 minutes": that was Slurm queue time before they started; the failure itself was immediate. lane.sh now re-launches through poc/slurm/job.sh and has an early path check.

## Deviations
1. Evaluation size 280 (16 GPU-h cap) versus 484-576 problems needed for 7 points with full human labels; diagnostic table delivered (affects_decision false).
2. First Slurm shards failed (container missing); rerun under the same names (affects_decision false).
3. Recorded GPU-h 24.34 exceeds the 16 cap because queue wait is counted; lane-measured 15.65 (affects_decision false; PI approved finishing all shards).
4. Refinement draft reuse: draft = prefix of the 96k trajectory of seed 0 (same settings), charged in full; the best-of-two first candidate is the same draft. Critique and verifier at medium effort (locked after the dry run).

## Fix round: rc 1 of the four Slurm reruns
Shards 1-4 (20261205-050206_*) were recorded rc 1 although each log shows 56/56 units, "lane exit 0" and "staged outputs moved". Cause: the EXIT-trap cleanup() in poc/slurm/job.sh ended with a bare `exit`, so the job status was that of its last cleanup command (fixed by the PI as F19). Evidence: results/logs/rc_correction.txt (56 unit files per shard, merged n = 280, missing 0). Four correction rows (rc 0, secs 0, gpu_h 0, correction_of_rc 1) were appended to results/jobs.jsonl; the original rows and their GPU-h are unchanged. No shard was rerun; all numbers are unchanged; the known-answer tests were rerun through the job command (6/6 pass); human-calibrated metrics stay null (HOLD).

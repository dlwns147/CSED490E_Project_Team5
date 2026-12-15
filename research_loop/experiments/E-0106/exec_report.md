# E-0106 execution report (final, after audit round 2) — T05 Pilot 1: does max_tokens change early generation? (gpt-oss-120b, vLLM)

**Summary.** The question: does the `max_tokens` value of an otherwise identical request change its early token distribution or its reproducibility? The registered measurements answer only part of it.
- **Divergence hazard.** With the registered same-window scheduling, cap pairs and identical repeat pairs diverge at rates whose ratio lies within the preregistered margin: hazard ratio 0.99, 95% cluster-robust interval [0.85, 1.14], 180 problem-seeds. The margin was [0.67, 1.5].
- **First-token log-probabilities.** On the registered histories (initial prompts plus logged later solver-call prompts), the exact union-of-top-5 statistic is **imprecise**: +0.0028 nats [−0.0094, +0.0158]. The problem-clustered MDE is 0.018, against a ±0.01 margin.
- **Solo reproduction.** Identical requests sent one at a time reproduce in 1 of 24 cases; the cause is not identified.
- **What this is not.** No result here shows equal distributions.
- **Status.** The experiment is incomplete: it is imprecise on Step 3 and stopped at its GPU ceiling. Total use was 2.034 GPU-h, 0.034 over the 2.0 ceiling.

## Registered results (primary)
| Quantity | Margin | Result | Data |
|---|---|---|---|
| Cox hazard ratio of first divergence, cap pairs (38k vs 8k, 38k vs 1k) vs repeat pairs (38k vs 38k) | interval inside [0.67, 1.5] | 0.99 [0.85, 1.14] | same-window bank: seeds 161–163, 60 problems (40 Euler + 20 MathConstruct), 720 requests, 526 events of 540 pairs |
| Median first-divergence index: repeat / 8k / 1k | — | 74.5 / 79.5 / 73.5 tokens (censored 6 / 4 / 4) | same |
| Step 3: cap-pair minus same-cap-repeat first-token top-5 \|Δlogprob\| (exact union) | interval inside ±0.01 nats | +0.0028 [−0.0094, +0.0158]; problem-clustered MDE 0.018 | 229 registered histories (60 initial prompts + 169 later solver-call prompts), 1,374 probes, 0 union tokens outside the top-20 lists |
| By history kind | — | initial prompts +0.0068; later calls +0.0014 | same |
| Same statistic on the top-5 intersection (sensitivity) | — | +0.0023 [−0.0079, +0.0128] | same |
| Solo identical requests reproduce | ≥ 22 / 24 | 1 / 24 (same-seed pairs split after a median of ~75 tokens; changed-seed pairs after a median of 6.5) | 24 problem-seeds, batch size 1 |

Decision-rule rows reached:
- The hazard-ratio interval lies inside its margin.
- The Step 3 interval crosses ±0.01, so it is **imprecise**. Its one preregistered extension was spent in round 0 on non-registered cut-point histories, and the GPU ceiling is reached. Step 3 is therefore reported as incomplete, not falsified.
- The solo row applies: "differ on more than 2 of 24 — cause unresolved".

## Secondary (round 0; not part of the audited conclusion)
These earlier results are kept for reference only.
- **Globally shuffled banks** (seeds 161–166, 360 problem-seeds): hazard ratio 0.97 [0.87, 1.07]. Medians: repeat 67, 8k 69, 1k 65 tokens.
- **Cut-point histories** (cuts inside the model's own reply; 480): Step 3 +0.0021 [−0.0034, +0.0080] with the intersection statistic, and +0.0018 [−0.0042, +0.0081] with the round-0 bound statistic.
- **Step 0a, stored E-0103 streams** (seed 141, 15 problems, 1,346 positions): the mean \|8k − 38k\| chosen-token logprob before divergence is 0.0143 [0.0122, 0.0185]; 43% of positions are exactly 0.

**Provenance caveat.** Most raw outputs are retained in `results/`:
- solo, bank, bank_ext and hist `.jsonl`;
- step0, fixtures and the earlier analyses.

The lane event logs of the two round-0 GPU lanes were overwritten when the fix lane's files were copied back. What survives for those lanes is their `jobs.jsonl` rows: start and end epochs, written at the time, giving 2,176 s and 1,520 s. That is why these results are secondary.

## Audit items and their status
| Item | Status |
|---|---|
| Final analysis log | `results/logs_txt/job_20261203-192704_b82b70_analyze_fix.txt` and every other job log, as `.txt` (the engine drops `*.log` from bundles) |
| Lane records | Fix lane: `results/logs_txt/lane_events.txt` (both phases exit 0, "lane end"). Round-0 lanes: overwritten, see the provenance caveat. The lanes' ssh job logs are empty because the lanes write to their own files. |
| Readable dependencies | `results/deps/*.txt`: tir_native, tir_submit, llm, run_compute, e0103_core, start_server.sh, serve_gpu.sh. Hashes in `results/inputs_manifest.json`. |
| Step 0 inputs | E-0103 `d8/d38_http.jsonl` and `d8/d38_logprobs.jsonl` (24 MB) stay in `experiments/E-0103/results/real/`, with sha256 in `inputs_manifest.json`. Step 0 is secondary. |
| Problem-clustered MDE (nonblocking) | MDE = 2.80 × SD of the problem bootstrap: 0.018 for the primary statistic |
| Intersection statistic (nonblocking) | Now restricted to the top-5 sets (top-20 lists are cut to their top 5 first) |
| Fixtures for the repaired statistic (nonblocking) | `analysis_fix2.json` → `fixtures_fix`: changing token sets (exact value), missing-token counting, a planted 0.05 cap effect recovered exactly (0.0333 = 2/3 × 0.05), and the tied-time Cox estimate equal to a brute-force Breslow reference (−0.1732). All pass. |
| Wrapper masks phase failures (nonblocking) | No phase failed in this experiment. Future lanes run through the engine's ssh executor, which records the remote exit status. |
| One consistent report | This file. Earlier versions: `exec_report.round0.md`, `exec_report.round1.md`. |

## Deviations
1. **Repair histories.** These come from a separate logged solver run per problem: seed 161, capped at 16k, concurrency 60. Later calls were chosen at the 1/4, 1/2 and 3/4 points of the attempt's request indices. That gave 229 histories instead of 240, so problems have unequal history counts.
2. **Probe logprobs.** The repair probes request 20 logprobs (server --max-logprobs 20) so the union statistic uses exact values. Bank requests use 5.
3. **Seed reuse.** The repair bank reused seeds 161–163. It is not an independent seed replication.
4. **Cox implementation.** Our own (Breslow ties, Lin–Wei cluster-robust variance), checked against a brute-force reference.
5. **GPU ceiling.** 2.034 GPU-h, which is 0.034 over the 2.0 ceiling.
6. **Amended records.** GPU accounting and lane exit statuses were amended after execution: rc is the lane's exit, and the ssh transport code is kept as `rc_transport`.

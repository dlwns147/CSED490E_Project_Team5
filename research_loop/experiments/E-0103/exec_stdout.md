> Fix round note: the "crash" was not a run failure. The manual-exec bridge (tools/manual_exec.py) raised FileNotFoundError while removing a request file the executor had already deleted, after the run had finished successfully. The bridge is fixed (project change F8). Nothing was rerun; the report below is the original execution report, unchanged.

# E-0103 execution report — T05 Stage 0: hard-cap truncation replay and real-server prefix agreement (dry run)

**Summary.**
- The replay code was checked on a mock server.
  - Re-running the unmodified `tir_submit.solve` against a 38,000-token log reproduces a direct hard-capped run (`T.CAP = τ`) in every case: 500 of 500 attempt × cutoff pairs (100 synthetic attempts, 5 cutoffs).
  - The classification, cutoff-rule, policy, inventory and interval fixtures all pass.
- On the real gpt-oss-120b server (default vLLM, tensor-parallel 1, gpu-server GPU 4):
  - the transport inventory, usage and event logs are complete (0 missing);
  - top-5 logprobs cover every generated token;
  - same-seed direct 8,000-token runs never reproduce the 38,000-token run's tokens: 0 of 15 problems, first divergence between token 11 and 476.
- Three items did not come out as predicted:
  - I2d: the server `text` never equals `/detokenize(token_ids)` as is, because the text omits the final stop token's string.
  - I6: not measurable, because no same-seed repeat request reproduced its first response.
  - I8: the batch-invariant mode could not start for this model, so I8 is infeasible.
- About 0.48 GPU-hours were used, against a ceiling of 1.5.

## Question
Two questions:
- Does truncation replay of a fully logged 38k attempt reproduce a direct hard-capped run, on a prefix-consistent mock?
- On the real server, is the logging instrument complete, and do same-seed runs share tokens (prefix agreement)?

## What was run
| Step | Where | Command (through `host/rloop/tools/gpu-server_job.sh`, rows in `results/jobs.jsonl`) | rc |
|---|---|---|---|
| CPU fixtures KA1–KA6 | gpu-server container CPU (same Python venv as the real run) | `python e0103_fixtures.py results/fixtures` | 0 (872 s) |
| Default lane: I6/I3 probe → 15 problems × seeds 141–143 at cap 38k, plus 15 × seed 141 at cap 8k (two processes, concurrently) → server counters → replay | gpu-server GPU 4 | `bash e0103_lane.sh 4 def` | 0 (1,598 s) |
| Second I6 probe (added: see deviations) | GPU 4 server | `python e0103_probe2.py results/real` | 0 |
| I8 batch-invariant lane (`VLLM_BATCH_INVARIANT=1`) | gpu-server GPU 5 | `bash e0103_lane.sh 5 bi` | 1: engine start failed |
| I8 retry with `--moe-backend emulation` | gpu-server GPU 5 | `bash e0103_lane_bie.sh 5` | 1: engine start failed |
| I2d diagnosis (offline tokenizer) and analysis | gpu-server CPU | `e0103_i2d.py`, `e0103_analyze.py` | 0 |

The code is in `code/`; the working copies are in the project's `poc/`. The pieces:
- **Logger.** `LogTransport` is an httpx2 transport wrapper beneath the openai 3.29 client's retry layer. The client's `max_retries` stays at 2 and its timeout at 200,000 s.
  - It records every HTTP attempt with its `x-stainless-retry-count`, seed, max_tokens, prompt ids (incremental suffix plus sha256), response or exception, usage, token ids, finish and stop reason, and top-5 logprobs.
  - The only change it makes to a request is adding `logprobs=5`.
- **Event persister.** It records tokenize calls, tool inputs and outputs, submissions, tool-session restarts, and solver return or exception. Everything is written before the sandbox is cleaned up.
- **Replay.** The unmodified `solve()` runs with `T.CAP = τ` against logged responses, cut to the request's max_tokens under the hard-cap rule.
  - Each request's prompt sha and seed are checked against the log.
  - Tokenizer results come from the log; for real-log replays, cut text comes from the server's `/detokenize`.
- **Fixed settings.** Solver files: md5 `tir_submit.py` 7e548ab0, `tir_native.py` b363bbb6, `llm.py` 586d6f64 (commit e61063d). S0 arm, effort medium, TIR_CTX 65000, 200-call limit, TIR_ENV=1. Seeds: seed·1000 + crc32(id) % 997, plus calls.
- **Problems.** The first 10 of Euler (euler + eulert) and the first 5 MathConstruct source problems (mcon), in sha256(`T05-79|id`) order:
  - Euler: pe199, pe208, pe260, pe735, pe965, pe609, pe981, pe724, pe27, pe134.
  - MathConstruct: emc-2021-1, imo-shortlist-2016-a5, usamo-2005-1, imo-shortlist-2010-n1, imo-shortlist-2003-n3.
  - Seeds 141–143 were unused in `results/` on both clusters.

## Results (predicted next to observed)
| Item | Predicted | Observed |
|---|---|---|
| I1 state equality: replay vs direct, mock | 1.0 | **1.0** (500/500; all 20 edge cases × 5 cutoffs equal) |
| I1 convention sensitivity (KA1 extra) | — | Mock server set to the length-first convention at the exact cap: replay with the matching convention 10/10 equal; with the other convention 8/10 (the 2 exactly-at-cap pairs differ). So replay must use the server's convention. |
| I1b misclassified fixtures | 0 | **0** (lost crossing → unresolved; lost before τ → replayable; complete log → replayable; capped run → directly observed). The unconditional interval counts replayable weight as unidentified. |
| I1c hard-cap vs completed-request rule (KA6) | the rules differ; replay = direct = hard-cap | **differ**: hard cap gives no submission at 8,000 tokens; the completed-request rule submits '42' at 8,203 tokens. Replay equals the direct run. |
| I2 missing transport attempts | 0 | **0**: 921 logged completion attempts = the server's `request_success_total` delta (967 minus 46 unlogged probe requests); 452,109 logged generated tokens = the server's `generation_tokens_total` delta |
| I2b unbounded usage attempts | 0 | **0**. Token-id count equals usage on 921/921. Transport retries 0, lost responses 0, whole-solver retries 0. The mock KA3 case (lost then retried) keeps both attempts, with bound [0, 36,997]. |
| I2c missing replay events | 0 | **0**: all 45 attempts have complete event logs, and self-replay at 38k reproduces every logged final state |
| I2d detokenize match | 1.0 | **0.0** (0/746 server-side). Offline tokenizer: 746/746 equal once the final stop token is removed; 8/8 length-finished responses equal as is. The server text omits the `<|call|>`/`<|return|>` string. |
| I3 logprob coverage | ≥ 0.999 | **1.0** (452,109/452,109 tokens have top-logprobs; 99.69% have 5 distinct entries) |
| I4 policy fixtures | all | **12/12** (CAP-ONE(τ), termination-triggered RESTART with fallback, C-0146's capped restart) |
| I5 projected full-bank GPU-h | ≤ 14 | **10.3** with no direct runs; 13.0 / 17.2 / 24.1 if 10% / 25% / 50% of the capped arms are also run directly. Full bank assumed: (170 Euler + 121 MathConstruct source problems) × 6 seeds, logged 38k attempts. Inputs: 486 generated tok/s on one GPU, 10,047 upper tokens per attempt, 0 retries. |
| I6 finish reason at exactly max_tokens | measured | **not measurable**: 0 of 7 + 8 same-seed repeats reproduced the first response's tokens (probe1 and probe2). Both conventions stay as fixtures. |
| I7 prefix agreement, default vLLM | report | **0/15**. First divergence at token 11, 11, 13, 14, 29, 41, 49, 54, 79, 79, 82, 122, 141, 145, 476 (median 79). Final states equal on 0/15. |
| I8 prefix agreement, batch-invariant | report or infeasible | **infeasible**. Native: "No MXFP4 MoE backend supports the deployment configuration". Emulation backend: "The package `amd-quark` is required". |

### Traces and logits at the first divergence (I7, 15 problems)
- The top-1 minus top-2 logprob gap at the divergent token has a median of 1.1 nats. Only 1 of 15 divergences is a near-tie (gap below 0.1).
- Across all directly generated tokens, the median gap is 4.0 nats and 1.5% of tokens have a gap below 0.1.
- At the divergence, at least one of the two runs sampled a low-probability token in 12 of 15 cases (chosen logprob ≤ −1). Examples:
  - pe208: −0.03 in the direct run vs −3.30 in the 38k run;
  - pe965: −3.58 vs −0.33.
- In probe2, the same request sent three times in a row with the same seed gave three different streams.

### Descriptive (default mode, 38k cap, 3 seeds; no inference at n = 15)
| Family | Attempts | Accuracy | Generated ktok | Prefill ktok | Tool ktok | U = 100·acc − 0.5·ktok | Submitted | Other terminations |
|---|---|---|---|---|---|---|---|---|
| Euler | 30 | 66.7% | 9.17 | 147.6 | 0.61 | 62.1 | 76.7% | 7 "stop" after more than 3 unsubmitted reminders |
| MathConstruct | 15 | 86.7% | 5.77 | 89.8 | 0.47 | 83.8 | 100% | — |
| All | 45 | 73.3% | 8.03 | 128.3 | 0.56 | 69.3 | 84.4% | — |

- Active-parameter tokens: 5.1B × generated tokens, about 41 × 10¹² per attempt overall.
- The longest attempt generated 22,424 tokens. No attempt reached 24k, so the 24k and 38k cutoffs never bind.
- **Reach probability** (share still running and unsubmitted at τ, by replay; conditional on A1–A4):

  | Family | 8k | 12k | 16k | 24k | 38k |
  |---|---|---|---|---|---|
  | Euler | 0.47 | 0.40 | 0.17 | 0 | 0 |
  | MathConstruct | 0.33 | 0.13 | 0.07 | 0 | 0 |

- **CAP-ONE(τ)** (replay, conditional):

  | Family | 8k | 12k | 16k | 24k | 38k |
  |---|---|---|---|---|---|
  | Euler | 53.3% @ 5.62k | 56.7% @ 7.33k | 63.3% @ 8.68k | 66.7% @ 9.17k | 66.7% @ 9.17k |
  | MathConstruct | 60.0% @ 4.53k | 80.0% @ 5.33k | 80.0% @ 5.74k | 86.7% @ 5.77k | 86.7% @ 5.77k |

- Direct 8k runs, seed 141: 46.7% accuracy at 6.04k tokens; 8 of 15 ended at the cap.
- **Termination causes by 2,000-token bin:**
  - every attempt that ended below 14k submitted;
  - the 7 unsubmitted "stop" endings fall at 14–24k.
- **Class counts:** all 45 attempts × 5 cutoffs are "conditionally replayable", since no response was lost.
- Throughput: 486 generated tok/s in aggregate (60 concurrent attempts, with prefill-heavy multi-turn prompts).

## Deviations from the prereg
1. The CPU fixtures ran on the gpu-server container's CPU, not on a separate CPU node, so that they used the same openai 3.29 / httpx2 environment as the real run.
   - A 20-edge-case smoke subset passed before the GPU lane started.
   - The full fixture run finished about 30 s after real generation began, so the order "fixtures then GPU" overlapped by a few minutes.
2. I added a second I6 probe, `e0103_probe2.py`, because the first probe's repeats never matched its cold first response.
   - It ran during the default lane.
   - Its 24 requests and the first probe's 22 requests are logged outside the transport logger. They were subtracted from the server counters for I2.
3. After the native batch-invariant start failed, I tried an extra engine with `--moe-backend emulation`; this was not in the prereg. It also failed (amd-quark missing). I did not install packages into the shared container.
4. I2d is reported as prereg-defined (raw equality) together with an offline-tokenizer diagnosis.
5. The full-bank definition for I5 is an assumption stated above; the prereg does not fix it.
6. Jobs ran through `tools/gpu-server_job.sh`, the approved gpu-server equivalent of `rloop job`.
   - Its rows record gpus 0, so GPU time comes from `results/lane_events_*.log`:
     - default lane: 0.444 h;
     - batch-invariant attempts: 0.011 h + 0.025 h;
     - total about 0.48 GPU-h.
7. The 38k and 8k direct runs ran concurrently as separate processes on one server, because `T.CAP` is a module global.

## Files changed outside the experiment directory
New files only; no existing file was modified:
- `poc/e0103_core.py`
- `poc/e0103_fixtures.py`
- `poc/e0103_real.py`
- `poc/e0103_probe2.py`
- `poc/e0103_i2d.py`
- `poc/e0103_analyze.py`
- `poc/e0103_lane.sh`
- `poc/e0103_lane_bie.sh`

Copies are in `code/`. Temporary files on gpu-server are removed:
- the results copy;
- the lane caches;
- the failed-server logs;
- the smoke script.

GPUs 4 and 5 are back at 3 MiB.

## Raw outputs
`results/fixtures/fixtures.json`, plus `results/real/`:
- `d38_*` and `d8_*`: http, events, logprobs, attempts and config files;
- `probe.json`, `probe2.json`;
- `replay_d38.json`, `agreement_d8.json`, `i2d.json`;
- `metrics_def_m*.txt`;
- the server logs.

Also `results/analysis.json`, `results/metrics.json` and `results/figures/`:
- `prefix_divergence.png`;
- `reach_probability.png`.

```exec-report
status: done
gpu_h_used: 0.48
results_dir: experiments/E-0103/results
sanity_test_passed: true
infeasible: false
deviations:
  - "CPU fixtures ran on the gpu-server container CPU (same openai 3.29/httpx2 venv as the real run), not a separate CPU node; an edge-case smoke subset passed before the GPU lane, and the full fixture run finished ~30 s after real generation began"
  - "Added a second I6 probe (e0103_probe2.py, 24 requests) because the first probe's same-seed repeats never matched; probe requests (46) were subtracted from the server counters for I2"
  - "After the native VLLM_BATCH_INVARIANT=1 start failed, an extra start with --moe-backend emulation was tried (not in the prereg); it failed (amd-quark not installed); no packages were installed"
  - "I2d reported as prereg-defined raw equality (0/746) plus an offline-tokenizer diagnosis (746/746 equal without the final stop token)"
  - "I5 full-bank definition assumed: (170 Euler + 121 MathConstruct source problems) x 6 seeds, logged 38k attempts, measured throughput"
  - "Jobs ran through tools/gpu-server_job.sh (gpus recorded as 0); GPU time taken from results/lane_events_*.log: 0.444 + 0.011 + 0.025 h"
  - "38k and 8k direct runs ran concurrently as separate processes on one server (T.CAP is a module global)"
changed_files_outside_experiment: [poc/e0103_core.py, poc/e0103_fixtures.py, poc/e0103_real.py, poc/e0103_probe2.py, poc/e0103_i2d.py, poc/e0103_analyze.py, poc/e0103_lane.sh, poc/e0103_lane_bie.sh]
summary: "Mock replay 500/500 state-equal; inventory/events/logprobs complete on the real server (921 attempts = server count, 452,109 tokens = server count); I2d raw 0/746 (server text omits the stop-token string); I6 not measurable; I7 0/15 (first divergence 11-476 tokens); I8 infeasible (batch-invariant engine cannot start for MXFP4 MoE); I5 10.3 GPU-h"
```

~~~brief
**What changed.**
- E-0103 (the Stage 0 instrument check for the Part A cutoff-restart idea, C-0146) ran.
- The replay code is exact on a mock server.
- On the real gpt-oss-120b server, two same-seed runs of the same problem share no tokens beyond the first 11 to 476 generated tokens. The batch-invariant serving mode cannot start for this model.

**What was run.**
- **Mock check.** The unmodified solver was run on a mock server that always produces the same tokens for the same seed. Replaying a 38,000-token log at a lower cap was compared with actually running at that cap: 100 synthetic attempts × 5 cutoffs.
- **Real runs.** On one gpu-server GPU, 15 problems (10 Project Euler, 5 MathConstruct) were run with a full logger: 3 seeds at a 38,000-token cap, plus one seed at a direct 8,000-token cap. The logs were checked against the server's own counters.

**Result.**

| Check | Predicted | Observed |
|---|---|---|
| Replay matches a direct capped run (mock) | every case | 500 of 500 |
| Logger completeness | nothing missing | 921 logged requests and 452,109 generated tokens, exactly the server's counts; no retries or lost responses |
| Event logs | complete | complete for all 45 attempts |
| Top-5 logprobs | at least 99.9% of tokens | 100% |
| Projected cost of the full experiment | at most 14 GPU-hours | about 10.3 GPU-hours if no capped arm is run directly; 13.0 if 10% are, 17.2 if 25% are |
| Server text equals the decoded token ids | always | never as is: the text drops the final stop token's string; it matches once that token is removed, and always on responses cut at the cap |
| Finish reason for a stop token exactly at the cap | measured | not measurable: repeating the same request with the same seed never gave the same tokens (0 of 15) |
| Same-seed direct 8k run vs the 38k run cut at 8k (default serving) | reported | identical on 0 of 15; first difference at token 11 to 476 (median 79) |
| The same, in batch-invariant serving | reported, or infeasible | infeasible: the engine fails to start ("no MXFP4 MoE backend supports" it; the emulation backend needs a package the container lacks) |

- The token and logit traces were read at each first difference:
  - usually at least one run had sampled a low-probability token there;
  - only 1 of 15 was a near-tie between the two most likely tokens;
  - this points to the runs not sharing random draws, rather than small numerical drift.
- **Descriptive results** (38,000-token cap, 3 seeds; too few problems for inference):
  - Euler 66.7% accuracy at 9.2 thousand generated tokens per attempt; MathConstruct 86.7% at 5.8 thousand.
  - No attempt reached 24,000 tokens.
  - The share of attempts still running without a submission at 8,000 tokens: Euler 0.47, MathConstruct 0.33.

**Checks.**
- Every mock fixture passed:
  - replay vs direct;
  - the three-way classification of outcomes;
  - the hard cap vs the completed-request cutoff rule;
  - 12 hand-computed policy outcomes;
  - a lost response followed by a retry;
  - the identification intervals;
  - the prefix-agreement metric.
- Deviations: an extra repeat-request probe, an extra attempt at batch-invariant serving with a different backend, an assumed size for the full experiment in the cost projection, and fixtures run on the gpu-server container's processor.

**Caveats.**
- 15 problems only. The mock confirms the replay code, not that a replay equals a real capped run on the real server.
- No response was lost and no transport retry happened, so the "unresolved" class was only tested on the mock.
- The cost projection depends on the assumed size of the full experiment and on throughput measured at 60 concurrent attempts.
- About 0.48 GPU-hours were used, against a 1.5 limit.
~~~

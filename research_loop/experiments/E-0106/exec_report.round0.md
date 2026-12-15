# E-0106 execution report — T05 Pilot 1: cap-association probes and fixed-history logprob comparison (gpt-oss-120b, vLLM)

**Summary.** The question was whether the `max_tokens` value of an otherwise identical request changes its early token distribution or its reproducibility. Within the preregistered margins, it does not.

- **Hazard of divergence.** Cap pairs (38k vs 8k, 38k vs 1k) diverge at the same rate as identical repeat pairs: hazard ratio 0.97, 95% cluster-robust interval [0.87, 1.07], from 360 problem-seeds. The prereg margin was [0.67, 1.5].
- **First-token log-probabilities.** On 480 fixed histories, the cap-pair difference minus the same-cap-repeat difference is +0.0018 nats, interval [−0.0042, +0.0081]. The margin was ±0.01.
- **Solo reproduction.** Identical requests on an idle server reproduce in only 1 of 24 cases. So the server is not reproducible even at batch size 1, and the cause is unresolved.

The first stage, with 180 problem-seeds and 240 histories, gave an imprecise logprob interval, so the preregistered extension ran (360 problem-seeds and 480 histories in total). The total cost was 1.03 GPU-h of the 2.0 ceiling.

## What was run
- **Server:** gpu-server GPU 7, one vLLM server per lane, with E-0103's default-lane settings: tensor-parallel 1, frac 0.92, max-model-len 65536, max-logprobs 5.
- **Requests:** each is the solver's first request. The prompt is T.SYS with the problem plus TS.TAIL, tokenized by the server. Stop tokens are <|call|> and <|return|>, with temperature 1.0, top-p 0.95 and logprobs 5. The seed is s·1000 + crc32(id) % 997.
- **Commands** (`results/jobs.jsonl`):

| Step | Command |
|---|---|
| Fixtures, Step 0 | `rloop job --exp E-0106 -- srun … e0106_cap.py fixtures|step0 …` (Slurm CPU) |
| Lane 1: solo → bank (seeds 161–163) → hist | `tools/gpu-server_job.sh E-0106 lane_g7 "bash …/e0106_lane.sh 7"` |
| Extension lane: bank_ext (seeds 164–166) → hist_ext | `tools/gpu-server_job.sh E-0106 lane_ext_g7 "bash …/e0106_lane_ext.sh 7"` |
| Analysis | `rloop job --exp E-0106 -- srun … e0106_cap.py analyze results results` |

- **Problems:** 60 problems (40 Euler and 20 MathConstruct), in SHA-256 order of `T05-89|id`. The 24 solo problem-seeds are 16 Euler and 8 MathConstruct.
- **Request order:** each batch window was randomized with recorded permutations (`bank_perm.json`, `bank_ext_perm.json`, `hist_perm.json`, `hist_ext_perm.json`), at concurrency 16.

## Results
| Quantity | Prediction / margin | Observed |
|---|---|---|
| Step 0a: stored chosen-token logprob \|8k − 38k\| before divergence (seed 141, 15 problems, 1,346 positions) | ≤ 0.01 | **0.0143** [0.0122, 0.0185]; 43% of positions are exactly 0 |
| Step 0a: signed difference | \|·\| ≤ 0.003 | −0.0009 [−0.0028, +0.0010] |
| Step 3 (primary): cap-pair minus same-cap-repeat first-token top-5 \|Δlogprob\| | interval inside ±0.01 | +0.0018 [−0.0042, +0.0081]; 480 histories, 60 problems; MDE 0.0087 |
| Step 3 after stage 1 only (240 histories) | — | +0.0021 [−0.0086, +0.0127]; imprecise → extension |
| Cox hazard ratio of divergence, cap vs repeat (primary) | interval inside [0.67, 1.5] | **0.97 [0.87, 1.07]**; 360 clusters, 1,064 events of 1,080 pairs |
| Same, 8k cap / 1k cap separately (stage 1) | — | 0.97 [0.81, 1.15] / 0.98 [0.83, 1.15] |
| Solo identical repeats reproduce | ≥ 22 / 24 | **1 / 24** |

Divergence traces (first differing generated-token index; median [quartiles] among pairs that diverged):

| Pair type | Median index [quartiles] | Censored pairs |
|---|---|---|
| Repeat | 67 [31, 106] | 3 |
| 8k cap | 69 [34, 116] | 7 |
| 1k cap | 65 [30, 115] | 6 |

The solo runs give two reference points:
- **Same-seed solo pairs** split at a median of about 75 tokens; one pair was identical and the latest split came at 384.
- **Changed-seed pairs** (seed + 1000) split at a median of 6.5 tokens; none was censored.

So the seed fixes only the first several dozen tokens. After that, the server's numerics decide, even without batching.

Other traces:
- First-request lengths: A 1,497, A′ 1,547 and B (8k) 1,618 mean tokens; B2 (1k) 812.
- Finish reasons: B2 hit its cap on 206 of 360 requests and B on 4.
- No request errors (0 of 1,440 bank requests, 0 of 2,880 history requests).
- Every history position returned 5 top-logprob entries, so E-0103 issue I3 (fewer than 5 entries) did not recur with token-id keys.
- Throughput was about 775 generated tokens/s.

Step 0:
- **(b)** 1,407 stored positions have fewer than 5 top entries. The stored lists keep values only, so a collapse of duplicated string keys cannot be inspected; 94 of those rows contain repeated values.
- **(c)** Prompt reconstruction from prompt_keep + prompt_suffix is complete (746/746). However, the stored prompts cover only E-0103's 15 problems.

Known-answer tests (`results/fixtures.json`), all passed:

| Test | Requirement | Result |
|---|---|---|
| KA-a: planted hazard ratio 2 | interval excludes 1 in ≥ 90% of 200 simulations | 100% |
| KA-a: hazard ratio 1 | interval covers 1 in 90–98% | 95% |
| KA-b, KA-c, KA-d | as preregistered | pass |

Decision-rule row reached: "Step 3 interval inside ±0.01 nats and hazard-ratio interval inside [0.67, 1.5]". The "solo same-seed repeats differ on more than 2 of 24" row also applies.

## Deviations
1. **Step 3 later histories.** These were cut points of each problem's Step 2 A response, at 25/50/75% of its length, plus the initial prompt. The extension used cut points at 12.5/37.5/62.5/87.5% of the seed-164 A response. They were not solver-call boundaries from E-0103's prompts, which exist only for 15 problems. These histories end inside an assistant message.
2. **Missing tokens in the Step 3 statistic.** A token present in one top-5 list but not the other takes that list's smallest top-5 value (a bound). This was fixed in code before the run.
3. **Extension sizing.** Step 3 sizing used s from Step 0a (0.008 → MDE 0.0015 at n = 240), so n was not raised before generation. The observed problem-level s was 0.042 at stage 1, and the interval was imprecise. The preregistered extension (360 problem-seeds, 480 histories) was then run: seeds 164–166 on the same 60 problems, and 240 new histories from seed 164.
4. **Cox model implementation.** The Cox model is our own implementation (Breslow ties, Lin–Wei cluster-robust sandwich), checked by KA-a. lifelines and statsmodels are not installed.
5. **GPU accounting.** The gpu-server lane rows are corrected to gpus 1 and gpu_h = lane wall time (0.604 + 0.423 h). The original rows are in `jobs.jsonl.pre_gpu`. The server was stopped, the lane caches and the gpu-server results copy were removed, and GPU 7 is back to 0–3 MiB.

## Files
- Code: `code/e0106_cap.py`, `code/e0106_lane.sh`, `code/e0106_lane_ext.sh`.
- Results (`results/`):
  - `step0.json`, `fixtures.json`;
  - `solo.jsonl`;
  - `bank.jsonl` and `bank_ext.jsonl` (token ids, finish), `bank*_lp.jsonl`;
  - `hist.jsonl`, `hist_ext.jsonl`;
  - `analysis.json` (final) and `analysis_stage1_240.json`;
  - `metrics.json`, `lane_events.log`, `server_vllm.log`, `jobs.jsonl`.

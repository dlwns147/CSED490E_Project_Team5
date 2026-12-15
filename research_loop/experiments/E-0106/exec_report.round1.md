# E-0106 execution report — T05 Pilot 1: cap-association probes and fixed-history logprob comparison (gpt-oss-120b, vLLM)

**Summary.** The question was whether `max_tokens` changes the early token distribution or the reproducibility of an otherwise identical request. This report is after audit fix round 1; the registered estimands now come from the registered designs.

**Divergence hazard (registered scheduling).** The four arms of each problem-seed were issued in the same batch window, four problem-seeds per window of 16 requests. Cap pairs diverge at the same rate as identical repeats: hazard ratio **0.99 [0.85, 1.14]** (180 problem-seeds, 526 events). This is inside the [0.67, 1.5] margin.

**First-token log-probabilities (registered statistic).** This uses the registered histories and the exact union statistic:
- Histories: the initial prompt plus logged later solver-call prompts; 229 histories, 60 problems.
- Statistic: union of top-5 token sets, with values read from top-20 lists; no token fell outside a top-20 list.
- Cap-pair minus same-cap-repeat difference: **+0.0028 nats [−0.0094, +0.0158]**, MDE 0.018.
- The upper bound crosses +0.01, so this is **imprecise**.
- The one preregistered extension was already spent in round 0 on the non-registered cut-point histories. The GPU ceiling is reached (2.03 of 2.0 GPU-h), so the registered statistic stays imprecise. Per the prereg this is "incomplete, report completed parts", not falsified.

**Solo reproduction.** Identical solo requests reproduce in 1 of 24 cases. The cause is not identified.

**Withdrawn from round 0.** Any reading of these results as evidence of equal distributions, and the attribution of non-reproduction to server numerics, are withdrawn.

## Audit round 1: blocking issues and what was done
| Issue | Repair | Outcome |
|---|---|---|
| Execution logs and Step 0 / server / solver inputs absent from the audit package | The engine drops `*.log` from bundles, so text copies of every lane, phase, job and server log are in `results/logs_txt/`. `results/inputs_manifest.json` holds the sha256 of the four Step 0 input files (E-0103 d8/d38 http + logprobs), the md5 of the solver, client and server scripts, and the server settings. Large raw files are symlinked to `nlp_data/rloop_raw/E-0106/`. | in the package |
| Missing-token substitution changes the estimand | The registered union-of-top-5 statistic is now computed from exact values: the probes request logprobs=20, the server runs with --max-logprobs 20, and union tokens missing from a top-20 list are counted (0 of all union tokens). The intersection-only version is reported as a check. Round-0 bound-based numbers are secondary. | primary = exact union |
| Partial assistant-response histories replace registered later solver-call histories | The unmodified, logged solver ran once per Step-2 problem (60 attempts, seed 161, capped at 16k to bound cost: 50 submitted, 8 hit the cap, 2 stopped). Each prompt was rebuilt from its logged prompt_keep + prompt_suffix, with a length assertion. Histories are the initial prompt plus the prompts of the later solver calls at the 1/4, 1/2 and 3/4 points of the attempt's requests (request index ≥ 1). That gives 229 histories (60 initial, 169 later); 11 problems had fewer than three distinct later calls. Each history was probed at caps {1k, 8k, 38k} × 2 repeats, streamed and aborted after 64 tokens. | primary = registered histories |
| Global request shuffling replaces registered same-window arm scheduling | The bank was re-run with registered scheduling (seeds 161–163). Problem-seeds are in a recorded random order, four per window, and the four arms are shuffled inside each window. The next window starts only after all 16 requests of the current one return (`bank_grp_perm.json`). The globally shuffled banks (seeds 161–166) are kept as secondary. | primary = same-window bank |
| Overstated distributional invariance and an unsupported attribution of non-reproduction | Withdrawn (see summary). | — |

## Results after round 1
| Quantity | Margin | Primary (registered) | Secondary |
|---|---|---|---|
| Cox hazard ratio of divergence, cap vs repeat | inside [0.67, 1.5] | 0.99 [0.85, 1.14] (same-window bank, 180 problem-seeds) | 0.97 [0.87, 1.07] (globally shuffled banks, 360 problem-seeds) |
| Median first-divergence index (repeat / 8k / 1k) | — | 74.5 / 79.5 / 73.5 tokens; censored 6 / 4 / 4 | 67 / 69 / 65 |
| Step 3: cap-pair minus same-cap-repeat first-token \|Δlogprob\| | inside ±0.01 nats | +0.0028 [−0.0094, +0.0158] (exact union, 229 registered histories); initial-prompt histories +0.0068, later-call histories +0.0014 | intersection only, registered histories: +0.0035 [−0.0118, +0.0199]; cut-point histories (480): +0.0021 [−0.0034, +0.0080] with intersection, +0.0018 [−0.0042, +0.0081] with the bound |
| Solo identical repeats reproduce | ≥ 22 / 24 | 1 / 24 | — |
| Request / probe errors | — | 0 / 720 bank, 0 / 1,374 probes | 0 |

Decision-rule rows reached:
- The hazard ratio is inside its margin.
- The Step 3 interval crosses its margin → imprecise. Its one extension was used in round 0 (on cut-point histories), and the GPU ceiling is reached. So the registered Step 3 result is reported as **incomplete (imprecise), not falsified**.
- The solo row: "differ on more than 2 of 24 — cause unresolved".

GPU-hours: 0.604 (stage 1) + 0.423 (extension) + 1.007 (fix lane) = **2.034, which is 0.034 over the 2.0 ceiling**. The overrun came from the fix lane's same-window scheduling: each window waits for its slowest request.

Round-0 report (superseded for the primary numbers): `exec_report.round0.md`.

## Round-0 details (secondary)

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

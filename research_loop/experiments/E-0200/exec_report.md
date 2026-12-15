# E-0200 exec report — MAMO ComplexLP answer-key swap on identical outputs

E-0200 (thread T27) sampled Qwen2.5-7B (base) and Qwen-2.5-7B-SimpleRL-Zoo (RL) 64 times each on all 211 original
MAMO ComplexLP problems. It scored the same outputs under the original key and under the corrected SIRL key. At the
registered 64-sample look there was no base-over-RL crossover: D_old(64) = base minus RL pass@64 on the original key =
-1.9 pp, 95% CI [-8.1, +4.3]. Under the prereg's rule, the run stopped there with no claim verdict and did not go on to
128 samples. The sanity / known-answer test and the smoke precheck passed.

## Question
Does rescoring identical outputs on the corrected key shrink the base-minus-RL pass@64 gap by at least 30%, i.e. is
C = 0.70·D_old(64) - D_corr(64) > 0?

## What was run
- Frame: `results/manifest.jsonl` (code/manifest200.py). It holds all 211 original prompts. The corrected release
  (203 rows, no index field) is joined on exact question text: 201 problems matched, 10 did not (the 8 removed and the
  2 question-revised ones, which keep the original key under both keys). 43 keys changed, exactly the README's
  answer-correction list (35 TSP problems among indices 59-98, plus 177, 183, 185, 186, 196, 198, 199, 200). Problem 69's
  corrected key is the release sentinel -9999; only a stated infeasibility counts as a hit on it.
- Models: pinned revisions Qwen/Qwen2.5-7B @ d149729 and hkust-nlp/Qwen-2.5-7B-SimpleRL-Zoo @ d630142. They were
  downloaded into the shared pool `~/SSD/huggingface` (= /SSD/huggingface in the container), because
  neither checkpoint was there on Slurm and SimpleRL-Zoo was not on gpu-server. The code asserts the revision record.
- Sampling (code/gen200.py, offline vLLM 0.22.0, bf16), frozen for both models:
  - prompt: the SimpleRL-Zoo `qwen_boxed` chat prompt (system "Please reason step by step, and put your final answer
    within \boxed{}.");
  - temperature 0.6, top_p 0.95, max 4096 new tokens, stops `<|im_end|>`, `<|endoftext|>`, `<|im_start|>`;
  - seed per attempt = 1000·problem_id + sample, the same for both models;
  - logprobs=1 only (the sampled token plus the top-1; never the full vocabulary).
- Profile: `gpu48` for every GPU job (L40S n86, RTX6000ADA n66; Ada AD102). There were 8 shards, one per model × block
  of 16 samples (0-15, 16-31, 32-47, 48-63), plus one smoke job.
- Reader (code/score200.py, frozen before any full-run output was read):
  - Take the last `boxed{...}`. If there is none, take the last 300 characters (the fallback was added after the smoke
    run showed that the base model often states its answer without a box).
  - The last number in that text is the answer. A boxed infeasibility statement is read as INFEASIBLE.
  - Hit if |pred - key| ≤ 1e-4·max(1, |key|).
  - Unresolved = truncated (finish_reason length) or no parsable answer.
- Estimator:
  - unbiased pass@k = 1 - C(n-c,k)/C(n,k);
  - C, plus reader bounds C_lo / C_hi: unresolved attempts range over all jointly admissible (old, corr) hit pairs,
    optimised exactly per problem and model;
  - problem-clustered paired percentile bootstrap, 10,000 resamples, seed 0.

## Commands (from host/rloop)
```
job --gpus 0 --name manifest -- bfcl/python experiments/E-0200/code/manifest200.py experiments/E-0200/results/manifest.jsonl
job --gpus 0 --name sanity   -- bfcl/python experiments/E-0200/code/score200.py sanity experiments/E-0200/results
job --profile gpu48 --smoke --name smoke_gen -- bash poc/slurm/job.sh host/rloop/experiments/E-0200/code/smoke_lane.sh
job --gpus 0 --smoke --name smoke_score -- bash experiments/E-0200/code/finalize200.sh 4 --smoke ; precheck --exp E-0200 --smoke  (OK)
job --profile gpu48 --detach --name g_{base,rl}_{0,16,32,48} -- bash poc/slurm/job.sh host/rloop/experiments/E-0200/code/lane200.sh gen_<m>_<b>.jsonl --model <m> --lo <b> --hi <b+16>
job --profile cpu --name look64 -- bash experiments/E-0200/code/finalize200.sh 64
```

## Checks
- Known-answer test (`results/sanity.json`) passed:
  - a planted key change moved C by 0.14218 vs 0.14218 computed by hand (tolerance 0.01);
  - pass@64 with c=1 of n=128 = 0.5;
  - the reader bounds equal a brute-force enumeration;
  - the parser and sentinel cases pass.
- Smoke: 4 problems × 4 samples × 2 models, all expected fields present; `precheck --smoke` OK (`results/smoke_check.json`).
- Join count 201 / 10 / 43 as the README predicts.

## The 64-sample look (registered rule)
| quantity | value |
|---|---|
| D_old(64) (base - RL, original key) | -0.0190, 95% CI [-0.0806, +0.0427] |
| crossover established (D_old>0, CI low >0) | no |
| s_C (per-problem SD of c_i) | 0.2216 |
| MDE = 2.80·s_C/√211 | 0.0427 |
| 0.3·D_old(64) | -0.0057 |
| continue to 128 | **no** → stop, no claim verdict (prereg Split / Decision rule) |

Source: `results/summary_n64.json` → `look`.

## Results at 64 samples (descriptive only; no verdict)
Seeds: 64 samples per problem and model; 211 problems. Sources: `results/summary_n64.json` and `results/metrics.json`.

| | base original | base corrected | RL original | RL corrected |
|---|---|---|---|---|
| pass@1 | 2.13% | 7.41% | 3.48% | 10.45% |
| pass@64 | 33.18% [27.0, 39.8] | 46.45% [39.3, 53.1] | 35.07% [28.9, 41.7] | 45.97% [39.3, 52.6] |

| contrast | estimate | 95% CI |
|---|---|---|
| D_old(64) | -0.0190 | [-0.0806, +0.0427] |
| D_corr(64) | +0.0047 | [-0.0569, +0.0664] |
| C = 0.7·D_old - D_corr | -0.0180 | [-0.0493, +0.0104] |
| reader bounds C_lo / C_hi | -0.2962 / +0.2986 | C_lo95_look64 -0.3512, C_hi95_look64 +0.3512 |

Predicted rows (metrics.json reports them as null, i.e. not measured, after the registered stop):

| row | predicted | look value (not a verdict) |
|---|---|---|
| C_lo95 > 0 (win) | p 0.25 | -0.351 |
| C_hi95 < 0 (kill) | p 0.35 | +0.351 |
| robust_C_lo < 0 | p 0.40 | -0.296 |

Tokens (all attempts charged, prompt + completion):

| model | mean tokens per attempt | mean completion tokens | truncated | unresolved | total tokens |
|---|---|---|---|---|---|
| base | 1590.6 | 1073.5 | 7.2% | 16.0% | 21.48M |
| RL | 1828.4 | 1311.3 | 8.3% | 10.9% | 24.69M |

Problems whose key changed (43; per-problem counts in `summary_n64.json` → `changed_problems`; figure
`changed_problem_hits.png`):
- Original-key hits on these problems are rare: 9 base and 41 RL attempts out of 2,752 each.
- Corrected-key hits are common: 515 base and 977 RL.
- On 18 of the 35 TSP problems, both models' most frequent answer is the corrected optimum.
- Problem 79 (original 241, corrected 251) is the one place where the original key is matched often: 15 base hits and
  31 RL hits on 241.
- Per-problem c_i is nonzero only on 64, 71, 76, 78, 79 and 96. All of them are TSP problems.
- Split by problem type (shares of the full-panel value): TSP C = -0.0194 on 40 problems; non-TSP C = +0.0014 on 171
  problems.

Logit clues (mean sampled-token logprob over the boxed answer tokens, changed problems):
- base: original-key hits -0.0036 (n=9), corrected-key hits -0.0015 (n=515), neither -0.162 (n=847);
- RL: original-key hits -0.089 (n=41), corrected-key hits -0.0046 (n=977), neither -0.164 (n=1296).

Reader: the fallback (no box) was used for 3,989 base and 1,204 RL attempts. Those gave 96 base and 16 RL original-key
hits.

## Deviations from the prereg
- The prereg did not specify the prompt, sampling settings, reader or the "crossover" definition. They were fixed as
  above before the full run; the fallback reader was added after the smoke run and before any full-run output.
  Crossover = D_old(64) > 0 with its bootstrap 95% lower bound > 0. Does not affect the decision.
- The run stopped at the registered 64-sample look: 27,008 of the planned 54,016 attempts. Also, the measured cost
  (3.45 GPU-h for 64 samples) puts 128 samples at about 7 GPU-h, above the 6 GPU-h cap. The predicted metrics are
  null; the look values are under `*_look64`. Does not affect the decision (registered stop).
- The secondary disagreement audit was not done, because the run stopped at the look.
- Profile gpu48 on Slurm, not gpu-server: all gpu-server GPUs were occupied, and gpu-server lacked the SimpleRL-Zoo checkpoint.
- Incident: while switching profiles I cancelled pending Slurm job 1730841 (`nlp_c12938_smoke_gen`). It belonged to
  E-0204, not to this run. It had not started, so no compute was lost, but E-0204's smoke job must be resubmitted
  under its name.

## Files
- `results/`: manifest.jsonl, sanity.json, smoke_check.json, summary_smoke.json, summary_n64.json, metrics.json,
  per_unit.jsonl, figures/ (3) + figures.yaml, jobs.jsonl, logs_txt/.
- Raw outputs: `~/SJ/POSTECH/nlp_data/rloop_raw/E-0200/`. gen_<model>_<block>.jsonl holds full
  texts and logprob summaries. attempts_n64.jsonl holds the scored attempts with the expected fields.
- Code: `code/` (manifest200.py, gen200.py, lane200.sh, smoke_lane.sh, score200.py, finalize200.sh, figs200.py,
  download_models.sh).
- Measured compute: 3.58 GPU-h in total (smoke 0.13 + 8 shards 3.45).

```exec-report
status: done
gpu_h_used: 3.58
results_dir: experiments/E-0200/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "prompt, sampling, reader and crossover definition fixed by the executor (prereg left them open); fallback reader added after smoke, before the full run", registered: "frozen before scoring, not specified", ran: "qwen_boxed prompt, T0.6 top_p0.95 4096 tokens, last boxed else last 300 chars, rel tol 1e-4; crossover = D_old(64)>0 with CI low>0", affects_decision: false}
  - {what: "stopped at the registered 64-sample look; predicted metrics C_lo95, C_hi95, robust_C_lo reported null, look values under *_look64", registered: "continue to 128 only if crossover and MDE<=0.3*D_old(64)", ran: "64 samples (no crossover: D_old(64) -0.019 [-0.081,+0.043])", affects_decision: false}
  - {what: "disagreement audit not done", registered: "secondary audit on a sample", ran: "none (run stopped at the look)", affects_decision: false}
  - {what: "GPU profile gpu48 (Slurm L40S/RTX6000ADA) instead of gpu-server", registered: "not specified", ran: "gpu48 for all GPU jobs", affects_decision: false}
changed_files_outside_experiment:
  - ~/SSD/huggingface/Qwen/Qwen2.5-7B (downloaded, rev d149729)
  - ~/SSD/huggingface/hkust-nlp/Qwen-2.5-7B-SimpleRL-Zoo (downloaded, rev d630142)
  - ~/SSD/huggingface/hkust-nlp/E0200_revisions.json
  - ~/SJ/POSTECH/nlp_data/rloop_raw/E-0200/ (raw outputs)
summary: "Stopped at the registered 64-sample look: no crossover (D_old(64) -1.9 pp [-8.1,+4.3]); C -0.018 [-0.049,+0.010]; reader bounds [-0.296,+0.299]; no verdict"
expect_jobs: []
finalize_command: "bash experiments/E-0200/code/finalize200.sh 64"
expect_artifacts: []
```

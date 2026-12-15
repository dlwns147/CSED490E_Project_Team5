# E-0112 exec report: frozen continue-or-force on capped Qwen3-4B attempts

We took Qwen3-4B attempts from E-0102 (fresh Qwen3-4B screen on 64 MathConstruct problems, 8 seeds each, 16,384-token cap) that hit the cap, and tried four policies on the same attempts: CAP16 (keep the stored result), CAP32 (resume the exact token prefix up to 32,000 generated tokens), FORCE16 (append Qwen's stop-thinking text and allow at most 2,048 answer tokens) and RESTART (pay for the capped attempt, then use a fresh attempt's result). We compared paired accuracy and fully charged tokens.
The Stage 0 execution checks passed but the pre-run power gate recorded infeasible, so this is an exploratory screen only. One GPU job ran 409 requests with no errors. CAP32 raised accuracy by 7.7 points, but charging the resent prefix lowered U by 1.8 (95% interval −6.7 to +4.1). FORCE16 raised accuracy by 1.6 points and lowered U by 4.8.

## Question
On the same frozen Qwen3-4B attempts cut at 16,384 tokens, how do CAP16, CAP32, FORCE16 and RESTART compare on paired accuracy and fully charged tokens?

## Setup
- Panel: 61 problems (3 timed-out references excluded a priori), 40 source families used as bootstrap clusters, 488 E-0102 rows (8 seeds per problem; one panel, no new seeds).
- Selection, frozen before generation (`results/manifest.json`): 212 capped attempts (at most 4 per problem, lowest seeds). Thinking was still open in 197 of them, so 197 get a FORCE16 request. Weight per problem: c_p = n_cap/8. All 8 rows were capped in 32 problems (the prereg said 31).
- Model: `/SSD/huggingface/Qwen/Qwen3-4B`. SHA-256 identical to E-0102 (checked in the lane). vLLM `/v1/completions` with token-ID prompts, max-model-len 32,768, temperature 0.6, top-p 0.95, top-k 20, seed 1000+original seed, logprobs 5. Ran on 1x RTX PRO 6000 Blackwell (Slurm, n93).
- Readers: the primary reader is E-0104 rho_valid (public type and depth). The sensitivity reader is the original E-0102 reader. Both use the benchmark check in a forked child with a 60 s timeout.
- Charged tokens K: all prompt and output tokens of every request, including the resent 16.4k-token prefix. U = 100·A − 0.5·ktok. The uninterrupted CAP32 estimate charges only the continuation output.
- Intervals: family-clustered paired bootstrap, 20,000 resamples.

## Commands (run from host/rloop through the `rloop job` command)
1. `code/e0112_stage0.py` (CPU srun, bfcl venv): manifest and gates 1, 2, 4, 5, 6, plus the power gate.
2. `bash -c "cd <nlp> && bash poc/slurm/job.sh host/rloop/experiments/E-0112/code/e0112_lane.sh 9000"` (RTXPro6000): sha check, server, gate 3 echo, gate 7 dry run, full run (`code/e0112_gen.py`).
3. `code/e0112_grade.py` (CPU, bfcl), then `code/e0112_analysis.py` (CPU, geo venv for matplotlib).

## Gates (`results/stage0.json`, `gate3_echo.json`, `gate7_dry.json`, `gate7_full.json`)
- Gate 1, stored token IDs: all 212 attempts have 16,384 token IDs, and the re-rendered prompt IDs match. PASS.
- Gate 2, checker fixtures: all 61 references accepted; 57 first mutations rejected; the second mutation (drop the last element) was rejected for all 4 instances whose first mutation stayed valid. PASS.
- Gate 3, token echo: on 10 prefixes, the prompt count equals prompt + 16,384 and the IDs match exactly. PASS.
- Gate 4, grader replay: 20 stored finished answers (10 correct) were re-graded identically. PASS. In addition, all 488 rows re-graded with the original reader match the stored verdicts.
- Gate 5, transcript fixtures: a suffix graded alone fails and the reconstructed transcript passes (5 of 5). The FORCE16 flag matches the closed-thinking rule. PASS.
- Gate 6, analysis known-answer test: coverage of the planted ΔA was 0.93 and of κ 0.975 over 200 synthetic panels. PASS.
- Gate 7, dry run and full run: 0 accounting mismatches, 0 errors, and prompt + max_tokens ≤ 32,768 for every request. PASS.
- Power gate: minimum detectable effect (MDE) of ΔA 2.1–3.4 points and ΔU 2.5–3.6 at assumed yields of 0.02–0.05, rising to 7 at a yield of 0.2. The script's automatic label said "infeasible" because it took the worst assumed yield. I ran the experiment as a large-effect screen (≥ ~4 points); see Deviations.

## Results (primary reader; `results/analysis.json`, `results/metrics.json`; one panel)
| Policy | Accuracy | Charged ktok/attempt | U |
|---|---|---|---|
| CAP16 | 0.111 [0.028, 0.215] | — | 3.43 |
| CAP32 | 0.188 [0.085, 0.304] | CAP16 + 19.0 | 1.66 |
| CAP32 uninterrupted estimate | 0.188 | CAP16 + 6.3 | 8.00 |
| FORCE16 | 0.127 | CAP16 + 12.8 | −1.35 |
| RESTART | 0.128 | CAP16 + 12.4 | −1.01 |

Paired differences against CAP16 (point estimate and 95% interval):

| Comparison | Observed | Prediction |
|---|---|---|
| ΔA CAP32 | +0.077 [+0.030, +0.135] | — |
| ΔU CAP32 | −1.76 [−6.71, +4.11] | C-0178 win > 0, kill < −2. C-0129 win < −2, kill > 0. The point estimate lies between the thresholds. |
| ΔU CAP32 uninterrupted | +4.57 [−0.19, +10.39] | (reported separately) |
| ΔA FORCE16 | +0.016 [+0.004, +0.032] | C-0179 win ≥ 0.02, kill < 0.005. The point estimate lies between the thresholds. |
| ΔK FORCE16 | +12.8 ktok | The prereg's "< 0.6k added tokens" is not met: the charged cost is dominated by resending the prefix. Mean forced answer: 1,218 output tokens. |
| ΔU FORCE16 | −4.78 [−6.41, −2.97] | — |
| ΔA RESTART | +0.018 [+0.004, +0.034] | — |
| ΔU RESTART | −4.44 [−6.34, −2.22] | — |
| ΔU RESTART − CAP32 | −2.67 [−7.52, +1.39] | — |

## Diagnostics (`analysis.json` → `diagnostics_valid`)
- CAP32 continuations:
  - Yield (correct continuations): 0.113 (24 of 212).
  - Completion (finish stop): 0.849. Precision given completion: 0.133.
  - Unparsed share among completed: 0.094.
  - Mean continuation length: 7,885 tokens. 32 continuations were capped again.
- Finished attempts at 16k: κ16 = 0.470, r16 = 0.764, r16·κ16 = 0.359.
- All-capped problems with a correct continuation: 7 of 32 under CAP32 (prediction for C-0178: ≥ 3) and 2 of 32 under FORCE16.
- FORCE16 forced answers: correct 0.025, parsed 0.817. Finish reasons: 169 stop, 28 length.
- Last-1,000-token statistics of continuations:

  | Continuation ended | Mean log-probability | Top-5 entropy | Loop score |
  |---|---|---|---|
  | capped again | −0.069 | 0.101 | 0.319 |
  | wrong | −0.171 | 0.235 | 0.182 |
  | correct | −0.146 | 0.207 | 0.173 |

- Reader audit (C-0180): 356 continuation or forced answers were rejected by the original reader. 0% of them were valid under rho_valid: 295 invalid constructions and 61 unparsed by both readers. The accuracy shift between the two readers is 0.0 points in every arm. The original-reader sensitivity run gives identical estimates.

## Deviations
- The power-gate label was computed at the worst assumed yield. The run went ahead as a large-effect screen, as the prereg's MDE rule allows.
- Prereg budget text says gpu-server with 4 lanes. Per the user rule, the run used 1 Slurm RTXPro6000 GPU instead: 1.434 GPU-h, plus 0.012 GPU-h for a misrouted first submission (wrong cwd; cancelled after 42 s).
- 32 all-capped problems, not 31 as the prereg states.
- FORCE16 used the same seed rule (1000 + original seed) as CAP32.
- RESTART uncertainty is propagated only through the family bootstrap of the leave-one-out rows.

## Files
- Raw generations: `results/raw` → `nlp_data/rloop_raw/E-0112` (409 gz files and prefixes.json.gz).
- Graded data: `results/attempts.jsonl`, `results/rows_regraded.jsonl`.
- Logs: `results/logs_txt/`. Figures: `results/figures/`.

## Audit round 0 repairs
**Status correction.** The pre-run power gate in `results/stage0.json` recorded *infeasible* (at the worst assumed yield the minimum detectable U effect exceeded the margin). Generation went ahead anyway. This run is therefore an **exploratory large-effect screen**: no claim status may move on it, and its numbers size a confirmation, nothing more. The execution gates (Stage 0 known-answer checks, the echo gate, the dry run) did pass; the power gate did not.

**Dry vs full records for the same keys.**
- The generator reuses an existing output file (`if fn.exists(): return stored`). Inside the Slurm docker wrapper, however, Python writes under /NAS/SJ/POSTECH are redirected to a node-local stage (`poc/slurm/localio` sitecustomize), and `Path.exists()` on the real path did not see the staged dry-run files.
- So the full run re-generated the 10 dry-run (attempt, arm) requests. Its outputs replaced the dry ones in the stage, and the stage was moved to `nlp_data/rloop_raw/E-0112/gen` at job end.
- Consequences:
  - every analysed row (`attempts.jsonl`, the 409 files) is from the full run;
  - the dry-run summary (`gen_dry_summary.json`) describes 10 requests whose outputs were overwritten;
  - no selection depends on the dry run;
  - the 10 duplicated requests (about 0.1 GPU-h) are inside the measured 1.434 GPU-h of the job, and the charged tokens in the analysis count each request once.
- Lane log: `logs_txt/job_20261203-221229_f833fc_e0112_gen2.txt` (dry gate 13:20:30Z, full run to 14:35:09Z, lane end 14:35:34Z with GPU memory 0 MiB).

**Provenance.**
- Raw generations: `results/raw` is a symlink to `nlp_data/rloop_raw/E-0112` (78 MB, too large for the audit bundle). `results/raw_manifest.json` holds the sha256 and size of all 409 files, and `results/raw_preview.json` shows the first 4 records, with long fields truncated.
- Grading dependencies are in `results/deps/`: `e0102_grade.py`, `run_compute.py` and the MathConstruct `parsing.py` / `utils.py`, as `.txt`.
- Checkpoint manifest: `results/deps/model_sha256_ref_E0102.txt`. The lane recomputed the sha256 of every Qwen3-4B file and logged "model sha256 identical to E-0102" before starting the server.
- Job → log mapping: `results/job_log_map.json`; every job log is in `logs_txt/` as `.txt`.

**Bounds for the 61 jointly unparsed answers** (`code/e0112_bounds.py` → `results/unparsed_bounds.json`). These are 25 CAP32 and 36 FORCE16 continuation answers with thinking closed and answer text present that neither reader parses. The graded lower bound counts them as wrong; the upper bound counts all of them correct. The policy-weighted panel values use the same code as the primary analysis.

| Quantity (vs CAP16) | As graded (lower) | All 61 correct (upper) |
|---|---|---|
| ΔA CAP32 | +7.7 points [3.0, 13.5] | +15.5 points [9.4, 22.5] |
| ΔU CAP32 | −1.76 [−6.71, +4.11] | +6.03 [−0.16, +12.86] |
| ΔA FORCE16 | +1.6 points [0.4, 3.2] | +14.7 points [8.3, 22.3] |
| ΔU FORCE16 | −4.78 [−6.41, −2.97] | +8.28 [+2.04, +15.54] |
| ΔU CAP32 uninterrupted | +4.57 [−0.19, +10.39] | +12.36 [+6.28, +19.17] |

The decision is sensitive to these unresolved answers: under the upper bound, both continuation policies would beat CAP16. The primary reading stays "as graded", because neither the benchmark parser nor the validated reader accepts these answers. Resolving them needs an adjudication of whether the 61 answers state a valid construction in a non-parseable format, which is the next check if T06 pursues this.

> Audit fix round 2 (E-0102). What changed, item by item:
> 1. Code: the executed sources are now snapshotted in `code/` (13 files). The only edit is the deterministic state order (below).
> 2. Logs and cost: `results/jobs/` and `results/lane_events.log` exist in the experiment directory (they were missing only from the audit snapshot). `jobs.jsonl` now has 1 GPU for `gen_calib` and two added lane rows (`gen_dry`, `gen_calib_interrupted`), reconstructed from `lane_events.log`; total 2.51 GPU-h. Panel cost vs discarded work are reported separately.
> 3. Checker gate: the report no longer says every gate passed. The grading-fixture gate is recorded as not passed (a deviation), the results are labelled exploratory, and the reason the labels do not depend on the unverified path is given (all 24 attempts on the 3 instances are capped or unparsed, so the checker was never called on them).
> 4. Permutation: `sorted(set(Z))`; only the W_perm diagnostic was rerun under PYTHONHASHSEED 0 and 1 (identical; mean −0.000159 vs original −0.000144). Registered statistics unchanged.
> 5. Wording: "predominantly between states"; utility headline 2.89 (prompt-inclusive).
> No generation was rerun; GPU use in this round: 0.

# E-0102 execution report: fresh Qwen3-4B capability and reward screen (Part B, standard no-check setting)

## Summary

E-0102 ran as registered: Qwen3-4B, thinking on, no tools, 64 MathConstruct development problems × 8 fresh attempts (seeds 1–8), 16,384-token cap. The capability, power and budget gates passed after calibration. The grading-fixture gate did not pass as registered: the checker gave no verdict on the reference solution of three instances, and the run continued with a pre-declared sensitivity instead (a deviation; see Gates). None of the 24 attempts on those three instances reached the checker (all capped or unparsed), so no registered label depends on the unverified checker path. The full panel of 512 attempts finished with no infrastructure failure and before the budget deadline.

On those 512 attempts:
- Accuracy is 10.5% (54/512) at 15.14k mean generated tokens. 77% of attempts (393/512) hit the token cap.
- Only 9 of 64 problems have mixed outcomes.
- The primary metric W (within-state correctness–shortness covariance) is −0.0007, 95% problem-clustered CI [−0.0026, 0.0007], inside the registered ±0.010 band.
- The within-state token derivative is −61 tokens, CI [−114, −19].
- The raw covariance C is +0.0104, CI [0.0016, 0.0219]. The positive total association is predominantly between states: B = +0.0111.

All four sensitivity panels (excluding grader-uncertain problems, or relabelling three format-strict rejections) leave W inside the band. Interpretation is left to S8.

## Question

Does shortness still carry correctness information within comparable completion states, on fresh tool-free Qwen3-4B MathConstruct attempts?

## What was run

| Step | Command (through host/rloop/tools/gpu-server_job.sh, DIR=experiments, E-0102; runs in poc/ in container sj_nlp on gpu-server) | Result |
|---|---|---|
| Manifest + checker fixtures | `e0102_manifest.py` (earlier session) | 64 instances, 42 source-problem clusters; families split into 5 buckets by SHA-256 order |
| Synthetic fixtures | `e0102_analysis.py … fixtures` | pass: W = 0 under pure termination effects, planted W recovered, C = W + B exactly, tie handling, invalid-output zeroing |
| Dry run | `e0102_lane.sh 3 dry` (GPU 3, earlier session) | 10 rows; token counts agree with the stored ids on all rows |
| Calibration | `e0102_lane.sh 3 calib`, then `e0102_grade.py`, then `e0102_analysis.py … calib` | 80 rows; gates passed (below) |
| Codex pre-flight | read-only, `results/preflight_codex.md` | 3 blocking items, resolved in `results/preflight_resolution.md` |
| Fixture resolution | `e0102_fixfix.py` | the accepted mutations are valid constructions; 3 references unverifiable (below) |
| Remaining panel | `e0102_lane_rest.sh 3 10500` (GPU 3) | 432 rows, 6,523 s, exit 0, all finished before the deadline |
| Grading, analysis, audit sample, figures | `e0102_grade.py`, `e0102_analysis.py … full`, `e0102_audit.py`, `e0102_figs.py` | `summary_full.json`, `metrics.json`, `audit_sample.jsonl`, `figures/` |
| Extra (executor) | `e0102_parser_scope.py`, `e0102_sensitivity.py`, `e0102_traces.py` | `parser_scope.json`, `sensitivity.json`, `traces_summary.json` |

Environment and settings:
- Hardware: gpu-server, one RTX PRO 6000 Blackwell (GPU 3).
- Server: vLLM, gpu-memory fraction 0.85, max-model-len 20,480, max-logprobs 5, seed 0.
- Sampling: temperature 0.6, top-p 0.95, top-k 20, repetition penalty 1.0, max 16,384 tokens, per-request seed = rollout seed.
- Checkpoint: /SSD/huggingface/Qwen/Qwen3-4B. sha256 of every file is in `results/model_sha256_ref.txt`. The rest lane re-hashed the files before starting, and they matched.

## Gates (calibration: first 10 problems × 8 attempts)

| Gate | Registered | Observed | Pass |
|---|---|---|---|
| Accuracy | ≥ 10% | 25.0% (20/80) | yes |
| Mixed problems | ≥ 15% | 20% (2/10) | yes |
| Projected MDE of W | ≤ 0.010, estimable | 0.0091 (s_D 0.0210, 42 clusters); bootstrap projection 0.0081 | yes |
| Budget projection | ≤ 4 GPU-h, ≤ 4 h wall | 0.67 GPU-h used; rest capped at 2.9 h | yes |
| Codex pre-flight | no unresolved execution defect | 3 blocking items; budget and provenance resolved before the rest phase; checker fixtures only partly resolved (next row) | partly |
| Grading fixtures | pass | 2 accepted mutations shown to be valid constructions; the checker gives no verdict on the reference of 3 instances (imo-shortlist-2023-c2__g4 times out at 1,200 s; imo-shortlist-2017-n6__g4, __g5 raise on the reference) | **no, deviation** |

The registered rule was to stop if any gate failed. The run continued with an exclusion sensitivity instead, so the results below are exploratory and not a validated mechanism result. What limits the damage: all 24 attempts on the three instances are capped (20) or unparsed (4), so the checker was never called on them, and excluding them leaves W at −0.00073 [−0.00275, 0.00077].

## Results (full panel: 64 problems, 42 clusters, 512 attempts, one generation run, seeds 1–8)

All intervals are 95% percentile bootstraps over source-problem clusters, with 20,000 resamples. They are exploratory, because continuation depended on the calibration.

| Metric | Prediction (prereg) | Observed |
|---|---|---|
| W, within-state correctness–shortness covariance (primary) | completion-only: 0; large positive: ≥ 0.010; large harmful: ≤ −0.010; neutrality: inside [−0.010, 0.010] | **−0.00070 [−0.00261, 0.00072]** |
| Within-state token derivative WK (tokens per unit η) | neutrality needs < 0 | **−61.2 [−114.4, −19.1]** |
| C, total covariance | — | +0.01039 [0.00163, 0.02193] |
| B, between-state covariance | may be positive | +0.01109 [0.00216, 0.02248] |
| Finish-only reward F: C / W / B | — | 0.0149 / 0.0000 / 0.0149 |
| Majority reward M: C / W / B | — | 0.0225 [0.0065, 0.0418] / 0.0112 [0.0010, 0.0240] / 0.0112 |
| Shortness permuted within (problem, state): W_perm | ≈ 0 in expectation | −0.00014 (original, hash-order dependent); −0.00016 [−0.00044, 0.00000] after the sorted-order fix, identical under PYTHONHASHSEED 0 and 1 |
| Shortness–modal-membership covariance | — | 0.0270 [0.0151, 0.0398] |
| Pair diagnostic: shorter-is-correct among correctness-discordant finished pairs | — | 0.468 [0.171, 0.708] (40 pairs, 7 problems) |
| Projected MDE (full-panel s_D 0.0145) | ≤ 0.010 | 0.0063; bootstrap SE of W 0.00087 |

Capability and cost (registered baseline = the unchanged checkpoint):

| | Value |
|---|---|
| Accuracy | 10.5% (54/512), problem-clustered CI [2.6%, 20.7%] |
| Mean generated tokens | 15.14k per attempt; 0.19k prompt tokens |
| U = 100·acc − 0.5·ktok | **2.89 (headline, prompt + generated tokens)**; 2.98 generated tokens only |
| Totals | 7,749,527 generated tokens; 96,224 prompt tokens; 3.1e16 active-parameter-tokens (4B × tokens) |
| Problems all correct / none correct / mixed | 2 / 53 / 9 (14%) |
| Majority vote (modal parsed class correct) | 17.2% of problems |
| Finished with a parsed answer (F = 1) | 18.75% (96/512); accuracy among these 56.3% |

Outcome states and token use:

| State (finish, thinking closed, parsed) | n | Accuracy | Mean tokens |
|---|---|---|---|
| stop, closed, parsed | 96 | 56.3% | 11.0k |
| stop, closed, unparsed (every one uses `\ldots` / `...` in place of an explicit construction) | 23 | 0% | 10.9k |
| cap, thinking never closed | 372 | 0% | 16.38k |
| cap, closed, no parsed answer | 20 | 0% | 16.38k |
| cap, closed, parsed | 1 | 0% | 16.38k |

Correct attempts used a median of 8.8k tokens (p10–p90: 5.9k–14.1k). Finished wrong attempts used a median of 14.1k. On 34 problems, all 8 attempts hit the cap.

Reweighted panels: a hypothetical reweighting π_η ∝ exp(η · reward), not a trained policy. Each entry is (accuracy, mean tokens).

| η | shortness R = F·S | finish-only F | majority M |
|---|---|---|---|
| 0 | 10.5%, 15.14k | 10.5%, 15.14k | 10.5%, 15.14k |
| 2 | 12.6%, 14.71k | 13.2%, 14.82k | 14.5%, 14.84k |
| 8 | 13.5%, 14.20k | 14.8%, 14.60k | 17.2%, 14.57k |

## Traces (tokens, log-probabilities, looping)

From `results/traces_summary.json`, computed from the stored token ids and the chosen-token and top-5 log-probabilities:

| Class | n | Median tokens | Mean chosen-token logprob | Last-1k logprob | Last-1k top-5 entropy | Looping (last 4k) | Rows with looping > 0.5 |
|---|---|---|---|---|---|---|---|
| correct | 54 | 8,781 | −0.183 | −0.131 | 0.186 | 0.011 | 0% |
| wrong, parsed | 42 | 14,115 | −0.215 | −0.166 | 0.230 | 0.018 | 0% |
| unparsed | 23 | 10,610 | −0.252 | −0.241 | 0.341 | 0.002 | 0% |
| capped, thinking open | 372 | 16,384 | −0.192 | −0.129 | 0.199 | 0.020 | 1.6% |
| capped, thinking closed | 21 | 16,384 | −0.218 | −0.182 | 0.256 | 0.083 | 4.8% |

Looping is the fraction of repeated 32-token windows in the last 4,096 tokens. Very few capped attempts are degenerate loops: 6 of 372 open-thinking rows score above 0.5. Their last-1k confidence is as high as that of correct attempts.

## Grading audit and grader-scope checks

**Manual audit** (`results/audit_sample.jsonl`): 40 rows, the registered 15 accepted, 15 rejected and 10 unparsed.
- **Accepted (15):** all are valid. Example: konhauser-2015-2__g4. Its answer 33 ± 2√62 was re-derived by hand from |(31+y)/2 − √(31y)| = 1.
- **Unparsed (10 sampled; all 23 read):** every unparsed row writes `\ldots` or `...` inside the box instead of an explicit object. These are real non-answers.
- **Rejected (15):** 13 are genuine construction failures (wrong length, duplicates, constraint violated). Two are format-strict rejections: konhauser-2015-2__g4 seeds 3 and 6 wrote the two correct values in two separate `\boxed{}`. The format asks for one comma-separated box, and the parser reads only the last box.
- **Scan of all rows:** one more such row exists, konhauser-2015-2__g6 seed 7. That makes 3 rows on 2 problems. The values were checked numerically against the accepted canonical answers, and all three match.

**Checker fixtures** (pre-flight item; `results/checker_fixtures_resolution.json`):
- The four accepted mutations (tot-2018-1 g5/g6, imc-2018-6 g5/g6) are still valid constructions: adding 1 to a fraction keeps all denominators, and changing entry (1,1) keeps orthogonality. The checker is correct to accept them.
- The checker cannot verify the reference solution of three panel problems:
  - imo-shortlist-2023-c2__g4: no verdict in 1,200 s;
  - imo-shortlist-2017-n6__g4 and __g5: the checker fails immediately.
- All 24 attempts on these three problems are capped or unparsed, so no label on them depends on the checker. A sensitivity panel without them is reported anyway, as pre-declared.

**Parser scope** (coordinator request, from the Codex T08 review). The claim: "the parser takes the answer type and depth from the original problem's reference, and rejects multi-element answers when that reference is a set".
- **Verified in the code:** `Problem.parse` uses `get_primitive_type()` and `get_depth(cls.config.original_solution)`, both class-level. `utils.get_depth` counts only list and tuple, so a set reference has depth 0. `parsing.match_list_depth(depth 0)` then raises on a multi-element list unless the primitive type is str or None, in which case it joins the items.
- **Scope on this panel** (`results/parser_scope.json`): no panel problem has a set-valued original solution. One problem, usamo-2006-4__g4, has a primitive-type difference between the original (Fraction) and the instance (mixed). No depth difference exists.
- **Affected graded rows:** 0 of 512.
  - No row failed with a depth-matching error.
  - All 23 parse failures are "Expected a primitive int/float/parseable LaTeX expression, but got '\ldots'".
  - All 8 rows on usamo-2006-4__g4 are capped, so the parser was never reached.
  - Per arm: correctness labels, F, R = F·S and majority membership are all unaffected, because they share the same parsed rows.
- The registered grader is unchanged.

**Sensitivity** (`results/sensitivity.json`; registered summarize() re-run on modified panels):

| Panel | Problems | Accuracy | Mean ktok | Mixed | W [95% CI] | C | WK [95% CI] | Majority W (WM) |
|---|---|---|---|---|---|---|---|---|
| registered | 64 | 10.55% | 15.136 | 9 | −0.00070 [−0.00261, 0.00072] | 0.01039 | −61.2 [−114.4, −19.1] | 0.0112 |
| without 3 checker-unverifiable problems | 61 | 11.07% | 15.092 | 9 | −0.00073 [−0.00275, 0.00077] | 0.01090 | −64.2 [−119.0, −20.1] | 0.0118 |
| without usamo-2006-4__g4 (parser type flag) | 63 | 10.71% | 15.116 | 9 | −0.00071 [−0.00265, 0.00074] | 0.01056 | −62.1 [−115.7, −19.4] | 0.0114 |
| 3 multi-box rows relabelled correct | 64 | 11.13% | 15.136 | 7 | −0.00028 [−0.00208, 0.00091] | 0.01081 | −61.2 [−114.4, −19.1] | 0.0066 |

Relabelling turns konhauser-2015-2__g4 (8/8) and __g6 (8/8) into non-mixed problems. On those two problems the two shortest attempts were exactly the format-rejected ones, which is where their negative per-problem W came from (−0.071 on g4).

## Budget, timing and censoring

GPU time, from `results/lane_events.log` (1 GPU × lane time):
- dry lane: 5.9 min;
- first calibration lane: ≤ 18.7 min (stopped by the 12-02 operator stop; none of its outputs are used);
- calibration: 15.3 min;
- rest: 110.8 min.

Total: **≤ 2.51 GPU-h** of the 4 GPU-h cap (sum of the corrected `jobs.jsonl` GPU rows: 2.51). Cost split: the reported accuracy and tokens cover the 512 panel attempts (dry 10 + calibration 70 + rest 432 rows, all used). Discarded work is only the interrupted first calibration lane, at most 0.31 GPU-h with an unknown token count; it is not part of the panel's token cost. The rest phase took 6,523 s against its 10,500 s deadline. All 432 requests completed, and none were cut by the deadline. Throughput fell in the tail (about 3.7 rows/min until 298/432, slower afterwards) because the last long requests ran at lower concurrency. The only censoring is the registered 16,384-token output cap. It hit 393/512 attempts, all of them at exactly 16,384 tokens. Few capped attempts are degenerate loops: 7 of 393 have a looping score above 0.5 (see Traces).

## Deviations from the prereg

1. **Budget-enforcing lane for the rest phase.** `poc/e0102_lane_rest.sh` is the same server and client as `e0102_lane.sh`, plus `timeout 10500`, a model-hash check, and a cleanup trap. It was added at the Codex pre-flight's request.
2. **Additional executor-run analyses, all after the registered analysis and none of them replacing it:**
   - checker-fixture resolution, with the reference re-checked at 1,200 s;
   - a parser-scope check;
   - the four-panel sensitivity;
   - the trace reading.
3. **Grading items reported as sensitivities, not as relabels.** The 3 multi-box format-strict rejections are reported as a sensitivity only. The registered labels follow the benchmark's last-box rule.
4. **Two job-record corrections.**
   - An ssh connection failure for `fixture_resolution` (rc 255, 0 s, nothing ran) was removed from `jobs.jsonl` before the rerun.
   - The `gen_rest` ssh session never returned after the lane ended (lane exit 0 at 00:43:09 UTC). The hung local ssh was killed by exact PID, and its jobs.jsonl row (rc 0, 6,650 s, 1 GPU) was written by the executor from `lane_events.log`.
5. **Raw generations stored on the SSD.** The 512 rows (339 MB) live at ~/SSD/postech_nlp/E-0102_gen, with `results/gen` as a symlink. All 512 files were verified readable. The gpu-server working copy was deleted.
6. **Permutation order (fixed in audit fix round 2).** W_perm iterated `set(Z)`, so its permutation order depended on Python's hash seed. The states are now iterated in sorted order (`code/e0102_analysis.py`, lines 40 and 130), and only this diagnostic was rerun (mode `wperm`; `results/wperm_sorted_hs0.json`, `wperm_sorted_hs1.json`). The two hash seeds give identical per-problem values; the mean is −0.000159 against the original −0.000144. `summary_full.json` keeps the original run; W, C, B and every registered statistic do not depend on state order and are unchanged (W = −0.000698 in both).
7. **Grading-fixture gate not passed (see Gates).** Generation continued with three checker-unverifiable instances. The registered panel keeps them; the exclusion panel is reported beside it.
8. **Job-record corrections in audit fix round 2.** The gpu-server wrapper writes `gpus: 0` for every command. `gen_calib` is corrected to 1 GPU (0.256 GPU-h), and two missing lane rows are added from `lane_events.log`: `gen_dry` (351 s, 1 GPU; its 10 rows, 131,483 output tokens, are reused in the panel) and `gen_calib_interrupted` (at most 1,120 s, 1 GPU; outputs deleted unread, token count unknown). The pre-correction file is kept as `results/jobs.jsonl.pre_fix2`. The removed fixture_resolution ssh-failure row (rc 255, 0 s) cannot be restored verbatim; it is described here. Failed rows from this round are kept.
9. **Model identity.** The checkpoint has no Hugging Face commit id; per-file sha256 hashes were recorded after calibration (`results/model_sha256_ref.txt`) and re-checked before the rest phase.

## Files

`results/`:
- registered outputs: `summary_full.json`, `calibration.json`, `metrics.json`, `graded.jsonl`, `manifest.json`;
- fixtures: `checker_fixtures*.json`;
- executor checks: `parser_scope.json`, `sensitivity.json`, `traces_summary.json`, `traces_rows.jsonl`, `audit_sample.jsonl`;
- pre-flight: `preflight_codex.md`, `preflight_resolution.md`;
- model hashes: `model_provenance.txt`, `model_sha256_*.txt`;
- run records: `lane_events.log`, `gen_*_index.jsonl`, `jobs.jsonl`, `jobs/`;
- figures: `figures/` and `figures.yaml`.

Code: the executed sources are snapshotted in `code/` (`e0102_{manifest,gen,grade,analysis,audit,figs,lane,lane_rest,fixfix,manifest_helpers,parser_scope,sensitivity,traces}`); the only change from the executed version is the sorted state order in `e0102_analysis.py` plus its new `wperm` mode. The grader imports the benchmark's `run_compute` checker from the project's MathConstruct copy. Job logs are in `results/jobs/` (one per jobs.jsonl row; the gen lanes also log to `results/lane_*.out` and `lane_events.log`).

```exec-report
status: done
gpu_h_used: 2.51
results_dir: experiments/E-0102/results
sanity_test_passed: true
infeasible: false
deviations:
  - "Grading-fixture admission gate not passed as registered: the checker gives no verdict on the reference of imo-shortlist-2023-c2__g4 (timeout at 1,200 s) and imo-shortlist-2017-n6__g4/__g5 (exception); generation continued with a pre-declared exclusion sensitivity, so results are exploratory. All 24 attempts on those instances are capped or unparsed, so the checker was never called on them; excluding them gives W = -0.00073 [-0.00275, 0.00077]."
  - "Rest phase ran through poc/e0102_lane_rest.sh: same server and client as e0102_lane.sh plus timeout 10500 s, a model-file sha256 check and a cleanup trap (added after the Codex pre-flight)."
  - "Executor-added analyses after the registered analysis (none replaces it): parser_scope.json, sensitivity.json (4 panels), traces_summary.json."
  - "Grader kept as registered; 3 two-box format rejections reported as a sensitivity, not relabelled."
  - "Job records: a fixture_resolution ssh-failure row (rc 255, 0 s) was removed before its rerun (described, not restorable); gen_rest row written from lane_events.log after the ssh session hung; fix round 2 corrected gen_calib to 1 GPU and added gen_dry and gen_calib_interrupted rows from lane_events.log (pre-correction file kept)."
  - "Interrupted first calibration lane: at most 0.31 GPU-h, outputs deleted unread, token count unknown; not part of the panel cost."
  - "Model identity by per-file sha256 recorded after calibration (no Hugging Face commit id)."
  - "W_perm diagnostic iterated set(Z) (hash-order dependent); fixed to sorted order and rerun alone (-0.000159, identical under two hash seeds; original -0.000144 kept in summary_full.json)."
  - "Raw generations (512 rows, 339 MB) stored on the SSD with results/gen as a symlink."
changed_files_outside_experiment:
  - poc/e0102_lane_rest.sh
  - poc/e0102_fixfix.py
  - poc/e0102_manifest_helpers.py
  - poc/e0102_parser_scope.py
  - poc/e0102_sensitivity.py
  - poc/e0102_traces.py
  - poc/e0102_analysis.py
summary: "Qwen3-4B, 64 MathConstruct problems x 8 attempts: accuracy 10.5% at 15.14k tokens (U 2.89; 77% capped, 9 mixed problems); W = -0.0007 [-0.0026, 0.0007], inside +-0.010; within-state token derivative -61 [-114, -19]; C = +0.0104, predominantly between-state; exploratory because the grading-fixture gate was not passed (3 checker-unverifiable instances, none of whose attempts reached the checker)."
```

~~~brief
**What changed.** E-0102 (a fresh screen of Qwen3-4B for label-free efficiency rewards) was corrected after its audit; no numbers changed. The code and run logs are now in the experiment folder, the GPU accounting is complete (2.5 GPU-hours), and the report now says plainly that one admission check (checker fixtures) did not pass, so the results are exploratory.

**What was run.** The unchanged Qwen3-4B (thinking on, no tools, no checking) answered 64 MathConstruct development problems, 8 attempts each, at most 16,384 generated tokens. On the same attempts three rewards were compared (shortness among finished attempts, finishing at all, agreeing with the most common answer), splitting their association with correctness into a within-state and a between-state part. In this round only the shuffled-control diagnostic was recomputed, with a fixed state order.

**Result.**
- Accuracy 10.5% (54 of 512) at 15.1 thousand generated tokens per attempt; utility (100 × accuracy − 0.5 × thousand tokens, prompt tokens included) 2.9.
- Within-state association of shortness with correctness: −0.0007 (interval −0.0026 to 0.0007), inside the registered no-effect band of ±0.010. The total association, +0.0104, comes predominantly from finished versus unfinished attempts.
- The shuffled control is −0.00016 with the fixed order (−0.00014 before), identical under two hash seeds.

Strength of support: one experiment, one model, one generation run; exploratory.

**Checks.** The benchmark checker gives no verdict on the reference answers of 3 of the 64 problems. None of the 24 attempts on those problems produced a gradable answer (all hit the token cap or had no parseable answer), so no grade depends on that checker failure, and leaving them out gives the same within-state result.

**Caveats.** Only 9 of 64 problems have both right and wrong attempts, and 77% of attempts hit the token cap, so the within-state estimate rests on few problems. Whether training with these rewards would change accuracy or tokens is not known yet.
~~~

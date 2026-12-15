# E-0124 PFORCE: execution report

**What ran, in 3 sentences.** Starting from the 120 stored high-effort attempts of E-0114 (rounds 0-3, 30 OPC proof problems, gpt-oss-120b), 95 attempts whose thinking was still open at generated-token 16,000 were forced to write the final proof (prefix of 16,000 stored ids plus the closing ids, at most 6,000 new tokens), and 60 fresh medium-effort attempts (2 per problem) were generated; every new proof got one strict judge reading (half got a second) and Claude audited 70 proofs blind. Forcing gave a strict-valid rate of 9/95 forks (p_F = 0.095) and a paired utility gain of -3.1 U against letting the same attempts continue to 48k, with a one-sided 90% interval [-8.4, +1.9] U, so neither the win rule (lower bound > 0) nor the kill rule (upper bound < 0) fired. Medium effort used 6.3 ktok per attempt (0.186 of the 33.8 ktok of one 48k attempt) with a strict-valid rate of 0.25 (0.367 for one 48k attempt). All CPU tests, the judge sanity (0.85) and the fork integrity check passed; the job used 0.394 GPU-h of the 2.0 cap.

## Question
On 30 problems, is the strict-valid rate of a proof forced at 16k generated tokens from the stored thinking prefix near zero, near the 25% of continuing the same prefix to 48k, or in between, and how many tokens does a medium-effort attempt save against one 48k attempt?

## What was run (differences from E-0114)
`code/pforce.py` is E-0114's `pscreen.py` with: (a) the bank read from `experiments/E-0114/results/bank.jsonl` (rounds 0-3, 120 attempts, 95 open at 16k, 26 problems have at least one); (b) `project_or_die` writes INFEASIBLE.json before any non-dry request if the projected end exceeds the stop (not triggered: projected 3,615 s vs stop 5,400 s); (c) all generation and judging are streamed requests, cancelled by socket shutdown at the deadline with tokens kept (no request was cancelled); (d) deadlines count from the Slurm job start (the `start` line of the job log, minus 30 s), so image load, server start-up, one-item check and dry run are included; (e) the score parser accepts Score/SCORE, bold, thin spaces, (0-7), 7 / 7; (f) `analyze` always writes every predicted key (null plus a reason if a phase did not run).

Commands (all through `rloop job --exp E-0124`):
- CPU tests: `srun ... pforce.py tests` (job `..._tests`, rc 0).
- GPU: `bash ../../poc/slurm/job.sh host/rloop/experiments/E-0124/code/e0124_lane.sh` on Slurm RTXPro6000, job 1714595, node n95 (NVIDIA RTX PRO 6000 Blackwell, 97,887 MiB), gpt-oss-120b via `poc/start_server.sh ... --max-model-len 65536 --max-logprobs 5`, vLLM 0.22.0. The lane runs: one-item check (`pforce.py one`), `pforce.py gpu` (judge sanity, dry run, projection, forks + medium + judging, reading 2), stops the server, runs `analyze`.
- CPU: `analyze`, `figs.py` (geo venv), `auditsample`, `auditmerge`.
- Settings: temperature 1.0, top_p 1.0, harmony prompt of E-0114 with date 2026-12-03, user message `<problem>\n\nWrite a complete and rigorous proof.`, fork seeds crc32("pid|200+j"), medium seeds crc32("pid|10+j"), judge = E-0114's strict prompt at medium effort, temperature 0.7.
- Continuation arm: the stored 120 attempts, strict label from E-0114's judge reading 1 with `final_tail` re-parsed by the repaired parser.

## Checks
| Check | Result | File |
|---|---|---|
| Test 1 replay: RESTART(16k,2) minus ONE@48k, rounds 0-3 | -15.42 U (needs -17 to -12); 23 problems with no completion by 16k (needs 23) | results/tests.json |
| Test 2 parser on 73 stored judgments | strict-valid 44 -> 45 (EGMO_2021_1 attempt 3); null scores 6 -> 0; | results/tests.json |
| Test 3 planted coverage (300 reps, n = 30) | kill rate 0.507 at p_F 0.05 (needs >= 0.5), 0.10 at 0.15 (<= 0.2), 0.003 at 0.25 (<= 0.05); win rate 0.15 at 0.15 (<= 0.15), 0.50 at 0.25 (>= 0.4). Two values sit on their thresholds. | results/tests.json |
| Test 4 variance components (n = 30, m = 4) | ratio of estimated to true sigma_b^2 1.055, sigma_w^2 1.011 (within 15%) | results/tests.json |
| Test 7 feasibility stop | raises, writes INFEASIBLE.json, 0 requests; feasible projection does not raise | results/tests.json |
| One item (RMM_Extralist_2023_6, j 0) | fork prompt 16,238 tokens = constructed length; 1,751 forced tokens, finish stop; judge 2/7 INVALID | results/one.json |
| Test 5 fork integrity (3 forks) | all prompt lengths match, 3/3 non-empty, 65,536 context asserted | results/dry.json |
| Test 6 judge sanity | strict balanced accuracy 0.85 (needs 0.75), TPR 0.85, TNR 0.85 | results/sanity.json |
| precheck | OK | |

## Results (30 problems; forks and continuation use the same 95 and 120 attempts; one seed per attempt)
Units: U = 100 x accuracy - 0.5 x ktok, generated tokens charged; judge tokens not charged. Source: results/analysis.json, results/metrics.json.

| Metric (prediction group) | Predicted rule | Observed |
|---|---|---|
| force16_gain_lb90_U (force16 vs one48) | win if > 0 | -8.37 U |
| force16_gain_ub90_U | kill if < 0 | +1.92 U |
| point gain forced minus continue | | -3.13 U = -11.67 accuracy points + 8.54 U from 17.07 fewer ktok |
| forced_valid_rate | win if > 0.15 | 0.0947 (9/95), problem-clustered 80% interval [0.052, 0.140] |
| label_or_input_charge_sign_change | win if < 0.5 | 0 (gain -1.46 U with audit labels on the audited proofs; -9.54 U with the 16k prefix and prompt charged as input; see caveat 1) |
| medium_ktok_ratio_vs_one48 | < 0.65 | 0.186 (6.28 vs 33.80 ktok per attempt, 60 vs 120 attempts) |
| medium_valid_rate | > 0.20 | 0.25 (15/60); one48 0.367 on the same problems |
| judge_audit_agreement_forced | > 0.75 | 0.829 (29/35); continued 0.714 (25/35) |
| heldout_n_req_force16_ub90 | < 560 | 1,346 with the prereg formula 1.96 x s_D_ub^2 (s_D at m = 4 per problem, 90% upper bound 26.2 U); 336 with 0.49 x s_D_ub^2, the formula that matches a 4 U gain (see caveat 2) |

Other numbers:
- Policy utilities (stored attempts): ONE@8k 0.2, ONE@16k 8.3, ONE@24k 13.6, ONE@32k 17.7, ONE@48k 19.8, RESTART(16k,2) 4.3, forced 16.6 U (16.7 ktok per attempt, 25.0% valid); medium 21.9 U. Forced utility minus the interpolated fixed-cap frontier at the same cost (9.7 U): +6.9 U.
- Forced-proof terminal table: 95 completed, 0 truncated at 6,000, 0 empty, 0 error, 0 cancelled. Forced proofs average 2,066 tokens.
- Medium: 60/60 completed, none truncated; mean 6.28 ktok.
- Variance components of the forced contrast (4 attempts per problem, 2|2 splits): sigma_b^2 199, sigma_w^2 1,274, s_D (m = 4) 22.8 U.
- Judge reading 2: forks 47 pairs, strict agreement 1.00; medium 30 pairs, 0.967.
- Blind audit (audit label, not ground truth): forced 35 proofs (25 the judge marked VALID or scored 5-6, 10 random others): judge strict-valid 9, audit valid 5, judge-valid-audit-invalid 5, judge-invalid-audit-valid 1. Continued 35 proofs (one per forced proof, same problem where possible): judge valid 21, audit valid 13, 9 and 1 respectively. Judge-vs-audit agreement is lower on continued (0.714) than on forced (0.829) proofs. The continued items were chosen by the matched-sample rule, so they are not a random draw of all continued proofs.
- Active-parameter tokens (5.1e9 x charged tokens, 1e12 per attempt): forced 85.3, continue-to-48k 172.4 (results/analysis.json policy_table).

## Cost
Measured (results/jobs.jsonl): GPU job 1714595 took 1,419 s = 0.394 GPU-h from the Slurm start, including image load (image already on the node), server start-up (161 s to ready), the one-item check, judge sanity, dry run, all generation and judging. CPU jobs 0 GPU-h. Python phases ended at 1,393 s of job time; the generation stop (5,400 s) and the judge stop (6,150 s issue, 6,300 s hard) were never reached.

## Deviations from the prereg
1. The one-item command in the prereg names `E-NEW-A`; it was run as `experiments/E-0124/code/pforce.py one` with the same arguments, inside the GPU job (a second server start-up was not spent on it).
2. The dry run is 3 real forks (the first three open attempts of different problems, same seeds and settings as in the main phase); they are kept as data and not repeated. They were judged like the others.
3. The generation stop is at 5,400 s (1.5 h) from job start, not at 1.6 h; the judging issue stop is 6,150 s. Both earlier than the prereg's ceiling; neither was reached.
4. Reading 2 was run on a seeded half of the forks (47) and of the medium proofs (30), as planned.
5. The n_req formula in the prereg ("1.96 s_D_ub^2 for a 4 U gain") is internally inconsistent (4 U corresponds to 0.49 s_D_ub^2). metrics.json carries the formula as written; analysis.json carries both.
6. The blind audit was read by Claude from files without arm, verdict, score or length; the problem statements repeat across items and the proof style differs by arm, so arm could often be guessed. Items from the same problem were judged independently.
7. Unaudited proofs keep judge labels in the audit-label contrast. In addition a propagation simulation was run (unaudited labels redrawn at the judge-vs-audit rates found in the audited sample, 400 draws); this is an addition to the prereg's "uncertainty is propagated".

## Caveats
1. The audit sensitivity depends on how unaudited proofs are treated. With audit labels on the 70 audited proofs only, the gain is -1.46 U [-6.4, +3.3] (same sign as the primary). In the propagation simulation, where the unaudited continued proofs (judge-valid but often audit-invalid: 9 of 21) are redrawn at the audited rates, the gain is +1.0 to +6.9 U (10th-90th percentile) and the sign is positive in 96.8% of draws. The metric value 0 uses the prereg's primary rule; the sign is not robust under propagation.
2. n_req depends on the formula used (1,346 vs 336), see deviation 5. The screen has an MDE of about 12 U (2.8 x 22.8 / sqrt(30)) at n = 30 problems (26 problems carry a fork).
3. Seed: one run of each fork and each medium attempt; the continuation arm is the single stored generation of each attempt; the paired contrast is per prefix, clustered by problem.
4. Judge readings of the continued arm come from E-0114's server run; forced and medium proofs from this run (same model, prompt, parser, settings). Strict-valid is a judge label (balanced accuracy 0.85 on 40 labelled proofs), not ground truth.
5. Test 3 passed with two rates on their thresholds (0.507 and 0.15).
6. A few proofs I judged invalid were borderline (for example a small omitted step); the audit used the strict rubric of the judge prompt.

## Files
- Code: `code/pforce.py`, `code/e0124_lane.sh`, `code/figs.py`
- Raw: `results/fork.jsonl`, `results/medium.jsonl`, `results/judge.jsonl`, `results/sanity.json`, `results/dry.json`, `results/one.json`, `results/projection.json`, `results/gpu_phases.log`, `results/server_vllm_e0124.txt`, `results/jobs.jsonl`, `results/jobs/`, `results/logs_txt/`
- Audit: `results/audit/` (blind items, `claude_audit_raw.json`, `audit_labels.json`, `audit_agreement.json`; the key is `.key_hidden.json`)
- Analysis: `results/analysis.json`, `results/metrics.json`, `results/tests.json`, `results/figures/`, `results/figures.yaml`

# FACT re-solve rounds 6-7 where FACT-5 is still cheaper than THINK (all task x model cells of E-0273 / E-0278)

- Id: E-0281
- Gap: E-0258 measured FACT-1..3 (fact-checked re-solve of visible failures); whether rounds 4-5 still add accuracy, and at what token cost, is unmeasured. The answer sets the multi-repair comparator any one-repair method (E-0272 DET) is reported against.
- Parent: E-0273 (q4b/q8b MAMO, OptiBench; audited) and E-0278 (remaining 11 cells) FACT-1..5 rows; user D-127 ("5회 결과 보고 think 까지 토큰이 더 남았으면 6회 7회도 해봐").
- Premises: E-0273 (audited): FACT-5 minus FACT-3 q4b MAMO +4.37, OptiBench +3.80, q8b +1.58 / +0.83; FACT-5 tokens 1.7-3.3k vs THINK ~8k (E-0275 p1 cost table, unaudited).
- Author: claude
- Design route: none
- accept_if: none
- Gate objections: none
- Strongest comparator: the cell reference of E-0273 / E-0278 (FACT-5 or FACT-3) and THINK (stored); descriptive baseline extension (no hull contest).
- Published reference numbers: none (project arm).
- Gate lines: none (user-assigned baseline)
- Suite: CHARTER 3b Part A, with the no-check exception for answer-time execution feedback (FACT rounds run the program and feed back its errors; user-assigned baseline extension D-120 / D-127, as E-0273 / E-0278), so the verdict is not evidence for the no-check setting; all five tasks x Qwen3-4B, Qwen3-8B, gpt-oss-20b. Eligible cell: FACT-5 mean in+out tokens (E-0273 / E-0278 analyzer) below THINK mean in+out tokens of the same cell (stored THINK rows: E-0239 freet for Qwen, E-0258 raw_tmed for gpt-oss (reasoning effort medium, seed 1: E-0258 Deviation 2 made it the gpt-oss THINK baseline, replacing the high-effort rows); seeds as stored); the eligibility table is written before generation. Same harness, seed rule, limits and local variant as E-0273 / E-0278.
- Estimand: per eligible task x model, accuracy and mean charged in+out tokens of FACT-6 and FACT-7 (all problems, seeds 1-3; units not visibly failing after round 5 carry their outcome); marginal gains of rounds 6 and 7; FACT-7 minus FACT-5 and FACT-7 minus the cell reference of E-0273 / E-0278; THINK accuracy / tokens shown alongside.
- Hypothesis: Qwen3-4B keeps gaining ~+2 pt per round (E-0273: rounds 4 and 5 each ~+2), Qwen3-8B and gpt-oss-20b gain < 1 pt per round.
- Rival mechanism: the residual failures after round 5 are persistent invented API calls (4B MAMO: 170 of 241), so rounds 6-7 add < 1 pt everywhere.
- Code change: small (round loop extended in the E-0258 harness; round seed = (100 r + s) x 1000 + crc32(id) % 997, the E-0258 formula as stored; task-specific execution limits as E-0258 (MAMO 60 s CPU, OptiBench as stored); sandbox without RLIMIT_NPROC = registered local variant (gs07 shared-account limit, E-0266 p5), labelled in every row; checkpoint / runtime: the loaded weights are verified against the Hugging Face LFS hashes, while the E-0258 checkpoint is known only by its path and its runtime was not recorded, so rounds 4-5 are a registered local variant of the E-0258 harness (labelled `local_variant` in every new row; rounds 1-3 stay the stored rows).; q8b serving for rounds 4-5: vLLM max-model-len 20480, gpu-memory-utilization 0.85 on RTX 3090 24 GB (E-0258 source: 40960 / 0.92, which does not fit 24 GB with the Qwen3-8B weights), part of the same local variant; any prompt over 20480 tokens is a counted `context_overflow` no-output row, reported per task x seed x round.)
- Inputs: E-0273 and E-0278 results/outputs.jsonl and per_unit.jsonl (rounds 1-5 per unit: code, error, facts, tokens), their eval_ids.json; stored THINK rows (E-0239 freet, E-0258 opt_goss_*_freet); E-0258 code; run_nlopt grader; MAMO corrected keys.
- Units: one problem x seed; only units still a visible failure after round 5 get rounds 6-7.
- Units per arm: per eligible cell, all problems x seeds 1-3 as in E-0273 / E-0278.
- Pairing: paired
- Arms: FACT-5 (stored, E-0273 / E-0278), FACT-6, FACT-7 (new); THINK (stored, reference).
- Runs on: any
- Scorer: run_nlopt.correct (E-0258 path)
- Breakdown: task, model, seed, round; failure type per round (API invention, runtime, timeout, no output).
- Recorded: per call: code, error, facts shown, tokens in/out, finish reason.
- Sanity test: regrade of stored rounds 1-3 matches stored flags 100%.
- Sample size: descriptive; paired bootstrap per cell (problem-clustered) for round 4 and 5 gains.
- Test: paired problem-clustered bootstrap 95% CI, 2,000 draws, per cell.
- Threshold basis: 2 pt per round = the smallest gain that would change which repair depth is reported as the multi-repair reference.
- Budget: <= 6 GPU-h; executor $ 30; wall <= 3 h.
- Where: gs07 GPUs 4-7 when idle (< 1 GB used), else Slurm (nlp_E-0281-*).
- Revises: none
- Decision table: per eligible cell, FACT-7 minus FACT-5 >= +2 pt with problem-clustered 95% lower bound > 0 -> FACT-7 becomes the reported multi-repair reference there (labelled multi-repair, D-116), provided FACT-7 mean tokens stay below THINK's; otherwise the E-0273 / E-0278 reference stays. Marginal gains of rounds 6 and 7 reported with intervals; ineligible cells listed with their token numbers.
- Probes needed: none
- Verdict of record: the analyzer (E-0273 analyze273.py extended to rounds 6-7) writing results/verdict_record.json: per eligible cell, FACT-7 minus FACT-5 >= +2 pt (ties at +2 count) with problem-clustered 95% lower bound > 0 -> FACT-7 reference, else the earlier reference.
- Reviewed: none (baseline brief)
- Fix-checked: none
- Revision 1 (12-15 13:1x, after launch_1, before any full run): Suite line declares the execution-feedback exception (launch_1 issue 6). Nothing else changed.
- Revision 2 (12-15 14:1x, after launch_2, before any full run): gpt-oss THINK comparator = E-0258 raw_tmed (its registered baseline, Deviation 2), not the high-effort raw rows; eligibility and token limits recomputed from it.

```predictions
- {role: win, metric: accuracy, group: FACT-7, vs: FACT-5, direction: above, threshold: 0.02}
- {role: kill, metric: accuracy, group: FACT-7, vs: FACT-5, direction: below, threshold: 0.02}
```

## Review dispositions

## Revision history

# FACT re-solve rounds 4-5 (user-assigned baseline, D-120)

- Id: E-0273
- Gap: E-0258 measured FACT-1..3 (fact-checked re-solve of visible failures); whether rounds 4-5 still add accuracy, and at what token cost, is unmeasured. The answer sets the multi-repair comparator any one-repair method (E-0272 DET) is reported against.
- Parent: E-0258 (FACT-1..3 stored, seeds 1-3); D-120 user assignment (exception to D-116 for this measurement only).
- Premises: E-0258 q8b MAMO FACT-1 67.0% @1,322, FACT-3 75.8% @1,604 (stored, audited with E-0258).
- Author: claude
- Design route: none
- accept_if: none
- Gate objections: none
- Strongest comparator: FACT-3 (stored); descriptive baseline extension (no hull contest).
- Published reference numbers: none (project arm).
- Gate lines: none (user-assigned baseline)
- Suite: CHARTER 3b Part A; tasks MAMO and OptiBench only (where DET is measured). Arms are FACT prefixes only: this is a descriptive depth continuation; the E-0272 hull is not re-run here (its arms are stored; the comparison is read later from stored rows), so no claim against the hull is made.
- Estimand: per task x model, accuracy and mean charged in+out tokens of FACT-k, k = 1..5, all problems, seeds 1-3; marginal gain of rounds 4 and 5.
- Hypothesis: diminishing returns: rounds 4-5 add < 2 pt each (E-0258 round 2-3 gains were smaller than round 1).
- Rival mechanism: chained API errors keep resolving, so rounds 4-5 add >= 2 pt each on Qwen3-4B.
- Code change: small (round loop extended in the E-0258 harness; round seed = (100 r + s) x 1000 + crc32(id) % 997, the E-0258 formula as stored; task-specific execution limits as E-0258 (MAMO 60 s CPU, OptiBench as stored); sandbox without RLIMIT_NPROC = registered local variant (gs07 shared-account limit, E-0266 p5), labelled in every row; checkpoint / runtime: the loaded weights are verified against the Hugging Face LFS hashes, while the E-0258 checkpoint is known only by its path and its runtime was not recorded, so rounds 4-5 are a registered local variant of the E-0258 harness (labelled `local_variant` in every new row; rounds 1-3 stay the stored rows).; q8b serving for rounds 4-5: vLLM max-model-len 20480, gpu-memory-utilization 0.85 on RTX 3090 24 GB (E-0258 source: 40960 / 0.92, which does not fit 24 GB with the Qwen3-8B weights), part of the same local variant; any prompt over 20480 tokens is a counted `context_overflow` no-output row, reported per task x seed x round.)
- Inputs: nlp_data/rloop_raw/E-0258/raw opt_{q4b,q8b}_{mamo,optibench}_fact_s{1,2,3}.jsonl(.gz) (rounds 1-3), E-0258 code (gen.py, facts258.py), run_nlopt grader, MAMO corrected keys.
- Units: one problem x seed; only units still a visible failure after stored round 3 get rounds 4-5; others carry their round-3 outcome and tokens.
- Units per arm: per model, MAMO 656 x 3, OptiBench 202 x 3 (all units; the round count applies per unit).
- Pairing: paired
- Arms: FACT-1, FACT-2, FACT-3 (stored), FACT-4, FACT-5 (new).
- Runs on: any
- Scorer: run_nlopt.correct (E-0258 path)
- Breakdown: task, model, seed, round; failure type per round (API invention, runtime, timeout, no output).
- Recorded: per call: code, error, facts shown, tokens in/out, finish reason.
- Sanity test: regrade of stored rounds 1-3 matches stored flags 100%.
- Sample size: descriptive; paired bootstrap per cell (problem-clustered) for round 4 and 5 gains.
- Test: paired problem-clustered bootstrap 95% CI, 2,000 draws, per cell.
- Threshold basis: 2 pt per round = the smallest gain that would change which repair depth is reported as the multi-repair reference.
- Budget: <= 3 GPU-h; executor $ 15; wall <= 2 h; lowest priority: only GPUs not used by E-0271 / E-0272 (gs07 4-7 idle ones, or Slurm).
- Where: gs07 GPUs 4-7 when idle (< 1 GB used), else Slurm (nlp_E-0273-*).
- Revises: none
- Decision table: round-5 gain over FACT-3 >= 2 pt with lower bound > 0 in a cell -> FACT-5 becomes the reported multi-repair reference there (still labelled multi-repair, D-116); < 2 pt or interval spanning 0 -> FACT-3 stays the reference. Descriptive only; no method is adopted.
- Probes needed: none
- Verdict of record: the analyzer code/analyze273.py writing results/verdict_record.json: per task x model cell, FACT-5 minus FACT-3 >= +2 pt with problem-clustered 95% lower bound > 0 -> FACT-5 reference, else FACT-3; score.py pooled output is a diagnostic only.
- Reviewed: none (baseline brief)
- Fix-checked: fixcheck_3, sha256 dc09ea85d3f73553

```predictions
- {role: win, metric: accuracy, group: FACT-5, vs: FACT-3, direction: above, threshold: 0.02}
- {role: kill, metric: accuracy, group: FACT-5, vs: FACT-3, direction: below, threshold: 0.02}
```

## Review dispositions

## Revision history
- Revision 3 (12-15, launch_4 before any full run): q8b serving configuration (20480 / 0.85 on RTX 3090) registered as part of the local variant, context overflow counted. Old text in prereg.r2.md.
- Revision 2 (12-15, launch_2 before any full run): checkpoint / runtime continuation registered as a labelled local variant. Old text in prereg.r1.md.
- Revision 1 (12-15, launch_1 before any full run): seed wording corrected to the E-0258 formula; Suite Part A and hull scope; verdict of record moved to the per-cell analyzer; execution limits and sandbox variant registered. Old text in prereg.r0.md.

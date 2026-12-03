> Re-submitted after an engine restart (cycle stopped to adopt template update 5855ed1). The execution itself was completed earlier and is unchanged: same artifacts in experiments/E-0050/results/.

# E-0050 execution report — stored MathConstruct OWN-EF matching prerequisites (claim C-0080)

## Summary
E-0050 checks whether the 12 stored MathConstruct OWN-EF seed files (gpt-oss-120b, tool-integrated reasoning with an answer-format check at submission; 276 instances × 12 seeds = 3,312 rows) keep enough row-linked metadata to form strict, outcome-independent, termination-matched pairs of attempts. The hand-built fixture passed every check. On the real panel the strict pair manifest is **empty (0 of 18,216 possible same-instance seed pairs)**. The only missing requirement is required field 5: no stored row, run log or queue script has a session-start record or session identifier. All other requirements are met by 3,307 of 3,312 rows, and the lineage-relaxed inventory holds 17,038 pairs on all 276 instances, every one with lineage "unknown". Under the prereg decision table this is the outcome "completed inspection establishes absent required metadata (session lineage)". It is not a refutation of any termination or reward-transfer hypothesis.

## What was run
- Code: `poc/e0050_mcmeta.py` (new file, sha256 6fde30d2…dfd60), zero GPU, on the gpu-server container `sj_nlp`, via `host/rloop/tools/gpu-server_job.sh` (jobs.jsonl: fixture rc 0 in 1 s; run rc 0 in 2 s).
- Commands: `python3 e0050_mcmeta.py fixture`, then `python3 e0050_mcmeta.py run`.
- Inputs frozen before pairing (`results/manifest.json`): sha256 of the 12 files `results/x44/tirsubf_OWN_mcong_medium_s{1..12}.jsonl` (276 lines each), the expected key manifest (276 ids from `run_compute.problems("mcong")`), and dependency hashes.
- Run-level metadata (`results/run_mapping.json`): for each seed, exactly one queue script `gpu-server/queue/done/<ts>_<tag>.sh` and one run log `results/run_<tag>.log`. Each log shows a single invocation `tir_submit_fmt.py <seed>` whose final line reports "of 276". This gives an explicit file-to-run mapping covering all rows of all 12 files: model `openai/gpt-oss-120b`, reasoning effort `medium`, `TIR_MAXCALLS=200`, `TIR_CTX=65000`, recipe OWN-EF (no `SF_*` overrides).

## Results (denominator 3,312 rows = 276 instances × 12 seeds)

| Requirement | Source | Coverage |
|---|---|---|
| 1. Instance–seed identity | row `id` + filename seed (one run per file) | 3,312 / 3,312 unique; 0 missing, 0 extra, 0 identical duplicates, 0 conflicting duplicates |
| 2. Valid token count | row `out_tokens` | 3,307 / 3,312 valid. The 5 rows with finish `error JSONDecodeError(...)` carry 0, which the generator's exception handler writes without measuring, so they count as unmeasured, not as genuine zero |
| 3. Exact finish + truncation | row `finish`; truncation from the generator's documented finish map (`length` = cap reached) | finish 3,312 / 3,312 (submitted 3,159, stop 138, length 10, error 5); truncation explicit for 3,307, unknown for the 5 error rows; 10 truncated |
| 4. Model, recipe, effort, tool budget | run-level, explicit file→run mapping | 3,312 / 3,312 mapped, identical across seeds. Checkpoint is identified by model name only (no revision or hash) |
| 5. Separate session initialization | none found in rows, run logs or queue scripts | **0 / 3,312** |
| Failure category (literal field) | absent | recorded as "unknown" for all rows |

- Rows meeting every requirement except lineage: 3,307 / 3,312. Rows meeting all requirements (A): 0.
- **Strict pairs: 0** (predicted possibilities: nonempty, subset, or empty; observed: empty).
- Lineage-relaxed pairs: 17,038 of 18,216 possible (276 × 66), covering 276 / 276 instances; by shared finish: submitted 16,798, stop 238, length 2. All are tagged lineage "unknown". Per the prereg, this inventory does not authorize a relaxed correctness test.
- Optional fields: final answer, stored correctness, grader detail string and tool-call count are present on 3,312 / 3,312 rows. The following are absent: grader version, problem statement (task manifest only), logits or log-probabilities, per-row execution logs or traces, and charged-token components beyond completion tokens (no prompt or tool-output tokens, and no tokens for the 5 errored attempts). Complete accounting inputs therefore do not exist, and missing costs were not set to zero. Accuracy and U were not evaluated.

## Deviations and notes
- File name `poc/e0050_mcmeta.py` instead of the prereg's suggested `poc/t01_fields.py`, as the executor instructions required.
- Output directory is set through an env var (`E50_OUT`, defaulting to the prereg path). Before the logged run, I ran a local pre-check of the fixture into a scratch dir and deleted it. The official fixture result is the logged gpu-server job.
- The generator's code shows a fresh tool sandbox and token context per attempt. This is source code, not a row-linked start record or generation metadata, so under the prereg it was not counted for requirement 5. The generator's docstring also says these seeds reuse the sampling seeds of the earlier OWN-E files (other runs, outside this panel).
- `tir_submit_fmt.py` was last modified 2026-11-28 01:20 UTC. That is after the s1–s6 runs finished (01:18 UTC at the latest) and before s7–s12. The code version used at run time was not recorded. The edit added the default-empty `SF_EXTRA` option, but this is not verifiable from stored records.
- No manual label audit was required or done.

## Artifacts (results/)
`fixture_result.json` (expected and observed census and pair lists, checks), `manifest.json`, `schema.json`, `run_mapping.json`, `rows.jsonl` (per-row eligibility with file offsets), `exclusions.json`, `pairs.json` (strict = [], relaxed list), `report.json`, `jobs.jsonl`, `jobs/*.log`.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0050/results
sanity_test_passed: true
deviations:
  - "script named poc/e0050_mcmeta.py instead of poc/t01_fields.py (executor instruction)"
  - "generator source showing a fresh session per attempt was not counted as row-linked session evidence (prereg rule); reported as a note"
  - "checkpoint identity is model name only; generator code version at run time unrecorded (file modified between s6 and s7 runs)"
changed_files_outside_experiment: ["poc/e0050_mcmeta.py (new)"]
summary: "Fixture passed; 3,312 MathConstruct OWN-EF rows: 3,307 meet all non-lineage requirements, 0 have session-start records, so strict pairs = 0; lineage-relaxed pairs = 17,038 on 276/276 instances (lineage unknown)."
```

~~~brief
**What changed.** E-0050 (a stored-record inventory for claim C-0080, which concerns whether termination-matched attempt pairs can be built) found that the 12 stored MathConstruct OWN-EF seed files cannot give any strict matched pair. The reason is that no session-start record exists anywhere in the stored data.

**What was run.** A new strict reader went through all 3,312 stored attempts (276 MathConstruct instances × 12 inference seeds of gpt-oss-120b, tool-integrated, with an answer-format check at submission). It checked each required field. Run settings were linked to rows only through each seed file's single logged run. Pairs were built from metadata alone; correctness was never read. No GPU, generation or grading was used.

**Result.** Instance–seed identity, exact finish value and run settings (model name, medium reasoning effort, 200-tool-call budget, same recipe for all 12 seeds) are present for all 3,312 rows. A valid token count and explicit truncation status are present for 3,307. The 5 errored attempts have an unmeasured zero token count. No row, run log or job script records session initialization, so strict pairs = 0 out of 18,216 possible same-instance pairs. If lineage is ignored there would be 17,038 pairs covering all 276 instances, all with unknown lineage. The preregistration says this relaxed list does not authorize a correctness test. A literal failure-category field, grader version, log-probabilities, per-attempt logs and full token accounting (prompt and tool-output tokens) are absent.

**Checks.** The hand-built fixture passed every declared check: duplicates, zero versus missing tokens, exact finish strings, unknown truncation, continued sessions across seeds, partial run coverage, mismatched settings, and unchanged pair lists when correctness labels are flipped. One deviation: the script name differs from the one the preregistration suggested.

**Caveats.** The generation code builds a fresh session per attempt. The preregistration does not count code as a stored start record, which is why the strict count is zero and not 17,038. The model is identified by name only, with no checkpoint revision. The generator file was edited between the seed-6 and seed-7 runs, and the code version used at run time was not recorded.
~~~

# E-0273 smoke (fix round after launch_1)

code hash (find code -type f | sort | xargs sha256sum | sha256sum, in experiments/E-0273): 9c612d68b0cffb30e9073b1cc8381c1f0e880dc1945f64d59b7b3dd01a145592 (superseded: current hash at the end of this file, fix round 4)

GPU smoke: Slurm RTX3090 jobs E-0273-smoke3-q4b (1785131), E-0273-smoke3-q8b (1785132), both EXIT 0; 3 units per cell (mamo s1, optibench s1) x 2 models; rows in results/smoke/opt_<m>_<t>_fact45_s1.jsonl.
Smoke analysis lists 'missing 10' units: smoke restricts each cell to the first 15 problems plus units with a fact45 row, and the visible-after-round-3 ones among the 15 that were not sampled (--limit 3) have no row; they are dropped (smoke only; the full run errors on any missing row: finalize rc 3, cell verdict invalid_missing_arm).

## Sanity test
stored rounds 1-3 regrade: expected 100% equal, tolerance 0; actual 5649/5649 (mismatch 0).

## Decision fixtures through the successful finalize path (finalize.sh -> analyze273.py --fixture -> verdict_record.json -> finalize.done; score.py = pooled diagnostic)
| case | expected cell verdict | actual | finalize rc / done | cell FACT-5 minus FACT-3, 95% CI (pt) | score.py pooled (diagnostic) |
|---|---|---|---|---|---|
| gain_below_1p5pt | {'q4b/mamo': 'FACT-3'} (rc 0, done True) | {'q4b/mamo': 'FACT-3'} | 0 / True | {'q4b/mamo': [1.5, 0.8, 2.3]} | kill |
| gain_exactly_2pt_lb_pos | {'q4b/mamo': 'FACT-5'} (rc 0, done True) | {'q4b/mamo': 'FACT-5'} | 0 / True | {'q4b/mamo': [2.0, 1.2, 2.9]} | promote |
| gain_above_3pt | {'q4b/mamo': 'FACT-5'} (rc 0, done True) | {'q4b/mamo': 'FACT-5'} | 0 / True | {'q4b/mamo': [3.0, 2.0, 4.1]} | promote |
| interval_spans_zero_mean_3pt | {'q4b/mamo': 'FACT-3'} (rc 0, done True) | {'q4b/mamo': 'FACT-3'} | 0 / True | {'q4b/mamo': [3.0, -3.0, 9.0]} | promote |
| missing_FACT5_arm | {'q4b/mamo': 'invalid_missing_arm'} (rc 3, done False) | {'q4b/mamo': 'invalid_missing_arm'} | 3 / False | {'q4b/mamo': [None, None, None]} | hold |
| two_cells_pooled_vs_cell | {'q4b/mamo': 'FACT-5', 'q8b/mamo': 'FACT-3'} (rc 0, done True) | {'q4b/mamo': 'FACT-5', 'q8b/mamo': 'FACT-3'} | 0 / True | {'q4b/mamo': [3.0, 2.0, 4.1], 'q8b/mamo': [3.0, -3.0, 9.0]} | promote |
all fixtures as expected: True. Fixtures: exactly +2.0 pt (20 gains / 1000, lower bound +1.2) -> FACT-5; +1.5 -> FACT-3; +3.0 -> FACT-5; +3.0 with CI [-3.0, +9.0] -> FACT-3 while score.py pooled says promote (the launch_1 disagreement, now only a diagnostic); a cell without FACT-5 -> invalid_missing_arm, finalize rc 3, no finalize.done.

## Known-answer contrast
FACT-3 50.0% vs FACT-5 52.0% (fixture, tokens FACT-3 900, FACT-5 1900): registered difference expected +0.02 / +1000 tokens; actual 0.0200 / 1000; ok True.

## Reference match (results/smoke/ref_rows_q4b.json, ref_rows_q8b.json; results/ref_source_hashes.json)
- q4b: loaded dir /SSD/huggingface/Qwen/Qwen3-4B; sha256 of every loaded safetensors file equals the Hugging Face LFS sha256 of the source repo commit 1cfa9a720891: True (3 files); config torch_dtype bfloat16; server log dtype=torch.bfloat16, vLLM 0.22.0 (engine log line); E-0258 stored rows used the same /SSD/huggingface/<org>/<name> path convention (E-0258 lane.sh:49), identity of the E-0258-time files is by path only.
  - FACT-1 q4b/mamo/mamo_easy-123/s1: prompt sha 9ddffcd378f6632c (stored 9ddffcd378f6632c, match True); server input tokens 497 vs stored 497 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-2 q4b/mamo/mamo_easy-123/s1: prompt sha c91b97400b862d24 (stored c91b97400b862d24, match True); server input tokens 644 vs stored 644 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-3 q4b/mamo/mamo_easy-123/s1: prompt sha cf44d35c380d28fc (stored cf44d35c380d28fc, match True); server input tokens 657 vs stored 657 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-4 q4b/mamo/mamo_easy-123/s1: prompt sha 050fc47383918d3b (stored 050fc47383918d3b, match True); server input tokens 671 vs stored 671 (match True); regrade matches stored flag: n/a (new round: stored = this smoke row); reference: none exists (new round); builder identical to rounds 1-3, difference = round depth (registered)
  - FACT-5 q4b/mamo/mamo_easy-123/s1: prompt sha 27c54b9c1b5bb60c (stored 27c54b9c1b5bb60c, match True); server input tokens 787 vs stored 787 (match True); regrade matches stored flag: n/a (new round: stored = this smoke row); reference: none exists (new round); builder identical to rounds 1-3, difference = round depth (registered)
- q8b: loaded dir /SSD/huggingface/Qwen/Qwen3-8B; sha256 of every loaded safetensors file equals the Hugging Face LFS sha256 of the source repo commit b968826d9c46: True (5 files); config torch_dtype bfloat16; server log dtype=torch.bfloat16, vLLM 0.22.0 (engine log line); E-0258 stored rows used the same /SSD/huggingface/<org>/<name> path convention (E-0258 lane.sh:49), identity of the E-0258-time files is by path only.
  - FACT-1 q8b/mamo/mamo_easy-32/s1: prompt sha ad0cea3386fb5b7b (stored ad0cea3386fb5b7b, match True); server input tokens 461 vs stored 461 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-2 q8b/mamo/mamo_easy-32/s1: prompt sha d6ff39815d1e4091 (stored d6ff39815d1e4091, match True); server input tokens 552 vs stored 552 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-3 q8b/mamo/mamo_easy-32/s1: prompt sha 3bb26a1dd057a59f (stored 3bb26a1dd057a59f, match True); server input tokens 571 vs stored 571 (match True); regrade matches stored flag: True; reference: stored E-0258 round (FACT-1..3)
  - FACT-4 q8b/mamo/mamo_easy-32/s1: prompt sha bc1bcec7f666769b (stored bc1bcec7f666769b, match True); server input tokens 590 vs stored 590 (match True); regrade matches stored flag: n/a (new round: stored = this smoke row); reference: none exists (new round); builder identical to rounds 1-3, difference = round depth (registered)
  - FACT-5 q8b/mamo/mamo_easy-32/s1: prompt sha 4aacc0d2c1a035dd (stored 4aacc0d2c1a035dd, match True); server input tokens 609 vs stored 609 (match True); regrade matches stored flag: n/a (new round: stored = this smoke row); reference: none exists (new round); builder identical to rounds 1-3, difference = round depth (registered)
- Token ids of the rendered input are not listed (no tokenizer on the login node); the server's prompt_tokens equals the stored in_tokens for every FACT-1..3 row and the rebuilt prompt sha equals the stored sha.
- FACT-4 / FACT-5: no released reference exists (new rounds); registered difference = round depth; rows labelled local variant: sandbox E0258 limits without RLIMIT_NPROC.

## Production scorer
results/smoke/per_unit.jsonl, metrics.json, verdict_record.json (analyze273.py --smoke); score.py output results/smoke/score_stdout.txt: no problems (pooled value is diagnostic only). Per-task execution limits verified on the rows: mamo cpu_limit_s 60 (8 rounds), optibench 3600 (11 rounds), all `sandbox`=E0258_limits+no_RLIMIT_NPROC.

## Failure categories
results/smoke/tables.md: per round 1-5 incl. the last round: answered_correct / answered_wrong / api_invention / runtime_failure / timeout / no_output / unclassified (0 in smoke); outputs.jsonl `category`.

## Fix round 2 (exec_3, CPU only)
- fail_cat: api_invention needs invalid-API evidence in the round's stderr tail; DCPError/DGP and other modeling-rule errors -> runtime_failure; extraction failure / no stderr -> unclassified. Smoke outputs recount (19 rows): runtime_failure 9, api_invention 5, answered_correct 4, answered_wrong 1 (previously the 4 DCP rows were api_invention; the 4 MakeRowConstraint overload-mismatch rows remain api_invention, 1 AttributeError-free TypeError row is runtime_failure).
- local_variant: true written by gen273.py row writer and stamped by analyze273.py; GPU smoke not re-run, so the writer line is verified by reading the code (gen273.py:142), not by a new row.
- CPU smoke (smoke.sh finish) re-run: cpu_checks ok, score.py problems [], finalize.sh rc 4 (expected, full jobs not done). code hash 9c612d68b0cffb30e9073b1cc8381c1f0e880dc1945f64d59b7b3dd01a145592

## Fix round 3 (exec_4, CPU only)
- fail_cat classifies from the FULL exception diagnostic before any truncation (analyze273.py:full_diag): rounds 4-5 rows written by gen273.py now keep the untruncated stderr in `err_full` (the 300-character `err` stays); every stored failing round without `err_full` (stored rounds 1-3, and the smoke rows, which predate the field) gets its full stderr from code/fullerr273.py, which re-runs the stored program with gen273.run_task_code (CPU Slurm job in the project image; status of the re-run must equal the stored status, else the round classifies from its stored tail and outputs.jsonl `err_source` = tail). outputs.jsonl records `err_source` (row / rerun / tail) and `err_full_chars`.
- api_invention now = invalid API call: AttributeError no attribute, unknown member / function, missing import name, wrong signature (overload mismatch `Wrong number or type of arguments` / `No matching ...`, TypeError missing required argument, takes N positional arguments, unexpected keyword argument). DCPError / DGP and other modeling-rule errors stay runtime_failure; extraction failures and empty stderr stay unclassified.
- Smoke: results/smoke/full_err.jsonl (58 rows re-run in Slurm job E-0273-fullerr-smoke, 0 skipped); analyzer regenerated per_unit / metrics / tables / outputs. Recount of the 19 smoke outputs rows: api_invention 10 (5 AttributeError no attribute, 4 MakeRowConstraint overload mismatches, 1 SetInteger() missing required argument), runtime_failure 4 (2 DCPError, 2 DGP-not-DCP), answered_correct 4, answered_wrong 1; every failing row has err_source rerun. (Previous round: api_invention 5, runtime_failure 9.)
- finalize.sh runs fullerr273.py as a CPU Slurm job (waited for, `sbatch --wait`) before analyze273.py in the real run; fixtures skip it (E0273_FIXTURE set).
- CPU smoke re-run: cpu_checks ok (sanity 5649/5649, six decision fixtures, known answer), score.py problems [], finalize.sh rc 4 (expected, full jobs not done). code hash 8a6372b36f75c4ac063ab0b201ef3e324bc96f1ab6aa675e467d678c27819377

## Fix round 4 (exec_5, CPU only; no GPU run)
Verdict of record: `code/analyze273.py:decide` (per task x model cell; FACT-5 minus FACT-3 >= +2.0 pt, exactly +2.0 counts, and problem-clustered 95% lower bound > 0). finalize.sh writes `results/verdict_record.json` (the file the PI scores from): per cell `decision`, `gain_5_3_pt`, `ci95_lo_pt`, `ci95_hi_pt`, `n_problems`, `n_seeds`, a `boundary` text and the top-level field `verdict_of_record` naming analyze273. scripts/score.py (kit, unedited) pools all cells and units: its promote / kill / hold is NON-DECISIVE (labelled in the file's `note`, in manifest.md and in the last column below).

### Decision cases through finalize.sh (success path, analyze273 --fixture) -> verdict_record.json, expected vs actual per cell
| case | cell | expected | actual | gain (pt) | 95% CI (pt) | n | ok | finalize rc / done | score.py pooled (non-decisive) |
|---|---|---|---|---|---|---|---|---|---|
| gain_below_1p5pt | q4b/mamo | FACT-3 | FACT-3 | 1.5 | [0.8, 2.3] | 1000 | True | 0 / True | kill |
| gain_exactly_2pt_lb_pos | q4b/mamo | FACT-5 | FACT-5 | 2.0 | [1.2, 2.9] | 1000 | True | 0 / True | promote |
| gain_above_3pt | q4b/mamo | FACT-5 | FACT-5 | 3.0 | [2.0, 4.1] | 1000 | True | 0 / True | promote |
| interval_spans_zero_mean_3pt | q4b/mamo | FACT-3 | FACT-3 | 3.0 | [-3.0, 9.0] | 100 | True | 0 / True | promote |
| gain_ge2_ci_touches_zero | q4b/mamo | FACT-3 | FACT-3 | 2.0 | [0.0, 6.0] | 50 | True | 0 / True | promote |
| missing_FACT5_arm | q4b/mamo | invalid_missing_arm | invalid_missing_arm | None | [None, None] | 1000 | True | 3 / False | hold |
| two_cells_pooled_vs_cell | q4b/mamo | FACT-5 | FACT-5 | 3.0 | [2.0, 4.1] | 1000 | True | 0 / True | promote |
| two_cells_pooled_vs_cell | q8b/mamo | FACT-3 | FACT-3 | 3.0 | [-3.0, 9.0] | 100 | True | 0 / True | promote |
| four_cells_mixed | q4b/mamo | FACT-5 | FACT-5 | 2.0 | [1.2, 2.9] | 1000 | True | 0 / True | promote |
| four_cells_mixed | q4b/optibench | FACT-3 | FACT-3 | 2.0 | [0.0, 6.0] | 50 | True | 0 / True | promote |
| four_cells_mixed | q8b/mamo | FACT-3 | FACT-3 | 3.0 | [-3.0, 9.0] | 100 | True | 0 / True | promote |
| four_cells_mixed | q8b/optibench | FACT-5 | FACT-5 | 3.0 | [2.0, 4.1] | 1000 | True | 0 / True | promote |

All 12 rows as expected (decision and the verdict_record fields); `decision_fixtures_all_ok` True in cpu_checks.json. Five requested cases: exact +2.0 with lower bound +1.2 -> FACT-5 (gain_exactly_2pt_lb_pos); gain 2.0 with CI [0.0, 6.0] touching zero -> FACT-3 (gain_ge2_ci_touches_zero, 1 gain of 50); interval spanning zero -> FACT-3; < 2 pt -> FACT-3; mixed outcomes across the four cells q4b/mamo FACT-5, q4b/optibench FACT-3, q8b/mamo FACT-3, q8b/optibench FACT-5 (four_cells_mixed) while score.py pools them to "promote". Fixture cell n and the pooled score are fixtures only (FACT-5 rows are synthetic).

### q8b configuration (item 3)
E-0258 q8b: max-model-len 40960, memory fraction 0.92 (experiments/E-0258/code/lane.sh:43). Launch: 20480 / 0.85 kept. Reason: cannot be verified without a GPU (CPU config read only); estimate: Qwen3-8B bf16 weights about 15.3 GiB, KV 36 layers x 8 kv heads x 128 x 2 x 2 B = 144 KiB/token, so one 40960-token sequence needs about 5.6 GiB; at 0.92 of a 24 GB RTX3090 (22.1 GiB) minus weights and activation / graph memory, the KV pool is likely under 5.6 GiB, so vLLM would probably refuse to start. Recorded as a deviation in report.md. Smoke engine lines as run: `settings: model Qwen/Qwen3-4B (q4b) max-model-len 40960 gpu-memory-utilization 0.80` and `settings: model Qwen/Qwen3-8B (q8b) max-model-len 20480 gpu-memory-utilization 0.85` (results/logs/E-0273-smoke3-q*.log).

### Failure types (item 4)
analyze273.py writes `failure_types.jsonl` (+ a table in tables.md): rows keyed task, model, seed, round with counts api_invention / runtime_failure / timeout / no_output (+ answered_correct, answered_wrong, unclassified, reached); seeds not pooled. Smoke: results/smoke/failure_types.jsonl (20 rows = 2 models x 2 tasks x seed 1 x rounds 1-5). Traced in manifest.md.

### Rerun
smoke.sh finish: sanity 5649/5649, known answer ok, score.py problems [] (pooled value diagnostic), finalize.sh without full jobs rc 4 (expected). GPU smoke rows unchanged (analysis-only change). code hash (fix round 4): ca45041fa9274a903faff818b03878fba7e413748d931af85a9ce44952c798a4

## Fix round 5 (exec_6, CPU only; no GPU run): context_overflow (launch_5 issue)
Registered rule (prereg Revision 3): q8b rounds 4-5 run at max-model-len 20480; a prompt over the limit is a counted `context_overflow` no-output row.
- gen273.py: `chat_guard` detects the server's context-length refusal (never retried; limit and prompt tokens parsed from the message, limit from E0273_MAXLEN = the server's max-model-len, set per model in lane273.sh). Prompt over the limit -> `overflow_row` for that round and every later round (the prompt only grows): status/finish `context_overflow`, no code, wrong, in/out tokens 0 (refused by the server, nothing charged), field `context_overflow` {why, prompt_tokens, limit}; the job no longer fails on it; stats counter `context_overflow_rows`. A prompt that fits but whose prompt + 8192 completion tokens does not is re-asked once with max_tokens = limit - prompt - 8 (row field `max_tokens_used`; a deviation only for such prompts; below 256 tokens left it counts as overflow). No tokenizer on the login node, so detection is by the server refusal, not a pre-count.
- analyze273.py: failure category `context_overflow` (per round table, failure_types.jsonl and its table by task x model x seed x round). The unit stays in paired accuracy (wrong, FACT-4/5 = 0 for it) and token accounting (stored tokens, 0 for the refused rounds).
- finalize.sh: test hook E0273_NOFULLERR (skips the full-stderr Slurm step; fixtures only).
- Fixture (code/smoke_overflow.py -> results/smoke/overflow_checks.json, results/smoke/fixtures/context_overflow/): helpers on faked errors: refused 21000 > 20480 -> overflow after 1 call; 15000-token prompt -> re-ask with max_tokens 5472, answered; connection error -> 2 retries then answered: ok True. Stored-format fixture (q8b/mamo s1, 3 smoke units, one with rounds 4-5 replaced by overflow rows) through finalize.sh: rc 0, finalize.done written; failure_types q8b/mamo/s1 round 4: context_overflow 1 (reached 3), round 5: context_overflow 1 (reached 2); the unit's accuracy FACT-3/4/5 = 0/0/0, tokens 2829/2829/2829 (unit kept, refused rounds charged 0); outputs.jsonl has 2 rows status context_overflow, category context_overflow, correct false, out_tokens 0: ok True.
- Re-run: smoke_cpu.py (sanity 5649/5649, 7+1 decision fixtures, known answer: all ok), analyzer on the smoke rows (missing 10 as before), score.py problems [].
- Code hash (fix round 5, superseded): ca09fc4199a510680745b0fab10aa279524edb8cad0f93adc962c7cce220cabd

## Fix round 6 (exec_7, CPU only; no GPU run): launch_6 issues
1. gen273.py chat_guard: `context_overflow` only on evidence that the prompt itself exceeds the input limit (refusal states prompt tokens P > limit). P <= limit but P + max_tokens > limit: re-ask with max_tokens = remaining context (min(8192, rem-8), or rem-1 / 1 when rem <= 8; any positive amount; field max_tokens_used). Refusal without a parsable prompt length: retried as an ordinary error; persisting (4 attempts), or a fitting prompt still refused (0 tokens left) -> `serve_error` no-output row for that round only (status/finish serve_error, wrong, 0 tokens, category no_output; stats serve_error_rows). A round-4 overflow forces round-5 overflow only because the overflow was on the input (the prompt only grows).
2. analyze273.py: bump(): `no_output` is the inclusive total (no code / no parseable answer / serve_error / context_overflow), `context_overflow` its subtotal; `reached` counted once per unit-round; tables and failure_types.jsonl headers say so.
- Fixtures (code/smoke_overflow.py -> results/smoke/overflow_checks.json): helper cases refused 21000 -> overflow (1 call); 15000 -> ok after 2 calls (mt <= 5480); 20400 (80 left) -> ok, mt 1..80; 20479 (1 left) -> ok, mt 1; 20480 (0 left) -> serve_error; unparsable persistent -> serve_error after 4 calls; unparsable once -> ok after 2; connection error -> ok after 3: helpers_ok true. Finalized fixture (q8b/mamo s1; one unit overflow rounds 4-5, one unit serve_error round 4) through finalize.sh: rc 0, finalize.done; round 4 reached 3, no_output 2, context_overflow 1; round 5 reached 2, no_output 1, context_overflow 1; reached equals the sum of exclusive categories; serve_error row category no_output: fixture_ok true.
- CPU checks re-run: cpu_checks.json (sanity, decision fixtures, known answer all ok), analyzer on smoke rows, score.py (no problems), finalize.sh without full jobs rc 4 as expected. GPU smoke rows unchanged (writer path for rounds 4-5 of real prompts not re-run on GPU; fixed code exercised on faked server errors).
- Code hash (fix round 6): 9df683621f4eebe188a1dcccb0a2fc5e73a825eacddcb77e4211461f3aef758f

## Fix round 7 (exec_8, CPU only): launch_7 issues
1. gen273.py:main.one: round-4 serve_error no longer stops the loop; round 5 still runs. Fixture (smoke_overflow.py, finalized via finalize.sh -> analyze273.py): unit A rounds 4-5 = context_overflow rows; unit B = round 4 serve_error + a successful round 5 (stored real row relabelled round 5; 532 in / 250 out tokens). Result: finalize rc 0, finalize.done; round 4 reached 3, no_output 2, context_overflow 1; round 5 reached 3, no_output 1, context_overflow 1; unit B round 5 category answered_wrong (counted as reached, tokens kept): fixture_ok True.
2. gen273.py:chat_guard: reduced-cap flag. Fake server refusing a fitting prompt (15000) even at the reduced cap: 2 requests (max_tokens 8192, then 5472), then serve_error: expected 2, actual 2. Other helper cases unchanged (refused 21000 -> overflow, 1 call; 15000 -> ok after 2; 80 / 1 left -> ok; 0 left -> serve_error; unparsable persistent -> serve_error after 4; unparsable once -> ok after 2; connection error -> ok after 3): helpers_ok True.
- smoke.sh finish re-run: sanity, 7+1 decision fixtures, known answer ok; score.py problems []; finalize.sh without full jobs rc 4 (expected). GPU smoke rows unchanged (writer path for real prompts untouched; fixed code exercised on faked server errors).
- code hash (fix round 7): 4ebf4bb2e083d19ff5ce138858efe63d0d296ef88a5171dc37e5d89f5aed4582

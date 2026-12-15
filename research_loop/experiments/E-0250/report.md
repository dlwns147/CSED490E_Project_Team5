status: abandoned        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0250

## Milestones
- [x] code written (code/: gen.py, lane.sh, build250.py, sanity0.py, sanity1.py, probe.sh, poolfill*.py, gpu-server_launch/run/watch/pull.sh,
      launch_full.sh, finalize.sh, smoke_score.sh; feedback.py, fresh.py, e0232_build.py, build234.py, build246.py, e0228/, e0231/ = byte
      copies of E-0246's)
- [x] sanity tests (0) both servers start + one CHEAP / THINK row per task processed: PASS; (1) prompt byte check vs E-0246: PASS (5/5)
- [x] smoke through the production scorer (bwor, optc x 5 problems x seeds 1-3 x every arm; per_unit.jsonl written; score.py: every
      win / kill row has a value, problems []) — results/smoke/smoke.md
- [x] full run launched: 33 lines queued in process/gpu-serverq/queue.txt at 2026-12-07 ~12:58 UTC (gpu-server + gs11 drivers; code/gshost_ok)
- [ ] done (needs: every lane's end line rc 0, then `bash code/finalize.sh` -> per_unit.jsonl / metrics.json / table_e0250.md /
      outputs.jsonl / verdict.json, then `bash process/gpu-serverq/clean_host.sh E-0250`)

## Run ids (full run; all `min8b`, one server per GPU)
- THINK (reasoning model), 18 lines: E-0250-full-think-mamo-s{1,2,3}-sh{0,1} (MAMO split 0/2, 1/2), E-0250-full-think-{optibench,bwor,logior,optc}-s{1,2,3}
- cheap (instruct: CHEAP | FB-1, SD-1, SD+C-1, SYM-C-1, RESAMPLE-1 | FRESH+FB, FRESH+SYM; then reasoning: THINK+FB), 15 lines:
  E-0250-full-cheap-{mamo,optibench,bwor,logior,optc}-s{1,2,3}
- At the end of this call the first 5 THINK lines had started on gpu-server (servers ready); 28 lines still queued; gs11 GPUs were busy with
  other experiments' lanes. Each launch writes its own launch / pid / watcher lines to jobs.jsonl; watchers append end lines.
- Smoke code hash (`find code -type f | sort | xargs sha256sum | sha256sum`): 65a70544e05251c9b930d6bdcff2f6a02991e2a15382f65c4f92a40a29968b81
  (no code change after it).

## Setup facts (probes; results/probe/ in the gpu-server container, summarized here)
- Weights (D-060, pool /SSD/huggingface on gpu-server via temporary containers sj_poolfill_e0250{,b,c} (removed), gs11 via docker exec sj_nlp):
  mistralai/Ministral-3-8B-Reasoning-2512 (HF shards + Mistral format), mistralai/Ministral-3-8B-Instruct-2512 (FP8; HF + Mistral format;
  NOT used, see below), mistralai/Ministral-3-8B-Instruct-2512-BF16 (Mistral format only: consolidated.safetensors, params.json,
  tekken.json, SYSTEM_PROMPT.txt, chat_template.jinja). Markers .e0250_done / .e0250_mistral_done.
- vLLM 0.22: HF format fails (image's transformers 4.57.6: KeyError 'ministral3'); `--config-format mistral` alone still fails while
  config.json is in the folder (the tokenizer loader parses it). Working recipe: a view folder /root/.cache/e0250_view/<name> (symlinks to
  the pool's consolidated.safetensors, params.json, tekken.json, SYSTEM_PROMPT.txt; no config.json) served with `--tokenizer-mode mistral
  --config-format mistral --load-format mistral --limit-mm-per-prompt {"image":0}` (+ `--reasoning-parser mistral` for the reasoning model).
  mistral_common 1.11.2 is already in the server env; nothing installed.
- FP8 instruct on RTX PRO 6000 Blackwell: engine init fails (flashinfer bmm_fp8 JIT: "No supported CUDA architectures found for major
  versions [12]") -> BF16 release used (Deviation 1).
- Mistral tokenizer mode adds no default system message; both models' HF chat templates add the model's default system message when the
  request has none. gen.py sends that text (SYSTEM_PROMPT.txt; instruct's {today} / {yesterday} fixed to 2026-12-07 / 2026-12-06) as the
  system message (Deviation 2). Input tokens therefore include it (CHEAP in_tokens ~800-1,400; THINK ~390-1,000).
- Reasoning rows record think_chars / think_sep (POC_KEEP_THINK=1): in the smoke, 15/35 THINK replies came with separated [THINK]
  reasoning, 20/35 answered without a [THINK] block; 8/35 hit the 16,000 cap (text empty -> no_code, as E-0239's rule). Mean THINK out
  tokens 10,092 (smoke) -> the full run will likely exceed the ~6 GPU-h estimate (THINK 3,480 calls + THINK+FB on every CHEAP failure).
- Every generated row stores sampled-token log-prob summaries (signal: lp_mean, lp_min, lp_p05, share_below_m1) and the reply text tail.

## Calls
- 2026-12-07 exec_1: copied E-0246 harness; wrote gen.py changes (own rows, THINK+FB kind tffb, system message, log-prob signals, reasoning
  length), lane.sh (instruct phase -> reasoning phase; THINK lanes), build250.py (common hull, 10 tests, AGREE replay, CHEAP->THINK+FB,
  secondary contrasts), sanity0/1, launch / finalize scripts; pool fill on gpu-server + gs11; probes; smoke (E-0250-smoke, rc 0); queued the full
  run (33 lines). Files changed outside experiments/E-0250: process/gpu-serverq/queue.txt (33 lines appended); server pools /SSD/huggingface/mistralai/
  on gpu-server and gs11 (three model folders added); gpu-server / gs11 container copies under /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0250 and
  /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0250 (removed by clean_host.sh).

## Breakdown and outputs
Pending the full run. Smoke only (5 problems per task, not informative): results/smoke/table_e0250.md. Example smoke CHEAP failures
(bwor): `TypeError: Solver.Maximize() takes 2 positional arguments but 3 were given`, `TypeError: in method 'Solver_IntVar', argument 3 of
type 'double'`, `ModuleNotFoundError: No module named 'pulp'` (solver API misuse, as for Qwen3).

## Deviations from the prereg
1. CHEAP model = mistralai/Ministral-3-8B-Instruct-2512-BF16 (registered: mistralai/Ministral-3-8B-Instruct-2512, the FP8 checkpoint of the
   same instruct model). The FP8 checkpoint does not start on the gpu-server Blackwell GPUs under vLLM 0.22 (flashinfer FP8 GEMM). Same model,
   unquantized; same dtype as the reasoning sibling. Does not change what the win / kill rows compare (CHEAP vs THINK siblings, same base).
2. Chat template: served with the Mistral tokenizer (mistral_common) instead of the HF jinja template; the model's default system message
   that the jinja template would add is sent explicitly (date fixed). The user prompts are byte-identical to E-0246 (sanity 1).
3. Server format: Mistral format (consolidated.safetensors) from a symlink view folder, because the image's transformers cannot read the HF
   config. Pool also holds unused files (FP8 instruct 20 GB, reasoning HF shards) on gpu-server and gs11 — PI decision whether to delete.

## Problems / what a fix round needs
- Next call: after all 33 lanes have rc 0 end lines in jobs.jsonl, run `bash experiments/E-0250/code/finalize.sh` (pulls rows from gpu-server and
  gs11, checks lanes, runs build250.py and score.py -> verdict.json, writes results/finalize.done), fill "Breakdown and outputs" from
  results/table_e0250.md and outputs.jsonl, then `bash process/gpu-serverq/clean_host.sh E-0250`.
- A failed lane can be re-queued with run id `<base>-r<k>` (gen.py resumes: done ids are skipped; finalize.sh accepts `-r<k>` as covering
  its base id).
- 2026-12-07 PI (user: gpu-server /SSD cleanup): deleted on gpu-server the unused FP8 instruct folder (mistralai/Ministral-3-8B-Instruct-2512) and the reasoning HF shards (model-0000*-of-00004 + index); lanes use only consolidated.safetensors / params.json / tekken.json / SYSTEM_PROMPT.txt. gs11 copies untouched.
- 2026-12-07 22:3x: abandoned by the user (D-075); queue lines removed, running lanes ended; no verdict.

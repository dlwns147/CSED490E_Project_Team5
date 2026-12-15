status: running

# Report E-0252

## Milestones
- [x] row-population check (review 1 issue 3) + sanity (0): `code/check_rows.py` -> results/rowcheck.txt / rowcheck.json.
  optmath, pearl: all 15 task x seed row sets complete (problem x seed coverage, program text field, stderr field, int in/out tokens,
  recorded execution status). sirl7: complete except optc-65 and optc-128 on every seed (E-0240's 400 context error, being re-run by
  E-0240 exec_5 with max-model-len 32,768). Sanity (0): per cell and seed, accuracy re-read from the stored stdout with the strict reader
  equals the stored `correct` (0 mismatches in 45 row sets).
- [x] code written: `code/gen252.py` (facts + 6 arms), `code/lane.sh`, `code/gpu-server_{launch,run,watch,pull}.sh` (E-0246 copies, E-0252
  staging), `code/gpu-server_sbx.sh` (E-0240 copy), `code/build252.py` (production scorer, selftest PASS), `code/check_rows.py`,
  `code/poolfill.{sh,py}`; copies: `code/spec.py` (E-0240, unchanged), `code/e0232/`, `code/e0231/`, `code/fb/feedback_v1.py`,
  `code/fb/feedback_v2.py` (E-0247), `code/fb/fresh.py` (E-0246).
- [x] weights (D-060): gpu-server pool via temporary container `sj_poolfill_e0252` (all three); gs11 pool via sj_nlp (PEARL, OptMATH; /SSD has
  36 GB free, SIRL does not fit: gs11 SIRL lanes read E-0240's staged copy read-only). SIRL complete on gpu-server.
- [x] sirl7: sanity (1) PASS (10/10 stored failures with a named symbol resolved) + smoke PASS through build252.py and score.py
  (results/smoke/smoke.md; both decision rows show values, no problems). Code hash after smoke 899fb0feed2f1db2... (lane files unchanged
  from the smoke launch 2f0ad6554a46; only login-side finalize.sh / queue_full.sh added).
- [x] optmath, pearl smokes PASS (gs11; results/smoke/smoke.md): combined 3-model smoke through build252 + score.py: problems [], both rows valued.
- [~] full run: sirl7 lanes E-0252-full-sirl7-s{1,2,3} DONE rc 0 (rows home). E-0240's two late SIRL optc rows (optc-65, optc-128, all
  seeds) are correct, so they add no trigger: SIRL's retry rows are complete. Queued 22:4x KST at the front of process/gpu-serverq/queue.txt:
  E-0252-full-optmath-s{1,2,3} (all 5 tasks) and E-0252-full-pearl-s{1,2,3}-{optc,rest} (6 lanes). After they end: `bash code/finalize.sh`
  then `python scripts/score.py experiments/E-0252 --out experiments/E-0252/verdict.json`.
- [ ] done

## Protocol as implemented
- Trigger: stored E-0240 CHEAP row with no answer (`ans` None: strict reader on the wrapped run). Population: sirl7 303+, optmath 675,
  pearl 341 triggered attempts (3 seeds, 5 tasks).
- Arms (one extra call; the model's own system prompt / chat frame and CHEAP decode; for PEARL one PEARL episode = its tool loop):
  FB-1, SD-1, SYM-C-1, RESAMPLE-1, FRESH+FB, FRESH+SYM. SD-1 is E-0239's SD-1 (kind `plain`), which carries the failed program, the status
  line and stderr, so it IS review 1's SD+CODE-1 (FB-1's frame, program, stderr, paired seed, no library facts); no separate arm.
- Paired seed: every arm of a trigger uses seed (100 + s) * 1000 + crc(id) (PEARL + 7,919 per turn, as E-0240).
- Facts: E-0247 feedback_v2 (`set_version("v2")`), introspected in the model's own sandbox interpreter (SIRL: coptpy env; OptMATH: env
  with gurobipy 14.0.0; PEARL: the Pyomo venv); module index per model.

## Calls
- 2026-12-07 exec_1: row check, code, weights pool fill, smoke. Files outside the experiment folder: gpu-server /SSD/huggingface/{chenyitian-shanshu/SIRL-COPT,
  Aurora-Gem/OptMATH-Qwen2.5-7B, Aurora-Gem/PEARL-Qwen3-4B-Instruct-2507} + /SSD/huggingface/.sj_pool_fill.log; gs11 /SSD/huggingface/Aurora-Gem/{PEARL-Qwen3-4B-Instruct-2507,
  OptMATH-Qwen2.5-7B}; process/gpu-serverq/queue.txt (lines added); nlp_data/rloop_raw/E-0252/ (rows).

## Breakdown and outputs
(pending)

## Deviations from the prereg
- Stderr for the feedback text: rows store the last 600 chars; the lane re-runs the stored CHEAP program once through E-0240's production
  path (spec.exec_wrapped) and uses its full stderr when the re-run status equals the stored one (else the stored tail; recorded per trigger
  as `err_src`). Wrapper marker removed; main.py line numbers shifted back to the program's own numbering. Visible failure = the stored row.
- Solver list line: E-0239's SOLVER_PKGS + `coptpy` (SIRL's own library would otherwise never appear in "Solver packages importable in this
  environment"). Listed only where importable. Same for every arm that carries the line.
- max-model-len 32,768 for SIRL and OptMATH (E-0240 used 12,288; E-0240 exec_5 raised SIRL to 32,768 after 400 errors). Serving length only;
  decode parameters equal CHEAP's.
- PEARL arms = one full PEARL episode (its own tool loop, <= 8 turns, 16,384 response tokens), as its CHEAP draw; all turns' tokens charged.

## Problems / what a fix round needs
- 12-07 ~21:47 KST /home1 hit its 500 GB user quota for a few minutes (not E-0252: its files are ~15 MB). Effects: the gpu-server drivers could
  not rewrite queue.txt, so 4 drivers popped the same line (E-0252-smoke-optmath) on gpu-server GPUs 7/3/6/0; I killed those 4 process trees
  (exact pids, logged in jobs.jsonl) and kept the gs11 launch; some watcher end lines were not appended (copied later from the container end
  files, marked `from`). Quota was back to 318 GB used at 22:4x. Site-wide: drivers have no guard against a failed queue rewrite.
- 00:2x PI (D-083): PEARL lanes stopped (s1-optc, s1-rest running; rows kept) and parked (process/gpu-serverq/parked_E-0252_pearl.txt); remaining OptMATH lanes run 3 arms.
- 00:5x PI: E-0252-full-pearl-s2-optc / s3-optc had been popped at 00:25 before the park; stopped (D-083).
- 2026-12-08 01:1x: abandoned by D-088 (specialists out of scope); lanes stopped, queued lines in process/gpu-serverq/parked_specialists_D088.txt; rows kept.

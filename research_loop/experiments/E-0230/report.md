status: running        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0230

## Milestones
- [x] code written: `code/prep.py` (id files), `code/gen.py` (copy of E-0228 gen.py: SELF pool draw, S prompt with BM25 donor from the
  new pool file, THINK-N case list), `code/lane.sh`, `code/wrap.sh`, `code/submit.sh`, `code/gpu-server_launch.sh`, `code/gpu-server_run.sh`,
  `code/launch_full.sh`, `code/stage_reuse.py`, `code/gate.py` (donor-in-prompt gate), `code/build.py` (production scorer),
  `code/finalize.sh`; `code/e0228/` = an unedited copy of experiments/E-0228/code/
- [x] step 1: id files written before any generation: results/pool_ids.json (40 ids: 20 OptiBench outside the third of 403 candidates and
  20 MAMO outside the audited 656 of 207, random.Random(0)), results/eval_ids.json (1,160 ids), results/thinkn_sample.json (the THINK-N
  agreement-sample rule and ids: per model x task x seed, random.Random("0|m|task|seed").sample(eval ids, round(0.25 n)))
- [x] sanity (0) PASS: the copied E-0228 build path gives pooled OURS-M 80.910% @ 7,731.7 tokens (registered 80.9% @ 7.73k, +-0.1 pt / 10
  tokens). Its per_unit.jsonl is byte-identical to E-0228's (results/sanity0/).
- [x] sanity (1) PASS: pool ids vs the 1,160 evaluated ids: 0 overlap (and 0 identical question texts)
- [x] sanity (3) PASS: mixed-sign fixture (656 x +4 pt, 504 x -7 pt) -> pooled -0.78 pt; a +4 pt cell gain is kept, not capped. build.py
  selftest 28 / 28 (results/smoke/selftest.txt)
- [x] SELF pools built (one cheap draw per model on the 40, seed 0, no labels read). Passing the label-free check: Qwen3-8B 19, gpt-oss-20b 31,
  Qwen3-32B-AWQ 26 of 40. Output tokens 23,856 / 20,339 / 15,358, so the pool charge is 20.6 / 17.5 / 13.2 tokens per evaluated problem.
- [x] donor-in-prompt gate PASS: 3,480 / 3,480 S prompts (15 cells) contain their recorded donor's code; 0 problems without a donor
  (results/donor_gate.json; distinct donors per cell 8-25)
- [x] smoke (sanity 2) PASS through the production scorer: gpt-oss-20b x {BWOR, optc} x first 5 problems x seeds 1-3 x CHEAP-S, THINK-S,
  CHEAP-N, THINK-N (E-0230-smoke-oss20, Slurm 1739614, rc 0, 0 retries). `score.py --results results/smoke`: every win / kill row has a value,
  problems [], verdict hold (10 < 3,480 units). Smoke code hash e1ffdfe0023f569d62bd32cc421c55cb0b455bbd576966417eb959b4ca92f37f
  (results/smoke/smoke.md)
- [x] full run launched 2026-12-06 ~17:50 KST: 63 shards (run ids below)
- [ ] done: after all jobs end: `bash experiments/E-0230/code/finalize.sh`, then
  `python3 scripts/score.py experiments/E-0230 --out experiments/E-0230/verdict.json`

## Full run (launched; status running)
Code hash at launch: 32d2bf33735ddf45ed0665ca6fcb5d6dabd97e86d9c7e859e68c8536f9db4b85. The launch hash differs from the smoke hash only in
gpu-server_launch.sh, gpu-server_run.sh and finalize.sh, which are launch and pull plumbing. gen.py (sha256 c30f36060f2110e0...), lane.sh (a9c4bb60...),
build.py (529612b0...), wrap.sh and e0228/ are byte-identical to the smoked files. No re-smoke was run.

Shards: one model x task x seed x arm block. S = CHEAP-S + THINK-S of one seed; Qwen3-32B MAMO THINK-S is split in two halves per seed
(CHEAP-S runs in half 0). N = CHEAP-N seeds 1-3 (stored rows reused where they match), then THINK-N seeds 1-3 (fallback cases plus the fixed
25% agreement sample).
- gpu-server (GPU < 1 GB used checked right before each start): E-0230-S-q32b-mamo-s1-h0-gpu-server (GPU 0, pid gpu-server:3475627),
  E-0230-S-q32b-mamo-s3-h0-gpu-server (GPU 7, pid gpu-server:3476000). Both vLLM servers came up and are generating. Their rows and logs stay on gpu-server until
  finalize.sh copies them back. They cannot append jobs.jsonl end lines: the PI reconciles them from the log stamps.
- Slurm (-p RTX6000ADA,L40S,A6000,RTXPro6000, one job per shard; job ids in jobs.jsonl). At launch, 4 were running and 57 pending:
  E-0230-S-q32b-mamo-{s1-h1, s2-h0, s2-h1, s3-h1}; E-0230-S-{q32b,q8b,oss20}-{optibench,bwor,logior,optc}-s{1,2,3};
  E-0230-S-{q8b,oss20}-mamo-s{1,2,3}; E-0230-N-{q32b,q8b,oss20}-{optibench,mamo,bwor,logior,optc} (1739848-1739909, minus the two moved below).
- Moved before start: Slurm 1739847 (E-0230-S-q32b-mamo-s1-h0) and 1739851 (E-0230-S-q32b-mamo-s3-h0) were cancelled while pending and run on
  gpu-server as the -gpu-server run ids above. jobs.jsonl has a "cancelled_before_start" line for each. The first gpu-server attempt failed before any job
  started: the host folder on gpu-server is root-owned, so the launcher now copies through docker exec.
- Raw rows: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0230/raw (smoke: .../smoke_raw).

## Reused stored rows (CHEAP-N; results/reuse.json, code/stage_reuse.py)
These were copied into the raw dir under gen.py's file names. Their settings match gen.py `free`: P_FREE (P_MIP on MAMO), no example, 8,192
tokens, temperature 0.7, the same seed formula and sandbox limits, Qwen3 without thinking and gpt-oss at low effort (the stored mean tokens match
its low-effort formx rows: 495 / 775 / 510 vs 482 / 827 / 535).
- results/x3 `free`: q8b and oss20 x optibench / bwor / logior x s1-3; q32b x optibench x s1-3
- results/x3 `mip`: q8b, oss20 and q32b x MAMO s1
- E-0228 raw `free`: q8b and oss20 x optc s1-2

Each reused file covers every evaluated id. All other CHEAP-N rows are generated: q32b x mamo s2-3 / bwor / logior / optc; q8b and oss20 x
mamo s2-3 and optc s3.

## Calls
- 2026-12-06 exec_1: copied E-0228 code to code/e0228 and wrote code/; wrote the id files; ran sanity (0), (1) and (3); built the 3 SELF
  pools; ran the donor gate and the smoke (all pass); launched the 63 full-run shards. Files changed: experiments/E-0230/{report.md,
  jobs.jsonl, code/*, results/{pool_ids.json, eval_ids.json, thinkn_sample.json, reuse.json, donor_gate.json, donor_gate.txt,
  launch_full.log, sanity0/*, smoke/*, logs/*, sbatch/*}}. Outside the project root: ~/SJ/POSTECH/nlp_data/rloop_raw/E-0230/
  (raw rows, pools, smoke rows, staged reuse copies); on gpu-server (container sj_nlp): /NAS/SJ/POSTECH/nlp/host/rloop/experiments/E-0230/{code,
  results/*.json, results/logs} and /NAS/SJ/POSTECH/nlp_data/rloop_raw/E-0230/raw. Nothing changed in poc/, E-0228, the kit, prereg.md or prereg.lock.

## Deviations from the prereg
- The S example caption reads "A program for a similar problem (it runs and prints a value):". E-0228's caption, "(two independent runs of it
  agree and its model is feasible)", would be false for a single-draw self pool. The M arms keep E-0228's caption (stored rows), so S and M
  differ in the pool AND in this caption line.
- THINK-N, a seed with 0 sampled agreement cases: the agreement share is filled with the cell's pooled sample mean over the 3 seeds (build.py).
  The prereg does not cover this case. This did happen in the smoke (BWOR, 5 problems).
- Code changed after the smoke: only the launch and pull plumbing (see Full run). No re-smoke was run.
- Shard overhead: each Slurm job spends ~7 min in job.sh's cleanup after the lane ends (chown / staging; pool-q8b: lane end 08:36, EXIT
  08:43). 63 shards therefore add several GPU-h to the 45 GPU-h budget. The shards follow the registered granularity.

## Problems / what a fix round needs
- None yet. The next call: check that every job ended rc 0 (jobs.jsonl end lines; gpu-server logs via finalize.sh), then run finalize.sh. It refuses
  if a cell, a row, a THINK-N fallback row or a donor is missing. Then run score.py.

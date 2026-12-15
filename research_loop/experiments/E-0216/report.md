status: running

# E-0216 executor report

## Plan
Arms (gpt-oss-20b, reasoning medium, T=1.0, top_p 1.0, one attempt, no checker, all tokens charged): `ours` = BUILD (cap 16,384);
comparators PROG1 / DIRECT1 / JOINT / JOINTFN, each at caps 16,384 and 4,096 (8 comparator points + the zero point form the hull).
Restricted interpreter (10 s CPU, 2 GB above the preloaded libraries, 40 s wall, no file / OS / network modules, no open()).
Offline audited MathConstruct checker (benchmark parser + check, forked; E-0147 queue-race fix).

Sequence: sanity -> smoke (1 dev family, all arms) -> one full job `full` = dev pilot (8 dev families, all arms) -> decision
simulation + feasibility gate (results/decision_sim.json) -> only if feasible, the evaluation (all 61 qualifying eval/fresh
families) on the same server. `code/finalize.sh` turns the evaluation into results/metrics.json, per_unit.jsonl, summary.json
(or records the failed gate).

## Status of milestones
- [x] code written: code/e0216_{common,qualify,runner,interp,gen,grade,stats,analyze,decision_sim,sanity}.py, e0216_lane.sh, e0216_wrap.sh, finalize.sh
- [x] qualification frozen + hashed before generation (results/qualify.json, qualify.sha256): 61 eval/fresh families, 34 dev families, 19 excluded (reason per family in the file)
- [x] sanity test PASS on 9 dev families (results/sanity.json): planted correct f accepted on all 4 values; planted boundary bug fails exactly v2; infinite loop at v3 = timeout miss at v3 only; unbuildable program misses all 4; JOINT / DIRECT reference texts accepted
- [x] smoke attempt 1: job 20261205-171422_4ddfdd_smoke (moved by the old starter from slurm:1732505 to gpu-server GPU 7) generated all 21 calls
  (finish: 10 length, 11 stop; 149 s) but grading failed, rc 5: `ModuleNotFoundError: No module named 'math_construct'`. Cause: on gpu-server the
  container's /NAS/SJ/POSTECH/nlp_data is a separate tmpfs without construct/mathconstruct/src (verified by ls on gpu-server); under Slurm job.sh
  it is the real /home1 nlp_data. Its raw generations stay on gpu-server tmpfs (not used).
- [x] fix (code/e0216_lane.sh only; arms / settings unchanged): preflight that imports the MathConstruct checker before the vLLM server starts
  (exit 4 instead of burning GPU time); gzip / du use the Slurm node-local stage path (job.sh stages Python-written files under $POC_LOCAL/stage).
- [x] smoke attempt 2: run_id E-0216-smoke2, slurm:1732903 on n95 (RTXPro6000), log results/logs/E-0216-smoke2.log: START 1796464448,
  EXIT 0 1796464718 (270 s, 0.075 GPU-h). Preflight imported 121 MathConstruct classes; 21 calls (finish 8 stop, 13 length); graded 36 rows,
  7 valid; raw gzipped (148K) at nlp_data/rloop_raw/E-0216/smoke/. Scored by code/smoke_score.sh -> results/smoke/{analyze.txt, score.txt,
  summary.json, per_unit.jsonl, metrics.json}. `python scripts/score.py experiments/E-0216`: both rows have a value (gain_vs_hull = -0.981,
  win not met, kill met, n = 1), verdict hold (units_short 1 < 30), lock_ok true. Smoke per_unit.jsonl carries split "eval" only so the scorer
  shows the rows; finalize.sh overwrites it with the evaluation.
  Smoke family dutch-2018-1 (dev), validity / tokens per request: ours 0.00 / 1886; PROG1_16k 0.75 / 7499; PROG1_4k 0.00 / 3476;
  DIRECT1_16k 0.00 / 15912; DIRECT1_4k 0.00 / 4096; JOINT_16k 0.00 / 4096; JOINT_4k 0.00 / 1024; JOINTFN_16k 1.00 / 1413; JOINTFN_4k 0.00 / 1024.
  Finish / failures: ours stop, its f returns [] for n not divisible by 6 (all 4 values: "Raw solution was ()"); PROG1_4k 3/4 length, no program;
  DIRECT1_16k 3/4 length (no boxed answer), 1 wrong; DIRECT1_4k 4/4 length; JOINT_16k and JOINT_4k length (no Answer-k segments);
  JOINTFN_4k length (no program). Retries 0 in every arm. JOINTFN_16k (same interpreter + serializer as ours) valid 4/4.
- [ ] full run: run_id E-0216-full, slurm:1733022 (RTXPro6000, code/full.sbatch = job.sh e0216_lane.sh pilot_eval), submitted
  2026-12-05T18:59:32 (local), PENDING (Priority) at submission; log results/logs/E-0216-full.log. Dev pilot (8 dev families) -> results/decision_sim.json
  gate -> evaluation (61 eval/fresh families, raw nlp_data/rloop_raw/E-0216/full_s0) in the same job. code_rev d3a0dd2cfd5f (sha256 of
  code/*.py,*.sh; smoke ran at 05ed31ce5da4, difference = the new code/smoke_score.sh only, lane unchanged).
  After the job: `bash experiments/E-0216/code/finalize.sh` then `python scripts/score.py experiments/E-0216 --out experiments/E-0216/verdict.json`.

## Deviations (so far)
1. Units: 61 qualifying eval/fresh families (target 40 x 4; >= 30 needed). All qualifying families are run.
2. Qualification adds two executable requirements the prereg implies but does not spell out: the statement must be writable with the
   parameter as a variable (template placeholders = parameters or a registered closed-form expression, verified to reproduce all 4
   benchmark statements exactly; 6 eval families with grids / tables / LCM lists in the statement excluded), and the benchmark's own
   reference construction must pass the checker on all 4 values through our serializer (1 eval family excluded: checker timeout).
   Does not change what the win / kill rows compare.
3. Sharding: the evaluation runs as one job after the pilot instead of 4 shards, because the prereg's feasibility gate must be applied
   before evaluation and a job cannot wait for another; placement only, units / arms / caps unchanged. Does not change the comparison.
4. Tokens charged per request = completion tokens (reasoning + answer) of the call, divided by 4 for the family-level calls (BUILD,
   JOINT, JOINTFN). Prompt tokens are reported separately and a secondary gain with prompt + completion tokens is in summary.json.

## Changed files outside the experiment
None (fix in experiments/E-0216/code/e0216_lane.sh; new code/smoke.sbatch, full.sbatch, smoke_score.sh; finalize.sh unchanged).

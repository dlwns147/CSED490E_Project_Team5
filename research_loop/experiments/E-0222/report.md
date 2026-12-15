status: running               # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0222
<!-- Created at the start of the executor call and updated at every milestone; the PI reads only this page. -->

## Milestones
- [x] code written (files): code/DumpIndex.lean + build_index.sh (Mathlib theorem index by Lean), card.py (name card), run.py (gen / Lean check), score.py (policies, hull, gain_vs_hull, bootstrap with hull refit; `selftest` passes: planted first-attempt success costs the first attempt in all 39 policies), sanity.py, mkjob.py / mkcpu.py / wrap.sh / setid.py (Slurm + jobs.jsonl bookkeeping); call 2 added code/smoke_score.sh and code/projection.py. No files changed outside experiments/E-0222/.
- [x] sanity test (result, results/sanity.json; E-0222-smoke-check rc 0): (0) PASS: 5 planted statements, 79 card names, 0 absent from the index, 0 Lean check errors; (1) PASS: planted invented name rejected ("unknown constant"), planted sorry rejected, planted correct proof accepted; (2) = the smoke below, all 5 generation arms ran on 4 valid statements with token ledgers, 0 missing attempts; (3) PASS with a substitution: no stored valid-split X4 rows exist, so 10 stored test-split rows were re-graded (grading only, no generation), 10/10 agree.
- [x] smoke through the production scorer: PASS. E-0222-smoke-oss20 (n65, rc 0, 0.39 GPU-h), E-0222-smoke-goedel (n86, rc 0, 0.41 GPU-h), E-0222-smoke-check (CPU, rc 0; Lean check of 128 attempts in 87 s). results/per_unit.jsonl (4 units, split "smoke") and results/metrics.json written. `python scripts/score.py experiments/E-0222` runs (lock_ok true) but counts only split "eval" lines, so it shows "no data"; code/smoke_score.sh runs scripts/score.py on a scratch copy with the smoke rows relabelled eval -> results/smoke_score.json: win row value -0.5 (not met), kill row value -0.5 (met), n=4, ci95 [-1.0, 0.0], lock_ok true. Every row has a value.
  - Smoke numbers (4 valid statements; not a result): proved share CHEAP-1..8 0.25, CHEAP+FACT-1..8 0.25, THINK-1..4 0.25, THINK+FACT-1..4 0.25, CASCADE 0.25, OURS 0.25 at 55,083 mean tokens; GOEDEL-1 0.75 at 10,109 tokens (hull = CHEAP-1, GOEDEL-1). OURS / THINK+FACT-4 token ratio 0.62.
  - Per arm (attempts, Lean ok, invented-name share, mean out tokens, finish=length): cheap 32, 8, 0.28, 1,669, 1/32; cheapfact 32, 8, 0.22, 1,684, 0/32; think 16, 4, 0.00, 21,276, 12/16; thinkfact 16, 4, 0.00, 21,306, 12/16; goedel 32, 24, 0.00, 7,039, 5/32. No-proof-block counts: 7, 9, 12, 12, 5. Retries 0, Lean timeouts 0. Card input: 1,411.5 vs 210 prompt tokens.
  - E-0222-index2 (slurm:1733844, CPU): Lean dump of the Mathlib theorem index -> $POC_DATA/rloop_raw/E-0222/mathlib_index.jsonl.gz (running at hand-off; E-0222-index failed rc 127 on a quoting bug, relaunched as index2)
  - E-0222-smoke-oss20 (slurm:1733854, GPU, pending Priority): cheap / think / cards valid k=16 / cheapfact / thinkfact on 4 valid statements (amc12a_2019_p21, amc12a_2015_p10, amc12a_2008_p8, mathd_algebra_182)
  - E-0222-smoke-goedel (slurm:1733855, GPU, pending Priority): goedel x8 on the same 4
  - E-0222-smoke-check (slurm:1733888, CPU, after both): sanity.py; run.py check valid; score.py valid --tag smoke -> results/per_unit.jsonl, results/metrics.json
  - Next call: read results/sanity.json, results/metrics.json, the smoke logs (throughput, tokens per arm), run `python scripts/score.py experiments/E-0222`, then project GPU-hours against the 6 GPU-h budget before the k pilot.
- [x] GPU-hour projection (code/projection.py -> results/projection.json): exceeds the budget; nothing further launched (see Problems).
- [x] Call 3 (after the prereg Amendment, re-locked; lock verified: sha256 of prereg.md = prereg.lock): re-projection with the amended settings (code/projection2.py -> results/projection.json; the call-2 projection kept under key "call2"): **still above 15 GPU-h in every scenario (best 15.7 incl. 0.8 spent, all jobs on RTXPro6000; 21.8 with oss20 on 48 GB cards and Goedel on RTXPro6000; 36.1 all on RTX6000ADA/L40S). Status blocked; no job launched in call 3; no code beyond projection2.py written.** See "Call 3 projection" below.
- [x] Call 4 (prereg Amendment 2, lock verified sha256 f88e8de8...): code for the amended run written (all inside experiments/E-0222/; nothing outside changed):
  code/gen2.py (generation with in-job Lean checking: each arm's attempts in order, stop at the first Lean acceptance, 64 concurrent
  chains, batching Lean checker = run_lean.check_batch up to 16 attempts per file, LEAN_PROCS 6; same prompts / settings / per-attempt
  seeds as run.py; resumes; --samples cap for the k pilot), score.py (+ `--src gen2:<sub>[:K]`, `--namesfile`, card arms filtered to
  the frozen k, missing_attempts counts only attempts a policy can need), subset.py -> results/valid60.json (60 valid statements with
  the smallest sha256("E222"+name)), freeze_k.py (k pilot -> results/k_pilot.json, k_frozen.json), precision.py (-> results/precision.json;
  expected test half-width = valid ci95 half-width x sqrt(60/244); hold_bound if > 0.03), gate.py (test jobs exit 3 before starting a
  server if hold_bound / missing valid attempts), card.py (`build <split> frozen`), mkjob2.py (GPU / CPU / host jobs, 8 CPUs per GPU job,
  afterok/afterany dependencies, gate), finalize.sh (+ jobs/E-0222-finalize-inner.sh), launch_full.sh (the whole registered pipeline).
  Offline stub test (fake model + fake Lean, scratch dir): chains stop at the first acceptance, resume continues after the last sample,
  --samples 2 cap honoured, 49 calls / 49 distinct seeds, score.py reads the rows (missing_attempts 0); `score.py selftest` passes.
  Smoke-1 outputs kept as results/per_unit_smoke1.jsonl, metrics_smoke1.json (results/per_unit.jsonl / metrics.json are rewritten by smoke 2).
- [x] smoke 2 (rule 7, new code path): PASS. 2 valid statements outside valid-60 (mathd_algebra_182, amc12a_2015_p10), all 5 arms, k 16.
  E-0222-smoke2-oss20 (slurm:1734133, A6000 n46, rc 0, 1,480 s = 0.41 GPU-h): 28 attempts, 4 accepted, 267,179 out tokens, 0 retries,
  0 errors, 21 Lean files in-job; every chain stopped at its first acceptance (mathd_algebra_182 sample 1 in all 4 arms); amc12a_2015_p10
  unsolved in every arm: cheap / cheapfact 8 attempts each (no proof block 4 / 4, sorry 1 / 1, tactic errors), think / thinkfact 4 x 28,000
  (finish=length, no proof). E-0222-smoke2-goedel (slurm:1734134, A6000 n60, rc 0, 264 s = 0.07 GPU-h): both statements proved at
  sample 1 (942 and 2,876 out tokens). Throughput note: 205 out tok/s for oss20 here is with only 8 concurrent chains (2 statements).
  E-0222-smoke2-score (slurm:1734135, CPU, rc 0): results/per_unit.jsonl (168 lines, split "smoke"), metrics.json: n 2, gain_vs_hull
  -0.5, ci95 [-1.0, 0.0], OURS 0.5 proved at 34,569 tokens, hull = GOEDEL-8 (Goedel-1 point), THINK+FACT-4 0.5 at 58,990 tokens
  (ratio 0.586), missing_attempts 0. `bash code/smoke_score.sh` -> results/smoke_score.json: scripts/score.py win row value -0.5
  (not met), kill row value -0.5 (met), ci95 [-1.0, 0.0], n 2, lock_ok true. `python scripts/score.py experiments/E-0222` runs (no
  "eval" rows yet: no data). Not a result (2 units).
- [x] full run launched (code/launch_full.sh, PART=RTXPro6000; run ids in jobs.jsonl; all pending on Priority / Dependency at hand-off 2026-12-05 ~23:00 KST):
  - E-0222-pilot-oss20 (slurm:1734301, GPU): cards valid k8, k32 -> k pilot CHEAP+FACT samples 1-2 on valid-60 at k 8/16/32 -> code/freeze_k.py
    (results/k_pilot.json, k_frozen.json) -> valid-60 cheap, think, cheapfact, thinkfact at the frozen k (pilot samples reused)
  - E-0222-valid-goedel (slurm:1734302, GPU): valid-60 goedel
  - E-0222-prec (slurm:1734303, CPU, afterany pilot + valid-goedel): cards test at the frozen k; code/precision.py -> results/precision.json
  - E-0222-test-oss20-0 / -1 (slurm:1734304 / 1734305, GPU, afterok prec, gate.py first): test shards 0, 1 of 2; cheap, think, cheapfact, thinkfact
  - E-0222-test-goedel-0 / -1 / -2 (slurm:1734306 / 1734307 / 1734308, GPU, afterok prec, gate.py first): test shards of 3
  - E-0222-finalize (slurm:1734309, CPU host side, afterany all test jobs): code/finalize.sh -> score.py test --src gen2:test --tag eval
    -> results/per_unit.jsonl, metrics.json -> `python scripts/score.py experiments/E-0222 --out experiments/E-0222/verdict.json`
    (if results/precision.json is HOLD-bound: writes results/hold_bound.txt, no test scoring; the test jobs exit 3 before starting a server)
  - GPU-h spent before this launch: 0.8 (smoke 1) + 0.48 (smoke 2) = 1.28. Projection for the launched work (call 3, scenario D, all
    RTXPro6000): ~14.9 GPU-h. If RTXPro6000 pends long, the PI may scontrol-update the pending GPU jobs' partition to
    RTX6000ADA,L40S,A6000 (brief); the Goedel jobs are the throughput-sensitive ones (KV-limited on 48 GB cards).
  - If the PI's check finds finalize failed on the host `python` (scripts/score.py needs yaml), rerun `bash code/finalize.sh` on the login node.
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Deviations from the prereg
<!-- each: what, registered, ran, does it change what the win / kill rows compare -->

## Notes (facts)
- Goedel-Prover-V2-8B was absent from /SSD/huggingface; downloaded from the public HF repo Goedel-LM/Goedel-Prover-V2-8B to ~/SSD/huggingface/Goedel-LM/Goedel-Prover-V2-8B (16 GB, run E-0222-dlgoedel, rc 0).
- Settings not fixed by the prereg (chosen before any run): low effort = reasoning_effort low, max_tokens 8192; high effort = reasoning_effort high, max_tokens 28000 (server context 32768); temperature 0.7; Goedel: run_lean.CARD_PROMPT + thinking, max_tokens 32000, context 40960 (its earlier X4 settings); 16 concurrent requests per job.
- Cascades reuse the arms' own attempts (paired): CASCADE = cheap 1-4 then think 1-2; CASCADE+FACT = cheapfact 1-4 then thinkfact 1-2.

## Plan after the smoke (as coded; not yet launched)
1. k pilot (valid only): cheapfact samples 1-2 with k in {8, 16, 32} (`run.py gen valid cheapfact s n --k K` -> files valid_cheapfact_k<K>_*), Lean check, freeze the k with the highest proved share (tie -> smaller k).
2. Valid run, all arms (k frozen) -> `score.py valid --tag dev` -> results/precision.json (gain and refit ci95 half-width on valid); if the half-width > 0.03, report HOLD-bound before test.
3. Test run, all arms, sharded GPU jobs + dependent CPU check job; code/finalize.sh = `run.py check test` + `score.py test --tag eval`.

## Call 3 projection (amended settings; results/projection.json)
Inputs (facts): generated tokens per statement with stop-at-first-acceptance = the smoke's policy costs (CHEAP-8, CHEAP+FACT-8, THINK-4, THINK+FACT-4, GOEDEL-8 already stop at the first acceptance) minus prompt tokens: cheap 13.2k, cheapfact 13.0k, think 84.3k, thinkfact 84.2k, goedel 46.7k. In the smoke 3 of 4 statements were unsolved by every gpt-oss arm and every high-effort attempt on them hit the 28,000 cap (4 x 28k = 112k per arm per unsolved statement); Goedel's unsolved statement used 5 x 32,000 (cap) + 19k = 179k.
Units: test 244 + valid 60 + k pilot (cheapfact samples 1-2, k in {8,16,32}, 60 statements: 0.53M tokens). Totals: gpt-oss-20b 59.7M generated tokens, Goedel 14.2M.
Throughput: measured only at 16 concurrent requests (oss20 641 tok/s on RTX6000ADA; Goedel 171 tok/s on L40S). 64-concurrency throughput is not measured; scenarios B-E use a memory-bandwidth model (weights + live KV read per decode step, concurrency capped by the KV that fits, mean live context 14k) calibrated on the two smoke measurements (efficiency 0.82 oss20, 0.64 Goedel). Model tok/s at 64 concurrent: RTXPro6000 oss20 2,697 / Goedel 453; RTX6000ADA/L40S 1,355 / 171 (Goedel-8B's KV at 147 KB/token caps it at ~11 live 14k-token sequences on 48 GB, so more requests add nothing); A6000 1,156 / 146.

| scenario | oss20 GPU-h | Goedel GPU-h | total incl. 0.8 spent | test only |
|---|---|---|---|---|
| A measured x1 (no concurrency gain) | 25.9 | 23.1 | 49.7 | 39.3 |
| B all RTX6000ADA/L40S (model) | 12.3 | 23.1 | 36.1 | 28.3 |
| C all A6000 (model) | 14.4 | 27.0 | 42.2 | 33.2 |
| D all RTXPro6000 (model) | 6.2 | 8.7 | 15.7 | 11.9 |
| E oss20 on 48 GB cards, Goedel on RTXPro6000 (model) | 12.3 | 8.7 | 21.8 | 16.8 |

Caveats (facts): solve rates and caps come from 4 smoke statements (gpt-oss arms 1/4, Goedel 3/4); higher solve rates on the 304 statements would lower every row. Throughput rows B-E are a model, not measurements.

## Smallest changes that would unblock (PI)
1. Budget ~17-22 GPU-h with every Goedel job pinned to RTXPro6000 (scenario D 15.7 if oss20 also runs there; E 21.8 if oss20 lands on 48 GB cards). No change to arms, scorer or rule.
2. Or keep 15 GPU-h and pin all jobs to `-p RTXPro6000` (scenario D, 15.7: over by 0.7 GPU-h under the model) plus a measured gate: run the valid 60 first (incl. k pilot; ~3.0 GPU-h in D), re-project test from its measured tok/s and tokens per statement, and launch test only if spent + projected test <= 15 (else report blocked again). Costs nothing extra if it passes; the valid run is registered work.
3. Or a 0.3 GPU-h throughput probe (each model at 64 concurrent on RTXPro6000 and on an L40S, ~10 min each) to replace the modeled rows before deciding.
4. Not an executor choice (changes a registered arm / comparator): lowering Goedel's max_tokens 32,000 or high-effort max_tokens 28,000, fewer Goedel samples, or dropping Goedel from the valid precision run (Goedel-1 was the hull point in the smoke, so precision without it would not estimate the registered gain).
Code needed in any case (not yet written): in-job Lean checking so generation stops at the first acceptance (a batching Lean checker inside the GPU job, 64-request semaphore, per-job checked files merged by finalize.sh), the hashed valid-60 subset (seed "E222"), score.py over the subset / per-shard checked files, and a re-smoke of that code path on 2 valid statements (rule 7) before the k pilot.

## Problems / what a fix round needs (call 2; superseded by the call-3 sections above)
**Infeasible as registered: the registered arms on valid + test need ~85 GPU-hours at the smoke's measured throughput; the budget is 6 GPU-hours (0.8 already spent on the smoke).**

Projection (results/projection.json; 244 statements per split; measured out tokens per attempt and tok/s from the smoke gen lines at 16 concurrent requests; attempts per statement as registered: CHEAP 8, CHEAP+FACT 8, THINK 4, THINK+FACT 4, GOEDEL 8):

| arm | tok / attempt | tok/s | tokens per split | GPU-h per split | GPU-h if generation stopped at first Lean acceptance (not coded) |
|---|---|---|---|---|---|
| cheap | 1,669 | 644 | 3.3M | 1.41 | 0.63 |
| cheapfact | 1,684 | 913 | 3.3M | 1.00 | 0.45 |
| think | 21,276 | 641 | 20.8M | 9.00 | 6.15 |
| thinkfact | 21,306 | 637 | 20.8M | 9.07 | 6.20 |
| goedel | 7,039 | 171 | 13.7M | 22.30 | 3.72 |
| total | | | 61.9M | 42.8 | 17.1 |

Valid + test: 85.5 GPU-h as coded (84.5 with CHEAP+FACT cut to 4). The two high-effort arms alone are 41.6M tokens per split: even at 2,000 tok/s (not measured) that is 5.8 GPU-h per split. The k pilot is extra.
Also: high-effort attempts hit max_tokens 28,000 in 12/16 (think) and 12/16 (thinkfact) smoke attempts (finish=length, no proof block).

Smallest changes that would make it runnable (PI / prereg amendment; the executor did not edit the prereg):
1. Budget: raise to ~45 GPU-h for the test split alone (skip the full valid run; valid used only for the k pilot and a precision estimate from a subset), or ~90 GPU-h for valid + test as registered. Changes nothing the win / kill rows compare.
2. Or keep ~6-17 GPU-h by (a) generating each arm sequentially per statement and stopping at the first Lean acceptance (the policies already charge only through the first acceptance, so the scored values are unchanged; projection 17.1 GPU-h per split) and (b) running test only. Still above 6.
3. Any cut of THINK / THINK+FACT below k=4 or of the unit count changes the registered comparators (THINK+FACT-4 is the non-inferiority and token reference) and needs a new prereg.

## Next call (if unblocked)
k pilot on valid (cheapfact samples 1-2, k in {8,16,32}) -> valid run -> results/precision.json -> test as sharded detached jobs + dependent CPU check job + code/finalize.sh, as in the plan above.

## Deviations from the prereg (call 4)
- None in arms, settings, scorer or rule. Implementation of Amendment (1): each arm's attempts are generated in sample order and stop at that arm's first Lean acceptance (a policy never uses an attempt after its arm's first acceptance, so scored values are unchanged). Amendment (3): valid-60 = the 60 valid statements with the smallest sha256("E222" + name) (results/valid60.json). Precision gate: expected test half-width = valid-60 refit ci95 half-width x sqrt(60/244).
- Smoke 2 ran on A6000 (the jobs listed RTXPro6000,RTX6000ADA,L40S,A6000; Slurm placed them on A6000). Decision runs are all pinned to RTXPro6000.

status: done        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0229

## Milestones
- [x] code written: code/fl.py (E-0171 evaluator, import path only changed), code/semgate.py (the gate), code/smoke_eval.py, code/stage0.py; teammate code copied unchanged to code/teammate_d5cb40a/ (scripts, configs, prompts, statements, proofs, lean; SOURCE.txt)
- [x] sanity test (0)-(2): PASS (results/smoke/eval_sanity.json)
- [x] stage 0 (CPU): 0 false rejections; R(seeds 0-2) = 4 (results/stage0.json)
- [x] model: the teammate's exact model (Ollama 0.40.19 release asset, sha256 8eb99f9d... = their configs/ollama-release.json;
  qwen3:4b-q4_K_M digest 2bfd38a7... = their model-lock), installed under nlp_data/rloop_raw/E-0229/ollama; Slurm GPU. No model deviation.
- [x] smoke through the production scorer (results/smoke/smoke.md; code hash b5bfa657...; score.py: all 3 rows show values, problems [])
- [x] full run launched: E-0229-full-draws (Slurm 1736769, 95 new calls: missing FRESH draws r1-r3 for all cohorts + REPAIR seeds 3-5); E-0229-pref (Slurm 1736772)
- [x] done: finalize.sh ran (results/finalize.done); `python3 scripts/score.py experiments/E-0229 --out experiments/E-0229/verdict.json` -> **kill** (problems [], lock_ok true)

## Domain (frozen before stage 0)
Universes |L| = a, |R| = b, 1 <= a, b <= 3 (K = 3). Per universe: exhaustive over all assignments of the used symbols when
the count <= CAP = 2^25, else that universe is skipped; plus a deterministic constructive sample of 200,000 assignments on
3 x 3 (fl.sample, seed = sha256 of the statement; sound for refutation). K and CAP frozen on the dev tasks: both
weak_duality and matching_projections references are fully enumerated on every universe up to 3 x 3 under CAP. Only
REFUTED rejects; UNTESTABLE counts as PASS; VACUOUS = evaluator error (never seen).

## Sanity (0)-(2) (results/smoke/eval_sanity.json)
- (0) no human reference refuted: weak_duality, matching_projections, submatching_projections, submatching_cover_bound,
  expanded_left_cover_bound all PASSED; dev references fully enumerated to 3 x 3 (expected PASSED, tolerance 0 refutations).
- (1) 5 planted role-swapped / subset-swapped statements: 5/5 REFUTED with printed instances (expected 5/5).
- (2) the all-empty assignment satisfies the premises of all 5 planted and all 5 reference statements (expected 10/10).

## Stage 0 (results/stage0.json, stage0_rows.jsonl)
99 statement.json files in the four experiments; 55 structurally valid (32 distinct byte strings). Gate x teammate audit
(unchanged audit_statement; agrees with the recorded verdict on all 55):

| | faithful | unfaithful |
|---|---|---|
| REFUTED | 0 | 36 files (21 distinct) |
| PASSED (unrefuted to size 3) | 10 (5) | 9 (6) |
| untestable / vacuous | 0 | 0 |

- False rejections: 0 -> gate (a) passes.
- Archive recall (descriptive): 21 / 27 distinct unfaithful valid candidates refuted.
- R on stored FRESH stops (seeds 0-2, 18 cohorts): 4 (sp-think-s0 stop at round 2; ec-think-s0/s1/s2 initial stops),
  each refuted with retries left. With seeds 3-5 completed: R = 10 (see Result).
- Gate CPU: 3.8 s total for 99 files.

## Result (verdict.json: kill)
| row | value | 95% CI (score.py bootstrap) | status |
|---|---|---|---|
| win: gain > 3.99 | 0 | [0, 0] | not met |
| win: gain_vs_hull > 0.0001 | -0.25 | [-0.39, -0.11] | not met |
| kill: gain < 0.5 | 0 | [0, 0] | met |

Gate R (stage 0 (b)) on all 36 FRESH trajectories: R = 10 (refuted FRESH stops with a retry left; 4 from seeds 0-2, 6 from seeds 3-5), so the paired test decided (R >= 4).

### Arms on the 36 cohorts (count correct AND tokens, D-027; tokens = input + output of every call, shared initial once per arm)
| arm | accepted / 36 | total tokens | tokens / item | tokens / correct | calls | model GPU s | CPU s (gate + audit/search + Lean) | active-param x tokens (4B x tok) |
|---|---|---|---|---|---|---|---|---|
| ONE | 6 | 105,264 | 2,924 | 17,544 | 36 | 593 | 277 | 4.2e14 |
| REPAIR | 7 | 207,813 | 5,773 | 29,688 | 70 | 1,092 | 141 | 8.3e14 |
| FRESH | 9 | 186,975 | 5,194 | 20,775 | 78 | 993 | 349 | 7.5e14 |
| SEM (ours) | 9 | 267,710 | 7,436 | 29,746 | 102 | 1,339 | 353 | 1.07e15 |

By mode (accepted / 18, tokens per item): ONE cheap 0 / 1,410, think 6 / 4,438; REPAIR cheap 0 / 3,134, think 7 / 8,411;
FRESH cheap 0 / 4,151, think 9 / 6,236; SEM cheap 0 / 4,230, think 9 / 10,643. extra_tokens(SEM - FRESH) = +80,735.
Hull at SEM's 7,436 tokens/cohort = 0.50 (FRESH-think point, flat beyond); SEM share 0.25 -> gain_vs_hull -0.25.
Count-vs-cumulative-token curves per arm: results/metrics.json "curves". CPU s include Lean wall (first compile 68 s, then cached).

### Attribution on the 36 FRESH stopping candidates
26 structurally valid stops (10 cohorts ended with no valid candidate after 4 calls); 17 of the 26 unfaithful (audit);
11 refuted by the gate (10 with a retry left, 1 without); 6 unfaithful but unrefuted to size 3. SEM recoveries 0, SEM
losses 0. In all 11 refuted cohorts SEM spent every remaining draw and found no structurally valid unrefuted candidate
(stop = exhausted; none of those later draws was faithful). Failure step: recovery 11 (refuted, no faithful retry),
detection 6 (unfaithful not refuted). Recovery is the larger failing step, so the prereg's rival wording (true-but-different
errors, detection failing) is NOT the named cause; the gate detected 11 / 17 unfaithful stops.
Gate soundness on all 66 structurally valid draws of the pool: PASSED x faithful 18, REFUTED x faithful 0, REFUTED x
unfaithful 24, PASSED x unfaithful 24 (0 false rejections).

### Secondary contrast (18 task x seed pairs; its own rule)
| arm | accepted / 18 | tokens | thinking calls | model GPU s |
|---|---|---|---|---|
| CASC | 2 | 136,225 | 32 | 564 |
| RAND-ESC (frozen order results/rand_esc_order.json, B = 32) | 5 | 155,333 | 32 | 680 |
| THINK-FRESH | 9 | 112,250 | 25 | 704 |
T-1 rule: CASC > RAND-ESC false; CASC >= THINK-FRESH false; CASC tokens <= THINK-FRESH false -> no T-1 claim.
(Every cheap initial in the 36 cohorts, and every cheap draw, failed: 0/18 cheap cohorts accepted in any arm.)

### PREF-TRANSLATOR: infeasible (prereg rule)
E-0223 PREF LoRA under the teammate's prompts (vLLM Qwen3-4B, Slurm 1736772): 0 / 6 smoke outputs structurally valid v2
(cheap: "Assumption requires exactly: edges, matching, predicate"; think: "Goal comparison requires exactly: left,
relation, right"); full run not started (results/pref_smoke.jsonl).

### Stored-record consistency
The replay of ONE and FRESH on seeds 0-2 reproduces the teammate's recorded accepted flag and tokens on 36 / 36 rows.
Model determinism (smoke): re-generating stored initial sp-cheap-s0 gave the identical candidate; sc-think-s2 gave a different
(also valid) text, so new draws are fresh samples from the same model and settings, not replays.

## Runs
- E-0229-smoke-draws (Slurm 1736754, n96): 3 calls; done rc 0.
- E-0229-full-draws (Slurm 1736769, n96): 95 specs / 99 calls (FRESH r1-r3 for every cohort without stored draws; REPAIR
  rounds for seeds 3-5 cohorts with a rejected initial); 1,323 s wall; done rc 0. Raw request/response files:
  nlp_data/rloop_raw/E-0229/calls_full/.
- E-0229-pref (Slurm 1736772): smoke 0/6 -> pref.py exited 3 and the full step did not run; the jobs.jsonl end line says
  rc 0 because poc/slurm/lane.sh does not propagate client exit codes (the log shows the failed smoke).
- GPU total: about 0.4 GPU-h (budget 3).
- Final code hash (after the run): f4b1b335d9188687. Smoke hash b5bfa657...: after the smoke only new files were added
  (code/finalize.sh, code/pref.py, code/pref_lane.sh); draws.py / arms.py / scorer.py / semgate.py were not changed.

## Calls
- 2026-12-06 exec_1: built the gate (semgate.py on E-0171 fl.py), sanity (0)-(4), stage 0, installed the teammate's exact Ollama + model, smoke, full draws, PREF smoke, finalize, verdict · files: experiments/E-0229/{report.md, jobs.jsonl, verdict.json, code/*, results/*}; outside the experiment only nlp_data/rloop_raw/E-0229/ (ollama install, raw calls, server logs)

## Deviations from the prereg
- Lean gate: the teammate's bwrap sandbox / own lake build is not available here; the exported proof is checked with
  `lake env lean` in nlp_data/mf2f (Lean 4.15.0, Mathlib 9837ca9d = the teammate's pinned revision) against Basic.lean +
  the task's frozen declaration. Same proof bytes (reference proofs reproduced byte-identically). Does not change what the
  rows compare (all arms use the same checker; 9 accepted proofs per arm are the faithful ones).
- Seeds 3-5 FRESH seeds: the teammate's sampling_seed() accepts only seeds 0-2; the same formula 1000 + 10*s + r was used
  for s = 3-5. REPAIR seeds 3-5: round-1 feedback quotes the stored extracted candidate (the replication results store the
  candidate, not the raw answer); later rounds quote the raw answer as the teammate's code does.
- Model GPU seconds = Ollama call wall time (keep_alive 0 as the teammate's, so each call includes a model load), not
  exclusive GPU time; stored rows use the teammate's recorded wall seconds.
- REPAIR seeds 0-2 tokens / GPU s are the teammate's recorded policy totals (not replayed).

## Problems / what a fix round needs
- None blocking. E-0229-pref end line rc 0 is a lane.sh artifact (see Runs).

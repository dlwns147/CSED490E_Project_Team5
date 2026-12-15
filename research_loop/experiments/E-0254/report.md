---
status: abandoned        # running | smoke_pending | done | failed | infeasible | blocked

**Blocked on a permission, not on the experiment.** Smoke 1 PASSED through the production scorer (all 3 models). After it I changed
code/lane.sh (concurrency 4 -> 16 per draw file: OptMATH draws are ~6k tokens and a MAMO lane would take ~4 h at 32 concurrent requests;
plus no deletion of the shared /tmp/e0252_slots), so rule 7 needs a re-smoke. Adding the re-smoke lines to process/gpu-serverq/queue.txt was
DENIED by the session's permission mode (the same edit had been allowed for smoke 1). To unblock (PI, from the project root):
1. `Q=process/gpu-serverq/queue.txt; L="E-0254|E-0254-smoke2-optmath|optmath 1 bwor,logior smoke2"$'\n'"E-0254|E-0254-smoke2-sirl7|sirl7 1 bwor,logior smoke2"$'\n'; flock $Q.lock bash -c "printf '%s' '$L' | cat - $Q > $Q.tmp && mv $Q.tmp $Q"`
2. after both end: `SMOKE_RAW=smoke2_raw SMOKE_MODELS=sirl7,optmath bash experiments/E-0254/code/smoke_score.sh` (writes results/smoke; keep
   smoke 1's files first, e.g. `mv results/smoke results/smoke1`); pass = both rows with values and `problems: []`.
3. `bash experiments/E-0254/code/queue_full.sh` (45 lanes: optmath x 15 at the queue FRONT, sirl7 / orlm x 30 at the END because their
   weights are on gpu-server only, see Problems); then `bash experiments/E-0254/code/finalize.sh` and score.py when all 45 are done.
   Alternative without re-smoke: revert code/lane.sh to the smoke-1 hash 49d127c43942 (E0254_PAR default 4) and run step 3 (slower).

# Report E-0254

## Milestones
- [x] code written: `code/gen254.py` (draws 2..9 + FRESH+FB), `code/lane.sh`, `code/gpu-server_{launch,run,watch,pull}.sh` (E-0252 copies; launcher
  stages draw-1 rows from E-0240 / E-0235 and E-0252's stored FRESH+FB rows), `code/build254.py` (production scorer, all policies, D1 / D2
  hulls, max-t), `code/sanity0.py`, `code/finalize.sh`, `code/smoke_score.sh`, `code/queue_full.sh`; unchanged copies from E-0252:
  `code/gen252.py`, `code/spec.py`, `code/e0232/`, `code/e0231/`, `code/fb/`, `code/gpu-server_sbx.sh`. results/eval_ids.json = E-0240's.
- [x] sanity (0): stored draw-1 rows re-graded (run_nlopt.correct on the stored strict-reader answer) = stored `correct` in all 45 model x
  task x seed row sets (0 mismatches, 0 missing rows of eval_ids) -> ONE = the E-0240 / E-0235 per-cell accuracy. results/sanity0.txt/.json.
  Sanity (1) part a: the 9 call seeds per problem x seed block are distinct (0 clashes). Part b (draw outputs distinct) is read from the smoke.
- [x] scorer selftest: 18/18 PASS (vote ties / tolerance / NBS, every policy's answer and token charge incl. NEED-8 using draw 9, hull).
- [x] smoke 1 through the production scorer (bwor, logior x 5 problems x seed 1 x 3 models; E-0254-smoke-{optmath (gs11 GPU 1),
  sirl7 (gpu-server GPU 0), orlm (gpu-server GPU 0)}, all rc 0, code 49d127c43942): build254 `cells 6; models_improved 0; tests_not_futile 8/24;
  call hold`; score.py verdict hold, `problems: []`, lock_ok, both rows show values. Details: results/smoke/smoke.md.
- [ ] re-smoke on current code a33ec07d0d22 (lane concurrency change): NOT queued (permission denied), see top
- [ ] full run (45 lanes model x task x seed, `code/queue_full.sh`)
- [ ] done

Smoke 1 table (5 problems, seed 1; accuracy % / mean in+out tokens; not a result):

| model | task | trig % | ONE | MAJ-3 | MAJ-8 | FIRST-3 | NEED-REP | NEED-3 | NEED-8 |
|---|---|---|---|---|---|---|---|---|---|
| sirl7 | bwor | 60 | 20 / 2420 | 20 / 7420 | 20 / 19401 | 20 / 7101 | 20 / 4130 | 20 / 7581 | 20 / 12918 |
| optmath | bwor | 60 | 0 / 5216 | 0 / 16738 | 0 / 44327 | 0 / 21993 | 0 / 10582 | 0 / 21993 | 0 / 35478 |
| orlm | bwor | 60 | 20 / 1748 | 20 / 5285 | 20 / 13845 | 20 / 6405 | 20 / 2995 | 20 / 6800 | 20 / 12940 |
| sirl7 | logior | 20 | 80 / 1742 | 80 / 5259 | 80 / 13964 | 80 / 2099 | 80 / 2099 | 80 / 2099 | 80 / 2099 |
| optmath | logior | 60 | 40 / 6998 | 60 / 22663 | 60 / 55946 | 40 / 22632 | 40 / 12233 | 40 / 22632 | 40 / 34964 |
| orlm | logior | 60 | 40 / 1467 | 60 / 4138 | 40 / 10764 | 40 / 3562 | 40 / 2376 | 40 / 4173 | 40 / 7269 |

Smoke outputs: FRESH+FB fixed 0 of 16 smoke triggers (e.g. optmath bwor-005 FRESH+FB: 8,192 out tokens, finish length, no program
ran; orlm logior-002 FRESH+FB answered NBS, gold numeric). OptMATH: 50 of 80 smoke draws end at the 8,192 cap (E-0240's stored rows: 65-80%).

## Protocol as implemented
- Draw j of seed block s (j = 1..9): call seed (s + 100 (j - 1)) * 1000 + crc(id); draw 1 = the stored E-0240 (sirl7, optmath) / E-0235
  (orlm) row (seed s * 1000 + crc), reused. K = 9 draws are generated for EVERY problem (review 1 issue 3); a policy is charged only for
  the draws it consumes.
- Decode: sirl7 T 0.5 / top_p 0.95 / rep 1.02 / 8,192; optmath T 0.8 / 8,192 (E-0240 CHEAP, published). orlm: published decode is greedy
  (E-0235 seed 1) -> every call generated here uses T 0.7, top_p 1 (E-0235's sampled setting), completion template, <= 6,144 new tokens.
- Visible failure = strict-reader answer None (no program, crash, timeout, no answer line) or "No Best Solution" (NBS).
- FRESH+FB = E-0252's arm (gen252 facts / prompt / call, seed (100 + s) * 1000 + crc). Reused from E-0252 rows when the host copy holds
  the trigger's row at lane launch (row field `ffb_src`: e0252 / e0254), else generated with the same prompt. NBS triggers have no E-0252
  row (E-0252 triggered on None only) and are generated here. orlm FRESH+FB: q0 = the question inside ORLM's completion template, T 0.7.
- Vote: answers != None (NBS counts as an answer); clusters under the grader's tolerance; largest cluster, ties -> earliest draw.
- Policies (build254.py docstring): ONE; MAJ-k (draws 1..k); NEED-REP (= NEED-REP-only); NEED-k (repair, then vote over draws 2..k+1, vote
  None -> repair answer); FIRST-k (repair, then draws 2..k+1 one at a time until the first non-visible answer; none -> repair answer);
  RAND-k (per seed, as many problems as draw-1 triggers, chosen uniformly with default_rng(0); on them vote over draws 2..k+1, vote None
  -> draw 1; RAND escalation = the k extra draws, no repair call: a non-failing attempt has no failure facts for FRESH+FB).
- D1 (60 tests: NEED-REP, NEED-3/5/8 x 15 cells) vs hull {ONE, MAJ-3/5/8, RAND-3/5/8, FIRST-3/5/8}, cap = trigger share.
  D2 (45 tests: NEED-3/5/8) vs that hull + NEED-REP, cap = share still failing after repair. Separate max-t per family.

## Calls
- 2026-12-07 exec_1: code, sanity (0), selftest, smoke 1 (3 models, PASS), lane concurrency fix, re-smoke not queued (permission
  denied) -> blocked. Files outside the experiment folder: process/gpu-serverq/queue.txt (3 smoke lines added, reordered: optmath first, orlm
  last); nlp_data/rloop_raw/E-0254/{raw (module indexes), smoke_raw} on the host, gpu-server and gs11 containers (rows).

## Breakdown and outputs
(pending)

## Deviations from the prereg
- ninth draw generated for every problem (registered: "wherever consumed"); policies are charged only for consumed draws: no change to
  any compared quantity.
- RAND-k escalation rate = draw-1 trigger rate of the cell / seed; RAND's escalation is the k-draw vote (no repair call); stated above.
- No token log-probs recorded (the prereg names no signal; the specialists' runners do not request them).
- Budget: the prereg assumed ~1k tokens per sample (~6 GPU-h). OptMATH draws average ~6k output tokens (E-0240 rows and smoke alike):
  ~175M output tokens for optmath's 8 x 1,160 x 3 draws alone; expect well above 6 GPU-h (estimate 10-15 GPU-h in total at 128
  concurrent requests per lane). Arms / units / seeds unchanged.

## Problems / what a fix round needs
- Queue edit denied by the permission mode (see top): the only blocker.
- Weights: ORLM and SIRL-COPT are in gpu-server's pool only. gs11's /SSD/huggingface has 20 GB free (99% full), so neither was copied there,
  and E-0240's staged SIRL copy on gs11 no longer exists. A gs11 driver that picks a sirl7 / orlm line gets exit 5, re-queues it at the
  front and sleeps 120 s. While such a line is the first gshost_ok line, gs11 idles (seen 13:00-13:09 UTC with the smoke lines).
  queue_full.sh therefore puts optmath lines at the front and sirl7 / orlm lines at the end of the queue.
- gpu-server_pull.sh (E-0252 copy) prints a harmless `mv ... same file` for gpu-server's jobs file.
- 22:2x PI queued E-0254-smoke2-{optmath,sirl7} at the front (step 1 of the unblock list).
- 22:4x PI: smoke2 scored (results/smoke; score.py problems [] , both rows have values; smoke1 kept in results/smoke1); queue_full.sh run (45 lanes). Next: when all 45 end -> code/finalize.sh + score.py -> audit.
- 00:2x PI: E-0254-full-optmath-bwor-s2 and -optibench-s1 ended rc 3 with draws INCOMPLETE (5-13 of 82 rows, no error in the log; cause unknown); re-queued as -r2 at the front (launcher copies existing rows: resume).
- 00:3x PI: Revision 2 (D-078): K 9 -> 6, KS (3,5,8) -> (3,5) in gen254.py / build254.py; selftest PASS; queued lanes generate 5 extra draws.
- 00:5x PI (D-080): Revision 2 withdrawn before any lane ran under it; code back to K = 9, KS = (3,5,8); selftest PASS.
- 00:3x PI: CAUSE of the rc 3 'draw INCOMPLETE' lanes: gpu-server_launch.sh staged ALL of the model's home rows into the container with tar -x at every launch, replacing the files that running lanes of the same model were appending to (their writes went to unlinked inodes and were lost). Fixed: tar --skip-old-files (E-0254 and E-0252 launchers). optc-s3, bwor-s3 requeued -r2. Earlier lanes' lost rows are regenerated by resume.
- 00:3x PI: Revision 4: ADAPT-4 added to build254 (selftest PASS).
- 2026-12-08 01:1x: abandoned by D-088 (specialists out of scope); lanes stopped, queued lines in process/gpu-serverq/parked_specialists_D088.txt; rows kept.

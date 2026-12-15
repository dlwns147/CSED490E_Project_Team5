status: running        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0226

## exec_3 progress (freeze, BIG arm, cost reporting, smoke)
**Freeze done** (from E-0226-devfreeze3b-gen 1735016 / -score 1735017, both rc 0). `results/freeze.json` (stdout `results/freeze_stdout.txt`):
- N = 8 (GUIDED dev closures identical at every N in {8..48}: cover_monotone, empty_matching, konig_single_edge,
  matching_projections, matching_subset, submatching_projections; 6/12 by ProofAudit).
- T_G = 17742.8 tokens / lemma at N = 8; C_G = 0.59 Lean CPU-s; cpu_allowance = 30.0 s (floor).
- DIRECT mean draw = 8844.3 tokens -> k_direct = 3; GOEDEL mean draw = 8964.4 -> k_goedel = 2; long_cap = 16840.
- Dev ProofAudit closures (statement faithfulness not reviewed on dev): guided 6, goedel 5, direct 4, team 4
  (expanded_left_cover_bound, submatching_cover_bound, submatching_projections, weak_duality), blind 0.
  Statements elaborated 12/12; Lean bridge to the intended proposition 10/12 (not: equality_certificate, matching_projections).
- GPU of the freeze run: 1.19 GPU-h (A6000, n60).

**Code added in exec_3 (all in `code/`; no file outside `experiments/E-0226/` changed)**, for the prereg's last three amendments:
- `run226.py`: phase `big` = gpt-oss-120b running the frozen GUIDED (N = 8) and DIRECT (k_direct = 3) protocols on the
  shared selected statement (the 20b statement step, as GOEDEL does); records `big_guided` / `big_direct`. Every phase
  writes `RAW/<tag>/<rep>/phase/<phase>_<ts>.json` (server start to client end = GPU-seconds, GPU name, host, job id).
  The 20b / Goedel code paths are unchanged (only a `label` argument with the old default).
- `lane226.sh`: phase `big` (model /SSD/huggingface/openai/gpt-oss-120b, gpu frac 0.92, max-model-len 65536). On the panel
  it first runs `big226.py guard`, and skips the phase (exit 0) unless the dev measurement is complete and projects <= 4 GPU-h.
- `big226.py` (new): projection = dev BIG GPU-seconds x 16/12 (server load time scaled too, i.e. conservative).
- `score226.py`: `--big` adds ProofAudit of the BIG bodies to existing scored records; the model-arm scoring block was
  moved unchanged into `model_arm()`. The commit now also records per arm `req_secs` (summed LLM request seconds),
  `cpu_secs` (Lean CPU + TEAM-SEARCH search seconds), per unit `stmt_req_secs`, `stmt_lean_cpu`, and per run the phase
  GPU-seconds.
- `aggregate226.py`: BIG arms are reported beside the others, never in the hull. New `cost_table` per arm: proved / n,
  total and mean tokens, statement and proof tokens separately, tokens per proved lemma, tokens x active params
  (20b 3.6B, 120b 5.1B, Goedel 8B; statement tokens x 3.6), GPU-seconds (each phase's GPU-seconds apportioned to records
  by their request seconds; the statement step's share charged to every arm like its tokens), CPU-seconds. Route
  contrast carries (count, cost) pairs. Extra per_unit metrics: param_tokens_B, gpu_secs, cpu_secs.
- `fig226.py` (new, system python3 with matplotlib): `fig_cost_<rep>.png` (proved vs each of the 3 cost measures) and
  `fig_cumulative_<rep>.png` (cumulative proved vs cumulative tokens, fixed lemma order). Called by finalize.sh.
- `jobs226.py`: job kind `gpu96` (RTXPro6000, 96G) and `--dep` for raw dependencies. `chain226.sh`: `BIG=1` adds per
  replicate `<tag>-<rep>-big` (gpu96, afterok gen, afterany $BIGDEV) and `-bigscore`; commit waits afterany for them.
- `freeze226.py`: `big226.py` added to the frozen file set; re-run after the edits: every frozen value is identical,
  only code_sha256 changed (now 0a60cbc669df019e...).
- Dry test on the dev freeze records (commit -> fake all-faithful reviews -> aggregate -> figures) ran; its outputs were deleted.

**Jobs launched in exec_3:**
- Smoke (sanity 2, dev, 2 units weak_duality + cover_monotone, every arm, production scorer): E-0226-dev_smoke3-s1-gen
  slurm:1735465 (RUNNING n68 RTX6000ADA), -s1-score 1735466, -commit 1735467.
- BIG cost measurement (12 dev tasks): E-0226-devbig-gen slurm:1735468 (RUNNING n94 RTXPro6000), E-0226-devbig-score 1735469.

**Smoke (sanity 2): PASSED** on the current code (code_sha256 0a60cbc6...; no code change after it).
- Jobs: dev_smoke3-s1-gen 1735465 rc 0 (RTX 6000 Ada, n68), -s1-score 1735466 rc 0, -commit 1735467 rc 0
  (selections sha256 070d3dc3...). `finalize.sh dev dev_smoke3 --no-verdict` rc 0 (stdout `results/dev_smoke3/finalize_stdout.txt`):
  blind review: 2 items, 1 adjudicated, $0.128 (the reviewers are LLMs, fresh Claude calls). Aggregate wrote
  results/per_unit.jsonl + metrics.json and the figures; these smoke files are overwritten by the panel finalize.
- `python scripts/score.py experiments/E-0226`: both rows have a value. win (gain > 0.1874): value -0.5, not met;
  kill (gain < 0.001): value -0.5, met; units_short gain/ours 2 < 16 (expected for a 2-unit smoke); lock_ok true; no problems.
- Smoke facts (2 units, dev): cover_monotone statement judged UNFAITHFUL by the review; ProofAudit passes regardless
  of faithfulness: guided, direct and goedel on cover_monotone, team on weak_duality (faithful), so closed: team 1, others 0.
  Cost table (proved, total tokens, tokens x active params [B-tok], GPU-s, CPU-s): guided 0, 39457, 142045, 100.3, 0.5;
  blind 0, 3664, 13190, 12.0, 7.75; team 1, 3664, 13190, 12.0, 7.83; direct 0, 42817, 154141, 208.3, 0.49;
  direct_long 0, 39167, 141001, 217.0, 0.05; goedel 0, 32762, 245974, 590.8, 0.31.
  (BLIND / TEAM carry the shared statement step's tokens and GPU-s.) Phase GPU ledgers present: oss, goedel. 0 request errors, 0 retries.

**BIG projection (gate): RUN.** E-0226-devbig-gen 1735468 rc 0 (RTX PRO 6000 Blackwell, n94), devbig-score 1735469 rc 0.
- Dev measurement: 12/12 units, 24/24 records, 542.8 GPU-s (0.151 GPU-h, server load included), 0 request errors.
- Projected panel cost: 0.151 x 16/12 = 0.201 GPU-h, which is <= 4 GPU-h, so the BIG arm runs on the panel.
- Dev BIG facts: big_guided 169,366 proof tokens, REPL pass 6/12; big_direct 142,788 proof tokens, REPL pass 6/12
  (all finish = stop). ProofAudit results are in RAW/dev_freeze3/dev/scored/*.json (arms big_*).

**Panel, single run (launched; status running):**
- E-0226-main-r1-gen slurm:1736099 (RUNNING, RTXPro6000 n93; partitions RTX6000ADA,L40S,A6000,RTXPro6000): gpt-oss-20b
  statement + GUIDED (N=8) + DIRECT (k=3) + DIRECT-LONG (cap 16840), then Goedel (k=2).
- E-0226-main-r1-score 1736100 (afterok gen): ProofAudit, bridge, BLIND, TEAM-SEARCH.
- E-0226-main-r1-big 1736101 (RTXPro6000, afterok gen + afterany 1735468; guard passes): gpt-oss-120b GUIDED + DIRECT.
- E-0226-main-r1-bigscore 1736102 (afterany big, afterok score).
- E-0226-main-commit 1736103 (afterok score, afterany bigscore): results/main/selections.json + sha256, before any review.
- Post-commit diagnostic (statement given): E-0226-diag-d1-gen 1736104 (afterok 1736103), -d1-score 1736105, diag-commit 1736106.
- GPU so far: freeze 1.19 GPU-h + smoke ~0.33 GPU-h (1735465: 1169 s) + devbig 0.15 GPU-h (wall 706 s incl. staging).

**Next (PI check / next executor call), from the project root:**
1. After E-0226-main-commit (1736103) ends `EXIT 0`: `bash experiments/E-0226/code/finalize.sh panel main`. This runs the
   blind rubric reviews (fresh Claude calls), aggregate (per_unit.jsonl, metrics.json with cost_table and the two-route
   (count, cost) pairs), the figures `results/fig_cost_r1.png` / `fig_cumulative_r1.png`, `results/big_projection.json`,
   then `scripts/score.py ... --out experiments/E-0226/verdict.json`, then the diagnostic summary if it is committed.
2. After E-0226-diag-commit (1736106) ends: `~/venvs/bfcl/bin/python experiments/E-0226/code/diag226.py`
   (or re-run finalize: it skips the done reviews).

## Restart (executor call exec_2, base correction D-024)
The PI cancelled exec_1's jobs: exec_1 used full Mathlib + Reference.lean as the base. Under the newest prereg amendment the
base is EXACTLY MatchingProofs.Basic and its import closure (Mathlib.Data.Finset.Card) + the teammate's 15 rules.
exec_2 redoes: base build + import check, sanity 0/1/3, the freeze on the 12 tasks, then the smoke and the single run.
Progress of exec_2 is in the section "exec_2 progress" below; exec_1's text is kept for history and is superseded where it disagrees.

## exec_2 progress (D-024 base: MatchingProofs.Basic + its import closure only)
Redone in exec_2 (everything that depended on the base):
- **Base rebuilt** (E-0226-setup2, slurm:1734954, rc 0). `nlp_data/rloop_raw/E-0226/lean` was wiped and rebuilt:
  - The only base module is MatchingProofs.Basic. It is byte-equal to teammate d5cb40a (`cmp`), and its only import is `Mathlib.Data.Finset.Card`.
  - exec_1's Given / GivenDev / Reference oleans were deleted. The build dir now holds only MatchingProofs/Basic, E226/IntendedDev and E220/IntendedPanel. The two intended modules import only Basic and are used by the scorer's Lean bridge, never by an arm.
  - The import closure of MatchingProofs.Basic has 1558 modules: Mathlib 313, Lean 660, Init 232, Std 140, Aesop 110, Batteries 70, Qq 11, Plausible 8, ProofWidgets 7, LeanSearchClient 4, ImportGraph 2, MatchingProofs 1 (Basic only). It has 0 Hall / Combinatorics / SimpleGraph modules. The list is in `rloop_raw/E-0226/modules_MatchingProofs.Basic.txt`.
  - ProofAudit is now the teammate's ProofAudit.lean **unchanged** (byte copy, `cmp`). Its allow-list is exactly Init + MatchingProofs.Basic, which is the D-024 import set, so the exec_1 sed edit is no longer used.
  - REPL check (`import MatchingProofs.Basic`):
    - `omega` closes `2+2=4`.
    - `norm_num` → "unknown tactic".
    - `Finset.all_card_le_biUnion_card_iff_existsInjective` (Mathlib Hall) → unknown constant.
    - `MatchingProofs.Reference.weak_duality` → unknown identifier.
  - Planted-test asset only: the teammate's Reference.olean is built in `rloop_raw/E-0226/plant`, which is not on LEAN_PATH.
- **Code changed** (all in `code/`):
  - `lean226.py`: BASES dev = panel = MatchingProofs.Basic. AUDIT = the teammate's ProofAudit.lean. The text check now also rejects `MatchingProofs.Reference` and `E226` names.
  - `arms226.py`: every prompt (dev and panel, all 4 types) says that the only import is MatchingProofs.Basic (Mathlib.Data.Finset.Card closure). It names what is absent (Hall, SimpleGraph, linarith / positivity / norm_num / ring) and gives the full Basic.lean text. All Reference theorem lists were removed. GOEDEL's code block starts with `import Mathlib.Data.Finset.Card` instead of `import Mathlib`. The system prompts no longer say "with Mathlib".
  - `score226.py`: BLIND = the same 9 automation scripts on dev and panel. The 3 Reference-hinted panel scripts were removed.
  - `sanity226.py`: test 0 was rewritten for the new base. Test 1's planted invented name is now `Finset.cover_union_monotone_left`. Test 3 flags any Reference text or `import Mathlib` (full) in any prompt.
  - `freeze226.py`: FREEZE_TAG = dev_freeze3. dev_freeze / dev_freeze2 were exec_1 runs on the old base and are void.
  - `setup226.sh`: rebuilt as above.
  - `aggregate226.py`: adds the prereg's two-route report, (A) TEAM-SEARCH + GUIDED vs (B) DIRECT + DIRECT-LONG, with GOEDEL as the reference. It reports per-arm share / tokens / Lean CPU, the union of lemmas each route proves, and the lemmas only that route proves. It also notes that the one-run rule equals the thresholds.
- The deviation "Dev base excludes Reference" is gone: dev and panel now use the same base (Basic only).
- Single run (prereg amendment): the panel run uses one replicate tag `r1`. The decision is WIN iff gain >= 0.1875 and KILL iff gain < 0.001.

Jobs launched by exec_2 (chain, each afterok the previous one):
- E-0226-setup2: slurm:1734954, done, rc 0.
- E-0226-sanity4: slurm:1734955, failed, rc 1. Tests 1 and 3 passed. In test 0, the planted "module imports Reference" case could not compile: the plant root had no Basic.olean, and Lean takes a package from one search root. This was a test-harness path bug. It was fixed by copying Basic.olean and Reference.olean into one temporary root, as the E-0219 case already did.
- E-0226-devfreeze3-gen / -score (slurm:1734956 / 1734957): never started. Slurm killed them because the afterok dependency failed. jobs.jsonl marks them cancelled.
- E-0226-sanity5: slurm:1735015, done, rc 0. **All three tests pass** (`results/sanity/sanity.json`):
  - Test 0, base = MatchingProofs.Basic:
    - Rejected at text level (IMPORT_REJECTED): `import MatchingProofs.Lib`, a `Lib221.` name, an E-0219 `MatchingProofs.Lib.*` name, and a `MatchingProofs.Reference.*` name.
    - Rejected as compiled modules by the teammate's unchanged ProofAudit (KERNEL_AUDIT_REJECTED "Unexpected candidate import: ..."): one that really imports E-0219 MatchingProofs.Lib, one that imports MatchingProofs.Reference, and one that imports Mathlib.Combinatorics.Hall.Basic.
    - Control: an own proof over Basic is ACCEPTED.
    - REPL base: the Hall name, the Reference name and `linarith` are errors; `MatchingProofs.IsMinimumCover` and `Finset.card_image_le` are ok.
  - Test 1: a planted invented name (`Finset.cover_union_monotone_left`, "unknown constant") costs exactly one rejected step: 0 rejected without it and 1 with it, the same 2 expansions, and the proof is still found. The found body is ProofAudit ACCEPTED.
  - Test 3: 112 prompts scanned (dev + panel, 4 prompt types), 0 hits (no unit id, intended proposition, Reference text or full `import Mathlib`).
- **E-0226-devfreeze3b-gen**: slurm:1735016, GPU, PENDING at 00:36 KST. This is the freeze run on the 12 tasks, tag dev_freeze3: GUIDED to n_max=48, DIRECT 4 draws, GOEDEL 4 draws.
- **E-0226-devfreeze3b-score**: slurm:1735017, CPU, afterok 1735016. It runs ProofAudit, the bridge, BLIND and TEAM-SEARCH.

**Next executor call (exec_2's plan; DONE / SUPERSEDED by exec_3 above):**
1. (Sanity 0/1/3 already pass: E-0226-sanity5.)
2. After 1735017 (E-0226-devfreeze3b-score) ends with `EXIT 0`, run `~/venvs/bfcl/bin/python experiments/E-0226/code/freeze226.py`. It writes `results/freeze.json`. Check `dev_closed` and the k values.
3. Smoke (sanity 2: every arm on 2 tasks, through the production scorer):
   - `bash experiments/E-0226/code/chain226.sh dev dev_smoke3 s1 --units weak_duality,cover_monotone`
   - Then `bash experiments/E-0226/code/finalize.sh dev dev_smoke3 --no-verdict`, which needs results/per_unit.jsonl and metrics.json. Then `python scripts/score.py experiments/E-0226`.
4. Panel, one run: `bash experiments/E-0226/code/chain226.sh panel main r1`. Then the diagnostic: `AFTER=<main-commit jobid> bash experiments/E-0226/code/chain226.sh panel diag d1 --given`.
5. `bash experiments/E-0226/code/finalize.sh panel main`.

## Current state (executor call exec_1; SUPERSEDED by exec_2)
Stage 1 is built, and sanity tests 0, 1 and 3 pass. The dev freeze run on the teammate's 12 tasks is queued:
- **E-0226-devfreeze-gen** (slurm:1734850, GPU, PENDING on Resources; Slurm's estimated start was 2026-12-06T01:07).
- **E-0226-devfreeze-score** (slurm:1734851, CPU, afterok 1734850).

No panel run has started (still true in exec_2), and nothing about the panel has been frozen from panel data. GPU use so far: 0 GPU-h.

**Next executor call, in order (all from the project root):**
1. After 1734851 ends with `EXIT 0`, run `~/venvs/bfcl/bin/python experiments/E-0226/code/freeze226.py`. It writes `results/freeze.json` with N, T_G, C_G, k_direct, k_goedel, long_cap, cpu_allowance and the frozen code sha256. Check that `dev_closed.guided` is not empty and that the k values are sensible.
2. Smoke (sanity 2: every arm on two tasks, through the production scorer):
   - `bash experiments/E-0226/code/chain226.sh dev dev_smoke s1 --units weak_duality,cover_monotone`
   - When `E-0226-dev_smoke-commit` has ended, run `bash experiments/E-0226/code/finalize.sh dev dev_smoke --no-verdict`.
   - Commit, review and aggregate all handle a partial tag: they use only the units that have scored records. score.py will show `units_short` (2 < 16), which is expected for a smoke.
3. Panel: `bash experiments/E-0226/code/chain226.sh panel main r1,r2,r3`, then the diagnostic after the commit:
   `AFTER=<main-commit jobid> bash experiments/E-0226/code/chain226.sh panel diag d1 --given`.
4. Run `bash experiments/E-0226/code/finalize.sh panel main`. It does the reviews, then aggregate (per_unit.jsonl with a "replicate" field), then score.py into verdict.json, then the diagnostic summary.

## Milestones
- [x] **Code written** (`code/`, all new):
  - `setup226.sh`: builds the given base and the REPL.
  - `lean226.py`: REPL wrapper with per-call CPU accounting and restart on timeout; import check; elaboration; whole-proof check; ProofAudit; Lean bridge.
  - `arms226.py`: prompts, settings, units, seeds.
  - `run226.py`: GPU driver for the statement step, GUIDED best-first search, DIRECT, DIRECT-LONG and GOEDEL, plus `--given` for the diagnostic.
  - `team226.py`: converts a Lean statement to the teammate's v2 language, then runs the teammate's 15-rule search.
  - `score226.py`: CPU scoring (ProofAudit, bridge, BLIND, TEAM-SEARCH) and the commit step.
  - `freeze226.py`: freezes the budgets on the 12 tasks.
  - `review226.py`: imports E-0220's review220 unchanged (frozen rubric, two fresh Claude reviewers plus an adjudicator; the reviewers are LLMs).
  - `aggregate226.py`: per_unit and metrics.
  - `diag226.py`, `chain226.sh`, `lane226.sh`, `jobs226.py`, `finalize.sh`.
  - `make_intended_dev.py` / `IntendedDev226.lean`: the 12 teammate declarations as intended propositions (development only).
- [x] **Given base** (E-0226-setup, slurm:1734785, rc 0). Files are in `nlp_data/rloop_raw/E-0226/lean`.
  - Basic.lean and Reference.lean are byte-equal to teammate d5cb40a (checked with `cmp`).
  - `MatchingProofs.Given` = Mathlib + Basic + Reference (panel). `MatchingProofs.GivenDev` = Mathlib + Basic (dev, because Reference holds the dev tasks' own proofs).
  - The import closure of Given has 6861 modules. Outside the Mathlib and core packages, the only modules are MatchingProofs.Basic, MatchingProofs.Reference and MatchingProofs.Given. No E-0219 Lib or E-0221 Lib221 file is copied or on LEAN_PATH.
  - ProofAudit226 is the teammate's ProofAudit.lean with the sed change Basic -> Given. Its allow-list is Init plus the base module only.
  - Lean REPL: leanprover-community/repl, tag v4.15.0, commit 21966799.
- [x] **Sanity tests 0, 1 and 3** (E-0226-sanity2, slurm:1734849, rc 0; `results/sanity/sanity.json`):
  - (0) Import check. Each planted proof is rejected:
    - a text `import MatchingProofs.Lib` → IMPORT_REJECTED
    - a `Lib221.` name → IMPORT_REJECTED
    - an E-0219 `MatchingProofs.Lib.*` name → IMPORT_REJECTED
    - a compiled module that really imports E-0219's MatchingProofs.Lib → KERNEL_AUDIT_REJECTED ("Unexpected candidate import: MatchingProofs.Lib")

    The controls behave as expected: a Reference proof is ACCEPTED on the panel base and fails on the dev base, and an own proof on the dev base is ACCEPTED.
  - (1) GUIDED with a scripted proposer. A planted invented name (`MatchingProofs.Reference.cover_union_monotone_left`) costs exactly one rejected step: 0 rejected without it and 1 with it, the same 2 expansions, and the proof is still found. The found proof is ACCEPTED by ProofAudit.
  - (3) Leak check: 112 prompts scanned (dev + panel, all 4 prompt types), 0 hits. Dev prompts contain no Reference theorem.
  - Sanity 2 (one task end to end in every arm) is the dev smoke in step 2 above. It is not done yet.
- [x] **Freeze on the 12 tasks** (exec_3: N=8, k_direct=3, k_goedel=2, long_cap=16840, allowance 30 s).
- [x] **Smoke through the production scorer** (exec_3, dev_smoke3, passed).
- [x] **Full run launched** (ONE run r1 per the amendment, plus BIG and the diagnostic; exec_3). Not finalized.
- [ ] **Done.**

## Frozen settings (before the freeze run; recorded in arms226.py)
- Statement step (shared by every arm): gpt-oss-20b, effort medium, max 8000 tokens, T 1.0, up to 4 draws. It stops at the first draw that elaborates in the REPL; this is reference-free.
- GUIDED:
  - k = 4 proposals per expansion (one n=4 call: effort low, 3000 tokens, T 1.0) with content log-probabilities.
  - The frontier is a max-heap on the cumulative content log-prob of the path.
  - Tactic timeout 30 s, max depth 24, duplicate proof states pruned.
  - N is chosen on dev from {8, 16, 24, 32, 48}: the smallest N that keeps the dev closures found at 48.
- DIRECT: effort medium, 16000 tokens, k_direct draws (frozen from GUIDED's dev tokens).
- DIRECT-LONG: 1 draw, effort high, cap = T_G.
- GOEDEL: Goedel-Prover-V2-8B, T 1.0, top_p 0.95, 16000 tokens, k_goedel draws.
- BLIND: a fixed list of 9 automation scripts (aesop, simp_all, omega, exact?, unfold+aesop, ...). On the panel it adds 3 Reference-hinted scripts (aesop with the Reference theorems, and solve_by_elim). It runs within the Lean-CPU allowance.
- TEAM-SEARCH: deterministic Lean→v2 conversion, then the teammate's search under the same allowance. A lemma outside v2 is a miss. On the 12 dev declarations it found 5 (the 5 v2 tasks).
- Closure = FAITHFUL (blind review) AND ProofAudit ACCEPTED (given base, import-checked) AND Lean bridge to the frozen intended proposition (E-0220's EQV_TACTIC, copied).
- Tokens = statement-step tokens plus the arm's proof tokens. Lean CPU is utime + stime of the REPL processes.

## Deviations from the prereg
- (exec_3) **BIG statement.** "Same statement step" is implemented as the same selected statement (the shared gpt-oss-20b
  statement step, as for GOEDEL); its tokens are charged to BIG like to every arm (x 3.6B in tokens x params). BIG
  budgets = the same N = 8 expansions and k_direct = 3 draws with the same max_tokens. BIG seeds differ from the 20b arms' seeds.
- (exec_3) **GPU-seconds per arm** are apportioned, not measured per arm: arms in one phase share one vLLM server
  concurrently, so each phase's GPU-seconds (server start to client end) are split by the records' summed request seconds.
- (exec_3) The "Dev base excludes Reference" item below is void since exec_2 (dev and panel use the same base: Basic only).
- **Dev base excludes Reference.** The dev units (the 12 tasks) are proved over Mathlib + Basic only, because Reference contains their proofs. The panel base is Mathlib + Basic + Reference as registered. This affects only the freeze, not the win / kill comparison.
- **In-job check vs binding check.** Inside the GPU job, the "first pass" stopping rule for DIRECT / GOEDEL / GUIDED uses the REPL whole-proof check (no error, no sorry, standard axioms). The binding check is ProofAudit in the CPU job. A REPL pass that fails ProofAudit is not credited, and that arm does not draw again.
- **TEAM-SEARCH statement language.** The teammate's search needs a v2 statement, so the frozen Lean statement is converted to v2 by a fixed parser. An unsupported form is a miss, as registered ("lemmas outside its statement language are misses").

## Problems / what a fix round needs
- None blocking. The first sanity job (1734802) was cancelled by me because of a REPL pipe-reading bug. The bug is fixed and the rerun passed.

## exec_2 notes
- GPU use in exec_2 so far: 0 GPU-h (the freeze GPU job is pending). No panel unit has been run under any base.
- Files changed outside `experiments/E-0226/`: none. The asset folder `nlp_data/rloop_raw/E-0226/lean` and `.../plant` were rebuilt, as the site rules allow.

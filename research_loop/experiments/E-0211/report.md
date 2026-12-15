status: running

# E-0211 report (executor; facts only)

**Started.** Four detached generation jobs `gen_s0..gen_s3` (profile gpu48, one vLLM gpt-oss-20b server each, `--par 16`, shards by sha256(id) mod 4) write `~/SJ/POSTECH/nlp_data/rloop_raw/E-0211/gen_s{0..3}.jsonl` (288 theorems x 2 wordings x 5 draws = 2,880 rows; samples 0-3 = draws 1-4 reasoning medium cap 16,384; sample 4 = draw L reasoning high cap 32,768; seeds sha256("E211oss|id|wording|draw") with draw label 1-4 or L; each row records `retries`). `code/finalize.sh` (one cpu job `finalize_eval`: `run_select.py` -> `score211.py` -> `analyze211.py eval`) writes `results/metrics.json`, `results/per_unit.jsonl`, `results/summary_eval.json` (copied to `summary.json`), `results/isolation_audit_eval.json`. `results/metrics.json` currently holds SMOKE data (1 theorem) until finalize runs.

**Panel (frozen before generation, `results/panel.json`).** 288 theorems = 128 eval + 160 train-split, hash 5f91419f...; 528 eligible ref_classes, 0 overlap with the 24 E-0209 dev ref_classes, 0 duplicate ref_classes; feasible (>= 280).

**Sanity tests (all PASS, before generation).**
- (0) `results/sanity0.json` (job `sanity0`): planted cache conflict (`RAW/cls/<class>.json` says the false draw survives) -> ours picks the fresh-check choice (draw 2, 2 draws charged); selections/token charges for guard-1, majority-4 (checked equivalence), lean-first-4, long-1 as expected; analytic fixtures: long-1 and lean-first-4 each change the matched-token hull with the hand-computed seven-arm gain; hull unchanged when both are dominated. Isolation audit `results/sanity0_isolation_audit.json` (working directory listing = only `cands.jsonl`; imported project modules listed; none of proc171 / common / panel / scoring modules; selector source contains no manifest / ref_class / cache path).
- (1) `results/panel_replay.json` (jobs `replay_score`, then compare): E-0171 stored gpt-oss-20b draw 1 for all 256 eval theorem-wordings rescored fresh (no reference-class Lean shortcut): 182/256 vs stored 182/256, 0 per-item disagreements.
- (2) `results/sanity_planted.json` (job `sanity_planted`): 60/60 planted false statements vetoed with an explicit countermodel, 0 exceptions, 0 references vetoed.
- (3) `results/hist209_replay.json` (job `hist209`): analyze209 on E-0209 stored dev draws gives gain 0.1614997 = stored, exact.
- `results/decision_probs.json`: simulated P(win/kill/hold), n=288, SD .20/.25/.30, true gain 0..0.16 (approximation: normal per-theorem gains, hull weights fixed within the bootstrap; stated in the file).

**Smoke.** `smoke_gen` (gpu48; 1 theorem EV0900 x 2 wordings x 5 draws, all `stop`, 0 retries; the second id I passed, TR0004, is not in the panel and was skipped by design) + `smoke_proc` (cpu); `rloop smoke E-0211` printed OK.

**Deviations from the prereg.**
- Train-split stratification: the manifest's `family` is the single value `train` for all train theorems, so the 160 train theorems were stratified by theorem `kind` (bound / imgL / imgR / projL / projR / projB; allocation in panel.json). Does not change the arms or the win / kill rows; per-family gains for train are by kind.
- Majority-4 equivalence uses `grading.grade` equivalence in both directions (faithful_nf or faithful_smallmodel counts as equivalent, as in E-0209) between every candidate and each cluster's first member; no class-id shortcut.
- vLLM `--max-model-len` raised from 32,768 to 40,000 in `oss_lane211.sh` so the 32,768-token draw L fits with the prompt.
- Lean-first-4 proves with `fl_prove.prove` at its default budget (same as E-0171 scoring); prover CPU time is not yet summarised separately.
- Bootstrap: 5,000 paired theorem-level resamples, seed 211, hull recomputed per resample (both hulls).
- Scoring computes Lean only for faithful draws (success needs both), recomputed fresh with a scoring-only cache keyed by canonical statement.

**Changed files outside the experiment:** none. Engine note: `python -m rloop` fails under python 3.9 / 3.11 (f-string backslash in `rloop/jobs.py:286`); used `~/venvs/rloop/bin/python` (3.12).

**Next (PI):** after the four jobs end, `rloop verdict E-0211` runs `code/finalize.sh`. Raw artifacts: `~/SJ/POSTECH/nlp_data/rloop_raw/E-0211/`.

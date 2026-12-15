# E-0230 · Idea 1 with a cheap, self-built, once-built example pool

- Id: E-0230
- Gap: E-0228 (HOLD, audit_2 pass) charged a 2.5-6.4k-token-per-problem example pool built by 3-5 OTHER models over every
  other problem of each benchmark; without that charge OURS met both WIN rows (gain -0.20 pt, token_frac 0.55), with it
  token_frac was 0.76. Whether the example's benefit survives when the model builds a tiny pool itself, once, is open
  (user D-034: "테스트 해 전부").
- Estimand: pooled over 15 cells (3 models x 5 OR tasks), OURS-S's accuracy minus the upper hull of the baseline
  (tokens, accuracy) points at OURS-S's tokens, and OURS-S's tokens as a fraction of THINK-S's, pool cost charged.
- Hypothesis: one similar check-passing program is a format / solver-usage fact (records: the "missing fact"); the
  model's own cheap programs on ~40 unrelated problems carry that fact as well as a multi-model pool, at < 0.1k tokens
  per problem. Expect OURS-S within 1 pt of the hull and token_frac <= 0.60.
- Rival mechanism: the multi-model pool helps because it contains programs the model itself could not write (stronger
  models, the same benchmark's near-duplicates); a self pool then repeats the model's own errors. Opposite prediction:
  OURS-S accuracy falls > 1 pt below OURS-M (E-0228 OURS) and close to OURS-N (no example), most on BWOR / LogiOR.
- Code change: new
- Inputs: experiments/E-0228/code/ (gen.py, build.py, reread / common reader, finalize.sh; copy, do not edit),
  experiments/E-0228/results/ (per_unit.jsonl, metrics.json, table_idea1.md: the M arms and specialists, as scored there),
  ~/SJ/POSTECH/nlp/poc/run_nlopt.py (P_FREE prompt, _verified_examples BM25 retrieval, correct(),
  OR_CLEAN=1), poc/or_clean.py, process/consolidate_idea1/inventory.md; models Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ.
- SELF POOL (S), fixed before any generation: source = 20 OptiBench problems outside the evaluated third (of the 403
  others) + 20 MAMO problems outside the audited 656 (of the 207 others), drawn once with seed 0 (ids written to
  results/pool_ids.json before generation). Per model: one CHEAP draw (P_FREE, no example; Qwen3 non-thinking, gpt-oss
  low effort; seed 0) on each of the 40; keep programs that pass the label-free check (run, print a value, not
  "No Best Solution"); no labels read. One pool per model, shared by all 5 tasks; retrieval (review_1 issue 2) = BM25 over the QUESTION TEXT of
  this model's passing pool records, built directly from the new pool file (not run_nlopt._verified_examples, which reads
  a historical file and drops these ids under OR_CLEAN); the donor id is recorded per prompt. Gate before bulk
  generation: for every S prompt of every cell, the prompt contains the code of its recorded donor (100%; a problem with
  no donor is recorded as such and gets the N prompt, counted). Pool cost = the 40 draws' output tokens / 1,160 evaluated problems, charged to every
  S arm (also reported uncharged). If fewer than 10 programs pass for a model, report it and use what passed.
- Units: problem x cell (3 models x 5 tasks: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128),
  3 seeds per problem averaged into the unit; no fitting split (nothing is tuned).
- Units per arm: 3480
- Arms (every cell, common reader of E-0228 exec_3, same limits):
  - S arms (generated): CHEAP-S (3 seeds), THINK-S (full think with the S example, 3 seeds, all problems);
    OURS-S = CHEAP-S seeds s and s%3+1 both pass the check and agree (run_nlopt.correct tolerance) ? accept : THINK-S
    seed s (offline from those rows); T->T-S (THINK-S, next-seed THINK-S on a visible failure); SC-3-S (majority of
    the 3 THINK-S answers).
  - N arms (no example): CHEAP-N 3 seeds on all problems; reuse stored rows only where prompt, model, settings and seed
    match (the executor lists which), else generate. THINK-N (review_2 issue 1): generated on every OURS-N fallback
    case AND on a random 25% sample of the cheap-agreement cases (sample drawn with seed 0 per cell x seed, ids written
    before generation); its unconditional accuracy and tokens per cell are the frequency-weighted combination of the two
    groups (fallback share observed, agreement share x sample mean); THINK-N enters EVERY decision hull this way.
    OURS-N by the same rule as OURS-S.
  - M arms (E-0228 as scored with the common reader, pool charged): CHEAP, ALWAYS-THINK+F, T->T, SC-3, OURS (= OURS-M).
  - Specialists: OptiMind-SFT, LLMOPT-14B (E-0228 common reader).
- Hull (decision; review_1 issue 1): per cell, the upper hull of these BASELINE points only, plus the null point,
  randomised mixtures, free disposal at OURS-S's tokens: CHEAP-S, THINK-S, T->T-S, SC-3-S, CHEAP-N, THINK-N (weighted
  estimate above, every cell), CHEAP-M, ALWAYS-THINK+F-M, T->T-M, SC-3-M, OptiMind-SFT, LLMOPT-14B (where
  stored). NOT in the hull: OURS-S itself, OURS-M, OURS-N, DIFF (same rule). gain_vs_hull (decision) = the
  problem-weighted mean over the 15 cells of the cell-level gains (per_unit rows carry the cell gain). Scorer fixture
  (sanity 3): two cells, MAMO-sized +4 pt and the rest -7 pt, weights 656 / 504 -> pooled -0.78 pt; the build must
  reproduce it and must not cap positive cell gains.
- Scorer: E-0228's build.py path with the common reader (run_nlopt.value_of of the last stdout line, 60 s / 4 GiB),
  run_nlopt.correct against OR_CLEAN keys; every generated token of every stage charged (output tokens, as E-0228);
  pool tokens charged as above. scripts/score.py on results/per_unit.jsonl.
- Sanity test: (0) the copied build path reproduces E-0228's pooled OURS-M 80.9% @7.73k (+-0.1 pt / 10 tokens);
  (1) pool_ids.json disjoint from all evaluated ids (0 overlap); (2) smoke: 1 model x 2 tasks x 5 problems x all S
  stages through the production scorer, values in every predictions row.
- Threshold basis: same rows as E-0228 (1 pt = the smallest accuracy loss that matters; 0.60 = the token target);
  E-0228's pooled CIs were +-1 pt at this size.
- Budget: 45 GPU-h (over the charter's 16 per experiment: the user asked for all 3 models x 5 tasks x 3 seeds, D-034,
  and the THINK-S full-think denominator needs ~10k long generations; E-0228 used 26.6 GPU-h for ~17k);
  executor $25.
- Where (D-030, D-035): as wide as possible: every gpu-server GPU with < 1 GB used immediately before start (now GPUs 0 and 7,
  96 GB each) plus as many parallel Slurm shards as -p RTX6000ADA,L40S,A6000,RTXPro6000 accept (one shard = one model x
  task x seed x arm block; shards submitted together).
- Actions: the hull rows judge the ROUTING POLICY with the self pool (win / hold / kill as in E-0228). Pool adoption is
  decided separately (review_1 issue 3, review_2 issue 3; finalize.sh writes metrics.json "adoption"): a candidate
  (S or N) QUALIFIES iff its paired pooled accuracy difference against OURS-M is >= -1.0 pt (point estimate). If both
  qualify: select N iff N dominates S (accuracy >= and charged tokens <=), else S. If one qualifies, select it. If
  neither, keep M and report both losses. Claim scope (review_2 issue 2): adoption is for THIS workload (the 5 tasks,
  donors from OptiBench / MAMO non-evaluated problems, BM25 may retrieve same-benchmark variants for those two tasks);
  the cross-benchmark transfer evidence is the per-task S-M difference on BWOR, LogiOR and optc (no donor from those
  benchmarks), reported with CIs, not decided. Any failure claim is limited to these two pool constructions.
- Reported (not decided): OURS-S minus OURS-M and OURS-S minus OURS-N accuracy and tokens, per cell and pooled with CIs;
  pool pass counts per model; active-param x tokens; GPU-h.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: -0.0101, p: 0.5}
- {role: win, metric: token_frac, group: ours, direction: below, threshold: 0.6001, p: 0.55}
- {role: kill, metric: gain_vs_hull, group: ours, direction: below, threshold: -0.03, p: 0.2}
```

Review 2 (Codex, 3 blocking, all adopted): THINK-N in every hull via fallbacks + a fixed 25% agreement sample,
frequency-weighted; adoption claim limited to this workload, transfer = BWOR / LogiOR / optc S-M reported; the -1 pt floor vs M
applies to both S and N before N's dominance test.

Review 1 (Codex, 3 blocking, all adopted): (1) hull enumerates baseline arms only, OURS-S excluded, decision = problem-
weighted mean of cell gains, mixed-sign fixture added; (2) S retrieval built from the new pool's question text with a
pre-generation donor-in-prompt gate; (3) pool adoption decided by paired S-M (>= -1 pt) and N-dominance, separate from the
routing-policy hull verdict.

# Preregistration — Premise-first versus reseeded counterexample search: CPU to first witness on exact-refutable translations

**In plain words.** A countermodel veto removes a wrong Lean translation only if a finite instance satisfies all its assumptions and violates its goal. The existing generator misses some refutable wrong translations. We ask whether building instances from the translation's own premises finds those witnesses at least twice as fast, per CPU second, as simply drawing more instances from the existing generator. We also ask whether any source could add at least 3 theorems of room once the existing generator is given a generous 5 CPU seconds per candidate. A win says the premise-first constructor is the witness source to carry into the veto comparison of C-0326. A kill says more random instances already suffice, or that the ceiling is too small to matter.

- Type: poc
- Target claims: C-0327
- Code change: new
- Depends on: none
- Actions: win → ask the reviewer for `retry_ok` and rerun the C-0326 veto policy comparison (vetoed plurality versus plain plurality versus first survivor, 111 theorems) with the premise-first constructor as the witness source; kill → keep the existing generator with more instances as the witness source, record that premise-conditioning does not change selection on this panel and universe, and move the thread to a lever other than witness search.
- Retry because: E-0184 ran and was judged infeasible, not falsified, by its audit. Its Stage 2 compared sources at about 17 ms of CPU, treated a failed sanity gate as passable, substituted an inexpressible fixture, used ordinary ties in the optimistic bound, scored changed submissions without adjudication, timed arms unequally and chose its primary arm in the reporting code. Its decision metric, a 111-theorem net gain, had MDE ≈ 0.08 against a plausible 0.03. This version registers a candidate-level rate contrast with a computed MDE, one end-to-end timer, hard-coded gates and a registered primary arm. E-0183 produced no result because it was refused at admission.
- Rival mechanism: the generator misses because the goal-failing region is rare given the premises (conditional goal-failure rate g tiny), not because the premises are rarely satisfied. This rival predicts that the log2 CPU-rate ratio (constructor over generator) is flat in log2 p_A, with slope near 0, and at or below 0 on low-p_A candidates, because constructor attempts cost more per try. C-0327 predicts slope near −1 and a ratio of at least 2 (log2 ≥ 1) on the same candidates with p_A < 0.03. The rows are in the predictions block.
- Threshold basis: CPU is cheap beside model tokens, so a new witness source is worth adopting only if it at least halves CPU to first witness, which is 1 log2 unit. At about 45 low-p_A units and planning noise s_D ≈ 1.5 log2 units, MDE ≈ 2.8·1.5/√45 ≈ 0.63, below the 1.0 margin. The 3-theorem room threshold is the claim's own minimum change, 3 of 111 (0.027), which is also the kill floor of the stage 1 bound.
- Size: independent units are the exact-refutable candidates (expected about 160 from E-0184's exact search of 280 distinct candidates). The primary stratum is those with rebuilt p_A < 0.03 (expected about 45). Each unit gets 20 independent seeds per randomized arm, and seeds are replications of the search's randomness only. The bootstrap resamples the premise-set clusters named in the manifest rows, and the report states the actual number of distinct cluster labels (the manifest header says 31 and the earlier prereg said 29). If the low-p_A stratum has fewer than 30 units the result is reported imprecise. s_D is a planning value, not measured. The first 12 low-p_A units are run first; if the projected MDE exceeds 0.7 log2 units the seeds go from 20 to 60. That rule uses s_D only. The theorem-level quantities are derived deterministically from candidate recovery rates for a finite panel of 111 theorems and carry no population claim.
- Inputs:
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/processed_stage1.json (distinct candidates, stored `disproved` flag, labels)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/processed_fit_stored.json (12 fit reference statements)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/answer_time_classes.json (answer-time class map)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/per_theorem.json
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/inputs/manifest.json (theorem pool and premise-set clusters)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/raw/s1_0of4.jsonl, s1_1of4.jsonl, s1_2of4.jsonl, s1_3of4.jsonl (stored draws)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0184/code/ (witness_search.py, stage1.py, stage2.py, fp/dsl.py, fp/process.py, fp/selectlib.py)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0184/results/stage1_results.json (cached exact verdicts, used only as a consistency check; verdicts are rebuilt)
- Start from: E-0184 `code/witness_search.py` (rebuild, exact_search, arm_premise_first, order_symbols) and `code/stage1.py`. New in this experiment: a streaming generator arm (fresh 1000-instance chunks), a single end-to-end timer, a set-based independent evaluator, an optimistic bound with faithful ties and a theorem-level mapping that stores concrete submitted candidate keys.
- One-item command: `python code/rate_run.py --tid P-C2-proj_wd --key 8822694ad066d3d1 --seeds 2 --cap 1 --out /tmp/x.json` (a new driver; the candidate is a real E-0184 missed candidate, `P-C2-proj_wd|8822694ad066d3d1`).
- Expected fields: per candidate: key, theorem ids, premise-set cluster, rebuilt p_A, exact verdict at 60 s, E-0184 cached verdict, and for each arm and seed the first-witness CPU seconds (or censored at 5 s), a validity flag from the independent evaluator and the events/exposure totals. Per theorem and subset: the base veto selection, the optimistic selection, each arm's expected-gain selection, the concrete submitted candidate key and its grade.
- Question (one sentence): At equal end-to-end CPU, does premise-first construction find refuting witnesses at least twice as fast as the existing generator where premises are rarely satisfied, and is there at least 3 theorems of room left above what the existing generator already captures at 5 CPU seconds?

```predictions
- claim: C-0327
  role: win
  metric: log2_rate_ratio_lower95_lowpA
  group: premise_first
  vs: existing_generator
  direction: above
  threshold: 1.0
  why: "Among exact-refutable candidates with rebuilt premise rate p_A below 0.03, the cluster-bootstrap lower 95% bound of the mean paired log2 ratio of witnesses per CPU second (premise-first over reseeded generator) exceeds 1, i.e. at least 2 times faster; this is the model's prediction S proportional to 1/p_A"
  p: 0.35
- claim: C-0327
  role: win
  metric: room_above_gen_5s_theorems
  group: existing_generator
  direction: above
  threshold: 3
  why: "The optimistic bound minus the expected theorem gain of the reseeded generator at 5 CPU seconds per candidate is above 3 of 111 theorems, so there is room that a better witness source could change"
  p: 0.45
- claim: C-0327
  role: kill
  metric: log2_rate_ratio_upper95_lowpA
  group: premise_first
  vs: existing_generator
  direction: below
  threshold: 1.0
  why: "The upper 95% bound of the same paired log2 rate ratio is below 1, so premise-first is excluded from being 2 times faster than the generator on low-premise-rate candidates, which is what the rival (rare goal-failing region) predicts"
  p: 0.3
- claim: C-0327
  role: kill
  metric: room_above_gen_5s_theorems
  group: existing_generator
  direction: below
  threshold: 3
  why: "With 5 CPU seconds per candidate the reseeded generator already leaves under 3 theorems of room, so no better witness source can change 3 theorems on this panel"
  p: 0.5
- claim: C-0327
  role: kill
  metric: optimistic_gain_bound_theorems
  group: existing_generator
  direction: below
  threshold: 3
  why: "The repaired optimistic bound (faithful ties, all removable candidates removed, mean of 5 frozen 8-draw subsets) is below 3 of 111 theorems, the ledger falsifier of C-0327"
  p: 0.03
- claim: C-0327
  metric: log2_rate_ratio_slope_vs_log2_pA
  group: premise_first
  vs: existing_generator
  direction: below
  threshold: -0.5
  why: "Mechanism row, shown and not used for the verdict: the slope of the per-candidate log2 rate ratio on log2 p_A over all exact-refutable candidates; the model predicts about -1 and the rival predicts about 0"
  p: 0.5
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0327 premise-first search finds witnesses faster where premises are rare, and there is room to gain | low-p_A log2 rate ratio lower bound above 1; slope about −1; room above reseeded generator at 5 s of at least 3 theorems | ratio upper bound below 1 and slope near 0 (rare goal-failing region), or room above reseeded generator at 5 s below 3 theorems |

## Design
- **Manipulated variable.** The witness source, with three arms:
  - the existing generator reseeded, as a stream of fresh 1000-instance chunks;
  - the premise-first random constructor (the claim's mechanism, registered as the primary arm);
  - the premise-ordered exact solver, run once per candidate as a secondary comparator.
- **Controlled variables.**
  - Candidates, stored draws, the 5 frozen 8-draw subsets (first 8 of crc32-seeded permutations, seeds 1–5, fixed before any result is read) and the vetoed-plurality selector with its earliest-draw tie rule.
  - One `process_time` wrapper per run, covering instance generation, setup and ordering, search and validation. The cap is 5 CPU seconds per run, deadlines are checked every 64 nodes, and a witness completed after the cap is not accepted.
  - The witness is validated with `dsl.eval_stmt` under the candidate's own semantics inside the timer, and again afterwards by the independent evaluator outside it.
- **Strongest simple baseline.** The existing generator with fresh seeds and the same CPU cap. This separates structural misses from seed luck. The solver is the strongest simple structured rival.
- **Procedure.**
  1. *Rebuild and exact search.* Replay the archived `disproved` flag for every distinct candidate, with 0 mismatches allowed. Run the exact search at a 60 s cap on all distinct guard-passed candidates, with no label-based eligibility. Compare the verdicts with E-0184's cached ones and list any differences.
  2. *Grade audit, disposition registered here.* A validated witness against a class graded faithful is not a stop. Claude hand-reads the witness against the reference, offline. If the witness is valid and the class is not equivalent, the class is regraded unfaithful and logged before any selection is scored. If the evaluator is wrong, the run is infeasible.
  3. *Rate measurement.* Run each randomized arm for 20 seeds with the 5 s cap on every exact-refutable candidate. Compute the per-candidate rate (events plus 0.5, over total CPU exposure) and the paired log2 ratio.
  4. *Repaired bound.* Compute the optimistic bound with ties favouring the faithful class. Never remove a faithful-graded candidate or its class's votes. Store the selected keys. Verify by brute force over removal subsets on theorem-subsets with at most 12 removable classes.
  5. *Theorem-level mapping.* Use each candidate's per-budget recovery frequency (budgets 0.05, 0.5 and 5 CPU seconds, read from the same runs) as a Bernoulli probability, with 400 Monte Carlo draws per budget. Recompute the vetoed selection for each arm, store the concrete submitted candidate key, and grade it by its own stored label. Conflicting labels within a class are hand-read by Claude, offline.
- **Known-answer and sanity tests.** All gates are hard stops in code, and any failure stops the run as infeasible before any arm result is read.
  1. An independent set-based evaluator, written separately from the bitmask code, agrees with `dsl.eval_stmt` on (A, G) for 2000 random assignments on each of the 280 candidates, with 0 disagreements, and validates all witnesses.
  2. Four expressible fixtures, using only symbol-versus-symbol comparisons because the language has no constants. If one does not parse under `schema_v2.json`, the nearest expressible one replaces it and the swap is logged before any arm data is read.
     - F1: premise `subset(X,Y)`, goal `|X| ≤ |Y|`. It is true, so the exact search must say not refutable.
     - F2: no premise, goal `|X| ≤ |Y|`. It is refutable, and the exact search must return a validated witness.
     - F3: premises `matching(E,M)` and `|E| ≤ |M|`, goal `|M| ≥ |E|`. It is true, so not refutable.
     - F4: premises `matching(E,M)`, `|E| ≤ |M|`, `cover(E,L,R)` and `|L|+|R| ≤ |M|`, goal `|L| ≥ |M|`. It is refutable (for example M = E = one edge, L = ∅, R = its right endpoint) and its premises are sparse.
     For each fixture, exhaustive enumeration with the independent evaluator must reproduce the verdict exactly.
  3. For F4 and F2, the generator's first-witness frequency over 200 fresh seeds at 3000 instances must match 1−(1−q)^3000, with q the pooled witness rate from 10^6 draws of disjoint seeds, within 3 binomial standard errors. This is the independent expectation under the generator's actual structured mixture, since the uniform-space rate differs from the mixture rate (0.028 versus 0.108 for E-0184's planted statement).
  4. The exact search must report not refutable for every 12 fit reference statement.

## Metrics
- **Primary (diagnostic).** Mean paired log2 ratio of witnesses per CPU second, premise-first over reseeded, with a cluster-bootstrap 95% interval, over exact-refutable candidates with p_A < 0.03. Also the room above the reseeded generator at 5 s, in theorems of 111, mean over 5 subsets and 400 Monte Carlo draws.
- **Secondary.**
  - Slope of the log2 rate ratio on log2 p_A over all exact-refutable candidates.
  - Recovery fraction at 0.05, 0.5 and 5 CPU seconds for all arms.
  - The exact solver's time to first witness.
  - The missed-candidate stratum, reported separately and labelled biased in favour of the non-generator arms by selection on the generator's own miss.
  - Signed counts of theorem changes (gain, loss, wrong-to-wrong) with concrete keys.
  - Unresolved candidates at the 60 s cap.
  - Descriptive faithful-selection rates at 8 draws. These are not a C-0326 test.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Replay mismatch, failed fixture or independent-evaluator disagreement, or a wrong witness on a faithful class that the hand read does not support | infeasible as run; no numbers interpreted | none | D: repair and rerun once |
| Repaired bound below 3 | no source can change 3 theorems on this panel in the 3×3 universe | C-0327 killed (scoped to this panel and universe) | P: a lever other than witness search |
| Room above reseeded generator at 5 s below 3 | more random instances already capture the ceiling | C-0327 killed (scoped) | P: use the existing generator with a larger instance budget |
| Ratio upper bound below 1 | premise-first is not 2 times faster on low-p_A candidates; consistent with the rare goal-failing region | C-0327 killed (scoped) | P: lever other than witness search |
| Ratio lower bound above 1 and room at least 3, no kill row met | premise-conditioning helps where premises are rare and room remains | C-0327 promoted | P: ask for `retry_ok`, rerun the C-0326 comparison with the constructor |
| Ratio interval straddles 1, or fewer than 30 low-p_A units | imprecise: the contrast cannot decide | unchanged | P: report as imprecise; do not park as falsified |
| Solver beats the generator but the constructor does not | the exact search, not premise-conditioning, is the useful source | unchanged; note on C-0327 | P: decide whether the exact solver at its CPU cost is worth a C-0326 variant |

## Budget
- Max GPU-hours: 0
- Max wall-clock: about 3 hours on 8 Slurm CPU workers. The 60 s exact search over 280 candidates took 2158 CPU-seconds in E-0184. The rate runs add at most about 160 candidates × 2 arms × 20 seeds × 5 s = 32,000 CPU-seconds in the worst case, and most runs stop at the first witness. The 60-seed fallback adds at most about 2.5 hours of 8-worker wall-clock.

## Pseudocode
```
fix 5 subsets per theorem (seeds 1..5) before reading any result
for c in distinct guard-passed candidates:
    rebuild ensemble with stored seed; assert counterexample(sig) == archived_disproved[c]
    p_A[c] = premise rate of the rebuilt ensemble
    exact[c], witness[c], t_exact[c] = exact_search(c, cap=60s)
sanity gates (independent evaluator, fixtures F1-F4, planted-rate test, fit references): any failure -> stop infeasible
for each witness against a class graded faithful: Claude hand-read -> regrade or stop; log the disposition
units = {c : exact[c] == refutable}; low = {c in units : p_A[c] < 0.03}
pilot: run the first 12 low-p_A units, 20 seeds, estimate s_D; if 2.8*s_D/sqrt(|low|) > 0.7: seeds = 60
for c in units, arm in (GEN, PF), seed in 1..seeds:
    t0 = process_time()
    GEN: stream fresh 1000-instance chunks; PF: premise-first construction; stop at the first validated witness or the 5 s cap
    record t_first (end-to-end, including generation, setup and validation) or censored
rate[c, arm] = (events + 0.5) / total CPU exposure; d[c] = log2 rate[c,PF] - log2 rate[c,GEN]
cluster-bootstrap over premise-set clusters: mean d on low; slope of d on log2 p_A over units
bound = optimistic selection with faithful ties and stored keys (brute-force check on small subsets)
for arm, budget in (GEN, PF, EX) x (0.05, 0.5, 5): recovery prob per candidate -> 400 Monte Carlo draws -> vetoed selection per subset
    store concrete submitted keys; grade by own label; hand-read conflicts; net gain = gains - losses (wrong-to-wrong = 0)
room_above_gen_5s = bound - E[gain_GEN(5s)]
```


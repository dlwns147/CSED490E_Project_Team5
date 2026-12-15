# Preregistration — Premise-conditioned witness search: can better refutation coverage change any faithful translation selection?

**In plain words.** A countermodel veto removes a wrong Lean translation only if some instance satisfies all its assumptions and violates its goal. Stage 1 is bounded and runs on CPU. It rebuilds the old generator's results, searches the small 3×3 graph universe exhaustively, and asks the most generous question: if every wrong candidate that is refutable, or whose refutability we could not settle, were removed, how many of the 111 theorems could end up with a faithful submission instead of an unfaithful one? If fewer than 3, no generator can matter on this panel and the idea is dead. If 9 or more, Stage 2 tests whether premise-conditioned search actually obtains those removals at equal CPU time and raises net faithful submissions.

- Type: poc
- Target claims: C-0327
- Code change: new
- Depends on: none
- Actions: win → ask the reviewer for `retry_ok` and rerun the C-0326 veto policy comparison on all 111 theorems with the winning witness source; kill → keep the existing generator, record that refutation coverage does not limit selection on this panel and universe, and move the thread to levers other than witness search.
- Retry because: none. C-0327 has not run before. E-0183 was refused at admission because it also targeted C-0326, so it produced no result.
- Rival mechanism: low coverage of the existing generator is caused by a rare goal-failing region (conditional goal-failure rate g tiny even when the premise-satisfaction rate p_A is ordinary), not by rarely satisfied premises. The rival predicts that p_A of missed candidates is at least 0.01, that the premise-ordered solver and the reseeded existing generator recover the same candidates, and that few or no theorems change. C-0327 predicts small p_A for most missed candidates, solver recovery above reseeded recovery, and a net gain of at least 3 theorems, on the same candidates and theorems.
- Threshold basis: the Stage 1 bound is a deterministic count over a finite stored panel, so it has no sampling noise. 3 of 111 theorems (0.027) is the smallest change a pipeline builder would act on and equals the claim's own prediction. For Stage 2, per-theorem differences take values in {-1, 0, +1}. With about 10 discordant theorems, s_D ≈ 0.30 and MDE ≈ 2.80·0.30/√111 ≈ 0.08 (about 9 theorems). Stage 2 therefore runs only if the bound is at least 9, and bounds of 3 to 8 are reported as a hold, not decided. The 0.03 win/kill margin is 3.3 theorems, at the floor of what the claim predicts.
- Size: independent units are the 111 theorems, clustered by the 29 premise-set clusters of E-0177. Five frozen 8-draw subsets per theorem (first 8 of 5 seeded permutations of the 32 stored draws, seeds 1–5, fixed before any result is read) are averaged within theorem. Five generator seeds in Stage 2 are averaged within theorem and add no independent clusters.
- Inputs:
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/processed_stage1.json (distinct candidates, stored `disproved` flag, labels)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/processed_fit_stored.json (the 12 fit reference statements)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/answer_time_classes.json (answer-time class map)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/per_theorem.json
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/results/per_unit.jsonl
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/inputs/manifest.json (theorem pool, 29 premise-set clusters)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/code/fp/dsl.py (instances, eval_stmt, signature, counterexample)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/code/fp/process.py (classify, N_INST, seed expression `"own|"+tid+"|"+kh(key)`)
  - ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0177/code/fp/selectlib.py (plurality selector, tie rule)
  - ~/SJ/POSTECH/nlp_data/rloop_raw/E-0177/s1_0of4.jsonl, s1_1of4.jsonl, s1_2of4.jsonl, s1_3of4.jsonl (stored draws; `results/raw/` is empty, so this path is used directly)
- Start from: E-0177 `code/fp/dsl.py` and `code/fp/process.py` (`classify`). Add `witness_search.py` containing the candidate-only rebuild, a premise-ordered exact backtracking search (z3 if importable, recorded; otherwise pure Python), the bound computation, and, only if Stage 2 requires it, a random premise-first constructor.
- One-item command: none (new code). The smoke test runs the three fixtures below and one real theorem end to end before the full run.
- Expected fields: per distinct candidate: key, theorem ids, rebuilt `disproved`, archived `disproved`, exact verdict (refutable / not refutable / unresolved at the cap), p_A, g, measured CPU seconds of the 3000-instance run with first-witness stopping, and (Stage 2) per arm: first-witness found, CPU seconds including failed searches, and a validation flag under the candidate's own semantics. Per theorem and subset: current selection, optimistic selection, Stage 2 selection, grade of each.
- Question (one sentence): Could any better refutation search change the faithful selection on the E-0177 panel, and if it could, does premise-conditioned search obtain it at equal CPU time?

```predictions
- claim: C-0327
  role: kill
  metric: optimistic_gain_bound_theorems
  group: existing_generator
  direction: below
  threshold: 3
  why: "even if every refutable or unresolved wrong candidate were removed, fewer than 3 of 111 theorems could change from an unfaithful to a faithful submitted translation (mean over 5 frozen 8-draw subsets); no generator can then change 3 theorems favourably on this panel in the 3x3 universe"
  p: 0.45
- claim: C-0327
  role: win
  metric: net_faithful_selection_gain_8draws
  group: premise_conditioned
  vs: existing_veto
  direction: above
  threshold: 0.03
  why: "Stage 2 only: paired net faithful-selection gain at 8 draws of the premise-conditioned witness source over the existing-generator veto, at equal per-candidate CPU including failed searches, is at least 0.03 with the cluster-bootstrap 95% lower bound above 0; a wrong-to-wrong change counts as zero"
  p: 0.1
- claim: C-0327
  role: kill
  metric: net_faithful_selection_gain_upper_ci
  group: premise_conditioned
  vs: existing_veto
  direction: below
  threshold: 0.03
  why: "Stage 2 only: the upper end of the paired cluster-bootstrap 95% interval for the net faithful-selection gain is below 0.03, which is the ledger falsifier read on signed gain; exactly zero changes is registered as zero"
  p: 0.2
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0327 premise-conditioned search adds refutations that change faithful selection | optimistic bound at least 9 of 111 theorems; missed candidates mostly have p_A below 0.01; solver recovers more than reseeded existing generator; net faithful gain at least 0.03 | bound below 3, or missed candidates have ordinary p_A and are recovered equally by reseeding, or net gain interval below 0.03 |

## Design
- **Manipulated variable.** The witness source: existing generator (reseeded), premise-ordered solver at the same CPU cap, and a random premise-first constructor built only if the solver leaves a decision (it recovers less than half of the exact-refutable candidates the existing generator missed, while measured p_A is small).
- **Controlled variables.**
  - Candidate statements, stored draws and the fixed subsets.
  - The vetoed-plurality selector: same guard-pass and class definitions as E-0177's 8-draw plain vote, tie rule as coded in `selectlib.py`, no surviving draw counts as unfaithful.
  - A per-candidate CPU cap T_c equal to the measured time of the rebuilt 3000-instance run.
  - All arms stop at the first validated witness, and failed searches are charged.
  - Every witness is validated with `eval_stmt` under the candidate's own semantics.
- **Strongest simple baseline.** The existing generator re-run with 5 new seeds at the same CPU time. This separates structural misses from seed luck. The budget-capped bounded solver is the strongest simple search rival.
- **Stage 1 procedure.**
  - (1a) Rebuild the candidate-only ensemble per distinct candidate with the stored seed expression, and compare the rebuilt `disproved` with the archived one. Any mismatch stops the run for audit.
  - (1b) Run the exact search on every distinct guard-passed candidate, with no label-based eligibility, at a cap of 60 CPU-seconds each.
  - (1c) Only afterwards compare verdicts with the offline grades. A verified witness against a faithful-graded class stops the run for audit before any accuracy is read.
  - (1d) For each theorem and subset, remove the already disproved candidates (existing veto), then additionally every refutable or unresolved candidate not graded faithful. If the faithful class then becomes the selection (optimistic ties) where the current selection is unfaithful, the theorem counts toward the bound. Removing wrong classes can only help the faithful class's plurality share, so this is a valid upper bound.
- **Stage 2 (only if the bound is at least 9).** Run the arms above on the candidates that the existing generator did not refute. Recompute vetoed selections with each witness source. Claude adjudicates changed submissions offline against the stored grades. Disputed grades are resolved by Claude's offline reading, and Codex does not label.
- **Mechanism check.** Per candidate, measure p_A and g under the rebuilt existing ensemble. Predict first-witness recovery as 1−(1−p_A·g)^n with n = ⌊T_c / (CPU time per draw)⌋. Report the mean absolute error of the prediction per arm.
- **Known-answer / sanity tests.**
  - (1) Fixture with explicit assignments: premises hold and the goal holds (not refuted); premises hold and the goal fails (refuted, witness validated); and a premise-inconsistent statement (never refuted, p_A = 0 exactly).
  - (2) matching(M,M) with M outside E is refuted when that instance is supplied.
  - (3) The exact search reports not refutable for every candidate graded faithful and for the 12 fit references. Any refutation of these is a bug and stops the run.
  - (4) A planted candidate with premises cover(E,L,R) and matching(E,M), |M| = 3, and a goal false only when a perfect matching exists: its existing-generator detection rate over the 3000 instances must match the exact count of satisfying instances divided by the instance-space size, within 0.02 (a tolerance no tighter than the 3000-draw sampling noise of about 0.01).

## Metrics
- **Primary (diagnostic).** The optimistic gain bound in theorems of 111, mean over the 5 subsets. Then the paired net faithful-selection gain at 8 draws (Stage 2 only).
- **Secondary.**
  - The number of exact-refutable candidates missed by the existing generator.
  - Unresolved candidates at the cap.
  - Per-arm first-witness recovery of missed candidates, and the share of missed candidates with p_A below 0.01.
  - Signed counts of changed theorems (gain, loss, wrong-to-wrong).
  - Descriptive faithful-selection rates at 8 draws for plain, vetoed-existing, vetoed-union and first-survivor. These are not a C-0326 test.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Replay mismatch, a verified witness against a faithful-graded class, or a failed fixture | infeasible as run; the numbers are not interpreted | none | D: repair and rerun once |
| Bound below 3 (kill row 1) | no generator can favourably change 3 theorems on this panel in the 3×3 universe | C-0327 killed (scoped to this panel and universe) | P: a lever other than witness search |
| Bound from 3 to 8 | the room exists but is smaller than the panel can detect (MDE about 9 theorems); the finite-panel list of affected theorems is the result | unchanged (hold, not falsified) | P: decide whether a larger panel is worth it, or park |
| Bound at least 9, Stage 2 win row met, no kill row met | witness coverage limits selection and premise-conditioned search obtains it | C-0327 promoted | P: ask for `retry_ok` and rerun the veto comparison with the winning source |
| Bound at least 9, Stage 2 kill row met | the extra witnesses do not raise net faithful selection | C-0327 killed | P: a lever other than witness search |
| Bound at least 9, Stage 2 neither row met | imprecise: the interval cannot decide | unchanged | P: report as imprecise, do not park as falsified |

## Budget
- Max GPU-hours: 0
- Max wall-clock: about 3 hours on CPU with 8 workers. The exact search is capped at 60 CPU-seconds per distinct candidate (at most roughly 600 candidates, so at most about 75 minutes), plus rebuild and Stage 2.

## Pseudocode
```
load distinct candidates; fix 5 subsets per theorem (seeds 1..5) before reading any result
for c in candidates:                                   # no label-based eligibility
    ens = instances(frame_c, 3000, "own|"+tid+"|"+kh(key)); sig = signature(c, ens)
    assert counterexample(sig) == archived_disproved[c]  # else stop for audit
    p_A, g, T_c = premise_rate(sig), goal_fail_rate_given_premises(sig), cpu_time_first_witness_run(c)
    exact[c] = exact_search(c, cap=60s)                # refutable / not / unresolved
check exact vs offline grades: any refutation of a faithful-graded or fit-reference class -> stop
for theorem, subset: compute current vetoed selection and the optimistic selection (remove refutable/unresolved non-faithful classes)
bound = mean over subsets of #theorems where current is unfaithful and optimistic is faithful
if bound < 3: report kill row 1 and stop
if bound < 9: report hold and the affected-theorem list; stop
for seed in 1..5, for c in exact-refutable candidates the existing generator missed:
    w_old = existing_generator(c, budget=T_c, seed); w_sol = premise_ordered_solver(c, budget=T_c)
    if solver leaves a decision: w_pre = premise_first(c, budget=T_c, seed)
    validate all witnesses with eval_stmt under c's own semantics
recompute vetoed selections per arm; net_gain = (#unfaithful->faithful) - (#faithful->unfaithful); average over subsets and seeds within theorem
cluster bootstrap over the 29 premise-set clusters; compare predicted and observed recovery 1-(1-p_A*g)^n
```

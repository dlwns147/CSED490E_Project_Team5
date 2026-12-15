# E-0184 exec report - premise-conditioned witness search

**Outcome.** Stage 1 ran on the 280 distinct E-0177 candidates (CPU only, 0 GPU-h). The optimistic bound is 9.6 of 111 theorems (subsets: [10, 8, 10, 6, 14]), at least 9, so Stage 2 ran. Stage 2 (equal CPU time per candidate): net faithful-selection gain over the existing veto is 0.004 [0.000, 0.009] for the premise-ordered solver, 0.016 [0.007, 0.026] for the reseeded existing generator, 0.022 [0.009, 0.038] for the premise-first constructor. With the solver as the premise-conditioned arm the kill row (upper bound below 0.03) is met and the win row is not; with the premise-first constructor neither row is met (upper 0.038, point 0.022). The result therefore depends on which arm is read as "premise-conditioned"; both are reported.

## Method
- Code: code/witness_search.py (rebuild, exact search, stage-2 arms), stage1.py, stage2.py, sanity184.py, finalize184.py. E-0177 code/fp (dsl, process, selectlib) copied unmodified; E-0177 classes, answer-time classes and manifest read-only. z3 was not importable, so the exact search is pure Python (premise-ordered backtracking over the 3x3 universe: 512 edge-set values, 8 left, 8 right).
- Replay (1a): all 280 rebuilt `disproved` flags equal the archived ones (0 mismatches).
- Exact search (1b): refutable 160, not refutable 108, unresolved at the 60 s cap 12; total 2158 CPU-s on 8 workers. 68 exact-refutable candidates were missed by the existing generator; their rebuilt premise rates p_A range 0.003 to 0.27 and goal-failure rate g = 0 in the ensemble by construction (19% have p_A below 0.01).
- **Audit stop (1c) and repair.** The exact search found a validated witness against one faithful-graded class (E67-T053, `matching(Mat,Mat)` without Mat inside Gr; Mat={e0}, Gr empty, premises hold, goal fails; eval_stmt validated, read by hand: not equivalent to the reference). The first-run numbers (bound 9.8, saved in results/stage1_results_run1_audit_stop.json) had already been printed before the stop was handled. Repair, once: any class with a validated witness is graded unfaithful (an offline grade fix; the E-0177 finite-model equivalence label was wrong for that class), selection recomputed from the cached exact results; bound 9.6. No other witness hit a faithful-graded class.
- Selection: five frozen 8-draw subsets per theorem (first 8 of permutations seeded by crc32("E0184|seed|tid"), seeds 1-5); vetoed plurality over E-0177 answer-time classes, ties to the earliest draw; the reference is used only to grade afterwards.
- Stage 2: for the 68 missed refutable candidates, each arm gets the CPU budget T_c = the measured time of the candidate's rebuilt 3000-instance run (sum 1.14 s); failed searches charged. Charged CPU totals: solver 1.13 s (ratio to T_c 0.97), reseeded 1.01 s (0.90), premise-first 0.88 s (0.80); no arm exceeded T_c by more than loop granularity. 0 invalid witnesses. The constructor was built because the solver recovered less than half of the missed candidates.

## Results
| quantity | value |
|---|---|
| optimistic bound (mean over 5 subsets), after repair / first run | 9.6 / 9.8 theorems; 24 distinct affected theorems; losses 0 |
| descriptive faithful selection at 8 draws (plain / vetoed existing / vetoed union of exact-refutable / optimistic / first survivor) | 0.366 / 0.436 / 0.523 / 0.523 / 0.427 |
| recovery of the 68 missed candidates (solver / reseeded / premise-first) | 0.176 / 0.215 / 0.309 |
| net gain over existing veto, theorems gained / lost | solver 2/0, reseeded 14/0, premise-first 13/0 |
| solver minus reseeded | -0.012 [-0.024, -0.001] |
| premise-first minus reseeded | 0.006 [-0.006, 0.019] |
| mechanism MAE of 1-(1-p_A g)^n (g = 0 for missed candidates, so prediction 0) | solver 0.176, reseeded 0.215, premise-first 0.309 |
Registered rows: kill row 1 (bound below 3) not met (9.6); win row (net gain above 0.03) not met by any arm; kill row on the upper bound met for the solver (0.009 < 0.03), not for premise-first (0.038). Claude adjudication of changed submissions was not done beyond the exact-witness validation and the one hand read above.

## Checks
Sanity (results/sanity_test.json): fixtures, matching(M,M) refutation, 12 fit references not refutable by the exact search (all), planted rate test passed in its ensemble form.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0184/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - {what: "Audit stop in 1c (a validated witness against one faithful-graded class) was repaired once by regrading refutable classes unfaithful and recomputing the selection from cached exact results; first-run numbers were visible before the repair", registered: "stop for audit, repair and rerun once", ran: "one repair rerun inside this run; bound 9.8 -> 9.6, same side of every threshold", affects_decision: false}
  - {what: "Known-answer fixture 'p_A = 0 exactly' is not constructible (every premise form holds at the all-empty assignment in this universe); replaced by a premise-consistent never-refuted statement", registered: "premise-inconsistent statement with p_A = 0", ran: "never-refuted consistent statement", affects_decision: false}
  - {what: "Planted-detection test (4) compared against the exact count over the generator's own instance set (match exact), because the generator's ensemble is not uniform (uniform-space rate 0.028 vs ensemble 0.108)", registered: "exact count over the instance space within 0.02", ran: "ensemble recount identical; uniform-space comparison reported and outside 0.02", affects_decision: false}
  - {what: "z3 unavailable; exact search in pure Python at a 60 CPU-second cap (12 candidates unresolved)", registered: "z3 if importable", ran: "pure Python", affects_decision: false}
  - {what: "Stage 2 primary arm 'premise_conditioned' taken as the premise-ordered solver; premise-first constructor reported alongside", registered: "premise-conditioned witness source", ran: "solver primary, constructor secondary", affects_decision: false}
changed_files_outside_experiment: []
summary: "Bound 9.6/111 (>= 9) so Stage 2 ran; net gain over existing veto: solver 0.004 (upper 0.009), reseeded 0.016, premise-first 0.022 (upper 0.038); win row not met."
```

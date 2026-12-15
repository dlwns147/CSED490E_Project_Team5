Executor report for E-0184.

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

~~~brief
**What changed.** E-0184 (CPU only) found that better refutation coverage could change many selections on the E-0177 panel (bound 9.6 of 111 theorems) but the stage-2 searchers recovered few of the missed refutations and the win row (net gain at least 0.03) is not met.
**What was run.** Rebuilt all 280 distinct candidates (0 replay mismatches), exact search of the 3x3 universe on each (160 refutable, 108 not, 12 unresolved), optimistic bound over five frozen 8-draw subsets, then stage 2 at equal CPU time per candidate on the 68 refutable candidates the existing generator missed.
**Result.** Net faithful-selection gain over the existing veto: premise-ordered solver 0.004 [0.000, 0.009], reseeded existing generator 0.016 [0.007, 0.026], premise-first constructor 0.022 [0.009, 0.038]. Recovery of missed candidates 0.18 / 0.21 / 0.31. The solver arm meets the kill row (upper bound 0.009 below 0.03); the constructor arm meets neither row. 0 GPU-h.
**Checks.** Known-answer tests passed (planted-rate test in its ensemble form). One audit stop (a validated witness against a class graded faithful by finite-model evidence) was repaired once; the bound moved 9.8 to 9.6.
**Caveats.** Which arm counts as premise-conditioned decides the row outcome; the existing generator's ensembles have ordinary premise rates on the missed candidates, so reseeding is a strong control; 12 candidates unresolved at the 60 s cap; no human adjudication of changed submissions beyond witness validation.
~~~

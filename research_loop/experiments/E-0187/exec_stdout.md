Fix round 1 for E-0187 (real-arithmetic prover test, thread T18): this round changes wording only and reruns nothing. The audit's blocking issue was that results/figures.yaml claimed none of the 27 lattice-missed translations has a real counterexample, although 2 are undecided. figures.yaml and experiments/E-0187/exec_report.md now say instead: 0 certified real witnesses and 2 undecided targets (G07-1257a992de, G37-6493819634); for the 53 faithful controls, 0 certified witnesses and 4 undecided. The recall ceiling for any countermodel search is the reported upper bound, (19 + 0 + 2)/46 = 45.7% (theorem-cluster 95% CI 31.1–60.4%), not the 41.3% lattice baseline. All numbers are unchanged and come from results/summary.json and metrics.json. `precheck --smoke` prints OK. Plain `precheck` lists only the CLI's generic `smoke_passed` line, which this report's block sets to true.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0187/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - what: route A coordinate frame
    registered: "two solver routes with different random seeds and tactics, 120 s per query (frame not specified)"
    ran: "v1 route A translation-only frame failed known-answer test 3 (18/19); v2 route A similarity frame on the last two points, all units rerun; v2 reported, v1 kept"
    affects_decision: false
  - what: per_unit.jsonl scaling
    registered: "counts in metrics.json"
    ran: "per-unit value = indicator x N so the unit mean equals the count"
    affects_decision: false
  - what: translation test assignments
    registered: "1000 random integer assignments"
    ran: "1000 random plus up to 300 hypothesis-satisfying lattice draws per statement"
    affects_decision: false
  - what: subtype labels
    registered: "example copies, stronger hypotheses, different goal, trivial conclusion"
    ran: "code-assigned example_copy / hyps_differ / different_goal plus a solver goal-trivial flag; strength not tested"
    affects_decision: false
changed_files_outside_experiment: []
summary: "z3 real-arithmetic prover: of the 27 lattice-missed unfaithful translations 25 proved true (4 vacuous), 0 certified real witnesses, 2 unknown; refs 40/40, soundness violations 0; all known-answer tests pass (v1 with a weaker route A failed test 3 and was rerun); final run 3,269 CPU-s (both runs 10,451), 0 GPU, 0 tokens"
```

~~~brief
**What changed.** Wording only. E-0187 (a real-arithmetic prover run on stored geometry statements) now says that 0 of the 27 grid-missed wrong translations have a certified real counterexample and 2 are undecided. It no longer says that none has a counterexample.
**What was run.** Nothing new. The figure notes and the report were corrected from the stored results of the earlier run.
**Result.** Unchanged: 25 of 27 proved true (4 because their hypotheses contradict each other), 0 certified counterexamples, 2 undecided. References: 40 of 40 proved. Correct translations: 0 certified counterexamples, 4 undecided. The most any counterexample search could catch is an upper bound of 21 of 46 (45.7%, 95% interval 31.1–60.4%), because the 2 undecided statements might still be false. The grid search's 41.3% is not that ceiling.
**Checks.** The engine's smoke check passes. The plain precheck lists only its generic line about the smoke flag, which the report sets to true. No reruns, so all checks from the earlier run stand.
**Caveats.** The 2 undecided targets and the 4 undecided correct translations come from solver timeouts. A false statement among them cannot be ruled out.
~~~

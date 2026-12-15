E-0195 (source-guard veto, geometry) ran on CPU: the veto fired on 1 of the 25 lattice-missed wrong-but-true translations (G40-96d88c8479, outside the 6 vacuity-caught cases), vetoed 0 of 40 references and 0 of 53 faithful candidates, and passed 3/3 fixtures; no target was unresolved. The registered kill row (fires + unresolved below 2.5 of 25) is met with 1; the first win row (at least 5 incremental fires) is not. Details, commands and deviations: experiments/E-0195/exec_report.md; numbers: experiments/E-0195/results/metrics.json and summary.json.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0195/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations:
  - what: "secondary units (2 E-0187-undecided targets, 19 lattice-detected, 53 faithful) also run"
    registered: "25 targets and 40 references"
    ran: "25 + 40 registered units plus 74 secondary units and 3 fixtures; secondary units feed only the replay preflight and a faithful-control false-veto count"
    affects_decision: false
  - what: "smoke set"
    registered: "2 cases and 3 fixtures"
    ran: "2 cases, 3 fixtures and REF-G40 (needed so precheck --smoke can evaluate the false-veto rows)"
    affects_decision: false
  - what: "executor-set details not fixed in the prereg"
    registered: "guard extractor from the English source; entailed guards dropped"
    ran: "guards limited to non-degeneracy / ordering rules R1-R5 (triangle, convex, not collinear, strictly between, distinct); guards naming undeclared points dropped as unmapped (3 of 160); entailment checked on route A then B; preflight first-survivor uses E-0187 faithful labels"
    affects_decision: false
  - what: "per_unit.jsonl value scale"
    registered: "count metrics"
    ran: "indicator x N per unit so the unit mean equals the count (E-0187 convention); 0/1 indicator kept on each line"
    affects_decision: false
changed_files_outside_experiment: []
summary: "Guard veto fired on 1/25 targets (1 incremental, 95% CI [0.03, 5.09]), 0/40 false vetoes (CI [0, 3.52]), 3/3 fixtures, 0 unresolved; kill row met; 356 solver CPU-s, 0 tokens."
expect_jobs: []
finalize_command: ""
expect_artifacts: []
```

~~~brief
**What changed.** E-0195 (source-guard veto for geometry translations) ran: the veto catches 1 of the 25 wrong-but-true translations that integer-lattice search misses, and it rejects none of the 40 reference statements.
**What was run.** A rule-based extractor read only the English problem statements and found non-degeneracy guards, such as "triangle ABC" meaning A, B and C are not collinear, or "D strictly between A and B". It was hashed before any veto result existed. For each candidate translation, the z3 real-arithmetic solver checked two things on two solver routes: that the translation's premises have a certified model, and that the premises together with the guards have none. Its catches were compared on the same statements with the countermodel veto alone (lattice counterexample) and the vacuity checks (contradictory hypotheses, or a conclusion that holds without hypotheses).
**Result.** On the 25 targets, the guard veto caught 1 (G40-96d88c8479, which places B between A and D where the source places D between A and B). That case is outside the 6 the vacuity checks already catch. The win row predicted at least 5; the 95% interval is 0.03 to 5.09. The countermodel veto alone caught 0 of the 25 and the vacuity checks 6; vacuity or guard together caught 7. Fires plus unresolved cases came to 1 of 25, under the kill threshold of 2.5, so the kill row is met. False vetoes were 0 of 40 references (interval 0 to 3.52) and 0 of 53 faithful candidates. On the 24 targets it did not catch:
- 14 had a certified model that meets every guard;
- 7 had no usable guard;
- 3 had contradictory premises.

Replay preflight: all 40 theorems have ordered stored draws, and the guard changes the first surviving draw on none of them. The replay detectable-effect size is therefore undefined; the prereg had assumed 14.6 points. Cost: 356 solver CPU-seconds and 366 seconds of measured job time, no GPU, no model tokens. One deterministic run, no seeds.
**Checks.** All 3 planted fixtures passed: the collinear case fires, the consistent control does not, and the entailed distinctness guard is dropped. The smoke run and the smoke precheck passed before the full run. Deviations:
- 74 secondary statements were added for the preflight;
- one reference was added to the smoke set;
- the guard rules were limited by the executor to non-degeneracy and ordering.

None of these changes the decision rows.
**Caveats.** The guard rules are the executor's own choice (5 rules over 40 sources), and wider rules might reach more cases. However, 14 targets already have certified models that meet every stated guard, which caps what any guard of this kind can catch on this panel. The panel is small (25), so the interval on the fire count is wide.
~~~

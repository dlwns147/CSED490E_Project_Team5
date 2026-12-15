```exec-report
status: done
gpu_h_used: 0.4
results_dir: experiments/E-0178/results
sanity_test_passed: false
smoke_passed: true
infeasible: true
deviations:
  - {what: "theorem G38 replaced (reference goal outside the language) before sampler runs", registered: "about 40 hand-written theorems", ran: "40 theorems, G38 swapped; 12 dropped samples charged", affects_decision: false}
  - {what: "Lean stage not run", registered: "stage-2 Lean glue available", ran: "countermodel comparison only", affects_decision: false}
  - {what: "primary comparator changed after audit: unfiltered constructive sampler (ordinary_raw) is now group ordinary; collinearity-filtered sampler kept as secondary ordinary_filtered", registered: "ordinary constructive sampling", ran: "same measured runs, relabelled; no new runs", affects_decision: false}
changed_files_outside_experiment: []
summary: "Infeasible: the registered known-answer condition (ordinary finds <= 5% of planted boundary-only witnesses) fails for the unfiltered comparator (40/40), so the design cannot separate the samplers on an integer grid; descriptive numbers: boundary 0.413, ordinary 0.413 (gap 0.0), filtered 0.370"
```

~~~brief
**What changed.** E-0178 is marked infeasible: unfiltered ordinary sampling finds all planted boundary-only witnesses (40 of 40 runs), so the design cannot separate boundary from ordinary sampling on an integer grid.
**What was run.** Boundary versus ordinary countermodel sampling on 46 real unfaithful geometry translations, 5 seeds x 12 CPU-seconds each; no new runs in this round.
**Result.** Descriptive only: boundary 0.413, unfiltered ordinary 0.413 (gap 0.0), collinearity-filtered ordinary 0.370 (gap +0.043 [0.000, 0.109]); 0 false rejections in 265 runs per sampler.
**Checks.** Known-answer test not passed (registered condition ordinary at most 5% fails, 40/40); the boundary sampler itself and the false-rejection check pass. Deviations unchanged (G38 replaced, Lean not run, comparator relabelled), none decision-affecting.
**Caveats.** 27 of the 46 unfaithful candidates are true statements that no countermodel can refute; a redesign could target a detector for those instead.
~~~

# E-0188 report: closing E-0172's audit gaps with Lean outcomes for discordant submissions

Question: after running Lean on every discordant submission that lacked a result and bounding the rest, does the upper end of the repair-minus-fresh interval stay below +0.07? Yes: the best-case upper end is +0.0098.
Ran (CPU only, no new generation, no GPU): code/audit188.py (from E-0172/code/audit172.py: a surviving discordant submission with no stored proof result is now proved with fl_prove instead of silently counting as zero; a missing result in a discordant unit stops the run; per-submission records and bounds are written). The stored E-0172 traces at the development-locked cap 10,379 tokens, the same 128-theorem paired cluster bootstrap and the same grader/labels as E-0172 fix 1. Code copied from E-0172 (cited): fl.py, fl_prove.py, fl_run.py, grading.py, an172.py, an_equiv.py, wit.py, sanity172.py, teammate d5cb40a unmodified.
Checks: smoke on the prereg's named unit P038, wording A, replicate 3 (results/smoke/, smoke_check.json passes): its fresh submission's lean_ok went from null to true (proved in 4.7 CPU s). Known-answer tests: the planted-0.07-gain test still recovers its gain (results/sanity_test.json, pass true); the sound-only gain recomputed with the stored cache values for all other submissions is -0.0391 (E-0172 fix 1: -0.0391; tolerance 0.001).
Results (results/audit_summary.json, discordant_submissions.json, lean_new.json): 81 of 1,024 units have different submissions (78 distinct statements); 7 surviving discordant statements had no stored Lean result: Lean proved 6 and 1 failed to prove; 0 missing outcomes remain. Lean CPU time 36.8 s (plus 4.7 s in the smoke); about 9 minutes wall per job, almost all of it loading the 6,144 stored draws. Labels unchanged: 57 sound faithful, 1 refuted by an exact witness, 20 unresolved (counted both ways).
| labelling | fresh success | repair success | gain | 95% interval |
|---|---|---|---|---|
| current labels | 0.345 | 0.305 | -0.040 | [-0.056, -0.025] |
| sound only | 0.331 | 0.292 | -0.039 | [-0.054, -0.024] |
| unresolved as faithful | 0.369 | 0.319 | -0.050 | [-0.066, -0.033] |
| repair best case | 0.331 | 0.319 | -0.012 | [-0.032, +0.010] |
| repair worst case | 0.369 | 0.292 | -0.077 | [-0.102, -0.055] |
Tokens: mean tokens per unit at the locked cap, fresh 8,090 and repair 8,239 (unchanged). Before this run the best-case upper end was +0.003 with 7 outcomes silently zero; after it is +0.0098, still far below +0.07 (the arithmetic bound in the prereg: at most 7 missing outcomes move the mean by at most 0.014).
Prediction rows: gain_ci_high_repair_best_case = 0.0098 (below 0.07: met); n_missing_lean_outcomes_after_run = 0 (below 0.5: met). Decision-rule outcome: the best-case upper end is below 0.07, so repair cannot be shown worthwhile in this family (C-0315 to refuted after audit endorsement).
Gaps: the matched-cost frontier gain was not recomputed under each labelling (the current-label value, -0.087, stands); the 20 unresolved labels are not proved equivalent or not; one synthetic family. Failed first attempts of the jobs 'smoke' and 'audit' (a missing constant in the copied script) are superseded by the later rc-0 jobs of the same names; cancelled duplicates 'smoke2' and 'audit2' recorded rc 0. No results/raw symlinks.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0188/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations: []
changed_files_outside_experiment: []
summary: "7 discordant survivors lacked Lean results (6 proved, 1 not); 0 missing remain; repair-minus-fresh gain best case -0.012 [-0.032, +0.010], upper end below 0.07; Lean CPU 36.8 s"
```

~~~brief
**What changed.** The seven discordant E-0172 submissions that had no Lean result now have one (6 proved, 1 not), and the repair-minus-fresh gain is bounded without silent zeros: even in repair's best case the upper interval end is +0.010, far below +0.07.
**What was run.** CPU only, no generation: Lean on the missing submissions (36.8 CPU seconds), then the gain and its theorem-clustered interval under four labelings at the locked cap of 10,379 tokens.
**Result.** Gain: current labels -0.040, sound only -0.039, unresolved as faithful -0.050, repair best case -0.012 [-0.032, +0.010], repair worst case -0.077. Mean tokens per unit: fresh 8,090, repair 8,239. Missing outcomes after the run: 0. Both prediction rows are met.
**Checks.** Smoke on P038 wording A replicate 3 (lean_ok null became true), planted-gain test and the -0.039 reproduction pass; smoke check file passes.
**Caveats.** 20 labels stay unresolved (counted both ways); frontier gain not recomputed per labelling; one synthetic family.
~~~

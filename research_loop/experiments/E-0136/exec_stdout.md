Audit fix for E-0136 done, with no new generation (0 GPU-h). The blocking issue was that development-bank intervals were exported under the fresh-bank prediction keys, so dU_RG1_minus_RESTART_hi95 = -0.2276 would have fired C-0237's kill. Now all development values live under `dev_*` names (dev RG1 - RESTART -1.455 [-2.633, -0.228]; dev B_G +1.117 [-0.697, 3.038]; dev frontier margin +1.569 [0.098, 2.549] with 10,000 resamples), plus `stage0_screen_rejected = 1` and `stage0_fresh_endpoints_executed = 0`. The six registered keys are not absent, because the engine's precheck rejects a metrics file without them. They hold a no-information sentinel interval (lo95 = -1000, hi95 = +1000), which meets no win or kill threshold. The result is a screening rejection (a resource decision), not a falsification.

Other fixes: the loader fails loudly on duplicate keys, a missing label or confidence value, and unequal seed sets; the oracle payoff and MDE projection are labelled descriptive and unvalidated; provenance states one failed Stage 0 run and successful reruns. Code replaced via `rg1_replay.py.new` then `mv`; stage-0 job rerun under the same name `nlp_e0136_stage0`; precheck passes.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0136/results
sanity_test_passed: true
infeasible: false
deviations: ["stopped after Stage 0 per decision rule: no fresh generation, no lane script, dry run (sanity 6) not run", "development values under dev_* names; the six registered prediction keys carry a no-information sentinel interval (+-1000) because the precheck requires them, fresh endpoints not executed", "panel, B_G, frontier margin and variance-component estimator defined by the executor; B_G gate includes never-submitted attempts; MDE projection unvalidated", "stage 0 job: 1 failed run then successful reruns under the same name"]
changed_files_outside_experiment: []
summary: "Metrics fixed: dev_* names only plus stage0_screen_rejected=1; registered keys hold neutral sentinels; dev RG1-RESTART -1.455 [-2.633,-0.228]; screening rejection, not falsification; precheck passes"
```

~~~brief
**What changed.** The E-0136 metrics file no longer puts stored-bank (development) results under the fresh-bank decision keys, so the screening result cannot be read as a kill of C-0237 (the reminder-gated method).
**What was run.** The CPU-only Stage 0 replay was rerun with development-only metric names, an explicit screening-rejection flag, a stricter data loader and a 10,000-resample frontier bootstrap; no generation.
**Result.** Unchanged: RG1 minus RESTART is -1.455 utility units [-2.633, -0.228] on the 170-problem E-0107 bank, perfect-selector payoff +1.117 [-0.697, 3.038], frontier margin +1.569 accuracy points [0.098, 2.549].
**Checks.** All Stage 0 sanity tests pass; the engine precheck passes. The six registered keys must exist for the precheck, so they hold a no-information sentinel interval (-1000 to +1000) that triggers no win or kill row. This is a screening rejection (resource decision), not a falsification.
**Caveats.** The oracle payoff and the MDE projection are descriptive and unvalidated (the gate includes never-submitters; the variance estimator shares second-attempt seeds); one failed and several successful Stage 0 runs are recorded.
~~~

E-0112 audit round 0 repairs: status corrected to an exploratory screen (the power gate recorded infeasible), the dry/full record difference explained, provenance artifacts added, and bounds computed for the 61 jointly unparsed answers. No new generation. Details: experiments/E-0112/exec_report.md.

```exec-report
status: done
gpu_h_used: 1.446
results_dir: experiments/E-0112/results
sanity_test_passed: true
infeasible: false
deviations: ["pre-run power gate recorded infeasible; run kept as an exploratory large-effect screen, no claim status may move", "full run regenerated the 10 dry-run requests (staged files invisible to Path.exists inside the Slurm wrapper); analysed rows are all from the full run", "Slurm RTXPro6000 (1 GPU) instead of 4 gpu-server lanes", "32 all-capped problems (not 31)", "FORCE16 seed = CAP32 seed", "RESTART valued from reused E-0102 attempts", "original executor agent finished generation and analysis; this repair round done by the main session"]
changed_files_outside_experiment: []
summary: "As graded: CAP32 - CAP16 dA +7.7 pts, dU -1.76 [-6.71,+4.11]; FORCE16 dU -4.78 [-6.41,-2.97]. Upper bound with the 61 jointly unparsed answers counted correct: CAP32 dU +6.03, FORCE16 dU +8.28 [+2.04,+15.54] -> decision sensitive to unresolved answers; exploratory only (power gate failed)"
```

~~~brief
**What changed.** The capped-attempt experiment on Qwen3-4B is now correctly labelled exploratory: its pre-run power check had failed but generation went ahead. Its conclusion turns out to depend on 61 answers that no parser can read.
**What was run.** No new generation. The bookkeeping was repaired. Ten trial requests had been silently regenerated in the full run, and all analysed data come from the full run. Checksums for all 409 raw outputs, the grading code and the model files were added. Utility was then recomputed with the 61 unreadable answers counted all wrong and all right.
**Result.** As graded, continuing a capped attempt to 32,000 tokens gains 7.7 accuracy points but loses utility (−1.8), and forcing an answer loses utility (−4.8). If all 61 unreadable answers were correct, both would win clearly (+6.0 and +8.3).
**Checks.** The model files were confirmed identical to the earlier run before generation; all execution checks passed.
**Caveats.** Treat the numbers as a screen only. The next step is to check whether those 61 answers state valid constructions in an unparseable format.
~~~

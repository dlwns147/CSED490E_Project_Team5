E-0107 audit repair (gold provenance): the answer key is now checked against an independent public source instead of our own generations. No new generation. Details: experiments/E-0107/exec_report.md.

```exec-report
status: done
gpu_h_used: 2.87
results_dir: experiments/E-0107/results
sanity_test_passed: true
infeasible: false
deviations: ["K=3 identifies only tau2+zeta1 and zeta2-zeta1; K=6 MDE is an interval", "ASC-2 reference definition", "capped-run input tokens = prompts of the first n_requests logged requests", "gpu-server GPU 0 instead of 2-5", "lane rc 255 = ssh transport; rc = lane exit 0", "raw logs symlinked to nlp_data/rloop_raw/E-0107", "audit round 1: registered sensitivity recode, refit bootstraps, paired slope interval", "audit round 2: grouped folds; adjudicated disagreement audit", "audit round 3: gold provenance from the independent public Project Euler answer list (170/170 match); generated-attempt gold check dropped", "one audit script ran on a Slurm RTXPro6000 allocation (CPU work, 42 s)"]
changed_files_outside_experiment: []
summary: "Gold provenance: 170/170 answer-key entries equal the independent public answer list (0 conflicts, 0 unresolved), so the best/worst-case bound equals the graded contrast: C-0146(16k) - RESTART dU -1.75 [-3.00,-0.61], not admitted"
```

~~~brief
**What changed.** The answer key used to grade the 510 Euler attempts is now confirmed against an independent public source: all 170 answers equal the community Project Euler answer list, with no conflicts.
**What was run.** No new generation; a comparison of the grader's answer key with the public answer list (the MathArena copy of the newest problems withholds its answers, so it could not serve), and a worst/best-case recomputation of the policy contrast for any problem whose answer could not be confirmed (none).
**Result.** Unchanged: cutting at 16,000 tokens and restarting is worse than restarting after an unsubmitted end (utility −1.75, interval −3.0 to −0.6).
**Checks.** The earlier gold check that leaned on our own model's answers was circular and has been dropped.
**Caveats.** The public list is a community compilation, not the official site; it is independent of our runs.
~~~

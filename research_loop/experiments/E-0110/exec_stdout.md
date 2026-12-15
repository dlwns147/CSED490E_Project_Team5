E-0110 audit round 1 repairs: the artifact-free accuracy interpretation is withdrawn (accuracy and utility kept as benchmark-label summaries), the fully charged shortest-of-3 comparator now replaces short1@4 in metrics.json and the main table (cancellation kept as a separate conditional replay), and C-0134 is marked unresolved in every artifact. Earlier (round 0): fully charged shortest-of-3 comparator and a separate cancellation replay, a corrected frontier statement, a mechanism partition with a label audit of all 34 consequential disagreements, and C-0134 set to unresolved. No new generation. Details: experiments/E-0110/exec_report.md.

```exec-report
status: done
gpu_h_used: 1.78
results_dir: experiments/E-0110/results
sanity_test_passed: true
infeasible: false
deviations: ["K=3 (seed 214 skipped by the budget rule); comparator is shortest-of-3", "Slurm RTXPro6000 instead of gpu-server", "executor agent stopped on a usage limit; analysis and audits finished by the main session", "two kat attempts failed on the environment before passing reruns"]
changed_files_outside_experiment: []
summary: "Stop rate G-T +0.010 [-0.005,+0.027] (C-0133 kill). Accuracy gain +1.45 pts = +0.24 from agreement + 1.21 from fallback selection (G rejects schema-invalid answers); 34 consequential disagreements checked for benchmark-label consistency only (specification validity not established; artifact-free interpretation withdrawn). Shortest-of-3 fully charged: 74.6%, 15.64 ktok, U 66.8; no arm Pareto-dominates ASC2_G. C-0134 unresolved (identity, not validity, established)."
```

~~~brief
**What changed.** The small accuracy gain of the canonical reader (+1.45 points) does not come from more agreement between attempts. It comes from choosing among attempts: the reader rejects answers that do not fit the problem's required format (for example "impossible", or a bare grid without the array environment), so the fallback lands on a properly formed construction.
**What was run.** No new generation. The analysis was split into rotations where the stop decision changed versus where only the chosen answer changed. All 34 cases where the two readers' final answers were graded differently were checked by hand against the problem statements. The shortest-of-three comparator was recomputed with every attempt charged in full.
**Result.** Agreement accounts for +0.24 points and answer choice for +1.21 points. The 34 cases follow the benchmark checker; whether each chosen answer is a valid construction was not checked independently, so the gain is a benchmark-label figure only. Fully charged, shortest-of-three scores 74.6% at 15.6k tokens; one attempt remains best on utility (72.1% at 5.2k tokens). No method beats the canonical-reader ASC-2 on both accuracy and tokens.
**Checks.** Each of the 34 hand-checked cases has a recorded note.
**Caveats.** Whether the remaining split answers are valid constructions was not checked, so that question stays open.
~~~

E-0125 audit round 1: the presentation is corrected. The audit read page and figure versions drawn before the round-0 metrics fix. The engine has since redrawn them from the repaired metrics.json:
- `poc.md` now reads "not met [win] — cascade_gain_U_point (cascade_b16 vs one120_48) = -9.677, predicted > 0.0".
- `figures/prediction-2.svg` now reads "cascade_gain_U_point (higher is predicted) … predicted threshold 0 … prediction NOT met".

Both win rows show as not met, and neither says "no data". The zero-reference repair is now also in the code (`code/pcasc.py` metrics block), so a regeneration keeps it. No GPU run. The results are unchanged:
- token change at 16k +14.35 ktok, upper bound +15.64;
- ΔU −9.68;
- kill row met.

```exec-report
status: done
gpu_h_used: 0.45
results_dir: experiments/E-0125/results
sanity_test_passed: true
infeasible: false
deviations: ["planted-effect test re-planted twice before any GPU run (first plants fired 0.745/0.725 < 0.8); earlier outputs kept", "first GPU job failed on a dropped BASE definition (0.172 GPU-h) and was rerun", "one-item attempt reused as a real attempt (same seed/prompt/cap)", "second job's rloop wrapper died when detached, so its measured row is missing; its ~0.28 GPU-h is estimated from the Slurm log", "metrics.json and code carry the zero-reference rival group one120_48 for the two difference metrics"]
changed_files_outside_experiment: []
summary: "Cascade 20b->120b does not save tokens: at b_s=16k +14.35 ktok [ub +15.64], dU -9.68, accuracy -2.5 pts; kill row met at every cap (min lb +7.68); 20b completes by 16k on 11.7%; presentation now shows both win rows not met with the frozen directions"
```

~~~brief
**What changed.** Only the presentation of the cascade result was fixed. The results page and chart now show the utility target ("above 0") against the observed −9.7 as not met, instead of "no data".
**What was run.** No new generation; the code that writes the result file now always includes the reference value the charts need.
**Result.** Unchanged. Running gpt-oss-20b first and handing off to 120b costs 14,000 more tokens per proof problem than one 120b attempt, because the small model finishes by 16,000 tokens only 12% of the time.
**Checks.** The redrawn page and chart were read back and match the preregistered directions.
**Caveats.** Part of the GPU time (about 0.28 hours) is estimated from the Slurm log because its job record was lost.
~~~

No crash in the delivered run. The flagged job is the first full rerun after the top-5 fix, which stopped on its own over-strict assertion that every token list has five entries (0.21% have fewer). The assertion was relaxed (all available entries are used where fewer than five exist; listed as a deviation) and the next full run, recorded in jobs.jsonl after it, finished with rc 0. Every reported number comes from that successful run. Report follows.

Audit fix for E-0123 done. The blocking issue was that confidence averaged all stored logprobs per token, while raw lists have six entries for 58,320 of 5,252,168 tokens (chosen token appended) and fewer than five for 11,031 tokens. Confidence now uses the five largest finite values per token (all available values for the 0.21% of tokens with fewer than five). A known-answer fixture set (six-entry, unsorted, two-token, four-entry) passes. Confidence results, metrics.json and the figure were regenerated (CPU, 0 GPU-h). Pair rates and adjusted intervals are unchanged to three decimals, so no prediction row changes: r_conf_prefix 0.419 [0.274, 0.581] (landmark, 31 problems), terminal 0.650 [0.425, 0.850] (submitted) and 0.726 [0.548, 0.871] (landmark), r_stage 0.846 [0.538, 1.000], r_calls 0.438 [0.238, 0.650]. Details: experiments/E-0123/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0123/results
sanity_test_passed: true
infeasible: false
deviations: ["decision effects for the precision check set by executor (0.20 stage, 0.10 conf and calls)", "planted-label sims use 1,500 bootstrap resamples", "tokens with fewer than 5 stored logprobs (0.21%) use all available entries", "extra descriptive cuts (tertile matched, submitted_active_pairs)"]
changed_files_outside_experiment: []
summary: "Top-5 confidence fix applied and rerun; rates unchanged: prefix conf 0.419 [0.274,0.581], terminal 0.650 [0.425,0.850], stage 0.846 [0.538,1.000], calls 0.438 [0.238,0.650]; all imprecise, no prediction row met"
```

~~~brief
**What changed.** The audit found that E-0123 confidence averaged six-entry logprob lists instead of the top five; this is fixed and rerun, and the pair rates did not change (prefix confidence 0.419 [0.274, 0.581]).
**What was run.** The same CPU-only within-problem pair analysis of the 510 E-0107 Euler attempts, now with confidence from the five largest logprobs per token, a known-answer fixture, and regenerated metrics and figure.
**Result.** Reminders 0.846 [0.538, 1.000]; calls 0.438 [0.238, 0.650]; prefix confidence 0.419 [0.274, 0.581] on 62 landmark pairs; terminal confidence 0.650 [0.425, 0.850] on submitted pairs and 0.726 [0.548, 0.871] on landmark pairs. No win or kill row is met, same as before.
**Checks.** Fixtures pass; join matches 510 of 510 attempts; ONE 50.98%; planted coverage 99% and 98%. Deviation: 0.21% of tokens have fewer than five stored logprobs and use all available entries.
**Caveats.** Only 20 to 31 problems contribute pairs, so every endpoint is imprecise; one bank, three seeds.
~~~

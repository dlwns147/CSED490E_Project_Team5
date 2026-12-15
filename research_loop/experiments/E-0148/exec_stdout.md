E-0148 ran offline on CPU over the 512 stored Qwen3-4B base attempts (16 MathConstruct problems, seeds 105-136). Of 512 attempts, 198 published an answer (finish reason stop with closed thinking and a non-empty \boxed{}); 314 hit the 16,384-token cap. Data checks passed (512 files, one configuration fingerprint, F_pub recomputed from text equals stored F_pub for all 512). The known-answer test passed. The primary lift is +0.017 with 95% interval [-0.029, +0.059] over 7 problems (6 or more needed), below the 0.10 threshold.

Results (all from results/analysis.json, results/attempts.jsonl):
- Primary precision lift (validated reader, plurality formed in the other fold, problem-clustered bootstrap, 10,000 resamples, seed 0): +0.017 [-0.029, +0.059], 7 problems with at least one match; the other 9 problems have no match in either direction (no repeated answer across folds).
- Secondary: original reader gives identical +0.017 [-0.029, +0.059]; requiring plurality count of at least 2 gives +0.037 [+0.007, +0.070] over 6 problems.
- Per-problem lift (primary): 0.0 (3 problems), +0.077, +0.100, +0.042, -0.100; the rest undefined (no match).
- Repeats: 7 of 16 problems have a repeated answer among published answers (max repeat count 18 on jbmo-shortlist-2021-c5__g6); 9 problems have all-distinct or no published answers. 64 of 198 scored published attempts are rewarded (match the other fold's plurality).
- Pooled attempt level (not problem-adjusted, so confounded by problem mix): matched 64 attempts, accuracy 0.703, mean 10,704 generated tokens, mean token logprob -0.232; unmatched published 134 attempts, accuracy 0.306, 12,921 tokens, logprob -0.233. All published: 86/198 correct (0.434), 12,204 mean tokens (all attempts 14,767).
- Within-problem structure: correctness is nearly constant within problems (e.g. 26/27, 24/26, 27/30 correct on three problems; 0 correct on nine), so within-problem lift has little room.
- Known-answer test: planted agreement (modal answer declared correct) lift +0.318 over 7 problems; 300 within-problem-and-fold label permutations: mean lift +0.002 (sd 0.023).
- Audit: 19 published answers have no parse under the validated reader (none disputed between readers: correct_valid equals correct_orig everywhere). I read all 19: they are ellipsis sequences ("1, 2, 3, \ldots, 256", "2, -2, \dots, 2"), partial lists, or a truncated 200-character string; none is a complete explicit construction, and all are graded wrong by both readers.

Decision-table reading (factual): upper bound 0.059 is below 0.10 -> row "no material lift on these problems". The 7-problem set is smaller than the 10-problem working assumption (minimum detectable lift was about 0.27); no population claim follows.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0148/results
sanity_test_passed: true
smoke_passed: true
infeasible: false
deviations: []
changed_files_outside_experiment: []
summary: "precision_lift (plurality_match) = +0.017 [-0.029, +0.059] over 7 problems (single base run, seeds 105-136); known-answer planted +0.318, permuted +0.002; 0 GPU-h"
```

~~~brief
**What changed.** E-0148 (cross-seed plurality diagnostic) ran: matching the other seed-fold's plurality gave a problem-averaged precision lift of +0.017 [-0.029, +0.059] over 7 problems.
**What was run.** An offline CPU analysis of the 512 stored Qwen3-4B attempts on 16 MathConstruct problems (seeds 105-136). For each problem, the plurality answer of published attempts in one seed half was compared with published attempts in the other half; lift is the correctness of matching answers minus the mean correctness of all published answers in that half, averaged over both directions and over problems, with a problem-clustered bootstrap.
**Result.** Predicted lift above 0.10; observed +0.017 (upper bound 0.059). Secondary: requiring a plurality count of at least 2 gives +0.037 [+0.007, +0.070] over 6 problems. 198 of 512 attempts published (86 correct); 64 were rewarded. Pooled, rewarded attempts were 70% correct at 10.7k tokens versus 31% at 12.9k for other published ones, but that gap comes from which problems repeat answers, not from within-problem signal; mean token logprob was the same (-0.232 vs -0.233).
**Checks.** Known-answer test passed (planted +0.318, permuted +0.002 with sd 0.023). 512 files, one configuration fingerprint, publication flag reproduced for all 512. 19 unparsed answers audited by hand: all incomplete ellipsis or truncated strings, graded wrong. No deviations; 0 GPU-hours.
**Caveats.** Only 7 problems have a match, correctness is almost constant within most problems, and the study could only detect lifts of about 0.27 or more by the prereg's own estimate, so the result is a small-sample statement about this selected problem set.
~~~

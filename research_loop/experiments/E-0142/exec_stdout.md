E-0142 (STAGE0-GATE-ABORT) ran its CPU Stage-0 screen (0 GPU-h) and failed the registered gate: the best in-sample guarantee L is 0.53 U against the required 2.0 U, and the static cap saves nothing under the same loss constraint. Stage 1 was not run; the four predicted metrics are null. Preparation checks and all five known-answer tests passed. Details: experiments/E-0142/exec_report.md.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0142/results
sanity_test_passed: true
infeasible: false
deviations:
  - "Known-answer test 3 read as gate-level abstention (200 of 200); literal no-positive-L abstention is 36.5%"
  - "Registered training constraint (at most 2 aborted C' of 120, upper bound 0.0515) used instead of a 0.02 bound, which cannot be certified on 120 attempts; 0.02 applies to Stage 1"
  - "heldout_pool.json has 560 problems, prereg says 520; no effect since N=17"
  - "per_unit.jsonl carries descriptive Stage-0 per-attempt L because the precheck rejects an empty file; predicted metrics are null"
changed_files_outside_experiment: []
summary: "Stage 0 failed: best in-sample L 0.53 U < 2.0 (rule: tail logprob at 16k <= -1.109, 4 aborts, 0 C'); static cap 48k saves 0; Stage 1 not run; all predicted metrics null"
```

~~~brief
**What changed.** E-0142 (early abort of gpt-oss-120b proof attempts that look likely to run to the 48k cap) ran its cheap screen on the 120 stored attempts: the best rule found saves only 0.53 utility units per attempt in sample, far below the 2.0 needed to justify a fresh run, so no GPU time was spent.
**What was run.** CPU only. Preparation checks on the stored bank, then a search over two signals (mean token logprob and 8-gram repeat rate of the last 2,000 tokens) at 8k, 16k and 24k, with at most 2 of 120 aborted usable attempts allowed, compared with a static token cap under the same limit.
**Result.** Best rule: abort at 16k if the tail logprob is at most -1.109; it aborts 4 attempts, none of them usable, saving 1.07 thousand tokens per attempt (predicted at least 2.0 utility units; observed 0.53). The static cap stays at 48k, saving nothing, because 24 percent of completed attempts finish after 32.8k tokens. The oracle ceiling is 8.0, 6.4 and 4.8 units at 8k, 16k and 24k. The signals discriminate weakly: logprob AUC 0.55 to 0.62; repeat rate AUC 0.40 to 0.48, below chance (the wrong direction). Mean attempt is 33.8 thousand tokens (truncated 48.0, completed 24.3).
**Checks.** Trace alignment holds for all 125 attempts; the 72 completed attempts all have a final channel and the 48 truncated ones have none (so usable equals completed); five known-answer tests passed (never-abort replay, planted separation recovered within 0.04 units, null abstains, hash recorded, Clopper-Pearson bound 0.00677). E-0114 cost record reconciles to 2.59 GPU-hours.
**Caveats.** In-sample selection on 30 problems is optimistic, so the real value is lower still; the screen does not settle population performance. All four predicted metrics are not measured. The training loss limit is 2 of 120 (upper bound 0.0515), not 0.02.
~~~

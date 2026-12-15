E-0138 fix 1 is done: the pair-policy and mixture variance decompositions were rewritten with disjoint-half covariances and the law of total variance, validated through the production code, and design.json, metrics.json and exec_report.md were regenerated (CPU jobs nlp_e0138_smoke, nlp_e0138_full, census_packet; 0 GPU-h; precheck OK). Details are in the "FIX 1" section of experiments/E-0138/exec_report.md.

Changes: for the primary comparator (one high attempt at 48k) at one high and two medium attempts, s_D 46.5 to 46.3, n_required 4,235 to 4,200 at effect 0 and 1,013 to 1,004 at +2.09, router ceiling 6.59 to 6.41 utility units. Mixture comparator s_D 34.2 to 38.8, n_required 2,293 to 2,951 (effect 0). Restart@32k router ceiling 3.97 to 4.59 (now above 4); shortest-of-two 7.80 to 8.51. No cell is affordable at effect 0 (unchanged); cells affordable at +2.09 fell from 10 to 8 (the mixture now only at (2,4) and (4,4)).

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0138/results
sanity_test_passed: true
infeasible: false
deviations:
  - "Stage-0 literal gate failed: parser counts were 43 (old) and 44 (repaired), not 44 and 45; execution continued; population corrected to rounds 0-3; recorded as a deviation, not a pass"
  - "Census mixes 35 binary E-0124 audit labels with 97 new four-category labels; labels are not adjudicated truth"
  - "Blind reader invocations ran as in-session agents, not jobs; recorded in results/ledger_census.json; census packet rebuilt through rloop job with identical output"
  - "pforce functions imported read-only rather than copied; sigma_b2 now by registered split-pair disjoint-half covariance"
  - "Cost projections reported with both comparator-own tokens and prereg token means"
changed_files_outside_experiment: []
summary: "Fixed pair-policy and mixture variance; validated by known-answer simulation through production code (all components within 19%); C0 s_D 46.3, n_required 4,200 / 1,004; router H 6.41 vs C0; affordability at effect 0 still none"
```

~~~brief
**What changed.** The audit found two errors in how the variance of the two-attempt policies and of the matched-token mixture was computed; both are fixed and the tables regenerated. The headline answer is unchanged: the registered noninferiority test needs about 4,200 problems at a true effect of 0 against one high-effort attempt, far above the 560-problem pool.
**What was run.** CPU only. The between-problem variance is now estimated from covariances between disjoint halves of the attempts (the registered split-pair procedure), the mixture variance includes the random policy choice and is kept separate from the estimation variance of its mean, and a simulation with known components through the actual code checked every policy type.
**Result.** Against one high attempt: contrast standard deviation 46.3 utility units (was 46.5), required problems 4,200 at effect 0 (was 4,235) and 1,004 at +2.09 (was 1,013), router ceiling 6.41 (was 6.59). Mixture: standard deviation 38.8 (was 34.2), required problems 2,951 (was 2,293). Restart at 32k thousand tokens: router ceiling 4.59 (was 3.97, now above 4). No design is affordable at effect 0; designs affordable at +2.09 fell from 10 to 8 and all use weaker comparators.
**Checks.** Simulated components were recovered within 19 percent for restart, shortest-of-two, single attempt and mixture (the old estimator was off by up to 64 percent). The stage-0 gate did not literally pass (43 and 44 accepted instead of 44 and 45); this is recorded as a deviation.
**Caveats.** Census labels mix 35 binary earlier labels with 97 four-category labels and are not adjudicated truth; the census contrast (-0.41, interval -9.6 to +7.6) stays imprecise. The reader agents are recorded in a ledger file, not as jobs.
~~~

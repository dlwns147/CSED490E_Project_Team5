# E-0152 fix 1: registered analysis made primary

E-0152 (routing headroom among math solving modes, gpt-oss-20b, no new GPU runs in this fix) is now reported as registered: boxed-only scoring and the registered supported-cost-bracket comparator. The registered matched-gain comparison cannot be formed, because on the development split one arm dominates the hull on each benchmark (code_forced on Euler, code_allowed on AIME), so no cost bracket of frozen policy points exists. The run is therefore reported as `infeasible: true` for the headroom estimand. metrics.json and per_unit.jsonl carry the registered values: gain and bound are null, per-mode accuracy and tokens are boxed-only.

## What changed from the first hand-off
- results/rows_*.jsonl restored to boxed-only scores (the original `correct`/`pred`). The 41 bare-number final messages (31 on eval) are scored missing again.
- Primary analysis (results/analysis_full.json, run with strict bracket): gain, bound, gain-vs-eval-hull, comparator values are null; supported fraction 0.0 on both benchmarks and pooled. No decision row can be evaluated.
- Descriptive extras only (not in metrics.json or any decision row), each in its own folder:
  - results/extras_relaxed_boxed_only/analysis_full.json: relaxed comparator (zero-token abstain point, flat above top vertex), boxed-only scores: pooled selector gain +4.1 points [-0.2, +10.0], optimistic bound +8.4 [+5.0, +15.6].
  - results/extras_rescored_bare_number/ (rows_*.jsonl and analysis_full.json): relaxed comparator plus bare-number answers accepted (39 of 41 correct): pooled gain +1.0 [-2.8, +6.8], bound +4.1 [+1.7, +11.2].
- Code: e0152_common.parse_answer is boxed-only again; fixtures 19/19 pass (bare-number final now asserted as not scored); e0152_report.py takes E0152_TAG / E0152_ROWS for the extras. precheck prints only the "new code smoke" reminder (smoke_passed: true below).

## Per-mode table (boxed-only, registered scoring; evaluation, 3 seeds; results/analysis_full.json arm_table_eval)
| benchmark | arm | accuracy | charged tokens | calls | hit 8,192 cap | no boxed final |
|---|---|---|---|---|---|---|
| Euler (n=50) | text_medium | 0.000 | 8110 | 0 | 0.93 | 0.95 |
| Euler | text_high | 0.000 | 8192 | 0 | 1.00 | 1.00 |
| Euler | code_allowed | 0.013 | 8432 | 11.0 | 0.85 | 0.97 |
| Euler | code_forced | 0.053 | 8363 | 10.2 | 0.83 | 0.93 |
| AIME (n=50) | text_medium | 0.720 | 4231 | 0 | 0.24 | 0.26 |
| AIME | text_high | 0.327 | 6840 | 0 | 0.63 | 0.67 |
| AIME | code_allowed | 0.807 | 3091 | 4.9 | 0.07 | 0.19 |
| AIME | code_forced | 0.927 | 2987 | 4.3 | 0.05 | 0.07 |
Pooled accuracy per seed (metrics.json): text_medium 0.35/0.34/0.39; text_high 0.17/0.16/0.16; code_allowed 0.40/0.42/0.41; code_forced 0.47/0.51/0.49. With bare-number rescoring code_allowed AIME rises to 0.907 and text arms by 1-4 points (extras folder). Cross-fitted selector point (no comparator needed): pooled accuracy 0.460 at 5515 tokens; same-seed oracle at the primary budget: Euler 0.053 at 7846 tokens, AIME 0.96 at 2342 tokens (hindsight, not a selector). Tool status, logprob summaries and failure shares: analysis_full.json; audit sample: audit_sample_blinded.json.

## Why infeasible
Registered design: "require a supported cost bracket" of frozen benchmark-specific policy points. Development hull per benchmark has one vertex, so the registered comparison (selector gain over the frozen mixture at matched cost, and the optimistic bound minus comparator) is undefined for every resample. Exact fix to make it runnable: pre-register a comparator family that always has a bracket, for example the zero-token abstain policy as a frozen policy point (the relaxed version in the extras), or freeze mixtures over all arms rather than the hull, and a development set where no arm dominates; or use matched-cost against a range of budgets where two hull vertices exist.

## Deviations
All remaining deviations have affects_decision false (they feed no decision row): rerun of pre phase after a prompt KeyError; relaxed comparator and bare-number rescoring kept only as labelled descriptive extras; bound slope detail; adapted MathArena instruction (AgentMath, SymCode, arXiv:2410.03524 and the full MathArena agent arXiv:2505.23281 not measured); dev subsets of 40+40 clusters. GPU use unchanged: 0.97 GPU-h (jobs.jsonl); no new GPU job.

```exec-report
status: done
gpu_h_used: 0.97
results_dir: experiments/E-0152/results
sanity_test_passed: true
smoke_passed: true
infeasible: true
deviations:
  - {what: "first smoke/dry run failed (prompt template KeyError) and was rerun", registered: "one smoke and one dry run", ran: "two pre phases, first discarded", affects_decision: false}
  - {what: "relaxed comparator (zero-token abstain point, flat above top vertex) kept only as descriptive extra in results/extras_*; registered comparator unsupported because one arm dominates the dev hull per benchmark", registered: "supported cost bracket required", ran: "registered strict analysis primary (gain and bound null); relaxed analyses separate files", affects_decision: false}
  - {what: "bare-number final messages rescored only as descriptive extra (results/extras_rescored_bare_number)", registered: "boxed final answer only", ran: "primary rows boxed-only", affects_decision: false}
  - {what: "MathArena code-agent protocol only adapted (Python, 20 calls, 8192 cap); AgentMath, SymCode, 2410.03524 unmeasured", registered: "include if feasible", ran: "adapted instruction as code_forced arm", affects_decision: false}
changed_files_outside_experiment: []
summary: "registered matched-gain comparison unsupported (one arm dominates the development hull on each benchmark): gain and bound null; per-mode boxed-only accuracy pooled 0.35-0.39 text medium, 0.16-0.17 text high, 0.40-0.42 code allowed, 0.47-0.51 code forced"
```

~~~brief
**What changed.** E-0152 (routing headroom among math solving modes) is now reported as registered: the matched-cost comparison with frozen mixtures cannot be formed, because on each benchmark one mode dominates the development frontier, so the headroom estimate is marked infeasible instead of reporting a number.
**What was run.** No new generation. The earlier gpt-oss-20b sessions (100 evaluation problems, four modes, three seeds, 80 development problems) were rescored boxed-only and reanalysed with the registered supported-cost-bracket comparator. The relaxed-comparator and bare-number-rescored analyses are kept as descriptive extras in separate folders.
**Result.** Boxed-only evaluation accuracy and charged tokens: Euler 0.00 (8110), 0.00 (8192), 0.01 (8432), 0.05 (8363) for text medium, text high, code allowed, code forced; AIME 0.72 (4231), 0.33 (6840), 0.81 (3091), 0.93 (2987). Gain and optimistic bound are undefined. Descriptive extras with the relaxed comparator: gain +4.1 points [-0.2, +10.0] and bound +8.4 [+5.0, +15.6]; with bare-number answers also accepted, +1.0 [-2.8, +6.8] and +4.1 [+1.7, +11.2].
**Checks.** 19 of 19 scoring fixtures passed; precheck is clean apart from the smoke reminder. No new GPU job; total 0.97 GPU-hours.
**Caveats.** Euler test accuracy is at a floor; 50 problems per benchmark; text high effort is cut off at the cap in most sessions; the extras use a comparator the prereg did not register and must not be read as a decision.
~~~

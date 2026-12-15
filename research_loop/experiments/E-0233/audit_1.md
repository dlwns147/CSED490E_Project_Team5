# Audit E-0233

## Recomputed verdict

**KILL for the four registered policies on the five-task mixture.** E-AGENT-3 came closest to the matched-cost baseline frontier. Its pooled accuracy was **4.1682 percentage points below the frontier**, and its 95% upper bound was still **3.2505 points below**. The kill margin is outside the registered sampling uncertainty.

| Registered row | Value, percentage points | Uncertainty | Decision |
|---|---:|---|---|
| WIN if `gain_vs_hull` > +0.99 | −4.1682 | E-AGENT-3 paired 95% interval [−5.0521, −3.2505] | Misses by 5.1582 points. The interval is entirely below the threshold. |
| WIN if `gain_lcb` > 0 | −5.1623 | This value is the selection-adjusted, one-sided 95% lower bound. | Misses by 5.1623 points. |
| KILL if `all_ucb` < 0 | −3.2505 | This value is the largest of the four policy-specific 95% upper endpoints. | Met. An upward change of 3.2505 points in that endpoint would reach HOLD. |

The per-unit gain rows repeat a cell gain once per problem. Weighting the 15 cells by their problem counts gives the following pooled results. The reported intervals come from the production bootstrap, which carries all arms and models together when resampling problems within task and rebuilds the hulls on each draw.

| Policy | Pooled gain, points | Registered 95% interval |
|---|---:|---:|
| E-CHEAP | −7.2788 | [−8.3484, −6.2348] |
| E-DIFF | −5.8967 | [−6.6605, −5.1626] |
| E-AGENT-3 | −4.1682 | [−5.0521, −3.2505] |
| E-OURS | −5.6188 | [−6.3944, −4.8085] |

The reference scorer reports [−4.3093, −4.0277] for `gain_vs_hull` because it resamples copies of already-computed cell gains. For `gain_lcb` and `all_ucb` it returns point intervals because each column is constant across all 3,480 units. I checked the production bootstrap logic and its stored endpoints without executing the experiment or independently regenerating the draws. The pooled values and decision agree across `per_unit.jsonl`, `metrics.json`, `table_e0233.md`, and `report_tables.md`.

## Validity

- **PASS — Coverage.** All 18 arms have 3,480 distinct accuracy units each. Each model contributes 202 OptiBench, 656 MAMO, 82 BWOR, 92 LogiOR, and 128 optc problems. The scorer averages seeds 1–3 before pooling.
- **PASS — Production scorer.** `finalize.sh` invokes `score233.py` on the production rows. I traced the common strict stdout reader, `run_nlopt.correct`, first-answer repair stopping, paired-seed agreement, THINK fallback, reached-call charges, and cellwise hull interpolation. The installed grader matches the supplied grader by SHA-256.
- **PASS — Fit/evaluation separation.** The build and evaluation ID lists have zero overlap. The recorded text check also found zero whitespace-normalized matches across the OptiBench/MAMO split. The loader materializes gold fields, so the literal claim that no labels are read is too strong. The prompts, failure ranking, and errata renderer do not use those fields. The historical `optibench-6` fixture checks the resolver separately from build-key selection.
- **PASS — Matched baseline.** The scorer uses the eight registered E-0232 policies, the null point, and randomized mixtures at each policy’s own charged input-plus-output token budget. It charges each E policy once for its model’s 610 build draws amortized over 1,160 problems. Rebuilt OURS matches E-0232 at 72.9502% and 6,531.06 tokens, with zero discrepancy on both measures.
- **FAIL — Registered rival.** X uses the registered donor rotation. R stops when the next whole entry would exceed E’s token count. Its actual R/E lengths are 323/355 for Qwen3-8B, 295/300 for gpt-oss-20b, and 337/395 for Qwen3-32B. This limits the equal-length mechanism comparison. Neither control enters the primary hull.
- **PASS — Completed-run exits.** For all 50 runs with a numeric return code, the manifest’s start time, exit time, and return code match the referenced logs, including failed and superseded attempts. All 36 full-run shards selected by finalization exited zero.
- **FAIL — Independent disposition for every submission.** Five additional Slurm submissions have a `cancelled_before_start` manifest entry and no exit code. I could verify their replacement runs. Access to `sacct` was denied, so I could not independently confirm the five cancellations.
- **PASS — Preregistration lock.** The SHA-256 of `prereg.md` is `fa9001f30fbfa95b75f18622d05cbaffd18547d0eba724314a1e146ada67d707`, exactly matching `prereg.lock`.
- **PASS — Sanity and smoke execution.** The first smoke exposed failed control-entry checks. The final smoke passed the five rendering fixtures, the historical MakeRowConstraint fixture, and all nine list checks. Qwen3-32B then exercised E/X/R and the E repair chain on five BWOR and five optc problems through the production scorer. The ten-unit smoke produced the expected coverage-limited HOLD.
- **FAIL — Exact smoked-code identity.** The smoke and full runs invoke the same `unit_cmd` and scorer. I reproduced the smoke-scoring tree hash `79172f321e4a…` and the later full-run hash `2bcb279b2ef9…` by accounting for launcher and reporting files. Removing `launch_full.sh` alone did not reproduce the smoke-generation hash `9508b5984de5…`. Exact identity across every launch remains unverified. All frozen errata files match their manifest.
- **PASS — Decision tables and figures.** Both decision tables give the same selected policy, gains, bounds, and verdict as the decision rows, subject to rounding. There is no separate plotted figure under `results/` to reconcile.
- **FAIL — Complete citation verification.** I verified the internal preregistration titles for E-0230, *Idea 1 with a cheap, self-built, once-built example pool*; E-0231, *Failure analysis of no-example cheap OR programs (descriptive; D-036)*; and E-0232, *Error-type routing without examples vs agents and cascades (idea 1, D-037)*. The preregistration supplies internal shorthand for records 10-17 and 10-18, N16, D-035/D-038, and T-1. I could not verify all of those by title. The decision rows do not depend on their historical effect sizes.

```audit
pass: true
verdict: kill
interval: "Percentage points. Selected E-AGENT-3 −4.1682, paired 95% [−5.0521, −3.2505], simultaneous lower bound −5.1623, maximum upper bound −3.2505."
blocking: []
nonblocking:
  - class: V
    flip: "kill -> kill for the rendered lists on the registered mixture"
    bound: "49 of the 189 Qwen3-8B build failures counted as covered by the list share its leading MakeRowConstraint key. The fixture traceback supplies four legal overloads. The emitted entry supplies only '(self, *args)', which also admits the failing call syntactically."
    finding: "The fixture verifies that the resolver found the Python wrapper. It does not establish that the model received the missing argument constraint. Counting those 49 rows as covered overstates how often a corrective fact was supplied. The measured loss therefore cannot establish that actionable overload facts fail."
    fix: "Keep KILL for the tested renderer. Distinguish a matched key from an entry that states the corrective constraint. For this key, the existing traceback already contains the overloads needed to make that distinction."
  - class: V
    flip: "kill -> kill; the random-fact comparison has a narrower interpretation"
    bound: "R is shorter than E by 32, 5, and 58 tokens in the three model tokenizers. On Qwen3-32B the gap is 58/395, or 14.7% of the E list."
    finding: "E versus R changes both fact selection and prompt length. Charging actual tokens preserves the primary cost comparison, but the observed E–R behavior cannot isolate fact selection at equal length."
    fix: "Describe the observed R comparison as a capped, shorter random-fact list and omit the equal-token causal interpretation."
```
# Fix report 1 — E-0048 (answers audit round 0)

**Summary.**
- The command logs exist and are now listed explicitly. The wrapper script is copied into the experiment folder so the audit bundle contains it.
- The rescue calibration was re-run through the same logged wrapper with unresolved panels separated from interval misses. The stop stays in force, and the registered pass rule is unchanged.
- The failure is caused by unresolved panels, not by an interval that is too narrow. With failures at 5%, 41–43% of synthetic panels have a bootstrap replicate with no failed-and-wrong first attempt. Among the panels that are resolved, the interval covers 95–96% of the time.

## 1. Execution evidence (in `experiments/E-0048/results/`)
- `jobs.jsonl` holds 3 rows: freeze, ka and ka_split, each with t, cmd, rc, secs and log.
- `jobs/freeze_20261202151724.log` is 30 bytes, `jobs/ka_20261202151725.log` is 799 bytes, and `jobs/ka_split_20261202153603.log` is the re-run.
- `gpu-server_job.sh` is the wrapper itself. It runs the command in poc/ inside the gpu-server container and appends the jobs.jsonl row.
- `euler_failure_diagnostic.py` is the script as run for ka_split; the first ka ran the previous revision, which differs only in the KA6 reporting lines.
- `manifest.json` and `ka.json` are the frozen inputs and the calibration result.

## 2. Rescue calibration, split by outcome (from the ka_split log)

| configuration | covered | unresolved | missed | coverage among resolved | registered pass (≥ 0.90 overall) |
|---|---|---|---|---|---|
| q = 0.5, r = 0 | 0.974 | 0.000 | 0.026 | 0.974 | pass |
| q = 0.5, r = 0.2 | 0.988 | 0.000 | 0.012 | 0.988 | pass |
| q = 0.05, r = 0 | 0.542 | **0.428** | 0.030 | 0.948 | FAIL |
| q = 0.05, r = 0.2 | 0.564 | **0.414** | 0.022 | 0.962 | FAIL |

Under the locked rule (unresolved = non-detection) the stop stands. No real-data endpoint was computed.

## Nonblocking items
These concern the analysis path, which was never executed: production-function enumeration, a stop after failed reproduction, guards, audit ingestion, and completeness of baseline reporting. They are accepted for the repaired registration and were not patched into this locked one.

```exec-report
status: blocked
gpu_h_used: 0.0
results_dir: experiments/E-0048/results
sanity_test_passed: false
deviations: ["KA6 reporting extended to split unresolved panels from misses (pass rule unchanged), re-run as job ka_split"]
changed_files_outside_experiment: ["poc/euler_failure_diagnostic.py", "tools/gpu-server_job.sh"]
summary: "Logs and wrapper supplied; calibration failure is 41-43% unresolved panels at q=0.05 (resolved coverage 0.95-0.96); stop stands"
```

~~~brief
**What was run.** A fix round for the Euler failure diagnostic's instrument check. Nothing was run on Euler data.
**Result.** The rescue-rate interval fails because of rare groups, not because it is too narrow. When only 5% of first attempts fail, about 42% of simulated panels cannot form the interval at all. When it can be formed, it covers 95–96% of the time.
**Checks.** All command logs and the wrapper are now in the experiment folder. The stop rule was kept.
**Caveats.** The next design needs an interval that stays defined when a group is rare, plus the analysis-path fixes the auditor listed.
~~~

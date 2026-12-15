status: abandoned        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0257

## Milestones
- [x] code written: code/calib_sample.py, gen257.py (+ gen.py library = E-0246 gen.py with the v2 import), build_card.py, lane.sh,
      gpu-server_launch.sh / gpu-server_run.sh / gpu-server_watch.sh / gpu-server_pull.sh / gpu-server_sbx.sh, analyze.py, sanity0.py, queue_full.sh, early.sh,
      finalize.sh; feedback_v1.py / feedback_v2.py / module_index.json.gz copied from E-0247 (unchanged)
- [x] calibration set: 200 OptMATH-Train problems (results/calib_sample.json: Random(0) order, 334 scanned, 76 too long, 58 dropped
      for a shared word 13-gram with an eval problem, 0 equal texts; sha256 a2e0c1ba…)
- [x] sanity (0): stored E-0239 rows reproduce E-0239's q8b cells exactly, 25/25 (5 tasks x CHEAP / THINK / FB-1 / RESAMPLE-1 / DOC-1;
      accuracy and in+out tokens; results/smoke/sanity0.json)
- [ ] AUTO card built and frozen (calibration lane E-0257-calib-r2 running on gpu-server GPU 1)
- [ ] smoke through the production scorer
- [ ] full run launched
- [ ] done

## Calls
- 2026-12-08 exec_1 · built calibration set, code, sanity 0; calibration lane · files: experiments/E-0257/* only

## Breakdown and outputs

## Deviations from the prereg
- gpu-memory-utilization 0.85 (E-0239: 0.92): the first calibration lane (E-0257-calib) failed at vLLM start, "Free memory on device
  (86.07/94.97 GiB) < 0.92". Changes only the KV-cache size, not sampling.

## Problems / what a fix round needs

## Cleanup
- 2026-12-08 02:2x: abandoned by D-090 (card dropped); lanes stopped, queue lines removed; rows kept.

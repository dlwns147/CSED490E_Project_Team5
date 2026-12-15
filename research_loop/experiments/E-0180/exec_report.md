# Exec report — E-0180: not run (admission check)

The engine checked the prereg when it was queued: C-0316, C-0320 already had 2 executed runs without PROMOTE / KILL and the reviewer gave no retry_ok. No model call and no compute were spent. The owning thread redesigns it.

```exec-report
status: failed
gpu_h_used: 0.0
infeasible: true
sanity_test_passed: false
summary: "C-0316, C-0320 already had 2 executed runs without PROMOTE / KILL and the reviewer gave no retry_ok"
```

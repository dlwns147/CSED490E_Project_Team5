# Run failure in round 1: crash

The run crashed. Fix the bug with the smallest change, rerun the sanity test, then rerun only what the bug affected. Do not change the method or the prereg.

Error: (see log)

Last lines of the failed job log:

```
RLOOP_START_EPOCH 1796421890
RLOOP_PROVENANCE host=n3 cuda_visible=all gpus=
units 1024 units with different submissions 81
slurmstepd-n3: error: *** JOB 1726393 ON n3 CANCELLED AT 2026-12-05T07:40:58 ***

RLOOP_START_EPOCH 1796424059
RLOOP_PROVENANCE host=n34 cuda_visible=all gpus=
units 1024 units with different submissions 81
slurmstepd-n34: error: *** JOB 1726540 ON n34 CANCELLED AT 2026-12-05T08:00:49 ***
```

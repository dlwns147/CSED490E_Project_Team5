# Run failure in round 0: crash

The run crashed. Fix the bug with the smallest change, rerun the sanity test, then rerun only what the bug affected. Do not change the method or the prereg.

Error: (see log)

Last lines of the failed job log:

```
RLOOP_PROVENANCE host=n96 cuda_visible=0 gpus=0, NVIDIA RTX PRO 6000 Blackwell Server Edition
usage: acct_replay.py [-h] [--bank BANK] [--labels LABELS] [--conf CONF]
                      [--problems PROBLEMS] [--out OUT] [--res RES] [--full]
acct_replay.py: error: unrecognized arguments: This checks that the loaders reproduce the per-request rows for one problem. The executor then runs the new turnstop_replay.py dev with the same absolute paths, which exercises the real cap function.
```

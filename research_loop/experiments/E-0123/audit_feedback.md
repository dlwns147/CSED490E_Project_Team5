# Run failure in round 1: crash

The run crashed. Fix the bug with the smallest change, rerun the sanity test, then rerun only what the bug affected. Do not change the method or the prereg.

Error: AssertionError: [-0.0, -17.125, -20.375, -21.5]

Last lines of the failed job log:

```
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 133, in main
    rows, join = load_rows()
                 ^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 61, in load_rows
    "conf_term": conf_of(top[-min(W, n):]), "conf_prefix2048": conf_of(top[:W]) if act and n >= W else None,
                 ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 27, in conf_of
    return float(-np.mean([top5_mean(t) for t in tops]))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 27, in <listcomp>
    return float(-np.mean([top5_mean(t) for t in tops]))
                           ^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 22, in top5_mean
    assert len(v) == 5, t
           ^^^^^^^^^^^
AssertionError: [-0.0, -17.5, -17.875, -18.25]
srun: error: n32: task 0: Exited with exit code 1

srun: job 1714571 queued and waiting for resources
srun: job 1714571 has been allocated resources
Traceback (most recent call last):
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 205, in <module>
    main()
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 133, in main
    rows, join = load_rows()
                 ^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 61, in load_rows
    "conf_term": conf_of(top[-min(W, n):]), "conf_prefix2048": conf_of(top[:W]) if act and n >= W else None,
                 ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 27, in conf_of
    return float(-np.mean([top5_mean(t) for t in tops]))
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 27, in <listcomp>
    return float(-np.mean([top5_mean(t) for t in tops]))
                           ^^^^^^^^^^^^
  File "~/SJ/POSTECH/nlp/host/rloop/experiments/E-0123/code/e0123_modes.py", line 22, in top5_mean
    assert len(v) == 5, t
           ^^^^^^^^^^^
AssertionError: [-0.0, -17.125, -20.375, -21.5]
srun: error: n32: task 0: Exited with exit code 1
```

# Run failure in round 0: crash

The run crashed. Fix the bug with the smallest change, rerun the sanity test, then rerun only what the bug affected. Do not change the method or the prereg.

Error: (see log)

Last lines of the failed job log:

```
22:52:22 unit done 27 / 56
22:52:57 unit done 28 / 56
22:57:42 unit done 29 / 56
22:59:49 unit done 30 / 56
23:02:13 unit done 31 / 56
23:10:14 unit done 32 / 56
23:11:23 unit done 33 / 56
23:14:22 unit done 34 / 56
23:33:30 unit done 35 / 56
23:34:00 unit done 36 / 56
23:39:23 unit done 37 / 56
23:42:34 unit done 38 / 56
23:43:27 unit done 39 / 56
23:46:06 unit done 40 / 56
23:48:34 unit done 41 / 56
23:54:07 unit done 42 / 56
00:01:16 unit done 43 / 56
00:07:50 unit done 44 / 56
00:10:29 unit done 45 / 56
00:11:02 unit done 46 / 56
00:11:41 unit done 47 / 56
00:14:39 unit done 48 / 56
00:15:02 unit done 49 / 56
00:15:15 unit done 50 / 56
00:19:14 unit done 51 / 56
00:19:59 unit done 52 / 56
00:22:17 unit done 53 / 56
00:22:53 unit done 54 / 56
00:23:41 unit done 55 / 56
00:28:04 unit done 56 / 56
00:28:04 done secs 12091.94707942009
lane end exit 0; gpu 0 mem 0 MiB 2026-12-05T00:28:24
lane exit 0 end 2026-12-05 00:28:24 UTC
script/cleanup.sh activated
[stage] moved to /home1 and removed /local-data/user/user_nlp_1725859_23525
user_nlp_1725859_23525
user_nlp_1725859_23525
Total reclaimed space: 0B
Total reclaimed space: 0B
staged outputs moved to /home1 2026-12-05 00:29:16 UTC
```

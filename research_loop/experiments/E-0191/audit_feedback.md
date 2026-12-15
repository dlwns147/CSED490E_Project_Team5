# Blocking issues from audit round 1

- The bootstrap code in experiment/code/e0191.py:28 and 297–309 uses the 2.5th and 97.5th percentiles, while experiment/exec_report.md specifies the 1.25th and 98.75th percentiles for joint two-sided 95% coverage across both rivals. The wider upper bound could change whether the development frontier contrast clears the 4.93-percentage-point minimum detectable effect. Recompute the development envelope at the reported percentiles and reassess the size gate.

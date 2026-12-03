# Blocking issues from audit round 0

- The freeze and calibration jobs have records but no retained logs in experiment/results/jobs/, and the execution wrapper is unavailable. Restore original execution evidence before treating the reported calibration measurements as audited.
- The rescue calibration reports resolved-and-covering frequency as coverage without separating unresolved panels from interval misses. Preserve the stop and clarify the statistic before attributing the failure to interval undercoverage.

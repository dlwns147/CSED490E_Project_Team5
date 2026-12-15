# Blocking issues from audit round 0

- The two-look baseline planner in experiment/code/sim.py:38 targets power at the final look alone, while the evaluated baseline certifies at either look. Verify the 80% target using the full two-look rule on the original independent planning draws and refresh the paired calibration-cost and certification metrics if the chosen final look changes. Both metrics enter the preregistered decision.

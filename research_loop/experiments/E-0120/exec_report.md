# E-0120 execution report — not executed: the prereg is a non-admission disposition

The prereg states "no_experiment: all_killed" and "Do not enqueue": it has no inputs, no start point, no command and no expected fields. The engine queued it anyway, because the design stage wrote it as a prereg block. Nothing was run and no metrics were created. No job ran.

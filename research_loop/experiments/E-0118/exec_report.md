# E-0118 execution report — not executed: the prereg is a non-admission disposition

The prereg itself states that no experiment is admitted: "Admission: NOT ADMITTED" / "no_experiment", with no inputs, no start point, no one-item command and no expected fields. The engine queued it anyway, because the design stage wrote it as a prereg block. Nothing was run and no metrics were created; producing numbers for an unexecuted comparison would fabricate results. No GPU or CPU job ran.

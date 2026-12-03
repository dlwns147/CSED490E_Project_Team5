~~~prereg
# Preregistration — Matched Euler hint comparison deferred

Status: deferred; not executable or authorized for queue submission.

No experiment is registered, run, or queued. No claim status changes are made.

The leading design compares raw hinted and fresh second-attempt correctness using shared first attempts on the 170-problem Euler population with frozen gpt-oss-120b under matched execution conditions. Correctness validation is offline and supplies no information to the answering model.

Execution remains blocked pending:
- Selection of one versus four first attempts per problem and endpoint-specific precision planning that accounts for within-problem dependence.
- A complete trajectory budget covering full PHP and ASC-2 behavior, retries, logging, serving GPU count, and any calibration.
- Frozen selector implementations, tie rules, missing-signal handling, seeds, execution order, and baseline stopping and fallback rules.
- Full-trace retention, fully charged token accounting, independent correctness validation, unresolved-case bounds, and run-bound prerequisite guards.

Report paired accuracy and fully charged tokens; retain utility U = 100 × accuracy − 0.5 × ktok as secondary. Separate raw hinted continuation from the complete PHP baseline. Resample whole problems.

Historical PHP-versus-ONE improvement does not establish power for hinted-versus-fresh correctness. Proposed detectable effects, equivalence margins, and generation costs remain unvalidated. Imprecision and missing evidence do not constitute falsification.

The next action is zero-generation-GPU planning of complete trajectory costs and endpoint-specific precision, followed by pre-flight review. Any calibration requires a separately fixed budget and interpretation. Conditional grading and difficulty diagnostics remain design-stage proposals.
~~~
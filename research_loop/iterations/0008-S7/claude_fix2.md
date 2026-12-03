# Fix report 2 — E-0042 STRAT-LEDGER (final fix round)

**Summary.** I corrected the audit annotations Codex objected to and stated the provenance limits that cannot be repaired after the fact. Two findings cannot be fully fixed now: retrospective per-job logs, and the full retained inputs and evidence for every manual check. I report them as limitations rather than paper over them. If the auditor still judges them blocking, the engine's escalation to the PI is the correct outcome.

## 1. Provenance (cannot be completed after the fact)
- **What exists:**
  - The KA ran as Slurm job 1696309, with its full log in `experiments/E-0042/ka3.log`.
  - `freeze`, `run` and `stratledger_traces.py` ran in one ssh session on gpu-server at about 10:00–10:10 UTC. Its full stdout is in `results/run.log`, hashed in `results/jobs.jsonl`.
  - The manifest was written by `freeze` before `run` and verified by `run`.
- **What does not exist:** separate per-command timing logs, and an `rloop job` record. I did not reconstruct these; they are stated as missing.

## 2. Audit annotations corrected (`results/audit_pairs_claude_fix2.jsonl`; the original file is kept unchanged)
- **MathConstruct, 4 pairs:** the class is now `format_violation_valid_content`, not grader defect. The required `\begin{array}` format was violated and the content is valid. Grading them wrong follows the benchmark's stated format rule.
- **Euler, 3 pairs (pe776):** the class is now `grader_strictness_equivalent_value`. The value is identical, but whether the "+" form violates a stated requirement is not established.
- **Euler, the other pairs:** gold checks done from recollection are now marked `gold_verification: recollection only`. Their graded-right labels are now `unresolved`, 27 of 30 in total.
- **OR, 12 gold-defect pairs:** these rest on scipy recomputation of the stated optimisation problems. The computations were run in the auditing subagent's scratch space and were not retained. That evidence limit is stated.

## 3. Consequence for interpretation
The recorded-label S1 and silent headroom are reported without substantive interpretation. Only two statements are supported:
- the top OR contributions include many items whose gold is defective or ambiguous on recomputation (evidence not retained);
- a few Euler and MathConstruct contributions are format or strictness cases.

```exec-report
status: done
gpu_h_used: 0.0
results_dir: experiments/E-0042/results
sanity_test_passed: true
deviations: ["run over ssh, not rloop job; per-command logs absent", "audit annotations corrected in audit_pairs_claude_fix2.jsonl (format violations separated; memory-based gold marked unverified)", "OR recomputation evidence not retained", "trace reporting in separate script (accepted at pre-flight 4)"]
changed_files_outside_experiment: ["poc/stratledger.py", "poc/stratledger_traces.py", "poc/stratledger_auditpairs.py", "docs/prereg/PREREG_DIFF.md"]
summary: "Annotations corrected and limits stated; unrecoverable provenance and evidence gaps reported, not repaired"
```

~~~brief
**What was run.** The last allowed fix round for the E-0042 accounting experiment: the audit labels were corrected and the remaining record gaps were stated.
**Result.** No new numbers. Of the "grading problems" found earlier:
- The 4 MathConstruct cases are now classed as format-rule violations.
- The 3 Euler cases are a strictness question whose answer is not established.
- Euler answer keys that were checked only from memory are now marked unverified.
- The OR finding (many defective answer keys among the top contributors) stands, but the recomputation evidence was not kept.
**Checks.** The original audit labels are kept unchanged beside the corrected ones.
**Caveats.** Per-command run logs and the manual-check evidence cannot be reconstructed after the fact. If the auditor still blocks on them, the experiment goes to you as an escalation, which is the honest outcome.
~~~

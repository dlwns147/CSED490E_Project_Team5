E-0048 (the Project Euler failure-partition diagnostic) **passes this audit as a stopped, infeasible experiment**, not as a successful scientific test. The original project directory contains the missing execution logs, and the rerun log supports the reported calibration breakdown. The scientific hypotheses remain untested; no claim promotion or falsification is justified. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/results/jobs/ka_split_20261202153603.log] [OBS:experiment/prereg.md]

### Execution evidence and result reconciliation

The supplied `experiment/results/jobs/` directory is empty, but all three logs referenced by `experiment/results/jobs.jsonl:1–3` exist under `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/results/jobs/`. These cover input freezing, initial known-answer calibration and the reporting-only calibration rerun. The rerun log’s script hash matches the retained revised implementation. The previous missing-log blocker is therefore resolved through the original artifacts. [OBS:experiment/results/jobs.jsonl] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/results/jobs/]

For each rescue configuration, the implementation specifies 500 synthetic panels containing 170 problem clusters and 2,000 bootstrap replicates per panel. At failure probability 0.05, the rerun records unresolved fractions of 0.428 and 0.414, and resolved-and-covering fractions of 0.542 and 0.564, below the implemented 0.90 acceptance threshold. The report’s conditional coverage values reconcile arithmetically: `0.542/(1−0.428)` rounds to 0.948, and `0.564/(1−0.414)` rounds to 0.962. These checks reconcile stored summaries; I did not rerun experimental code. [OBS:experiment/results/euler_failure_diagnostic.py] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/results/jobs/ka_split_20261202153603.log]

The breakdown supports unresolved intervals as the principal reason for the failed acceptance criterion. It does not establish unconditional interval validity from coverage conditional on resolution. The registration explicitly calls unresolved intervals non-detections, but does not clearly equate them with noncoverage; preserving the conservative stop is appropriate without claiming that ambiguity has disappeared. [OBS:experiment/prereg.md] [INFER]

### Nonblocking findings

These findings do not invalidate the documented stop, but require correction before reuse or scientific interpretation. [INFER]

| Location | Finding, consequence and required fix |
|---|---|
| `experiment/results/gpu-server_job.sh:6–9`; `experiment/results/jobs.jsonl:1–3` | Commands execute pipelines through `sh -c` without explicit pipeline failure propagation. A successful `grep` can mask Python failure, and the wrapper ends with `echo` rather than returning the captured status. Preserve unfiltered output and propagate the actual experimental process status. Complete retained calibration output supports this stopped run independently of `rc: 0`. [OBS:experiment/results/gpu-server_job.sh] [INFER] |
| `experiment/exec_stdout.md:9–13`; `experiment/results/ka.json` | The packaged JSON remains the initial calibration snapshot, while the split statistics and revised script hash exist in the original rerun log. Preserve versioned calibration outputs and include the logs in the portable bundle so readers can identify which result belongs to each revision. [OBS:experiment/results/ka.json] [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0048/results/jobs/ka_split_20261202153603.log] |
| `experiment/results/euler_failure_diagnostic.py:104–106, 155–159` | The algebra enumeration compares locally duplicated formulas rather than exercising production `pairs()`. Historical baseline reproduction records failure without stopping subsequent endpoint computation. Test production outputs against independent expectations and enforce the reproduction stop. [OBS:experiment/results/euler_failure_diagnostic.py] |
| Same script, lines 19–57 | Dependency and population hashes are not fully enforced, input paths are resolved again after verification, and independence is asserted rather than supported by execution lineage. Failure classification lacks retained logging-schema validation, and generated tokens also serve as charged costs without establishing completeness. Verify frozen dependencies, actual input paths, lineage, trace semantics and full costs before analysis. [OBS:experiment/results/euler_failure_diagnostic.py] |
| Same script, lines 151–199 | The analysis path lacks audit-correction ingestion and conservative correctness bounds; audit sampling lacks a calibration guard. Required utility, paired accuracy/token differences and leave-pair-out summaries are missing, unavailable PHP records are silently omitted, and Pareto comparisons mix seed-specific and rotation-averaged arms. Complete these registered safeguards and matched comparisons before reuse. [OBS:experiment/results/euler_failure_diagnostic.py] |
| `experiment/exec_stdout.md:35` | Two outside-directory changes are disclosed, but no complete change inventory establishes whether additional files changed. Retain a scoped diff or equivalent inventory. [OBS:experiment/exec_stdout.md] |

### Preregistration conformance and limits

The revised calibration retains the registered configurations, repetitions and bootstrap construction; the reported revision separates unresolved panels from misses. The ceiling statistic is joint component-and-ceiling coverage, which should be named explicitly. Historical reproduction, evaluation auditing, baseline comparisons and power preparation were not reached; their absence after stopping supplies no evidence against the Euler hypotheses. [OBS:experiment/results/euler_failure_diagnostic.py] [OBS:experiment/exec_stdout.md] [INFER]

No model training or inference occurred in the reported jobs, so checkpoint selection, evaluation mode and gradient disabling are inapplicable. Zero GPU usage is consistent with the commands; aggregate CPU consumption is not independently documented. Baseline fairness and gold-label validity remain unassessed because no real-data endpoint was reported. [OBS:experiment/results/jobs.jsonl] [INFER]

```verdict
pass: true
blocking: []
nonblocking:
  - "The execution wrapper can mask Python pipeline failures and does not return the captured process status; fix status propagation before reuse."
  - "The portable bundle omits logs available at the original project path, and ka.json retains the initial revision rather than the split rerun; retain versioned outputs and package the matching logs."
  - "Conditional coverage among resolved panels does not establish unconditional validity; clarify unresolved-panel treatment in a future registration while preserving the current stop."
  - "Production payoff checks, historical-reproduction stopping, frozen-input verification, execution lineage, trace semantics and complete cost accounting remain incomplete."
  - "The unexecuted analysis path lacks registered audit corrections, correctness-uncertainty bounds and complete matched baseline reporting."
  - "The disclosed outside-directory changes lack a complete change inventory, and aggregate CPU consumption is not independently documented."
prereg_deviations:
  - "Rescue calibration reporting was extended after the initial audit and rerun to separate unresolved panels from interval misses."
  - "The implemented calibration acceptance statistic counts unresolved panels as noncoverage, whereas the registration explicitly describes them as non-detections."
  - "The implementation does not fully implement the registered validation guards, evaluation audit, uncertainty bounds or baseline summaries."
  - "Historical reproduction and real-data analyses were not reached after failed calibration; the appropriate disposition remains infeasible as specified, with scientific claims unchanged."
```
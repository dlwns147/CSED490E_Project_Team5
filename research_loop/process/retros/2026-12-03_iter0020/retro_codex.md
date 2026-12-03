I reviewed the process rules, active prompts, recent decisions, metrics, and experiment audit. The strongest finding is that review catches invalid conclusions, but often after designs depend on unavailable evidence; the pilot workflow also remains inconsistent across documents. These findings are directly documented, while their total budget impact is unknown. [OBS:experiment/audit_codex.md] [OBS:process/PROCESS.md] [OBS:rloop/prompts/S6_prereg.md]

### What worked

- In iterations 22 and 26, the registration safeguard prevented twice-rejected syntheses from locking experiments. This protected execution despite continued ledger-note updates. [OBS:recent/0022-T03-S1/apply_log.md] [OBS:recent/0026-T03-S1/apply_log.md]
- In iteration 20, the audit of E-0049—the stored Euler diagnostic testing whether first-attempt failure identifies useful second attempts—preserved the distinction between infeasible endpoints and falsified hypotheses. The executor withdrew scientific interpretation when truncated outputs and missing retry costs proved unrecoverable. [OBS:experiment/audit_codex.md] [OBS:experiment/exec_stdout.md]

### Waste and failure patterns

Iterations 22 and 26 revisited stored-confidence diagnostics without obtaining an accepted registration. Iteration 26 still proposed checking historical inputs that the synthesis reported missing locally; fresh logging remained deferred. The earlier design stage should have resolved whether the necessary records were accessible before elaborating correctness analyses. [OBS:recent/0026-T03-S1/synthesis.md] [INFER]

E-0049 reached execution before establishing recoverable failure semantics and complete costs. Its report still says `pass: true`, although the executor withdrew the registered endpoints. This is an artifact-consistency failure capable of misleading downstream interpretation. [OBS:experiment/results/report.json] [OBS:experiment/exec_stdout.md]

The execution audit also found prerequisites without run-identity binding, allowing stale passing artifacts to remain usable after failure. This belongs in implementation pre-flight, not post-result interpretation. [OBS:experiment/audit_codex.md] [INFER]

Review metrics record self-preference, but examples also show reviewers preferring the other author; these records alone do not establish bias. Current-version fabrication flags are lower than the previous-version aggregate, so worsening fabrication is unsupported. [OBS:process/metrics.jsonl] [OBS:process/signals.json]

### Directive conflicts

The latest recorded directive requests several pilotable ideas and up to six pilot registrations, but S2 prohibits methods, S1 permits only three diagnostics, and S6 requires the full confirmation template. Common rules require a power gate before every run, while the pilot directive reserves full power analysis for confirmation. [OBS:process/directives.md] [OBS:rloop/prompts/S2_problem.md] [OBS:rloop/prompts/S1_diagnose.md] [OBS:rloop/prompts/S6_prereg.md]

The directive makes accuracy–tokens trade-offs primary and utility secondary; common rule 10 still makes utility improvement necessary to count. The intended decision criterion needs explicit reconciliation. [OBS:process/directives.md] [OBS:rloop/prompts/_common.md]

### Proposed changes

These are reviewable replacement texts, not applied edits.

1. **`prompt-wording`: identify missing evidence early.** Add to S1/S6: “For every endpoint, name the producer fields and accessible input location. State known truncation, missing costs and lineage limitations. Do not describe unavailable information as recoverable.” This addresses E-0049 and repeated confidence-design revisions. Risk: excessive inventory prose; keep one compact table. Metric: subsequent audits finding endpoint non-identifiability. [OBS:experiment/audit_codex.md] [OBS:recent/0026-T03-S1/synthesis.md]

2. **`prompt-wording`: reconcile withdrawn results.** Add to execution and audit prompts: “When withdrawing an endpoint, preserve historical outputs and identify an authoritative machine-readable correction marking validity and permitted descriptive use.” Risk: competing status files; explicitly identify precedence. Metric: contradictory endpoint dispositions remaining after fix rounds. [OBS:experiment/results/report.json] [OBS:experiment/exec_stdout.md]

3. **`gate/budget/rule`: specify pilot admission.** Replace unconditional confirmation requirements with: “Pilot tickets require a fixed method, arms, measured baselines, mathematical prediction, logging contract, stop condition and one Codex pre-flight; pilots cannot promote claims. Confirmations require full preregistration, power and audit.” Align S1/S6 capacity with the recorded six-ticket directive. Risk: noisy pilot winners; confirmation must address selection. Metric: accepted pilots reaching execution and later confirmed baseline improvements. Human approval is required for the exact gate implementation. [OBS:process/directives.md] [INFER]

### Roadmap check

- **R1, automatic prompt patches:** no documented qualifying history of three unchanged retro adoptions. Not triggered. [OBS:process/CHANGELOG.md]
- **R2, replay regression:** five prompt versions qualify, but fabrication flags decreased from 0.02631578947368421 to 0.0; late-kill rates are null. Not triggered. [OBS:process/signals.json]
- **R3, ranking tournaments:** round-two rate is 0.1, below 0.3; supplied records do not establish repeated ranking reversals. Not triggered. [OBS:process/signals.json]
- **R4, metric charts:** 324 metric records and 20 iterations are below thresholds of 2,000 and 40. Not triggered. [OBS:process/signals.json]

```roadmap
triggered: []
```
I reviewed the process rules, prompts, recent decisions, ledger and engine-computed signals. Review guards caught substantive errors, but preparation repeatedly returned as larger, still-unexecutable designs; this diagnosis is supported by iterations 9–10. [OBS:recent/0009-S1/decision.yaml] [OBS:recent/0010-S1/decision.yaml] Proposed changes below are unapplied.

### What worked

- Iteration 7 produced an approved synthesis and locked E-0042 (the stored-row accounting diagnostic). Its later provenance failure was recorded as infeasible rather than scientific falsification. [OBS:recent/0007-S1/decision.yaml] [OBS:process/directives.md]
- Iterations 9–10 preserved the execution barrier: twice-rejected preregistrations were not locked. The F4 safeguard therefore prevented execution despite continued ledger updates. [OBS:recent/0009-S1/apply_log.md] [OBS:recent/0010-S1/apply_log.md]
- Iteration 10 identified label-dependent “achievable” gains and invalid difficulty-model tests. These corrections mattered scientifically, although the revised design remained unready. [OBS:recent/0010-S1/synthesis.md]

### Waste and failure patterns

E-0046 (the proposed acquisition-information diagnostic) expanded into multiple families, nonlinear ceilings, cross-fitting, grading audits and power simulations before establishing input availability and complete costs. Feasibility preparation should have caught these blockers before synthesis. [OBS:recent/0010-S1/synthesis.md] [INFER]

G-0012 (the abandoned proof resource ladder) records repeated instrument and budget failures without checking a target. A production-matched known-answer test should have exposed instrument infeasibility before repeated registrations. [OBS:knowledge/graveyard.jsonl] [INFER]

The claim of “seven diagnose iterations in a row with no measurement” is unreliable: iteration 6 was hypothesis generation, iteration 7 entered execution, and the metrics record execution/audit calls afterward. Zero **recorded** GPU-hours does not establish zero measurements. [OBS:recent/0006-S3/decision.yaml] [OBS:recent/0007-S1/decision.yaml] [OBS:process/metrics.jsonl]

Both reviewers preferred themselves in iterations 6, 7, 9 and 10. This warrants monitoring, but does not establish biased judgments; substantive rejections also contradict a blanket rubber-stamping diagnosis. [OBS:process/metrics.jsonl] [INFER] Fabrication flags remain zero; that does not certify citation correctness. No graveyard revival is justified here. [OBS:process/signals.json] [INFER]

### Directive conflicts

The S1 prompt forbids methods while the latest directive demands one minimal no-check method proof of concept. Rule 10 and charter success criteria emphasize utility, whereas the newer directive makes the accuracy–tokens trade-off primary. These contradictions invite repeated diagnostic deferral and inconsistent success criteria. [OBS:rloop/prompts/S1_diagnose.md] [OBS:process/directives.md] [OBS:CHARTER.md] [INFER]

Preparation also lacks a clear execution route: numerical power is required before locking, while execution requires a lock. Codex cannot supply the missing measurements. [OBS:recent/0010-S1/decision.yaml] [OBS:process/PROCESS.md] [INFER]

### Proposed changes

1. **`prompt-wording` — make preparation concrete.** Append to `S1_diagnose.md`: “When prerequisites are missing, identify the missing artifact, Claude-owned preparation command, stopping condition and retained evidence. Do not expand the design or describe an uncomputed gate as passed.” This addresses iterations 9–10. Risk: excessive narrowing. Metric: repeated prerequisite blockers and revisions before a valid lock. [INFER]

2. **`gate/budget/rule` — authorize bounded preparation.** Add to PROCESS: “A separately locked preparation protocol may measure feasibility and variance; it cannot promote scientific claims or authorize confirmatory execution. Freeze its inputs, outputs, budget and logging before running.” This resolves the preparation dependency without waiving power checks. Risk: outcome-driven tuning; record exposure and require an explicit subsequent analysis scope. Metric: audited preparation completions followed by executable registrations. Human approval required. [INFER]

3. **`gate/budget/rule` — quarantine rejected updates.** Replace “apply it anyway” with “retain the rejected synthesis as a draft; apply no knowledge mutations.” Iterations 9–10 added questions despite rejection. Risk: delayed valid updates. Metric: zero mutations originating from unapproved syntheses. Human approval required. [OBS:recent/0009-S1/apply_log.md] [OBS:recent/0010-S1/apply_log.md] [INFER]

4. **`gate/budget/rule` — reconcile stage and success rules.** Permit explicitly requested method proposals in S1, routing them through adversarial review before confirmatory registration; require paired accuracy, token coordinates and Pareto comparisons, with utility secondary. Risk: bypassing review unless routing is enforced. Metric: completed baseline comparisons under consistent criteria. Human approval required. [INFER]

### Roadmap check

- **R1:** Not triggered; the changelog does not document three unchanged, unreverted retro applications. [OBS:process/CHANGELOG.md]
- **R2:** Not triggered; three prompt versions exist, but fabrication rates remain 0.0 and late-kill rates are unavailable. [OBS:process/signals.json]
- **R3:** Not triggered; round-two rate is 0.1, below 0.3, with no supplied evidence of repeated ranking reversals. [OBS:process/signals.json]
- **R4:** Not triggered; 118 metric lines and 10 iterations are below 2,000 and 40. [OBS:process/signals.json]

```roadmap
triggered: []
```
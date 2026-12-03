I reviewed the process rules, active prompts, recent decisions, metrics, and experiment audit. The clearest failure is repeated design work without runnable registrations, compounded by prompts that conflict with the newer pilot policy. This diagnosis is supported by records; whether prompt changes caused the deterioration remains unknown. [OBS:recent/0035-S1/decision.yaml] [OBS:process/directives.md] [INFER]

### What worked

Iteration 33 produced an approved synthesis distinguishing hint conditioning from execution confounding without promoting a hypothesis to established fact. [OBS:recent/0033-S3/decision.yaml]

Iterations 31 and 35 queued no experiment after rejected syntheses: the registration safeguard prevented incomplete designs from becoming executable tickets. [OBS:recent/0031-T03-S1/apply_log.md] [OBS:recent/0035-S1/apply_log.md]

The audit of E-0049 (the stored Euler second-attempt diagnostic) correctly separated unavailable evidence from scientific falsification. Missing retry costs and censored outputs made registered endpoints infeasible. [OBS:experiment/audit_codex.md]

### Waste and failure patterns

Iteration 35 returned to diagnosis without a queued experiment; format repair twice supplied a preregistration block despite the substantive decision to defer execution. This spent calls repairing syntax around an unresolved design. [OBS:process/metrics.jsonl] [OBS:recent/0035-S1/synthesis.md]

The historical G1 proof-resource ladder was repeatedly registered before instrument feasibility was established. Its graveyard record identifies execution and budget problems, not a tested scientific rejection; instrument pre-flight should have caught these earlier. [OBS:knowledge/graveyard.jsonl]

E-0049’s prose withdraws its endpoints while `report.json` retains `pass: true`. Prerequisite artifacts also lack run binding, allowing stale passing artifacts to survive an injected failure. These are concrete validity and execution-guard defects. [OBS:experiment/exec_stdout.md] [OBS:experiment/results/report.json] [OBS:experiment/audit_codex.md]

Both reviewers preferred their own outputs in iterations 31–35, but preference alone does not establish bias. Rejected syntheses contradict a blanket rubber-stamping diagnosis. Fabrication flags are suspicions, not verified fabricated citations; the reviewed material does not establish a new graveyard violation. [OBS:process/metrics.jsonl] [INFER]

### Directive conflicts

The pilot directive requests several fresh, executable ideas, but S1 prohibits methods, S2 prohibits methods, S3 prohibits method changes, and synthesis caps registrations at three rather than six. The common prompt imposes a universal power gate while the newer policy reserves full power requirements for confirmation. Utility-as-veto wording also conflicts with the newer accuracy–tokens-first reporting directive. These mismatches plausibly contribute to repeated deferral. [OBS:rloop/prompts/S1_diagnose.md] [OBS:rloop/prompts/S2_problem.md] [OBS:rloop/prompts/S3_hypothesis.md] [OBS:rloop/prompts/synthesize.md] [OBS:rloop/prompts/_common.md] [OBS:process/directives.md] [INFER]

### Proposed changes

These are reviewable proposals; no files were changed.

1. **`prompt-wording` — align stage outputs.** Replace method prohibitions in S1–S3 with: “Develop several mathematically motivated pilot candidates within the assigned thread; distinguish exploratory results from claim-changing evidence.” Replace synthesis’s “at most 3” with “at most 6, subject to queue room.” Risk: diluted designs. Metric: runnable tickets per design iteration, alongside pre-flight rejection reasons. [INFER]

2. **`gate/budget/rule` — make tiers explicit; human approval required.** Replace common rule 11 with: “Confirmations require the existing computed power gate. Pilots require a fixed design, mathematical prediction, measured baselines, full logging, stop condition, bounded budget, and one Codex pre-flight; pilots never promote claims.” Report accuracy–tokens first and utility second. Risk: noisy pilot selection; require independent confirmation. Metric: time to first pilot and subsequent confirmation failures. [INFER]

3. **`gate/budget/rule` — allow explicit deferral; human approval required.** Replace mandatory missing-prereg repair with: “A design may emit no preregistration when it states blockers; never manufacture a deferred registration to satisfy formatting.” Risk: easier stagnation. Metric: format-repair calls and consecutive iterations without executable tickets. [INFER]

4. **`gate/budget/rule` — enforce authoritative closure and prerequisites; human approval required.** Require machine-readable endpoint withdrawal and run-bound prerequisite checks, including retained failure-propagation evidence before pipeline reuse. Risk: implementation overhead. Metric: contradictory endpoint statuses and stale-artifact guard failures. [INFER]

### Roadmap check

- **R1:** Not demonstrated: the changelog does not document three unreverted, unchanged retro implementations. [OBS:process/CHANGELOG.md]
- **R2:** Triggered: five prompt versions; fabrication flags per review increased from 0.02631578947368421 to 0.16666666666666666. This warrants replay, not causal attribution. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.1, below 0.3; repeated ranking reversals are not established. [OBS:process/signals.json] [INFER]
- **R4:** Not triggered: 416 metric lines and 35 iterations remain below 2,000 and 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R2
    evidence: "signals.prompt_versions = 5 >= 2; current_prompt_version.fabrication_flags_per_review = 0.16666666666666666 > previous_prompt_versions.fabrication_flags_per_review = 0.02631578947368421."
```
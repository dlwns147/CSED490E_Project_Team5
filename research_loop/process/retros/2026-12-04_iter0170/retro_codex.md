The recent records show useful scientific criticism, but feasibility checks still occur too late or fail to stop execution. The highest-value changes are enforceable launch checks and decision rules that distinguish uncertainty from evidence against a hypothesis. These conclusions come from supplied records, not new measurements. [INFER]

### What worked

- Iteration 168 correctly kept E-0121 (the finish-only reinforcement-learning pilot) infeasible after its CPU checks failed, with zero GPU-hours reported and no hypothesis-status changes. This prevented an uninterpretable training run. [OBS:recent/0168-T06-A/synthesis.md]
- Iteration 166 challenged both executor and auditor interpretations of E-0122 (the printed-answer recovery scan), identifying number-format blindness that undermined its proposed negative conclusion. This was substantive criticism rather than agreement as evidence. [OBS:recent/0166-T05-A/synthesis.md]
- Iteration 170 avoided duplicating the proof-judge length experiment already running in another thread and retained the graveyard restriction on the Lean resource ladder. [OBS:recent/0170-T07-D/synthesis.md]

### Waste and failure patterns

E-0126 (the proof-judge length pilot) reached execution with a known-answer recovery criterion inconsistent with its anticipated precision. Its GPU job then launched after that test failed. The analysis identifies an earlier analogous failure in E-0114 (the proof-generation bank). Design-stage feasibility review should catch the former; executable launch checks should prevent the latter. [OBS:recent/0167-T07-A/synthesis.md]

Iteration 170’s replacement, E-0128 (own-proof adjudication), repeats a statistical interpretation problem: a lower confidence bound below a threshold does not establish that the underlying precision falls below that threshold. Moreover, disagreement on own-model proofs cannot by itself distinguish judge self-preference from population shift or adjudicator error. [OBS:experiment/prereg.md] [INFER]

Budget incidents also remain unresolved in the supplied state: the proof bank and the continuation screen have reported discrepancies between recorded and measured GPU-hours. These are documented discrepancies, not independently verified accounting diagnoses. [OBS:STATE.yaml]

The supplied recent records do not establish new citation fabrication or systematic reviewer self-preference; missing measurements cannot establish their absence. [INFER]

### Directive conflicts

The process document still says to apply a twice-rejected synthesis, contradicting the documented fix that prevents rejected work from being applied. Its gate description also conflicts with the changelog’s removal of redesign-stage review. These discrepancies make the operative safeguards unclear. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

Fast pilots and computed feasibility are compatible, but “bookkeeping is minor” must not excuse bypassing a failed scientific stop condition. [INFER]

### Proposed changes

These are reviewable proposals; no files were changed in this read-only session.

1. **`gate/budget/rule` — enforce launch checks.** Add to `execute.md`: “Before starting a model server or experimental generation, the runner must verify passing preregistered prerequisite checks bound to the current design, inputs and code. Failure returns infeasible without launching.” This addresses E-0126’s bypass. Risk: stale certificates block valid runs; bind certificates to versions. Metric: launches following failed prerequisites. [OBS:recent/0167-T07-A/synthesis.md] [INFER]

2. **`prompt-wording` — check decision mathematics before registration.** Add to `D_design.md`: “Show that each threshold is reachable under the stated model and that the known-answer test uses the actual estimand, sample and clustering. For every interval rule, distinguish support, contradiction and imprecision.” This addresses E-0121, E-0126 and E-0128. Risk: longer designs; require one compact table. Metric: subsequent infeasibility caused by unreachable thresholds or inconsistent precision. [INFER]

3. **`prompt-wording` — constrain adjudication claims.** Add to `audit.md`: “An independent model’s labels remain an imperfect instrument; report disagreement without attributing self-preference unless the comparison identifies that mechanism. Failure to establish a lower-bound guarantee is not evidence of harm.” Risk: weaker conclusions; metric: causal claims exceeding the adjudication design. [INFER]

4. **`gate/budget/rule` — reconcile accounting and documentation.** Require GPU charges keyed to unique execution records, with re-audits updating rather than duplicating charges; reconcile the process document against approved changes. Risk: incorrect historical deduplication; preserve original records. Metrics: charge discrepancies and contradictory operative rules. [OBS:STATE.yaml] [INFER]

### Roadmap check

- **R1:** Not established: the changelog does not demonstrate three unchanged retro proposals applied without later reversal. [OBS:process/CHANGELOG.md]
- **R2:** Not established: 18 prompt versions exist, but the required before/after deterioration comparison has missing values. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0; supplied records do not establish repeated ranking reversals. [OBS:process/signals.json]
- **R4:** Triggered by 170 iterations, exceeding 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 170 >= 40"
```
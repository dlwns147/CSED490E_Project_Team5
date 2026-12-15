The recent iterations improved scientific interpretation, but queue admission still contradicts explicit decisions not to run experiments. The clearest failure is E-0118, a ticket created from a “no experiment admitted” disposition; this is directly documented, while broader claims about wasted compute remain uncertain. [OBS:experiment/prereg.md] [OBS:recent/0130-T09-P/apply_log.md]

### What worked

- **Iteration 127** recognized that E-0109, the submission-based restart pilot, selected a policy identical to RESTART. It parked the performance hypotheses without misreporting an unexecuted comparison as empirical falsification. [OBS:recent/0127-T09-D/synthesis.md]
- **Iteration 128** used the corrected, audited first-reminder restart screen to reject immediate follow-up while preserving the pilot’s prohibition on formal claim changes. It also distinguished overlapping attempt pairs from independent replications. [OBS:recent/0128-T10-A/synthesis.md]
- **Iteration 130** withdrew overbroad arguments against cutoff schedules and consolidated the unresolved restart question with the existing frontier thread. This was substantive criticism rather than automatic agreement. [OBS:recent/0130-T09-P/synthesis.md]

### Waste and failure patterns

Iterations 127 and 130 explicitly admitted no experiment, yet their apply logs created E-0116 and E-0118, respectively. E-0118 also has an execution lease. This establishes unnecessary queue activity, not measured GPU consumption. The author contributed by wrapping a non-execution disposition in an executable `prereg` block; the admission path failed to respect its meaning. [OBS:recent/0127-T09-D/apply_log.md] [OBS:recent/0130-T09-P/apply_log.md] [OBS:experiment/lease.json]

The identical-policy comparison should have been screened during proposal/design, before executor preparation. Another conceptual iteration cannot recover a treatment effect when treatment and comparator implement the same policy. [OBS:recent/0127-T09-D/synthesis.md] [INFER]

Historical review records contain self-preference flags for both models, but those flags alone do not establish biased judgments. Likewise, current-version fabrication statistics are missing; absence of a measured rate is not evidence of improvement. [OBS:process/metrics.jsonl] [OBS:process/signals.json]

### Directive conflicts

The pilot instruction favors short, runnable screens, while the common rules prohibit runs whose minimum detectable effect exceeds the plausible effect. Reviewers need an explicit distinction between exploratory screening and confirmatory sensitivity; otherwise the same pilot can be admitted operationally and criticized statistically. [OBS:process/directives.md] [OBS:PROMPT.md] [INFER]

The process document still says twice-rejected syntheses are applied anyway, whereas the changelog records protections against applying rejected strong changes and experiments. The documentation therefore cannot consistently describe the intended safeguard. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

### Proposed changes

These are reviewable proposals only; no files were changed.

1. **`prompt-wording` — prevent fake preregistrations.** Append to `P_propose.md` and `D_design.md`: “When no experiment is admitted, omit every `prereg` block. Explain the disposition in prose and use the applicable `no_experiment` vote field.” This directly addresses iterations 127 and 130. Risk: legacy format checks may demand a block. Success metric: no tickets originating from non-execution dispositions. [OBS:recent/0130-T09-P/apply_log.md] [INFER]

2. **`gate/budget/rule` — make non-execution machine-enforced; requires human approval.** Add to the queue-admission rule: “A vote containing `no_experiment` prevents ticket creation; a simultaneous `prereg` block is a format conflict.” Risk: contradictory outputs could suppress legitimate work. Validate using both recorded dispositions and an ordinary executable registration. [OBS:experiment/prereg.md] [INFER]

3. **`prompt-wording` — check policy identity early.** Add to `P_propose.md`: “State a reachable history on which treatment and comparator take different actions; if none exists, do not commission a superiority comparison.” Risk: examples do not prove complete policy equivalence. Success metric: fewer executor-stage discoveries of identical arms. [OBS:recent/0127-T09-D/synthesis.md] [INFER]

4. **`gate/budget/rule` — clarify pilot sensitivity; requires human approval.** Specify whether a pilot may estimate feasibility without resolving the useful-effect threshold; require that limitation prospectively and prohibit confirmatory conclusions. Risk: “pilot” could become an underpowering loophole. Success metric: fewer retrospective sensitivity exceptions. [OBS:recent/0128-T10-A/synthesis.md] [INFER]

### Roadmap check

- **R1:** Not established. The changelog does not document the required three unchanged, unreverted retro implementations. [OBS:process/CHANGELOG.md]
- **R2:** Not established. There are 17 prompt versions, but current late-kill and fabrication rates are null, so deterioration cannot be evaluated. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0, and repeated ranking reversals are not established. [OBS:process/signals.json]
- **R4:** Triggered by 130 iterations, exceeding 40; the alternative metric-line threshold need not be met. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 130 >= 40"
```
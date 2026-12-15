I reviewed the process rules, recent decisions, prompts, and recorded signals. The strongest failure is administrative: rejected experiment dispositions became executable tickets, and a missing review coexists with an approval flag. These inconsistencies are directly documented; their implementation-level causes remain unverified. [OBS:recent/0138-T10-P/apply_log.md] [OBS:recent/0138-T10-P/decision.yaml] [OBS:recent/0138-T10-P/synthesis.md]

### What worked

Iteration 138 stopped the submission-reminder research thread without falsely refuting its scientific question. It also distinguished an observed accounting contribution from a universal performance ceiling, preserving uncertainty rather than manufacturing a negative result. [OBS:recent/0138-T10-P/synthesis.md]

Iterations 142, 143, and 145 recorded failed audits for non-runnable tickets rather than promoting claims. The execution records for iterations 143 and 145 report zero jobs and zero GPU-hours, limiting compute waste after admission failed. [OBS:recent/0142-S7/decision.yaml] [OBS:recent/0143-S7/decision.yaml] [OBS:recent/0145-S7/decision.yaml] [OBS:process/metrics.jsonl]

### Waste and failure patterns

E-0116, E-0118, and E-0119 (tickets containing non-admission dispositions) reached execution despite admitting no experiment. More strikingly, iteration 138 explicitly requested no new ticket, yet its application log created E-0120 (another disposition ticket). Proposal-stage serialization and queue admission should have caught these before executor calls. [OBS:process/CHANGELOG.md] [OBS:recent/0138-T10-P/synthesis.md] [OBS:recent/0138-T10-P/apply_log.md]

Iteration 138 reports that the independent review contained only a usage-limit message, while its decision records `approved: true`. This is an approval-record inconsistency, not evidence that either model deliberately rubber-stamped scientific work. [OBS:recent/0138-T10-P/synthesis.md] [OBS:recent/0138-T10-P/decision.yaml]

E-0049 (the historical Euler acquisition diagnostic) exposes the same broader pattern: its audit rejects endpoint validity, while the retained result JSON says `pass: true`. Human-readable caveats do not reliably constrain machine-readable consumers. [OBS:experiment/audit_codex.md] [OBS:experiment/results/report.json]

The supplied evidence does not establish current citation fabrication, systematic self-preference, or executor bias. Missing evidence should remain unknown rather than become an accusation. [INFER]

### Directive conflicts

The documented process cannot reliably satisfy “decide not to experiment” while treating disposition-shaped preregistration blocks as tickets. It also cannot establish independent approval when the reviewer is unavailable. [INFER]

The common rules require a computed minimum detectable effect before any run, while later pilot guidance permits short runnable designs and defers some rigor. The boundary between exploratory feasibility pilots and effect-testing pilots remains unclear; an explicit scope distinction would prevent inconsistent reviews. [OBS:PROMPT.md] [OBS:process/directives.md] [INFER]

### Proposed changes

These are proposed edits only; this session is read-only.

1. **`prompt-wording` — prevent disposition serialization.** Append to `rloop/prompts/P_propose.md` and `gate_response.md`:  
   “When `no_experiment` is set, emit no `prereg` fence, including administrative dispositions. Explain non-admission in prose and the vote only.”  
   This directly addresses iteration 138. Risk: less structured administrative explanation. Success metric: no disposition-only tickets in subsequent application logs. [OBS:recent/0138-T10-P/apply_log.md]

2. **`gate/budget/rule` — enforce admission consistently.** Add to the process specification:  
   “Before locking or enqueueing, reject contradictory outputs containing both `no_experiment` and preregistrations; request a format correction without dispatching an executor.”  
   Risk: malformed valid proposals wait for repair. Success metric: contradictory-output fixtures create zero tickets, while valid proposals still enqueue. [INFER]

3. **`gate/budget/rule` — distinguish unavailable review from approval.** Add:  
   “A usage-limit response or missing valid verdict records review unavailable, never approved; preserve the draft for resumed review.”  
   The changelog already reports usage-limit handling; verify that it covers approval serialization before adding another mechanism. Risk: temporary review delays. Success metric: unavailable-review fixtures never produce `approved: true`. [OBS:process/CHANGELOG.md] [INFER]

### Roadmap check

- **R1:** Not established. The changelog does not document the required three unchanged, unreverted retro-derived patches. [OBS:process/CHANGELOG.md]
- **R2:** Not established. There are 18 prompt versions, but current late-kill and fabrication rates are null; deterioration cannot be inferred. [OBS:process/signals.json]
- **R3:** Not triggered. Recorded round-two rate is 0.0, and supplied history does not establish repeated ranking reversals. [OBS:process/signals.json]
- **R4:** Triggered: recorded iterations are 117, exceeding 40. Use these supplied signals without silently recomputing a newer snapshot. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 117 >= 40"
```
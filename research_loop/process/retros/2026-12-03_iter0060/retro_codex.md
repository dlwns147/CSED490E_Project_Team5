The reviews caught substantive errors, but execution failures and conflicting process rules still consumed work without resolving research questions. [OBS:recent/0047-T06-S1/synthesis.md] [OBS:process/CHANGELOG.md] The strongest next improvements are consistent rejection handling, explicit pilot instructions, and execution checks before scientific auditing; their benefit remains untested. [INFER]

**1. What worked**

Iteration 47 produced an approved, bounded registration for E-0102 (the fresh Qwen3-4B reward screen), while removing unsupported transfer interpretations and preserving the distinction between pilot observations and claim promotion. Registration succeeded; execution success did not follow. [OBS:recent/0047-T06-S1/decision.yaml] [OBS:recent/0047-T06-S1/synthesis.md]

Iteration 60’s review corrected an overstated Euler precision ceiling, a literature interpretation, and duplication of existing training controls. This is evidence of substantive challenge rather than rubber-stamping. [OBS:recent/0060-S2/synthesis.md]

**2. Waste and late failures**

E-0102 encountered three execution failures because router flags broke the execution bridge. These were infrastructure failures, not failed scientific predictions; a launch-path check before execution auditing should have caught them. The changelog records the bridge fix. [OBS:process/CHANGELOG.md]

E-0049 (the stored Euler acquisition diagnostic) reached auditing despite missing retry costs and inadequate failure semantics. Its retained machine-readable report still contradicted the executor’s infeasibility conclusion. Data availability should have been resolved during design; authoritative outcome consistency should have been resolved at closure. [OBS:experiment/audit_codex.md]

G-0012 (the retired proof recursion-depth ladder) records repeated registrations without a target check because instrumentation and runtime feasibility remained unresolved. Design-stage validation of the execution instrument should have stopped that cycle earlier. [OBS:knowledge/graveyard.jsonl]

The engine records 20 format repairs, but these inputs do not establish their causes or avoidable cost. Likewise, recorded GPU usage of zero is not evidence that no external computation occurred. [OBS:process/signals.json] [INFER]

**3. Failure patterns and directive conflicts**

Iterations 51 and 52 have rejected syntheses followed by ledger edits. Iteration 60 also applied open questions after an unapproved gate, but the solo rules explicitly restrict endorsement requirements to strong status changes. These cases require mode-specific interpretation, not one blanket accusation of bypass. [OBS:recent/0051-S3/decision.yaml] [OBS:recent/0051-S3/apply_log.md] [OBS:recent/0052-T07-S3/decision.yaml] [OBS:recent/0052-T07-S3/apply_log.md] [OBS:rloop/prompts/gate_response.md]

The rulebook says rejected syntheses may be applied anyway, whereas the charter says never apply them. The design prompt requires status-changing experiments and a full template, whereas the pilot directive prohibits promotion and requests short designs. These contradictions obstruct consistent compliance. [OBS:process/PROCESS.md] [OBS:CHARTER.md] [OBS:rloop/prompts/D_design.md] [OBS:process/directives.md]

The records establish corrected citation errors, but not fabrication intent, systematic self-preference, or repeated graveyard violations. [OBS:process/CHANGELOG.md] [OBS:recent/0060-S2/synthesis.md] [INFER]

**4. Proposed exact changes**

These are proposals only; no files were changed.

- **`gate/budget/rule` — rejection handling.** Replace “non-blocking | apply it anyway” in `process/PROCESS.md` with: “non-blocking | retain the rejected artifact; apply no changes from it; continue with previously accepted state.” Specify separately whether solo-mode open-question edits remain permitted. This addresses the documented conflict. Risk: fewer incremental ledger updates. Metric: rejected-output mutations outside explicitly approved exceptions. Human approval required. [INFER]

- **`gate/budget/rule` — pilot distinction.** Replace the status-changing-experiment requirement in `D_design.md` with: “Declare pilot or confirm. Pilots estimate feasibility and accuracy–cost trade-offs without promoting claims. Confirmations use full preregistration, power and audit. Both retain mathematical predictions, measured baselines, complete costs, computed precision and stop conditions.” Risk: pilots become indefinite substitutes for confirmation. Metric: executable pilot admissions and subsequent confirmation decisions. Human approval required. [INFER]

- **`prompt-wording` — execution evidence.** Append to `execute.md`: “Retain a smoke test through the actual routed launch command. If launch fails before experiment execution, report infrastructure failure and leave scientific predictions untested.” Risk: a smoke test misses workload-specific failures. Metric: repeated audits of empty runs. [INFER]

- **`prompt-wording` — ownership and novelty.** Append to `S2_problem.md`: “For each candidate, identify the nearest existing claim and thread; explain the distinct unresolved question or attach the requirement to that thread.” Risk: excessive consolidation suppresses useful alternatives. Metric: review-detected duplicate gaps. [INFER]

**5. Roadmap check**

R1 is not established: the changelog does not document three unchanged, unreverted retro adoptions. R2 is not established: nine prompt versions exist, but current deterioration metrics are null. R3 is not triggered: round-two rate is 0.0, and repeated ranking reversals are not demonstrated. R4 is triggered by 60 iterations exceeding 40. [OBS:process/CHANGELOG.md] [OBS:process/signals.json] [OBS:process/ROADMAP.md]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 60 >= 40"
```
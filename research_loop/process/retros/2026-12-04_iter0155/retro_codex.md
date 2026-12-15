The recent records show useful review corrections, but execution safeguards and accounting remain unreliable. The strongest evidence concerns failed feasibility checks followed by generation, and inconsistent GPU-hour records; the supplied records do not establish current fabrication or reviewer self-preference. This retrospective proposes changes only; no files were modified. [OBS:STATE.yaml] [OBS:recent/0153-T08-A/synthesis.md]

### What worked

- **Iteration 153:** Review prevented a pilot from refuting C-0133, the hypothesis that text comparison misses equivalent construction answers. The final analysis retained the claim’s status and distinguished benchmark correctness from construction validity. This preserved the experiment’s registered limits. [OBS:recent/0153-T08-A/synthesis.md]
- **Iteration 154:** Review added a training-free stopping-bias comparator to the finish-reward reinforcement-learning experiment and restricted the proposed update to one on-policy optimizer step. These changes make the proposed mechanism comparison more interpretable; they are design improvements, not results. [OBS:recent/0154-T06-P/synthesis.md]
- **Iteration 155:** Review replaced terminal confidence with confidence measured at a fixed generation prefix, separating retrospective prediction from information available to a stopping policy. Two experiments were queued without promoting claims. [OBS:recent/0155-T05-P/synthesis.md] [OBS:recent/0155-T05-P/apply_log.md]

### Waste and failure patterns

**Failures were caught after spending compute.** E-0112, the continuation/forcing/restart experiment, reportedly generated after its power check returned infeasible. E-0114, the proof-calibration experiment, continued beyond its feasibility stop and finished budget-incomplete. These are execution-preflight failures, not scientific falsifications. The cheapest countermeasure is enforcing the existing stop before additional requests. [OBS:STATE.yaml] [OBS:recent/0156-T07-D/synthesis.md]

**Accounting undermines resource decisions.** For E-0112, the recorded audit total was 0.0 GPU-hours against an executor-reported 1.446 GPU-hours; for E-0114, it was 7.77 against a reported Slurm total of 2.59 GPU-hours. These are reported discrepancies, not independently reconciled measurements. Duplicate charging across audits is plausible but unverified. [OBS:STATE.yaml] [INFER]

**Review terminology hides unresolved state.** Iteration 155 records a gate with `passed: false` and six major issues, followed by tickets and an approved final decision. One-round review permits this sequence, so it does not itself prove a bypass; however, the records need to distinguish the initial review from the response’s disposition. [OBS:process/metrics.jsonl] [OBS:prev/decision.yaml]

**No demonstrated recent fabrication or self-preference:** aggregate signals provide no current fabrication rate, and agreement cannot establish review quality. The changelog records historical citation-title corrections, which should not be relabelled fabricated papers. [OBS:process/signals.json] [OBS:process/CHANGELOG.md]

### Directive conflicts

The process table still says to apply twice-rejected syntheses, contradicting the charter and documented engine fix. Also, the “fresh generation only” directive conflicts with iteration 155’s newly queued stored-bank diagnostics. The latter needs an explicit scope decision; neither cheap computation nor reviewer agreement resolves it. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md] [OBS:process/directives.md] [OBS:recent/0155-T05-P/apply_log.md]

### Proposed changes

1. **`prompt-wording`: enforce existing feasibility stops.** In `rloop/prompts/execute.md`, replace “Before anything else, run the pipeline…” with:  
   > “Run CPU prerequisites first, then only the registered dry run. Before further generation, record each prerequisite’s outcome and evidence path. A failed power, fixture or budget-feasibility prerequisite stops execution; report infeasible and return for redesign.”  
   This addresses the reported execution failures. Risk: ambiguous prerequisites could block useful dry runs. Metric: requests issued after a failed prerequisite, with a target of zero. [INFER]

2. **`prompt-wording`: preserve pilot interpretation.** Append to `rloop/prompts/S8_analyze.md`:  
   > “Separate numerical threshold crossing, audit validity and permission to change claim status. A pilot prohibiting status changes produces a screening note only.”  
   This addresses iteration 153’s attempted overclaim. Risk: repetitive reporting. Metric: pilot status changes rejected during review. [INFER]

3. **`gate/budget/rule`—human approval required:** add to the process’s measured-compute rule:  
   > “Charge each physical allocation once using stable allocation and attempt identifiers. Re-audits do not add compute. Missing measurements remain unknown; reconcile discrepancies before reporting remaining budget.”  
   Risk: shared allocations need explicit apportionment. Metric: unresolved accounting discrepancies. [INFER]

4. **`prompt-wording`: reconcile obsolete documentation.** Replace “apply it anyway” with “do not apply strong changes or queue experiments from a twice-rejected synthesis.” This matches the documented fix. Risk: documentation may still diverge from unavailable engine code. Metric: documentation–engine discrepancy checks. [OBS:process/CHANGELOG.md]

### Roadmap check

- **R1:** Not demonstrated; the changelog does not establish three unchanged, unreverted retro patches.
- **R2:** Not demonstrated; 18 prompt versions exist, but missing comparison rates prevent establishing deterioration.
- **R3:** Not triggered by signals: round-two rate is 0.0; repeated ranking failures are not established.
- **R4:** Triggered: 155 iterations exceed 40. [OBS:process/CHANGELOG.md] [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 155 >= 40"
```
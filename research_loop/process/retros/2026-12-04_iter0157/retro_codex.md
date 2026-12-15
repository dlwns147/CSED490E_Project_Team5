I reviewed the recent decisions, process history, prompts, and recorded metrics. Reviews corrected consequential interpretation errors, but missing human labels and infrastructure failures still consume research cycles. R4’s reporting trigger is met; the other roadmap triggers are not established by the supplied evidence. [OBS:recent/0203-T07-D/synthesis.md] [OBS:process/CHANGELOG.md] [OBS:process/signals.json]

## What worked

- **Iteration 199** kept cache-accounting sensitivity within the existing inference-method thread and queued E-0139 (stored-request cost replay), rather than opening another research thread. Iteration 204 records a passed audit with no fix rounds; this establishes successful execution, not a method advantage. [OBS:recent/0199-T05-P/decision.yaml] [OBS:process/metrics.jsonl]
- **Iteration 203** separated proof-judge reliability from the reliability of Claude’s invalid-proof flags, and restricted any adequacy conclusion to the accepted-proof bank. Those changes prevent a finite-bank diagnostic from licensing general proof-accuracy claims. [OBS:recent/0203-T07-D/synthesis.md]
- **Iteration 205** records a passed audit for E-0140 (human-label scoring redesign), while recording no scientific verdict. Execution success therefore did not automatically become claim support. [OBS:recent/0205-S7/decision.yaml] [OBS:process/metrics.jsonl]

## Waste and failure patterns

E-0102 (small-model exploratory screen) survived repeated infrastructure and audit cycles before closure because its checker-fixture gate had not passed and interrupted-calibration tokens were lost. The executor’s initial sanity and logging checks should have caught these prerequisites before substantive generation; bridge failures also incorrectly consumed repair opportunities. [OBS:process/CHANGELOG.md]

The proof thread still lacked human adjudication at iteration 203, with its request pending since iteration 187. Scoring redesign was useful, but further interpretation cannot replace those labels; future work should resume on new evidence rather than repeatedly revisit the dependency. [OBS:recent/0203-T07-D/decision.yaml] [INFER]

Context remains expensive despite earlier slimming changes: the iteration-203 review records 383,268 input tokens, including 328,064 cached tokens, for one call. This warrants narrower bundles, but does not establish monetary waste because that row’s dollar cost is null. [OBS:process/metrics.jsonl]

A concrete guard loophole appears in the scoring redesign: the prior `no_leak` check ended in `or True`. Replacing it with an actual assertion and a deliberately leaking negative fixture is more useful than another general admonition about blinding. [OBS:recent/0203-T07-D/synthesis.md] [INFER]

The supplied recent records do not establish fabricated citations, ignored graveyard conditions, or systematic self-preference. Agreement fields alone cannot establish rubber-stamping; iteration 203 documents substantive corrections. [OBS:recent/0203-T07-D/synthesis.md] [INFER]

## Directive conflicts and exact proposed changes

These are **unapplied proposals**: this workspace permits reads only.

1. **`prompt-wording` — respect Codex’s review-only role.**  
   In `rloop/prompts/audit.md`, replace “Recompute a few” with: “Inspect retained per-item calculations and independently produced check outputs. Do not execute calculations or create labels; request executor-produced evidence when a decision-relevant check is missing.” The current wording conflicts with PROMPT’s prohibition on Codex measurements. Risk: greater dependence on retained checks. Success metric: audit calls producing new measurements remain zero. [OBS:rloop/prompts/audit.md] [OBS:PROMPT.md]

2. **`prompt-wording` — make missing evidence explicit.**  
   Append to `rloop/prompts/D_design.md`: “Separate tooling readiness from scientific readiness. Name each unavailable human input, its delivery artifact, and the event that enables scoring; successful self-tests do not satisfy that dependency.” Risk: redundant reporting. Success metric: no proof-accuracy conclusion precedes the required adjudication. [OBS:recent/0203-T07-D/synthesis.md]

3. **`gate/budget/rule` — event-driven waiting; requires human approval.**  
   Add to the process rules: “After tooling passes, a thread awaiting human labels resumes only when labels arrive, a registered deadline expires, or independent decision-relevant evidence arrives.” Risk: overlooked partial evidence; preserve an explicit override with a reason. Success metric: fewer calls with unchanged dependencies, without delayed analysis of new evidence. [OBS:recent/0203-T07-D/decision.yaml] [INFER]

4. **`prompt-wording` — distinguish runner failure from design failure.**  
   Append to `rloop/prompts/execute.md`: “Report shell, environment-variable, and resource-routing failures separately from scientific infeasibility; retain the failed command and corrected invocation.” The changelog documents all three in the new pre-run path. Risk: misclassification; require concrete error evidence. Success metric: fewer infrastructure-only redesigns. [OBS:process/CHANGELOG.md]

## Roadmap check

- **R1:** Not established; the changelog does not identify three unchanged, unreverted retro-derived patches. [OBS:process/CHANGELOG.md]
- **R2:** Not established; 20 prompt versions exist, but current late-kill and fabrication rates are null, preventing the required deterioration comparison. [OBS:process/signals.json]
- **R3:** Not triggered by signals: round-two rate is 0.0 versus 0.3; supplied decisions do not establish repeated ranking reversals. [OBS:process/signals.json] [INFER]
- **R4:** Triggered by 157 recorded iterations, exceeding 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 157 >= 40"
```
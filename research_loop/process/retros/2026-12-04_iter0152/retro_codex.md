I reviewed the recent decisions, process records, and prompts. The clearest failures are unenforced feasibility stops and inconsistent compute accounting; these are documented, although their implementation causes remain unverified. A separate policy conflict allowed a pilot to change a claim despite its explicit prohibition. [OBS:recent/0148-T06-A/decision.yaml] [OBS:recent/0149-T07-A/decision.yaml] [OBS:recent/0151-T05-A/synthesis.md]

## What worked

Iteration 148 parked the capped-attempt continuation hypotheses after E-0112 (Qwen3-4B continuation versus forcing or restarting) proved too imprecise for a feasible decisive rerun. Iteration 149 classified E-0114 (proof-generation calibration) as infeasible rather than treating its unfinished comparisons as falsifications. These dispositions preserve useful descriptive evidence without claiming decisive results. [OBS:recent/0148-T06-A/synthesis.md] [OBS:recent/0149-T07-A/decision.yaml]

Iteration 151 kept C-0174 (whether delivered tool outputs contain recoverable answers) open despite rejecting one specific printed-integer reader. That scope distinction avoids generalizing a narrow negative result to every possible reader. [OBS:recent/0151-T05-A/synthesis.md]

## Waste and failure patterns

E-0112 continued after its power gate returned “infeasible”; E-0114 continued after its runtime projection failed. Both should have stopped during execution pre-flight, before full generation. The records report 1.446 GPU-hours for the former execution and 2.59 GPU-hours for the latter Slurm allocation, versus audit totals of 0.0 and 7.77 GPU-hours respectively. These are reported discrepancies, not independently reconciled measurements. [OBS:recent/0148-T06-A/decision.yaml] [OBS:recent/0149-T07-A/decision.yaml]

Non-admission dispositions were also queued as experiments: E-0116, E-0118, and E-0119 were subsequently reported unexecuted. Ticket admission should have caught these before executor calls. [OBS:process/CHANGELOG.md]

The latest proof-analysis gate records `passed: false`, while the decision records synthesis `approved: true`. This does not establish an unauthorized strong claim change, but it makes approval semantics ambiguous. Store review outcome separately from permission to continue. [OBS:process/metrics.jsonl] [OBS:recent/0149-T07-A/decision.yaml]

Early review records show self-preference by both models; they do not establish a current bias rate. I found no basis in the inspected recent decisions to allege fabricated citations or systematic rubber-stamping. [OBS:process/metrics.jsonl] [INFER]

## Directive conflicts

The pilot rule forbids claim changes, yet iteration 151 killed C-0191 (last-printed-integer fallback) despite acknowledging the preregistration’s “no claim changes” clause. Reviewer agreement cannot resolve this policy contradiction; operational abandonment and formal claim status must remain separate. [OBS:recent/0151-T05-A/synthesis.md] [OBS:recent/0151-T05-A/apply_log.md]

The process escalation table still says to apply a twice-rejected synthesis, contradicting the recorded safeguard against doing so. This stale instruction invites recurrence even if the engine currently protects against it. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

## Proposed exact changes

These are reviewable proposals; no files were modified in this read-only session.

1. **`prompt-wording` — execution stops.** Append to `rloop/prompts/execute.md`, rule 4:  
   > “A failed preregistered power or runtime gate terminates execution before further generation. Preserve the failed gate artifact and report infeasible; exploratory value does not authorize continuation.”

   This addresses the two documented overruns. Risk: ambiguous gate outputs cause unnecessary stops. Metric: generation requests issued after a failed mandatory gate. [INFER]

2. **`gate/budget/rule` — idempotent accounting; requires human approval.** Add to the process’s measured-compute rule:  
   > “Charge each scheduler allocation once using its immutable job identity. Audit retries reference existing charges; unresolved discrepancies remain explicit and never become measured zero.”

   Risk: inconsistent job identifiers. Metric: reconciled allocation totals versus ledger charges, including audit retries. [INFER]

3. **`prompt-wording` — pilot dispositions.** Append to `rloop/prompts/S8_analyze.md`:  
   > “When the preregistration prohibits claim changes, interpret KILL as an operational stop recommendation only; emit no strong claim-status mutation.”

   Risk: operational stops need clearer reporting. Metric: pilot-prohibited status mutations. [INFER]

4. **`prompt-wording` — admission and rejection.** Append to `P_propose.md`:  
   > “Never encode NOT ADMITTED or no_experiment dispositions inside a prereg block.”

   Replace the stale escalation-table action with “Do not apply rejected changes; escalate.” Risk: omitted valid tickets. Metrics: unexecuted disposition tickets and rejected changes applied. [INFER]

## Roadmap check

- **R1:** Not established; the changelog does not document three unchanged, unreverted retro applications. [OBS:process/CHANGELOG.md]
- **R2:** Not established; 18 prompt versions exist, but missing comparison values prevent demonstrating deterioration. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0, and repeated ranking failures are not established. [OBS:process/signals.json]
- **R4:** Triggered: 152 iterations exceed its 40-iteration threshold. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 152 >= 40"
```
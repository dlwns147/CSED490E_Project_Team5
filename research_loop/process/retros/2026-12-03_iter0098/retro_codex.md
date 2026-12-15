The records show useful safeguards, but preventable design and execution failures still consume iterations. The strongest recent example is a proof pilot whose CPU test caught an ineffective decision rule before GPU generation. Only roadmap item R4 meets its documented trigger; the available signals cannot establish whether recent prompt changes improved research throughput. [OBS:recent/0111-T07-A/synthesis.md] [OBS:process/signals.json]

## What worked

- **Iteration 111:** E-0108 (proof restart screen) remained **infeasible**, rather than being called falsified. Its stored synthetic test reported a 5% discontinuation rate across 300 replications at zero true utility gain, against the required 80%, with 40 problems. The CPU safeguard prevented GPU expenditure on that design. [OBS:recent/0111-T07-A/synthesis.md]
- **Iterations 96 and 101:** proposal stages produced locked tickets for E-0112 (continue-versus-force screen) and E-0113 (first-reminder restart screen). This demonstrates conversion of designs into queued experiments, although it does not establish completed throughput. [OBS:recent/0096-T06-P/apply_log.md] [OBS:recent/0101-T10-P/apply_log.md]
- **Iteration 110:** E-0107 (fresh Euler trace experiment) passed audit while its engine verdict remained `none`; audit acceptance did not automatically establish a method benefit. [OBS:process/metrics.jsonl]

## Waste and failure patterns

E-0108’s discontinuation rule should have been challenged at proposal review: the analysis explicitly acknowledges that Codex pre-flight missed the conflict between sample size and decision sensitivity. The replacement should be one prespecified comparison, or explicitly permitted calibration, rather than another broad grid with an ineffective kill rule. [OBS:recent/0111-T07-A/synthesis.md] [INFER]

E-0102 (small-model screen) underwent repeated bridge-related failures before closing as exploratory because calibration costs were lost and checker fixtures had not passed. Infrastructure retries and scientific audit repairs were conflated; an executable bridge smoke test and durable cost records should have preceded generation. [OBS:process/CHANGELOG.md]

The changelog identifies an operational throughput failure: `rloop cycle` defaulted to one idea iteration per invocation. More proposal generation would not have repaired that scheduler behavior. [OBS:process/CHANGELOG.md]

Iteration 98 corrected an overly broad prior-work exclusion after review. This supports retaining adversarial novelty review, but does not establish fabricated citations, systematic rubber-stamping, self-preference, or ignored graveyard conditions. Those patterns remain unproven in the inspected records. [OBS:prev/synthesis.md] [INFER]

## Directive conflicts

The process document still says twice-rejected syntheses are applied, conflicting with its own newer protections and the recorded project rule against applying rejected syntheses. The executor prompt also says both “one real item first” and “known-answer / sanity test first,” leaving execution order ambiguous. [OBS:process/PROCESS.md] [OBS:rloop/prompts/execute.md]

The proposed calibration-only proof redesign needs explicit reconciliation with the common prohibition on running underpowered PoCs; silently treating a calibration exception as approved would change a gate. [OBS:PROMPT.md] [OBS:recent/0111-T07-A/synthesis.md] [INFER]

## Proposed exact changes

These are reviewable proposals; no files were modified.

1. **`prompt-wording` — decision sensitivity.** Append to `rloop/prompts/gate_review.md`, P question 2:  
   > “For each win or kill rule, identify its threshold, independent sampling unit, multiplicity and planned operating probability. Compare these with the supplied sizing evidence; unknown variance is not evidence of adequate sensitivity.”

   This addresses the E-0108 miss. Risk: longer reviews. Success metric: fewer post-admission failures of decision-rule sanity tests, without increased review rounds. [INFER]

2. **`prompt-wording` — execution order.** Replace “Before anything else” in `execute.md` rule 2a with:  
   > “After input validation and applicable offline sanity tests, but before bulk generation”.

   This resolves the ordering conflict. Risk: some fixtures need real outputs; “applicable offline” preserves that distinction. Success metric: fewer runs generating before required fixtures pass. [INFER]

3. **`prompt-wording` — rejected synthesis documentation.** Replace “apply it anyway” in `process/PROCESS.md` with:  
   > “Do not apply rejected strong claim changes or queue rejected preregistrations; continue through the documented recovery path.”

   This documents existing protections. Risk: documentation may still diverge from implementation. Success metric: rejected-synthesis regression checks preserve the ledger and queue. [INFER]

4. **`gate/budget/rule` — calibration exception; requires human approval.** Add:  
   > “A calibration-only pilot may estimate unknown paired variance within a frozen budget, but cannot promote or kill a hypothesis; any decision experiment requires separate sizing.”

   Risk: endless calibration. Success metric: subsequent executable decision designs rather than repeated calibration tickets. [INFER]

## Roadmap check

- **R1:** Not established; the changelog does not document three unchanged, unreverted retro adoptions. [OBS:process/CHANGELOG.md]
- **R2:** Not established; 16 prompt versions exist, but current late-kill and fabrication rates are null. [OBS:process/signals.json]
- **R3:** Not triggered; round-two rate is 0.0, with no demonstrated repeated ranking reversal. [OBS:process/signals.json]
- **R4:** Triggered by 98 iterations, exceeding 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 98 >= 40"
```
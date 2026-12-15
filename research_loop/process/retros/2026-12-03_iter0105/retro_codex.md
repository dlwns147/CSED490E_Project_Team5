The strongest process improvement is catching unusable experiments before generation; the remaining weaknesses are inconsistent instructions and stale status summaries. Recent records support those conclusions, but do not establish systematic reviewer bias or worsening citation quality. [OBS:recent/0111-T07-A/synthesis.md] [OBS:process/PROCESS.md] [OBS:process/signals.json]

## What worked

- **Iteration 102:** E-0108 (the proof-restart screen) stopped before GPU generation because its synthetic test exposed an ineffective discontinuation rule. **Iteration 111** correctly classified the experiment as infeasible, rather than treating an untested method as falsified. [OBS:recent/0102-S7/decision.yaml] [OBS:recent/0111-T07-A/synthesis.md]
- **Iteration 105:** the reader-comparison analysis parked unsupported extensions without promoting the underlying hypotheses. The apply log preserves that distinction. [OBS:recent/0105-T08-A/apply_log.md]
- **Iteration 101:** the first-reminder restart proposal became a locked experiment ticket, E-0113, and its literature searches were recorded—concrete progress beyond another design discussion. [OBS:recent/0101-T10-P/apply_log.md]

## Waste and failure patterns

E-0108’s sizing problem should have been caught during design review: iteration 111 explicitly acknowledges that the preregistration’s own minimum detectable effect exceeded its useful-effect threshold. The CPU test prevented generation waste, but not the preceding design and review work. [OBS:recent/0111-T07-A/synthesis.md]

Repeated design rejections across iterations 62–84 and infrastructure failures in E-0102 (the small-model screen) consumed review cycles without resolving scientific uncertainty. One-round proposal reviews and execution-failure classification already address these problems; adding another review layer would be a poor counter-proposal. [OBS:process/CHANGELOG.md] [INFER]

Status propagation remains unreliable: iteration 111’s research overview calls E-0107 (fresh Euler logging) non-passing, while iteration 110 records a passed audit. Concurrent completion could explain the discrepancy; the remedy is timestamped reconciliation, not attributing dishonesty. [OBS:recent/0111-T07-A/synthesis.md] [OBS:recent/0110-S7/decision.yaml] [INFER]

The rulebook still says a twice-rejected synthesis is applied anyway, contradicting the documented rejection safeguard. Historical title-verification defects were repaired; the supplied records do not establish current fabricated citations, ignored graveyard entries, rubber-stamping, or self-preference. Agreement rates alone cannot establish those failures. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md] [INFER]

## Directive conflicts

The analysis prompt requests recomputation, while the project role restriction prohibits Codex from producing new measurements. Also, generic analysis instructions permit strong claim changes without explicitly carrying forward the pilot-tier prohibition on claim promotion. Both conflicts can be removed without weakening scientific review. [OBS:rloop/prompts/S8_analyze.md] [OBS:process/directives.md] [INFER]

## Proposed changes

These are reviewable proposals; no files were changed in this read-only session.

1. **`prompt-wording` — enforce role separation.** In `rloop/prompts/S8_analyze.md`, replace “Recompute key numbers from raw files where possible” with:  
   “Claude recomputes key numbers. Codex inspects stored results, code and provenance; requests any missing calculation from Claude; and produces no new measurements.”  
   This resolves the explicit role conflict. Risk: missing calculations may delay review. Success metric: role-violation findings in analysis audits. [OBS:rloop/prompts/S8_analyze.md] [OBS:process/directives.md]

2. **`prompt-wording` — distinguish decision power from calibration.** Append to the decisiveness paragraph in `gate_review.md`:  
   “For each win or kill rule, inspect its operating characteristics at the registered useful effect, including multiplicity. If these are unknown, require a bounded calibration purpose and an explicit next decision; do not describe the pilot as decisive.”  
   This targets E-0108’s missed design flaw. Risk: overengineering pilots; retain the existing single review round. Metric: experiments stopped for foreseeable decision-rule failures. [OBS:recent/0111-T07-A/synthesis.md]

3. **`prompt-wording` — reconcile status and tier.** Append to `S8_analyze.md`:  
   “Before finalizing an overview, reconcile experiment statuses against the latest supplied audit decisions and report unresolved timestamp conflicts. Pilot outcomes prioritize follow-up experiments; they do not promote claims.”  
   Risk: incomplete bundles remain unresolved. Metrics: stale-status corrections and pilot-derived strong-status changes. [OBS:recent/0110-S7/decision.yaml] [OBS:CHARTER.md]

4. **`gate/budget/rule` — approval required.** Replace the rulebook’s twice-rejected-synthesis default “apply it anyway” with “Do not apply strong claim changes or queue experiments from the rejected synthesis; record the escalation.” This aligns the documented rule with the recorded safeguard. Risk: prose and engine behavior may still differ; validate with a rejected-synthesis fixture. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

## Roadmap check

- **R1:** Not established; the changelog does not document the required three unchanged, unreverted retro applications. [OBS:process/CHANGELOG.md]
- **R2:** Not established; 16 prompt versions exist, but current deterioration metrics are null. [OBS:process/signals.json]
- **R3:** Not triggered by signals: round-two rate is 0.0; repeated ranking failures are not demonstrated. [OBS:process/signals.json]
- **R4:** Triggered by 105 iterations exceeding 40. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 105 >= 40"
```
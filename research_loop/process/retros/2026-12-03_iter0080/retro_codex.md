I reviewed the recent decisions, prompts, ledger and process telemetry. Review caught substantive errors, but rejected designs repeatedly returned to proposal stages without measurements. Queue-state contradictions are directly documented; whether individual rejections were excessive remains uncertain because the final review files are absent. [OBS:recent/0076-T07-P/decision.yaml] [OBS:recent/0080-T08-D/decision.yaml] [INFER]

**What worked**

Iteration 79 corrected unsupported replay guarantees, separated directly executed outcomes from conditional reconstruction, and withdrew an incorrect power calculation that ignored between-problem variation. Its revised design became E-0103 (the capped-run replay instrument check), with a locked, queued preregistration. This demonstrates successful admission after substantive correction, not experimental validation. [OBS:recent/0079-T05-P/synthesis.md] [OBS:recent/0079-T05-P/apply_log.md]

Iteration 80 corrected the reader comparison’s mathematical specification: the shortness score stays fixed across readers, while unresolved validity labels enter bounds. These are useful design corrections, although the experiment was not admitted. [OBS:recent/0080-T08-D/synthesis.md] [OBS:recent/0080-T08-D/apply_log.md]

**Target-specific implications**

### C-0155 — Reference parsing adds nothing beyond public schema

The redesigned comparator uses quoted public specifications instead of four format prefixes. However, no admitted comparison establishes negligible parser effects; the hypothesis remains untested. [OBS:recent/0080-T08-D/synthesis.md] [OBS:recent/0080-T08-D/apply_log.md]

### C-0156 — Reference shape improves reward alignment with validity

The redesign distinguishes validity of the submitted answer from checker acceptance and bounds unresolved labels. This repairs the proposed measurement, without establishing improved reward alignment. [OBS:recent/0080-T08-D/synthesis.md]

### C-0157 — Reference shape merges majority-vote classes

The design now separates insufficient eligibility, subthreshold merging and violations of the predicted partition relationship. No new outcome is available. [OBS:recent/0080-T08-D/synthesis.md]

**Waste and failure patterns**

Iteration 76 reports an eighth proof-design round without measurement; iterations 77 and 80 also ended with rejected preregistrations and invalid analysis-stage votes. This is documented design churn, not evidence of late scientific falsification. Executability and budget accounting should have been resolved during initial preparation and pre-flight. [OBS:recent/0076-T07-P/decision.yaml] [OBS:recent/0077-T05-P/decision.yaml] [OBS:recent/0080-T08-D/decision.yaml] [INFER]

A concrete state error survived rejection: C-0024 (reader changes can alter policy utility) says “two queued” experiments in its ledger notes, although iteration 80’s apply log says neither was queued. [OBS:knowledge/claims.jsonl] [OBS:recent/0080-T08-D/apply_log.md]

Telemetry is ambiguous: iteration 79 records gate `passed: false`, final synthesis `approved: true`, and ticket creation. The gate field may describe the initial review; the records do not establish an admission bypass. Likewise, `agreed: true` accompanies invalid owner votes, so agreement cannot establish independent endorsement. [OBS:process/metrics.jsonl] [OBS:recent/0079-T05-P/decision.yaml] [OBS:recent/0080-T08-D/decision.yaml] [INFER]

The supplied records do not establish recent citation fabrication, graveyard violations, rubber-stamping or self-preference. [INFER]

**Directive conflicts**

The quick-pilot directive conflicts with blanket requirements for power calculations “before any run” and full preregistration templates. The documented rulebook also says twice-rejected syntheses are applied anyway, conflicting with the charter’s prohibition and later changelog fixes. These inconsistencies need explicit reconciliation. [OBS:process/directives.md] [OBS:rloop/prompts/_common.md] [OBS:rloop/prompts/D_design.md] [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

**Proposed changes — reviewable wording, not applied**

1. **`prompt-wording`**, append to `gate_response.md`: “Describe experiments as proposed until ticket creation is recorded. Never describe planned execution as completed or queued.” This addresses iteration 80’s false queue note. Risk: additional verbosity. Metric: queue assertions contradicted by apply logs. [INFER]

2. **`gate/budget/rule` — human approval required**, replace `_common.md` rule 11’s opening: “Before efficacy runs, compute detectable effect from relevant calibration. Bounded preparation runs may estimate feasibility and variance without an efficacy-power gate; they cannot promote claims.” Retain budget enforcement and pre-flight. Risk: relabelling efficacy work as preparation. Metric: preparation-to-execution delay alongside unauthorized efficacy conclusions. [INFER]

3. **`gate/budget/rule` — human approval required**, replace `PROCESS.md`’s rejected-synthesis default: “Retain rejected drafts for review; apply no ledger mutations or preregistrations from them.” Risk: useful corrections wait for separate approval. Metric: rejected drafts producing canonical mutations. [INFER]

4. **`prompt-wording`**, append to `gate_review.md`: “Identify the exact artifact and smallest sufficient correction for each major issue; distinguish initial rejection from final disposition.” Risk: checklist overhead. Metric: repeated unresolved objections and ambiguous final admission records. [INFER]

**Roadmap check**

R1 is unproven: the changelog does not document three unchanged, unreverted retro adoptions. R2 is unproven despite 11 prompt versions because current comparison rates are null. R3 is unmet: round-two rate is 0.0, without documented repeated ranking reversals. R4 triggers through 80 iterations, independently of its 796 metric lines. [OBS:process/CHANGELOG.md] [OBS:process/signals.json] [OBS:process/ROADMAP.md]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 80 >= 40"
```
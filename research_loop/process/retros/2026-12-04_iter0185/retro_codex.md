The recent records show useful restraint: failed preparation checks did not become scientific refutations, and the latest Part B launcher enforced its stop condition. [OBS:recent/0185-T06-A/apply_log.md] [OBS:experiment/code/e0130_lane.sh] The main avoidable cost is discovering defective acceptance tests during execution rather than design; this conclusion is supported by recent records, but the supplied signals cannot establish a worsening trend. [INFER]

## What worked

- **Iterations 178 and 185:** E-0130, the finish-only training transfer pilot, stopped before GPU work after its coverage check failed. C-0221, the hypothesis that training improves finishing on unseen families, remained hypothesized rather than being refuted by an unexecuted experiment. [OBS:experiment/audit.json] [OBS:recent/0185-T06-A/apply_log.md]
- **Iteration 182:** E-0131, the proof-grader length-bias reanalysis, produced no estimate after a sanity-test failure. Its analysis identified a mismatch between planted-effect variance and null variance, and preserved claim statuses. This is a concrete repair target rather than another research hypothesis. [OBS:recent/0182-T08-A/synthesis.md] [OBS:recent/0182-T08-A/apply_log.md]

## Waste and failure patterns

E-0130 certified interval coverage with a different bootstrap configuration from its planned analysis. E-0131 compared simulation spread under different generating distributions. Both incompatibilities belonged in design review before registration; execution correctly exposed them, but another redesign cycle was required. [OBS:recent/0185-T06-A/synthesis.md] [OBS:recent/0182-T08-A/synthesis.md]

The iteration-185 owner call recorded 1,242,762 input tokens, including 1,148,708 cached tokens, and 19,059 output tokens for an analysis that returned to redesign. These are recorded usage counters, not uncached billing totals; they nevertheless motivate shorter repair reports. [OBS:process/metrics.jsonl]

There is a concrete guard loophole: the changelog records non-admission dispositions being emitted as preregistration blocks and consequently queued as experiments. The counter-proposal is to keep dispositions outside executable blocks and validate admission separately. [OBS:process/CHANGELOG.md]

There is insufficient recent evidence to diagnose fabricated citations, ignored graveyard entries, rubber-stamp review, or self-preference. In particular, an owner decision marked `agreed: true` is not independent reviewer agreement. [OBS:process/metrics.jsonl] [INFER]

## Directive conflicts

The supplied audit prompt requests “Recompute a few,” while the project role restriction prohibits Codex from producing new measurements. The audit prompt should explicitly require inspection of existing calculations instead. [OBS:rloop/prompts/audit.md] [OBS:process/directives.md]

The process document still says a twice-rejected synthesis may be applied, while the changelog records safeguards against that behavior. This documentation conflict should be corrected without changing the safeguard. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

## Proposed exact changes

1. **`prompt-wording` — append to `D_design.md`:**  
   “For simulation-based gates, specify the generating distribution, analysis implementation, resampling settings, replication count, and acceptance criterion. Explain any difference between calibration and analysis.”  
   This addresses both failed tests above. Risk: longer designs. Success metric: fewer execution failures caused by mismatched calibration and analysis. [INFER]

2. **`gate/budget/rule` — human approval required:**  
   “A redesign that relaxes a failed acceptance threshold must record the original threshold, scientific rationale, calibration uncertainty, and approval before registration; passing observed diagnostics is not sufficient justification.”  
   Iteration 185 proposes lowering E-0130’s coverage threshold from 0.93 to 0.91. More replications address simulation noise; they do not alone justify accepting lower coverage. Risk: delayed pilots. Success metric: no unapproved threshold relaxations. [OBS:recent/0185-T06-A/synthesis.md] [INFER]

3. **`prompt-wording` — append to `D_design.md`:**  
   “Emit no prereg block for a disposition that requests no experiment.”  
   Risk: accidentally omitting an intended ticket. Success metric: no non-admission dispositions reaching execution. [INFER]

4. **`prompt-wording` — replace audit item 5’s final sentence:**  
   “Inspect stored calculations and traces; request executor-produced checks when verification requires new computation or labels.”  
   Risk: slower verification. Success metric: no auditor-generated measurements. [INFER]

These are reviewable proposals; no files were changed.

## Roadmap check

- **R1:** Not established: the changelog does not document three unchanged retro-derived patches with no reversions. [OBS:process/CHANGELOG.md]
- **R2:** Not established: 18 prompt versions exist, but missing comparison values prevent demonstrating deterioration. [OBS:process/signals.json]
- **R3:** Not triggered: round-two rate is 0.0, and supplied records do not establish repeated ranking reversals. [OBS:process/signals.json]
- **R4:** Triggered: 185 iterations exceed its 40-iteration threshold. [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 185 >= 40"
```
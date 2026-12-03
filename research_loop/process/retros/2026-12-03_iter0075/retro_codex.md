The recent records show useful scientific corrections, but repeated design reviews still fail to produce executable experiments. [OBS:recent/0075-T08-P/synthesis.md] [OBS:recent/0076-T07-P/decision.yaml] The strongest process problem is the missing route from a text-only proposal to the dry-run evidence required for admission; the evidence does not justify simply weakening review. [INFER] This retrospective uses supplied records only; no measurements or file changes were made.

**What worked**

Iteration 75 separated reference access, reward changes, and alignment with mathematical correctness in E-0102 (the fresh Qwen3-4B MathConstruct reward screen). It replaced an unrestricted-parser comparison with a public-schema comparison and retained unresolved adjudications as bounds. These are substantive design corrections, not experimental findings. [OBS:recent/0075-T08-P/synthesis.md]

Iterations 70, 71, 72, 75 and 76 withheld rejected experiments from the queue. Iteration 75 also correctly remained in redesign instead of advancing to analysis without results. [OBS:recent/0070-T08-P/apply_log.md] [OBS:recent/0071-T07-P/apply_log.md] [OBS:recent/0072-T05-P/apply_log.md] [OBS:recent/0075-T08-P/decision.yaml] [OBS:recent/0076-T07-P/apply_log.md]

**Waste and failure patterns**

Iteration 76 reports an eighth proof-design round without measurement. Its synthesis call alone recorded 19,500 output tokens and 110.35 seconds, yet the design remained unqueued. This identifies repeated drafting cost, not the total cost attributable to avoidable review. [OBS:recent/0076-T07-P/decision.yaml] [OBS:process/metrics.jsonl]

The graveyard’s G-0012 (the abandoned Lean resource ladder) records repeated registrations without a target check because instrumentation and budget enforcement never cleared. Instrument feasibility should have been settled before repeated scientific registrations. [OBS:knowledge/graveyard.jsonl] [INFER]

Current evidence shows substantive criticism, not rubber-stamping. Self-preference and executor bias remain unestablished. The latest fabrication-rate signal is unavailable, so an improvement or deterioration cannot be inferred. [OBS:recent/0075-T08-P/synthesis.md] [OBS:process/signals.json]

**C-0155 — Reference parser adds nothing beyond public schema**

The ledger still says sparse parse-status changes imply negligible effects across several reward endpoints. The revised synthesis itself explains that rank changes and majority membership need separate bounds. The durable claim therefore retains an implication the review already qualified. [OBS:knowledge/claims.jsonl] [OBS:recent/0075-T08-P/synthesis.md]

**C-0156 — Reference shape improves reward alignment**

Independent correctness adjudication is now distinguished from agreement with the recorded grader. No supplied experiment establishes the effect; this distinction must carry into the training thread’s interpretation. [OBS:recent/0075-T08-P/synthesis.md]

**C-0157 — Reference shape merges majority classes**

The revised design appropriately separates partition coarsening on commonly parsed answers from parse-domain changes and actual majority membership. No new result is available. [OBS:recent/0075-T08-P/synthesis.md]

**Directive conflicts**

The pilot directive requests a short design and quick pre-flight, but `D_design.md` requests full preregistration and claim-changing outcomes for every target. The supplied process also requires pre-admission executability while separating text-only design from implementation. These requirements lack a usable preparation path. [OBS:process/directives.md] [OBS:rloop/prompts/D_design.md] [OBS:process/PROCESS.md]

The latest directive forbids stored-row diagnostics, whereas iteration 75 proposes replaying fresh calibration outputs. Whether evaluation validation is exempt remains unresolved; attaching work to a running experiment does not itself establish permission. [OBS:process/directives.md] [OBS:recent/0075-T08-P/decision.yaml]

**Proposed changes — exact text, not applied**

- **`prompt-wording`:** Append to `gate_response.md`: “Before finalizing, reconcile each revised claim’s statement, predictions and falsified_by with the accepted corrections; do not leave superseded implications in ledger blocks.” This addresses C-0155. Risk: extra text; metric: contradictions between revised prose and applied claims. [INFER]
- **`gate/budget/rule`:** Add to the process: “A preparation-only ticket may authorize Claude to implement fixtures and a bounded, logged dry run before scientific admission. It permits no claim promotion or main experiment; admission still requires passing artifacts.” This addresses the iteration-75 stall. Risk: preparation expanding into experimentation; metric: repeated design calls before valid admission and preparation overruns. Requires human approval. [INFER]
- **`prompt-wording`:** Replace the universal claim-changing requirement in `D_design.md` with: “Declare pilot or confirmation. Pilots report diagnostic outcomes without promotion; confirmations specify claim transitions and full power requirements.” Risk: misclassifying confirmations; metric: pilot-promotion violations and tier-related rejections. [INFER]
- **`prompt-wording`:** Replace the process escalation-table instruction “apply it anyway” with “withhold experiments and unendorsed strong changes after rejection.” This reconciles that stale sentence with the documented current behavior. Risk: ambiguity about permitted weak updates; metric: rejected experiments or strong changes applied. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md]

**Roadmap check**

R1 is not established: the changelog does not document three unchanged, unreverted retro applications. R2 is unassessable: prompt versions exceed its threshold, but current deterioration metrics are null. R3 is not triggered: round-two rate is 0.0 and repeated ranking reversals are undocumented. R4 is triggered by the engine’s iteration count. [OBS:process/CHANGELOG.md] [OBS:process/signals.json] [OBS:process/ROADMAP.md]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 75 >= 40"
```
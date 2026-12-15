I reviewed the recent decisions, audit, prompts and process signals. Review prevented an incorrect mechanism conclusion, but estimator checks and resource accounting still occur too late. The evidence supports targeted process repairs; it does not establish systematic reviewer bias or a gate bypass. [OBS:recent/0115-T05-A/synthesis.md] [OBS:experiment/audit_codex.md]

### What worked

Iteration 115 corrected an important estimand mismatch: the implementation predicted correctness from completed length, whereas the registered question concerned submission probability over time. The synthesis withdrew its associated sizing and support claims instead of treating the wrong regression as evidence. [OBS:recent/0115-T05-A/synthesis.md]

Iteration 110’s repair audit accepted E-0107, the fresh Euler restart pilot, only for its limited admission decision after external answer-key corroboration. Replay assumptions and missing comparisons remained explicit limitations. [OBS:experiment/audit_codex.md]

### Waste and failure patterns

E-0107’s submission-hazard analysis reached interpretation without implementing the registered endpoint. An estimator-level fixture during execution preflight should have caught this; another generation bank would not repair that mismatch. [OBS:recent/0115-T05-A/synthesis.md] [INFER]

Iteration 108’s E-0111 execution failed on missing `matplotlib`. Environment preflight should exercise reporting imports before substantive work, rather than discover this dependency at execution time. [OBS:process/metrics.jsonl] [INFER]

Resource accounting remains inconsistent: the repaired E-0107 audit records zero GPU-hours, while the reviewer identifies an omitted grader-audit allocation. Report text also retains superseded results, making further review unnecessarily expensive. [OBS:experiment/audit.json] [OBS:experiment/audit_codex.md]

Iteration 115 records a failed gate followed by applied observations and parking. This alone is **not** proof of a bypass: the documented solo process permits owner responses and reserves endorsement requirements for stronger status changes. The clearer problem is that the decision record does not distinguish initial review rejection from final authorization. [OBS:recent/0115-T05-A/apply_log.md] [OBS:process/PROCESS.md] [INFER]

The inspected records do not establish fabricated citations, ignored graveyard conditions, rubber-stamping or self-preference in these recent iterations. Agreement rates cannot establish review quality. [OBS:process/metrics.jsonl] [INFER]

### Target-specific implications

**C-0190 — second-reminder restart.** This successor was motivated by the same Euler bank proposed for its replay screen. Label that screen exploratory and freeze the policy before fresh confirmation; otherwise selection and confirmation become conflated. [OBS:knowledge/claims.jsonl] [INFER]

**C-0124 — finish-only reward preserving completed-answer precision.** Its ledger already limits historical reweighting estimates to exploratory evidence. Keep training conclusions with the reinforcement-learning thread; no new result here changes that status. [OBS:knowledge/claims.jsonl]

**C-0115 — correctness information in completed-answer shortness.** No new evidence in this bundle resolves the MathConstruct hypothesis; Euler submission timing cannot substitute for its completion-controlled comparison. [OBS:knowledge/claims.jsonl] [INFER]

### Directive conflicts and concrete changes

The audit prompt says “Recompute a few,” conflicting with the supplied Codex-no-measurement rule. Input-token charging also remains unresolved and materially affects policy comparisons; preserve separate cost components until the decision is settled. [OBS:rloop/prompts/audit.md] [OBS:STATE.yaml]

The following are proposed edits, not applied: this workspace is read-only.

- **`prompt-wording`:** Replace audit item 5’s “Recompute a few” with: “Inspect retained rows, calculation code and executor-produced fixtures; request missing computations from Claude.” Risk: slower resolution when fixtures are absent. Success metric: audit calls requesting or performing prohibited measurements.
- **`prompt-wording`:** Append to execution rule 2a: “Map each registered endpoint to its implementation and retained fixture; exercise reporting imports. For submission hazards, changing correctness labels alone must leave the estimate unchanged.” This addresses the iteration-115 mismatch and iteration-108 dependency failure. Risk: additional preflight work. Metric: endpoint mismatches and missing dependencies first discovered after execution.
- **`prompt-wording`:** Append to the gate-response prompt: “Replace superseded report summaries with final artifact values; state initial review outcome, accepted repairs and remaining unendorsed changes separately.” Risk: extra reporting work. Metric: stale-result contradictions and ambiguous authorization records.
- **`gate/budget/rule` — requires human approval:** Require cumulative experiment resource totals across repairs and retries, with unknown allocations marked unknown rather than zero. Risk: delayed accounting closure. Metric: discrepancies between experiment totals and retained job allocations.

### Roadmap check

R1 is not established: the changelog does not document three unchanged, unreverted retro adoptions. R2 is indeterminate despite 16 prompt versions because current comparison rates are null. R3 is not triggered: round-two rate is 0.0, with no demonstrated repeated ranking reversals. R4 is triggered by 115 iterations exceeding 40. [OBS:process/CHANGELOG.md] [OBS:process/signals.json] [OBS:process/ROADMAP.md]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 115 >= 40"
```
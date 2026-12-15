The recent records show useful restraint in claim updates, but execution readiness and reporting remain unreliable. Failures are repeatedly discovered after queue admission, and displayed approval can obscure an adverse review. These conclusions concern the supplied records; I did not run experiments or independently verify their underlying results. [OBS:recent/0177-T05-A/synthesis.md] [OBS:process/metrics.jsonl]

### What worked

Iteration 177 kept E-0123—the Euler early-versus-terminal confidence analysis—**infeasible as registered**, rather than treating its substitute confidence statistic as a successful test. Its apply log records no hypothesis-status promotion. This preserves the distinction between descriptive evidence and a registered result. [OBS:recent/0177-T05-A/synthesis.md] [OBS:recent/0177-T05-A/apply_log.md]

Iteration 179 left the Lean resource-ladder hypotheses parked because their revival condition remained unmet. This is appropriate graveyard discipline, rather than restarting an exhausted line merely because another design is possible. [OBS:recent/0179-T07-D/decision.yaml] [OBS:knowledge/graveyard.jsonl]

### Waste and failure patterns

E-0123 reached repeated audit rounds before returning to redesign because its required five-candidate log-probabilities were not consistently stored. A design-stage schema check should have established whether the registered statistic existed before analysis; changing the statistic afterward cannot repair preregistration conformance. [OBS:recent/0177-T05-A/synthesis.md] [INFER]

Iteration 176 queued E-0131, the redesigned proof-grader length analysis; iteration 181 returned it as infeasible. The available decision and metric records establish unsuccessful execution, but do not establish its exact cause. The cheapest next check is its failure report, not another speculative redesign. [OBS:recent/0176-T08-D/apply_log.md] [OBS:recent/0181-S7/decision.yaml] [OBS:process/metrics.jsonl]

Iteration 179’s metrics record a failed gate with major issues, while its decision displays `approved: true` and queues the revised proof-adjudication experiment. The one-round response policy may explain this; it does **not** establish reviewer approval of the revision. Reporting should distinguish those states. [OBS:process/metrics.jsonl] [OBS:recent/0179-T07-D/decision.yaml] [INFER]

The changelog explicitly reports non-experiment dispositions becoming queued experiments. This is avoidable admission work, not scientific falsification. The supplied evidence does not establish recent fabricated citations, rubber-stamp reviewing, or model self-preference. [OBS:process/CHANGELOG.md] [INFER]

### Directive conflicts

The process table says to apply a twice-rejected synthesis, while the charter and documented F4 fix prohibit that behavior. The audit prompt also asks Codex to “Recompute a few,” conflicting with the no-measurement role restriction. These textual contradictions should be removed. [OBS:process/PROCESS.md] [OBS:CHARTER.md] [OBS:process/CHANGELOG.md] [OBS:rloop/prompts/audit.md]

The fresh-generation-only directive conflicts with later CPU analyses of stored banks. Such repairs may be useful, but the process needs an explicit exception or a clear disposition instead of silently treating them as compliant new research. [OBS:process/directives.md] [OBS:experiment/prereg.md] [INFER]

### Proposed changes

These are reviewable patches, not applied edits; this workspace is read-only.

- **`prompt-wording` — prevent disposition tickets.** Append to `rloop/prompts/D_design.md`: “Emit a `prereg` block only for an executable experiment. Describe no-experiment, parked, or not-admitted dispositions in prose.” This addresses the changelog’s admission failure. Risk: inconsistent disposition prose. Metric: dispositions incorrectly queued. [OBS:process/CHANGELOG.md]

- **`prompt-wording` — make schema readiness explicit.** Append to that prompt: “Name stored evidence that required fields and metric domains are available. Otherwise make schema validation the first executor step and stop before full analysis if it fails.” Risk: excessive preliminary checks. Metric: post-admission failures caused by unavailable metric inputs. [OBS:recent/0177-T05-A/synthesis.md]

- **`prompt-wording` — preserve reviewer status.** Append to `gate_response.md`: “An owner revision is not reviewer endorsement; state which objections were accepted, rebutted, or remain unresolved.” Risk: longer responses. Metric: decision summaries incorrectly implying independent approval. [OBS:process/metrics.jsonl]

- **`prompt-wording` — repair stale rules.** Replace “apply it anyway” with “do not apply rejected knowledge or preregistrations”; replace “Recompute a few” with “Inspect stored calculations; request executor verification where needed.” Risk: documentation still diverges from implementation. Metric: contradictory instructions and unauthorized auditor measurements. [OBS:process/PROCESS.md] [OBS:rloop/prompts/audit.md]

### Roadmap check

**R1:** Not established; the changelog does not document the required unchanged, unreverted retro adoptions. **R2:** Not established; prompt-version history exists, but null comparison rates prevent demonstrating deterioration. **R3:** Not triggered; round-two rate is 0.0, with no supplied repeated ranking-reversal evidence. **R4:** Triggered by iteration count. [OBS:process/CHANGELOG.md] [OBS:process/signals.json] [OBS:process/ROADMAP.md]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 180 >= 40"
```
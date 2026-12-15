The recent records show substantive review corrections, but designs repeatedly fail queue admission after review. For C-0247 (completion-risk early abort for proofs), the utility claim was appropriately narrowed, while sizing and budget inconsistencies remain unresolved. These conclusions concern the recorded process; I performed no experiments or new measurements. [OBS:recent/0210-T07-P/synthesis.md]

**What worked**

- Iteration 210 accepted a consequential mathematical correction: subtracting two conservative utility bounds does not establish actual superiority between policies. The revised claim distinguishes a guarantee against full generation from savings against a static cap. [OBS:recent/0210-T07-P/synthesis.md]
- Iteration 210 withdrew UNIFORM-REPAIR, the proposed rereading of stored proofs, because its outcomes did not change the next action. This avoided additional measurement without a decision benefit. [OBS:knowledge/graveyard.jsonl]
- Iteration 211 successfully queued E-0141 (the tool-turn stopping experiment), following iteration 209’s prediction-schema rejection. Recovery is possible without weakening scientific criteria. [OBS:recent/0211-T05-P/apply_log.md]

**Waste and failure patterns**

Iterations 208 and 210 failed admission on the required `- Size:` field; iteration 209 failed on missing prediction `metric` or `group` fields. The supplied template lacks the required `- Size:` header. These records indicate a template–validator mismatch, although iteration 210 also explicitly admits insufficient precision near its decision threshold. Formatting repair alone cannot settle that scientific issue. [OBS:recent/0208-T07-P/apply_log.md] [OBS:recent/0209-T05-P/apply_log.md] [OBS:recent/0210-T07-P/synthesis.md] [OBS:experiment_template/prereg.md]

UNIFORM-REPAIR should have been rejected during iteration 208’s design review using the existing “same next action” criterion, rather than withdrawn in iteration 210. [INFER]

Iteration 210’s summary, vote and final budget disagree about the GPU-hour ceiling. Its PI brief also says capped attempts “gave no proof,” although the design explicitly allows length-ended attempts with potentially usable final text. Review corrections did not propagate consistently through the final document. [OBS:recent/0210-T07-P/synthesis.md]

The available records do not establish fabricated citations, self-preference or rubber-stamping. Accepted mathematical corrections are evidence against purely ceremonial review; citation verification logs do not establish that every cited paper supports the associated interpretation. [INFER]

**Directive conflicts**

Fast exploratory pilots conflict with the universal requirement to resolve a plausible effect before running: iteration 210 calls its design calibration while retaining hypothesis-testing thresholds. The process needs an explicit approved distinction, rather than an implicit exception. [OBS:PROMPT.md] [OBS:recent/0210-T07-P/synthesis.md]

The process rulebook still says to apply a twice-rejected synthesis, whereas the changelog records the opposite safeguard. The audit prompt also requests recomputation despite Codex’s no-measurement restriction. These contradictory texts should be reconciled. [OBS:process/PROCESS.md] [OBS:process/CHANGELOG.md] [OBS:rloop/prompts/audit.md]

**Concrete proposed changes**

These are proposed edits only; no files were modified.

1. **`prompt-wording` — admission syntax.** Append to `D_design.md`: “Include a literal `- Size:` header stating independent units, expected noise and decision resolution. Every prediction row must include `metric` and `group`; a section heading is not a substitute.” This addresses the repeated admission failures. Risk: superficial compliance; metric: schema rejection and `prereg_fix.left` records. [INFER]

2. **`prompt-wording` — final consistency.** Append to `gate_response.md`: “Propagate accepted changes to the claim, predictions, budget, vote and PI brief. State one initial budget ceiling; distinguish extensions. Preserve possible-submission versus valid-proof distinctions.” Risk: slightly longer responses; metric: contradictory ceilings and overstated summaries found in review. [INFER]

3. **`prompt-wording` — faithful rulebook.** Replace “apply it anyway” with “do not apply rejected synthesis”; replace audit “Recompute a few” with “Inspect stored calculations and request executor-produced checks when needed.” Risk: documentation may conceal remaining implementation divergence; metric: documented engine-rule mismatches. [INFER]

4. **`gate/budget/rule` — calibration admission, requiring human approval.** Add: “Calibration-only tickets require a fixed budget, a precision or feasibility endpoint, and distinct downstream actions; they cannot promote or retire method claims. Decisive tests retain the detectable-effect gate.” Risk: calibration becoming an indefinite loophole; metric: calibration tickets that produce an executable decision versus repeated calibration. [INFER]

**Roadmap check**

R1 is not established: the changelog does not document three unchanged, unreverted retro adoptions. R2 is not triggered: prompt versions are 20, but late-kill rate improved from 1.0 to 0.0; current fabrication rate is unknown. R3 is not triggered: round-two rate is 0.0, with no demonstrated repeated ranking reversal. R4 is triggered by 210 iterations despite only 1,462 metric lines. [OBS:process/CHANGELOG.md] [OBS:process/signals.json]

```roadmap
triggered:
  - id: R4
    evidence: "signals.iterations = 210 >= 40"
```
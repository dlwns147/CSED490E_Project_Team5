I reviewed both candidates against the claim ledger, previous decision, and retained experiment records. **B is the stronger basis for synthesis**, because it preserves the actual accuracy question and separates descriptive outcomes from mechanism claims. Neither candidate supplies a launch-ready power and runtime calculation; A additionally makes invalid discrimination and validation claims. [OBS:candidates/A.md] [OBS:candidates/B.md] [INFER]

## Candidate A

### Fatal flaws

1. **Answer matching does not test the registered execution-confounding hypothesis.** C-0088 (execution differences explain the historical accuracy contrast) predicts zero matched **accuracy** difference, not an unchanged distribution of wrong answers. Hints could increase repetition of a wrong answer without changing correctness. A acknowledges this distinction in its outcome table, but its headline claim that the new endpoint solves the discrimination problem remains unsupported: rejecting its stronger null would leave C-0088 unresolved. [OBS:knowledge/claims.jsonl] [OBS:candidates/A.md] [INFER]

2. **The primary endpoint is not invariant to grading corrections.** A says evaluation distortion leaves the wrong-first-answer match contrast “unchanged (gold-free).” However, corrected gold labels change which first attempts enter the wrong-answer stratum. The conditional match contrast can therefore change even when every answer string remains fixed. This invalidates the proposed discrimination table and its claimed insulation from evaluation errors. [OBS:candidates/A.md] [INFER]

3. **The claimed gold-validation census does not validate mathematical gold answers.** Comparing prompts with official statements and checking whether gold answers survive normalization can detect transcription and formatting defects, but cannot establish that a normalized gold answer is correct. Consequently, “zero defects” cannot refute the grading component of C-0048 (evaluation and accounting inflate apparent headroom). Equal defect rates across strata also do not imply unchanged contrasts: the signed contribution of each correction matters. [OBS:candidates/A.md] [OBS:knowledge/claims.jsonl] [INFER]

4. **The adoption-model revival criterion is changed.** G-0006 (the retired adoption-mixture explanation) requires prediction of held-out **PERT outcomes** within eight percentage points. A substitutes held-out correctness contrasts from its proposed panel without establishing equivalence to that endpoint. Moreover, selective preservation can differ arbitrarily little from blind adoption, so the prediction that it necessarily produces error above eight points does not follow. The proposed revival decision is therefore unsupported. [OBS:knowledge/graveyard.jsonl] [OBS:candidates/A.md] [INFER]

### Evidence problems

- **The numerical power advantage is a planning assumption, not established evidence.** The adoption rate, wrong-answer collision probabilities, effective problem count, and variance are unmeasured scenarios. The population-effect calculation also substitutes an aggregate non-submission rate into a difficulty-weighted expectation without justifying that substitution. These quantities cannot establish that population accuracy is structurally underpowered while answer matching is adequately powered. [OBS:candidates/A.md] [INFER]
- **The population identities require matching the historical and current fresh-answer laws.** A derives its cancellation result using one per-problem correctness probability for both stored first attempts and newly generated attempts. Execution drift—the issue being investigated—can break that equality. The identities need an explicit transport assumption, and the submitted-subset expression needs normalization if presented as a conditional mean. [OBS:candidates/A.md] [INFER]
- The cited papers exist. I verified *Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797, and *Large Language Models Cannot Self-Correct Reasoning Yet*, arXiv:2310.01798. They support the general motivation, not A’s Euler-specific mixture or power assumptions. [PHP paper](https://arxiv.org/abs/2304.09797), [self-correction paper](https://arxiv.org/abs/2310.01798). [FACT:arXiv:2304.09797] [FACT:arXiv:2310.01798] [INFER]

### Fixable weaknesses

- Define a valid generative model for the negative “adoption” parameter used in the rescue sanity check. A negative mixture probability is invalid; an exclusion model needs its own probability constraints and redistribution rule. [OBS:candidates/A.md] [INFER]
- Charge acquisition of the first attempt when reporting complete-procedure utility. Historical first-attempt costs are incomplete, so fresh branch costs alone cannot establish fully charged superiority over retaining one attempt. [OBS:experiment/exec_stdout.md] [INFER]
- Do not apply a single-round sign restriction to historical multi-round prompting with fallback. A labels that application heuristic, but still proposes interpreting violations as mechanism evidence. [OBS:candidates/A.md] [INFER]
- Remove the proposed identifier C-0103: it already denotes the hypothesis that efficiency training harms unseen-family accuracy. [OBS:knowledge/claims.jsonl]

### Unique value

The answer-match contrast is useful as a **secondary behavioral diagnostic**. A also contributes an explicit check of whether answer equality and correctness coincide for correct first answers, and proposes fitting and evaluating predictive restrictions on separate problems. These ideas can survive without treating increased matching as proof of adoption or an accuracy benefit. [OBS:candidates/A.md] [INFER]

### Clarity

“Gold-free apart from the stratum label” obscures an essential dependency. References to “Proposal 3’s census” are incorrect—the census is Proposal 2. The document also alternates between population-weighted and conditional stratum effects, and between a shared fresh-generation law and a historical first-attempt distribution. Those distinctions must be explicit. [OBS:candidates/A.md] [INFER]

## Candidate B

### Fatal flaws

**No fatal mathematical or inferential flaw identified in its stated conclusions.** Its rescue-minus-breakage decomposition is an accounting identity, and it correctly allows a zero overall effect despite nonzero conditional effects. It also explicitly declines to claim launch readiness. That leaves an important deliverable incomplete, rather than establishing a false scientific conclusion. [OBS:candidates/B.md] [INFER]

### Evidence problems

- The warnings about E-0049 (the historical Euler acquisition diagnostic) are supported: its executor withdrew fully charged and failure-partition endpoints, while the retained report still contains conflicting validity language. B appropriately avoids using those estimates as validated prospective evidence. [OBS:experiment/exec_stdout.md] [OBS:experiment/audit_codex.md]
- B’s claim of superior anticipated information per GPU-hour remains qualitative because runtime and detectable effect are unknown. It labels that limitation appropriately. [OBS:candidates/B.md]
- Its PHP citation is verified and supports distinguishing one hinted interaction from the complete repeated-interaction procedure. No citation fabrication is suspected. [*Progressive-Hint Prompting Improves Reasoning in Large Language Models*, arXiv:2304.09797](https://arxiv.org/abs/2304.09797). [FACT:arXiv:2304.09797]

### Fixable weaknesses

1. **It does not complete the requested admission work.** B supplies neither an endpoint-specific numerical minimum detectable effect nor a runtime estimate. A budget ceiling is not a cost estimate. The previous decision already requested a bounded admission calculation and executable contract, so B cannot be accepted as satisfying that operational objective. [OBS:prev/decision.yaml] [OBS:candidates/B.md] [INFER]

2. **The population contrast mixes two interventions.** When a first answer is missing, B inserts `unknown`. The overall contrast therefore combines answer-bearing hints with a placeholder intervention. Report these strata separately and define the overall estimand as the effect of that complete template; otherwise it could be mistaken for an answer-content effect. [OBS:candidates/B.md] [INFER]

3. **The evaluation correction needs a narrower claim target.** B’s signed correction identity is appropriate for fixed hinted and fresh procedures. C-0048 additionally concerns preferential distortion under hindsight maximization. A small correction to the fixed-procedure contrast does not refute that broader selection claim; hindsight choices would need recomputation after correction. [OBS:knowledge/claims.jsonl] [OBS:candidates/B.md] [INFER]

4. **Conditional tests need explicit decision rules.** Specify weights, uncertainty treatment, and multiplicity for rescue and preservation. A component indistinguishable from zero does not establish a preservation-only or rescue-only explanation. [OBS:candidates/B.md] [INFER]

### Unique value

B generates new first attempts, enabling prospective accounting for every purchased stage. It preserves missing-answer cases, includes deterministic cancellation and failed-call fixtures, and requires execution prerequisites to reject stale passing artifacts. These directly address documented failures without attempting to recover unavailable historical costs. [OBS:candidates/B.md] [OBS:experiment/audit_codex.md] [INFER]

### Clarity

B should distinguish “preservation” as an observed correctness outcome from an internal copying mechanism. Its evaluation table should explicitly scope conclusions to the fixed hinted-versus-fresh contrast, and its resource section should separate the unknown runtime estimate from the enforced ceiling. [OBS:candidates/B.md] [INFER]

## Head-to-head judgment

Prefer **B** as the synthesis backbone: its estimand, accounting, and uncertainty statements are better aligned with the ledger. Retain A’s answer-match statistic only as a secondary diagnostic with validated stratum membership. Neither proposal should be presented as launch-ready until the bounded precision and runtime calculations are supplied. [INFER]

```verdict
preferred: B
fatal:
  A:
    - "Answer-match effects do not discriminate the registered accuracy-level execution-confounding hypothesis."
    - "The wrong-answer-stratum endpoint can change after gold corrections and is not grading-invariant."
    - "Statement and normalization checks cannot validate gold correctness or refute grading distortion."
    - "The proposed adoption-model revival substitutes a different endpoint and unsupported separation predictions."
  B: []
fabrication_suspected:
  A: []
  B: []
```
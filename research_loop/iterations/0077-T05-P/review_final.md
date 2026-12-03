I reviewed the revised instrument ticket, the shared claim index, and the solver source. Logging below transport retries and preserving tool events address the earlier omissions, but the replay uncertainty still excludes unverified server behavior, and the proposed claim ID is already occupied. I recommend revision before queue admission; these are design findings, with no experiments run or claim promotions justified. [OBS:draft.md] [OBS:knowledge/INDEX.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

## C-0117 — Baseline mixtures explain apparent frontier gain

### Major: Complete logs do not identify the capped policy

The draft distinguishes conditional mock correctness from real-server equivalence, but its operational classification does not preserve that distinction. An attempt with complete logs can still depend on the unverified assumption that changing `max_tokens` preserves generated prefixes. Consequently, zero lost responses does not imply zero unidentified weight. The proposed accuracy interval covers missing-response uncertainty only, unless explicitly conditioned on all replay assumptions. [OBS:draft.md] [INFER]

**Counter-proposal:** Use three classifications:

- **Directly observed:** outcomes from the actual capped policy.
- **Conditionally replayable:** complete enough to reconstruct under the stated transition and prefix assumptions.
- **Unresolved even under those assumptions:** missing events or ambiguous transitions.

Report replay-derived comparisons explicitly as conditional. For an unconditional bound, include every outcome whose identification depends on unestablished assumptions in the unresolved weight. With normalized evaluation weights, define \(m\) as the weight where either policy’s outcome remains unidentified and \(d_{\mathrm{known}}\) as the weighted contrast elsewhere; then
\[
\Delta A\in[d_{\mathrm{known}}-m,\ d_{\mathrm{known}}+m]\cap[-1,1].
\]
This is an identification interval, not a sampling confidence interval. Direct capped evaluation should supply efficacy evidence whenever the unconditional bounds cannot decide the comparison. [INFER]

The small real-server comparison remains useful for discovering violations. It cannot establish prefix consistency across the other cutoffs, seeds, and execution conditions, even if every observed comparison matches. No larger instrument run is needed to make this reporting correction. [INFER]

### Major: The new claim ID collides with another thread

The draft adds **C-0154 (conditional replay of capped runs)**, but the shared index already assigns **C-0154 (reference-shaped parsing in the E-0102 reward screen)** to another observation. The run-info allocator is therefore inconsistent with the supplied ledger snapshot. Applying the addition could corrupt cross-thread references. [OBS:draft.md] [OBS:knowledge/INDEX.md]

**Counter-proposal:** Keep replay validation as an instrument requirement without adding a scientific claim, or reserve a fresh ID through the shared allocator and replace every replay reference consistently. Preserve the existing parser observation. [INFER]

### Minor: Retry costs invalidate the stated worst-case token budget

The stated “under 1.9M generated tokens in the worst case” counts the nominal attempts, while `main()` permits a second whole-solver try after an exception and the ticket preserves transport retries. Recording those costs afterward does not make the nominal bound a worst-case bound. [OBS:draft.md] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

**Counter-proposal:** Label that total as the nominal no-retry allocation. Enforce the existing GPU-hour ceiling across all allocated GPUs, retries, probes, and in-flight requests; retain incomplete cases and report budget exhaustion as incomplete instrument validation. Use upper usage bounds when projecting feasibility. [INFER]

## C-0113 — Within-problem submission hazard declines

No new target-specific objection: the draft correctly limits a negative problem-stratified slope to an association that cannot distinguish deterioration from fixed fast and slow attempt types. Keep the claim hypothesized and validate the risk-set construction and estimator before the full bank; the instrument pilot alone cannot test the mechanism. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

## C-0114 — Problem heterogeneity explains pooled hazard

No new target-specific objection: a negative slope and practical equivalence can coexist, and “compatible with composition” is appropriately weaker than identifying heterogeneity as the cause. Preserve separate sign and equivalence decisions in the eventual analysis. [OBS:draft.md] [OBS:knowledge/claims.jsonl] [INFER]

## Prior work and admission scope

I verified the exact titles and identifiers of [*Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning*](https://arxiv.org/abs/2505.17813), arXiv:2505.17813, and [*Deep Think with Confidence*](https://arxiv.org/abs/2508.15260), arXiv:2508.15260. They support the relevance of shorter-chain and confidence-based comparators; they do not establish this runner’s replay assumptions. [FACT:arXiv:2505.17813] [FACT:arXiv:2508.15260] [INFER]

The bounded instrument pilot is a reasonable next step after these corrections. Its admission should authorize instrument validation only, with no status changes and no automatic admission of the full efficacy experiment. [INFER]

```verdict
pass: false
issues:
  - issue: "The replay classification treats complete logs as reconstructable while real-server prefix and transition assumptions remain unestablished, so the missing-response interval does not bound total uncertainty in capped-policy accuracy."
    counter_proposal: "Separate directly observed outcomes, conditionally replayable outcomes, and outcomes unresolved even under the assumptions. Label replay comparisons and their intervals as conditional. For unconditional bounds, include all assumption-dependent unidentified outcomes in the unresolved weight, and require direct capped efficacy evaluation whenever those bounds cannot decide the contrast."
    severity: major
  - issue: "The proposed C-0154 replay claim collides with the existing C-0154 observation about reference-shaped parsing in the E-0102 reward screen."
    counter_proposal: "Keep replay validation as an instrument requirement without a new claim, or reserve a fresh shared-ledger ID and replace every replay reference before applying the synthesis. Preserve the existing C-0154 observation."
    severity: major
  - issue: "The stated worst-case generated-token budget excludes whole-solver retries and transport retries that the design preserves."
    counter_proposal: "Relabel the token total as the nominal no-retry allocation, enforce the existing aggregate GPU-hour ceiling including retries and probes, retain incomplete cases, and use upper usage bounds for feasibility projections."
    severity: minor
endorse: []
```
## Summary

I checked the iteration-37 S1 synthesis (written by the other model) against both candidates, both reviews, the claim ledger, the charter, the directives, and the baseline source code it cites. It is mostly faithful. It carries over candidate A's signed-distortion safeguards and candidate B's 40-problem calibration design, and it turns every fatal inference error the reviews raised into a "Dropped" row with the reason given. I checked its baseline definitions against the source and they are accurate.

I am **rejecting it narrowly**, for two problems in the preregistration that matter for execution and two small faithfulness gaps. All four can be fixed in one retry without changing the design. I am fairly confident in these findings.

## 1. Dropped items

- **C-0094 was dropped without a reason.** C-0094 is the hypothesis that grader or gold-answer errors flip which member of a Euler discordant pair is recorded as correct. Candidate B named it as a measured target of its top panel, in the "grading artefact" row of its prediction table. The synthesis never mentions it: it is not in the target claims, the secondary context or the Dropped table. Review 1 said folding C-0094 into the Δa artefact row "stretches the claim a little," which is a reason to narrow it, not to delete it silently. The pilot's blinded audit of 30 discordant and 30 concordant hinted/fresh pairs produces exactly the observations C-0094 needs. The synthesis should either list C-0094 as secondary context or add a Dropped row explaining why it is out.
- Candidate B's second stage was dropped: that was a 170-problem panel gated on a projected minimum detectable effect (MDE) of at most 6 points. The synthesis gives the reason: no expansion happens under this registration, and the "both stages fit in 16 GPU-hours" claim is in the Dropped table. That is acceptable.
- Candidate B's stored-row grading audit and its parking-lot reuse of the panel by threads T01 and T04 are kept as a lower-priority option or deferred to their threads. That is acceptable.

## 2. Distortion, strengthening, misattribution

- I found no SPEC-to-FACT upgrades. Candidate B's throughput estimate of 1–2 GPU-hours stays labelled speculative everywhere, including in the brief.
- The attributions check out. The "6.6 points already exceeds the 6-point screen, so stopping is the expected outcome" point is Review 1's. The cancellation and partition-scope objections are Review 2's. The signed identity ΔU_recorded − ΔU_validated = 100·E[e_π − e_b] + 0.5·E[m_π − m_b] is candidate A's.
- C-0059 (failure-associated rescue) is described with the ledger's ≥10-percentage-point prediction. That matches `knowledge/claims.jsonl`.
- **The source-grounding claims are accurate.** I checked them in the cited files:
  - `poc/tir_native.py` and `poc/tir_submit.py`: 38,000 generated tokens, 64,000-token context, a stop after 200 calls, and a 60-second tool timeout.
  - `poc/php_eul.py`: the hint template `"\n\n(Hint: The answer is near to {h}.)"`, `unknown` when there is no history, at most two rounds, stopping on a nonempty answer equal to the previous one, and returning the last nonempty answer.
  - `poc/headroom.py`: the ASC-2 stop and fallback order.
  - `poc/tir_dispute2.py`: the PROV2 flag (no provenance or abnormal finish) and the CONF-TAIL strict greater-than rule.
  - `poc/lp_session.py`: tail confidence as the mean over the last 2,048 positions.

## 3. Conflicts resolved by argument

None. Each of the four conflicts maps to a concrete action with a cost: the pilot contract, measured GPU time, separate rescue and preservation components, and endpoint-specific precision before any decision. The 6-point screen is explicitly kept as a planning screen.

## 4. Fatal flaws flagged by reviews

All are handled:
- Review 1's fatal flaw on candidate B's third proposal (an accuracy-only margin read as "C-0048 false") is in the Dropped table.
- Review 2's three fatal flaws are in the Dropped table: a zero average does not prove confounding, an early partition ceiling does not generalise, and defect enrichment does not decide utility distortion.
- Review 2's fixable request for a defined no-answer intervention is met by the `unknown` hint.
- Review 1's request to use the upper confidence limit of ρ (within-problem correlation) is met.

No fabrication was reported, and I found none.

## 5. Machine-readable blocks and queue admission

No claims are added, so the next free claim id (C-0096) is unaffected. E-0053 is the correct next experiment id: E-0050, E-0051 and E-0052 are running and appear in `knowledge/prereg_locks.jsonl`. The prereg has known-answer fixtures, a token-reconciliation stop, a budget and no dependencies.

Two validity problems:

- **The first prediction contradicts the prereg's own decision rule.** The `predictions` block registers `metric: matched_hinted_minus_fresh_accuracy, direction: equal, threshold: 0.0`, with no tolerance. With 40 problems and 2 repetitions, the observed raw contrast will almost never be exactly 0.0. An engine scoring that entry literally would record a failed prediction, which is a falsification signal. But the body says the pilot makes no claim decisions, the charter's pilot tier says no claim changes, and the third outcome type (rule 15: imprecise, not falsified) is the expected one here. Review 2 also asked for a defined equivalence margin before anything is read as "near zero," and none is given. The fix is to register this metric as `direction: report`, keeping the explanation that pure confounding predicts zero, or to give an explicit equivalence margin.
- **The GPU-hour cap conflicts with the charter's research standard.** The charter allows at most 16 GPU-h per experiment, and it requires a hypothesis and falsifier before spending more than 8 GPU-h. This pilot is explicitly descriptive with no falsifier, yet its hard cap is 16 aggregate GPU-hours (one 4-GPU server for 4 hours). The synthesis's own estimate is 1–2 GPU-h. Lowering the cap to 8 GPU-h (2 hours wall-clock on the 4-GPU server) costs nothing in expected information and removes the conflict. Otherwise the synthesis must explain why the newer pilot-tier rule overrides the >8 GPU-h standard.

## 6. Readability for an outsider

- The prereg says it has "no justified numerical biological or model-effect prior." "Biological" is meaningless here and should go.
- Several terms are used without definition:
  - "set-qualified Euler/eulert problem identifiers": the reader is not told that eulert is the second Euler set, or that the two sets together make the 170 problems.
  - "the existing S0 submission harness": S0 is the stored submission arm of `tir_submit.py`, not the project's S0 stage.
  - "ktok" is defined, but "PCG64" and "q" are explained only in passing; that is acceptable.
- The Dropped row "A blocked placeholder presented as a runnable preregistration" cites `[OBS:check_feedback.md]`, and that file is not in the bundle. Either cite the previous synthesis (`prev/synthesis.md`) or state the content directly.
- **Brief:** it has all its sections, is in English, has no evidence tags, YAML or A/B labels, and explains E-0053 and E-0049 on first use. It does not overstate: it says nothing ran and the cost is uncertain. It needs no change, except to reflect the GPU-cap fix if the cap is lowered.

## 7. Research overview

No `research-md` block is present. None is required in S1.

```verdict
approved: false
issues:
  - "Predictions block: 'matched_hinted_minus_fresh_accuracy, direction: equal, threshold: 0.0' has no tolerance and contradicts the prereg's descriptive, no-claim-change decision rule; with 40 problems x 2 repetitions any nonzero observed contrast would read as a failed prediction. Change it to 'direction: report' (keep the note that pure execution confounding predicts zero) or state an explicit equivalence margin, as Review 2 requested."
  - "Budget: the hard cap of 16 aggregate GPU-hours conflicts with the CHARTER research standard (hypothesis plus falsifier required before spending more than 8 GPU-hours) because this pilot is explicitly descriptive with no falsifier; lower the cap to 8 GPU-hours (2 hours on the 4-GPU server), consistent with the 1-2 GPU-hour estimate, and update the allocated_gpu_hours prediction, the Budget section and the brief, or justify the exception explicitly."
  - "Dropped without a stated reason: candidate B's target C-0094 (grader or gold-answer errors flipping which member of a Euler discordant pair is recorded correct). Add it as secondary context served by the blinded discordant/concordant audit, or add a Dropped row with the reason (Review 1 judged its use in the Delta-a artefact row a stretch)."
  - "Readability: delete the stray word 'biological' in 'no justified numerical biological or model-effect prior'; define 'eulert' / 'set-qualified' (the two Euler sets that make up the 170 problems) and 'S0 submission harness' (the stored submitted-answer arm of poc/tir_submit.py) at first use; replace the [OBS:check_feedback.md] tag, whose file is not in the bundle, with prev/synthesis.md or a direct statement."
```
# Preregistration — E-0189: Adjudicated supply for paired proof certification

**In plain words.** A public benchmark gives us candidate original proofs and copies with one inference removed. We will check whether enough pairs share a faithful Lean statement and differ in proof validity to justify testing a Lean-based evaluator. [FACT:arXiv:2606.14867] [INFER]

- Type: diagnostic
- Target claims: C-0332
- Code change: new
- Depends on: none
- Actions: win → use the verified panel supply to plan a separately gated evaluator comparison on development pairs; kill → stop developing this panel and retain human-labelled text-judge calibration.
- Retry because: E-0166 joined unrelated proof and formal-statement sources. The authors of RobustPABench release both texts and a Lean header within the same benchmark, so the new contrast is between released candidate rows and independently eligible theorem families. The executor builds the join, and later evaluators can generate fresh verdicts. [OBS:experiment/exec_report.md] [FACT:arXiv:2606.14867]
- Rival mechanism: Edited text can retain an adequate argument, and a released Lean header can encode a different statement. Under that explanation, candidate counts overstate eligible supply. Under the usable-panel explanation, the independent audit puts at least 88 evaluation families within reach. [INFER]
- Threshold basis: The planning target of 88 evaluation families comes from an explicitly optimistic future comparison. At a preserving-arm valid-closure rate of 45%, 15 percentage points above the owner’s 30% floor, the standard deviation of one binary outcome is at most 0.50. The minimum detectable effect formula gives \(n=\lceil(2.80\times0.50/0.15)^2\rceil=88\). This is a sizing assumption for the supply decision. A future comparison must estimate paired spreads for all margins on disjoint development families and verify joint power at matched tokens. [OBS:process/directives.md] [INFER]
- Size: Reserve 12 distinct development families before sampling up to 32 evaluation families uniformly without replacement. The published 129 candidates give an evaluation-frame ceiling of 117 after reservation. At that ceiling, the planning minimum detectable effect for eligibility is about 18 percentage points, using \(2.80\sqrt{p(1-p)(1-32/117)/32}\) at \(p=88/117\). Exact one-sided 95% hypergeometric tests give a sufficient-supply decision with at least 28 eligible sampled families and an insufficient-supply decision with at most 20. The design probabilities of reaching those decisions are about 98% if 110 families are eligible and 89% if 64 are eligible. These are planning scenarios. Recompute the exact rule for the frozen frame before labels are opened. [FACT:arXiv:2606.14867] [INFER]
- Inputs: `https://github.com/ucr-rai/robust-proof-autoformalization/blob/main/data/minif2f.jsonl` and `https://huggingface.co/datasets/ucr-rai/RobustPABench/blob/56f5728ccd4faa115cd502e6742d2fd9ff434db9/local_step_delete/miniF2F-00000-of-00001.parquet` (public source files to stage inside the run; record immutable revisions and hashes before joining); `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0163/code/e0163.py` (existing strict-judge rubric, checked locally). The run builds the manifest and adjudication packet. [OBS:experiment/exec_report.md] [FACT:arXiv:2606.14867]
- Start from: none. Reuse the strict text-judge rubric for proof completeness and perform independent adjudication. [INFER]
- One-item command: none. The executor records the exact new smoke command before scaling. [INFER]
- Expected fields: Canonical theorem and family IDs, split, source revision, original and variant hashes, Lean header hash, join status, blinded validity labels, gap rationale, statement-faithfulness label, exclusion reason, reviewer minutes, and exact supply bounds. [INFER]
- Question: Can the released and independently adjudicated miniF2F frame support the planned offline comparison of dependency-preserving and unrestricted Lean certification? [INFER]

## Machine-readable predictions

```predictions
- claim: C-0332
  metric: eligible_family_lower_95
  group: evaluation
  direction: above
  threshold: 87
  why: "The integer lower confidence bound reaches 88 eligible evaluation theorem families."
- claim: C-0332
  metric: eligible_family_upper_95
  group: evaluation
  direction: below
  threshold: 88
  why: "The integer upper confidence bound rules out 88 eligible evaluation theorem families."
```

## Hypotheses under test & predictions

| Explanation | Observable prediction |
|---|---|
| The release supplies enough usable families. | The lower bound reaches 88 independently eligible evaluation families. [INFER] |
| Deletions, statement mismatch, or duplication materially reduce supply. | The upper bound falls below 88 evaluation families. [INFER] |

## Design

Join on the released theorem name and verify any companion ID, the shared problem text, and the single deletion. Group equivalent statements and near-duplicate problem variants before splitting. Freeze one pair per family and use seed `20261205` for the split and audit sample. A qualified reviewer independent of the edit reads randomized, unmarked texts separately under the strict completeness rubric. A separate statement review checks the shared Lean header against the problem’s domain, assumptions, and conclusion. Count a pair as eligible only when the original is valid, the edited copy has a material gap under the same rubric, and the formal statement is faithful. Record ambiguous cases as ineligible for this panel. Reviewers see no evaluator verdicts. Evaluation audit rows may enter the later evaluation only if they were never used to fit or select a method. [INFER]

Smoke on one real join and a planted fixture with a valid proof, a substantive deletion, and a redundant deletion. The fixture must retain only the substantive deletion as an eligible pair. For a planted census of four families with exactly three eligible, both bounds must equal three. Require `smoke_passed: true` before drawing the audit sample. [INFER]

## Metrics

The primary metrics are the exact lower and upper bounds on eligible evaluation families. Report exclusion reasons, distinct families, reviewer minutes, and CPU time. This audit uses zero model tokens. The later comparison would measure unrestricted Lean and a frozen strict text judge on the same proof texts, with a FaithSieve-style comparator where executable. It would report paired balanced accuracy and certification rates at common support in total input and output tokens, including retries and failures, and report Lean CPU seconds and active-parameter tokens alongside them. The owner’s four margins are a 10-point reduction in false certification, a 5-point balanced-accuracy gain, at most a 10-point loss in valid closure, and at least 30% absolute valid closure. [OBS:process/directives.md] [INFER]

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Lower bound reaches 88. | The frame can supply the planned panel. | Record the supply result for C-0332 after audit. | A, then size the evaluator comparison on development data. |
| Upper bound is below 88, including when the candidate census itself is below 88. | This source cannot meet the planned size. | Record the supply result for C-0332 after audit. | A, then stop work on this panel. |
| Bounds span 88. | Supply is imprecise at the review cap. | Hold C-0332. | A, then defer evaluator inference. |
| Source staging, independent review, or the smoke test fails. | Eligibility is infeasible to establish in this run. | Record the exact blocker and retain any verified manifest. | A if results enter the inbox. |

Each outcome leaves the efficacy of dependency preservation unresolved. [INFER]

## Budget

- Max GPU-hours: 0.
- Max wall-clock: One active executor day, including at most four CPU-hours and six total expert-hours. These are diagnostic caps. If qualified review is unavailable within the cap, finish the manifest and report review infeasibility. [INFER]

## Pseudocode

```text
Stage and fingerprint the two public artifacts.
Join originals, edits, and headers. Validate the deletion and group theorem families.
Check the fixture and one real join, then freeze development and evaluation splits.
If the evaluation frame has fewer than 88 families, report the census ceiling.
Otherwise draw the audit sample and obtain blinded proof and statement reviews.
Invert the hypergeometric tails and publish bounds, exclusions, provenance, and cost.
```

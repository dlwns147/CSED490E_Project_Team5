## Faithfulness check

**Summary.** I compared the synthesis against both candidates, both reviews, and the in-bundle records (the E-0102 preregistration, the claims ledger, the schema and the process rules). The synthesis keeps the substantive content of both candidates and both reviews. It drops each contested item with a stated reason and keeps the two fatal review flags as dropped or downgraded claims. I found no strengthened evidence tags and no resolution by argument alone. I found only minor readability gaps, which are not grounds for rejection. I am moderately confident, because I read the candidate files partly through saved excerpts and did not re-fetch any papers.

**1. Dropped items.** None were dropped silently.
- From the review of A, the synthesis keeps:
  - the Qwen3-8B versus Qwen3-4B scope warning;
  - the RFT-R2 same-126-instances caution;
  - the mixed-panel formula 1−p⁸−(1−p)⁸;
  - the finding that modal alignment vanishes as p→0, so the multiplicity question depends on the capability gate (ranked 2nd);
  - the missing quantitative prediction in A's transfer question.
- From the review of B, the synthesis keeps:
  - the split between selection utility and training utility;
  - the "completion alignment is not residual reasoning" point;
  - the need for actual-update controls;
  - the tie-induced supervision concern.
- One small omission: the review of A noted that C-0076 (degenerate-answer reward exploitation) and the Part B plan already hold the multiplicity premise. The synthesis cites the plan only indirectly and not C-0076. This does not affect validity.

**2. Distortion or strengthening.** I found none.
- B's 27.0 units and 6.8 k tokens check out: 5.1 × 5.30 = 27.03, and 27.03 / 4 ≈ 6.76.
- The synthesis keeps the 1,960-cluster and 220-cluster figures as conditional on assumed variances.
- It keeps the 3–6 and 8–16 GPU-hour estimates as unverified.
- ShorterBetter (arXiv:2504.21370) is cited only for the verified shortest-correct-response target. PaceReasoner (arXiv:2610.17900) is cited only for brevity learning and cross-dataset transfer, which the review confirmed from the abstract.

**3. Conflicts resolved by argument.** None. The conflicts table gives a resolving action and cost for each conflict.

**4. Fatal flaws and fabrications flagged by the reviews.**
- The two fatal flags on B are both handled in the dropped table. The first is the "near-certain" underpowering and impossibility conclusions. The second is the zero-GPU historical recomputation, which E-0050 (the historical matching-metadata inventory) cannot support.
- The fabrication flags on A (ShorterBetter collapse claims, PaceReasoner limitations, wrong E-0102 file paths) are dropped or corrected. The synthesis cites the `.bridgebug` files.
- The stale-diagnosis point (E-0102 was repaired and requeued) is incorporated.

**5. Machine-readable blocks.**
- The `claims-jsonl` lines use `op: update` and add no new ids, so id sequencing is not an issue.
- Neither claim changes status, so no `supported` or `refuted` status needs evidence.
- The `refs-jsonl` entries have an id and title for every cited paper.
- There is no prereg in S2, so the queue-admission check (5c) does not apply.
- The vote block is complete, and S3 is permitted because calibration passed.
- Two small notes, neither a fault in the blocks:
  - The update to C-0101 rewrites its notes field, and the earlier notes about the Qwen3-4B pilot are restated rather than appended.
  - The line "all following papers were fetched in this synthesis session" cannot be checked. The reviews independently located all the cited papers, so this is acceptable.

**6. Readability.**
- The brief has no tags, JSON or A/B labels. It is in English, matching `human_language: en`. It describes E-0102 and gives the 2–4 GPU-hour estimate with its 4-hour ceiling. It states "we don't know yet" and what would prove it wrong.
- The body defines W, B, R=FS, K and RFT-R2.
- Minor gaps: MDE and s_D appear in the conflicts table without a definition, and "Part B plan" is cited by host path only. These are style issues.

**7. Research overview.** No `research-md` block is present.

```verdict
approved: true
issues: []
```

## Vote

I vote S3. E-0102 is still running and has no usable result, so S8 has nothing to analyze. S2 has already produced six questions. The cheapest useful work now is to turn the top questions into quantitative, contradictable Qwen3-4B hypotheses, which needs no GPU time. The two weakest parts of the current record are A's transfer question, which has no effect-size prediction, and the noninferiority target, which has no calculation. The experiment queue has room, so S3 can proceed while E-0102 runs.

```vote
next: S3
focus: [C-0101, C-0103]
reason: "The fresh Qwen3-4B capability and reward screen (E-0102) has no result yet, so write quantitative, falsifiable hypotheses for label-free efficiency training (C-0101) and its unseen-family transfer risk (C-0103), with effect sizes and a paired noninferiority calculation, at no GPU cost."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```
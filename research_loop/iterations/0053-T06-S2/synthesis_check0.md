**What I'm doing:** I'm running the Phase C′ faithfulness check on `synthesis.md` against both candidates and both reviews. I've now read all five files and checked the ledger, schema and prereg. Here is the result.

## Faithfulness check, iteration 53 (thread T06)

**Summary.** The synthesis is mostly faithful. Reviewer-flagged problems were handled correctly:
- Candidate B's power-impossibility claims were dropped.
- B's claim that the majority reward is "undefined" was dropped.
- Candidate A's unverified ShorterBetter and PaceReasoner details were dropped.
- The stale "E-0102 blocked" reading was corrected.

No fabricated citations were introduced. The claim id C-0121 follows the next free id, and the `claims-jsonl` update ops match the schema. I found two attribution problems and one silent drop. They are small, but this synthesis feeds the ledger, so I am rejecting it for those fixes.

**Issues found**
1. **Misattribution in §4 (Dropped).** The synthesis lists "B: a tiny dry run establishes frontier dominance or shows training cannot matter" as something B asserted. B did not say that. B proposed putting the Qwen3-4B point next to the 120b and 20b points on one frontier plot. B also said whether training could close the gap "is not known." The row should be reworded as the reviewer's caution, not B's claim.
2. **Distortion in §1 (Convergent).** The synthesis says both candidates see valid-construction multiplicity as "a fundamental concern beneath answer normalization." A did. B rated its majority-vote problem "mostly engineering (answer canonicalisation), with a fundamental core if constructions rarely collide." This belongs under Divergent, or the sentence should state B's weaker position.
3. **Silent drop.** B's frontier problem had concrete content: 4B vs 5.1B active parameters, a 27.0 B·ktok per-problem budget for gpt-oss-120b, and a 6.8k mean-token break-even for Qwen3-4B. It also had a cheap check of about 0.2 GPU-h. The synthesis keeps only a generic "frontier question" at rank 5 and gives no reason for dropping these numbers. B's cost-normalised-frontier cheap check, a 10-row dry run plus a single frontier plot, also never becomes a resolving action. The Conflicts table lacks that row.

**Checked and fine**
- The `claims-jsonl` ops are valid. C-0076 exists as the parent claim. Both updates keep the Qwen3-8B scope.
- The graveyard is untouched, and the synthesis states that explicitly.
- The `brief` has no evidence tags, JSON or A/B labels, defines C-0121 and E-0102, and says "no fresh model result was established." That is not overstated.
- Minor, not rejection grounds:
  - The matrix rows have 8 fields against a 9-column header; the engine presumably fills `added_iter`.
  - The `refs-jsonl` rows omit `verified`, which the engine sets.

```verdict
approved: false
issues:
  - "Section 4 (Dropped) attributes to candidate B the assertion that a ten-problem dry run establishes frontier dominance or shows training cannot matter. B did not claim this: B proposed plotting the Qwen3-4B point next to the gpt-oss-120b and 20b points and said whether training could close the gap is unknown. Reword the row as a reviewer caution rather than a B assertion."
  - "Section 1 says both candidates see valid-construction multiplicity as a fundamental concern beneath answer normalization. Candidate B called its majority-vote problem mostly engineering (answer canonicalisation) with a fundamental core only if constructions rarely collide. Move this to Divergent or state B's weaker position explicitly."
  - "B's cost-normalised frontier content is dropped without a stated reason: 4B vs 5.1B active parameters, the 27.0 B·ktok per-problem budget for gpt-oss-120b, the 6.8k mean-token break-even for Qwen3-4B, and the about 0.2 GPU-h dry-run check. Either retain these as conditional, labelled inputs or say why they were removed, and add the frontier-plot check as a resolving action in the Conflicts table."
```

## Vote

I vote S3. E-0102 (the fresh Qwen3-4B capability and reward screen) is still queued, and there is no result to analyse. Hypothesis work costs 0 GPU-h. The surviving questions need quantitative predictions that E-0102 or a later update can contradict:
- the size of the within-state shortness–correctness covariance;
- the unseen-family accuracy change;
- modal-reward alignment.

The 8B-worded claims C-0101 and C-0103 must stay separate from the 4B evidence. There are no unresolved fatal flaws. No split is warranted, because the questions share E-0102's rollouts.

```vote
next: S3
focus: [C-0101, C-0103, C-0121]
reason: "Write quantitative, falsifiable hypotheses for label-free efficiency training on MathConstruct (C-0101), harmful transfer to unseen families (C-0103) and modal-answer reward misalignment (C-0121) while the fresh Qwen3-4B screen E-0102 is still queued, keeping 4B evidence separate from the Qwen3-8B claims."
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
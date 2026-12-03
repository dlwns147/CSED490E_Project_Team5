I'm writing up the faithfulness verdict now. I've read the synthesis, both candidates, both reviews, the directives and the focus claims, and spot-checked the cited code and E-0049 records.

# Phase C' — Faithfulness check of the iteration-39 S1 synthesis (main thread)

## Summary

The synthesis reports the candidates and reviews accurately for the most part. It handles every fatal flaw raised by either review: the four in candidate B (the power gate, the termination falsifier, treating an estimate inside ±MDE as equivalence, and the selected-sample label bound) and the one in candidate A (its reader replay cannot tell the hypotheses apart). Its evidence tags and its three citations check out. I still reject it, with moderate-to-high confidence, for four validity problems:

1. It contains a `prereg` block that cannot be run, and that block contradicts the body's statement that no prereg is emitted.
2. It cites a feedback file that is not in the bundle.
3. It drops review R2's concrete repair for the launch-gate dispute, so the dispute ends in deferral rather than in an executable resolving action.
4. The `brief` uses several terms the PI would not understand without opening other files.

## 1. Items dropped without a stated reason

Most removals are listed in §4 with reasons. These are not:

- **R2's concrete repair for the power gate.** R2 accepted B's zero-GPU null MDE, MDE ≈ 2.80·√(q/(m·n)) with q estimated from the six stored seeds. Its fix was to put the launch gate on an *inflated* value: either a design-effect factor stated in advance, or the live problem-clustered bootstrap s_D after the first 60 attempts. The synthesis keeps only "separate the scenarios" and drops this outcome-blind gate. Yet that gate is exactly what would let a pilot satisfy both R1's objection and R2's directive argument.
- **R2's hint-reader requirement.** The H-arm hint must be built from A1's final text with the loose reader at `php_eul.py:35`, as historical PHP did. Otherwise the drift term H_hist − H_fresh mixes drift with a prompt change. The synthesis says only "freeze hint-reader semantics" and does not say which reader.
- **B's known-answer and audit specifics.** The GOLD-MODAL planted-gold-swap test (at least 4 of 5 swaps found) and B's blinded audit of 30 arm-discordant and 30 concordant pairs both disappear. The synthesis replaces them with a generic statement about offline validation.
- **R1's precondition for the replay.** R1 asked that successful input access and reconstruction be an explicit precondition, and that the replay's implementation details be frozen: entry point, parser, missing finish fields, and stored-grade versus reconstructed-grade disagreements. The synthesis does not carry this over.

## 2. Distortions and strengthening

- The synthesis says throughput is unmeasured ("Throughput remains unmeasured"; the brief says "We do not know current throughput"). R1 specifically corrected B on this point: a recorded 0.0 GPU-hours shows only that no usable throughput evidence is in the inspected bundle. The synthesis should use R1's wording.
- I checked the rest against the sources and found no other strengthening:
  - Historical numbers match `report.json` and `inventory.json`.
  - The retry defect matches `tir_submit.py:180–184` and `exec_stdout.md` lines 7 and 17.
  - E-0049's conflicting validity language matches `audit_codex.md`.
  - The three arXiv citations match the reviews' verification.

## 3. A conflict resolved by argument

The launch-versus-defer dispute is labelled "unresolved", but in effect it is settled in favour of deferral. The stated reason is that "neither candidate supplies an agreed, corrected version", and the outcome is no runnable prereg.

The reviews together specify every correction:

- an inflated or live-bootstrap gate;
- stratum MDEs, reported as likely imprecise;
- a placebo drawn without reference to gold, or explicitly labelled as using gold;
- a content-free control arm, or an explicit statement of what the random-number arm isolates;
- descriptive pilot outcomes only;
- renewed admission for any reduced panel.

The cheapest resolving action is therefore a pilot prereg whose first, zero-GPU step computes these quantities and applies a prespecified, outcome-blind gate. That action is available from the inputs. If the synthesis judges it impossible, it must say which specific required element cannot be fixed in advance.

## 4. Fatal flaws flagged by the reviews

None is ignored. R1's four fatal flaws on B and R2's fatal flaw on A are each handled, in §4 and §2.

## 5 and 5c. Machine-readable blocks and queue admission

- **`refs-jsonl`:** valid. No `claims` block is emitted and no status changes are made, which is consistent with the body.
- **`prereg` block (marked `rloop: format repair`):** this has a validity problem.
  - §3 says "this synthesis emits **no `prereg` block**", but one is present.
  - It declares `runnable: false`.
  - It has no `predictions` block giving a metric, direction and threshold.
  - Its known-answer tests are listed but not frozen.
  - Its budget is speculative, and its gate has not been computed.
  - Under item 5c, a non-runnable prereg is a validity problem. It should either be made runnable as a pilot with a step-0 gate (see §3) or be removed, and the body and block must agree.
- **Unverifiable citation:** `[OBS:check_feedback.md]` is cited twice, but no such file exists in the bundle. Either restate the relevant feedback content or cite a file that is present.

## 6. Readability

The synthesis body is generally readable: IDs and abbreviations (PHP, ASC-2, MDE, ONE, C/W/N) are defined. The `brief` has these problems:

- **"Reader replay"** appears twice and is never explained. It should say: re-grading stored attempts with and without requiring an explicit answer submission.
- **"Rescue" and "preserve"** are not defined. Rescue means fixing a wrong first answer; preservation means keeping a correct one.
- **"Execution-only confounding"** is unexplained. It is the C-0088 idea that the historical gain came from different run conditions rather than from the hint.
- **"Stored-seed variance"**, **"pre-flight"** and **"registration"** are project jargon and are not explained.
- **"Fresh panel"** is used without saying what is matched.
- Otherwise the brief has all its sections, contains no tags, JSON or A/B labels, is in English as `human_language` requires, and is not stronger than the body.

## 7. Research overview

No `research-md` block is present, so there is nothing to check.

```verdict
approved: false
issues:
  - "The prereg fence (marked 'rloop: format repair') contradicts section 3's statement that no prereg block is emitted, and it is not runnable: runnable: false, no predictions block with metric/direction/threshold, an uncomputed gate and a speculative budget. Either replace it with a runnable pilot-tier prereg whose zero-GPU step 0 computes q-hat, stratum shares and an inflated MDE against a prespecified, outcome-blind launch gate, or remove the block; the body and block must agree."
  - "R2's concrete power-gate repair was dropped without a reason: put the launch gate on an inflated MDE (a design-effect factor fixed in advance, or the live problem-clustered bootstrap s_D after the first 60 attempts). Restore it; it is the resolving action for the launch-versus-defer conflict that section 3 currently settles toward deferral by argument. If a runnable pilot is still judged impossible, name the specific required element that cannot be fixed in advance."
  - "Restore R2's hint-construction requirement: the H-arm hint must be built from the first attempt's final text with the loose reader used by historical PHP (php_eul.py:35), otherwise the drift term H_hist minus H_fresh mixes drift with a prompt change."
  - "Restore or explicitly drop, with reasons, B's planted-gold-swap known-answer test for GOLD-MODAL (at least 4 of 5 swaps recovered), B's blinded audit of 30 arm-discordant and 30 concordant pairs, and R1's requirement that replay input access and reconstruction be an explicit precondition with frozen parser and missing-field handling."
  - "Section 3 and section 6 cite [OBS:check_feedback.md], which does not exist in the bundle; restate the feedback content or cite an available file."
  - "Replace 'throughput remains unmeasured' and 'we do not know current throughput' with R1's correction: no usable throughput evidence is present in the inspected bundle (a recorded 0.0 GPU-hours does not show it was never measured)."
  - "Brief: define 'reader replay' (re-grading stored attempts with versus without requiring explicit answer submission), 'rescue' and 'preservation' (fixing a wrong first answer versus keeping a correct one), 'execution-only confounding' (the historical gain came from different run conditions, not the hint), 'stored-seed variance', 'pre-flight' and 'registration', and say what the 'fresh panel' matches."
```
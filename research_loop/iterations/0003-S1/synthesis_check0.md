# Phase C′ faithfulness check: iteration 3, S1 synthesis

**Verdict: rejected, for four fixable reasons.** The merge is mostly faithful:
- Both fatal derangement objections, the C-0033 overreach, the 3/m bound, the "overlap" mislabel and the PL-3 class mismatch are dropped, each with a correct reason and attribution.
- The conflicts are turned into resolving actions, not settled by argument.
- No speculation is promoted to fact.

The problems are in the `prereg` block. It quietly narrows the comparator set it says it is freezing. It drops B's blind power step. It leaves design choices open that need no measurement. Once approved, the engine applies and locks this block (PROCESS.md l.34; template header).

## 1. Items dropped without a stated reason

- **Comparator manifest (substantive).** The prereg says "Freeze all supported same-class comparator recipes from the existing registration", but then lists only part of them. Compared with `experiment/prereg.md`:
  - **OR prefix comparators are missing.** It keeps only "OR uses PL-K only at matching K". The registered P^IND comparators ONE and ASC-2, and the P^PHP comparators ONE and PHP, are gone. B also named ASC-2 as the OR P₂ comparator, accuracy-only because of C-0031 [OBS:candidates/B.md]. The OR prefix cells would have no comparator.
  - **OEIS has no comparator at all.** OEIS is listed under Model/data, but PL-K and "ONE tool attempt" are not carried over, so every OEIS cell would be infeasible by omission.
  - **ONE is missing from the MathConstruct and MathConstraint prefix classes**, and MathConstruct PL-2 is missing from S_K. "Supported static judges" also leaves it unclear whether JUDGE-MC2 (registered) or JUDGE-EF (B's choice) is meant.
  - **Why it matters:** H_* = min_b H_b and G_* = min_b G_b depend directly on the comparator set, so silently narrowing it changes the estimand. The only removal with a stated reason is PL-3 in S₂.
- **Blind power step.** The existing registration and B both compute s_D, SE, deff and MDE with the means masked, and Codex reviews `power.json` before unmasking [OBS:experiment/prereg.md] [OBS:candidates/B.md]. The synthesis keeps only "Claude supplies … before inferential execution". The masking and the review-before-unmasking are dropped without a reason. Without them, the rule-11 gate can be computed after the outcomes have been seen.
- **Contrast O and the planted-signal check.** Both disappear from Metrics and the sanity tests. Reasons exist: B called O redundant (prev-decision issue 6), and A asked for the planted-signal test to be removed. Neither reason is stated in the synthesis. Minor.
- **B's exchangeability check, and R1's rebuttal of it** (matching seed-level accuracy and token distributions cannot establish conditional independence), are not mentioned. Minor, because the donor branch is disabled.

## 2. Distortion, strengthening or misattribution

None found. Spot checks:
- R2's corrected headroom figures are labelled "planning inferences".
- B's MDE ranges and synthetic tolerances are tagged [SPEC] or "design constants".
- The out-of-tuple donor repair is credited to R2.
- "3/m: fatal in R1" is accurate; R2 rated it fixable, and the synthesis does not say otherwise.
- "Neither review suspects fabrication" matches both verdict blocks.

Two "convergent" bullets are tagged A+B but rest mostly on B's framing: that H measures what a perfect verifier would be worth. A supports this only implicitly, through G_* ≤ H_*. Not material.

## 3. Conflicts

All eight conflicts come with a resolving action and a cost; none is settled by argument. On "repair vs supersede", the template header says "To change a design, create a new experiment". That partly supports B's position, but the conflict is correctly left open with a provenance action, so this is not a faithfulness defect.

## 4. Review flags

Every fatal flaw from R1 and R2 is addressed:
- the in-tuple derangement;
- the C-0033 falsification claim;
- the finite-ladder bound;
- the prior-only token construction;
- clustering of the |D|·r continuations.

R2's points against A also survive:
- missing power numbers;
- the low proof-ladder CPU estimate;
- that W = 0 with prefix gain does not imply difficulty-only information.

## 5. Machine-readable blocks

- **`claims-jsonl`:**
  - Every line parses as an object with `op`/`id`.
  - The new IDs are C-0038 and C-0039, sequential from the next free ID.
  - All statuses are allowed by SCHEMA, and none is `supported` or `refuted`.
  - The status `parked` for C-0038 and C-0039 is defensible, though R2 called the repaired decomposition the main open question. If it stays `parked`, note that PROCESS.md l.57 ties parking to votes, and no `park` vote exists yet.
- **`prereg` (S1): not complete.** Apart from the comparator gap above, it leaves several measurement-free design choices as "must be specified":
  - the static-W control: feature list, fit, selector, grid and tie-breaking;
  - the simultaneous-interval procedure and its coverage scope;
  - the repaired prior-only synthetic data-generating process (token length must not depend on Y given θ);
  - a detectable effect for W.

  All the inputs needed already exist in A, B and R1, so these can be fixed now without any measurement. Alternatively, the unresolved parts can be removed from the lockable block. The previous iteration's failure was exactly a lock with unresolved defects [OBS:prev/decision.yaml].
- **Non-blocking:** the C-0035 row's "if false" cell, "mechanism cannot be decided by G alone", is not an outcome. The falsifier from the ledger, "UCL95(G_*) < 2.0 U on every covered family", should go there.

```verdict
approved: false
issues:
  - "Prereg comparator manifest drops registered comparators without stated reason: restore OR P^IND ONE/ASC-2 (accuracy-only per C-0031, as B proposed) and P^PHP ONE/PHP, OEIS PL-K and ONE-tool-attempt, ONE for MathConstruct/MathConstraint P_K, MathConstruct PL-2, and name JUDGE-MC2 vs JUDGE-EF explicitly — or give a per-item removal reason; H_star/G_star depend on this set."
  - "Restore the blind power gate from B and the existing registration: s_D, SE, deff, MDE per (family, class, contrast) written with means masked, Codex review of power.json before unmasking; the current text drops it without reason."
  - "Complete measurement-free prereg choices before the block is locked: static-W control spec (features, fit, selector, grid, tie-break), simultaneous-interval procedure and coverage scope, repaired prior-only synthetic DGP (token length independent of Y given theta), and a prespecified detectable effect for W — or move each unresolved component out of the lockable prereg into an explicit blocker list."
  - "State why contrast O and the planted-signal check are removed (B: O redundant / prev-decision issue 6; A: planted-signal test can reject a correct pipeline)."
```
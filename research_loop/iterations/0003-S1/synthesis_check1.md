# Phase C′: faithfulness check of `synthesis.md` (iteration 3, S1)

**Result: rejected.** Most of the synthesis is faithful. It keeps A's and B's main contributions with the correct reviewer support. It turns most disagreements into actions someone can carry out, and its `claims-jsonl` block is valid: no new IDs, nothing marked `supported` or `refuted`. Two problems are serious. The `prereg` block says of itself that it cannot be locked, yet approval would lock it. The block also overwrites E-0027 while the text says that registration must be preserved. There are also four items dropped without a reason and two misattributions. [OBS:synthesis.md] [OBS:process/PROCESS.md l.34] [OBS:experiment_template/prereg.md l.3–4]

## 1. Items dropped without a stated reason
- **B's proposed hypotheses C-0038 ("prior-only") and C-0039 ("attempt-level").** B gave each one a model (Y⊥s | θ vs I(s;Y|θ)>0) and predictions. The synthesis never mentions them by name and says "no new claim ID is consumed". They should be listed as deferred, with the reason (they depend on the unresolved donor-control conflict), or added as `hypothesized` with IDs C-0038 and C-0039. [OBS:candidates/B.md l.42–44, 53] [OBS:synthesis.md l.129]
- **B's way of handling comparator selection.** B names one comparator per cell in advance and, as a sensitivity check, re-picks the best comparator inside every bootstrap replicate. This is a competing fix for previous-decision issue 2, and it is fully specified. The synthesis adopts A's simultaneous-interval approach without listing B's alternative as either a conflict or a drop. R1 did give a reason ("narrows the estimand"), but the synthesis does not record it. [OBS:candidates/B.md l.69–78] [OBS:reviews/R1.md l.47]
- **B's pre-run power ranges.** B estimated an MDE of about 1–2 U for Euler and about 2–4 U for tail confidence, tagged SPEC. R2 criticised A specifically for giving no power numbers (rule 11). The synthesis drops B's ranges without comment. [OBS:candidates/B.md l.107–110] [OBS:reviews/R2.md l.26–28]
- **R2's objection that W is mostly already measured.** The within-pair rates (0.70/0.79) and the judge's 0.78–0.80 are already in the record. The synthesis keeps R2's other point about W (the "stopping alone" row) but not this information-gain objection. [OBS:reviews/R2.md l.23–25]

## 2. Distortions and misattributions
- **"Fatal" label on B's 3/m bound.** The Dropped table calls it a "Fatal inferential flaw" and cites both reviews. Only R1 called it fatal; R2 listed it as a fixable mislabel. [OBS:reviews/R1.md l.37] [OBS:reviews/R2.md l.86] [OBS:synthesis.md l.79]
- **R2 credited with rejecting the variance bound.** The Dropped row for C-0033 cites R2 for an "invalid variance bound". In fact R2 re-based the estimate on matched Euler seed pairs, got H ≈ 5.7 and an LCL ≈ 2.1 using that same bound, and said the Euler conclusion "probably survives". Conflict row 1 partly preserves this, but the Dropped row misattributes it. [OBS:reviews/R2.md l.66–70] [OBS:synthesis.md l.78]
- **B's position on E-0027 called "unsupported".** The synthesis says mandatory supersession of E-0027 is "unsupported". But `experiment_template/prereg.md` l.4 says "To change a design, create a new experiment." Neither review nor the synthesis weighed that line. The conflict's resolving action should include it, rather than having it dismissed by argument in the Dropped table. [OBS:experiment_template/prereg.md l.4] [OBS:synthesis.md l.81]

## 3. Conflicts
The conflict table has a resolving action in every row. Beyond the E-0027 item above, no conflict is settled by argument alone.

## 4. Fatal flaws and fabrication flagged by reviews
Nothing a review flagged as fatal is ignored. B's derangement flaw, the C-0033 falsification and the 3/m bound are all removed, and no fabrication is asserted. One verifiability gap: `check_feedback.md` is cited 8 times but is not in the bundle, so those citations cannot be checked here. [OBS:synthesis.md]

## 5. Machine-readable blocks
- **`claims-jsonl`:** all six lines parse as JSON on inspection, use status `open` or `hypothesized`, and use no new IDs.
- **The prereg is incomplete and cannot be locked.** Approving the synthesis applies and locks the prereg [OBS:process/PROCESS.md l.34], but the block says "DRAFT — NOT LOCKABLE OR EXECUTABLE". Specifically:
  - The primary estimands H\* and G\* need a simultaneous-inference procedure that is still unspecified (blocker 2).
  - W appears in the hypotheses table but is marked not executable.
  - The learned cross-fit pipeline has no known-answer test. The planted-signal check was removed, and both A's synthetic-DGP test and B's calibration study are blocked. The template requires such a test ("plant a synthetic effect…").
- **The registration's identity is unresolved.** The block is titled E-0027, so applying it replaces E-0027's locked prereg (hash `7309621c…`). That contradicts the synthesis's own instruction to "preserve the existing registration and hash".

```verdict
approved: false
issues:
  - "Prereg block is self-declared 'NOT LOCKABLE OR EXECUTABLE' but approval applies and locks it (PROCESS.md l.34). Emit a lockable core: specify the selection-aware inference for H_star/G_star concretely (e.g., B's pre-named comparator per cell with argmax re-selected inside every bootstrap replicate, or a fully specified within-cell simultaneous bootstrap with stated multiplicity scope); include a specified synthetic known-answer test of the learned cross-fit pipeline with a numeric tolerance; move W, the donor extension and the calibration study out of the hypotheses/metrics into a deferred list."
  - "Resolve registration identity before emitting the block: the block is headed E-0027 and would overwrite its locked prereg (hash 7309621c...), contradicting 'preserve the existing registration and hash'. Either register a new experiment id or state an auditable amendment that keeps the old prereg/lock; take experiment_template/prereg.md l.4 ('To change a design, create a new experiment') into account instead of labelling B's position 'unsupported'."
  - "Record B's proposed hypotheses C-0038 (prior-only) and C-0039 (attempt-level) as deferred with a reason (dependent on the donor conflict) or add them as hypothesized with ids C-0038/C-0039; they are currently dropped silently."
  - "List B's pre-named-comparator scheme (with argmax re-selection per bootstrap replicate) as a conflict or a dropped item with R1's stated reason; it is currently dropped silently."
  - "Retain B's pre-run MDE planning ranges (Euler ~1-2 U; tail-confidence ~2-4 U) as [SPEC] planning inputs to the masked power gate, or state why they are dropped; R2 flagged the absence of power numbers."
  - "Fix attributions in the Dropped table: the 3/m bound was fatal per R1 only (R2: fixable); the 'invalid variance bound' objection is R1's, while R2 re-based Euler P2 headroom on matched seed pairs (H~5.7, LCL~2.1) and judged the Euler conclusion likely to survive."
  - "Add R2's information-gain objection to W (within-pair selection rates already measured: 0.70/0.79 tail confidence, 0.78-0.80 judge) to the W conflict row."
  - "Include check_feedback.md in the bundle or re-tag its 8 citations to prev/decision.yaml / experiment/prereg.md where those support the statement."
```
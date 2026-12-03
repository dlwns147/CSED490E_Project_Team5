**Summary.** I checked `synthesis.md` against both candidates and both reviews. It is faithful. It starts from B's E-0100 evidence and keeps A's conditional models and prior-art point. It removes the claims both reviews flagged: the lower-bound rescue accuracy used as a point estimate, the Luby-style theorem stretched to finite-budget accuracy, and the ICC (between-problem intra-class correlation) evidence assigned to the wrong hypothesis. The E-0100 numbers the synthesis adds beyond the candidates match the stored scoring log:

- RESTART minus ONE: +2.65 accuracy points [+1.57, +3.82] and +3.75k tokens [+2.97, +4.58].
- RESTART minus ASC-2: −0.78 points [−2.16, +0.69] and −12.80k tokens [−14.34, −11.30].
- Trace counts of 778, 104 and 138.

I did not re-check the P01 figures or the C-0042, C-0054 and C-0058 statuses. The P01 figures come from the reviews, and I took those statuses from `knowledge/INDEX.md`.

1. **Dropped items.** Everything dropped appears in a table with a stated reason. That covers the 2.5× rescue claim, the third-attempt +1 point forecast, the numeric thresholds, the exclusion of infrastructure failures and the claim that the shorter-attempt cutoff is novel. The graveyard (G-0002) is respected, and nothing is revived.
2. **Distortion.** I found none. B's conditional arithmetic, such as the up-to-5.1k tokens from capped second attempts, is labelled as not measured. B's priors are recorded as B's judgments and not adopted. Nothing is promoted from `[SPEC]` to fact.
3. **Conflicts.** Each of the six disagreements maps to a cheapest resolving action with a cost, and not to a ruling.
4. **Review flaws.** All fatal flaws and the citation slip were handled. The synthesis cites only the IPL DOI for Luby et al. It also fixes both reviews' points: A's missed E-0100 evidence, and the need to bootstrap over the 170 problems because the 1,020 rotations overlap.
5. **Blocks.** Ids C-0113 to C-0118 are sequential from the given next free id. All are `hypothesized`, none is `supported` or `refuted`, and each has a prediction and a falsifier. The C-0100 update leaves its status `open`. The refs and threads blocks are well-formed. One caveat: the local docs don't show the `op: update` syntax, so I could not check it. There is no prereg in S3, so the queue-admission check does not apply.
6. **Readability.** IDs and abbreviations are explained on first use, and the brief has no tags, JSON or A/B labels. It says "we don't know" and names the cheapest next step.
7. **Research overview.** Every "established" item is a ledger claim with `supported` status. The hypotheses are labelled as hypotheses, and the graveyard items are listed.

Two minor, non-blocking gaps: commitment failure (B's H3) and the family sign-flip (B's H6) survive in prose but get no ledger entry. The `op:update` syntax is unconfirmed (point 5).

```verdict
approved: true
issues: []
```

**Vote.** The synthesis's S1 vote is sound. Thread T05 has no results in its inbox, so S8 is unavailable. The cheapest uncertainty reduction is a bounded, zero-GPU design that first checks which diagnostics the existing fresh Euler records can support. That design should cover the problem-conditioned submission hazard, a fully charged matched-cost frontier comparison against the strongest baseline mixture, and an evaluation and accounting audit. Its minimum detectable effect has to be computed for the actual contrast before anything runs.

```vote
next: S1
focus: [C-0100, C-0113, C-0114, C-0117, C-0118]
reason: "Design a zero-GPU diagnostic for C-0100 (does the RESTART policy beat the strongest matched-cost baseline mixture?) that separates within-problem submission dynamics from problem difficulty, charges every token, audits grading and cost accounting, and computes the minimum detectable effect for the actual contrast first."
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
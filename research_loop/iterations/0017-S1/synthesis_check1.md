# Phase C' — Faithfulness check of the iteration-17 S1 synthesis

## Summary

I compared `synthesis.md` against both candidates and both blind reviews, and checked its ledger updates against `knowledge/claims.jsonl`. The synthesis is faithful. It builds on Candidate B's Euler identification-and-precision diagnostic. It keeps Candidate A's MathConstruct nested-partition comparison as a narrowed fallback. Every A item it drops comes with a stated reason taken from the reviews. I found no fabrication, no evidence strengthened beyond its source, and no conflict settled by argument alone. The problems I found are minor and do not justify rejecting it.

## 1. Dropped items
- **A's stop rule, its "rare failures make a stop likely" argument and its MathConstruct MDE gate.** These are dropped with reasons. The 3/q̂ > 100 stop wrongly halted the whole ceiling endpoint; review R1 called this fatal and review R2 called it fixable. The 6.8% synthetic detection rate does not measure Euler power. The MDE formula divided the bootstrap standard error by √n a second time. All three reasons match R1 and R2.
- **A's Proposal 3 (the C-0048 defect-enrichment audit).** It is dropped with a reason: a defect-rate difference alone cannot determine corrected headroom. Its bounded validity audit is kept inside the top diagnostic.
- **A's label-free failure count (Stage 0).** It survives as the `inventory` mode in the E-0049 preregistration (E-0049 is the proposed Euler identification diagnostic).
- **A's cross-fitted F1 rule** (a lower bound on what a gate using only pre-purchase information can achieve). It survives as a proposed achievable lower bound.
- **A's "retire the Euler line" rule.** It is kept as an open conflict, not silently dropped.
- **A's prediction column "shortness is only a termination proxy" (claim C-0073, owned by thread T01).** It is kept only indirectly, through "report shortness branches and finish strata separately". This is acceptable because thread T01 owns C-0073.

## 2. Distortion or misattribution
None found. The synthesis says R1 called the stop rule fatal and R2 called it fixable, which is correct. B's critique of the clipped rescue planting is correctly framed as reasoning about the proposed replacement, not a defect in E-0048 (the stopped Euler failure-partition diagnostic), as R1 asked. The figures 6.8% and 96.6% (each over 500 synthetic panels) and 51.5% / 10.50 thousand tokens match `experiment/results/ka.json` and `experiment/prereg.md`.

## 3. Conflicts
There are four conflicts: the stop rule, trust in the stored labels, retire versus redesign, and how broadly the MathConstruct comparison applies. Each has a resolving action and a cost. The label-trust dispute between R1 and R2 becomes "report recorded-label estimates and conservative bounds separately", which is an action, not a verdict.

## 4. Fatal flaws flagged by reviews
Both fatal flaws that R1 found in A are handled. The stop rule is removed, and the MathConstruct conclusions are narrowed in the shortlist and in the C-0047 note.

## 5. Machine-readable blocks
- The `claims-jsonl` block has four valid `update` lines. The statuses for C-0047, C-0048 and C-0059 stay `hypothesized`, and C-0057 stays `open`, all unchanged from the ledger. No `supported` or `refuted` status is assigned and no new IDs are created, so next_free_claim_id C-0080 is untouched.
- The preregistration is complete: hypotheses, design, sanity tests, metrics, MDE handling, decision rule, budget and pseudocode are all present.

## 6. Readability (minor, non-blocking)
- "OWN-EF" is explained only as "the stored attempt protocol".
- The `eulert` file set is never explained.
- The brief names MathConstruct without saying what it is.
- The brief's "Result." section describes a proposed diagnostic rather than a result. It does say plainly that we don't know Euler's ceiling or its precision yet, so it does not overstate.

The brief has no evidence tags, no JSON and no A/B labels, and it is written in English (`human_language: en`).

## 7. Research overview
The synthesis has no `research-md` block, so item 7 does not apply.

```verdict
approved: true
issues: []
```
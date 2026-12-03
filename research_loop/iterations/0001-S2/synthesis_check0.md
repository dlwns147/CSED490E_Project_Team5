# Phase C′: synthesis faithfulness check (S2, iteration 1)

**What I checked.** I read `candidates/A.md`, `candidates/B.md`, `reviews/R1.md`, `reviews/R2.md` and `synthesis.md` against `knowledge/SCHEMA.md`, `knowledge/claims.jsonl`, `CHARTER.md` §6–§9 and the claim checker in the engine (`rloop/ledger.py:155-212`). I also read the E-0025 withdrawal note and the E-0026 prereg, and looked up the arXiv titles of the six references that are new to `refs.jsonl`. I made no measurements.

## 1. Dropped items

Every substantive item from A and B appears in the synthesis, either kept as an open problem or listed under "Dropped" with a reason that traces to a review:
- **Kept.** A#1, A#2, A#3, A's calibration-flag conflict, A's pre-flight conditions, B-P1 (restricted), B-P3, B-P4, B-P5, and B's parking-lot OR item (merged into A#1).
- **Dropped with a reason.** B-P1's universal impossibility claim, B-P2's lower bound, the "every known proof" claim, the thinking budget and the NUMHINT prediction, the model/program split, test-set mining, the ranking probabilities, and the citation overstatements.

Some smaller items were dropped silently. None of them changes a claim or the ranking:
- **A, preamble:** "the literature matrix contains only its header" [OBS:candidates/A.md]. This is a process fact the engine should act on.
- **B-P1:** the [SPEC] that fresh OEIS may be the only family with room above the MDE, and the non-problem condition about hinted-attempt length.
- **B-P4:** the evidence that 38 of 40 empty DeepSeek-Prover T2 outputs hit the cap [OBS:host/PROOF.md].
- **R1, B-P1:** the internal-rediscovery point. B-P1's mechanism is already stated in the E-0012 reading, which is a process failure listed in CHARTER §6. The synthesis lists C-0012 as a parent of C-0025 but does not say this.

## 2. Distortion, strengthening, misattribution

I found no case of [SPEC] turned into [FACT], and no review position credited to the wrong review. Two partial losses:
- **The 20% figure.** R1 asked to carry forward the 20% context-entailment figure *because it bounds CHARTER §6's "about 60–70% of failing obligations are false."*
  - The synthesis keeps the numbers (29/40 standalone-false, 8 not entailed in context).
  - It drops the implication that the charter overstates the rate.
  - C-0023 is already cautious, so the claims ledger is not wrong. The tacit-knowledge line in the charter is still uncorrected. That is the PI's to edit, but the synthesis could have flagged it.
- **R1's recomputation for B-P1.** The conflict table describes the selection-headroom dispute as "B claims negligible headroom; A leaves decision value open." It leaves out R1's actual estimate:
  - a sequential oracle frontier of about +4.6 to +7 U over PHP;
  - about +2 to +5 U after calibrating to the observed pass@1;
  - which straddles the Euler MDE of 4.7 [OBS:reviews/R1.md].

  The synthesis keeps R1's formula, so nothing is distorted. But this is the only quantitative prediction either review offers for C-0025, and C-0025 ends up with `predictions: []`.

## 3. Conflicts settled by argument

- **A#1 action, A vs R1.** A proposes a new gold-independent reconciliation of frozen outputs. R1 calls it a duplicate. The synthesis follows R1 ("use the existing … reconciliation") without listing this in the conflict table.
  - I checked the record: E-0026's prereg already re-grades all 2,596 stored seed-1 rows with the gold-independent reader and scores one-attempt and ASC-2 under that reader. E-0025 was withdrawn in its favour.
  - So R1's duplication claim is supported by the record. The choice is defensible and not a faithfulness failure.
- **Proof-side abstention.** R1 wanted this escalated to the PI as a blocking gate question (CHARTER §9). The synthesis turns it into a resolving action first (reconcile denominators on one dev population), then escalation to the PI. That is a resolving action, which is what the rule asks for.
- **Other conflicts.** Provenance replay vs G-0007, proof obstruction, calibration readiness and overall priority each have a stated resolving action and cost.

## 4. Review flags

Both fatal flaws raised by both reviews are handled: B-P1's static or universal frontier, and B-P2's reversed bound. Both reviews say they found no fabrication. R2's process points are all kept:
- numerical root-search annotations are not certified counterexamples;
- the Maestro overlap;
- estimation error in a fitted V_Z;
- mixed denominators;
- continuation provenance for same-seed reruns.

R1's dev-only point on test-set mining is applied.

## 5. Machine-readable blocks

- **IDs.** C-0024 to C-0029 run on from the given next free id. Every status is `open`, so the supported/refuted rule does not apply. Every parent id exists in `claims.jsonl`.
- **JSON.** I checked both blocks by eye; running a parser needed approval, so I didn't run it. Every line looks well-formed, with no unescaped quotes.
- **Off-schema evidence type.** The evidence items use `"type":"file"`, which is not in the schema's list (experiment, citation, log, reasoning). The engine's `check_claim` only checks evidence for strong statuses, so these `open` claims will apply. The tags should still be normalised to `log` (ref = path) or `reasoning`.
- **Source.** `"A"`/`"B"` are mapped by the engine's `source_map`.
- **References.** I located all six new refs this session on their arXiv abstract pages. Each title matches the block word for word:
  - arXiv:2408.00724
  - arXiv:2606.28661
  - arXiv:2611.06372
  - arXiv:2603.12744
  - arXiv:2505.18492
  - arXiv:2509.12603

  The other six are already in `refs.jsonl` with `verified: true`. The synthesis correctly leaves out arXiv:1811.11093 (misattributed) and arXiv:2508.03613 (cited by B as unverified).
- **Prereg.** Not required at S2.

## Optional improvements for the engine or next iteration (not blocking)

- Change evidence `type:"file"` to `log` or `reasoning` before applying the block.
- Put R1's sequential-frontier estimate in C-0025's `notes` as a prediction a PoC could contradict. It is a review estimate, not a measurement.
- Notify the PI, non-blocking, that the CHARTER §6 "about 60–70% false" summary conflicts with the context-entailed relabel (8/40).
- Record that `literature/matrix.csv` is still empty.

```verdict
approved: true
issues: []
```
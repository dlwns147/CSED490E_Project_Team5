I've read both candidates and checked their citations and claim IDs against the ledger. Here is the review.

# Phase B review: S3 hypotheses for C-0070 (does label-free RL improve math computation on the accuracy–tokens trade-off?)

## Summary
Both candidates are honest that no RL run exists yet. Neither has a fatal flaw, and I found no fabricated citations. Candidate A has the stronger mathematics. In particular, it shows that the ledger's p(1−p)(2r−1) is an identity about selecting between two attempts, not a learning law, and that a logit-space gradient step picks up an extra p(1−p) factor. But A never turns this into numbers, and its top measurement stops short of an RL go/no-go. Candidate B is more useful for the next step. Its six hypotheses map onto a concrete stored-row census that costs no GPU time and settles statistical power and difficulty starvation outright. B also carries a few small citation slips and one derivation that it asserts without showing.

## Candidate A

**Fatal flaws:** none.

**Evidence problems**
- A cites TTRL as arXiv:2504.16084 and says it verified it. That ID is not in `knowledge/literature/refs.jsonl`. I did not re-check it either way, so it should be confirmed before it goes into a refs block. The Tool Verification paper (arXiv:2603.02203) is in refs.jsonl as verified.
- The OBS paths point into `/home1/.../E-0040/`, outside the bundle. The ledger claim C-0054 (shorter attempts discriminate correctness on MathConstruct) does support the numbers 0.661 and [0.545, 0.770].

**Fixable weaknesses**
1. **Theory without quantitative predictions.** Project rule 12 asks for a derived, quantitative prediction the PoC can contradict. A derives Δp_i = η[p_i(1−p_i)]²(2r_i−1). That would predict a slope in per-problem Δpass@1, but A never states it as a test. Every falsifier is phrased as "sufficiently precise", with no effect size.
2. **No hypothesis for power or difficulty starvation.** Neither "the effect is below the MDE" nor "most problems have p near 0 or 1, so there is no gradient" appears. Given G-0007 (P-PHP was underpowered: MDE ≈ 4.7 U at n = 170), these are the most likely boring outcomes.
3. **H4 (shared-parameter interference) has no test.** Per-problem gradient inner products on a 20B model have no cost estimate and no feasibility check. As written, H4 is unfalsifiable in practice.
4. **The recommended measurement is not powered either.** A says "no numerical MDE is justified". But the stored rows are enough to compute s_D now, which is exactly what B proposes.

**Unique value (should survive)**
- **Selection is not learning.** Δacc = η g_Yᵀ P g_R: the change in accuracy depends on the dot product between the reward gradient g_R and the correctness gradient g_Y (P is the optimizer's preconditioning), not on ranking accuracy r alone.
- **The extra p(1−p) factor under a logit-space step.** This sharpens the theory C-0070 says it will test.
- **Replicator dynamics for agreement reward.** Under majority-vote reward, the correct answer's probability falls when the mode is frozen on a wrong answer.
- **H3 as a conditional-independence test.** Y ⊥ L | (i, Z): correctness is independent of length L once you condition on problem i and termination state Z (finish reason, truncation, failure kind). This is a cleaner test of the length confound than B's version.
- **H5's U decomposition.** A splits the gap between recorded and validated utility into a label-error term and an uncharged-token term.

**Clarity**
- Several paragraphs are dense LaTeX with little prose. Examples are "frozen reward R" and "symmetric binary reward noise … calibration assumption".
- E-0040 is explained. "Execution-matched" and "lineage" are not defined.

## Candidate B

**Fatal flaws:** none.

**Evidence problems**
1. **H2 cites C-0031 for the wrong finding.** B writes "Majority vote (ASC-2) shows modest gains in Part A [C-0031]". C-0031 actually says that PHP improves accuracy by 0.96 points over its stored base on OR. It also says PHP shows no demonstrated utility gain and no demonstrated difference from ASC-2. It does not measure majority-vote gains.
2. **The C-0046 "correction" is cosmetic.** B frames π_i(r_i−½) as a fix, but π(r−½) = p(1−p)(2r−1) exactly. The iteration-12 note only stops a 2× double-count inside the 100·π(2r−1) payoff. It does not change the ledger formula. B should say that, not imply the formula was wrong.
3. **H1's gradient claim is asserted, not derived.** B says the group-relative policy-gradient update is "proportional to π_i(r_i−½)" but gives no derivation. Candidate A shows that the dependence on p differs under a logit parameterization. So the slope test should regress on the model-specific quantity.
4. **One number I could not confirm from the ledger excerpts.** I could not find "AUROC 0.44→0.83 [E-0004]" in what I read.
5. **Numbers I did confirm.** "20 of 40" matches C-0006. The arXiv:2606.28661 title is in refs.jsonl as verified.

**Fixable weaknesses**
1. **The H2 ceiling holds only in an idealization.** "Trained pass@1 ≤ base maj@N" is true only for the limit of pure mode-sharpening. Finite-rollout optimizers and a drifting mode can break it. The falsifier should allow for that.
2. **M1's MDE uses the wrong variance.** The stored rows give the variance between base seeds, not the paired variance between a trained and an untrained model. Variance across training runs must be added. B half-acknowledges this in H5.
3. **H3 bundles two mechanisms.** Length hacking and empty-answer collision under majority vote are distinct and need separate predictions.
4. **H6 overlaps H1.** Both act on π. H6's unique prediction (a mid-p filtered pool gives a larger gain per step) is good, but it needs an RL run.

**Unique value (should survive)**
- **H5 (underpower) and H6 (difficulty starvation)**, both decidable from stored rows. A has neither.
- **The M1 census.** For every problem it computes p̂, π̂, and r̂ for three candidate rewards: leave-one-out majority vote, the shorter-attempt rule, and tail confidence. It also reports the modal-wrong share, the empty-collision share, and the MDE, at 0 GPU-h.
- **The sign-flip prediction for problems with r̂ < ½.** B says these problems should get worse after training.
- **A memory and throughput dry run** for RL on gpt-oss-20b before registering a pilot.
- **Explicit test-time-leakage concern** for TTRL in H4.

**Clarity:** good overall. IDs are explained and units are given. "OWN-EF" and "ASC-2" are not defined.

## Head-to-head
B is more useful next. Its M1 census is free, and it settles power (H5) and difficulty starvation (H6) outright, which decides whether any RL pilot is worth GPU-hours. A's best contributions should be merged into the synthesis:
- the gradient-alignment correction with its extra p(1−p) factor, which replaces B's undemonstrated proportionality in H1;
- H3 as a test conditioned on termination state;
- the replicator account of wrong-mode amplification.

A on its own leaves no computed gate and no quantitative prediction.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: ["C-0031 misattributed as evidence of majority-vote (ASC-2) gains; it reports PHP vs base and no demonstrated difference from ASC-2"]
```
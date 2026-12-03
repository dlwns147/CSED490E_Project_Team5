I reviewed both candidates and judge **A** more useful for the next step. Neither has a fatal flaw. A has one overstated evidence claim, and B drops two mechanisms that A keeps, citing a graveyard entry that does not actually rule them out. A's numbers match the stored report (H = 3.81 U, PHP 59.41% at 23.54k tokens, ASC-2 54.80%, `pass: true`) [OBS:experiment/results/report.json]. Neither candidate cites any paper beyond DeepConf (arXiv:2508.15260), so I found no fabrication.

## Candidate A

**Fatal flaws.** None.

**Evidence problems.**
- **"Any number" is overstated.** H4 says "E-0014 found that a wrong hint helps through 'any number'" and tags it `[OBS:E-0014]`. The ledger's record of E-0014 is C-0014: "Neither registered correctness contrast separated the near, extreme, and no-hint conditions at the tested sample size." That result is imprecise. It neither shows that any number helps nor that it does not. H4's "for" evidence should be downgraded to `[INFER]` from the directive's "hint adoption plus fallback copying" summary.
- **Contributions treated as rates.** H4's "against" evidence uses the withdrawn E-0049 contributions (−2.76 U and −2.00 U). A correctly flags these as contributions, not conditional rates. They should not count as evidence either way.

**Fixable weaknesses.**
- **H3 and the graveyard.** H3 (preservation) is a two-way split: hint-anchored copying of correct first answers versus recomputation. That sits close to G-0006 (the retired adoption mixture, revived only if "a two-component model (adoption + recomputation) predicts held-out PERT outcomes within 8 points"). A applies this revive condition to H4 but not to H3. H3 needs either the same held-out-prediction commitment or an argument for why it is a different mechanism. It is different, because it is about selection harm on correct first answers rather than adoption of the hint. A should say so.
- **M1 may be infeasible.** It depends on the submission status σ, which may be censored by the 300-character output prefixes. A notes this and sets an infeasibility rule (more than 10% ambiguous), which is good. Since M1 is the headline measurement, the plan needs a fallback if that rule triggers.
- **H1 and H3 overlap.** H3's prediction compares seed-5 PHP with six-rotation ASC-2, which is exactly the provenance mismatch H1 describes. H3's test should be run only on the matched reconstruction from M2.
- **No cost estimate for M4.** A leaves the GPU-hour cost of M4 (the fresh three-arm run) open. It does name the cheapest way to estimate it (per-attempt seconds in jobs.jsonl).

**Unique value that should survive into the synthesis.**
- The **random-number-hint arm**, the single cheap manipulation that separates preservation (H3) from submission conversion (H4).
- **H6, the explicit power hypothesis.**
- The **checkpointed A_t curve** for late information, which predicts *where* the jump in value occurs, not just that value rises.
- A **zero-GPU first step** that combines M1, M2 and M6.
- The **arithmetic restating PHP's gain as utility**: about +0.8 U for PHP over one attempt, versus about −5.0 U for ASC-2.

**Clarity.** Good overall. "PERT" (in the G-0006 quote) is never defined.

## Candidate B

**Fatal flaws.** None strictly fatal. However, B uses G-0006 to exclude preservation and termination mechanisms altogether ("I therefore propose no new adoption, preservation, or termination mixture"). That misreads the graveyard rule. Rule 3 only requires stating a revive condition. Preservation is not the adoption mechanism G-0006 retired. As a result, B has no hypothesis about *why* hinting might beat fresh resampling, only that the contrast might be confounded. That leaves C-0085 (hinted versus fresh) without any mechanism to test.

**Evidence problems.** None found. B's tags are conservative and accurate.

**Fixable weaknesses.**
- **Fewer hypotheses than asked.** B gives 4 hypotheses where the stage asks for 4–6, and there is no variance or power hypothesis even though G-0007 already recorded an MDE of about 4.7 U at n = 170.
- **No per-GPU-hour pick.** The "single measurement" is a large, fully logged fresh panel, and B admits it has no throughput estimate. That does not answer "highest discriminative power per GPU-hour".
- **Restated ledger thresholds.** Several falsifiers ("sufficiently precise", "prespecified practical margin") repeat thresholds that already exist in the ledger instead of giving numbers.
- **Mostly placeholder table.** Most discrimination-table cells say "need not" or "may", which gives little to discriminate on.

**Unique value.**
- The **identity for C-0059**: the rescue-rate gap q_F − q_N = (λ_F − λ_N)(q_T − q_P). This is the gap between first attempts that ended in a process failure and those that submitted a wrong answer, written as transient-failure share times the difference in rescue probability for transient versus persistent errors.
- The **decomposition of the utility gain conditional on failure, E[D|F]**, which shows that a real rescue advantage can still be wiped out by selection harm and token cost.
- The **standardized-contrast formulation of execution confounding**.
- The **warning that E-0049's variance cannot be reused** for a hinted-versus-fresh MDE.
- The **requirement that offline validation sample concordant as well as discordant pairs**.

**Clarity.** Readable, but abstract. The brief gives no numbers or baselines, so the PI learns nothing about the size of the gap.

## Head-to-head
A is more useful for the next step:
- It covers all four focus claims, including a real mechanism for C-0085.
- It includes both "boring" explanations: a provenance artefact and noise.
- It gives concrete numeric predictions.
- It names a zero-GPU first step plus one decisive GPU manipulation (the random-number hint).

B's main contributions are the failure-mixture identity for C-0059 and its tighter evidential discipline. Both should be merged in. A's "any number" attribution to E-0014 must be corrected, and H3 needs a stated position on G-0006.

```verdict
preferred: A
fatal:
  A: []
  B: []
fabrication_suspected:
  A: ["Claim that E-0014 found a wrong hint helps through 'any number' is not supported by the ledger (C-0014 records that the near, extreme and no-hint contrasts were not separated); misattribution, not a fabricated citation"]
  B: []
```
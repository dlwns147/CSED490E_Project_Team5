# Phase C′: faithfulness check of `synthesis.md` (iteration 7, S1)

**Inputs checked:** `candidates/A.md`, `candidates/B.md`, `reviews/R1.md`, `reviews/R2.md` and `synthesis.md`. I compared them against CHARTER, the directives, `STATE.yaml` and claims C-0035 and C-0046 to C-0054. As data, I also read E-0035 `results.md` and the `poc/headroom.py` docstring and code (to check whether KA-0 can be run), and I fetched ALGO (arXiv:2305.14591v3) this session.

## 1. Items dropped without a stated reason

- **Mostly none.** Every substantive item from A and B appears in the synthesis or in its Dropped table with a reason taken from a review:
  - A_early, D_p and G_band were dropped because of R1's low-information finding and R2's ceiling and falsifier objections.
  - The J*-only gates were dropped per R2.
  - The universal S₁ exclusion and its graveyard entry were dropped per R2's factorization objection.
  - C-0056 (J_sil ≤ 0.2) was not added because R1 found the threshold asserted rather than derived.
  - CHECK-J was deferred, and R1's anchoring pilot is recorded.
  - Proposal 3 is ranked second, with R2's "sensitivity, not audit" caveat.
  - A's G_TOK reconciliation and R2's warning about matching the pair distribution are both kept.
- **Minor gap (non-blocking).** B noted that OEIS-REF and AIME are not covered, and that whether a ≥2-seed panel exists is unknown, cheapest check: list `results/` (B §4 and Parking lot). The synthesis neither mentions this nor carries the check forward. The 11-19/11-22 directive says every step runs on all sets where applicable, so the next S1 design should either state why they are excluded or run the listing. B had already scoped them out with a reason, so this is not a faithfulness failure of the synthesis.
- **Minor.** B asked for trace summaries per stratum (visible vs silent). The synthesis lists the same trace categories but does not say they are split by stratum.

## 2. Distortions, upgrades or misattributions

- **Attributions to R1 and R2 are accurate.**
  - "R1 treats S₁ as a class-wide ceiling" matches R1's "fix the economics of every silent-stratum checker".
  - R2's "sound but unfinished" matches R2's text.
  - The PROV2 unseen-seed figure of +1.85 [−0.43, +4.31] U, with independent arms, is attributed correctly to R1.
- **No speculation is promoted to fact.**
  - The 3-U planning margin is tagged [SPEC].
  - R1's break-even shares (0.40, 0.72, 0.32) are tagged [SPEC] and explicitly not used as a power gate.
  - The B §0 thresholds are kept only as a qualitative constraint.
- **ALGO location (minor).** The synthesis writes "[FACT:arXiv:2305.14591] Table 1 reports 88.5% for LeetCode and 72.0% for CodeContests." The numbers match the paper. In the version I fetched, though, 88.5% comes from the Figure 2 caption and §4.3, and "72%" appears only in the §4.3 text; I found no table holding these rates. The location should read "Fig. 2 / §4.3". This is not fabrication: the paper and both numbers check out.
- **Dangling reference (minor).** The prereg says it "incorporates the repairs requested in check_feedback.md". That file is not among the phase inputs, so I cannot check the statement. The reference should be removed or the file supplied before lock.

## 3. Conflicts resolved by argument rather than by action

None. All five rows in the Conflicts table have a scheduled, zero-GPU resolving action:
- E[V] and the m_z intervals for R1's information-gain objection;
- KA-3.2 heterogeneous-flag tables for the universal-frontier dispute;
- KA-3.3 matched-J tables for whether J identifies utility;
- KA-3.4 gate recovery for learned gates versus ceilings;
- the literature check for ALGO.

On the frontier dispute, the synthesis adopts the conservative restricted interpretation only until the controls are reviewed, and says outright that the controls cannot test whether real checkers meet the assumptions. That is an honest action, not an argument.

## 4. Review findings the synthesis might have ignored

- **R1's fatal finding on A** (A_Z ≥ (E[V])₊ ≈ 2.3 / 2.2 / 4.1 U, so the negative branch is unreachable) is acknowledged. A_Z is demoted to a secondary endpoint, and no broad C-0047 decision follows from it.
  - The decision table still has an "A_Z wholly below 2 → exclusion" row. That row is harmless, because it leads to S2 either way, but it is near-unreachable.
- **All three of R2's fatal findings on B** are handled: the exclusions were removed, J-only gating was removed, and the cross-fit and D_p exclusions were dropped.
- **R2's point that headroom-derived MDEs are not power gates** is adopted. S₁ gets its own variance preflight.
- **Fabrication:** neither review suspected any, and I found none.

## 5. Machine-readable blocks

- **`claims-jsonl`:** one entry, C-0055, which equals the next free id. It is `kind: question`, `status: open`, with no supported or refuted status, and its parent ids exist. By inspection it is well-formed JSON. I could not run a parser here because the command needed approval.
- **Prereg is complete against the template.** It has:
  - type and target claims;
  - a hypotheses table with contradicting results;
  - manipulated and controlled variables;
  - a frozen manifest with file patterns, matching `headroom.load()` and `T.R`;
  - comparators fixed a priori (ONE and VISIBLE-REPLACE);
  - seeds, metrics, clustering, B = 20,000 and the seed value;
  - familywise alpha with explicit tails;
  - an MDE / power gate frozen before the means are read;
  - known-answer tests, a decision rule, budget and pseudocode.
- **Known-answer truths re-derived by hand:**
  - **KA-1:** S₁ = 0.6·½·(50−40) = 3; S₀ = 27; with c = 60, S₁ = −3 and S₀ = 33.
  - **KA-2:** m₀ = 3, m₁ = −3, A_Z = 3, 0 and 0 across the three configurations.
  - **KA-3.1:** the factored expression is exact under constant rates.
  - **KA-3.3:** (0.5, 0) gives 12 and (1, 0.5) gives 11, so the same J gives different utilities, as intended.
  - **KA-0 is runnable.** In `headroom.py`, O₂ − ONE equals max(0, 100(1−y₁)y₂ − c₂), which is E[V₊]. E-0035 reports +7.14 / +2.85 / +6.45 for K=2 against ONE, so the reproduction target is well defined.

## Notes to fix before lock (non-blocking)

1. Correct the ALGO location to "Fig. 2 / §4.3".
2. Remove the `check_feedback.md` reference or supply the file.
3. State that trace summaries are reported per visible/silent stratum.
4. Carry B's OEIS-REF/AIME panel-existence check into the next S1 design.

```verdict
approved: true
issues: []
```
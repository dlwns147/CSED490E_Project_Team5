# Phase C′: faithfulness check of `synthesis.md` (iteration 5, S1)

I checked the synthesis against `candidates/A.md`, `candidates/B.md`, `reviews/R1.md` and `reviews/R2.md`, and against the record they cite: `claims.jsonl`, `poc/headroom.py`, `poc/tir_submit.py`, `host/collab/data/provx.py` and `docs/prereg/PREREG_DIFF.md`.

## 1. Items dropped without a stated reason

- **B's prior PROV2 measurement was dropped, and it bears directly on the chosen design.**
  - B based its expectation on "PROV2 ≈ +1.2 U (CONF-E2)". [OBS:candidates/B.md]
  - The synthesis's "Frozen provenance rule" is PROV2: acquire attempt 2 only when attempt 1 is unsupported, and return attempt 2 unless it is also unsupported.
  - PROV2 − ONE has already been measured several times on Euler: +1.93 [+0.15, +3.81], +1.85 [−0.43, +4.31], +0.88 [−0.85, +2.86] and +0.98 [−1.93, +4.21]. [OBS:docs/prereg/PREREG_DIFF.md l.1511–1512, l.1612]
  - The synthesis keeps R1's E-0017-based directional guess but leaves out this datum. It does not say that its primary rule is PROV2, what a replay adds beyond the earlier measurements, or whether the E-0035 Euler seeds (S0, 1–6) overlap the rows PROV2 was measured on.
  - This matters for rule 11 (MDE against the plausible effect) and rule 16 (a rule chosen after seeing its result on the same rows). It also matters for "expected information gain".
- **B's proposed C-0043 (the lemma as a claim) and C-0044 (φ_f per family) are not listed in the Dropped table.** C-0043 is reused for a different question, and the lemma moves into its predictions. This is a reasonable change, but it should be recorded as one. Minor.
- Everything else from A and B is either kept or given a reason in §4:
  - A's features, its fitted probe, its Bayes-optimality claim and its STATE.yaml remark.
  - B's gate grid, its tail-confidence panels, P2's estimator and P3.

## 2. Distortion, strengthening or misattribution

- **The chosen design is credited to R1 more strongly than R1 supports.**
  - R1 proposed a fixed PROV2-style contrast mainly as the cheap way to compute s_D. It also said in general that "a simpler, frozen rule would answer the first-order question".
  - The synthesis calls the primary design "R1's simplification of the candidates' proposals". Neither candidate proposed this rule as their primary design; it is one cell of B's P1 grid. The synthesis should say so plainly.
- **One cited source is not among the inputs:** `[OBS:check_feedback.md]` ("the feedback"). It is not among the phase inputs and I could not find it under `host/rloop`. Remove it, or name its location.
- **Evidence tags are otherwise kept correctly.** The lemma is kept as a conditional result (INFER), and B's static break-even rates are kept as assumption-dependent. I found no SPEC promoted to FACT.
- **The math checks out.** G = π{100[a·r₀₁ − b(1−r₁₀)] − c_C}, and G ≥ 2 ⇔ r_eff ≥ (2/π + c_C + 100b)/(100(a+b)). Under the lemma, E[W] = 0 holds for the static arm.

## 3. Conflicts resolved by argument

- Every conflict in the table has an action attached. The "primary implementation" row comes close to resolving by argument, but the directive explicitly calls for minimal, executable designs, so it is acceptable. No issue.

## 4. Fatal flaws flagged by reviews

All of them are handled:
- **R1's flaw in A's framing:** the "W<2, G≥2" reading is dropped and reinterpreted.
- **R2's flaw (A not executable):** the frozen rule now specifies the extractor, split, audit and accounting.
- **R2's four flaws in B:**
  - the oracle-variance MDE is dropped;
  - the other-seed null is withheld and turned into a fixture;
  - the defect-fraction estimator is dropped;
  - the automatic promotions are dropped.
- **R1's points:** the 43 empty-boxed MathConstruct rows are added to the audit, and the planted audit items go up to 30.

## 5. Machine-readable blocks and prereg validity

- **`claims-jsonl`:** C-0043 is the correct next free id (the last ledger id is C-0042). The JSON is valid by inspection. Its status is `open`, with no supported/refuted change.
- **Prereg: known-answer fixture 1 is inconsistent with the registered estimator.**
  - The estimator averages over ordered distinct seed pairs.
  - The fixture fixes Y₁=0, P₁=0, Y₂=B, P₂=B, and states the truths W=5 and G=5−2=3. Those truths hold for the (1,2) order only.
  - In the reversed order, a B=1 cluster gives g=0, so W and G contribute 0. A B=0 cluster buys the other attempt, whose token count T₁ is never specified.
  - Averaged over both orders, the true values are W=2.5 and G=(3 − 0.95·0.5·T₁/1000)/2.
  - As written, the control either fails by construction, which stops the pipeline under "any failed control", or cannot be run. Under the 12-02 directive, a prereg that cannot be executed as written is a fatal flaw.
- **The results root is not pinned.** From this host, `tir_native.R` resolves to `/home1/.../results/x44`, which does not contain the `tirsub3_S0_*` or `tirsubf_OWN_*` inputs. `provx.py` imports from `/NAS/SJ/POSTECH/nlp/poc`, which is not reachable here. The manifest rule would then declare every family infeasible. Pin the absolute root.
- **The CPU cap is a feasibility risk (non-blocking).** The fixture requires 200 repetitions × 20,000 resamples × 30,000 clusters (about 1.2×10¹¹ cluster draws). This sits inside a hard 1 CPU-hour cap that forbids reducing replicates. Shrink the fixture (for example to 1,000 clusters per family, recomputing the coverage criterion), or benchmark it before locking.
- **Otherwise the prereg is complete:**
  - The template sections are all present.
  - Comparators are fixed in advance.
  - The 0.05/12 multiplicity convention matches E-0035.
  - The Euler provenance definition matches `provx.py` l.17–19.
  - Infeasible, imprecise and excluded outcomes are kept apart.

```verdict
approved: false
issues:
  - "Prereg known-answer fixture 1 truths (W=5, G=3) hold only for the (1,2) attempt order, but the registered estimator averages over ordered distinct seed pairs. Under that averaging the truths are W=2.5 and G=(3-0.95*0.5*T1/1000)/2, and T1 is unspecified. Either feed the fixture as pre-ordered pairs and state that it bypasses the ordering average, or recompute the truths under ordered averaging with T1 fixed. As written, the control fails by construction and the prereg cannot be executed."
  - "B's prior PROV2 datum (+1.2 U on Euler) was dropped without a reason, and the synthesis does not say that its fixed provenance rule is PROV2. PROV2-ONE was already measured on Euler at +1.93, +1.85, +0.88 and +0.98 U (PREREG_DIFF l.1511-1512, l.1612). State this as OBS, say whether those rows overlap E-0035 Euler seeds 1-6 (rule 16: rule chosen after seeing its outcome), give the plausible effect used for the rule-11 gate, and say what the replay adds (the r_eff vs r*_g decomposition, OR and MathConstruct cells)."
  - "Attribute the primary design accurately: R1 proposed a fixed PROV2 contrast mainly as the way to compute s_D; the primary rule is one cell of B's P1 grid, not a design either candidate put first."
  - "Remove or locate the [OBS:check_feedback.md] citation; that file is not among the phase inputs."
  - "Pin the absolute results root and record its input hashes in the manifest. From this host, tir_native.R resolves to /home1/.../results/x44, which lacks the tirsub3_S0_* and tirsubf_OWN_* inputs, so the manifest rule would mark every family infeasible."
  - "Add a Dropped-table row recording that B's proposed C-0043 (lemma as a claim) and C-0044 (phi_f) are not added, and that the C-0043 id is reused for the scoped question."
  - "Non-blocking: check that the fixture bootstrap (200 x 20,000 x 30,000 cluster draws) fits the hard 1 CPU-hour cap, or reduce the fixture's cluster count and recompute its pass criterion before locking."
```
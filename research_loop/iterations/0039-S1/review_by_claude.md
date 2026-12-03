# Phase B blind review: S1 (diagnose), main thread, iteration 39

## Summary

Both candidates target C-0085 (the open question of whether a hinted second Euler attempt differs from a fresh one through termination, through preserving the first answer, or only through evaluation artefacts), C-0088 (the hypothesis that the historical hinted-versus-fresh contrast comes entirely from different execution conditions) and C-0048 (the hypothesis that grading or cost-accounting errors inflate apparent headroom).

- **Candidate A** ranks first a zero-GPU replay that measures how much of the stored scores come from correct answers that were never formally submitted. It then declines to launch any fresh panel because it cannot justify the statistical power.
- **Candidate B** proposes MATCH-3, a three-arm fresh panel (fresh, PHP-hinted, placebo-hinted). It computes the panel's minimum detectable effect (MDE) from stored seeds before using any GPU, and it pairs MATCH-3 with a zero-GPU audit of the Euler gold labels.

I checked every source-level and stored-number claim I could against the bundle and the code. All of them hold, and all of B's citations are verified entries in `knowledge/literature/refs.jsonl`. I find one fatal flaw in A: its top proposal cannot discriminate between the hypotheses it targets. B has no fatal flaw but has several substantive weaknesses that need fixing, mainly about power. I prefer B, with moderate-to-high confidence.

---

## What I verified

| Claim | Who makes it | Check | Result |
|---|---|---|---|
| PHP scores a hinted round only if `finish == "submitted"` | A, B | `poc/php_eul.py:39`: `a = ans(f["final"]) if f["finish"] == "submitted" else ""` | Confirmed |
| PHP reads the base (first) answer from final text whatever the finish reason | A, B | `php_eul.py:22,35`: `hist = [ans(b.get("final"))]` | Confirmed |
| The ordinary runner grades `final` without requiring submission | A | `poc/tir_submit.py:185` calls `grade(p, z["final"])` with no finish check. Lines 143–146 even fill `final` from the final channel or from the last non-final `subs` entry when nothing was submitted. | Confirmed (A's description understates how loose the reader is) |
| The E-0049 diagnostic reads `final` regardless of finish | A, B | `euler_identification_diagnostic.py:102` | Confirmed |
| 1,020 attempts: 783 submitted / 233 stop / 4 length; token percentiles 1,152 / 9,436 / 21,378 / 38,000; no stored logprobs | B | `experiment/results/inventory.json` | Confirmed |
| ONE 51.47% at 10.50k tokens; ASC-2 54.80% at 27.20k; PHP 59.41% at 23.54k vs ONE on seed 5 51.76% at 9.99k | B | `experiment/results/report.json` | Confirmed (B rounds 51.76 to 51.8) |
| `gpu_h_used = 0.0` | B | `STATE.yaml:11` | Confirmed |
| arXiv:2304.09797, arXiv:2511.16842, arXiv:2508.15260 | B | `refs.jsonl`: all `verified: true` with matching titles | No fabrication. B correctly says it did not re-check DeepConf this session. |
| G-0006 is not revived | A, B | The revive condition is "a two-component adoption + recomputation model predicts held-out outcomes within 8 points". Neither candidate fits such a model. | Both are correct |

An extra observation from reading the code: `tir_submit.py:180–184` retries a whole attempt once after an exception and does not charge the failed try's tokens. That is a concrete instance of the cost half of C-0048. B's token reconciliation would catch it; A's replay explicitly cannot.

---

## Candidate A

### 1. Fatal flaws

**The top proposal does not discriminate between the hypotheses it claims to target.**

- The S1 instructions say that an experiment is worthless if every competing hypothesis predicts the same outcome.
- A's replay measures B_reader = E[(1−Z)L]: the share of attempts that are recorded as correct but have no explicit submission.
- That quantity is a property of the stored attempts and the reader. It takes the same value whether C-0088 (execution confounding) is true or false. It also does not depend on whether a hint acts through termination, preservation or rescue.
- A's own prediction table compares only "reader active" with "reader inactive". Those are not the competing hypotheses in C-0085 or C-0088.
- A also derives that this asymmetry can only **disadvantage** the hinted branch. So it cannot explain the positive historical PHP advantage, which is the open question.
- For C-0048 the replay could matter in one way A never states: hindsight max-over-attempts might preferentially pick loosely credited, unsubmitted attempts. A does not derive or predict this.

As ranked, A's first proposal is a measurement of a known code property, not a discriminating diagnostic.

### 2. Evidence problems

- No fabricated citations; A cites no papers.
- A writes that "Neither quantity [q, ρ] has a verified matched-panel estimate in the supplied record." That is literally true, but it misses that both quantities are identified at zero GPU under the sharp null:
  - ρ = 0 by exchangeability;
  - q = 2·E[p(1−p)], estimable from the six stored seeds.

  A's worst-case MDE of 44 points (s_D ≤ 1, n = 40) is arithmetically right (2.80/√40 ≈ 0.44) but is not a useful planning number when an informative bound is free.

### 3. Fixable weaknesses

- **"Do not launch" conflicts with the standing directives.** The 12-02 operator directive says "a fifth unexecutable S1 is a failure". The 12-03 directives say to prefer fresh, fully logged generation over stored-row diagnostics (stored rows lack full outputs, retry costs and logprobs; E-0049/50/51) and to queue up to six pilots. A's net output is one 0-GPU replay plus a deferral. The cheap fix is to compute the null MDE from stored seeds, as B does, and launch.
- **The replay is a subset of B's step 0.** B's GOLD-MODAL already includes "Reader disagreement count: attempts where the submitted-only and any-final readers give different grades". A's replay has no reason to stand alone.
- **The proposed precision fix is vague.** A's remedy, "calculate operating characteristics under declared variance scenarios", gives no concrete scenarios and no launch gate.

### 4. Unique value (should survive into the synthesis)

- **The exact signed identity** Δ_common − Δ_mixed = B_reader,F ≥ 0. It shows the reader asymmetry can only understate the hinted branch in a raw continuation contrast. A also warns, correctly, that this does not carry over to complete PHP with its stopping and fallback.
- **The utility cancellation** U_L − U_S = 100(L − S) at fixed trajectory cost. It identifies a readout-only utility difference while admitting that missing retry costs are not recovered.
- **A second known-answer fixture** showing that changing the reader can change PHP's stopping. This prevents a rescored trajectory from being read as a replayed policy.
- **The decomposition** Δa = (1−p)(r_H − r_F) + p(b_F − b_H), with the warning that rescue and preservation can cancel, so a null mean does not establish C-0088.

### 5. Clarity

- **The opening summary is opaque to an outsider.** "a concrete reader mismatch", "unsubmitted final text" and "the proposed fresh matched panel" all appear before they are defined.
- **Many sentences end in a single bare [INFER].** The tag stands where the reasoning should be.
- **Several terms are used without definition:** "restricted explanation", "readout-only", "identification uncertainty".
- **"Proposed execution cap: one CPU-hour" is tagged [SPEC]** but presented as a plan.

---

## Candidate B

### 1. Fatal flaws

None. The design is executable. Its null MDE is derived from stored data before launch, there is a launch gate, the seed-drop rule is fixed in advance and does not look at outcomes, and it has known-answer controls.

### 2. Evidence problems

- **An inconsistency in the E-0053 MDE figure.** B says E-0053 has an MDE of "about 16 points at q = 0.20 and m = 2". With B's own null argument (ρ = 0), the MDE is 2.80·√(0.20/80) = 14.0 points. The value of 16 requires ρ ≈ 0.3, the earlier synthesis's illustrative value that B argues is wrong under the null. The conclusion (E-0053 cannot discriminate) still holds.
- **The TERM bound is asserted, not derived.** B calls Δa_{P−F} = κ_m·Δσ with 0 ≤ κ_m ≤ κ_F ≈ 0.67 a "derived quantitative falsifier". The upper bound κ_m ≤ κ_F is an assumption: that marginal submitters, who submit only because of the hint sentence, are no more accurate than typical submitters. The opposite is plausible if the hint mainly converts "found the answer but stopped without calling submit" cases. Those exist, because `tir_submit` nudges up to three times and then reads final text. The falsifier is only as good as this assumption, and it should be tagged [SPEC] with a stated justification.
- **The 5-point useful effect leans on unsupported arguments.** B justifies it with "a 5-point hint-versus-fresh difference is enough to reorder the Euler second-attempt policies against ASC-2" and a [SPEC] Δσ ≈ 0.10–0.13. Neither is derived. B also sets the E-0053 MDE against "a historical contrast of 7.6 points". The previous synthesis dropped exactly that move: the 7.6 points is full PHP versus ONE, a different estimand from a raw H − F contrast. Here it is only rhetorical, but it should be removed.

### 3. Fixable weaknesses (important)

1. **The null MDE is a lower bound, not the MDE under the hypotheses that matter.**
   - The formula MDE = 2.80·√(q/(mn)) holds under the sharp null that H, P and F are exchangeable given the problem.
   - The weak null of C-0088 (zero mean, with rescue and preservation possibly cancelling), which the previous synthesis explicitly flagged, adds between-problem variance of E[D | problem] and correlation across first attempts through A1's state. That inflates s_D.
   - Fix: state that the step-0 MDE is optimistic, and set the launch gate on an inflated value, for example with a design-effect factor stated in advance, or on the live clustered-bootstrap s_D after the first 60 attempts.
2. **There is no power for the per-stratum contrasts.**
   - The PRES and RESCUE outcomes depend on stratum contrasts (Δ_{H−P} in stratum C versus W).
   - Stored rows give a submitted share of 783/1,020 ≈ 0.77 and accuracy of ≈ 0.51, so π_W ≈ 0.25–0.27.
   - Within W the MDE is about 4.8/√0.27 ≈ 9 points at q = 0.20 and m = 4, and larger if q is higher on mid-p problems.
   - So the outcome row "PRES or RESCUE pattern" will probably come out **imprecise**. B should report stratum MDEs in step 0 and say so in its outcome table.
3. **The placebo arm is not a neutral "hint presence" control.**
   - The charter records that "a wrong hint helps through 'any number', not closeness (E-0013, E-0014)".
   - A random-number hint is the "extreme hint" condition of E-0014. So Δ_{P−F} mixes hint-sentence presence with wrong-number content.
   - Δ_{H−P} then isolates "first answer versus arbitrary number", not "content versus no content".
   - B notes that C-0014 was imprecise, not falsified, but does not adjust how TERM is interpreted. A content-free control such as "(Hint: consider checking your answer.)" or "unknown" would separate the two. Note that "unknown" is already PHP's no-answer hint.
4. **The hint construction diverges from historical PHP.**
   - Historical PHP built its round-1 hint from the base attempt's final text, read loosely (`php_eul.py:35`).
   - B's primary reader is submitted-only, and B says H uses "{A1 answer}, or unknown if A1 has no parsable answer" without saying which reader produces it.
   - If the submitted-only reader is used, then on unsubmitted seed-5 attempts H is **not** "an exact re-run of historical PHP round 1", and the drift identity term H_hist − H_fresh mixes drift with a prompt change.
   - The sampling seed also differs from seed 73's per-round scheme. B should freeze the hint reader to match `php_eul.py` and drop the word "exact".
5. **The tier and claim promotion are inconsistent with the 12-03 directive.**
   - "Pilots never promote claims." B's outcome table creates C-0096 and "refutes" C-0088.
   - B should either label MATCH-3 confirm-tier, with full prereg and the blinded audit it already includes, or rewrite the table as descriptive pilot outcomes. Currently the tier is unstated.
6. **Cost.** About 2,070 attempts × 10.5k tokens ≈ 22M generated tokens, plus multi-turn tool latency at 60-second timeouts. "6–12 GPU-hours" is honestly tagged [SPEC], and the frozen seed-drop order with an infeasibility exit handles the risk. Because the plan exceeds 8 GPU-hours, the charter requires a hypothesis and falsifier first; B has both.
7. **No complete baselines.** B no longer includes full PHP, ASC-2, PROV2 or CONF-TAIL trajectories, which the previous synthesis's E-0053 contract required. MATCH-3 cannot therefore re-measure the Euler PHP baseline, although its outcome row "every contrast within ±MDE" says the baseline "is re-measured". Either add a second hinted round for a full PHP trajectory, or drop that sentence.

### 4. Unique value (should survive)

- **The null-exchangeability argument.** ρ = 0 and q = 2·E[p(1−p)], estimated without bias by 2·k_i(6−k_i)/30 from the stored seeds. This makes the prospective MDE a zero-GPU computation and resolves the precision objection that blocked the last two S1 rounds.
- **The placebo arm**, once repaired as in weakness 3, which separates hint presence from hint content.
- **The termination/conditional-accuracy identity** a_T − a_F = (σ_T − σ_F)·κ_F + σ_T·(κ_T − κ_F), computed under a common submitted-only reader for every arm.
- **The drift accounting identity**, which tests C-0088's execution claim directly: H_hist − F_stored = drift_H + (H_fresh − F_fresh) + drift_F.
- **Reuse of stored first attempts**, which saves a quarter of the generation and keeps seed 5, the historical PHP base.
- **Full untruncated logging with top-5 logprobs.** This also serves threads T03 (C-0053, the latent confident-shortcut mode) and T04 (C-0050, provenance censoring).
- **A gold-hint positive control**, explicitly excluded from estimates and from no-check results.
- **GOLD-MODAL's modal-wrong-answer audit**, with a planted-swap known-answer test and a rule-of-three upper bound when nothing is found.

### 5. Clarity

B is generally clear. Remaining issues:

- κ_m is introduced in the prediction table without a definition. It means accuracy among marginal submitters, the attempts that submit only because of the hint.
- "set `euler` and `eulert`" is never explained (they appear to be two statement versions).
- "S0" is not defined as the stored single-attempt submission harness.
- The stratum labels C, W and N are defined after their first use in the "Design" text.

---

## Head-to-head

B is more useful for the next step. Its MATCH-3 is the only proposal in which the competing explanations (execution confounding, termination, preservation, rescue) predict different sign patterns, and it turns the precision objection into a zero-GPU gate. A's top proposal measures a code property that every hypothesis predicts equally, and A then defers generation, which repeats the stall the operator called a failure. The synthesis should adopt MATCH-3 with these changes:

- a weak-null inflation of the MDE and per-stratum MDEs;
- a content-free control arm beside the placebo;
- a hint reader matched to historical PHP;
- an explicit tier.

It should fold A's signed reader identity and its reader-changes-stopping fixture into B's step 0.

```verdict
preferred: B
fatal:
  A: ["Top-ranked reader replay measures a quantity (unsubmitted-but-credited share) that every competing hypothesis for C-0085/C-0088 predicts identically, and by A's own identity can only disadvantage the hinted branch, so it cannot discriminate the targeted hypotheses"]
  B: []
fabrication_suspected:
  A: []
  B: []
```
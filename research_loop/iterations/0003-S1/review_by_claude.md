# Phase B — Blind review, iteration 3, S1

**What I checked this session.** I read every cited line of the computation record that the candidates depend on: `PREREG_DIFF.md` l.1702–1709, 1775–1787, 1864–1874, 1964–1989 and 2003. I also read `host/PROOF.md` l.510–530 and l.590–610. I ran no measurements. Every number below either comes from those lines or is arithmetic on them, tagged [INFER].

---

## Candidate A

### Fatal flaws
None found.

### Evidence problems
- **No fabrication.** A cites no papers. Its OBS tags point to bundle files that say what A claims. For example, C-0024's note really does say an A/A rerun "would identify it on D" [OBS:knowledge/claims.jsonl].
- **"Overlap" is the wrong word for C-0034/C-0035.** A says the decision rules for these two claims overlap. The case it describes (a point estimate ≥ 2 U whose CI meets neither rule) is a gap between the rules, not an overlap. The locked prereg already labels that case "imprecise" [OBS:experiment/prereg.md l.14]. The point is mislabelled and adds nothing new.

### Fixable weaknesses
1. **A misses that the main contrast H is close to settled already on P₂.**
   - The P₂ hindsight oracle buys attempt 2 exactly when attempt 1 is wrong and attempt 2 is right.
   - On Euler, the paired ORACLE2 − ONE accuracy room is 7.4, 7.1 and 7.9 points on seed pairs 8/9, 14/15 and 16/17 [OBS:PREREG_DIFF l.1755–1760, 1778/1784, 1873].
   - PROV2 − ONE is only +1.25 U [OBS:l.1965].
   - Under every plausible cost, H for (Euler, P₂) is about 5–6 U [INFER].
   - So most of A's top proposal re-checks a discrimination (C-0033 vs C-0034) that the record has largely decided. That lowers its information gain a lot.
2. **A's static-pool contrast W is mostly known already.**
   - Within-pair selection value is already measured: tail confidence is right in 0.79 and 0.70 of Euler one-right pairs; the MathConstruct judge in 0.78–0.80 [OBS:l.1868, 1874, 1969].
   - On the prefix class, A's table reads "stopping alone" as not candidate-level information. That is wrong. A P₂ gate that reads attempt 1's own signal uses within-problem information about Y₁ beyond difficulty θ. So W = 0 together with G_P > 0 does not separate difficulty from attempt-level information. This is exactly Codex's fatal issue 3, which A says it addresses.
3. **No numbers for power (rule 11).**
   - A gives no pre-run s_D, SE or MDE for any contrast, and no planning range. It defers all of them to Claude, although rough ranges follow from recorded totals by arithmetic.
   - A notes that simultaneous intervals "require their own power assessment" but does not estimate the width penalty. Taking the minimum over several comparator bounds will widen the cells that are already near δ_U.
4. **The proof ladder's CPU estimate looks low.** 8 CPU-h for the full ladder is optimistic. With 30-minute checks, about 120 attempts at 10⁴ and several rungs per coordinate, it plausibly needs an order of magnitude more [INFER]. A calls it a planning ceiling, so this is minor.
5. **The C-0024 proposal never identifies anything.** It ends at Manski bounds and defers any intervention. It identifies nothing on D, the problems where the two readers diverge.

### Unique value (should survive)
- **Comparator selection handled by simultaneous bounds.** H_* = min_b H_b, G_* ≤ H_*, and [min_b L_b, min_b U_b] bounds the minimum contrast. This is a correct, selection-aware fix for prev-decision issue 2 [INFER: checked: for each b, G_b ≤ H_b pathwise, so min G ≤ min H].
- **A third row for the proof ladder: "valid but beyond the entire ladder."** Non-recovery does not prove invalidity. B's rule-of-three wording gets this wrong (see B).
- **For C-0024, divergence should be defined by actions, not strings.** A different extracted string need not change the hint, stopping or the chosen answer. A's toy deterministic known-answer check (one disagreement that changes the action, one that does not) is also worth keeping.
- **A defect rate under 25% does not make the remaining grader errors harmless against a 2 U effect.** Unresolved labels need sensitivity bounds.
- Memory as a separate resource coordinate, and excluding generation-truncated artifacts from the execution test.

---

## Candidate B

### Fatal flaws
1. **The "exact derived null" of the derangement contrast is false when the donor attempt can come from inside the decision tuple.**
   - B's construction sets s̃_ij = s_{i,σ(j)}, with σ a derangement of all the problem's attempts. It then claims E[G_der − random pick] = 0 in S₂ and E[G_within] = 0 under C-0038.
   - Exchangeability makes s̃_ij ⊥ Y_ij | θ_i. It does not make s̃_ij independent of the correctness of the *other* candidate in the same tuple. In a one-right pair, the two candidates' correctness is perfectly anti-correlated.
   - **When m = 2 (MathConstraint, seeds 1–2), the derangement is forced to be a swap.**
     - The deranged S₂ selector picks attempt 1 exactly when the wrong attempt's signal beats the right one's. So P(right pick) = 1 − w, where w is the within-pair rate.
     - Then E[u(π̂_der) − u(random)] = −P(one-right)·(w − 0.5)·100, which is not 0.
     - G_within comes out at about twice the true within-problem value [INFER].
   - **When m > 2**, σ(1) lands on attempt 2 with probability 1/(m − 1).
     - That is 1/2 for OR (m = 3) and 1/3 for the Euler tail-confidence seeds (m = 4).
     - In P₂, this also feeds attempt 2's own signal into the gate that decides whether to buy attempt 2. That is future information, which B's own class rule (B1) forbids.
   - **Consequences:**
     - Known-answer check (a) fails on real data for a design reason. It would then be misread as "leakage", and the run declared infeasible.
     - Where it passes by chance, G_within is biased upward on exactly the contrast meant to decide C-0038 vs C-0039.
   - **Fix (one line):** draw each donor signal only from same-problem attempts outside the evaluated K-tuple (m ≥ K + 1). Cells that cannot meet this are infeasible. This makes MathConstraint P₂/S₂ infeasible at m = 2.
   - Fatal as specified; easy to repair.

### Evidence problems
1. **The MathConstruct P₂ headroom uses the wrong population.**
   - "pass@1/pass@2 = 72.4/82.6, so B ≈ +7.5 U" comes from the 11-26 headroom table [OBS:l.1707], written before OWN-E/OWN-EF became the recipe [OBS:l.1719, 1977].
   - OWN-EF-GJ's +2.33 U is measured on OWN-EF seeds 7–12.
   - On OWN-EF pairs, P(one-right) ≈ 96/828 = 11.6% [OBS:l.1969]. So the paired room is about 5.8 points, and P₂ oracle − OWN-EF-GJ ≈ 3.3 U. With a clustered SE plausibly around 1.5–2, that interval can contain 2.0 U [INFER].
   - B's "same conclusion as Euler" is therefore unsupported. MathConstruct P₂ is plausibly *imprecise*.
2. **The Euler P₂ headroom mixes two populations.**
   - The +10.15 pass@2 − pass@1 figure comes from the 10-sample medium pool [OBS:l.1705–1706].
   - The +1.25 PROV2 figure comes from the DISPUTE-E seed pairs, where the paired room is 7.1–7.9 [OBS:l.1755–1784, 1873].
   - On a consistent population, H ≈ 5.7 U and B's own worst-case variance bound gives a lower limit of about 2.1, not 3.8 [INFER].
   - The conclusion (C-0033 likely falsified on Euler P₂) probably survives. "All but certainly" overstates it.
3. **Wrong line number.** PROV-CONF is cited at l.2003; it is at l.1984. The value (−0.15 [−1.18, +0.88]) is correct. Minor.
4. **C-0038 is a stretch from arXiv:2611.06372.** B calls C-0038 "the testable form of" that paper's thesis.
   - The ledger summarises the paper as "gains come from information (verifier plus prior), not the allocation policy" [OBS:knowledge/literature/matrix.csv].
   - C-0038 claims that free signals are conditionally independent of correctness given the problem. That is a different statement.
   - The ID is verified in refs.jsonl, so this is not fabrication. B flags it "abstract only; not re-fetched".
5. **π̂_der is not "prior-only".** The noisy-OR and plurality selectors still aggregate by answer identity, so answer agreement (within-problem information) stays in π̂_der for K = 3. G_between is not pure difficulty value. This matters only for S₃/P₃; with K = 2, agreement makes the choice moot.
6. **Verified correct:**
   - 45.1/55.9 and 25.0/33.6 [l.1705–1706];
   - 40.24 − 37.89 and 44.23 − 41.87 [l.1784/1782, 1873];
   - 51 pairs = 24 + 27 [l.1868, 1874];
   - 19 grades changed [l.1872];
   - brute force 9/15 at 10⁴ in 5–7 s; Goedel 0/45 at ≥ 10⁴, 236 recursion-depth errors, 320 cut at 16k, 6 accepted at 10³ [PROOF.md l.~601–606];
   - amc12_2001_p5 via `maxRecDepth 100000 in rfl` [PROOF.md l.~520].

### Fixable weaknesses
- **Proposal 2:** "95% upper bound on the valid fraction is 3/m" is mislabelled. A max-rung non-recovery bounds the fraction *recoverable within the ladder*, not the fraction valid. That is A's third row. Error unmasking only partly closes this gap.
- **Proposal 2:** the h(N) = aN^p calibration uses the brute.py `decide` body. Goedel's failing artifacts use other routes (norm_num, simp, interval_cases), so the fitted (a, p) may not carry over. The calibration should be per route, or the r^(1/p) prediction restricted to matching routes.
- **The lock rule is overstated.** PROCESS.md makes modifying a prereg *during execution* blocking (l.41, 73). E-0027 never ran, and the previous decision explicitly said "repair and re-lock" [OBS:prev/decision.yaml]. Superseding E-0027 with E-0028 is fine, but it is a choice, not a requirement.
- **H is dropped to a replay check.** That leaves C-0033 formally unresolved in the ledger, even though B's own preliminary says it is falsifiable now. Computing H costs nothing, so B should report it with its CI, per cell.
- **Proposal 3:** s_Δ ≈ 50 and the 0.35 U trigger for stage 1 are [SPEC]. They are acceptable for planning, but stage 1 must recompute its MDE after the determinism probe.

### Unique value (should survive)
- **The preliminary itself.** On P₂, a perfect-correctness hindsight oracle has large headroom by construction, so H measures the value of a perfect verifier, not what the free signals know. This should reorient the experiment, with the corrected numbers from evidence problems 1–2.
- **The within- vs between-problem decomposition by signal derangement**, once repaired to out-of-tuple donors. It is the only design in either candidate that targets the stopping-vs-selection identification gap (Codex fatal 3) in the **P₂** class.
- **A synthetic study with registered tolerances:** bias ≤ 0.3 U, 95% coverage in [0.90, 0.985], false-positive rate ≤ 7% in a prior-only world. This is a proper replacement for the planted-signal check (prev-decision issue 8).
- **A rule-14 audit targeted at one-right pairs**, which is where the within-problem value lives.
- **Error unmasking in the Lean ladder** (the next error once the binding limit is lifted). It gives *positive* evidence of masked invalidity, which neither the locked plan nor A has. The c+1 negative control and the replay of the 6 accepted proofs belong with it.
- **For C-0024, a stage 1 that actually identifies the effect:** both readers are re-run from the first divergent round with matched seeds, plus a determinism probe. It also measures the failed-attempt cost that C-0031 leaves out, on D only.

---

## Head-to-head
B is more useful for the next step:
- Its preliminary shows, from recorded totals, that E-0027's primary contrast H on P₂ is largely predetermined on Euler. A's repair spends the slot re-checking that.
- B also brings the only design aimed at the real open question (within-problem information in P₂), an informative addition to the Lean ladder, and an identifying stage for C-0024.
- B's central null is wrong as written, but the fix is one line (donors from outside the tuple), and its headroom numbers need re-basing on the right populations.
- A is cautious and correct, and its simultaneous comparator bound and "valid beyond ladder" row should be merged in. But it gives no power numbers and mostly repairs a low-information contrast.

```verdict
preferred: B
fatal:
  A: []
  B: ["Derangement draws donor signals from inside the evaluated K-tuple: the claimed exact null E[G_der - random]=0 and E[G_within]=0 under C-0038 is false (m=2 forces a swap, giving anti-selection and about 2x inflated G_within; in P2 it leaks attempt-2 signal into the buy gate); fix by drawing donors only from out-of-tuple same-problem attempts (m >= K+1)"]
fabrication_suspected:
  A: []
  B: []
```
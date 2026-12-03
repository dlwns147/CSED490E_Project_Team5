# Phase B — Blind review, iteration 6 (S3)

**What I checked.** I compared both candidates against the project records:
- the E-0035 results and audit, and `poc/headroom.py`, which defines the oracle;
- the E-0012, E-0017 and E-0018 results;
- `docs/prereg/PREREG_DIFF.md`, lines 1860–1935, 1977–2106 and 2130–2141;
- `poc/tir_submit.py`, lines 135–190.

I also checked the one paper whose content Candidate B cites, arXiv:2611.06372. I read its abstract page and part of its HTML full text.

---

## Candidate A

### 1. Fatal flaws
None found.

### 2. Evidence problems
- **No errors in what A cites.** These claims check out:
  - the 300-character limit on stored tool output [OBS:poc/tir_submit.py:190];
  - the empty-boxed-text rows in E-0035, whose bias direction the audit leaves unresolved [OBS:host/rloop/experiments/E-0035/audit.json, "direction of utility bias is unestablished"];
  - the E-0019 agreement reading [OBS:C-0019].
- **A wrongly says latent support is unidentifiable (H4).** A writes, "without complete logs, latent support remains unidentified."
  - The producer stores the executed `codes` for each call, cut to 3,000 characters each, next to the 300-character `outs` [OBS:poc/tir_submit.py:147,190].
  - Re-running the stored code on CPU is therefore a cheaper partial check of the censoring model than "complete paired logs", which do not exist.
  - The check is only partial: code longer than 3,000 characters is truncated, and calls depend on session state.

### 3. Fixable weaknesses
- **A misses that the hindsight-stopping part of the headroom can be computed now.**
  - A's H2 bound, A_early ≤ E[V₊] = H₂, is correct.
  - But A then says that testing the ceiling "requires a justified information model".
  - Take the most generous case, where the information before the second purchase includes Y₁ (a perfect verifier of attempt 1). The causal ceiling is then E[(1−Y₁)(100Y₂−c₂)]. It can be computed exactly from stored rows, because `headroom.py:8,49–52` defines O_K as a hindsight maximum over prefix lengths.
  - Candidate B computes it.
  - A never uses the published E-0035 numbers, so none of its six hypotheses carries a family-level magnitude. This is weak against rule 12, which asks for a derived, quantitative prediction.
- **H3 (shared lineage) cannot be tested with the stored panels, and its link to the target is weak.**
  - The E-0035 panels are independent S0 seeds, so they contain no "same-lineage versus independent-lineage" contrast. Testing H3 needs new generation, and A does not say so.
  - At K=2 against ONE, shared wrong answers lower the rescue mass. The oracle already accounts for that, so H3 mainly bears on agreement selectors at K≥3 (ASC-2), not on the K=2 conversion gap.
- **The recommended measurement is underspecified.**
  - It says "one frozen contrast using an already recorded signal and an agreement-only comparator", but names neither the signal nor the strata.
  - At K=2, "beyond agreement" collapses to the selection rate on pairs whose answers differ, because agreeing pairs leave no choice to make.
  - If the signal is provenance, the static-W arm repeats parked C-0043 [OBS:prev/synthesis.md §5, "static W comparison"].
  - A states no MDE, not even a placeholder.
- **Several cells of the discrimination table are not predicted outcomes.** Examples are "Null persists", "Unrestricted" and "Gap persists within state". Only H1 and H2 give values that a measurement could contradict.

### 4. Unique value
- **H2's general timing inequality**, A_early = E[(E[V|𝓕₁])₊] ≤ E[V₊] = H₂, and A's remark that a poorly fitted gate gives a lower bound, not an upper bound. This is the right logic for reading any negative gate result later.
- **H4's model of censored support**, Cov(P,Y) = q·Cov(S,Y). It turns the 300-character limit into a testable prediction: the support–correctness covariance shrinks in proportion to the retention probability q.
- **H6, drift between execution states**, with its signature: selection value that appears across states but disappears within matched states. Candidate B has no counterpart. It connects to C-0038, which is still open.

---

## Candidate B

### 1. Fatal flaws
None found. The derived arithmetic checks out:
- H1: CPV₂ − ONE ≈ 5.0 / 2.7 / 6.2 U for Euler / OR / MathConstruct, and (q−a)·c̄ ≈ 2.2 U on Euler, from E-0035's printed pass@1, pass@2 and U(ONE).
- H3's break-even bands: p ∈ (0.09, 0.91) with c_A ≈ 4.2 U, and p ∈ (0.27, 0.73) with c_A ≈ 10 U.
- `headroom.py` confirms the premise that O_K never pays c₂ on a double failure.

### 2. Evidence problems
- **Selective statement of the phenomenon.** B states as fact, tagged [OBS:C-0032], that "every observable-signal policy in the record has converted about 2 U or less".
  - C-0032 itself records OWN-EF-GJ − ONE at **+2.33 [+1.06, +3.73] U**, pooled over three prospective pairs on MathConstruct OWN-EF seeds 7–12 [OBS:PREREG_DIFF.md L2106].
  - OWN-EF-GJ is a token gate (more than 7,536 tokens) followed by a code-running judge. That is the "difficulty gate plus informative selector" structure of B's own H3.
  - Those seeds overlap the E-0035 MathConstruct panel (seeds 1–12).
  - B lists GATE-J and JUDGE-MC2 but leaves this row out. The gap still holds (2.33 against 6.45 U), so this does not invalidate the target. But B's question "is it structural?" is posed against an incomplete record.
- **Misattributed quote.** B quotes "errors sit in the encoding of the statement" as evidence about **MathConstruct** [L2141]. That line is about **MathConstraint and OR word problems**: it is the joint reading of MCST-CERT and CERT-OR [OBS:PREREG_DIFF.md L2140–2141].
- **Citation location is off, but the citation is real.**
  - arXiv:2611.06372 exists, with the title as given.
  - The paper does state that the optimal static allocation is inverted-U, and that the best rule captures "at most 13% on hard workloads, even given true pass rates". Both statements are in the abstract and the introduction.
  - The "conclusion section" location could not be confirmed from the text I read verbatim.
  - The paper's result assumes **no verifier**, while B applies it to a setting with a selector at r ≈ 0.76. So it is an analogue, not a direct transfer.
  - B also omits that the project already derived the same inverted-U marginal value, "(1 − p)·p·100 vs 0.5·t̄, maximised near p ≈ 0.5" [OBS:E-0012 results, "Reading (theory)"]. That bears on novelty and duplication.
- **E-0012 is cited for "U-shaped Beta, b ≈ 0.1–0.3".** The text says this, but the same paragraph's H1 verdict ("refuted") was later withdrawn: C-0012 and the CHARTER now say ZIBB and BB cannot be told apart. The U-shape of plain BB still stands, so this is a matter of caveat, not an error.
- **Checked and correct:**
  - the within-pair rates (0.531 on 286 pairs, 0.471, 0.621 on 248) [L1876–1881];
  - lowest-group confidence 0.33 on Euler and MathConstruct, and the tail-confidence rates [L1905–1907];
  - GATE-J buying on 57% of first attempts at 2.07× ONE's tokens [L1896];
  - SUBMIT-F reducing unparseable finals from 56 to 18 [L1924];
  - Euler 24% vs 74% right, and OR 3.7% uncomputed [OBS:E-0017];
  - 8.3% vs 2.1% and +0.016 nats [OBS:E-0018];
  - 43 MathConstruct rows graded right with empty boxed text [OBS:E-0035];
  - no logprobs among the stored fields [OBS:poc/tir_submit.py:147].

### 3. Fixable weaknesses
- **H1 is an accounting identity, not a hypothesis that can be falsified.**
  - O₂ − CPV₂ = E[(1−Y₁)(1−Y₂)c₂] is computed exactly from stored rows.
  - Its stated falsifier, "CPV above about 4 U on all three families", is already failed by B's own OR estimate (≈ 2.7 U).
  - It should be restated as a correction to the estimand that every later policy contrast must be measured against. It should not be a competing hypothesis.
- **M2's V stratum is circular for the signals that define it.**
  - V (visible failure) is defined by finish reason, an empty or unparseable final, and missing provenance.
  - Within V, the signals finish and provenance therefore pick the correct member almost by construction, so the prediction "≥ 0.8 in V" cannot discriminate for them.
  - Only signals outside the V definition can test H4 inside V; here that means log tokens and calls.
  - The 0.8 threshold is not derived from the model either, contrary to rule 12.
- **H2 is partly falsified a priori for some signals.**
  - An empty or unsubmitted final is almost always wrong, so X ⊥ Y | p cannot hold for finish or empty-final. E-0017 shows a 50-point provenance gap on Euler.
  - B ranks H2 at medium plausibility for MathConstruct, yet lists "shorter is right" at 0.621 on 248 pairs as evidence against. Even allowing for clustering, that interval probably excludes 0.5. It was measured on OWN-E, a different panel (rule 16).
  - H2 should be limited to signals that are not fixed by the failure type.
- **The MDE uses an assumed variance.** s_D ≈ 0.4 per cluster and n_c ≈ 50 or 300 are assumptions, tagged [SPEC]. B does name the right preflight: count problems with mixed outcomes and the sizes of the V and S strata. That count must come before any claim of power.
- **H6's falsifier is unavailable.** It needs a panel of the same population with logprobs, which does not exist without M5 (GPU). On stored rows, H6 can only be tested through its "more calls = right" prediction.

### 4. Unique value
- **H1's numbers.** About 30% of Euler's K=2 headroom (≈ 2.2 of 7.14 U) cannot be reached by any causal policy, even with a perfect verifier of attempt 1. On OR, the causal ceiling of ≈ 2.7 U leaves almost no room above δ_U = 2.0: it needs a gate TPR of at least 0.74 with no false positives. This changes the target of every later conversion claim, and should go straight into the synthesis.
- **H4, visible versus silent failures.** Within-problem trace information is limited by the visible fraction v of first-attempt errors. The model is concrete, and it ties the record's main OR and MathConstraint finding (errors sit in the encoding) to an upper bound on trace-only conversion.
- **H3's break-even bands.** 100·p(1−p)(2r−1) > c_A gives explicit p-bands and a G_band bound, with a check against GATE-J's acquisition pattern. The underlying mechanism is published, and the project derived it in E-0012.
- **M1 and M2 together:** a 0-GPU pass on the E-0035 panels that splits H1, H2, H4, H5 and H6. It comes with a named preflight (counts of mixed-outcome problems and stratum sizes) and a statement that the V/S labels inherit the bias from the 300-character limit.
- **M4's check for "same-answer discordant pairs".** It is a cheap, exact test of whether grades are a function of the answer, aimed directly at the 43 MathConstruct rows with empty boxed text.

---

## Head-to-head

B is more useful for the next step:
- It uses E-0035's actual numbers to show that part of the headroom can never be reached by a causal policy (H1), which changes what every later policy must be measured against.
- It names one concrete 0-GPU measurement (M2 plus M1), with a preflight and rough power reasoning.
- Its hypotheses give magnitudes a measurement could contradict.

A's distinct contributions (the timing inequality, the censoring model, the drift between execution states) should survive. But A's recommended measurement is underspecified, may repeat parked C-0043, and A never uses the recorded numbers.

The synthesis should fix three things in B:
- restore OWN-EF-GJ's +2.33 [+1.06, +3.73] to the phenomenon statement;
- correct the L2141 attribution;
- remove the circular V-stratum test.

```verdict
preferred: B
fatal:
  A: []
  B: []
fabrication_suspected:
  A: []
  B: []
```
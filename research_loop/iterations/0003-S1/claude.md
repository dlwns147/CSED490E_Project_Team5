# Iteration 3 · S1 (Diagnose): Claude's independent proposals

**What I read:** CHARTER, directives, STATE, claims, graveyard, refs, `prev/` (decision and synthesis), the E-0027 prereg and lock, and Codex's `synthesis_check1.md`. In the record I read `PREREG_DIFF.md` lines 1434–1537, 1700–1790, 1870–1874 and 1964–2010; `PROOF.md` lines 506–606; and E-0002 and E-0026's `results.md` and `audit.json`. I ran no measurement. Every number below is either quoted from a cited record line or is arithmetic on quoted numbers, tagged [INFER].

**The E-0027 lock cannot be edited**, because changing a prereg after its lock is a blocking issue. So E-0027 should be closed as "superseded before execution (never run)". Proposal 1 is a new experiment, E-0028.

---

## Preliminary: one observation that changes E-0027's value

E-0027's main contrast H is the hindsight headroom B over the comparator. For the prefix class P₂ on Euler and MathConstruct, the stored totals already predict H.

**Euler (P₂ class)**
- Recorded pass rates, from 10 stored medium samples per problem: pass@1 / pass@2 = 45.1 / 55.9 on dev 120, and 25.0 / 33.6 on fresh 50 [OBS: PREREG_DIFF l.1702–1707].
- Pooled over 170, pass@2 − pass@1 ≈ (120·10.8 + 50·8.6)/170 = 10.15 points [INFER].
- The P₂ oracle buys attempt 2 only when attempt 1 is wrong and attempt 2 is right. So oracle − ONE ≈ 10.15 − 0.5·0.10·t̄₂ ≈ +9.6 U, with t̄₂ ≈ 8–12 ktok [INFER].
- The best P₂ comparator is PROV2, at about +1.25 U over ONE [OBS: l.1964ff]. So B ≈ +8 U.
- A crude upper bound on the spread is s_D ≲ 100·√(0.1·0.9) ≈ 30, which gives SE ≲ 2.3 and a lower 95% limit ≳ 3.8 U. That is above δ_U = 2.0 U [INFER].
- So C-0033 is all but certainly falsified for (Euler, P₂).

**MathConstruct (P₂ class)**
- pass@1 / pass@2 = 72.4 / 82.6 [OBS: l.1705].
- OWN-EF-GJ − ONE = +2.33 [OBS: C-0032], so B ≈ +7.5 U [INFER]. Same conclusion as Euler.

**Euler (static class S₂)**
- ORACLE2 − best S₂ comparator = 40.24 − 37.89 = 2.35 on seeds 14/15, and 44.23 − 41.87 = 2.36 on seeds 16/17 [INFER from OBS l.1777–1783, l.1873].
- This sits on δ_U, so the expected outcome is "imprecise" [INFER].

**What this means**
- A perfect-correctness oracle has large P₂ headroom by construction. H therefore measures how much a perfect verifier would be worth, not how much our signals know.
- The information E-0027 could still produce is in G, the held-out value of the cross-fitted policy, and in how G splits between two sources:
  - between-problem information (difficulty, the "whether" half that gates a second attempt);
  - within-problem information (attempt-specific, the "which" half that picks an answer).
- That split is also Codex's fatal issue 3 against C-0035: G does not identify within-problem information. Proposal 1 is built around it.

---

## Proposal 1 (rank 1): E-0028 — within- vs between-problem decomposition of free-signal decision value, by within-problem derangement

### 1. Targets
- C-0034 vs C-0035, which compete. C-0025 and C-0029 as parents.
- New candidate hypotheses (ids suggested):
  - **C-0038 "prior-only":** free signals are conditionally independent of correctness given the problem, so all decision value is between-problem.
  - **C-0039 "attempt-level":** some free signal carries correctness information about an attempt beyond its problem's difficulty, and this converts into P₂ utility.
- C-0038 is the testable form of the thesis of arXiv:2611.06372 as recorded in `matrix.csv` (gains come from priors, not policies) [ledger-verified ref, abstract only; not re-fetched by me this session].

### 2. What is measured

**Model.** Problem i has latent difficulty θᵢ. Attempts j = 1..m are exchangeable given θᵢ:
- Yᵢⱼ | θᵢ ~ Bern(θᵢ), independent across j;
- each attempt has a signal vector sᵢⱼ = (prov, log t, finish, tailconf where stored, agree).

C-0038 asserts sᵢⱼ ⊥ Yᵢⱼ | θᵢ. C-0039 asserts I(sᵢⱼ; Yᵢⱼ | θᵢ) > 0, and that it converts into utility.

**Construction.** Each attempt's signal is replaced by the signal of a different attempt at the same problem, chosen by a uniformly random derangement σ of that problem's attempts: s̃ᵢⱼ = sᵢ,σ(j), with σ(j) ≠ j. Then:
- given θᵢ, s̃ᵢⱼ ⊥ Yᵢⱼ, because the other attempt's (Y, s) is an independent draw given θᵢ;
- the joint law of (θᵢ, {s̃ᵢⱼ}) equals that of (θᵢ, {sᵢⱼ}).

So a policy trained and evaluated on s̃ keeps all difficulty information and has none of the within-problem information [INFER: exchangeability argument].

**Contrasts.** Each is computed per (family, class), with K fixed per cell (fixes Codex issue 1):

| Contrast | Per-problem quantity Dᵢ | Role |
|---|---|---|
| **G** | uᵢ(π̂) − uᵢ(b) | b is the comparator pre-named now (see below) |
| **G_within** | uᵢ(π̂) − uᵢ(π̂_der) | Same cross-fit pipeline, same K, cost rules and grid, run on deranged signals. No comparator is involved, so the comparator-selection issue (Codex 2) does not arise for the mechanism contrast. |
| **G_between** | uᵢ(π̂_der) − uᵢ(b) | The remainder |

**Pre-named comparators.** These are the registered recipes of the record, fixed before any row is read (fixes Codex issue 2):

| Family | P₂ comparator | S₂ comparator |
|---|---|---|
| Euler | PROV2 | CONF-TAIL, on seeds 14–17 only |
| MathConstruct | OWN-EF-GJ | JUDGE-EF, with judge tokens charged |
| MathConstraint | GJ-7536 | PL-2 |
| OR | ASC-2, accuracy only, because costs are incomplete (C-0031) | PL-3 |

As a sensitivity analysis only, report b = the argmax over supported comparators, re-selected inside every bootstrap replicate.

**Uncertainty.** Problem-clustered bootstrap with 2,000 replicates. Inside each replicate, re-run the model fit, the τ/selector choice and a fresh derangement, so the derangement randomness is inside the CI.

**Traces read (rule 13).** On the problems where π̂ and π̂_der disagree:
- token counts, finish = length;
- tail confidence vs the answer token's own logprob (recorded AUROC 0.437 / 0.378, i.e. anti-informative [OBS: l.1779–1786]);
- provenance, tool-call counts, failure tags.

**Outcome scale.** H is reported only as a replay check (part 5). Contrast O is dropped; it is redundant given the preliminary above (Codex issue 6).

### 3. Predictions under each hypothesis

| Quantity | C-0038 prior-only | C-0039 attempt-level | C-0034 (no useful conversion) |
|---|---|---|---|
| E[G_within], any class | **exactly 0** (derived) | > 0 | either |
| S₂ class: E[G_der − random pick] | 0 (derived: the deranged selector is independent of which attempt is right) | 0 (the same identity holds under every hypothesis; see part 5) | — |
| Euler S₂: G_within vs random pick | 0 | ≈ P(one-right)·(w − 0.5)·100. The record's parameter-free tail-confidence pick is already +4.7 / +5.0 U over PL-2 on two seed pairs [INFER from OBS l.1777–1783, l.1873]. | — |
| P₂, Euler and MathConstruct | G ≈ G_between, LCL(G_within) ≤ 0 | LCL(G_within) > 0. Decisive for "converts usefully": Ĝ_within ≥ 2.0 U | UCL(G) < 2.0 U vs the named comparator |

**Decision rules, all at δ_U = 2.0 U** (kept as a design choice; Codex issue 5):
- C-0038 is falsified in a (family, class) if LCL95(G_within) > 0.
- C-0039 ("useful") is falsified there if UCL95(G_within) < 2.0.
- C-0035 becomes a candidate route only if, on at least 2 families: LCL(G) > 0, Ĝ ≥ 2.0 **and** LCL(G_within) > 0. This narrows C-0035 to an identified mechanism (Codex issue 3).

**A prior worth stating [INFER].** Within-pair rates of 0.70 / 0.79 on Euler (51 pairs in total) already contradict C-0038 at the signal level for selection. The open, decision-relevant question is **P₂**, where PROV2's rule already keeps the computed answer and PROV-CONF − PROV2 = −0.15 [−1.18, +0.88] [OBS: l.2003]. If P₂'s G_within ≈ 0, the attempt-level information exists but has no utility value at 0.5/ktok. That is a sharp gap statement for S2.

**Underpowered cells (Codex fatal 5).** Any cell whose blind MDE for G or G_within (from step 2: s_D, SE, deff; means masked; Codex reviews before unmasking) exceeds 2.0 U is **diagnostic-only**. It enters no decision row.

**Pre-run power estimate [SPEC].**
- Euler with prov / log t / finish / agree, averaging Dᵢ over all ordered pairs of the 10 stored samples: between-problem SD ≈ 5–10, so MDE ≈ 1–2 U.
- The tail-confidence family, with 4 seeds and 6 ordered pairs: MDE ≈ 2–4 U, probably diagnostic-only.
- Cheapest check: the masked step-2 power run, a few CPU-minutes.

### 4. Smallest setup
Stored rows only. Step 0 is an inventory: for each family, list same-setting independent seeds. **Exchangeability check:** compare each seed's accuracy and token distribution with the others; exclude any seed with a different setting from the pairing. The populations:
- Euler: 10 medium samples per problem, with tail confidence only on seeds 14–17.
- MathConstruct: OWN-EF seeds 7–12 plus judge rows.
- MathConstraint: seeds 1–2.
- OR: base seeds 1/2/5, accuracy only.
- OEIS post-REF and AIME: "no coverage" unless the inventory finds at least 2 independent seeds.

**Rule 14 audit, targeted:** the within-problem value lives entirely in pairs where exactly one attempt is right. So Claude labels for grader and gold defects only from those pairs: Euler 20 (the corrected reader changed 19 grades [OBS: l.1872]), MathConstruct 40, MathConstraint 20. Codex audits the labels read-only. A family with more than 25% defects is not interpreted.

### 5. Known-answer and sanity checks (Codex issue 8)
- **(a) Real-data null with a derived value of zero.** In S₂, the deranged-signal selector must have E[u − u(random pick)] = 0. Pass if the 95% CI covers 0. A failure means leakage, such as attempt-index or ordering features.
- **(b) Fully specified synthetic populations**, with n and m matched to each family:
  - Setup: θ ~ Beta(0.5, 0.5); t ~ LogNormal(log 9k, 0.5), multiplied by 1.3 when wrong.
  - World W: s = Y + N(0, σ²), with σ set so the within-pair rate is 0.75.
  - World P: s = θ + N(0, σ²).
  - Target: the expected held-out value of the *procedure*, computed by evaluating each fitted policy on 10⁵ fresh problems and averaging over 200 datasets.
  - Registered tolerance: bias ≤ 0.3 U; 95% CI coverage in [0.90, 0.985]; in world P, LCL(G_within) > 0 in ≤ 7% of datasets.
- **(c) Accounting replay.** The pipeline must reproduce the recorded utilities exactly from the same rows:
  - ONE / PROV2 / CONF-TAIL / ORACLE2 = 38.06 / 38.70 / 37.89 / 40.24 on Euler seeds 14/15;
  - the GATE-JP and MCST rows.

  This checks accounting only.

### 6. Cost
0 GPU-h and ≤ 10 CPU-h. The 200-dataset synthetic study uses 200 bootstrap replicates each.

### 7. Ledger and next stage

| Outcome | Ledger change | Next stage |
|---|---|---|
| P₂ G_within ≈ 0 (UCL < 2.0) on Euler and MathConstruct, but S₂ G_within > 0 | Observation: attempt-level information exists but is worth less than a second attempt's price at 0.5/ktok. C-0039 is falsified for P₂. C-0029 is re-scoped. | S2: the gap is a signal that is cheaper than a second attempt (e.g. a pre-attempt problem prior) |
| P₂ LCL(G_within) > 0 and Ĝ ≥ 2 on at least 2 families | C-0035 / C-0039 become a candidate route (exploratory, stored replay) | S3 (mechanism model) → S6 prospective test |
| G ≈ G_between > 2 | C-0038 is noted; the value is difficulty allocation (closest work: arXiv:2506.12721, arXiv:2611.06372) | S5 (novelty check) before any method |
| Cells diagnostic-only | Nothing changes. Report n_required. | — |

---

## Proposal 2 (rank 2): unchanged-artifact resource ladder with error unmasking, G1 10⁴ tier (dev only)

### 1. Targets
C-0036 vs C-0037. C-0026 is the parent. It also bears on the teammate boundary (dev only; no test material is shown).

### 2. What is measured
**Model.** Artifact i is accepted under limit vector H = (maxRecDepth, maxHeartbeats, wall) iff Vᵢ = 1 and hᵢ ≤ H componentwise.

**Calibrating h(N).** For the brute-force route, on the known-valid `brute.py` body using the elaborator `decide` (not `+kernel`), find the minimal passing limit for each coordinate by binary search at N ∈ {10³, 2·10³, 5·10³, 10⁴, 2·10⁴}. Then fit h(N) = aN^p per coordinate.

**Two new measurements:**
- **(i) Recovery.** For every stored Goedel G1-dev 10⁴ artifact whose first error is a resource error (recursion depth, heartbeats or timeout), re-check it at an all-maximum rung with a 30-minute cap. For each one that recovers, binary-search the binding coordinate.
- **(ii) Error unmasking.** For each non-recovering artifact, record the *next* error once the resource limit is lifted: resource error again at a higher rung, or a non-resource error such as unsolved goals or a type mismatch.

**Context [OBS].**
- Brute force proves 9/15 dev statements at 10⁴ in 5–7 s with `decide +kernel` (PROOF.md l.601–603).
- Goedel proves 0/45 at ≥ 10⁴, with 236 recursion-depth errors among 960 attempts, and 320 attempts cut at 16k (E-0002).
- `rfl` fails at the default depth, but `set_option maxRecDepth 100000 in rfl` passes on amc12_2001_p5 (l.520).

**Traces read:** route labels (decide / rfl / norm_num / simp / induction), tokens, truncation, axioms used, and Lean error kinds before and after lifting the limit.

### 3. Predictions

| Observable | C-0036 (resource) | C-0037 (structural, Vᵢ = 0) |
|---|---|---|
| Recoveries among resource-error artifacts at 10⁴ | ≥ 1. The recovery rung ≈ a·(10⁴)^p for that route; multiplying a limit by r moves the recoverable N by r^(1/p). | 0. With m eligible artifacts, the 95% upper bound on the valid fraction is 3/m. |
| Error after the limit is lifted | Accepted, or the same resource error at a higher rung, monotone in N | A non-resource error (the invalidity was being masked) |
| Routes of failing 10⁴ artifacts vs accepted 10³ proofs | Same route (enumerate a filter) | Different, or the same route with a wrong count or lemma |

**Scope.** Only the pooled ladder endpoint is claimed. The supplied-lemma stage and tier-specific claims stay out until a tier-specific clustered power calculation passes (Codex issue 7).

**The 320 truncated attempts** have no artifact. They form a separate "no artifact" stratum and are not counted as evidence for either hypothesis.

### 4. Smallest setup
- Stored dev check rows, which I believe are in `results/proof/lean_goedel_kitg_dev.jsonl`; step 0 confirms this, at zero cost.
- Primary stratum: 15 statements at 10⁴ × 8 attempts.
- Secondary stratum, reported separately: resource failures at 10³.
- Lean 4.15 + Mathlib on Slurm CPU with `--wrap`. native_decide counts as not proved, and only standard axioms are accepted.

### 5. Known-answer checks
- **(a) Positive control:** amc12_2001_p5 `rfl` fails at the default depth and passes at maxRecDepth 10⁵.
- **(b) Negative control:** the brute-force body with the count changed to c + 1 must fail at every rung. This rules out false acceptance under raised limits.
- **(c) Replay:** Goedel's 6 accepted dev 10³ proofs re-accept at default limits, reproducing E-0002.

### 6. Cost
0 GPU-h, ≤ 150 Slurm CPU-h (wall time capped per check), about one day.

### 7. Ledger and next stage
| Outcome | Ledger change | Next stage |
|---|---|---|
| Recoveries | C-0036 observed, with the measured (a, p). C-0037's "invalid" premise is refuted for those strata. Non-blocking note to BOUNDARY/BRIEF (dev facts only) that model reach depends on the checker's limits. | S3: a route-level model (elaborator vs kernel path, possibly a new C-0040) |
| Zero recoveries with controls passing | C-0036 refuted for the resource stratum (3/m bound). The unmasked error kinds become a new observation of where the 10⁴ artifacts go wrong. | S2 |

---

## Proposal 3 (rank 3): C-0024 reader-divergence bound, then a prefix-coupled reader swap only if needed

### 1. Target
C-0024. This also fixes Codex issue 4: the A/A claim is removed.

### 2. What is measured

**Stage 0 (CPU)**
- Diff `php_or.py` against `php_or_r.py`. The off-D coupling is valid only if the reader output is the **only** protocol difference, covering stopping, retries and fallbacks. Any other difference makes the stage infeasible as designed.
- Apply both readers to every stored PHP round. D is the set of problems where some round's extraction differs.
- Off D the effect is exactly 0. On D it is bounded (Manski bounds), with width W = (|D|/n)·(100 + 0.5·(k_cap − k_prefix)).

**Stage 1 (GPU), only if W > 0.35 U** [SPEC-design: half of E-0026's CI half-width ≈ 0.72]:
- Both readers share the stored chain up to the first divergent round r*.
- Re-sample from r* only, under both readers, with matched request seeds and r = 2 replicates.
- This identifies Δ_D = E[u_new − u_old | D], and every attempt, failed ones included, is logged.

### 3. Predictions
| | H0: the reader changes only scoring | H1: the reader changes trajectories |
|---|---|---|
| Stage 0 | Small \|D\| (W ≤ 0.35) closes C-0024 for OR | Large \|D\| |
| Stage 1 | CI of Δ_D covers 0 | CI of Δ_D excludes 0 |

The two hypotheses predict different outcomes only in stage 1. Stage 0 can make stage 1 unnecessary.

### 4–6. Setup, checks and cost
- **Setup:** stored E-0026 chains; stage 1 runs only on D.
- **Power:** the population effect worth detecting is 0.5 U, so Δ_D ≥ 0.5·n/|D|. With s_Δ ≈ 50, this needs |D|·r ≥ (2.8·50/Δ_D)².
- **Known-answer:** a determinism probe. The same prompt and seed, run twice, must give byte-identical output at a rate ≥ 0.95. Otherwise the coupling is only partial and the MDE is recomputed. Also, rescoring off D must reproduce the stored outcome exactly.
- **Cost:** stage 0 is 0 GPU-h and < 1 CPU-h. Stage 1 is ≤ 2 GPU-h on gpu-server GPUs 6–7.

### 7. Ledger and next stage
- C-0024 is closed for OR, or bounded, or Δ_D is reported with its CI.
- It also produces an on-D measurement of the failed-attempt cost that C-0031 omits. This covers the selected set D only and makes no population claim.
- It feeds Proposal 1's OR cells.

---

## Why the top proposal beats the others
- **Larger decision consequence.** All three cost about 0 GPU-h. Proposal 1 decides whether the computation track's selection route is alive, and if it is, which kind of information a method would have to supply: a problem prior or attempt-level verification. That is the input S2 needs. It covers five focus claims.
- **Fixes the identification problem.** The preliminary shows E-0027's main contrast H is nearly determined by recorded totals for P₂. Spending the slot on it would buy little. The derangement contrast has an **exact derived null** (E[G_within] = 0 under C-0038). It needs no comparator choice, and it comes with a real-data known-answer test, check (a).
- **Proposal 2 is sharper but narrower.** Its outcome is more uncertain a priori, the Lean check is deterministic, and it needs no power calculation. But it covers one family and two claims. It should take the slot right after E-0028; it uses Slurm CPU, so there is no contention with gpu-server.
- **Proposal 3 mostly closes a loose end.** It concerns a baseline whose OR utility is not decidable anyway (C-0031), so it ranks last.

**Graveyard:** nothing is revived.
- G-0007: Proposal 1 is a diagnostic, not P-PHP as a policy.
- G-0002: that entry concerns Euler Python runtime; Proposal 2 concerns Lean checker limits on unchanged artifacts.
- G-0005: no zero-inflated beta-binomial (ZIBB) model is used.

**Parking lot:** the C-0028 cap-censoring hazard preflight (dev-only, stored traces, 0 GPU-h).
# S1 — Diagnose (iteration 2, Claude)

**What I read.** I read `CHARTER.md`, `process/directives.md`, `STATE.yaml`, `knowledge/*`, `prev/` and `context/`. I also read the iteration-1 S2 files (both candidates, both reviews and the synthesis), the results for E-0002, E-0012, E-0016–E-0018 and E-0022–E-0026, `kit_gen/BRIEF.md`, the METHOD-HINT and CODEX-SIM sections of `host/PROOF.md`, and the 11-27 window of `docs/prereg/PREREG_DIFF.md` (CONF-E2, JUDGE-MC/MC2, GATE-J, the selection map, DIFF-T and SUBMIT-F). I did not read `iterations/0002-S1/codex.md`, so this proposal stays independent of Codex's.

**What I measured.** Nothing new. Running Python needed approval in this session and was not run. Every number below is either a recorded value `[OBS]` or hand arithmetic on recorded values `[INFER]`, and the arithmetic is shown.

## Two corrections to the ledger that change what S1 should target

1. **C-0029's premise is false: logits *have* been measured.** [OBS: PREREG_DIFF CONF-E2, selection map]
   - DeepConf tail confidence [FACT:arXiv:2508.15260, located this session] picks the right one of two Euler attempts in 0.70–0.79 of the pairs where exactly one is right. On MathConstruct it does so in 0.45 (lowest-group confidence: 0.33).
   - CONF-TAIL − PROV2 utility is −0.87 [−3.34, +1.53].
   - Pooled AUROCs of free signals are 0.77–0.83, against within-pair rates of 0.33–0.62. So a pooled AUROC mostly measures difficulty.
   - These runs, together with GATE-J (a length gate plus a judge: +2.17 [−0.21, +4.69] U over ONE, offline), JUDGE-MC2 (−1.70 [−4.05, +0.64]) and DIFF-T phase 1 (OEIS pass@2 − pass@1 = 3.8), come from the window before E-0001. They are **not in `claims.jsonl`**.
   - C-0025 and C-0029 were therefore written without them. Iteration 1's P5 premise ("answer-token logits never measured") was rediscovery, a process failure listed in CHARTER §6. [OBS]
   - **Recommendation (non-blocking):** import these as `fact` claims before S2/S3 relies on C-0025 or C-0029.
2. **C-0024 is largely answered by E-0026, which is the corrected-policy run C-0024 asks for.** [OBS:E-0026]
   - What remains is a single accounting step, added as step 0 of Proposal 1.

---

## Proposal 1 (rank 1): Split the value of sequential gating into a difficulty part and an instance part, on stored pools of all four computation families

**Targets:** C-0025 and C-0029 directly; C-0024 (OR accounting, step 0). **Cost:** 0 GPU-h, about 3 CPU-h on gpu-server, because the full rows are on the NAS.

### Model
- Problem i has a latent success rate p_i, drawn from a beta-binomial. I use the plain BB, not ZIBB, so G-0005 is not revived.
- Attempt j has correctness Y_ij ~ Bern(p_i), token count t, and a free signal s_ij (provenance, tail confidence, tokens, agreement).
- The gate policy G_τ is: keep attempt 1; if s_i1 says "likely wrong", buy attempt 2, then keep one answer with a selector that is right in a fraction w of the one-right pairs. Attempt 2 is independent of (Y_1, s_1) given p.

Then, exactly [INFER]:

  ΔU_vs_ONE(τ) = E[ F · ( 100·( w·P(Y₁=0 | p, s₁)·p − (1−w)·P(Y₁=1 | p, s₁)·(1−p) ) − 0.5·(t₂ + c_sel) ) ]

The model splits this gain into two parts:

**Difficulty part (s₁ carries no information about Y₁ once p is known).**
- In that case P(Y₁=0 | p, s₁) = 1−p, and the gain per flagged problem is 100·p(1−p)·(2w−1) − 0.5t.
- This is never above 25·(2w−1) − 0.5t.
- If the policy simply replaces attempt 1 with attempt 2 (no selector), the difficulty part is −0.5t: **strictly negative**.

**Instance part (δ > 0).**
- δ is the within-problem effect of s on Y. It is identified by conditional logit with problem fixed effects, which is the within-pair rate.
- Only this part can pay for a replacement policy.

**Upper bound: a perfect "attempt 1 is wrong" oracle.** Its gain over ONE is

  (1 − pass@1) · (100·r − 0.5t), with recovery r = (pass@2 − pass@1)/(1 − pass@1).

From recorded numbers [INFER from OBS]:

| family (record) | pass@1 | r | t (ktok) | oracle gate over ONE | strongest measured baseline over ONE | oracle over that baseline | MDE |
|---|---|---|---|---|---|---|---|
| Euler (CONF-E2, seeds 16/17) | 45.6 | 7.9/54.4 = 0.145 | 9.30 | 0.544·(14.5 − 4.65) = **+5.4** | PROV2 +1.2 | ≈ +4.2 (K = 2); ≈ +5.4 with a third attempt | 4.7 [OBS:E-0017] |
| MathConstruct (JUDGE-MC2, seeds 7/8) | 79.7 | 6.5/20.3 = 0.32 | 5.35 | 0.203·(32 − 2.7) = **+5.9** | ONE (+SUBMIT-F, to be re-based) | ≈ +6 before SUBMIT-F | ≈ 3.5 (from GATE-J CI width) |
| OEIS (DIFF-T phase 1) | 52.4 | 3.8/47.6 = 0.08 | 2.94 | 0.476·(8.0 − 1.5) = **+3.1** | ONE tool attempt | ≈ +3.1 | unknown; computed in step 3 |
| OR (E-0026) | 82.8 | unknown (seeds 1/2/5) | 1.17 | step 1 | PHP +0.36 | step 1 | step 3 |

**What the model already predicts, before any new number.**
- The measured free-signal policies sit at about +0.4 to +1.2 U over ONE: PROV2 +0.64 / +1.21, CONF-TAIL +0.35, P-PHP +1.1 over PHP [OBS].
- This is the size I estimate for the difficulty part on Euler: about +1 U [INFER; rough hand integration over Beta(0.66, 0.27) for p(1−p) > 0.093 at w = 0.70–0.75; the exact value is step 2].
- So the pattern "everything ties PHP" is predicted to be a **small instance part**, not a low ceiling.

### What is measured
For each family:
- p̂_i, estimated leave-one-out from the other seeds;
- δ̂ for each signal and for their combination, by conditional logit;
- the decomposition of ΔU into its difficulty and instance parts, for every gate-plus-selector policy over τ and K ≤ 3, cross-fitted by problem;
- the oracle frontier;
- a contrast-specific MDE = 2.80·s_D/√n from a paired, problem-clustered bootstrap. The uncertainty includes the choice of τ and K.

Traces read alongside: tokens, finish reasons, truncation, provenance, tail confidence (only on the seed pairs that stored logprobs: Euler 14–17, mcong 5–8), and failure kinds.

### Predictions

| Hypothesis | Oracle − baseline vs MDE | Best cross-fitted real-signal policy − baseline | δ̂ | Measured gains replayed |
|---|---|---|---|---|
| **H0: ceiling.** C-0025 is negative for this class. | < MDE on ≥ 3 of 4 families | < MDE everywhere | any | difficulty part dominates |
| **H1: signal-limited.** Room exists, no signal can claim it. | ≥ MDE on ≥ 2 families | < MDE | ≈ 0 where room exists (within-pair ≤ 0.6) | difficulty part dominates; instance part ≈ 0 |
| **H2: reachable.** C-0025 is positive. | ≥ MDE on ≥ 2 families | ≥ MDE on ≥ 2 families | > 0 (within-pair ≥ 0.7) | instance part ≥ 50% of the gain |

**My prior [SPEC]:**
- Euler: on the H0/H1 line, because the oracle is about the MDE and a K = 3 oracle is needed to clear it.
- MathConstruct: H1 (oracle about +6 > 3.5, while the free signals' δ ≈ 0).
- OEIS: H0 or underpowered.
- OR: H0.

Because the hypotheses predict different signs per family, the run discriminates between them.

### Steps
- **Step 0 (C-0024).** On OR, ΔU_rescore (old trajectories, new reader) − ΔU_rerun (E-0026) gives the trajectory component. E-0026 changed the round count on at most 107 of 2,596 problems [OBS], which bounds that component.
- **Step 1.** Compute pass@k and r per family from the stored seeds.
- **Step 2.** Estimate p̂ and δ̂, then decompose the gains.
- **Step 3.** Compute the frontier, the bootstrap and the MDEs.

### Known-answer checks
1. **The model must reproduce the measured gains** of PROV2, CONF-TAIL, GATE-J, JUDGE and P-PHP within their recorded CIs, using only each policy's measured flag rate, flagged p̂ distribution, δ̂, w and tokens. If it fails, stop: the model is wrong.
2. **Planted signal:** add s = Y + N(0, σ²), with σ set so the within-pair rate is 0.80, to the stored pools. Then check that conditional logit recovers δ and the replay recovers the predicted instance part.

### How each outcome changes the ledger
- **H0:** C-0025 is answered "no" for gate-plus-selector classes. Selection is closed as a §7 route on these families, and the next S2 targets per-attempt p, where OEIS failures are already generation failures (42.7% of problems have no right attempt in three) [OBS].
- **H1:** a new problem claim (C-0032): "positive headroom exists but no cheap instance-level signal exists for constructions". C-0029 is re-scoped to "a signal with δ > 0 at cost < 100·r·(1−pass@1)·…". Next: S2 gap work. The closest work on allocation is [FACT:arXiv:2611.06372] (title-level; I did not verify its claims) and arXiv:2506.15707 / 2506.12721 (seen in search, not checked).
- **H2:** S3 hypothesis, then a prospective PoC registered with the computed MDE.
- **Model fails the known-answer check:** C-0032 is not added; C-0025 stays open.

---

## Proposal 2 (rank 2): G1 — is the 10³→10⁴ step a tactic limit, and does a supplied general lemma remove the boundary above 10⁶?

**Targets:** C-0026 directly; C-0027 for one family. **Cost:** stage A 0 GPU-h (Lean on Slurm CPU, dev only); stage B ≤ 1 GPU-h.

### Model
P(success | N) = Σ over routes of π_route(N) · q_route(N), where:
- for the enumeration route, q_enum(N) = q_skel · 1[N ≤ N*_tactic], with N*_tactic depending on the tactic the model used;
- for the structural route, q_struct = q_lemma · q_apply.

Facts it must fit:
- `decide +kernel` proves 9/9 periodic statements at 10⁴ and 0/9 at 10⁶ [OBS:BRIEF].
- Goedel proves 6/9 periodic at 10³ and 0 at ≥ 10⁴, with or without the method text [OBS:E-0002, METHOD-HINT].
- Recursion depth is the commonest error (236 unhinted, 232 hinted) [OBS].
- gpt-oss writes the plan and fails exactly at the period lemma (0/36) [OBS:BRIEF, CODEX-SIM].

### Stage A (0 GPU)
- **A1, tactic capacity curve.** On the 9 periodic dev templates at N ∈ {10³, 2·10³, 5·10³, 10⁴, 3·10⁴, 10⁵}, find N* for each of `decide`, `decide +kernel`, `rfl` and raised `maxRecDepth`.
- **A2, route labels.** Claude labels the route and the first error of each of the 480 unhinted and 480 hinted G1 dev attempts, with a blind audit of 40.
- **A3, tactic swap.** In every enumeration-route 10⁴ attempt that failed on resources, swap the closing tactic for `decide +kernel` (and for `maxRecDepth 100000`), then re-check in Lean.

### Stage B (lemma supplied)
- Prepend a compiled, proven period lemma, card(filter P (range N)) = (N/m)·card(one period) + card(remainder), to the 27 periodic dev statements at 10⁴, 10⁶ and 10⁹.
- The lemma is general, not per statement. Claude's checked 10⁹ route already contains it [OBS:BRIEF 11-28].
- Run Goedel ×8 at 16k with the card prompt.
- Discharging the hard lemma for free gives an **upper bound** on what decomposition can buy (C-0027). Lemma cost is not charged, and the report says so.

### Predictions

| Hypothesis | A3: closures at 10⁴ after the swap | A2: π_struct at ≥ 10⁶ | B: statement success at ≥ 10⁴ | B: error kinds |
|---|---|---|---|---|
| **H_tactic.** The 10³→10⁴ step is a tactic artefact. | ≈ q_skel(10³) × enum share; ≥ 3 of 9 statements | ≈ 0 | low at 10⁶/10⁹ unless the lemma is used | recursion depth persists |
| **H_lemma.** Synthesising the general lemma is the only missing piece. | ≈ 0 (wrong skeletons) | > 0 and failing at the lemma | **≥ 0.4** at every N (≈ the 10³ rate, 6/9) | ordinary proof errors |
| **H_apply.** Supplied lemmas are not used, as in library learning [FACT:arXiv:2504.03048, located this session]. | — | — | **≤ 0.1** | lemma referenced in < 50% of attempts; unknown-identifier errors |

**Power for B.** Baseline is 0/27, and the per-statement difference D is 0 or 1. At p = 0.3, s_D ≈ 0.46, so MDE ≈ 2.80·0.46/√27 ≈ **0.25**. The predicted H_lemma vs H_apply gap is ≥ 0.3, so B is powered.

**Known-answer checks.**
- A1 reproduces BRIEF's 9/9 at 10⁴ and 0/9 at 10⁶.
- In B, bodies Claude writes that apply the lemma are accepted on 3 statements.
- The 6 accepted 10³ proofs are accepted again.

**How each outcome changes the ledger.**
- C-0026 is answered at the 10⁴ step and at the ≥ 10⁶ step.
- **H_lemma** meets G-0010's revive_if for G1 periodic only: the hole is true by construction, and a true residual is shown strictly easier than its theorem. Next: S2 gap "lemma synthesis by generalisation over a size parameter".
- **H_apply:** the gap is lemma use, which is consistent with arXiv:2504.03048.
- The teammate boundary is sharpened either way.
- Because the lemma is the core of the teammate's task, it is never sent to him.
- Utility is reported but not decisive here: every 16k proof arm has U < 0 [INFER].

---

## Proposal 3 (rank 3): Is the 16k cap censoring proofs? Continue the stored truncated proof attempts past 16k

**Target:** C-0028. **Cost:** stage 0 is 0 GPU-h; stage 1 is about 1 GPU-h.

### Model
For each attempt, T is the length at which it would naturally finish, and σ(T) is its success rate when it finishes at T.
- **H_cens:** truncation does not depend on success given the stratum, so the closure rate among continued attempts ≈ σ̂ of the finished attempts in that stratum.
- **H_doom:** truncation marks degenerate traces. The continued closure rate is below 0.3·σ̂, and most continued attempts hit the 32k cap again.

### What is measured
- **Stage 0, on about 3,500 stored dev rows** (KIT-G 960, hinted 960, BLOCKER 720, NUMHINT 912):
  - the empirical success hazard by length;
  - whether the trace was cut while still thinking or while writing the proof (needs a `</think>` marker; unknown whether stored text has one, cheapest check is a grep);
  - n-gram repetition in the last 2k tokens, truncated vs finished at matched length;
  - AUROC for predicting truncation from the first 4k tokens.
- **Stage 1:** continue each truncated trace from its stored 16k prefix to 32k with the same sampling settings. This is the exact counterfactual for the same trajectory, not a replication. It runs only in strata where σ̂ > 0: G1 10³ periodic and G2 zero-root.

| | Continued / σ̂ | Tail repetition, truncated vs finished | Re-truncated at 32k |
|---|---|---|---|
| H_cens | ≈ 1 | ≈ 1× | < 50% |
| H_doom | < 0.3 | ≥ 2× | > 70% |

**Feasibility gates (unknown until stage 0):**
- The number of truncated attempts in σ̂ > 0 strata must be at least 40, and the statement-clustered MDE on the ratio must be below 0.5. Otherwise stage 1 is **infeasible as designed** and is not run.
- Goedel's context length must allow 32k. It is unknown; the cheapest check is `max_position_embeddings` in its config.

**Known-answer check:** continuing already-finished attempts must reproduce their stored outcome.

**Ledger:**
- C-0028 is answered for the solvable strata.
- G2 strata with σ̂ = 0 stay uninformative, and the report says so.
- A G2 truncation rate below 20% at 32k would feed G-0011's revive_if clause, but nothing in G-0011 is revived here.
- Proof-side U is negative against abstaining (iteration-1 review R1). Any change to the gate or the price is a blocking PI question under CHARTER §9 and is not decided here.

---

## Why the top proposal beats the others

- **Proposal 1 costs 0 GPU-h and covers two focus claims at once on all four computation families.** It also explains, with a falsifiable formula, the record's main pattern: about 15 selectors tie PHP.
- **Its predictions differ in sign per family across H0, H1 and H2.** Each outcome sends the next stage somewhere different: close selection, look for an instance-level signal, or run a PoC.
- **Proposal 2 is sharp and powered (MDE 0.25 against a predicted gap ≥ 0.3) and sets the teammate boundary,** but it covers one family and costs up to 1 GPU-h.
- **Proposal 3 is likely uninformative.** It may be infeasible for lack of cases, and on G2 both hypotheses predict about 0 closures.

## Parking lot
- The digit-DP lemma version of Proposal 2 (the digit kinds).
- Changing the U price on the proof side, which goes to the PI.

Sources:
- [arXiv:2508.15260 — Deep Think with Confidence](https://arxiv.org/abs/2508.15260)
- [arXiv:2504.03048 — LLM Library Learning Fails: A LEGO-Prover Case Study](https://arxiv.org/abs/2504.03048v1)
- [arXiv:2611.06372 — Give Up to Get More: Priors, Not Policies, Govern Test-Time Compute Allocation](https://arxiv.org/pdf/2611.06372)
- [arXiv:2506.15707 — Every Rollout Counts](https://arxiv.org/pdf/2506.15707)
- [arXiv:2506.12721](https://arxiv.org/html/2506.12721)
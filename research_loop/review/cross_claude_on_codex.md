# Cross-review: Claude on the Codex review (2026-12-03)
Inputs: review_codex.md, review_claude.md. I re-checked the claims below against the records and arXiv (abs pages fetched today).
U = 100·acc − 0.5·ktok.

## 1. Where the Codex review is wrong or overclaims
1. **"No hard-NL-proof frontier result exists" is wrong.** PR-SEL/SKO is in host/PROOF.md: one gpt-oss-120b reading per proof, then a knockout among the passed proofs. Registered S4 test: SKO − IND-2 **+2.80 [+0.64, +4.96]** on 300 new OPC problems (PROOF.md:319). On S1 it reaches 48.3%, against OPC's o4-mini knockout at 47% (PROOF.md:154). It is the only NL-proof method with a positive confirmatory CI. Its judge is the same model that answers, so it fits the no-check setting. Codex's Part P therefore starts from zero when it could start from this result.
2. **It misses the closest prior art for both Part A leads.** *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813, short-m@k) is absent. RESTART is close to "first finished" and GATE-SHORT to "prefer shorter". **Codex's A2 is sequential short-1@2:** stop attempt 2 once it is longer than attempt 1, which is already a known method. Codex lists RESTART's failure signal as the "real gap" without testing it against this paper.
3. **The E-0040 paragraph contradicts itself.** It says the Euler substitution "is not" consistent, then confirms 0.59. PREREG_DIFF E-0040 (line ~2861) records r > 0.5 + c/(200·p(1−p)) = 0.59 at c = 4.5, p = ½, which is correct. Nothing needs correcting there.
4. **arXiv:2605.24597 is cited for more than it shows.** It covers A*-guided SFT/RL for 1B–3B Llama models on *deductive reasoning* tasks, not proofs, so it does not bear on "efficient proofs". The other new IDs are real: 2609.38931, 2610.36767, 2603.02203 (T³RL) and 2601.02970 (ReASC).
5. **Its Part P PoC is probably not feasible as specified.** It trains Qwen3-8B on IMO-ProofBench-level problems, where we expect almost no valid proofs to learn from. Its own first kill condition would probably fire. The plan also needs counterfactual branches graded offline, 8M generation tokens, 16 GPU-h and 64+64 problems. Codex admits that size cannot test its prediction (−15% tokens at ≤2 pts loss). In effect it is a Part B RL project placed under Part P. No capability number is checked before committing.
6. **One small point.** The +2.65 on E-0100 is the same 170 problems with fresh seeds. Codex says so correctly, but then calls A1 a "confirmation" of the frontier. A new-problem panel (AIME / fresh Euler ids) is still needed.

## 2. What Codex adds that the Claude review missed (I accept these)
- **A numerical error in the record.** PREREG_DIFF:2986 says "RESTART uses 53% fewer tokens than ASC-2". The correct figure is **47% fewer** (12.80/27.09). This needs fixing.
- **The frontier must beat randomized mixtures of the baselines (the convex hull), not ONE.** I checked RESTART against the hull:
  - ONE→PHP line (E-0001: +7.65 acc for +13.55k): at +3.75k the hull gives about **+2.12 acc**. RESTART gives **+2.65**, so it sits above that line by about +0.5, which is within noise. The two panels are also not paired (bases 51.8% vs 50.7%).
  - ONE→ASC-2 line: RESTART sits clearly above it.
  - So the hull test is the right decisive test, and RESTART's margin over PHP is thin.
- **More verified competitors:**
  - ReASC (2601.02970);
  - distribution-valued ASC (2609.38931);
  - RSA (2509.26626);
  - ESC (2401.10480);
  - s1 budget forcing (2501.19393);
  - ShorterBetter (2504.21370);
  - EMPO (2504.05812);
  - T³RL (2603.02203; this settles the CHARTER citation: TTRL = 2504.16084);
  - MABGrader + TROJAN adversarial proofs (2610.36767) for stress-testing graders.
- **Realistic magnitudes for Part B.** Under tilting, dE[Y]/dη = Cov(Y,R), so the 0.0054 residual covariance implies about **+0.27 pts**, not +2. The right Part B target is therefore token reduction at stable accuracy. My B-2 had no magnitudes.
- **B3: an update-direction test.** A positive per-problem covariance does not guarantee a positive ∇A·d_R. Cheap KL-matched small updates test this directly. It complements my C-0081 screen.
- **B2: an answer-marginal-preserving length objective.** It is exact in the idealized model: answer accuracy stays fixed and length variance falls.
- **Distinctions for Part B:** checker-free at answer time vs label-free training; TTRL on evaluation prompts is transductive and must be charged separately.
- **Process items I lacked:**
  - severity classes for review findings (only leakage, wrong estimand, missing cost or invalid evaluation block a run);
  - pilots kept separate from confirmations;
  - "stop applying rejected syntheses";
  - status consistency (nothing stays "running" indefinitely);
  - missing costs recorded as missing, never 0.

## 3. Disagreements and the cheapest action to resolve each
| # | disagreement | cheapest resolution |
|---|---|---|
| D1 | **Part P direction.** Codex: offline counterfactual revision-policy RL. Claude: noisy-judge channel model for selection and refinement, built on SKO. | A **capability screen, ~4–6 GPU-h**: Qwen3-8B and gpt-oss-120b (low/medium effort), n=4, on IMO-ProofBench (60) + ProofBench (145), graded by a frozen rubric judge. If Qwen3-8B's valid-proof rate is < 10%, Codex's training route is premature. |
| D2 | **Are RESTART / GATE-SHORT new?** Codex treats them as leads; Claude: they may be short-m@k. | **Zero GPU.** Replay short-1@2 and short-1@3 (sequential and parallel) on the stored E-0100 / E-0047 rows, with per-attempt tokens and finish states, at matched tokens. If RESTART − short-m@k has a U CI upper bound < 0.5 on both families, report it as a replication. |
| D3 | **Codex A2** (stop attempt 2 when it gets longer). | Fold it into the D2 replay; it is one more arm. |
| D4 | **Order of Part B.** Codex: fresh screen, then train. Claude: CPU screen on stored gpt-oss rows. | Codex is right that gpt-oss signals need not transfer to Qwen. Run **fresh Qwen3-8B MC rollouts (~1–2 GPU-h, 4 samples/problem)** and compute raw and termination-adjusted covariance on Qwen itself. That one run replaces both screens. |
| D5 | **Power.** Codex: pilots need no power. Claude: a power gate before registration. | Apply both, each in its own place. The power gate applies to **decisive/confirm claims only**. A pilot must state the effect size it can detect, and it is read only as "≥ that size or not". |
| D6 | **Status of Lean work.** | Both agree: no new KIT-G/G1 registrations. Lean stays with the teammate's boundary. Nothing to resolve. |

## 4. Merged recommendation
### Part P direction: combine, selection first and training second
- **Spine (phase 1):** **budget-optimal selection and refinement under a calibrated noisy-judge channel**, starting from SKO.
  - Model: latent validity V; per-effort judge TPR/FPR, with FPR growing with proof length; read correlation ρ; generation and judge costs. The optimal policy is a Bayesian sequential test.
  - Reasons: it extends the one confirmed NL-proof result, needs no new generation for the first test, and every knob is a fitted channel parameter.
- **Measurement layer, from Codex:**
  - ProofBench for judge calibration;
  - IMO-GradingBench for independent validation;
  - TROJAN/USAMO for adversarial false-accepts;
  - IMO-ProofBench for generation.
  - Report full-proof validity as primary, and run a grader-error sensitivity analysis.
- **Phase 2, from Codex:** Codex's continue / revise / restart actions become the "refine" action in the channel model. Its counterfactual RL is trained only if P3 shows a usable valid-proof pool.

### Top-3 PoCs per part
| part | PoC | model | prediction | baselines | cost | kill |
|---|---|---|---|---|---|---|
| **P1** | Channel-model sequential selection on stored OPC S1–S4 judge calls. Fit on S2dev, test on S4 + a fresh 300-problem split. | gpt-oss-120b judge | ≥ SKO in U; 1–2 reads optimal (ρ high) | RAND, IND-1, IND-2, KO, SKO | 2–4 GPU-h | U − SKO CI upper < 0, or predicted accuracy off by > 3 pts on held-out |
| **P2** | Grader validation: rubric judge on ProofBench 435 + IMO-GradingBench subset + TROJAN sample | gpt-oss-120b | MAE ≈ ProofGrader's 0.93; FPR rises with step count | ProofGrader numbers, MABGrader | ~3 GPU-h | false-accept on adversarial proofs > 30% → this judge cannot serve as the offline metric |
| **P3** | Capability / frontier screen on IMO-ProofBench + ProofBench: validity vs tokens across effort levels; one same-model self-refine round; SKO over n=4 | gpt-oss-120b, Qwen3-8B | 120b-SKO > refine at equal tokens | one-shot at caps, self-refine, SKO, RSA | 6–8 GPU-h | Qwen3-8B valid < 10% → drop Codex RL for now |
| **A1** | Run E-0101 (registered), then a matched-budget bank on E-0100/E-0047 rows plus a new-problem panel. Report the **mixture hull**. | gpt-oss-120b | RESTART above the ONE–PHP hull on Euler by ≥ 0.5 acc; on MC ≈ GATE-NC at fewer tokens | ONE@caps, ASC-2, PHP, PROV2, GATE-NC, **short-m@k (replay, 0 GPU)**, DeepConf-online | 6–10 GPU-h | below the hull, or within 0.5 U of short-m@k → report as replication |
| **A2** | RESTART + PHP hint, used on the restart only when attempt 1 submitted nothing | gpt-oss-120b | acc ≥ PHP − 1 at ≤ 60% of PHP tokens | PHP, RESTART, ASC-2 | ~6 GPU-h | U − PHP CI upper < 0 |
| **A3** | Pre-payment p-gate: a cheap prefix estimate of p; buy attempt 2 only at mid-p (C-0046 bound) | 20b, then 120b | +1.5–2.5 U over GATE-NC on MC | GATE-NC, RESTART, short-m@k | ~6 GPU-h | held-out AUROC for "attempt 2 pays" < 0.6 |
| **B1** | Fresh reward screen: raw and termination-adjusted shortness, majority and self-certainty covariance with gold | Qwen3-8B, MC family-disjoint | residual shortness > 0 on MC only | GOLD | 1–2 GPU-h | all CIs include 0 → Part B is length-RL vs L1/ShorterBetter only |
| **B2** | Codex B3: KL-matched small updates per reward, with ≥ 2 update seeds | Qwen3-8B LoRA | the screen ordering predicts realised Δ(acc, tok) | zero update, shuffled reward, GOLD-RLVR, TTRL-majority, L1 | 8–12 GPU-h | no reproducible favorable movement after KL/rollout matching |
| **B3** | Codex B1 termination-controlled shortness RL, with B2's answer-marginal constraint as a second arm; only if B2 passes | Qwen3-8B LoRA | −10–20% tokens at stable accuracy (+0.27 pts at most from the covariance) | raw-shortness RL, ShorterBetter/L1, majority RL, GOLD | ≤ 16 GPU-h | termination pathology, or accuracy loss > marginal drift |

Deferred: Codex A3 (cross-trace prefix scoring on Euler; Euler signals are at 0.49–0.53), my B-3 (stop/restart RL), and collision-corrected majority RL.

### Baseline bank (measured on our problems, fully charged tokens, frozen on dev)
- **A:** ONE at 3 caps; fixed SC@k; ASC-2 / ESC / ReASC; PHP; PROV2; GATE-NC (MC); short-m@k; DeepConf online and offline; RSA at large budgets; s1 budget forcing; and **randomized mixtures** of the above.
- **B:** untrained; GOLD-RLVR; L1 / ShorterBetter length RL; TTRL-majority (transductive, charged separately); Intuitor; EMPO.
- **P:** one-shot at caps; IND-1/IND-2; OPC knockout; SKO; same-model self-refine (DeepSeekMath-V2 / 2507.15855 style); RSA. External-grader best-of-n only as a secondary comparator.

### Process rules (merged)
1. **The unit of progress is one method-vs-bank run on the accuracy–tokens frontier (mixture hull).** A diagnostic must name the decision it changes. Pause T03 now.
2. **Dry-run the actual program on about 10 rows before preregistration.** Pre-flight reads the dry-run output: schema, finish labels, token totals, parser.
3. **Severity-classed reviews.** Only leakage, a wrong estimand, a missing cost or invalid evaluation block a run. Each review returns one defect list.
4. **Pilot ≠ confirm.** A pilot states the effect size it can detect. Confirm needs power, new problems and locked hypotheses. Seeds are not new problems.
5. **Historical recovery is time-boxed to one check,** then either generate fresh data or narrow the claim. No new analyses on rows with known defects (C-0050, C-0080).
6. **Measure the obvious strong baseline first.** Fill the bank above before any novelty claim reaches confirm tier.
7. **One evidence manifest** (model, prompt, data, parser, grader, decoding hashes; raw outputs). Wire GPU-h accounting; missing costs are missing, never 0.
8. **Fix records now:** "53%" → 47% (PREREG_DIFF:2986); CHARTER §3b TTRL citation → 2504.16084. Bring PR-SEL/SKO into the ledger as the Part P baseline.

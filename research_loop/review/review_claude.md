# Whole-project review — Claude side (independent; no codex-named file in review/ was opened)
Written 2026-12-03. Sources read: CHARTER.md, RESEARCH.md (incl. claim table), claims/graveyard, PREREG_DIFF.md (E-0035 … E-0100 and window summaries), pilots/P01, pilots/ideas_*.md, PROOF.md (PR-SEL + last ~300 lines), proof/BOUNDARY.md, experiments/ directory states, STATE.yaml.
Utility throughout: U = 100·acc − 0.5·ktok. ΔU values I compute from reported Δacc/Δtok are marked (derived).

---
## 1. Honest assessment against the objective

### 1a. What actually moves the accuracy–tokens frontier (standard no-check setting, measured baselines)
| method | part | evidence | numbers | standing |
|---|---|---|---|---|
| **RESTART** (cap 38k, stop at first submitted, m=2) | A | E-0100 (confirm, fresh Euler s21–26), P01 | +2.65 acc [+1.57, +3.82] for +3.75k tok vs ONE → **ΔU ≈ +0.78 (derived)**; vs ASC-2 −0.78 acc [−2.16, +0.69] at −12.80k tok (ΔU ≈ +5.6, derived) | Only confirm-tier positive. Real but small in U; gain is *entirely* replacement of 138/1020 never-finished first attempts (10% rescued). Non-inferiority to ASC-2 not met. PHP (59.4% @ 23.5k, U 47.6) still has higher U than RESTART (≈46.2) on the paired seed-5 rotation (not a paired test). |
| **GATE-NC / GATE-SHORT** | A | E-0047, C-0058 (stored, audited) | MathConstruct +1.87 acc [+0.89, +2.94] for +1.88k → **ΔU ≈ +0.93**; Euler/OR collapse to ONE | Scoped to one family; τ not refit inside bootstrap; RESTART-MC pilot (+1.78 acc @ +1.12k, ΔU ≈ +1.22) already matches it at fewer tokens. E-0101 (fresh MC RESTART) registered, not run. |
| **SKO proof selection** (one reading + knockout, gpt-oss-120b judge) | P | PROOF.md PR-SEL (pre-loop, untracked) | +2.80 [+0.64, +4.96] over second reading on 300 new OPC problems; 48.3% vs OPC o4-mini knockout 47% on best-of-8 split; low effort 45.0% @ 3.0k | The only NL-proof method with a positive paired CI. Judged against human OPC labels — i.e. already an offline graded benchmark. Never brought into the rloop ledger. |
| **OEIS-TP + DIFF referee** | A | PREREG_DIFF 11-25 | TP − RETRY U +2.22 [+0.66, +3.86] on fresh 309 | Older, pre-loop; relies on running code (arguably setting ii). |
| PROV2 (answer-provenance flag → buy attempt 2) | A | PROV-CONF | acc +3.24 [+1.47, +5.29], **U +0.88 [−0.85, +2.86] not shown** | Accuracy yes, utility no. |
| P-PHP | A | E-0015/16 | ≈ +1 U, MDE ≈ 4.7 U | Underpowered; not a result. |

Bottom line: **after ~100 E-ids, the no-check computation frontier has moved by < 1 U per family** (RESTART +0.8 U Euler, GATE-NC/RESTART +0.9–1.2 U MathConstruct, 0 on OR). The charter's success criterion (§7: beat strongest measured baseline on U, CI excl. 0, two families) is **not met**: against PHP on Euler nothing wins in U; ASC-2 is beaten on tokens only. The largest positive effects in the record are **evaluation fixes** (OEIS definitions +20 pts on 55/309, E-0011; MathConstruct grading AUROC 0.44→0.83, E-0004; OR-Tools INT_MAX environment +5.75), not methods.

Novelty warning on what worked: RESTART ≈ "first-finished" stopping and GATE-SHORT ≈ "prefer shorter chain"; both are close to **short-m@k** in *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813, verified) and to DeepConf's online early termination (arXiv:2508.15260, verified). The sequential/capped variant and the renewal-theory framing may be new, but must be positioned against these and measured against short-m@k directly.

### 1b. Diagnostic noise (no method value, consumed most of the effort)
- E-0035 HEADROOM-3: hindsight oracle gaps (+2.9 to +14.3 U). Correct, but every "oracle" number is an upper bound that no implementable policy approached (best realised ≤ 1.2 U).
- E-0040 DISCORD-2: within-pair rates; only shortness on MC (0.661) survives. Selection-by-signal loses 0.2–4.2 U everywhere.
- E-0042 STRAT-LEDGER: underpowered on Euler and MC; OR imprecise; audit found 12/30 OR top contributions are defective gold → partially grading artefact.
- E-0048–E-0052: failure-partition and logger-composition diagnostics (C-0079 shows the partition test has 6.8% power at realistic settings — a pre-computable result that should have stopped it).
- T03 thread (C-0053, C-0083, C-0084, C-0089–C-0094): nine hypotheses about a "confident shortcut mode" on Euler, all reasoning-only, built on Euler where every trace signal is near chance (0.49–0.53). This is the current active thread and it is diagnostic noise by construction: even a confirmed mechanism caps at the C-0046 bound 100·p(1−p)(2r−1) − c, which E-0040 shows is ≤ 0 on average.
- Theory fits (ZIBB vs BB, adoption mixture, moment-LP, computational distance): all inconclusive or failed calibration.
- Part B: eight hypotheses (C-0071–C-0078), **zero training runs** in the loop. RFT-C/D/R (11-27) happened pre-loop with checker rewards (not no-check).

### 1c. Process failures that cost the most time
1. **Pre-flight withdrawal churn.** Of E-0025 … E-0052, **16 were withdrawn at Codex pre-flight before any row** (E-0025, 27, 28, 30–34, 36–39, 41, 43, 44, 46). The G1-ladder proof line alone consumed 8 registrations (E-0031/33/36/37/38/41/43/44) and closed as infeasible. Each STOP was correct on its own terms; the failure is designing a full prereg before a 10-row dry run.
2. **Stored-row defects discovered late.** E-0040's loader overwrote duplicates, zero-filled missing token counts and collapsed finish reasons (C-0080); stored code cut at 3,000 chars (9.5% Euler rows); output prefix 300 chars (C-0050); no logits stored (E-0042); 43 graded-right MC rows with empty boxed text (E-0035). Every zero-GPU analysis on stored rows inherited these and several S1 loops were spent re-deriving their consequences (C-0050, C-0080, C-0090, C-0092).
3. **S1 loops without a lock.** E-0030/E-0032 say "four S1 iterations without a lock". STATE.yaml progress_history is mostly 0–3 per iteration across 37 iterations; usd_used 115.7, 132M input tokens, while `gpu_h_used: 0.0` (GPU accounting is not wired, so the budget gate is blind).
4. **Grader/gold defects discovered after attribution** (OR 20/40 wrong answers are defects, E-0006; PHP-OR gain shrank to +0.96 acc / no U, E-0026; E-0042 audit). Already in CHARTER §6 but still recurring (C-0094 is again a "grader audit first").
5. **Proof part drift.** Part P was re-scoped to hard NL proofs, but the recorded proof work is Lean/KIT-G (G1/G2 generated families, Goedel-8B: 0/30 single-hole repair, 0/57 NUMHINT, splice/donor/refute gates). None of it addresses NL olympiad proofs; the one NL result (SKO) is outside the ledger.

---
## 2. Related recent work per part
Verified = I found the arXiv page/listing in this review's search. Unverified = cited from memory or from project files only.

**Verified:**
- *Deep Think with Confidence* (DeepConf) — arXiv:2508.15260 (ICLR 2026). Online/offline confidence filtering; up to 84.7% token reduction at AIME-25.
- *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* — arXiv:2505.17813. short-m@k: stop when first m chains finish, vote; shorter chains up to 34.5% more accurate within a question.
- *Answer Convergence as a Signal for Early Stopping in Reasoning* — arXiv:2506.02536.
- *L1: Controlling How Long A Reasoning Model Thinks* — arXiv:2503.04697 (RL with length constraint, LCPO).
- *Learning to Reason without External Rewards* (Intuitor, self-certainty reward) — arXiv:2505.19590 (ICLR 2026).
- *You Need Reasoning to Learn Reasoning: The Limitations of Label-Free RL in Weak Base Models* — arXiv:2511.04902.
- *Reliable Fine-Grained Evaluation of Natural Language Math Proofs* (ProofBench 145 problems / 435 expert-graded solutions; ProofGrader MAE 0.926 on 0–7) — arXiv:2510.13888.
- IMO-Bench (IMO-ProofBench 60 problems; IMO-GradingBench 1,000 human-graded solutions) — arXiv:2511.01846.
- *The Open Proof Corpus* (5,000+ human-judged proofs, 1,000+ problems; 8B judge 88.1%) — arXiv:2506.21621.
- *DeepSeekMath-V2: Towards Self-Verifiable Mathematical Reasoning* — arXiv:2511.22570 (verifier + meta-verification; generator trained to find its own flaws).

**Unverified (from memory / project ledger, not re-checked here):** TTRL arXiv:2504.16084 (listed as verified in RESEARCH.md); Early-stopping Self-Consistency arXiv:2401.10480 (ICLR 2024; ID unconfirmed); Adaptive-Consistency (Aggarwal et al. 2023); Self-Certainty BoN arXiv:2502.18581; S* arXiv:2502.14382; GenSelect arXiv:2511.13027; PHP arXiv:2304.09797; APOLLO arXiv:2505.05758; ThinkPrune / ShorterBetter (arXiv:2504.21370 surfaced in search, not read). **CHARTER §3b cites "arXiv:2603.02203 line" for TTRL-style rewards while §6 cites 2603.02203 for execution-weighted consensus — one of these is wrong; fix the citation.**

### Part A (inference)
- *Strongest baselines to measure:* ONE, ASC-2 / ESC-style stop-at-agreement, PHP, **short-m@k (2505.17813)**, **DeepConf online (2508.15260)** at matched token budgets, self-certainty BoN. Currently short-m@k is not measured at all, and DeepConf only as offline tail-confidence selection (CONF-TAIL), not its online early-stop mode.
- *Solved:* confidence-filtered voting and first-finished/shorter-chain stopping for parallel sampling; answer-convergence early exit.
- *Gaps:* (i) sequential (not parallel) budgets where the second attempt is bought only if needed — RESTART's niche; (ii) settings with tool calls/code where "finish" and truncation states are informative (most prior work is pure CoT); (iii) small-k regime (k = 2–3), where voting is weak and the C-0046 bound binds — prior work operates at k = 16–512.

### Part B (RL)
- *Baselines:* untrained model, RLVR (gold), TTRL majority-vote, Intuitor self-certainty, L1 / length-penalty RL — each with tokens reported.
- *Solved:* length-penalised RL reduces tokens with small accuracy loss (L1 and successors); label-free majority/self-certainty rewards improve pass@1 on strong bases.
- *Gaps:* label-free rewards fail on weak bases (2511.04902) and can amplify wrong modes; nobody has a principled **pre-training screen** that predicts whether a label-free reward will help on a given pool. The project's C-0081 (replicator covariance S(R)/S(GOLD) on stored attempts) is exactly that screen and is the one genuinely distinctive Part-B idea.

### Part P (NL proofs)
- *Baselines:* best-of-n with LLM judge, OPC knockout, ProofGrader-style rubric judge, DeepSeekMath-V2-style self-verification + refinement loop, SKO (ours).
- *Solved:* graded benchmarks and judges exist (ProofBench/ProofGrader, IMO-GradingBench, OPC); self-verification with meta-verification works at frontier scale (DeepSeekMath-V2).
- *Gaps:* (i) **cost** — DeepSeekMath-V2 and judge tournaments spend very many tokens; no work charts accuracy vs fully-charged tokens for proof selection/refinement at small budgets; (ii) judge false-accept rates as a function of proof length/step count are not modelled; (iii) when to stop refining in no-check proofs.

---
## 3. Part P plan

**Direction: budget-optimal proof selection and refinement under a calibrated noisy-judge model ("noisy-channel proof selection").**

*Model.* Proof i has latent validity V_i ∈ {0,1}, prior π_q per problem. A judge call j at effort e returns J ∈ {pass, fail} with problem-independent rates TPR_e = P(J=pass | V=1), FPR_e = P(J=pass | V=0), plus a step-locality term: FPR depends on the number of nontrivial steps L via FPR_e(L) = 1 − (1 − f_e)^{α L} (each step is a chance to miss an error). Repeated judge calls are conditionally dependent with correlation ρ (estimated; the PR-SEL result that a second reading adds little says ρ is large). Generation costs c_g, judging c_j(e). The policy chooses (n generations, judging schedule, stop) to maximise E[V_selected]·100 − 0.5·tokens. With known (TPR, FPR, ρ, π) the optimal adaptive policy is a Bayesian sequential test (posterior log-odds threshold per proof; tournament comparisons as likelihood-ratio updates). Prediction: (a) the optimal number of independent judge reads is 1–2 when ρ ≥ 0.5; (b) the value of an extra generation is inverted-U in π_q exactly as C-0046; (c) pairwise comparison (knockout) beats absolute reads iff the pairwise channel has lower effective noise — testable from OPC labels.
This is non-heuristic (every knob is a fitted channel parameter), unifies Part A's C-0046 with proofs, and directly targets the accuracy–tokens objective.

*Accuracy without a checker during development (offline graded benchmarks, all verified to exist):*
- OPC (arXiv:2506.21621) — binary human labels, 5,000+ proofs; already in nlp_data/proof/opc.
- ProofBench (arXiv:2510.13888) — 145 problems, 435 expert 0–7 grades.
- IMO-GradingBench (arXiv:2511.01846) — 1,000 human-graded solutions; IMO-ProofBench 60 problems.
Use human labels only as the offline evaluation; the judge never sees them (as PR-SEL already did). For new generations, grade with ProofGrader-style rubric judge **calibrated** on ProofBench (report its MAE/false-accept rate as the measurement error, and bound conclusions by it).

*Baselines:* RAND, IND-1, IND-2, OPC knockout, SKO, ProofGrader rubric BoN, a DeepSeekMath-V2-style verify-then-refine loop (one refinement round, same judge), all with fully charged tokens.

*Minimal PoC (zero new generation, ≈ 2–4 GPU-h judging):* on OPC S1/S2test pools already stored, (1) estimate TPR/FPR/ρ per effort level from existing IND-1/IND-2/SKO judge calls on S2dev only; (2) compute the model-optimal sequential policy; (3) evaluate on S2test + a fresh 300-problem OPC split vs SKO and knockout. Kill if the fitted policy is not ≥ SKO's U with CI excluding 0 or if the channel model's predicted accuracy is off by > 3 pts on held-out (model wrong). Second step: same on ProofBench (0–7 scale, threshold ≥ 6) with gpt-oss-120b generations.

Lean stays optional: stop new KIT-G/G1 registrations; they serve the teammate boundary, not the NL-proof objective.

---
## 4. Part A and Part B next steps

### Part A — 3 PoCs
**A-1. RESTART vs short-m@k vs DeepConf-online at matched budgets (renewal framing).** Model: gpt-oss-120b (and 20b for generality), Euler 170 + MathConstruct 276 + AIME, fresh seeds. Prediction (renewal model: value of a restart = P(unfinished)·p_finish·100 − 0.5·E[tokens]): RESTART ≥ short-1@2 on U on Euler, ≈ on MC; DeepConf-online saves tokens only where traces are long. Baselines: ONE, ASC-2, PHP, short-m@k (m=1,k=2/3, sequential and parallel), DeepConf-online. Cost: ~8 GPU-h (reuse E-0100 seeds + E-0101 run). Kill: RESTART − short-m@k ΔU CI upper < 0.5 on both families → RESTART is a known method, report as replication only. **Run E-0101 first; it is already registered.**
**A-2. Pre-payment p-gate (ideas_claude A1).** Cheap prefix (e.g. first 2k tokens finish-likelihood / answer convergence 2506.02536) to estimate p before buying attempt 2, buy only in mid-p. Prediction from C-0046: gain ≈ E[(100 p(1−p)(2r−1) − c)_+] with r=0.66 on MC → ≈ +1.5–2.5 U over GATE-NC. Baselines: GATE-NC, RESTART, ASC-2. Cost ~6 GPU-h. Kill: held-out AUROC of prefix p-estimate for "attempt 2 pays" < 0.6.
**A-3. Combine RESTART + PHP hint on the restart (Euler).** PHP is the strongest Euler baseline (+7.6 acc); RESTART's restart is a fresh attempt. Restart with the first attempt's partial answer as hint only when it submitted nothing. Prediction: acc ≥ PHP − 1 at ≤ 60% of PHP tokens. Baselines: PHP, RESTART, ASC-2. Cost ~6 GPU-h. Kill: U − PHP CI upper < 0.

### Part B — 3 PoCs
**B-1. Replicator-covariance screen (C-0081) before any training.** Zero GPU on stored rows (after fixing the C-0080 loader defects): compute S(R)/S(GOLD) for majority-vote, self-certainty, shortness-residual, RESTART-finish rewards per family. Prediction: shortness residual >0 only on MC (P01: 0.0054 [0.0007, 0.0101]); majority ≈ GOLD on OR, low on Euler. Cost: CPU. Kill: none — it chooses B-2's reward; if all ratios' CIs include 0, Part B pivots to length-RL only.
**B-2. One small RL run validating the screen.** Qwen3-8B (or gpt-oss-20b if trainable), GRPO, MathConstruct family-disjoint split, arms: GOLD, TTRL-majority, shortness-residual reward, L1-style length penalty; 12 GPU-h each cap. Prediction: realised Δacc ordering matches S(R)/S(GOLD) ordering; tokens fall under shortness/L1. Kill: rank correlation between screen and realised Δacc ≤ 0 across the four arms, or reward rises with no held-out accuracy (C-0076).
**B-3. RL of the stop/restart decision (ideas_claude B4) on top of RESTART.** Train only a "submit/continue" behaviour with a label-free VOI reward (finish-state + agreement). Prediction: halve RESTART's 13.5% never-finished rate at ≤ +1k tokens. Baselines: RESTART, L1. Cost ~12 GPU-h. Kill: never-finished rate drop < 3 pts.

---
## 5. Process changes for the loop
1. **Dry-run before prereg.** Every registration runs its scorer on 10 rows (or synthetic fixtures) and Codex pre-flights the *dry-run output*, not the text. Target: pre-flight withdrawals from 16/28 to < 1 in 5.
2. **Fix the stored-row schema once** (unique ids, raw token counts, raw finish reason, full code/output, logprobs) and regenerate one clean fresh panel per family; forbid new analyses on legacy rows with known defects (C-0050, C-0080).
3. **Power gate before registration**, computed from C-0079-style simulation; refuse any test whose MDE > its declared useful effect (would have stopped E-0042 Euler/MC, E-0048, T03).
4. **Method-first quota:** every iteration must contain at least one method-vs-baseline run on the accuracy–tokens frontier; diagnostics are allowed only if they name the method decision they change. Pause T03 now.
5. **Mandatory recent-baseline table per part** (short-m@k, DeepConf-online, ESC, TTRL, Intuitor, L1, OPC knockout, ProofGrader) filled with measured numbers; novelty claims checked against it before confirm tier.
6. **Report Pareto points, not just ΔU,** and always include PHP for Euler.
7. **Wire GPU-h accounting** (gpu_h_used 0.0 is wrong) and track $ per supported claim (currently ≈ $115 / 3 scoped claims).
8. **Bring PR-SEL/SKO into the ledger** as the Part-P calibration baseline, and fix the 2603.02203 citation inconsistency.

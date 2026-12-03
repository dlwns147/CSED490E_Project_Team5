# Merged project plan (2026-12-03): Claude review + Codex review + both cross-reviews

**Objective:** increase or maintain accuracy while reducing tokens for LLM math, both computation and proof. The standard setting is no check. Every result is reported as accuracy, tokens, paired uncertainty and comparison with the strongest measured baseline, including matched-cost mixtures of baselines.

## Where we stand (agreed by both models)

**Part A.**
- RESTART on fresh Euler: +2.65 [+1.57, +3.82] accuracy for +3.75k tokens vs ONE. It is about 47% cheaper than ASC-2 (not 53%), but the 1-point non-inferiority margin was not met.
- GATE-NC on MathConstruct: +1.87 accuracy for +1.88k tokens.
- Close prior work: short-m@k (arXiv:2505.17813) and online DeepConf. Neither has been measured as a baseline yet, so there is **no novelty claim**.

**Part B.** No training run. The measured shortness-reward signal is small: about +0.27 points of accuracy implied. So Part B targets **fewer tokens at stable accuracy**.

**Part P.**
- One natural-language result: SKO, a single self-reading plus a knockout among passed proofs. On 300 new OPC problems it beat a second reading by +2.80 U.
- But it does not beat GenSelect: −1.38 [−3.99, +1.28], neither shown.
- Its cost covers judging stored proofs only, not generating them.
- The rest of the proof work was Lean failure analysis.

## Directions
- **Part P:** (superseded 12-03, see CHARTER §3e: self-judged selection is a check, a comparator only) start from proof selection (SKO / GenSelect), with offline grader calibration on human-graded sets (OPC, ProofBench / ProofGrader, IMO-GradingBench; DeepSeekMath-V2 as the self-verification baseline). Codex's budgeted continue / revise / restart policy comes second, only if a capability screen shows a usable pool of valid proofs. In the standard setting, runtime judging by the answering model itself is allowed; an external grader at runtime is secondary.
- **Part A:** frontier comparisons only, against PHP, short-m@k, online DeepConf, PROV2, GATE-SHORT, ASC / ESC and matched-cost mixtures.
- **Part B:** fresh rollouts on the trained model (Qwen3-8B LoRA, MathConstruct, families disjoint between train and test). Run a reward screen, then small matched updates, then termination-controlled shortness RL against gold RLVR, length-RL (ShorterBetter / L1) and majority reward.

## Top PoCs
| Part | 1 | 2 | 3 |
|---|---|---|---|
| A | E-0101 MathConstruct RESTART confirmation, plus replay of short-m@k / DeepConf on the stored E-0100 and E-0047 rows (0 GPU) | Stop attempt 2 once it can no longer be the shorter one (replay, then fresh) | RESTART with a PHP hint on the restart; then a cheap prefix gate |
| B | Fresh Qwen3-8B reward screen (1–2 GPU-h) | Small matched-budget updates per reward, to test whether the screen predicts real gains | Termination-controlled shortness RL vs baselines |
| P | Selection policy on the stored OPC judge calls, with SKO and GenSelect as baselines (0 GPU) | Grader calibration on ProofBench / IMO-GradingBench | Capability screen (Qwen3-8B vs gpt-oss-120b on hard-proof sets), which decides whether revision-policy RL is feasible |

## Process rules (both models)
1. The unit of progress is one executable accuracy–tokens comparison against the strongest baseline. A diagnostic is admitted only if its result changes a named action.
2. Recovering missing historical data gets one bounded check; otherwise generate fresh, fully logged data.
3. Pilots need valid measurement and bounded cost. Only confirmations need power.
4. Run a 10-row end-to-end dry run before any review.
5. Review findings are severity-classed. Leakage, a wrong estimand, missing costs and invalid evaluation block; mechanism ambiguity blocks only the claim.
6. Never apply a rejected synthesis. Missing costs are never recorded as 0. Charge all generation, discarded drafts and judging.
7. Measure the strongest baseline first. Keep one evidence manifest per run.
8. Thread T03 is paused: it has no actionable intervention. It is not ruled out.

The strongest merged plan is **completion-aware inference for A, small actual training updates for B, and offline-trained proof revision for P**. Claude adds valuable baseline coverage, but its proposed Part P headline conflicts with the current no-check charter. Both reviews missed a decisive existing proof-selection comparison.

1. **Where Claude is wrong or overclaiming**

- **SKO is not the established utility winner.** Its reported **+2.80 CI is utility, not accuracy**. More importantly, the later GenSelect comparison gives **U=49.68 versus SKO’s 48.30**, with SKO−GenSelect **−1.38 [−3.99, +1.28]**. Neither superiority is established; beating SKO alone is insufficient. These costs cover judging stored candidates, not end-to-end proof generation. [PR-SEL6](~/SJ/POSTECH/nlp/host/PROOF.md:305), [PR-SEL8](~/SJ/POSTECH/nlp/host/PROOF.md:446)
- **RESTART’s failure count is misread.** There were **242 unfinished first attempts**: 104 subsequently completed and 138 never completed. Thus 10.2% of all rotations gained completion, or 43.0% of initially unfinished attempts—not necessarily correctness. [E-0100](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2988)
- **T03 is not mathematically ruled out.** Negative average selector value does not exclude useful conditional gates. C-0046 explicitly restricts its assumptions and says difficulty-only bounds cannot exclude trace-based gates. Pause T03 for lack of an actionable intervention, not an impossibility claim. [C-0046](~/SJ/POSTECH/nlp/host/rloop/knowledge/claims.jsonl:46)
- **The noisy-judge model does not establish its claimed optimal policy.** TPR/FPR plus pairwise correlation do not specify the joint likelihood of repeated judgments. The proposed length-dependent FPR is an assumption, and “ρ≥0.5 implies 1–2 optimal reads” does not follow without costs and a full observation model.
- **The covariance screen is a hypothesis, not a validated training predictor.** Distributional reweighting need not predict shared-parameter GRPO updates. “Nobody has such a screen” also exceeds the evidence supplied. [C-0081](~/SJ/POSTECH/nlp/host/rloop/knowledge/claims.jsonl:73)

2. **What Claude adds—and what I must correct**

Claude usefully identifies **short-m@k as a direct comparator**, restores the **OPC/SKO natural-language proof evidence**, and proposes reusing stored judge calls before expensive generation.

My review understated existing NL proof-selection evidence and also missed GenSelect. More seriously, **both reviews invoke obsolete teammate boundaries**: the current charter explicitly removes them. My proposal remains defensible on research merit, not ownership restrictions. [Current scope](~/SJ/POSTECH/nlp/host/rloop/CHARTER.md:12)

3. **Disagreements and the cheapest resolution**

| Disagreement | Cheapest resolving action |
|---|---|
| Online noisy-judge selection versus grader-free proof generation | Apply charter §3a: external runtime judging is secondary. Use judge calibration offline; deploy a generator-only policy. |
| SKO as the proof anchor versus my omission of proof selection | Import PR-SEL6–9 into the evidence table; include GenSelect. No new GPU work. |
| Covariance screen versus actual-update validation | Compute fresh covariance on the intended training model, then run a few KL-matched updates with shuffled-reward controls. |
| Prefix gate/PHP-restart versus shorter-selector stopping/cross-trace scoring | First replay exact shorter-selector savings; inspect whether unfinished traces contain usable PHP hints. Pilot only the remaining executable candidates. |
| Power-gate every experiment versus allow bounded exploratory pilots | Require valid measurement for every pilot; require adequate power for confirmation. Do not demand confirmation-level precision from feasibility tests. |
| T03 is impossible versus merely unproductive | Require one concrete policy decision and a bounded test; otherwise archive it without a universal negative claim. |

4. **Merged recommendation**

**Part P direction:** combine Claude’s offline judge calibration with my **budget-conditioned continue/revise/restart policy**, trained on complete-proof outcomes. Keep runtime judging as a separately labeled comparator. This fits the charter and targets generation cost rather than only selection among already-generated proofs. [No-check requirement](~/SJ/POSTECH/nlp/host/rloop/CHARTER.md:41)

**Top three PoCs per part, in order:**

| Part | 1 | 2 | 3 |
|---|---|---|---|
| **A** | Fresh MathConstruct RESTART confirmation plus matched-budget Euler comparison against PHP, short-m@k and online DeepConf. | Replay, then validate early termination when attempt 2 can no longer win the fixed shorter-answer selector. | Small prefix-gated restart pilot; judge fully charged held-out ΔU, not AUROC alone. |
| **B** | Fresh reward screen followed immediately by small KL-matched updates; test whether covariance predicts actual improvement. | Termination-controlled residual-shortness RL against raw shortness and length-RL controls. | Answer-distribution-constrained shortening, only if answer classes are estimable; stop if malformed outputs or accuracy loss increase. |
| **P** | Reconcile OPC results and audit evaluator reliability; establish valid-proof yield on a small hard-proof panel. | Matched continue/revise/restart branches from the same drafts; test complete-proof action-value separation. | Small counterfactual-policy training run versus correct-proof SFT and outcome RL; evaluate without runtime graders. |

**Baseline bank**

- **A:** ONE at several caps, RESTART, PHP, PROV2, GATE-SHORT, fixed SC/ASC/ESC, short-m@k, online DeepConf; matched-cost randomized mixtures.
- **B:** untrained, gold RLVR, gold length-RL, raw/residual shortness, majority reward; Intuitor/EMPO for confirmation.
- **P:** capable one-shot model at several caps, same-model refinement, correct-proof SFT, outcome RL. Secondary selector bank: RAND, IND-1/2, knockout, **GenSelect**, SKO, rubric BoN.

**Process rules:** executable dry-run before review; one immutable evidence/cost manifest; development-only tuning and problem-level uncertainty; pilots separated from powered confirmation; every diagnostic tied to a decision; strongest baseline measured early; all generation, discarded drafts and judging charged; no novelty or equivalence claims from inconclusive comparisons.

Read-only review completed; no files changed.
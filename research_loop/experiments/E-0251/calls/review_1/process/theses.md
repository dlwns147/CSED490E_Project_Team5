# Theses — the project's directions (process/theses.md; PI; at most 4 active)

A thesis is the field-level question a paper would answer, not a topic. Every adopted claim names the thesis it moves
(PROCESS.md step 1); a claim that moves none is not adopted. Opening, retiring or replacing a thesis is a
decisions.jsonl row for the user (it does not block work on the other theses). Retired theses move to the bottom.
Drafted 2026-12-06 by the PI from the records; awaiting the user's confirmation (decisions.jsonl D-theses).

## T-1 · Where should inference compute go: free execution checks vs more thinking · active · opened 2026-12-06
- Question: when a cheap answer can be checked for free (execution, agreement of two views), is it better to spend
  tokens on thinking only after a visible failure than on always thinking or difficulty-based allocation?
- Competing accounts: ours (error-mechanism allocation: missing fact first, think on failure) vs compute-optimal
  difficulty allocation (Snell et al., ICLR 2025) and learned mode switches (AdaptThink, Thinkless).
- Strongest prior result: cascades between models (MoT cascade ICLR 2024, AutoMix NeurIPS 2024); none compares with
  thinking given the same fact at matched tokens.
- Contribution if resolved: a cost law for when checking beats thinking, set by the check's false-pass rate.
- Evidence so far: 10-11 month FINDINGS (U1, HO-TF2, HO-SB); E-0212 (restarts lose to continuation); E-0222 (does not
  transfer to Lean proving with a general 20B model: specialist prover dominates).
- Retire when: a fair same-fact comparison shows no regime where the check-gated policy dominates.

## T-2 · Can the answer-time check be moved into training · active · opened 2026-12-06
- Question: does RL with the free check as the only reward train the cheap step as well as gold labels, and does
  training absorb the check's answer-time value?
- Competing accounts: ours (check reward ~ gold, beats majority; value absorbed) vs TTRL (majority pseudo-labels) and
  self-reward collapse results (2505.21444, Co-rewarding).
- Strongest prior result: RLVR with gold / solver rewards (SIRL, EVOM); label-free majority RL (TTRL).
- Contribution if resolved: label-free training of cheap solvers with a measured inference-to-training cost shift.
- Evidence so far: GRLLF / GRLV / GCLF (puzzles), DT-14 (fact absorbed), E-0206 (+5.8, audit fail), E-0223 (hold: +8.4 pt
  PREF over SFT on expanded panel, +3.7 on E-0206 families), E-0225 (KILL: CHECK-RL -1.9 pt vs base, GOLD-RL +0.3, no
  absorption; RL flat whatever the reward at this dose), E-0214 (dual agreement = explicit restatement; hold).
- Retire when: E-0225 shows CHECK-RL no better than majority and no absorption on math.

## T-3 · LLM + verifier in the loop vs LLM alone for formal proofs on a fixed base · active · opened 2026-12-06
- Question: on a fixed definitional base (the teammate's Konig route: Basic.lean + Finset.Card + 15 rules), does a
  verifier in the loop (search / Lean at every step, LLM only translates or proposes steps) prove more of a fixed
  lemma set per unit cost than LLM-only whole-proof writing, and than a specialist prover?
- Competing accounts: verifier-in-the-loop (LeanDojo / ReProver best-first; neuro-symbolic translation + engine)
  vs whole-proof generation (DeepSeek-Prover-V2, Goedel-Prover-V2).
- Strongest prior result: Goedel-Prover-V2 / DeepSeek-Prover-V2 on miniF2F (whole proofs); E-0222: Goedel-8B 73% at
  17k vs gpt-oss-20b 27% at 54k on miniF2F valid-60.
- Contribution if resolved: when step-wise verification pays over whole-proof sampling, in (count, cost).
- Evidence so far: E-0218 / E-0219 (expressivity), E-0220 (5/16, library-tainted), E-0226 (KILL end-to-end 2/16 all arms; given statements: LLM-only 5/16 @311k vs verifier-in-loop 4/16 @446k,
  GPU ~461 vs ~238 s); E-0229 KILL (teammate route + small-model refutation gate: detection 11/17 with 0 false
  rejections, recovery 0, SEM 9/36 = FRESH 9/36 at +81k tokens; Qwen3-4B cannot produce a faithful retry)
- Retire when: E-0226 shows no route difference at matched cost on the 16 lemmas.

## Retired

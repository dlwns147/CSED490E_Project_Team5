# RESEARCH.md — POSTECH NLP (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-15 19:2x KST (kit 6a7dc1f)

## Now
- 19:4x G-25 (user: what rounds 3-7 still miss and how to fix it): analysis E-0282 p1; batch 261215-1533-40UV closed with 0 adoptions: K1 source-derived domains (E-0284) 0 fixable rows; K2 solver certificates (E-0285) < 15% reach; K3 real-API decoding (E-0283 p2) +0.35 pt vs hull on q4b optc / LogiOR -> all retired. Residual = formulation errors (missing constraints, coefficients) that thinking mode partly fixes. -> batch scouts/261215-1945-Mw2G (formulation; claude=literature, codex=observations): K1 plain-Python semantics + deterministic search vs solver code (claude), K2 joint source binding of coefficients (codex) -> pre-gate attacks queued (codex attack done; claude attack started 22:2x after kit a19a7ff slot fix, ~2 h lost in slot wait) -> answers, gates, apply. Reply owed: K3 result + batch close.
- Fact-checked re-solving per cell is settled (E-0273/E-0278/E-0281, audited): multi-repair reference FACT-7 q4b OptiBench, FACT-5 q4b MAMO and q8b optc, FACT-3 in the other 12 cells.
- Kit a19a7ff. gs07 4-7 + Slurm. Open decisions: D-disk, D-labels, D-contrib, D-cap, D-team12.

## Standing
- Idea 1 (OR program synthesis, small models): failure causes E-0238 (tool-fixable share of wrong answers 1.7B 0.92 > 4B 0.79 >
  8B 0.75 > 32B 0.55); FB contains the fix target (E-0241: 8B MAMO 76% vs stderr 1%), but the model uses it weakly.
  E-0239: FB-1 > SD-1 on OptiBench +3.1, MAMO +6.7, BWOR +1.6; vs SYM-C-1 only MAMO +2.6 (names explain OptiBench).
- A (computation): no method above the frontier yet (E-0212, E-0159, E-0185, E-0190).
- P formal: E-0220 direct Lean statements 5/16 vs 2/16 (hold); E-0211 veto ties lean-first-4; proving is the limit.
- B (RL): killed / infeasible on current panels (E-0147, E-0193).

## Queue
- D-129 (admin): before the next Slurm submission, the experiment's executor routes --output/--error and job files to /local-data on the node and copies back at the end (site_notes); the shared poc/slurm/job.sh path is checked in that call.
- Ready buffer (kit 07bcaee): empty — no gated First test waiting; fill with prepare-only calls after batch Mw2G's gate.
- Older, not active: closing tables for E-0239/0242/0243/0244 (no slides here, D-098); line-level edit repair (E-0241,
  not approved); Lean missing-fact retrieval (E-0220).

## Recent
- 12-15 batch 40UV (G-25): K1 (E-0284) and K2 (E-0285) retired at step 0; K3 at step 1 (E-0283 p2).
- 12-15 E-0282 p1: residual after 5 rounds mostly silent wrong (46-100%); NBS accepted 17-51%; THINK solves 8-55% of misses.
- 12-15 E-0281 done, audit pass: rounds 6-7 promote FACT-7 only in q4b OptiBench (+2.48 [+1.32,+3.80]); 0..+1.6 pt elsewhere.
- 12-15 E-0278 done, audit pass: FACT-5 - FACT-3 >= 2 pt only q8b optc (+2.86 [+1.30,+4.95]); FACT-3 elsewhere (q4b/q8b bwor, logior, optc +0.8..+1.5; goss 0..+0.5).
- 12-15 E-0279 HOLD (feasibility): NED-Tree vs native routes, q8b n=6: N 3/6 @3.9k, T 1/6 @14k, THINK 1/6 @11.5k; T invalid (accept 50%).
- 12-15 E-0277 corrected-key re-score: no registered decision changed.
- 12-15 E-0273 done, audit pass (D-120 baseline): FACT-5 - FACT-3 q4b MAMO +4.37, OptiBench +3.80 (-> FACT-5 reference); q8b MAMO +1.58, OptiBench +0.83 (-> FACT-3).
- 12-15 K2 (native SCIP lowering of nonlinear IR): dev go (E-0274 p1: 8/18 vs fallback 0/18), confirmatory E-0275/E-0276 ended at the review round cap, not run; C-0390 parked.
- 12-15 E-0269 retired: one-edit repair reaches gold in 2/14 finite-wrong q8b MAMO units; oracle -12.1 pt vs hull.
- 12-15 E-0267 abandoned (dev only): spec-first no-think <= CHEAP on Qwen MAMO; spec right in 11/26 THINK-fixed units but code does not implement it; API-style errors. E-0266 p4-p9: THINK fixes = correct first formulation early in reasoning.
- 12-14 E-0266 infeasible at p1 (not audited): executable check + 1 retry on small Qwen: false flags 46-82%, retry recovery 1/18 -> WIN unreachable (bound +0.6 pt q4b MAMO).
- 12-14 E-0265 infeasible (p1, not audited): stored-row NBS -> THINK replay cannot reach the 3 pt MDE in any cell (goss MAMO: MDE 2.3 but ceiling 1.6). Dev-only: Qwen below FB-1>T frontier, goss +2..+7 pt.
- 12-13 E-0264 done, audit pass: Qwen3-4B MAMO FACT-1 - FRAME-1 +17.92 pt [Holm +14.10,+21.82] WIN (diagnostic block on missing-member failures; facts' truth not isolated); Qwen3-8B MAMO +6.02 [+0.93,+11.22] HOLD; no OptiBench / cross-model claim (8B OptiBench FACT < FRAME -8.5). C-0385.
- E-0244 HOLD (audit pass): FB-1 no effect on gemma-3-4b / Phi-4-mini / Llama-3.1-8B (0/15 cells; 13 futile). Claim scope: Qwen3 4B/8B MAMO.
- E-0242 HOLD (audit pass): no FB-1 effect on granite-4.1-8b / Nemotron-3-Nano-4B; granite fixes API errors from stderr alone.
- E-0243 PROMOTE (audit pass, fix1 kept verdict): FB-1>T wins 4B / 8B MAMO (8B 81.3% @3.0k vs THINK 78.5% @8.0k).
- E-0239 PROMOTE (blind audit pass): FB-1 wins MAMO only (+2.30 [+1.64,+3.25]; 4B +2.2, 8B +5.0); futile OptiBench/LogiOR/optc; C-0383.

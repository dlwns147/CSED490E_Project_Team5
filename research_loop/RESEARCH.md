# RESEARCH.md — POSTECH NLP (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-15 12:2x KST (kit 1e47c3f)

## Now
- 16:0x G-25 (user: analyse what rounds 3-7 still miss, propose fixes, run the process): E-0282 p1 probed -> batch scouts/261215-1533-40UV, all 3 candidates to First test step 0 (CPU, stored rows, pre-set go/retire): K1 source-derived domains -> E-0284 p1 RETIRED (0 fixable rows; ub 2.3/7.2 < 8); K2 solver certificate for NBS -> E-0285 p1 RETIRED (first-attempt NBS < 15% everywhere; E-0262 pilot gains <= 0); K3 whitelist decoding -> E-0283 p1: rule met only at q4b optc 6.25% (24/384; logior 4.35%, others < 2.7%; < 6% everywhere after FACT-7) -> p2 step 1: jobs 1790805/06 failed at vLLM start (logits processor FQCN) -> mask fixed and checked (wlcheck3/4: 17 masked steps); -r2 jobs failed in smoke (missing module e0232_build) -> exec_p2fix2 running (import check, row-writing smoke, resubmit -r3) -> on both ends: bash experiments/E-0283/code/p2/finish_p2.sh, apply the rule; q4b optc + logior (WL, VR, FRESH + stored hull; go only if WL >= hull + 2 and WL - VR >= 1.5). K1/K2 via value split re-gate (both valuable, test objections). Reply owed: probe results.
- Batch 261215-1114-okjS closed: K1 PARK check E-0280 -> C-0391 parked (dev NATIVE-first 76.9% vs FACT-5 69.2%, n=26, not resolvable at 377); K2 First test E-0279 p1 -> HOLD (NED-Tree release expired, re-implementation accepted 3/6 < 70%: feasibility finding; n=6 only).
- Kit 1e47c3f (12-15). gs07 4-7 + Slurm. Reply owed: none (E-0279 status in the next reply).
- Final state for write-up (per task x model; outcomes.jsonl): E-0258 HOLD (FACT wins Qwen3-4B / 8B MAMO; ~SD elsewhere at 20-40% fewer tokens); E-0273 FACT-5 reference q4b MAMO/OptiBench, FACT-3 q8b.
- Open decisions: D-disk, D-labels, D-contrib, D-cap, D-team12.

## Standing
- Idea 1 (OR program synthesis, small models): failure causes E-0238 (tool-fixable share of wrong answers 1.7B 0.92 > 4B 0.79 >
  8B 0.75 > 32B 0.55); FB contains the fix target (E-0241: 8B MAMO 76% vs stderr 1%), but the model uses it weakly.
  E-0239: FB-1 > SD-1 on OptiBench +3.1, MAMO +6.7, BWOR +1.6; vs SYM-C-1 only MAMO +2.6 (names explain OptiBench).
- A (computation): no method above the frontier yet (E-0212, E-0159, E-0185, E-0190).
- P formal: E-0220 direct Lean statements 5/16 vs 2/16 (hold); E-0211 veto ties lean-first-4; proving is the limit.
- B (RL): killed / infeasible on current panels (E-0147, E-0193).

## Queue
- Older, not active: closing tables for E-0239/0242/0243/0244 (no slides here, D-098); line-level edit repair (E-0241,
  not approved); Lean missing-fact retrieval (E-0220).

## Recent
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

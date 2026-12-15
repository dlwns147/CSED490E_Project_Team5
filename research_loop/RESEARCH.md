# RESEARCH.md — POSTECH NLP (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-15 05:1x KST (kit ca72b0d)

## Now
- 12-15 D-111/G-24: batch 261215-0410-IRlw closed, no locked test: K1 retired (records), K2 ended at the review round cap (E-0276 review: cascade estimand, claim scope, solver envelope; C-0390 parked, not refuted). Lead for the next batch: K2 redesigned (cascade outcome estimand, common solver envelope, routing-only claim; dev 8/18 vs 0/18). Key check: 75/202 E-0267 OptiBench IDs are outside the corrected-key keep list and score far lower (E-0273 FACT-3 20-24% vs 37-57%); E-0273 decisions hold on kept IDs; earlier OptiBench absolute levels include them. Next: no experiment active; asked the user whether to start a new batch (leads: K2 redesign on corrected-key OptiBench; keep-list audit of earlier OptiBench verdicts). E-0273 closed (audit pass): multi-repair reference = FACT-5 for q4b (MAMO, OptiBench), FACT-3 for q8b. Reply owed: Korean status.
- Kit ca72b0d (12-15). gs07 is the working site.
  Gap: process/site_status.sh checks only storage, so `watch.py --lanes` says "all our lanes busy" even with gs07 GPUs 0-7 free;
  add a gs07 GPU line (executor, small) before the next GPU experiment.
- Final state for write-up (per task x model; outcomes.jsonl): E-0258 HOLD (FACT wins Qwen3-4B / 8B MAMO; ~SD elsewhere at 20-40%
  fewer tokens; DAG++ ~ CHEAP; gpt-oss THINK medium = baseline); information effect FACT-k - FRESH-k positive on Qwen MAMO /
  OptiBench, ~0 on gpt-oss; E-0259 facts-in-THINK: 1 WIN (q4b OptiBench), costly; E-0260 THINK gains mostly API correctness;
  E-0261 keep FACT selection; EvoR = closest related work (no direct comparison).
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

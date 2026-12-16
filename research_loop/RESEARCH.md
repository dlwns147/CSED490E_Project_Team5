# RESEARCH.md — POSTECH NLP (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-16 02:1x KST (kit a19a7ff)

## Now
- G-25 (units still wrong after FACT 3-7). Chain today: B2fV (E-0292 thinking-mode write retired) and 7eKY closed, 0 adoptions;
  D-g25-det -> E-0293 p1: DET-first+FACT-1 is the incumbent only on Qwen MAMO; FACT stays or unresolved elsewhere (DET
  compile failures on BWOR / LogiOR / optc). p2 (stored rows) + both readings: cheap opportunity left in 3 cells:
  silent wrong numbers q8b BWOR (7.3 pt) and goss optc (7.8 pt); accepted NBS q8b optc (4.7 pt); 3-15 units each.
- Batch svul closed 13:2x: C-0392 (binding+dependents regeneration, goss optc) retired by its PARK census E-0295
  (+1.57 lower bound <= +2); E-0294 IIS facts for accepted NBS retired at step 0 on q8b / goss optc (scale verdict:
  q8b ceiling +15.3 after FACT-5, IIS 71%, half-width 1.5-2.7 at 128 problems). Readings agree. E-0293/0294/0295 closed.
- Batch RSPo closed 14:3x: E-0296 (solver-status cue for accepted NBS) q8b retired at step 0 (scale), goss in between
  (9 starts, no status effect); a single blind re-solve on NBS adds +3-4 pt over FACT-3 on goss optc dev (on the envelope).
- D-g25-scale OPEN (user): hard-task cells (82-128 problems) cannot resolve one-repair gains of 2-3 pt; options (a) close
  G-25 add-ons there, (b) larger panel, (c) NBS re-solve as a pipeline fix, (d) >= 5 pt margin. No new G-25 batch until
  decided. Lanes idle (no ready first test; no filler).
- Reply owed: G-25 status + D-g25-scale question (14:3x).
- FACT reference per cell: FACT-7 q4b OptiBench; FACT-5 q4b MAMO, q8b optc; FACT-3 other 12.
- Kit c7be23f (wake by Monitor). gs07 4-7 + Slurm (all free). Open decisions: D-disk, D-labels, D-contrib, D-cap, D-team12.

## Standing
- Idea 1 (OR program synthesis, small models): failure causes E-0238 (tool-fixable share of wrong answers 1.7B 0.92 > 4B 0.79 >
  8B 0.75 > 32B 0.55); FB contains the fix target (E-0241: 8B MAMO 76% vs stderr 1%), but the model uses it weakly.
  E-0239: FB-1 > SD-1 on OptiBench +3.1, MAMO +6.7, BWOR +1.6; vs SYM-C-1 only MAMO +2.6 (names explain OptiBench).
- A (computation): no method above the frontier yet (E-0212, E-0159, E-0185, E-0190).
- P formal: E-0220 direct Lean statements 5/16 vs 2/16 (hold); E-0211 veto ties lean-first-4; proving is the limit.
- B (RL): killed / infeasible on current panels (E-0147, E-0193).

## Queue
- Ready buffer: empty (batch svul scouting).
- Older, not active: closing tables for E-0239/0242/0243/0244 (no slides here, D-098); line-level edit repair (E-0241,
  not approved); Lean missing-fact retrieval (E-0220).

## Recent
- 12-16 E-0293 p1/p2: DET measured on 11 new cells (incumbent only on Qwen MAMO); G-25 narrowed to 3 cells.
- 12-16 batch 7eKY: 0 adoptions (K1 dropped against DET).
- 12-16 E-0292 p2 (batch B2fV K1): early thinking-mode activation write retired on q8b MAMO dev; batch B2fV 0 adoptions.
- 12-16 E-0290 (batch PypB K2): name-free fact display retired on q4b MAMO; batch PypB 0 adoptions.
- 12-16 E-0288 p1 (batch Cou3 K2): released class hints in between (= same-length generic checklist); batch Cou3 0 adoptions.
- 12-16 E-0289 p1 (batch Cou3 K1): activation-link compilation retired on q8b MAMO (0 of 15 DET misses involve a link).
- 12-16 E-0287 p1 (batch Mw2G K2): joint coefficient binding retired (U 2.3 < 3 pp; 24 of 34 DET misses structurally broken).
- 12-15 E-0286 p1 (batch Mw2G K1): plain-Python predicate + search in between (0/6 Go, below hull in 5 cells; executed answers almost all silent wrong).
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
- 12-13 E-0264 done, audit pass: Qwen3-4B MAMO FACT-1 - FRAME-1 +17.92 pt [Holm +14.10,+21.82] WIN (diagnostic block on missing-member failures; facts' truth not isolated); Qwen3-8B MAMO +6.02 [+0.93,+11.22] HOLD; no OptiBench / cross-model claim (8B OptiBench FACT < FRAME -8.5). C-0385.

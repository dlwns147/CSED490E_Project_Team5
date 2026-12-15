# RESEARCH.md — POSTECH NLP (PI state page; rewritten, not appended; <= 5 KB)

Updated: 2026-12-16 02:1x KST (kit a19a7ff)

## Now
- reading G25-chain (PI, before Codex): shows each of 7 cheap add-ons reaches < 3 pp on dev / stored rows (ceilings 0-2.3 pp, or below hull); residual heterogeneous; only THINK fixes many / next: close G-25 as spent, D4. Fixed untested (PI view): seed 1 dev only; q4b/q8b MAMO-heavy; one repair per method; no combination of add-ons tested. Codex reading running (process/readings/G25-chain).
- G-25 spent (02:1x): 3 batches, 7 cheap add-ons all retired / in between (E-0283..E-0289; last: E-0288 released class hints = generic checklist, E-0289 activation links 0/15 misses). Residual = heterogeneous reading / structure errors; only THINK fixes many. Decision row D-g25-spent (open; PI default: close G-25 with this result, move on). Reply owed: this result.
- Moved component (spent-search rule): D4 API-exposure evidence on stored rows -> batch scouts/261216-0212-PypB scouts done 02:19: K1 does naming the invalid symbol in the fact cause its reuse (codex), K2 why facts are ignored: missing knowledge vs look-alike prior vs priming (claude) -> attacks done 02:22 (K1: FRESH baseline + production-wording arm missing; K2: priming WIN can come from the valid name gaining, not the invalid one) -> answers 02:35 (K1 + FRESH baseline, production wording; K2 now a method contest FACT vs placeholder vs BAN + 0-token PATCH) -> gates 02:59: K1 not adopted (claude regate: repair settled, not D4 evidence); K2 First test E-0290 p1 step 0 (headroom e x rho + 0-token PATCH on stored FACT-1 rows, CPU) running.
- FACT reference per cell settled (E-0273/0278/0281, audited): FACT-7 q4b OptiBench; FACT-5 q4b MAMO, q8b optc; FACT-3 other 12.
- Kit bb03733. gs07 4-7 + Slurm. Open decisions: D-disk, D-labels, D-contrib, D-cap, D-team12.

## Standing
- Idea 1 (OR program synthesis, small models): failure causes E-0238 (tool-fixable share of wrong answers 1.7B 0.92 > 4B 0.79 >
  8B 0.75 > 32B 0.55); FB contains the fix target (E-0241: 8B MAMO 76% vs stderr 1%), but the model uses it weakly.
  E-0239: FB-1 > SD-1 on OptiBench +3.1, MAMO +6.7, BWOR +1.6; vs SYM-C-1 only MAMO +2.6 (names explain OptiBench).
- A (computation): no method above the frontier yet (E-0212, E-0159, E-0185, E-0190).
- P formal: E-0220 direct Lean statements 5/16 vs 2/16 (hold); E-0211 veto ties lean-first-4; proving is the limit.
- B (RL): killed / infeasible on current panels (E-0147, E-0193).

## Queue
- Ready buffer: empty (no gated First test waiting; E-0287 PARK check runs).
- Older, not active: closing tables for E-0239/0242/0243/0244 (no slides here, D-098); line-level edit repair (E-0241,
  not approved); Lean missing-fact retrieval (E-0220).

## Recent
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
- E-0243 PROMOTE (audit pass, fix1 kept verdict): FB-1>T wins 4B / 8B MAMO (8B 81.3% @3.0k vs THINK 78.5% @8.0k).
- E-0239 PROMOTE (blind audit pass): FB-1 wins MAMO only (+2.30 [+1.64,+3.25]; 4B +2.2, 8B +5.0); futile OptiBench/LogiOR/optc; C-0383.

# rloop — history

Updated 2026-12-16 14:28 by `scripts/history.py` from the records (no model call). Current state: [RESEARCH.md](RESEARCH.md). Engine-era history (before session mode): [archive/engine/HISTORY.md](archive/engine/HISTORY.md).

Experiments 248 · closed 65 (? 1, abandoned 7, diagnostic 1, done 4, done (FRESH-k control added) 1, done (descriptive) 7, done (gate pass) 1, done (partial: q4b bwor/logior/optc seed 3 parked) 1, drop 5, hold 23, infeasible 2, kill 7, promote 3, retired (q8b) / in between (q4b) 1, stopped (implementation decision: keep FACT) 1) · running jobs 0 · measured GPU-h 662.1 · claims 380 · graveyard 74 · open decisions 8

## Decisions (newest first)

| Date | Experiment | Outcome | Computed / auditor | Note |
|---|---|---|---|---|
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
| 2026-12-15T15:55 | [E-0281](experiments/E-0281/) | **done** | per cell:… / promote (… | Rounds 6-7 add 0..+1.6 pt except q4b OptiBench +2.48 [+1.32,+3.80] (15/606 problem-seeds). Caveat: smoke-to-full generation source identity unverified; 3 fewer… |
| 2026-12-15T12:40 | [E-0278](experiments/E-0278/) | **done** | per cell:… / same | Rounds 4-5 add <= +1.45 pt in q4b/q8b bwor, logior, optc and goss all tasks; only q8b optc +2.86 [+1.30,+4.95]. Qwen accuracy on bwor/logior/optc stays 7-17% w… |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** | hold (des… / hold |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
|  | [E-0271](experiments/E-0271/) | **retired (q8…** |  /  |  |
|  | [None](experiments/None/) | **** |  /  |  |
| 2026-12-15T02:3x | [E-0267](experiments/E-0267/) | **abandoned** |  /  | Dev only (seed 1): SPEC (spec then code, no thinking) <= CHEAP on Qwen MAMO (q4b 17.6 vs 19.1, q8b 38.2 vs 43.5), breaks CHEAP-right 18/25, 28/57; fixes CHEAP … |
| 2026-12-14T20:40 | [E-0266](experiments/E-0266/) | **infeasible** |  /  | Executable assignment check + one fresh retry on small Qwen (dev IDs): flags catch 30-58% of silent wrong but also 46-82% of correct runs on MAMO; named retry … |
| 2026-12-14T19:05 | [E-0265](experiments/E-0265/) | **infeasible** |  /  | NBS -> THINK replay underpowered on stored rows: MDE < 3 pt only goss MAMO (ceiling 1.59 pt). Dev-only descriptive gain vs no-signal frontier: Qwen mostly nega… |
| 2026-12-13T10:55 | [E-0264](experiments/E-0264/) | **done** | q4b WIN /… / hold (q4b… | Frame control: FACT-1 vs FRAME-1 (solver + contract lines, no facts). q4b MAMO mechanism +17.9 pt [Holm +14.1,+21.8] WIN, FRAME~FRESH (+0.7): gain is the diagn… |
|  | [None](experiments/None/) | **closed_not_…** |  /  |  |
|  | [None](experiments/None/) | **closed_not_…** |  /  |  |
| 2026-12-08T22:22 | [E-0260](experiments/E-0260/) | **done (descr…** |  /  | Qwen3-8B 100 problems: THINK new solves 36, 21 were CHEAP crashes, 23 same library; runtime errors 58%->25%; thinking tokens (keyword labels): formulate 21%, A… |
| 2026-12-08T22:22 | [E-0258](experiments/E-0258/) | **done (FRESH…** | hold /  | Information effect FACT-k minus FRESH-k (same trigger/rounds/seeds, no facts), task-level pt [95%]: q4b MAMO +10.8/+14.8/+14.8, OptiBench +4.8/+5.8/+6.3, optc … |
| 2026-12-08T22:22 | [E-0259](experiments/E-0259/) | **done (parti…** |  /  | Facts injected into the same THINK stream after a failing program block (almost all after </think>): WIN only q4b OptiBench (+6.6pt vs hull: 39.8% @17.7k vs TH… |
| 2026-12-08T08:04 | [E-0261](experiments/E-0261/) | **stopped (im…** |  /  | FACT-v3 (public / documented / role-matched replacements) vs E-0258 FACT on Qwen3-4B/8B: no cell better; q4b MAMO -2.7pt (FUTILE); suggested-member uptake q4b … |
| 2026-12-08T07:28 | [E-0258](experiments/E-0258/) | **done** | hold /  | FACT (verified signatures / accepted forms / doc line, no failed code, up to 3 rounds) vs CHEAP, THINK, SD-1..3, DAG++ on Qwen3-4B, Qwen3-8B, gpt-oss-20b, Nemo… |
| 2026-12-08T05:05 | [E-0237](experiments/E-0237/) | **done (descr…** |  /  | Text-only (no code) solving vs code arms, Qwen3-1.7B/4B/8B x 5 tasks, 3 seeds. E.g. OptiBench: Qwen3-4B NL-CHEAP 33.0% @2.1k vs code CHEAP 12.9% @0.8k, NL-THIN… |
| 2026-12-08T02:14 | [E-0257](experiments/E-0257/) | **abandoned** |  /  | Stopped by D-090 (no up-front card) after calibration + smoke; card built? see report. Rows kept. |
| 2026-12-08T01:07 | [E-0256](experiments/E-0256/) | **abandoned** |  /  | Stopped by D-088 (specialist models out of scope: training-free story). stopped before full lanes (smokes only). |
| 2026-12-08T01:07 | [E-0254](experiments/E-0254/) | **abandoned** |  /  | Stopped by D-088 (specialist models out of scope: training-free story). OptMATH draws partial (k<=3 rev 3); SIRL/ORLM not run. Early: fact re-solve fixes 0-12%… |
| 2026-12-08T01:07 | [E-0252](experiments/E-0252/) | **abandoned** |  /  | Stopped by D-088 (specialist models out of scope: training-free story). SIRL-7B done (all 6 arms); OptMATH partial; PEARL partial. Early readout: fix rates 0-1… |
| 2026-12-07T23:45 | [E-0251](experiments/E-0251/) | **done** | hold /  | (A) NBS->THINK: 0 cells won, 4 not futile (HOLD). (B) confidence router gate UNRESOLVED: Qwen3-8B non-MAMO 0 pass, 3 of 4 reject (bwor -5.0pt, logior -5.7pt, o… |
| 2026-12-07T23:02 | [E-0255](experiments/E-0255/) | **done (descr…** |  /  | Tool-loop specialists' wrong answers. STORM: almost all wrong values (formulation; sense 0); the boxed number was printed by NO tool run in 20/32/19/32/49% of … |
| 2026-12-07T22:33 | [E-0250](experiments/E-0250/) | **abandoned** |  /  | Stopped by the user (D-075, 'mistral 안돌려도됨') before the full run finished; no verdict. Partial rows kept in rloop_raw/E-0250. |
| 2026-12-07T22:00 | [E-0240](experiments/E-0240/) | **done (descr…** |  /  | Small trained OR models, strict harness, 3 seeds, acc @ in+out tokens. SIRL-Qwen2.5-7B (COPT): OptiBench 54.1% @1.5k, MAMO 94.9% @1.6k, BWOR 20.3% @2.1k, LogiO… |
| 2026-12-07T21:19 | [E-0248](experiments/E-0248/) | **hold** | hold / hold | M1 (fresh re-solve + whole-reply substring bans of failing calls + block grammar) and M2 (whole-program lint, all flagged calls in one re-solve), 8 small model… |
| 2026-12-07T19:27 | [E-0246](experiments/E-0246/) | **hold** | hold / hold | FRESH+FB (re-solve with tool facts, no failed code), 8 small models x 5 tasks: wins only Qwen3-4B MAMO +4.53 [+1.92,+7.86] vs hull (models_winning 1; 31/40 not… |
| 2026-12-07T17:39 | [E-0247](experiments/E-0247/) | **done (gate …** |  /  | Fact extractor v2 (verified import paths, validated overloads, top-5 similar names). Nemotron verified-informative v1->v2: optibench 4.7->84.6, bwor 4.6->76.9,… |
| 2026-12-07T16:33 | [E-0245](experiments/E-0245/) | **done (descr…** |  /  | Why non-Qwen small models do not repair with facts (stored rows, sanity 70/70 cells exact). gemma: FB-1 output >=95% similar to CHEAP in 80-87% of failures (ex… |
| 2026-12-07T13:10 | [E-0244](experiments/E-0244/) | **hold** | hold / hold | gemma-3-4b-it / Phi-4-mini / Llama-3.1-8B (mirror): FB-1 wins 0/15 cells; 13 futile; Llama MAMO -0.10 [-1.04,+1.23], BWOR -1.22 [-2.93,+1.22] not futile. FB-1 … |
| 2026-12-07T12:15 | [E-0243](experiments/E-0243/) | **promote** | promote / promote | Offline replay on E-0239 rows. FB-1>T wins Qwen3-4B MAMO +2.14 [+0.52,+4.47] and 8B MAMO +3.15 [+1.72,+5.21]; 8B OptiBench 54.3% @4.5k vs THINK 54.8% @8.1k (+0… |
| 2026-12-07T11:30 | [E-0242](experiments/E-0242/) | **hold** | hold / hold | Non-Qwen small models, FB-1 minus control hull (incl. SYM-C-1, SD+C-1) per cell: granite-4.1-8b optibench -1.65, mamo -1.37 (futile), bwor -3.25 (futile), logi… |
| 2026-12-07T11:05 | [E-0234](experiments/E-0234/) | **abandoned** |  /  | Large-model cells and ReAct dropped by user decisions (small models only, no ReAct, one repair); the Qwen3-8B one-repair rows were reused by E-0239. Interim q8… |
| 2026-12-07T11:00 | [E-0239](experiments/E-0239/) | **promote** | promote / promote | FB-1 vs control hull (one-repair + single-pass; SD-10/OPTIMIND-5 removed by D-054), per task, problem-weighted over Qwen3-1.7B/4B/8B: MAMO +2.30 [+1.64,+3.25] … |
| 2026-12-07T04:10 | [E-0241](experiments/E-0241/) | **done (descr…** |  /  | Share of first-attempt failures (with a later correct program and an aligned fix target) whose feedback contains the fix target: Qwen3-8B MAMO non-existent nam… |
| 2026-12-07T05:30 | [E-0238](experiments/E-0238/) | **done (descr…** |  /  | Strict-rule failure causes of stored no-example cheap OR rows (x3). Share of WRONG answers that are tool-fixable (API+env+output contract): OptiBench third 1.7… |
| 2026-12-07T04:00 | [E-0233](experiments/E-0233/) | **kill** | kill / kill | Per-model tool-built errata up front (from own CHEAP failures on 610 non-evaluated problems; 300-395 tokens), 4 uses vs E-0232 baseline hull at own cost (build… |
| 2026-12-07T01:30 | [E-0232](experiments/E-0232/) | **kill** | kill / kill | Error-type routing without examples (OURS: two cheap branches, one tool-FEEDBACK repair on a visible failure, agree -> accept else THINK) vs 8 baselines, 3 mod… |
| 2026-12-06T09:30 | [E-0228](experiments/E-0228/) | **hold** | hold / hold | Idea-1 consolidated table, 3 models x 5 OR tasks (OptiBench 202, MAMO 656, BWOR 82, LogiOR 92, optc 128), common answer reader (audit_1 FAIL fixed: OptiMind ha… |
| 2026-12-06T07:00 | [E-0229](experiments/E-0229/) | **kill** | kill / kill | Teammate's exact model/route, 36 transfer cohorts. Accepted/tokens/GPU-s/CPU-s: ONE 6 @105k/593/277; REPAIR 7 @208k/1092/141; FRESH 9 @187k/993/349; SEM 9 @268… |
| 2026-12-06T04:20 | [E-0226](experiments/E-0226/) | **diagnostic** | n/a / n/a | Registered post-commit diagnostic, intended Lean statements given (proof stage only, D-024 base, one run): DIRECT (LLM only) 5/16 (P02 P03 P04 P05 P11) @311k t… |
| 2026-12-06T04:06 | [E-0225](experiments/E-0225/) | **kill** | kill / kill | Qwen3-4B GRPO LoRA, 32 rounds on OptMATH, held-out 376 OR problems x 3 seeds. QUICK: BASE 25.7% @722 tok, GOLD-RL 26.0% @680, CHECK-RL 23.8% @710, MAJ-RL 23.0%… |
| 2026-12-06T03:52 | [E-0223](experiments/E-0223/) | **hold** | promote / promote | Expanded 650-theorem panel (356 chain + 294 tree/pair, fresh classes): PREF 30.4% @3.62k tokens vs SFT-MATCHED 22.0% @3.68k, SFT-FLOP 22.5%, base 18.1%; gain +… |
| 2026-12-06T03:45 | [E-0226](experiments/E-0226/) | **kill** | kill / kill | End-to-end on the 16 Konig-family lemmas with the D-024 base (Basic.lean + Finset.Card + 15 rules), one run: every model arm proved the same 2/16 (P02, P05): G… |
| 2026-12-06T01:55 | [E-0222](experiments/E-0222/) | **hold** | hold /  (override) | HOLD-bound at the registered precision gate (valid-60: gain vs hull -0.47 [-0.60, -0.35]; expected test half-width 0.062 > 0.03); test not run. miniF2F valid-6… |
| 2026-12-06T01:10 | [E-0221](experiments/E-0221/) | **drop** |  /  (override) | Outside the project setting (D-021/D-024: no project-written library; Lib221 was one) and D-022 (no extra panels): stage-2 gen2 / score2 cancelled; panel score… |
| 2026-12-06T00:35 | [E-0227](experiments/E-0227/) | **drop** |  /  (override) | not run on the panel; dropped by the user ('227까지도 안해도 될거 같은데 문제를 확장하는 거 아닌가'): a self-built lemma pool widens the problem beyond the fixed setting (prove thes… |
| 2026-12-05T23:13 | [E-0214](experiments/E-0214/) | **hold** | hold / hold | 91 eligible generated continuous LPs (Qwen3-4B, cap 16,384): within-problem AUROC of dual agreement 0.863, explicit-primal agreement 0.874, within-view agreeme… |
| 2026-12-05T23:09 | [E-0224](experiments/E-0224/) | **hold** | hold /  (override) | HOLD-bound at the registered pilot gate (attainable gain -0.14 [-0.20, -0.06] < 0.03); main run not launched; 1.28 GPU-h. Pilot (40 fresh theorems x 2 wordings… |
| 2026-12-05T22:10 | [E-0216](experiments/E-0216/) | **hold** | hold /  (override) | Registered feasibility gate failed on the dev pilot (8 dev families x 4 values, gpt-oss-20b): simulated P(decision / true gain 0.10) = 0.48 < 0.5 with 61 eval … |
| 2026-12-05T21:37 | [E-0220](experiments/E-0220/) | **hold** | hold / hold | 16 sealed Konig-family lemmas (gpt-oss-20b): LEAN-STMT closed 5/16 at 21.7k tokens vs V3-route 2/16 at 33.4k and TEAM 0/16; gain vs hull +0.19 [-0.06, +0.44] (… |
| 2026-12-05T19:16 | [E-0206](experiments/E-0206/) | **hold** | hold / hold | Qwen3-4B, 128 eval theorems x 2 wordings x 8 draws: preference (NLL + DPO on survivor / refuted pairs) 0.311 vs compute-matched double-epoch SFT 0.252 (faithfu… |
| 2026-12-05T18:59 | [E-0217](experiments/E-0217/) | **hold** | hold / hold | 5 teammate tasks x 6 seeds x 2 modes: TEAM 0.150 @2.6k, OSS-1 0.583 @1.9k, GUARD-4 0.783 @3.1k = OURS (veto never changed a pick), LEAN-FIRST-4 0.850 @3.4k; ga… |
| 2026-12-05T18:55 | [E-0212](experiments/E-0212/) | **kill** | kill / kill (override) | 160 Euler x 2 seeds, gpt-oss-20b: LIVE (fresh context + live Python workspace at the 4k fork) vs the 7-arm hull: -0.036 [-0.063, -0.014] (hull recomputed); for… |
| 2026-12-05T18:16 | [E-0219](experiments/E-0219/) | **hold** | hold /  (override) | Registered HOLD: only 5/16 sealed Konig-family lemmas are statable in frozen v3 (H05 cover union, H06 edge monotonicity, H07 add-edge nu, H09 add-edge tau, H14… |
| 2026-12-05T17:2… | [E-0218](experiments/E-0218/) | **hold** | promote / promote (override) | Language v3 + backend make all 7 remaining teammate tasks statable and scorable (scorer probes 7/7; 3,232 stored v2 statements score identically) and export Le… |
| 2026-12-05T16:5… | [E-0215](experiments/E-0215/) | **drop** |  /  (override) | not run; geometry ranking is off the Part P main line (user 12-05 16:5x: main proof part = extending the teammate's bipartite_matching branch) |
| 2026-12-05T16:4… | [E-0211](experiments/E-0211/) | **kill** | kill / kill | 288 fresh matching theorems, gpt-oss-20b: countermodel first survivor 0.969 @3.55k ties the 7-arm hull (lean-first-4 0.972 @3.56k): gain -0.0015 [-0.0038, 0.00… |
| 2026-12-05T16:4… | [E-0198](experiments/E-0198/) | **hold** | hold /  | L1 sizing gate failed: pilot stratified AUROC gain +0.079, CI [-0.50, +0.50]; MDE 0.32 even at n=450 vs 0.05 needed; informative cells too sparse; no evaluatio… |
| 2026-12-05T16:0… | [E-0213](experiments/E-0213/) | **hold** | hold /  (override) | not run: panel rebuilt (374 OptiBench-linear + MAMO flow/transport, 11 families; only 5 non-integer keys, so continuity unverified); the full RL pipeline does … |
| 2026-12-05T15:3… | [E-0209](experiments/E-0209/) | **hold** | hold / hold (override) | dev: first survivor 0.958 @3.9k vs guard-4 0.792 @3.1k, majority-4 0.833 @10.0k; wrong one-shots 9 guard fails + 7 refutable + 0 consistent-but-different. Conf… |
| 2026-12-05T15:3… | [E-0200](experiments/E-0200/) | **hold** |  /  (override) | Descriptive, important for any MAMO ComplexLP use: the original key deflates measured accuracy ~3x. pass@1 base 2.1%->7.4%, RL 3.5%->10.4%; pass@64 33-35%->46%… |
| 2026-12-05T15:3… | [E-0202](experiments/E-0202/) | **hold** |  /  (override) | Dev (34 theorems, descriptive): schema masking raises acceptance 0.42->0.75 and faithful-and-accepted per block 0.25->0.30 (matched-token masked policy +5.3 pt… |
| 2026-12-05T15:2… | [E-0210](experiments/E-0210/) | **drop** |  /  (override) | not run; Part A headline must be a no-check generation-side method; the example signal (E-0190 LR 3.19) stays a with-check secondary lead |
| 2026-12-05T15:0… | [E-0196](experiments/E-0196/) | **hold** |  /  (override) | Finding: in Qwen3-4B Lean translation the decisive step happens during thinking, not in the statement tokens: completion rate changes by >=0.5 between thinking… |
| 2026-12-05T15:0… | [E-0160](experiments/E-0160/) | **promote** | none / promote (override) | Qwen3-4B MathConstruct eval 53x8, all tokens charged: T0.6 6.8%@15.8k, T0.3 5.7%@15.8k, force8k 6.1%@18.2k, force12k 7.1%@24.6k; accuracy differences within no… |
| 2026-12-05T15:0… | [E-0171](experiments/E-0171/) | **kill** | kill / kill | Self-training Qwen3-4B on its own countermodel-surviving translations adds no worthwhile faithful one-shot accuracy over training on well-formed ones: veto-val… |
| 2026-12-05T14:4… | [E-0201](experiments/E-0201/) | **hold** | hold /  (override) | no generation run; known-answer tests 6/6; reopen only when readers and a read budget (<=872 reads) are committed |
| 2026-12-05T14:4… | [E-0207](experiments/E-0207/) | **drop** |  /  (override) | not run |
| 2026-12-05T14:4… | [E-0199](experiments/E-0199/) | **hold** |  /  (override) | stage 0 on 10 fit theorems, 3,328 draws, 0.85 GPU-h; whole faithful 0.181 shared vs 0.169 unshared; no verdict on C-0359 |

## Theses (process/theses.md)

- T-1 · Where should inference compute go: free execution checks vs more thinking · active · opened 2026-12-06
- T-2 · Can the answer-time check be moved into training · active · opened 2026-12-06
- T-3 · LLM + verifier in the loop vs LLM alone for formal proofs on a fixed base · active · opened 2026-12-06

## Experiments in flight

| ID | Title | Estimand | Code | Review | Lock | Report | Verdict (computed) | Audit | Jobs |
|---|---|---|---|---|---|---|---|---|---|
| [E-0296](experiments/E-0296/) |  |  |  | – | – | – | – | – | 2 |
| [E-0295](experiments/E-0295/) |  |  |  | – | – | – | – | – | 2 |
| [E-0294](experiments/E-0294/) |  |  |  | – | – | – | – | – | 6 |
| [E-0293](experiments/E-0293/) |  |  |  | – | – | – | – | – | 11 |
| [E-0292](experiments/E-0292/) |  |  |  | – | – | – | – | – | 7 |
| [E-0291](experiments/E-0291/) |  |  |  | – | – | – | – | – | 8 |
| [E-0290](experiments/E-0290/) |  |  |  | – | – | – | – | – | 3 |
| [E-0289](experiments/E-0289/) |  |  |  | – | – | – | – | – | 1 |
| [E-0288](experiments/E-0288/) |  |  |  | – | – | – | – | – | 5 |
| [E-0287](experiments/E-0287/) |  |  |  | – | – | – | – | – | 3 |
| [E-0286](experiments/E-0286/) |  |  |  | – | – | – | – | – | 4 |
| [E-0285](experiments/E-0285/) |  |  |  | – | – | – | – | – | 0 |
| [E-0284](experiments/E-0284/) |  |  |  | – | – | – | – | – | 0 |
| [E-0283](experiments/E-0283/) |  |  |  | – | – | – | – | – | 19 |
| [E-0282](experiments/E-0282/) |  |  |  | – | – | – | – | – | 0 |
| [E-0280](experiments/E-0280/) |  |  |  | – | – | – | – | – | 1 |
| [E-0279](experiments/E-0279/) |  |  |  | – | – | – | – | – | 4 |
| [E-0277](experiments/E-0277/) | OptiBench corrected-key re-score of stored verdicts (fact probe) | the one quantity this run estimates (used to find duplicate… | new | – | – | – | – | – | 0 |
| [E-0276](experiments/E-0276/) | Native global-solver lowering of the model's nonlinear IR vs DET->FAL… | primary R, per OptiBench x model: on eligible units (DET gi… | small (E-0274 code/native.py, irlower.py, replay.py frozen; IR generation harness of E-0268 on eval IDs; LLM-REF prompt + one worked example; clean-runner re-execution of stored control code). | ✓ | – | – | – | – | 0 |
| [E-0275](experiments/E-0275/) | Native global-solver lowering of the model's nonlinear IR vs DET->FAL… | primary R, per OptiBench x model: on eligible units (DET gi… | small (E-0274 code/native.py, irlower.py, replay.py frozen; IR generation harness of E-0268 on eval IDs; LLM-REF prompt + one worked example; clean-runner re-execution of stored control code). | ✓ | – | – | – | – | 3 |
| [E-0274](experiments/E-0274/) |  |  |  | – | – | – | – | – | 1 |
| [E-0273](experiments/E-0273/) | FACT re-solve rounds 4-5 (user-assigned baseline, D-120) | per task x model, accuracy and mean charged in+out tokens o… | small (round loop extended in the E-0258 harness; round seed = (100 r + s) x 1000 + crc32(id) % 997, the E-0258 formula as stored; task-specific execution limits as E-0258 (MAMO 60 s CPU, OptiBench as stored); sandbox without RLIMIT_NPROC = registered local variant (gs07 shared-account limit, E-0266 p5), labelled in every row; checkpoint / runtime: the loaded weights are verified against the Hugging Face LFS hashes, while the E-0258 checkpoint is known only by its path and its runtime was not recorded, so rounds 4-5 are a registered local variant of the E-0258 harness (labelled `local_variant` in every new row; rounds 1-3 stay the stored rows).; q8b serving for rounds 4-5: vLLM max-model-len 20480, gpu-memory-utilization 0.85 on RTX 3090 24 GB (E-0258 source: 40960 / 0.92, which does not fit 24 GB with the Qwen3-8B weights), part of the same local variant; any prompt over 20480 tokens is a counted `context_overflow` no-output row, reported per task x seed x round.) | – | ✓ | done | – | pass (hold) | 14 |
| [E-0272](experiments/E-0272/) | Model-written scalar IR + deterministic lowering vs the one-repair fr… | per task x model, (E1) DET accuracy minus H2(c_DET), the up… | none to the compiler (frozen); small (seeds 2-3 added to the E-0268 lane): an evaluation lane and analyzer copied from E-0268 (code/h2, gen268.py, lane268.sh, analyze_p1.py). | ✓ | – | ended | – | – | 0 |
| [E-0270](experiments/E-0270/) | Model-written scalar IR + deterministic lowering vs the one-repair fr… | per task x model, (E1) DET accuracy minus H2(c_DET), the up… | none to the compiler (frozen); small (seeds 2-3 added to the E-0268 lane): an evaluation lane and analyzer copied from E-0268 (code/h2, gen268.py, lane268.sh, analyze_p1.py). | ✓ | – | superseded | – | – | 0 |
| [E-0269](experiments/E-0269/) |  |  |  | – | – | retired | – | – | 1 |
| [E-0268](experiments/E-0268/) |  |  |  | – | – | – | – | – | 7 |
| [E-0263](experiments/E-0263/) | E-0263 · One fact re-solve after a failed THINK solve (D-102 P2) |  | small (trigger source = THINK row; installed-library fact line; three re-solve prompts reusing | ✓ | – | closed | – | – | 0 |
| [E-0262](experiments/E-0262/) | E-0262 · Solver-status trigger and status facts for the fact re-solve… |  | new (status capture by replaying the stored program; IIS / unbounded extraction; three re-solve prompts) in | ✓ | – | closed | – | – | 0 |
| [E-0253](experiments/E-0253/) | E-0253 · Keep the specialist's accuracy at fewer tokens: STORM-Qwen3-… |  |  | ✓ | ✓ | running | – | – | 16 |
| [E-0249](experiments/E-0249/) | E-0249 · Why FB-1>T falls below THINK outside MAMO: loss decompositio… |  |  | – | ✓ | done | none | – | 3 |
| [E-0236](experiments/E-0236/) | E-0236 · Why small models fail on OR program synthesis (descriptive; … | per model (Qwen3-1.7B, Qwen3-4B, Qwen3-8B; Qwen3-32B-AWQ as… | new (generation for 1.7B / 4B; analysis; no decision rule: descriptive, no predictions block) | – | ✓ | done | none | – | 21 |
| [E-0235](experiments/E-0235/) | E-0235 · Baseline models on the five OR tasks under the strict reader… | per task (OptiBench third 202, MAMO audited 656, BWOR 82, L… | new (generation where rows are missing; re-scoring of stored rows; no decision rule: descriptive, no | – | ✓ | done | none | – | 44 |
| [E-0231](experiments/E-0231/) | E-0231 · Failure analysis of no-example cheap OR programs (descriptiv… | per model x task, the distribution of failure causes of no-… | new (analysis only; CPU; no generation; no decision rule: descriptive, no predictions block) | – | – | done | – | – | 1 |
| [E-0230](experiments/E-0230/) | E-0230 · Idea 1 with a cheap, self-built, once-built example pool | pooled over 15 cells (3 models x 5 OR tasks), OURS-S's accu… | new | ✓ | ✓ | running | – | – | 68 |
| [E-0208](experiments/E-0208/) | Preregistration — Veto-screened stopping and first-survivor voting on… | (question) After a sound negative screen, does a repeat ear… | new   (new witness pass with an end-to-end deadline, plus a replay over stored draws) | – | ✓ | – | none | fail | 0 |
| [E-0205](experiments/E-0205/) | Preregistration — Screened plurality vs plain plurality and the first… | (question) Does screened plurality at eight draws beat plai… | small | – | ✓ | – | none | fail | 0 |
| [E-0204](experiments/E-0204/) | Preregistration — DPO on refuted translations vs survivor-only SFT (Q… | (metrics) dpo_minus_sft_faithful_rate, dpo_minus_sft_faithf… | new | – | ✓ | – | none | fail | 5 |
| [E-0203](experiments/E-0203/) | Preregistration — Countermodel veto screening pilot (C-0355) | (question) Does a label-blind validated veto raise exact-st… | new | – | ✓ | – | none | fail | 0 |
| [E-0197](experiments/E-0197/) | Preregistration — First-step completion reward at matched divergence | (metrics) gap_win_lcb, gap_kill_lcb | new | – | ✓ | – | – | – | 6 |
| [E-0195](experiments/E-0195/) | Preregistration — Source-guard veto screen with replay preflight, geo… | (metrics) n_incremental_fires_of_25, n_false_vetoes_of_40_r… | new | – | ✓ | – | kill | pass | 14 |
| [E-0194](experiments/E-0194/) | Preregistration — Grader-artifact audit of the 25 proved-true geometr… | (metrics) n_equivalent_of_25, n_fixture_pass_of_2, n_equiva… | new | – | ✓ | – | none | fail | 2 |
| [E-0193](experiments/E-0193/) | Preregistration — Label-free finish-short LoRA vs a dev-frozen decodi… | (metrics) acc_diff_lower95, ktok_rel_diff_upper95, kill_sla… | new | – | ✓ | – | none | fail | 4 |
| [E-0192](experiments/E-0192/) | Preregistration — Shared difficulty and restart recovery | (question) Does shared problem difficulty explain weak acce… | new | – | ✓ | – | – | ? | 18 |
| [E-0191](experiments/E-0191/) | Preregistration — Final-channel proof extension | (question) Does phase-gated continuation recover more valid… | new | – | ✓ | – | hold | ? | 12 |
| [E-0190](experiments/E-0190/) | Preregistration — Worked-example replacement on logged Euler attempts | (question) Does an external replay of a statement example i… | new | – | ✓ | – | none | fail | 10 |
| [E-0189](experiments/E-0189/) | Preregistration — E-0189: Adjudicated supply for paired proof certifi… | (question) Can the released and independently adjudicated m… | new | – | ✓ | – | none | fail | 12 |
| [E-0188](experiments/E-0188/) | Preregistration — Close E-0172's audit gaps: bound the repair-minus-f… | (metrics) gain_ci_high_repair_best_case, n_missing_lean_out… | small | – | ✓ | – | none | pass | 8 |
| [E-0187](experiments/E-0187/) | Preregistration — Can any sampler catch the 27 geometry errors that l… | (metrics) n_proved_true, n_refs_proved, n_soundness_violati… | new | – | ✓ | – | promote | ? | 38 |
| [E-0186](experiments/E-0186/) | Preregistration — Premise-first versus reseeded counterexample search… | (metrics) log2_rate_ratio_lower95_lowpA, room_above_gen_5s_… | new | – | ✓ | – | none | fail | 8 |
| [E-0185](experiments/E-0185/) | Preregistration — Live fixed-budget closure on Project Euler | (question) Which live static-closure policies supply an aud… | small | – | ✓ | – | – | fail | 20 |
| [E-0184](experiments/E-0184/) | Preregistration — Premise-conditioned witness search: can better refu… | (metrics) optimistic_gain_bound_theorems, net_faithful_sele… | new | – | ✓ | – | none | fail | 6 |
| [E-0183](experiments/E-0183/) | Preregistration — Premise-conditioned witness search versus the exist… | (metrics) verified_witnesses_per_cpu_second | new | – | ✓ | – | none | fail | 0 |
| [E-0182](experiments/E-0182/) | Preregistration — Countermodel veto versus first survivor on stored E… | (metrics) v8_faithful_selection | small | – | ✓ | – | none | fail | 0 |
| [E-0181](experiments/E-0181/) | Preregistration — E-xxxx (id assigned by the engine): is non-thinking… | (metrics) ceiling_precision_minus_req_point, ceiling_precis… | new | – | ✓ | – | none | fail | 22 |
| [E-0180](experiments/E-0180/) | Preregistration — E-xxxx (id assigned by the engine): failure classes… | (metrics) guard_top_class_share, survivor_top_class_share | small | – | ✓ | – | none | fail | 0 |
| [E-0179](experiments/E-0179/) | Preregistration — E-0179: non-thinking resampling versus thinking-mod… | (metrics) tokens_per_theorem, accuracy | small | – | ✓ | – | none | fail | 6 |
| [E-0178](experiments/E-0178/) | Preregistration — E-0178: boundary-stratified versus ordinary counter… | (metrics) witness_found_rate | new | – | ✓ | – | none | ? | 18 |
| [E-0177](experiments/E-0177/) | Preregistration — Do wrong translation meanings concentrate on one cl… | (metrics) Y_ci_low_keys_asis, Y_ci_low_keys_merged, Y_ci_hi… | small | – | ✓ | – | hold | ? | 18 |
| [E-0176](experiments/E-0176/) | Preregistration — Do wrong translation meanings concentrate on one cl… | (metrics) Y_ci_low_keys_asis, Y_ci_low_keys_merged, Y_ci_hi… | small | – | ✓ | – | none | fail | 0 |
| [E-0175](experiments/E-0175/) | Preregistration — Symbol-scaffold versus wording decorrelation (C-031… | (metrics) D_scaffold_minus_wording_ci_low, D_scaffold_minus… | small | – | ✓ | – | none | fail | 0 |

## Idea board: earlier ideas not tested yet (taking one up = a candidate for the value gate)

| Claim | Kind | Status | Gate class | Title |
|---|---|---|---|---|
| | | | | (98 older ones not shown: knowledge/claims.jsonl) |
| C-0391 | solution | parked | strong (Codex) / moderate (Claude), after value split re-gate | Native SCIP lowering before code fallback raises final OptiBench accuracy at matched cost (Qwen3-8B, correcte… |
| C-0390 | solution | parked | strong (Codex, strawman-rival REJECT answered by First test) / moderate (Claude PARK) | Native global-solver lowering of the model's nonlinear IR (NATIVE->FALLBACK) beats DET->FALLBACK and the stor… |
| C-0389 | solution | parked | strong (Codex) / moderate (Claude) | Model-written scalar IR + deterministic lowering beats the one-repair frontier (Qwen3-4B/8B MAMO) |
| C-0387 | hypothesis | hypothesized | not gated | Executable assignment check + one fresh retry for silent wrong OR programs (small models) |
| C-0386 | hypothesis | hypothesized | not gated | NBS-triggered THINK escalation beats no-signal routing at matched tokens |
| C-0374 | hypothesis | hypothesized | not gated | Finish incentive drives vote-reward shortening |
| C-0373 | solution | hypothesized | not gated | Mean-centered length advantage inside plurality class |
| C-0372 | hypothesis | hypothesized | not gated | Wrong-survivor dispersion predicts early agreement |
| C-0371 | solution | hypothesized | not gated | Agreement stopping versus matched-token frontier |
| C-0370 | hypothesis | hypothesized | not gated | Survivors concentrate; voting adds little |
| C-0369 | solution | hypothesized | not gated | Veto-screened stopping versus first survivor |
| C-0364 | solution | parked | not gated | Voting after veto beats first survivor |
| C-0362 | hypothesis | hypothesized | not gated | Post-reasoning schema masking lowers translation faithfulness |
| C-0361 | hypothesis | hypothesized | not gated | Reader or truncation artifact fakes key effect |
| C-0360 | hypothesis | hypothesized | not gated | Wrong answer keys inflate base-over-RL gap |
| C-0358 | hypothesis | hypothesized | not gated | Correct-solution length predicts coverage loss |
| C-0357 | hypothesis | hypothesized | not gated | Large first-step reward gap at matched KL |
| C-0356 | solution | parked | not gated | Veto-screened early stopping beats matched fixed budgets |
| C-0352 | hypothesis | hypothesized | not gated | First-step reward efficiency follows held-out geometry |
| C-0351 | problem | open | not gated | Admitted proof gaps in thinking trigger continuation |
| C-0350 | hypothesis | hypothesized | not gated | Low margins locate sharp faithfulness drops |
| C-0349 | hypothesis | hypothesized | not gated | Some true-but-wrong geometry cases are grader artifacts |
| C-0347 | solution | parked | not gated | Label-free finish-short RL on accuracy-tokens plane |
| C-0346 | hypothesis | hypothesized | not gated | Shared difficulty limits unchecked proof restart |
| C-0344 | solution | parked | not gated | Worked-example mismatches guide independent replacements |
| C-0343 | problem | open | not gated | Do statement translation errors compose per hypothesis? |
| C-0342 | problem | open | not gated | Length RL erases long-solution problems from coverage |
| C-0341 | problem | open | not gated | Ambiguous gold answers penalize sharpened models |
| C-0338 | problem | open | not gated | Forking tokens decide Lean translation faithfulness |
| C-0337 | problem | open | not gated | Grammar-constrained decoding shifts formal translation meani |
| C-0336 | problem | open | not gated | Adam's first step wastes few-step RL's KL |
| C-0335 | problem | open | not gated | Gap GF4 (PI 2026-12-05, Part P formal; context/pi_gaps_2026- |
| C-0334 | problem | open | not gated | Gap G6 (PI 2026-12-05, Part P natural-language proofs; conte |
| C-0333 | problem | open | not gated | Gap G5 (PI 2026-12-05, Part A computation; context/pi_gaps_2 |
| C-0332 | problem | open | not gated | Adjudicated supply for the paired proof panel |
| C-0327 | solution | parked | not gated | Premise-conditioned witness search for veto |
| C-0326 | hypothesis | parked | not gated | Countermodel veto removes the repeated wrong meaning |
| C-0322 | solution | parked | not gated | Non-thinking resampling under a countermodel veto |
| C-0320 | hypothesis | parked | not gated | Wrong translation meanings are diffuse |
| C-0319 | hypothesis | parked | not gated | Scaffold varies wrong meanings more than wording |
| C-0318 | hypothesis | parked | not gated | Paraphrasing decorrelates wrong translation meanings |
| C-0317 | solution | parked | not gated | Phrasing-breadth vote over proved translations |
| C-0316 | hypothesis | parked | not gated | Wrong-meaning mass concentrates on one class |
| C-0305 | solution | parked | not gated | One source-grounded question on disagreeing instances |
| C-0304 | hypothesis | hypothesized | not gated | Dependency preservation reduces false certification |
| C-0303 | solution | parked | not gated | Paraphrase sampling for faithful formal translation |
| C-0302 | solution | parked | not gated | Strength-order selector over Lean-proved translations |
| C-0301 | problem | open | not gated | Part P formal track GF3 (PI 2026-12-05; context/teammate_for |
| C-0300 | problem | open | not gated | Part P formal track PF2 (PI 2026-12-05, extends the teammate |
| C-0299 | problem | open | not gated | Part P formal track PF1 (PI 2026-12-05, extends the teammate |
| C-0296 | hypothesis | hypothesized | not gated | Short majority-reward RL gives no frontier gain |
| C-0295 | hypothesis | hypothesized | not gated | Six-step length RL stays within frozen frontier |
| C-0293 | problem | open | not gated | Baseline suite B0-B (PI 2026-12-05, split from T15 so it run |
| C-0290 | problem | open | not gated | Baseline suite B0 (PI 2026-12-04: 'are you measuring baselin |
| C-0289 | solution | parked | not gated | Joint-lateness abstention for parallel attempts |
| C-0288 | hypothesis | parked | not gated | Real cap losses cluster within problems |
| C-0285 | solution | parked | not gated | Valid three-seed test shrinks calibration set |
| C-0284 | solution | parked | not gated | 4k-token confidence abort at matched tokens |
| C-0275 | hypothesis | parked | not gated | Intermediate results improve program revision |
| C-0272 | hypothesis | parked | not gated | Repeat judging loses to extra generation |
| C-0270 | problem | open | not gated | Gap G4 (PI, 2026-12-04): stopping and abstention with a cert |
| C-0269 | problem | open | not gated | Gap G3 (PI, 2026-12-04): compute-in-code versus compute-in-t |
| C-0268 | problem | open | not gated | Gap G2 (PI, 2026-12-04): generate-versus-verify budget split |
| C-0267 | problem | open | not gated | Gap G1 (PI, 2026-12-04; context/papers/literature_2026-12-04 |
| C-0264 | solution | parked | not gated | Label-free finish-short RL versus frozen decoding |
| C-0261 | hypothesis | parked | not gated | In-sample KL overstates fresh-trace KL |
| C-0260 | hypothesis | parked | not gated | Finish step is noise-limited, not dose-limited |
| C-0259 | hypothesis | parked | not gated | KL-targeted step reaches finish shift |
| C-0257 | hypothesis | parked | not gated | Stop bias is the minimal-KL finish shift |
| C-0256 | hypothesis | parked | not gated | Finish step beats label-shuffled step in-sample |
| C-0239 | hypothesis | hypothesized | not gated | Medium-vs-high judged utility is evaluation-limited |
| C-0238 | hypothesis | parked | not gated | Reminder gate has no oracle rescue value |
| C-0237 | solution | parked | not gated | Reminder-gated second attempt, fewest-reminder selection |
| C-0221 | hypothesis | hypothesized | not gated | Finish-only update transfers to unseen families |
| C-0217 | hypothesis | hypothesized | not gated | Strict judge precision on own proofs |
| C-0210 | hypothesis | parked | not gated | Length-grading gap is a generator-style confound |
| C-0209 | hypothesis | parked | not gated | Length-grading gap depends on acceptance threshold |
| C-0190 | hypothesis | parked | not gated | Second-reminder restart beats termination-triggered RESTART |
| C-0185 | hypothesis | hypothesized | not gated | Proof policy contrasts limited by within-problem noise |
| C-0180 | hypothesis | parked | not gated | Late continuation failures are reader artifacts |

Graveyard entries with a revive condition (check whether it is now met): G-0051 (One benchmark supplies an independently reviewable manifest with at least 90 el…); G-0052 (A run with a meaning-preserving grader finds at least 30 theorems that have bot…); G-0053 (A measured theorem family shows that at least 10% of countermodel survivors fai…); G-0054 (The wording collision-ratio run for C-0318 shows a cross-to-within wrong-collis…); G-0055 (A run on at least 40 eligible premise-set clusters, or a countermodel-filtered …); G-0056 (A different translator or symbol scaffold yields a median of at least 5 effecti…); G-0057 (A source-aligned comparison of premises and goals (not whole-statement implicat…); G-0058 (Blind adjudication of the archived probability sample, or a design-preserving e…); G-0059 (A complete ordered stream of geometry survivors exists, and measuring it shows …); G-0060 (A different translator, theorem family or counterexample presentation shows on …); G-0061 (A new geometry fragment or translator yields a panel on which a real-arithmetic…); G-0062 (the analysis shows the kill row misread the result); G-0063 (Independent calibration on fully logged Project Euler submissions with a direct…); G-0064 (A verified live serving setup and an independent proof pool make the preregiste…); G-0065 (the analysis shows the kill row misread the result); G-0067 (Veto-screened early stopping is shown on or above the plain fixed-k plurality f…); G-0071 (a deterministic serving setup resolves LIVE minus INV-EMPTY above +0.03, or a t…); G-0072 (a translator whose fresh draws after a refutation are faithful at a measurable …); G-0073 (the cheap-branch failure rate drops enough that most hard-task items agree with…); G-0074 (a renderer that states the corrective fact (e.g. the legal overloads from the t…)

## Claims

**supported** (33): C-0009 SWI did not meet its exploratory or prospective improvement criteria …; C-0010 The implemented pipeline achieved the recorded statement-and-checker-…; C-0011 The recorded seed-4 comparison supports a prompt-information benefit …; C-0012 Under the reported refit-based predictive intervals, neither family d…; C-0013 The adoption mixture improved recorded held-out log-loss over indepen…; C-0014 Neither registered correctness contrast separated the near, extreme, …; C-0015 Neither LOSSY-HINT's information contrast nor P-PHP's utility contras…; C-0016 The prospective seed-91 comparison did not establish a utility benefi…; C-0017 The recorded grouped-CV analysis reports appreciable incremental pred…; C-0018 The recorded descriptive Euler analysis reports lower grouped-CV log …; C-0019 The corrected report meets the exploratory directional rule on the se…; C-0020 This implementation produced zero flagged unconditional refutation ce…; C-0021 The bounded donor test met its nominal gate with six candidate implic…; C-0022 On these 30 selected development statements, none of the three arms p…; C-0023 The revised annotations do not meet the registered contextual falsifi…; C-0030 On the 57 selected G2 dev statements previously unsolved by stored Go…; C-0031 For the reported 2596-problem OR panel under the fixed gold-independe…; C-0042 For the specified stored populations under recorded-label and recorde…; C-0054 Under recorded labels and the registered null assumptions, shorter at…; C-0058 (Standard no-check setting) On the stored 276-instance MathConstruct …; C-0329 Veto blind spot is true theorems; C-0375 Countermodel veto ties Lean-first selection on gpt-oss-20b matching t…; C-0383 Tool-sourced one-repair feedback (FB-1) for small code-writing models; C-0384 FB-1 with a THINK fallback (FB-1>T) for small Qwen3 models; C-0385 FACT's gain on Qwen3-4B MAMO is the diagnostic block, not the solver/…

**refuted** (4): C-0041 Scoped C-0033: on recorded labels and recorded tokens, the priced hea…; C-0044 Difficulty-only: for a declared stored feature set X (scoped per R1 t…; C-0315 One countermodel repair versus one fresh draw; C-0382 Reference-free small-model semantic gate + fresh resample on the team…

**hypothesized** (61): C-0295 Six-step length RL stays within frozen frontier; C-0296 Short majority-reward RL gives no frontier gain; C-0304 Dependency preservation reduces false certification; C-0346 Shared difficulty limits unchecked proof restart; C-0349 Some true-but-wrong geometry cases are grader artifacts; C-0350 Low margins locate sharp faithfulness drops; C-0352 First-step reward efficiency follows held-out geometry; C-0355 Label-blind countermodel veto before voting; C-0357 Large first-step reward gap at matched KL; C-0358 Correct-solution length predicts coverage loss; C-0359 Shared-object binding penalty in statement translation; C-0360 Wrong answer keys inflate base-over-RL gap; C-0361 Reader or truncation artifact fakes key effect; C-0362 Post-reasoning schema masking lowers translation faithfulness; C-0363 Admitted gaps identify worthwhile proof continuation; C-0365 Preference training on refuted translations; C-0369 Veto-screened stopping versus first survivor; C-0370 Survivors concentrate; voting adds little; C-0371 Agreement stopping versus matched-token frontier; C-0372 Wrong-survivor dispersion predicts early agreement; C-0373 Mean-centered length advantage inside plurality class; C-0374 Finish incentive drives vote-reward shortening; C-0380 Model-written proof plans over a generic library; C-0386 NBS-triggered THINK escalation beats no-signal routing at matched tok…; C-0387 Executable assignment check + one fresh retry for silent wrong OR pro…

**observed** (112): C-0283 Loss test alone needs 124 problems at 1% loss; C-0286 Three attempts lose power near cutoff jumps; C-0287 Valid three-attempt cutoff is about 3x one-attempt; C-0291 Computed case-split panel below threshold; C-0292 Joint lateness does not mark hopeless problems; C-0307 Translator setting differs between failed and working runs; C-0308 E-0165 paraphrases were near-verbatim copies; C-0309 Exact-match grader rejects split-premise translations; C-0310 Wrong development survivors omit the ambient graph; C-0311 Stopping at first survivor needs fewer tokens; C-0312 Witness test rarely separates countermodel survivors; C-0313 First survivor leaves little selection headroom; C-0323 Non-thinking draws gave zero faithful survivors; C-0324 Dominant wrong translation drops the ambient graph; C-0325 Plain translation vote plateaus after eight draws; C-0328 Lattice veto catches 19 of 46 geometry errors; C-0330 Refinement trails matched judge frontier; C-0331 Verified best-of-two exceeds measured cost overlap; C-0339 Generator at 5s nearly reaches ceiling; C-0340 Premise-first speedup imprecise, slope positive; C-0353 Vacuity and trivial-goal flags catch geometry errors; C-0354 Matching grader marks equivalent statements unfaithful; C-0366 Final-channel eligibility was rare at cutoff; C-0367 Prefix resend reverses the frontier estimate; C-0368 Source guards rarely constrain wrong geometry translations

**open** (45): C-0172 Decision value of submission-reminder history; C-0267 Gap G1 (PI, 2026-12-04; context/papers/literature_2026-12-04; C-0268 Gap G2 (PI, 2026-12-04): generate-versus-verify budget split; C-0269 Gap G3 (PI, 2026-12-04): compute-in-code versus compute-in-t; C-0270 Gap G4 (PI, 2026-12-04): stopping and abstention with a cert; C-0290 Baseline suite B0 (PI 2026-12-04: 'are you measuring baselin; C-0293 Baseline suite B0-B (PI 2026-12-05, split from T15 so it run; C-0294 Baseline suite B0-P (PI 2026-12-05, split from T15 so it run; C-0297 Measure the proof baseline frontier; C-0299 Part P formal track PF1 (PI 2026-12-05, extends the teammate; C-0300 Part P formal track PF2 (PI 2026-12-05, extends the teammate; C-0301 Part P formal track GF3 (PI 2026-12-05; context/teammate_for; C-0332 Adjudicated supply for the paired proof panel; C-0333 Gap G5 (PI 2026-12-05, Part A computation; context/pi_gaps_2; C-0334 Gap G6 (PI 2026-12-05, Part P natural-language proofs; conte; C-0335 Gap GF4 (PI 2026-12-05, Part P formal; context/pi_gaps_2026-; C-0336 Adam's first step wastes few-step RL's KL; C-0337 Grammar-constrained decoding shifts formal translation meani; C-0338 Forking tokens decide Lean translation faithfulness; C-0341 Ambiguous gold answers penalize sharpened models; C-0342 Length RL erases long-solution problems from coverage; C-0343 Do statement translation errors compose per hypothesis?; C-0351 Admitted proof gaps in thinking trigger continuation; C-0379 gpt-oss-20b plus veto in the teammate's route; C-0381 Lean statements over the teammate's definitions

**parked** (114): C-0288 Real cap losses cluster within problems; C-0289 Joint-lateness abstention for parallel attempts; C-0298 Net proof repairs beat extra generation; C-0302 Strength-order selector over Lean-proved translations; C-0303 Paraphrase sampling for faithful formal translation; C-0305 One source-grounded question on disagreeing instances; C-0306 Premise-witness priority after countermodel veto; C-0316 Wrong-meaning mass concentrates on one class; C-0317 Phrasing-breadth vote over proved translations; C-0318 Paraphrasing decorrelates wrong translation meanings; C-0319 Scaffold varies wrong meanings more than wording; C-0320 Wrong translation meanings are diffuse; C-0322 Non-thinking resampling under a countermodel veto; C-0326 Countermodel veto removes the repeated wrong meaning; C-0327 Premise-conditioned witness search for veto; C-0344 Worked-example mismatches guide independent replacements; C-0345 Proof write-out signals productive extra tokens; C-0347 Label-free finish-short RL on accuracy-tokens plane; C-0356 Veto-screened early stopping beats matched fixed budgets; C-0364 Voting after veto beats first survivor; C-0377 Dual agreement separates right from wrong answers; C-0378 One general construction program serves four instances; C-0389 Model-written scalar IR + deterministic lowering beats the one-repair…; C-0390 Native global-solver lowering of the model's nonlinear IR (NATIVE->FA…; C-0391 Native SCIP lowering before code fallback raises final OptiBench accu…

**killed** (10): C-0061 On Euler (170 problems), the held-out value of a gate whose cell sign…; C-0141 Completion-gated 20b-to-120b proof cascade; C-0191 Printed-value fallback for non-submitters; C-0273 Abort by correctness per remaining token; C-0274 Sequential betting calibration for stop rules; C-0314 Countermodel-veto self-training for one-shot translation; C-0321 Boundary-stratified counterexample sampling for geometry; C-0348 Source-guard degeneracy veto for geometry; C-0376 Live interpreter state carries restart progress; C-0388 Optimal-plan disagreement query for one silent-error repair (Qwen3-8B…

**retired** (1): C-0392 Binding-and-dependents regeneration as the one repair on gpt-oss-20b …

## Scout batches and the value gate

| Batch (seats) | Codex | Claude | Gate (PASS / MERGE / PARK / REJECT) | Classes | Adopted |
|---|---|---|---|---|---|
| 261216-1319-RSPo (claude=literature codex=observations | areas: silent errors; problem reading; infeasibility; resampling; optimization modeling; test-time compute
# Batch areas (2026-12-16 13:2x; G-25 after batch svul: C-0392 retired by its PARK census, E-0294 IIS retired at step 0)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench corrected 127, BWOR, LogiOR, optc),
standard no-check setting. User directions: G-25 (fix units still wrong after FACT rounds 3-7) and D-128 (which part of
THINK's silent-wrong fixes a cheaper pipeline can take over, reasoning text saved and measured). One repair for a new
method; no routing to THINK from the start; no gold, THINK output or reviewer information at answer time.
Retired / tested families (need something new): two-sample agreement (E-0232), executable check + 1 retry (E-0266), stored
NBS -> THINK replay (E-0265), spec-first (E-0267), one-edit repair (E-0269), source-derived integer domains (E-0284),
first-attempt certificate trigger (E-0285), whitelist decoding (E-0283), plain-Python search (E-0286), joint coefficient

## Area 1 — Qwen3-8B BWOR (FACT-3 incumbent, 82 problems): the silent wrong numbers thinking mode alone fixes (7.3 pt of
## all units): what THINK's program does differently, and a no-check one-repair policy that pays for its trigger on the full cell
## Area 2 — accepted "no best solution" on optc after the retry rounds (Qwen3-8B FACT-5): a cheap one-repair takeover
## measurable at 128 problems (status-only re-solve vs FRESH vs status-triggered THINK), or why none is

- Families: CHEAP; FACT-1..7 (reference: FACT-3 q8b BWOR, FACT-5 q8b optc); FRESH; FB-1>T; THINK; DET-first+FACT-1 (below the FACT envelope on both cells, E-0293).
- New fact: E-0295 p1 (goss optc census): the strict-residual units are not misread source numbers (0 of 15 with a confirmed binding error); a number-uncertainty trigger fires on 79% of right programs; optimistic gain of binding-and-dependents regeneration +4.7 [+1.6, +7.8] <= +2 lower bound.
- New fact: E-0294 p1: terminal NBS on optc is solver-infeasible with feasible gold in 85% (q8b) / 89% (goss); IIS verified in 71% / 75%; perfect-repair ceiling after the q8b reference round +15.3 pt (12/75 dev problem-seeds), +3.8 at first attempt (3/75); stored THINK solves 3/12 of those q8b cases; A3-A2 half-width 1.5-2.7 pt at 128 problems.
- New fact: Codex Result reading of E-0294: lead = one status-only re-solve vs FRESH on identical infeasible-NBS starts, vs status-triggered THINK at matched full-cell cost.
- New fact: E-0293 p2 q8b BWOR strict residual: silent 7.3 pt [2.4, ..], accepted NBS 2.4 pt; THINK 5.9x FACT tokens on those units.) | [1 gaps](scouts/261216-1319-RSPo/codex.md) (bridge 1) | [1 gaps](scouts/261216-1319-RSPo/claude.md) (bridge 1) | [claude](scouts/261216-1319-RSPo/gate_claude.md): 0 / 1 / 0 / 1<br>[codex](scouts/261216-1319-RSPo/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 2; codex: ; split 0 | 0 |
| 261216-1123-svul (codex=literature claude=observations | areas: silent errors; reformulation; infeasibility; self-correction; optimization modeling; program repair
# Batch areas (2026-12-16 11:2x; G-25 narrowed by E-0293 p1/p2 to 3 cells where the FACT reference, not DET, is the incumbent)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench corrected 127, BWOR, LogiOR, optc),
standard no-check setting. User directions: G-25 (fix units still wrong after FACT rounds 3-7) and D-128 (which part of
THINK's silent-wrong fixes a cheaper pipeline can take over, reasoning text saved and measured). One repair for a new
method; no routing to THINK from the start; no gold, THINK output or reviewer information at answer time.
Retired / tested families (need something new): two-sample agreement (E-0232), executable check + 1 retry (E-0266), stored
NBS -> THINK replay (E-0265), spec-first (E-0267), one-edit repair (E-0269), source-derived integer domains (E-0284),
first-attempt certificate trigger (E-0285), whitelist decoding (E-0283), plain-Python search (E-0286), joint coefficient

## Area 1 — silent wrong numbers that thinking mode fixes and nothing cheap does, on Qwen3-8B BWOR (FACT-3) and gpt-oss-20b
## optc (FACT-3): a no-check, one-repair policy (trigger from the generation itself, one reformulation, fixed replacement rule)
## Area 2 — accepted "no best solution" (NBS) answers on Qwen3-8B optc (FACT-5) that thinking mode solves

- Families: CHEAP; FACT-1..7 (reference: FACT-3 q8b BWOR and goss optc, FACT-5 q8b optc); FRESH; FB-1>T; THINK; DET / DET-first+FACT-1 (E-0293: below the FACT envelope on all three cells: q8b BWOR -8.2 [-18.0,-0.5], q8b optc -8.5 [-19.5,-0.8], goss optc -18.0 [-28.9,-8.6]; no solver answer on 40% / 67% / 49% of units).
- New fact: E-0293 p1 (11 newly measured cells): DET-first+FACT-1 is the incumbent only on Qwen MAMO; everywhere else the FACT reference stays (4 cells) or is unresolved; DET compile failures dominate BWOR / LogiOR / optc.
- New fact: E-0293 p2 (stored rows; strict residual = wrong under FACT reference and DET-first, THINK right, no other stored cheap arm right): q8b BWOR silent wrong number 7.3 pt [2.4, ..] of all units, THINK 5.9x FACT tokens on them; goss optc silent 7.8 pt [3.9, ..], 2.6x (1.9x on all units); q8b optc accepted NBS 4.7 pt [1.6, ..] (goss optc accepted NBS 3.9 [0.8, ..]); 3-15 units per cell; THINK reasoning tokens not separable in stored rows.
- New fact: Codex Result reading of E-0293 p2: strict membership is retrospective; a policy must pay for its trigger on every unit and count damage; proposes one frozen no-check one-repair policy per silent cell (generation-trace trigger -> one independent reformulation -> fixed replacement rule), evaluated on the full cell vs the matched-token frontier.) | [1 gaps](scouts/261216-1123-svul/codex.md) (bridge 1) | [1 gaps](scouts/261216-1123-svul/claude.md) (bridge 1) | [claude](scouts/261216-1123-svul/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261216-1123-svul/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | C-0392 |
| 261216-0824-7eKY (claude=literature codex=observations | areas: constrained decoding; answer selection; program repair; consistency checking; optimization modeling; verification
# Batch areas (2026-12-16 08:3x; G-25 continues after batch B2fV closed with 0 adoptions; new facts E-0292 p2, E-0290 p2)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench corrected 127, BWOR, LogiOR, optc),
standard no-check setting. User directions: G-25 (fix units still wrong after FACT rounds 3-7) and D-128 (which part of
THINK's silent-wrong fixes a cheaper pipeline can take over, reasoning text saved and measured). One repair for a new
method; no routing to THINK from the start; no gold, THINK output or reviewer information at answer time.
Retired / tested families (need something new): two-sample agreement (E-0232), executable check + 1 retry (E-0266), stored
NBS -> THINK replay (E-0265), spec-first (E-0267), one-edit repair (E-0269), source-derived integer domains (E-0284),
first-attempt certificate trigger (E-0285), whitelist decoding (E-0283), plain-Python search (E-0286), joint coefficient

## Area 1 — decode-time suppression and selection: what a cheap non-thinking pass can be stopped from writing (invalid
## members, repeated wrong formulation elements) or chosen among (stored cheap outputs) on the units still wrong after FACT
## Area 2 — answer-time consistency checks between the problem text and a program that runs and gives a number (silent
## wrong), with one repair, on the cells where THINK rescues most (goss BWOR / optc, q8b hard cells)

- Families: CHEAP; FACT-1..7 (reference round per cell: FACT-7 q4b OptiBench, FACT-5 q4b MAMO / q8b optc, FACT-3 others); FRESH; FB-1>T; THINK; DET; NATIVE-first.
- New fact: E-0292 p2: a thinking-mode activation write on q8b MAMO dev (131) lifts first-call accuracy 0.504 vs 0.427 (n.s.) and self-check text 48% vs 0%, but after one FACT-1 repair it is 0.664 @ 2.2k tokens vs CHEAP+FACT-1 0.718 @ 1.3k and DET 0.885 @ 2.2k (-21.7 [-31.6,-12.1] vs envelope); budgeted THINK caps 1k/2k/4k: 0.718/0.695/0.802 at 3.6k/5.5k/9.5k, all under DET. Thinking-like text does not add to repair.
- New fact: E-0290 p2 (q4b MAMO, 566 units): named FACT-1 + decode-time ban of the invalid member +3.2 pt [+0.4,+6.4] at equal tokens; the invalid name recurs in 5.7% of programs that never saw it (17.8% when shown); no-repeat instruction does not lower it; placeholder display = FACT-1 (+0.2).
- New fact: E-0291 p1 (stored rows, 15 cells): among units wrong at the reference round, THINK solves 3.6-26 pt of all units; another stored cheap arm is right on 0.6-7.4 pt (oracle, no selector); persistent failures split invented API / other runtime / wrong NBS / silent number (q8b optc 49/70/100/99 of 318; goss BWOR 0/0/31/92 of 123).) | [1 gaps](scouts/261216-0824-7eKY/codex.md) (bridge 1) | [0 gaps](scouts/261216-0824-7eKY/claude.md) | – | – | 0 |
| 261216-0408-B2fV (codex=literature claude=observations | areas: self-correction; program repair; formulation error detection; optimization modeling; test-time compute; verification
# Batch areas (2026-12-16 04:1x; G-25 reopened by a new measurement: E-0291 p1 + two Result readings, decisions D-g25-reading)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench corrected 127, BWOR, LogiOR, optc),
standard no-check setting. User directions: G-25 (fix units still wrong after FACT rounds 3-7) and D-128 (which part of
THINK's silent-wrong fixes a cheaper pipeline can take over, reasoning text saved and measured). One repair for a new
method; no routing to THINK from the start; no gold, THINK output or reviewer information at answer time.
Retired / tested families (need something new): two-sample agreement (E-0232), executable check + 1 retry (E-0266), stored
NBS -> THINK replay (E-0265), spec-first (E-0267), one-edit repair (E-0269), source-derived integer domains (E-0284),
first-attempt certificate trigger (E-0285), whitelist decoding (E-0283), plain-Python search (E-0286), joint coefficient
binding on DET IRs (E-0287), released class hints (E-0288), activation links on DET (E-0289); 0-token API PATCH (-4..-5 pt, E-0290 p1).

## Area 1 — answer-time detection and one-repair fixing of a single formulation defect in a program that runs (coefficient,
## constraint sense, missing bound, wrong aggregation) on the units still wrong after FACT, without thinking
## Area 2 — what THINK's correct program differs in from the persistent FACT program, and which of those differences a
## non-thinking procedure can find from the problem text and the program alone (terminal NBS included)

- Families: CHEAP; FACT-1..7 (reference round per cell: FACT-7 q4b OptiBench, FACT-5 q4b MAMO / q8b optc, FACT-3 others); FRESH; FB-1>T; THINK; DET; NATIVE-first.
- New fact: E-0291 p1 (stored rows, 15 cells): among units wrong at the reference round, THINK solves 3.6-26 pt of all units (q8b 14-26 pt, goss BWOR 19.9, goss optc 18.8); another stored cheap arm is right on 0.6-7.4 pt (oracle, no selector); an LLM reviewer who saw THINK's correct program called 40-95% of the THINK-only rescues a single defect (20 labels per cell, hindsight); damage unmeasured.
- New fact: E-0291 p1: persistent failures split per cell into invented API / other runtime / wrong NBS accepted / silent number (q8b optc 49/70/100/99 of 318; goss BWOR 0/0/31/92 of 123); terminal NBS 17-38% of persistent units in Qwen hard cells.
- New fact: Codex Result reading of E-0291 (process/readings/E-0291-p1): proposes one frozen answer-time coefficient-consistency repair on gpt-oss BWOR (41 silent-number THINK rescues, 7 coefficient judgments of 20), full cell incl. initially right outputs, damage counted.
- New fact: E-0290 p1: e x rho (name repeated after its fact) 8.9 pt q4b MAMO, 9.5 q4b OptiBench, 0.5 q8b MAMO.
WARN: observations.md copied unordered (the PI did not prepare scouts/261216-0408-B2fV/observations.md)) | [1 gaps](scouts/261216-0408-B2fV/codex.md) (bridge 1) | [1 gaps](scouts/261216-0408-B2fV/claude.md) (bridge 1) | [claude](scouts/261216-0408-B2fV/gate_claude.md): 0 / 0 / 0 / 1<br>[codex](scouts/261216-0408-B2fV/gate_codex.md): 0 / 0 / 0 / 0 | claude: incremental 1; codex: ; split 0 | 0 |
| 261216-0212-PypB (claude=literature codex=observations | areas: API knowledge; code generation; membership inference; training data frequency; library hallucination; tool documentation
# Batch areas (2026-12-16 02:2x; component moved by the spent-search rule: G-25 add-on directions spent, decision row D-g25-spent)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers; deliverable D4 (CHARTER 1.1, G-13 / G-14): evidence for the story "small models' code fails on solver APIs
they saw little in training, and checked facts fix exactly those", against a control. Authorized as a test on STORED rows
only (CHARTER 1.3, P1): no new generations unless a gate prices one. Per task x model, never pooled.
Out of scope: trained / specialist OR models; routing to THINK from the start. Rejected families as in the previous batch.

## Area 1 — measuring a model's exposure to an API symbol without its training data: corpus frequency proxies (public code
## counts, library version history), the model's own likelihood / surprisal of the symbol, membership-inference style signals
## Area 2 — attributing a repair's gain to information the model lacked: per-symbol FACT-minus-FRESH gain vs exposure, with a
## control that separates exposure from symbol difficulty, frequency in the prompt, or receiver type

- Families: (1) CHEAP; (2) FACT-1..7 (fact-checked re-solve rounds); (3) FRESH (new draw, same budget); (4) FRAME (format-only control, E-0264); (5) THINK.
- New fact: E-0264 (audited): Qwen3-4B MAMO FACT-1 - FRAME-1 +17.9 pt (missing-member failures); q8b +6.0 HOLD; facts' truth not isolated.
- New fact: E-0282 p1: about half of MAMO / OptiBench invention rounds repeat a flagged symbol (Solver.INFINITY recurs 232 times after its fact); optc / LogiOR mostly new symbols each round.
- New fact: E-0283 p2: whitelist decoding barely lowers first-pass invented members (219/384 q4b optc) - receivers untyped.
- New fact: E-0258 stored rows hold per-unit failing symbols, facts and outcomes for CHEAP, FACT-1..3, FRESH on 5 tasks x 3 models x 3 seeds; E-0273/E-0278/E-0281 extend FACT to 7 rounds.
WARN: only 8 papers in the slice (< 10): consider a literature reader first
WARN: observations.md copied unordered (the PI did not prepare scouts/261216-0212-PypB/observations.md)) | [1 gaps](scouts/261216-0212-PypB/codex.md) (bridge 1) | [1 gaps](scouts/261216-0212-PypB/claude.md) (bridge 1) | [claude](scouts/261216-0212-PypB/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261216-0212-PypB/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261216-0010-Cou3 (codex=literature claude=observations | areas: problem comprehension; quantity extraction; unit consistency; entity linking; semantic parsing; optimization modeling
# Batch areas (2026-12-16 00:2x; user direction G-25: fix what 3-7 fact-checked re-solve rounds still miss; D-119, D-128)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench, BWOR, LogiOR, optc), standard
no-check setting (CHARTER 3a, 3e). Out of scope: routing hard problems to THINK from the start; more than one repair
for a new method. Rejected or retired families (need something new to return): two-sample agreement (E-0232),
executable check + 1 retry (E-0266), stored NBS -> THINK replay (E-0265), spec-first no-think (E-0267), one-edit repair
(E-0269), source-derived domains (E-0284), solver-certificate feedback (E-0285), real-API decoding (E-0283),
plain-Python predicate + search (E-0286), joint coefficient binding (E-0287).
Component: FORMULATION again, narrowed by two new measurements to READING the problem (quantities, ranges, units,
which decisions are linked); if this batch adopts nothing, the formulation component is spent (PROCESS spent-search rule).

## Area 1 — reading the problem before modeling: quantity, unit and range extraction; entity / decision linking
## (which decision drives which constraint); detecting a structurally missing link, for small models without thinking
## Area 2 — what part of thinking mode's correct first formulation (THINK fixes 8-55% of loop misses, mostly by a
## correct formulation early in its reasoning) is a reading step a cheaper procedure could supply, charged at full tokens

- Families: (1) direct solver code + fact-checked re-solve rounds (CHEAP, FACT-1..7); (2) code + execution-feedback repair then THINK (FB-1>T); (3) thinking mode (THINK); (4) model-written IR + deterministic lowering (DET, E-0268); (5) NATIVE-first (E-0280).
- New fact: E-0286 p1 (dev, unaudited): plain-Python predicates + deterministic search execute more often than direct CP-SAT code on Qwen3-4B (94/61/56% vs 31/33/28% on BWOR/LogiOR/optc) but nearly every executed answer is silent wrong (14/15, 11/11, 14/14), from invented integer ranges and mixed units; below the measured hull in 5 of 6 cells.
- New fact: E-0287 p1 (dev, unaudited): of 34 DET misses on Qwen3-4B MAMO (N 131), 7 are fixable by one text-number substitution, 2 (coincidental) need joint agreement, 24 are structurally broken (17 never compile, 3 facility-location IRs miss the open-to-ship link); 3 wrong gold keys.
- New fact: E-0282 p1: silent-wrong labels (300 problems): missing constraint 89, coefficient/unit 74, extra constraint 36, integrality 28, misread data 19, objective sense 10.
WARN: only 8 papers in the slice (< 10): consider a literature reader first
WARN: observations.md copied unordered (the PI did not prepare scouts/261216-0010-Cou3/observations.md)) | [1 gaps](scouts/261216-0010-Cou3/codex.md) (bridge 1) | [1 gaps](scouts/261216-0010-Cou3/claude.md) (bridge 1) | [claude](scouts/261216-0010-Cou3/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261216-0010-Cou3/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261215-1945-Mw2G (claude=literature codex=observations | areas: formulation verification; constraint extraction; test-time compute; self-refinement; program synthesis; optimization modeling
# Batch areas (2026-12-15 19:5x; user direction G-25: fix what 3-7 fact-checked re-solve rounds still miss; D-119, D-125)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench, BWOR, LogiOR, optc), standard
no-check setting (CHARTER 3a, 3e). Out of scope: routing hard problems to THINK from the start (D-110); more than one
repair for a new method (D-123). Rejected or retired families (need something new to return): two-sample agreement
(E-0232), executable check + 1 retry (E-0266), stored NBS -> THINK replay (E-0265), spec-first no-think (E-0267),
one-edit repair (E-0269), source-derived domains (E-0284), solver-certificate feedback (E-0285), real-API decoding (E-0283).
Component moved (PROCESS spent-search rule): the last two batches on API grounding / repair adopted nothing; this batch
is on the FORMULATION component.

## Area 1 — missing / wrong constraints and coefficients in programs that run (the dominant residual after the loop)
## Area 2 — what thinking mode adds to the formulation (it fixes 8-55% of loop misses) that a cheaper, non-thinking
## procedure could supply (structure, enumeration, integer typing), charged at full tokens

- Families: (1) direct solver code + fact-checked re-solve rounds (CHEAP, FACT-1..7); (2) code + execution-feedback repair then THINK (FB-1>T); (3) thinking mode (THINK); (4) model-written IR + deterministic lowering (DET, E-0268).
- New fact: E-0283 p2 (unaudited): decoding restricted to real API members ties the hull (+0.35 pt) on q4b optc / LogiOR; invented-API first passes barely fall (219/384); THINK on q4b LogiOR 18.1% vs every cheap arm <= 8.7%.
- New fact: E-0284 p1: on DET-wrong rows (q4b/q8b MAMO 131, OptiBench 40) making variables integer fixes 0; DET-wrong MAMO rows are transcription, missing constraints, missing objective terms, TSP structure.
- New fact: E-0282 p1: silent-wrong labels (300 problems): missing constraint 89, coefficient/unit 74, extra constraint 36, integrality 28, misread data 19, objective sense 10; ceiling (no stored arm solves) q4b optc 59%, q4b OptiBench 36%, q8b optc 33%.
- New fact: E-0281 (audited): fact-checked loop saturates by round 5 in 14 of 15 cells.
WARN: observations.md copied unordered (the PI did not prepare scouts/261215-1945-Mw2G/observations.md)) | [1 gaps](scouts/261215-1945-Mw2G/codex.md) (bridge 1) | [1 gaps](scouts/261215-1945-Mw2G/claude.md) (bridge 1) | [claude](scouts/261215-1945-Mw2G/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261215-1945-Mw2G/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | 0 |
| 261215-1533-40UV (codex=literature claude=observations | areas: formulation; code repair; self-verification; solver API grounding; constrained decoding; integer programming; program synthesis
# Batch areas (2026-12-15; user direction G-25: what rounds 3-7 of fact-checked re-solving still miss, and how to fix it; D-119, D-125)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model (MAMO, OptiBench, BWOR, LogiOR, optc), standard
no-check setting (CHARTER 3a, 3e). Out of scope: routing hard problems to THINK from the start (D-110); more than one
repair for a new method (D-123); two-sample agreement (E-0232 KILL); stored-row NBS -> THINK replay (E-0265 infeasible);
generic executable check + 1 retry (E-0266 infeasible: 46-82% false flags).

## Area 1 — silent wrong answers left after the fact-checked loop (46-100% of the residual per cell; formulation errors:
## missing constraint, wrong coefficient/unit, integrality; and No-Best-Solution status lines accepted as answers)
## Area 2 — invented solver API symbols that recur after the model is told they are wrong (about half of invention rounds
## on MAMO/OptiBench), and library switching between rounds on the hard tasks
## Area 3 — what thinking mode's programs do that the loop's programs do not (integer variables, enumeration without a
## solver, other libraries), obtainable without paying thinking tokens on every problem

- Families: (1) direct solver code + fact-checked re-solve rounds (CHEAP, FACT-1..7; E-0258, E-0273, E-0278, E-0281 rows); (2) code + execution-feedback repair then THINK (FB-1>T; E-0239/E-0243); (3) thinking mode (THINK; E-0239 Qwen, E-0258 raw_tmed gpt-oss).
- New fact: E-0278 (audited pass): rounds 4-5 add >= 2 pt only in q4b MAMO/OptiBench (E-0273) and q8b optc (+2.86 [+1.30,+4.95]); 0-1.5 pt elsewhere. E-0281 (unaudited): rounds 6-7 add +0..+2.5 pt (q4b OptiBench +2.48).
- New fact: E-0282 p1 (unaudited): residual after round 5 is mostly silent wrong (q4b 46-74%, q8b 59-90%, gpt-oss 90-100%); 17-51% of those are the program's No-Best-Solution line accepted as an answer; half of MAMO/OptiBench invention rounds repeat a flagged symbol (Solver.INFINITY); THINK solves 8-55% of the misses with IntVar, enumeration or other libraries; ceiling 33-59% on q4b/q8b optc and q4b OptiBench.
- New fact: THINK vs FACT-5 per cell (stored rows): THINK more accurate by 10-20 pt on Qwen BWOR/LogiOR/optc and q8b OptiBench, by 4-12 pt on gpt-oss OptiBench/BWOR/optc, at 1.4-3.7x (Qwen) / ~2x (gpt-oss) the tokens; FACT-5 ahead on MAMO (all models) and gpt-oss LogiOR.
WARN: observations.md copied unordered (the PI did not prepare scouts/261215-1533-40UV/observations.md)) | [1 gaps](scouts/261215-1533-40UV/codex.md) (bridge 1) | [2 gaps](scouts/261215-1533-40UV/claude.md) (bridge 2) | [claude](scouts/261215-1533-40UV/gate_claude.md): 0 / 0 / 1 / 2<br>[codex](scouts/261215-1533-40UV/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 2; codex: ; split 0 | 0 |
| 261215-1114-okjS (claude=literature codex=observations | areas: solver API grounding; constrained decoding; code repair; nonlinear; global solver; formulation
# Batch areas (2026-12-15; user directions G-23, G-24, D-111, D-118, D-119, D-125)
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model, standard no-check setting (CHARTER 3a, 3e).
Out of scope: routing hard problems to THINK from the start (D-110); more than one repair for a new method (D-123).

## Area 1 — invented solver API calls that survive repair (frontier: FACT-k fact-checked re-solve; open: why facts about
## the wrong call do not stop the next invention, and what removes it at fewer tokens)
## Area 2 — nonlinear OR problems for small models: global-solver ingestion of the model's own formulation vs model-written
## code (open: no confirmatory cascade test; corrected-key OptiBench only)

- New fact: E-0273 (audited pass, all problems x seeds 1-3): FACT-5 minus FACT-3 q4b MAMO +4.37 [+3.46,+5.34] (+332 tok),
  q4b OptiBench +3.80 [+2.31,+5.45] (+829 tok); q8b MAMO +1.58, OptiBench +0.83. 4B MAMO round 5: 170 of 241 reached
  units still fail with an invented API call (round 1: 690 of 1380); e.g. mamo_easy-17 repeats solver.INFINITY after a
  fact about that symbol. 4B gains ~+2 pt per extra round, not saturated.
- New fact: E-0274 p1 / E-0275 p1-p2 (dev, unaudited): SCIP native ingestion of the model's IR answers 16/18 nonlinear-term
  compile failures, 8/18 at gold, vs 0/18 for fallback model code; clean re-execution of 748 stored control programs
  changed 0 triggers. Confirmatory design ended at the review cap: needs the cascade outcome as estimand, a common solver
  envelope (fallback code vs SCIP), a routing-only claim (E-0276 review_1).
- New fact (PI re-score, unaudited): 75 of the 202 project OptiBench IDs are outside the corrected-key keep list and score
  far lower (FACT-3 20-24% vs 37-57%); any new OptiBench test uses corrected-key IDs (403 in nlp_data/clean_or).
WARN: no '- Families:' line in scouts/261215-1114-okjS/areas.md: a method batch first lists up to three standard recipe families with their measured rows (PROCESS.md 'Standard families first')) | [1 gaps](scouts/261215-1114-okjS/codex.md) (bridge 1) | [1 gaps](scouts/261215-1114-okjS/claude.md) (bridge 1) | [claude](scouts/261215-1114-okjS/gate_claude.md): 0 / 0 / 0 / 2<br>[codex](scouts/261215-1114-okjS/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | C-0391 |
| 261215-0410-IRlw (codex=literature claude=observations | areas: optimization; formulation; compiler; nonlinear; solver; verification; translation
# Batch areas (2026-12-15; user directions G-23, G-24, D-111, D-118, D-119)
Scope (user words, verbatim): "그니까 think 는 토큰을 쓰면 단순 오류로 틀리는 거 말고를 고치는데 이거를 어떻게 반영할 수 있냐니까?" (G-24)
/ "필요하면 기존 아이디어 중에 좀 유망했던거 다시 프로세스 밟아봐" (D-118) / "코덱스를 같이 쓰든가 해 너만 제안하지 말고" (D-119).
Out of scope: routing hard problems to THINK from the start (D-110); more than one repair for a new method (D-116).
Goal: idea 1 (process/frontier.md): small general models Qwen3-4B / 8B, gpt-oss-20b, training-free, OR word problems to
solver answers, accuracy vs all input + output tokens per task x model, standard no-check setting (CHARTER 3a, 3e).

## Area 1 — formulation-to-solver translation by a deterministic compiler (frontier: IR2Solve arXiv:2608.02641 §4.4,
## open: LLM vs deterministic lowering untested by them; our E-0268 measured it)
## Area 2 — what limits a model-written formulation IR on harder tasks (nonlinear terms, undefined symbols, indices) and
## the token cost of the IR call itself

- Families: (1) direct solver code + one repair (CHEAP, FACT-1, FB-1>T; E-0258 rows); (2) formulate-then-code (SPEC,
  E-0267, measured: below CHEAP); (3) scalar IR + deterministic lowering (DET, E-0268, measured on dev); full THINK.
- New fact (12-15, E-0268 p1/p2, E-0271 p1, E-0269 p1, E-0272 p1; development, not audited):
  - Same model-written IR, deterministic lowering vs model-written code + one FACT repair: q4b MAMO 74.0 vs 39.7%,
    q8b MAMO 88.5 vs 65.6% (discordant 51/6, 37/7, n 131 each); DET 2,459 / 2,229 tokens; stored FB-1>T on the same
    ids 56.5% @4,289 (q4b), 82.4% @3,320 (q8b); THINK 31.3 / 73.3% @~8k.
  - OptiBench: DET G (no solver answer) 0.30 / 0.43; causes: products of variables, division by variables, powers,
    names the IR never defined; DET 35.0 / 40.0% vs FB-1>T 42.5 / 50.0%.
  - Short thinking (1-2k) before the IR adds no formulation fixes (q8b net 0/11, q4b +2/10 with 24% control damage)
    at ~2.5x tokens; its gains are no-think compile failures.
  - A confirmatory end-to-end contest (DET vs the frontier hull) is not decidable at MAMO's 525 eval problems per
    model (80%-power MDE 4.4-8.1 pt; E-0270 / E-0272 reviews); the same-IR lowering contrast is already settled by the
    dev records (both gates 12-15).
  - One-edit repair of silent wrong answers reaches gold in 2/14 units (E-0269); executable checks flag 46-82% of
    correct runs (E-0266).) | [1 gaps](scouts/261215-0410-IRlw/codex.md) (bridge 1) | [1 gaps](scouts/261215-0410-IRlw/claude.md) (bridge 1) | [claude](scouts/261215-0410-IRlw/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261215-0410-IRlw/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 1, incremental 1; codex: ; split 0 | C-0390 |
| 261215-0221-Ack2 (claude=literature codex=observations | areas: optimization; falsification; verification; formulation; silent; repair; self-debug; reasoning
# Batch areas (2026-12-15; user directions G-23, G-24, D-109..D-111)
Scope (user words, verbatim): "그니까 얼마 안되잖아, 실제로 조용히 틀리는걸 어케 고치지? 생성 2번하고 맞는지 확인하게 하는거?" /
"위 내용 포함하고 다른 아이디어 찾게 관련있는 연구 찾아서 한번 프로세스 밟아봐" / "어려운 문제는 처음부터 THINK로 보내기 <- 이건 버리셈"
(routing hard problems to THINK from the start is out of scope).
Also (G-24, verbatim): "그니까 think 는 토큰을 쓰면 단순 오류로 틀리는 거 말고를 고치는데 이거를 어떻게 반영할 수 있냐니까?"
(= carry what THINK does on silent errors into a cheaper pipeline).
Goal: process/frontier.md "Goal: G-23 / Idea 1" (silent wrong answers: the program runs and prints a wrong answer), small
general models Qwen3-4B / Qwen3-8B / gpt-oss-20b, training-free, standard no-check setting (CHARTER 3a; 3e for what
counts as a check), accuracy vs all input + output tokens per task x model, one repair at most (D-054).

## Area 1 — detecting silent wrong answers without gold (frontier rows: falsification battery arXiv:2607.16646;
## behavioral verification ReLoop arXiv:2602.15983; NBS status; open point: no detector measured on these small models)
## Area 2 — repairing a flagged program (frontier rows: neuro-symbolic refinement arXiv:2612.02965; SAC-Opt
## arXiv:2510.05115; NEMO arXiv:2601.21372; open point: no matched-token repair vs one-attempt / FACT / fresh baselines)

Measured baseline record (our units; E-0258 frozen OR panel MAMO 656, OptiBench 202, BWOR 82, LogiOR 92, optc 128
problems x seeds 1-3; experiments/E-0258/results/medium/tests.md, audited E-0258 HOLD; per-unit rows
nlp_data/rloop_raw/E-0258/raw):
- Strongest eligible recipes, accuracy / mean in+out tokens: Qwen3-4B MAMO FACT-1 0.434 / 1519, FB-1>T 0.616 / 4503,
  THINK 0.405 / 8109; Qwen3-4B OptiBench FACT-1 0.226 / 1502, FB-1>T 0.389 / 5924, THINK 0.332 / 8104; Qwen3-8B MAMO
  FACT-1 0.670 / 1322, FB-1>T 0.813 / 3038, THINK 0.785 / 7950; Qwen3-8B OptiBench FACT-1 0.376 / 1239, FB-1>T 0.543 /
  4476, THINK 0.548 / 8068; gpt-oss MAMO FACT-1 0.913 / 994, THINK 0.896 / 2306; gpt-oss OptiBench FACT-1 0.620 /
  1044, THINK 0.683 / 2372; BWOR / LogiOR / optc in tests.md.
- Residual damage: silent wrong = answered but wrong; after the final repair 19-58% of answered runs (d102, not
  audited: experiments/E-0258/results/post_d102/d102_results.md "Q3"). Where: per cell in that table (e.g. Qwen3-4B
  MAMO 319 of 1066 answered; Qwen3-8B OptiBench 117 of 260; gpt-oss OptiBench 51 of 98).
- Program's own "No Best Solution" output: precision 0.82-1.00 on wrong answers, recall 13-81% of silent wrong, 1.6-17%
  of all problem-seeds (E-0265 results/probes/p1.md, not audited).
- Agreement between two generations as the check: E-0232 KILL -3.8 pt vs control hull (audited); E-0243 FB-1-AGREE won
  0 of 15 cells (Qwen3-4B MAMO -12.0 pt); E-0214 dual-view agreement AUROC 0.863, gain +4.3 pt [-1, +12] at ~55k extra
  tokens / problem (audited HOLD).
- New fact: E-0265 p1 (12-14) — NBS-triggered THINK replay cannot reach a 3 pt MDE in any cell; E-0264 (12-13, audited)
  the fact block's 4B MAMO gain is on missing-member crashes, not silent errors.

- New fact (12-15, since the 12-14 batch; E-0266 p4-p9, E-0267 p1, not audited):
  - THINK fixes CHEAP silent-wrong units: q4b MAMO 52/175, OptiBench 28/93; q8b MAMO 107/204, OptiBench 88/210; goss
    MAMO 46/106, OptiBench 45/141, BWOR 32/100, LogiOR 22/90, optc 59/112 (Qwen hard tasks partial); control damage 0-3/40.
  - Reading of 198 THINK reasoning texts: the decisive step is a correct first statement of the formulation (Qwen
    17-19 of 20 per cell, gpt-oss 28-31 of 40), explicit self-correction 0-3; at 5-12% of the reasoning (Qwen).
    Reasoning length and "wait"-cues do not separate fixed from not fixed. Cutting THINK there keeps 8/27 fixes.
  - E-0267 dev (seed 1): "spec first, then code" in one no-thinking response is <= CHEAP on Qwen MAMO (17.6 vs 19.1,
    38.2 vs 43.5), breaks CHEAP-right units 18/25, 28/57 (runtime API errors), fixes CHEAP silent-wrong 0-1 of 11-12.
    In 26 units THINK fixed and SPEC did not, the written spec was correct in 11, same error as CHEAP 5, different 3,
    incomplete 3, missing 4; the code did not implement the correct spec (e.g. spec sum_j x_ij <= C_i y_i, code
    0 <= sum_j x_ij - C_i y_i <= C_i); BWOR specs 0/6 fully correct (sequential, priority, logical structures).
  - gs07 sandbox artifact (RLIMIT_NPROC) fixed; stored E-0264/E-0265 gs07 rows may carry it.

- Families: (standard recipe families most likely to change this decision; measured rows on our units)
  1. Reasoning mode (THINK; FB-1>T = one tool-feedback repair then THINK): measured, rows above / E-0258 tests.md.
  2. Formulate-then-code in one pass (OptiMUS / Chain-of-Experts style structured spec): measured 12-15 on dev
     (E-0267 p1): below CHEAP on Qwen MAMO.
  3. Post-hoc requirement / formulation verification of the generated program with targeted repair (SAC-Opt
     arXiv:2510.05115, neuro-symbolic refinement arXiv:2612.02965, falsification battery arXiv:2607.16646): no
     measured row on our units (E-0266 p1's executable assignment check is the nearest: flags 46-82% of correct runs).
  Excluded: two-sample agreement (E-0232 KILL, E-0243), routing to THINK from the start (D-110), training (charter).) | [1 gaps](scouts/261215-0221-Ack2/codex.md) (bridge 1) | [2 gaps](scouts/261215-0221-Ack2/claude.md) (bridge 2) | [claude](scouts/261215-0221-Ack2/gate_claude.md): 0 / 0 / 2 / 1<br>[codex](scouts/261215-0221-Ack2/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 2, incremental 1; codex: ; split 0 | C-0388, C-0389 |
| 261214-1905-RSWS (codex=literature claude=observations | areas: optimization; falsification; verification; formulation; silent; repair; self-debug
# Batch areas (2026-12-14; user direction G-23, D-109, D-110)
Scope (user words, verbatim): "그니까 얼마 안되잖아, 실제로 조용히 틀리는걸 어케 고치지? 생성 2번하고 맞는지 확인하게 하는거?" /
"위 내용 포함하고 다른 아이디어 찾게 관련있는 연구 찾아서 한번 프로세스 밟아봐" / "어려운 문제는 처음부터 THINK로 보내기 <- 이건 버리셈"
(routing hard problems to THINK from the start is out of scope).
Goal: process/frontier.md "Goal: G-23 / Idea 1" (silent wrong answers: the program runs and prints a wrong answer), small
general models Qwen3-4B / Qwen3-8B / gpt-oss-20b, training-free, standard no-check setting (CHARTER 3a; 3e for what
counts as a check), accuracy vs all input + output tokens per task x model, one repair at most (D-054).

## Area 1 — detecting silent wrong answers without gold (frontier rows: falsification battery arXiv:2607.16646;
## behavioral verification ReLoop arXiv:2602.15983; NBS status; open point: no detector measured on these small models)
## Area 2 — repairing a flagged program (frontier rows: neuro-symbolic refinement arXiv:2612.02965; SAC-Opt
## arXiv:2510.05115; NEMO arXiv:2601.21372; open point: no matched-token repair vs one-attempt / FACT / fresh baselines)

Measured baseline record (our units; E-0258 frozen OR panel MAMO 656, OptiBench 202, BWOR 82, LogiOR 92, optc 128
problems x seeds 1-3; experiments/E-0258/results/medium/tests.md, audited E-0258 HOLD; per-unit rows
nlp_data/rloop_raw/E-0258/raw):
- Strongest eligible recipes, accuracy / mean in+out tokens: Qwen3-4B MAMO FACT-1 0.434 / 1519, FB-1>T 0.616 / 4503,
  THINK 0.405 / 8109; Qwen3-4B OptiBench FACT-1 0.226 / 1502, FB-1>T 0.389 / 5924, THINK 0.332 / 8104; Qwen3-8B MAMO
  FACT-1 0.670 / 1322, FB-1>T 0.813 / 3038, THINK 0.785 / 7950; Qwen3-8B OptiBench FACT-1 0.376 / 1239, FB-1>T 0.543 /
  4476, THINK 0.548 / 8068; gpt-oss MAMO FACT-1 0.913 / 994, THINK 0.896 / 2306; gpt-oss OptiBench FACT-1 0.620 /
  1044, THINK 0.683 / 2372; BWOR / LogiOR / optc in tests.md.
- Residual damage: silent wrong = answered but wrong; after the final repair 19-58% of answered runs (d102, not
  audited: experiments/E-0258/results/post_d102/d102_results.md "Q3"). Where: per cell in that table (e.g. Qwen3-4B
  MAMO 319 of 1066 answered; Qwen3-8B OptiBench 117 of 260; gpt-oss OptiBench 51 of 98).
- Program's own "No Best Solution" output: precision 0.82-1.00 on wrong answers, recall 13-81% of silent wrong, 1.6-17%
  of all problem-seeds (E-0265 results/probes/p1.md, not audited).
- Agreement between two generations as the check: E-0232 KILL -3.8 pt vs control hull (audited); E-0243 FB-1-AGREE won
  0 of 15 cells (Qwen3-4B MAMO -12.0 pt); E-0214 dual-view agreement AUROC 0.863, gain +4.3 pt [-1, +12] at ~55k extra
  tokens / problem (audited HOLD).
- New fact: E-0265 p1 (12-14) — NBS-triggered THINK replay cannot reach a 3 pt MDE in any cell; E-0264 (12-13, audited)
  the fact block's 4B MAMO gain is on missing-member crashes, not silent errors.) | [1 gaps](scouts/261214-1905-RSWS/codex.md) (bridge 1) | [1 gaps](scouts/261214-1905-RSWS/claude.md) (bridge 1) | [claude](scouts/261214-1905-RSWS/gate_claude.md): 0 / 0 / 1 / 1<br>[codex](scouts/261214-1905-RSWS/gate_codex.md): 0 / 0 / 0 / 0 | claude: moderate 2; codex: ; split 0 | 0 |
| 261206-0006-novelty | – | [0 gaps](scouts/261206-0006-novelty/claude.md) | – | – | 0 |

Last 30 batches: 23 gate verdicts, 0 PASS, 0 candidates the two gates split on, 5 adopted.

Adopted claims by gate class: 

## All experiments

| ID | Title | Outcome | Verdict | Audit | GPU-h |
|---|---|---|---|---|---|
| [E-0296](experiments/E-0296/) |  | – | – | – | 0.13 |
| [E-0295](experiments/E-0295/) |  | – | – | – | 0.00 |
| [E-0294](experiments/E-0294/) |  | – | – | – | 0.00 |
| [E-0293](experiments/E-0293/) |  | – | – | – | 0.00 |
| [E-0292](experiments/E-0292/) |  | – | – | – | 3.09 |
| [E-0291](experiments/E-0291/) |  | – | – | – | 0.00 |
| [E-0290](experiments/E-0290/) |  | – | – | – | 0.53 |
| [E-0289](experiments/E-0289/) |  | – | – | – | 0.00 |
| [E-0288](experiments/E-0288/) |  | – | – | – | 0.00 |
| [E-0287](experiments/E-0287/) |  | – | – | – | 0.00 |
| [E-0286](experiments/E-0286/) |  | – | – | – | 0.70 |
| [E-0285](experiments/E-0285/) |  | – | – | – | 0.00 |
| [E-0284](experiments/E-0284/) |  | – | – | – | 0.00 |
| [E-0283](experiments/E-0283/) |  | – | – | – | 2.60 |
| [E-0282](experiments/E-0282/) |  | – | – | – | 0.00 |
| [E-0281](experiments/E-0281/) | FACT re-solve rounds 6-7 where FACT-5 is still cheaper than THINK (all task x m… | done | kill | pass (promote) | 2.73 |
| [E-0280](experiments/E-0280/) |  | – | – | – | 0.10 |
| [E-0279](experiments/E-0279/) |  | – | – | – | 0.97 |
| [E-0278](experiments/E-0278/) | FACT re-solve rounds 4-5 on the remaining cells: Qwen3-4B / 8B on BWOR, LogiOR,… | done | kill | pass (promote) | 2.63 |
| [E-0277](experiments/E-0277/) | OptiBench corrected-key re-score of stored verdicts (fact probe) | – | – | – | 0.00 |
| [E-0276](experiments/E-0276/) | Native global-solver lowering of the model's nonlinear IR vs DET->FALLBACK and … | – | – | – | 0.00 |
| [E-0275](experiments/E-0275/) | Native global-solver lowering of the model's nonlinear IR vs DET->FALLBACK and … | – | – | – | 0.00 |
| [E-0274](experiments/E-0274/) |  | – | – | – | 0.17 |
| [E-0273](experiments/E-0273/) | FACT re-solve rounds 4-5 (user-assigned baseline, D-120) | – | – | pass (hold) | 1.33 |
| [E-0272](experiments/E-0272/) | Model-written scalar IR + deterministic lowering vs the one-repair frontier (Qw… | – | – | – | 0.00 |
| [E-0271](experiments/E-0271/) |  | retired (… | – | – | 0.54 |
| [E-0270](experiments/E-0270/) | Model-written scalar IR + deterministic lowering vs the one-repair frontier (Qw… | – | – | – | 0.00 |
| [E-0269](experiments/E-0269/) |  | – | – | – | 0.00 |
| [E-0268](experiments/E-0268/) |  | – | – | – | 0.44 |
| [E-0267](experiments/E-0267/) | E-0267 · Can a compact formulation recover THINK’s silent-error fixes? | abandoned | – | – | 0.00 |
| [E-0266](experiments/E-0266/) | E-0266 · Executable assignment check + one fresh retry for silent wrong OR prog… | infeasible | – | – | 9.63 |
| [E-0265](experiments/E-0265/) | E-0265 · Does a program's own «No Best Solution» output tell us when to spend t… | infeasible | – | – | 0.00 |
| [E-0264](experiments/E-0264/) | E-0264 · Frame-only control for FACT's information effect (D-104) | done | hold | pass (hold) | 1.27 |
| [E-0263](experiments/E-0263/) | E-0263 · One fact re-solve after a failed THINK solve (D-102 P2) | – | – | – | 0.00 |
| [E-0262](experiments/E-0262/) | E-0262 · Solver-status trigger and status facts for the fact re-solve on hard O… | – | – | – | 0.00 |
| [E-0261](experiments/E-0261/) | E-0261 · Better replacement selection in the fact block (FACT-v3) vs E-0258 FAC… | stopped (… | – | – | 3.28 |
| [E-0260](experiments/E-0260/) | E-0260 · What the extra thinking tokens are spent on (Qwen3-8B, descriptive; us… | done (des… | – | – | 0.78 |
| [E-0259](experiments/E-0259/) | E-0259 · Verified tool facts injected into the thinking stream (no restart), Qw… | done (par… | – | – | 39.93 |
| [E-0258](experiments/E-0258/) | E-0258 · Repeat the fact-only re-solve up to 3 times, with usage facts (signatu… | done (FRE… | hold | – | 37.72 |
| [E-0257](experiments/E-0257/) | E-0257 · An automatic tool card built from the model's own API errors: fewer to… | abandoned | – | – | 1.21 |
| [E-0256](experiments/E-0256/) | E-0256 · Tool-loop OR specialists under a 2-turn, token-budgeted loop: our chea… | abandoned | – | – | 0.23 |
| [E-0255](experiments/E-0255/) | E-0255 · Why tool-loop OR specialists are wrong (STORM-4B, PEARL-4B), per task … | done (des… | none | – | 0.00 |
| [E-0254](experiments/E-0254/) | E-0254 · Single-shot OR specialists: extra samples only when needed vs always-k… | abandoned | – | – | 15.87 |
| [E-0253](experiments/E-0253/) | E-0253 · Keep the specialist's accuracy at fewer tokens: STORM-Qwen3-4B self-ca… | – | – | – | 8.95 |
| [E-0252](experiments/E-0252/) | E-0252 · Idea-1 inference on top of small trained OR models (SIRL-COPT-7B, OptM… | abandoned | – | – | 4.05 |
| [E-0251](experiments/E-0251/) | E-0251 · Routing silent wrong answers to THINK: (A) "No Best Solution" as a vis… | done | hold | – | 1.46 |
| [E-0250](experiments/E-0250/) | E-0250 · Idea 1 on Ministral 3 8B (non-Qwen, 2026; instruct = CHEAP, reasoning … | abandoned | – | – | 2.59 |
| [E-0249](experiments/E-0249/) | E-0249 · Why FB-1>T falls below THINK outside MAMO: loss decomposition per task… | – | none | – | 0.00 |
| [E-0248](experiments/E-0248/) | E-0248 · Facts as decoding constraints, and a whole-program API check before ru… | hold | hold | pass (hold) | 12.38 |
| [E-0247](experiments/E-0247/) | E-0247 · Tool fact extractor v2: correct import paths and real overloads (CPU, … | done (gat… | none | – | 0.00 |
| [E-0246](experiments/E-0246/) | E-0246 · Fresh solve with the tool facts, without the failed code (FRESH+FB), p… | hold | hold | pass (hold) | 9.89 |
| [E-0245](experiments/E-0245/) | E-0245 · Why non-Qwen small models do not repair with the facts (descriptive, C… | done (des… | – | – | 0.00 |
| [E-0244](experiments/E-0244/) | E-0244 · Does tool-sourced one-repair feedback (FB-1) beat execution-feedback r… | hold | hold | pass (hold) | 6.12 |
| [E-0243](experiments/E-0243/) | E-0243 · FB-1 with a thinking fallback (use THINK only when needed), offline re… | promote | promote | pass (promote) | 0.00 |
| [E-0242](experiments/E-0242/) | E-0242 · Does tool-sourced one-repair feedback (FB-1) beat execution-feedback r… | hold | hold | pass (hold) | 3.14 |
| [E-0241](experiments/E-0241/) | E-0241 · Does the repair feedback point at the fix? Offline actionability of FB… | done (des… | none | – | 0.00 |
| [E-0240](experiments/E-0240/) | E-0240 · Small trained OR models as reference rows for the small-model tables (… | done (des… | none | – | 13.63 |
| [E-0239](experiments/E-0239/) | E-0239 · Tool-sourced repair feedback on small models vs execution-feedback age… | promote | promote | pass (promote) | 16.25 |
| [E-0238](experiments/E-0238/) | E-0238 · Small-model failure causes from STORED rows (descriptive, CPU only; D-… | done (des… | – | – | 0.00 |
| [E-0237](experiments/E-0237/) | E-0237 · Natural-language (no-code) baselines on the five OR tasks (descriptive… | done (des… | none | – | 48.05 |
| [E-0236](experiments/E-0236/) | E-0236 · Why small models fail on OR program synthesis (descriptive; D-042) | – | none | – | 20.87 |
| [E-0235](experiments/E-0235/) | E-0235 · Baseline models on the five OR tasks under the strict reader (descript… | – | none | – | 28.72 |
| [E-0234](experiments/E-0234/) | E-0234 · Tool-sourced repair feedback vs agents that decide for themselves (Sel… | abandoned | – | – | 21.85 |
| [E-0233](experiments/E-0233/) | E-0233 · Idea 1 as an up-front, tool-built, per-model errata (no examples) insi… | kill | kill | pass (kill) | 9.29 |
| [E-0232](experiments/E-0232/) | E-0232 · Error-type routing without examples vs agents and cascades (idea 1, D-… | kill | kill | pass (kill) | 52.73 |
| [E-0231](experiments/E-0231/) | E-0231 · Failure analysis of no-example cheap OR programs (descriptive; D-036) | – | – | – | 0.00 |
| [E-0230](experiments/E-0230/) | E-0230 · Idea 1 with a cheap, self-built, once-built example pool | – | – | – | 2.71 |
| [E-0229](experiments/E-0229/) | A reference-free semantic gate for the teammate's translation route (method 3 o… | kill | kill | pass (kill) | 0.44 |
| [E-0228](experiments/E-0228/) | Idea 1 consolidated: one method, 3 models x 5 OR tasks, every baseline in every… | hold | hold | pass (hold) | 27.40 |
| [E-0227](experiments/E-0227/) | Conjecture -> refute on small graphs -> prove -> reuse: a self-built, cost-char… | drop | – | – | 0.00 |
| [E-0226](experiments/E-0226/) | Proving the 16 Konig-family lemmas by search over the GIVEN base only (no proje… | diagnostic | kill | pass (kill) | 3.27 |
| [E-0225](experiments/E-0225/) | Link 1 -> 2 on math: train the cheap program with the answer-time check as its … | kill | kill | pass (kill) | 20.24 |
| [E-0224](experiments/E-0224/) | A trained faithfulness verifier to select among autoformalization candidates (m… | hold | hold | – | 1.28 |
| [E-0223](experiments/E-0223/) | Confirm: preference training on countermodel-refuted translations (E-0206 confi… | hold | promote | fail (promote) | 19.35 |
| [E-0222](experiments/E-0222/) | Missing fact + think-on-failure for Lean proving on miniF2F (method 1 extended … | hold | – | – | 5.63 |
| [E-0221](experiments/E-0221/) | Typed parsing into an extended Konig DSL + exact symbolic engine (method 3 exte… | drop | – | – | 0.00 |
| [E-0220](experiments/E-0220/) | Lean statements over the teammate's definitions vs the v3 statement language on… | hold | hold | pass (hold) | 0.47 |
| [E-0219](experiments/E-0219/) | Model-written proof plans for the teammate's Konig route on held-out lemmas (Pa… | hold | – | – | 0.25 |
| [E-0218](experiments/E-0218/) | Statement language v3 and backend for the teammate's 7 remaining Konig tasks (P… | hold | promote | fail (promote) | 0.00 |
| [E-0217](experiments/E-0217/) | Teammate's Konig route on all 12 tasks with gpt-oss-20b + countermodel veto (Pa… | hold | hold | fail (hold) | 0.59 |
| [E-0216](experiments/E-0216/) | One parameterized construction program amortized over four MathConstruct instan… | hold | hold | – | 0.14 |
| [E-0215](experiments/E-0215/) | Goal-swap likelihood contrast to rank proved geometry translations (Part P form… | drop | – | – | 0.00 |
| [E-0214](experiments/E-0214/) | Premise: primal-dual vs within-view agreement as a label-free reward signal on … | hold | hold | pass (hold) | 13.48 |
| [E-0213](experiments/E-0213/) | Primal-dual agreement reward for label-free RL on continuous LP word problems (… | hold | hold | – | 0.00 |
| [E-0212](experiments/E-0212/) | Live Python workspace across a fresh-context restart on Euler (gpt-oss-20b) | kill | kill | fail (kill) | 10.11 |
| [E-0211](experiments/E-0211/) | Confirm countermodel-veto selection on gpt-oss-20b on an enlarged matching panel | kill | kill | pass (kill) | 1.69 |
| [E-0210](experiments/E-0210/) | Worked-example selection on gpt-oss-20b computation attempts | drop | – | – | 0.00 |
| [E-0209](experiments/E-0209/) | Countermodel veto on gpt-oss-20b translations at matched tokens | hold | hold | fail (hold) | 0.08 |
| [E-0208](experiments/E-0208/) | Preregistration — Veto-screened stopping and first-survivor voting on stored E-… | – | none | fail | 0.00 |
| [E-0207](experiments/E-0207/) | Preregistration — Grader-artifact audit of 25 proved-true wrong geometry transl… | drop | – | – | 0.00 |
| [E-0206](experiments/E-0206/) | Preregistration — Preference training on refuted translations vs survivor-only … | hold | hold | fail (hold) | 9.81 |
| [E-0205](experiments/E-0205/) | Preregistration — Screened plurality vs plain plurality and the first-survivor … | – | none | fail | 0.00 |
| [E-0204](experiments/E-0204/) | Preregistration — DPO on refuted translations vs survivor-only SFT (Qwen3-4B, b… | – | none | fail | 0.15 |
| [E-0203](experiments/E-0203/) | Preregistration — Countermodel veto screening pilot (C-0355) | – | none | fail | 0.00 |
| [E-0202](experiments/E-0202/) | Preregistration — Does schema masking after reasoning lower formal-statement fa… | hold | – | – | 3.07 |
| [E-0201](experiments/E-0201/) | Preregistration — Route proof continuation on admitted gaps | hold | hold | – | 0.11 |
| [E-0200](experiments/E-0200/) | Preregistration — MAMO ComplexLP answer-key swap on identical outputs | hold | – | – | 3.58 |
| [E-0199](experiments/E-0199/) | Preregistration — Matched twin theorems: does sharing an edge set add a transla… | hold | – | – | 2.63 |
| [E-0198](experiments/E-0198/) | Preregistration — Does correct length predict 64-draw losses? | hold | hold | – | 8.28 |
| [E-0197](experiments/E-0197/) | Preregistration — First-step completion reward at matched divergence | – | – | – | 0.61 |
| [E-0196](experiments/E-0196/) | Preregistration — Locate decisive Lean translation tokens | hold | – | – | 1.42 |
| [E-0195](experiments/E-0195/) | Preregistration — Source-guard veto screen with replay preflight, geometry | – | kill | pass | 0.00 |
| [E-0194](experiments/E-0194/) | Preregistration — Grader-artifact audit of the 25 proved-true geometry "errors" | – | none | fail | 0.00 |
| [E-0193](experiments/E-0193/) | Preregistration — Label-free finish-short LoRA vs a dev-frozen decoding policy … | – | none | fail | 0.44 |
| [E-0192](experiments/E-0192/) | Preregistration — Shared difficulty and restart recovery | – | – | ? | 0.01 |
| [E-0191](experiments/E-0191/) | Preregistration — Final-channel proof extension | – | hold | ? | 0.00 |
| [E-0190](experiments/E-0190/) | Preregistration — Worked-example replacement on logged Euler attempts | – | none | fail | 0.00 |
| [E-0189](experiments/E-0189/) | Preregistration — E-0189: Adjudicated supply for paired proof certification | – | none | fail | 0.00 |
| [E-0188](experiments/E-0188/) | Preregistration — Close E-0172's audit gaps: bound the repair-minus-fresh gain … | – | none | pass | 0.00 |
| [E-0187](experiments/E-0187/) | Preregistration — Can any sampler catch the 27 geometry errors that lattice sea… | – | promote | ? | 0.00 |
| [E-0186](experiments/E-0186/) | Preregistration — Premise-first versus reseeded counterexample search: CPU to f… | – | none | fail | 0.00 |
| [E-0185](experiments/E-0185/) | Preregistration — Live fixed-budget closure on Project Euler | – | – | fail | 37.83 |
| [E-0184](experiments/E-0184/) | Preregistration — Premise-conditioned witness search: can better refutation cov… | – | none | fail | 0.00 |
| [E-0183](experiments/E-0183/) | Preregistration — Premise-conditioned witness search versus the existing genera… | – | none | fail | 0.00 |
| [E-0182](experiments/E-0182/) | Preregistration — Countermodel veto versus first survivor on stored E-0177 draws | – | none | fail | 0.00 |
| [E-0181](experiments/E-0181/) | Preregistration — E-xxxx (id assigned by the engine): is non-thinking translati… | – | none | fail | 0.00 |
| [E-0180](experiments/E-0180/) | Preregistration — E-xxxx (id assigned by the engine): failure classes of non-th… | – | none | fail | 0.00 |
| [E-0179](experiments/E-0179/) | Preregistration — E-0179: non-thinking resampling versus thinking-mode retries … | – | none | fail | 0.00 |
| [E-0178](experiments/E-0178/) | Preregistration — E-0178: boundary-stratified versus ordinary counterexample sa… | – | none | ? | 0.00 |
| [E-0177](experiments/E-0177/) | Preregistration — Do wrong translation meanings concentrate on one class? (orig… | – | hold | ? | 3.22 |
| [E-0176](experiments/E-0176/) | Preregistration — Do wrong translation meanings concentrate on one class? (orig… | – | none | fail | 0.00 |
| [E-0175](experiments/E-0175/) | Preregistration — Symbol-scaffold versus wording decorrelation (C-0319) | – | none | fail | 0.00 |
| [E-0174](experiments/E-0174/) | Preregistration — Wrong-meaning collision across English wordings (C-0318) | – | none | fail | 0.01 |
| [E-0173](experiments/E-0173/) | Preregistration — Meaning-class mass profile and phrasing-breadth vote for form… | – | none | fail | 0.00 |
| [E-0172](experiments/E-0172/) | Preregistration — countermodel repair versus fresh draw after the first veto | – | none | ? | 6.13 |
| [E-0171](experiments/E-0171/) | Preregistration — countermodel-veto self-training versus valid-sample self-trai… | kill | kill | pass (kill) | 6.12 |
| [E-0170](experiments/E-0170/) | Preregistration — premise-witness priority diagnostic on unseen theorems | – | none | pass | 0.78 |
| [E-0169](experiments/E-0169/) | Preregistration — Paraphrase sampling and strength-order selection with a worki… | – | none | fail | 1.02 |
| [E-0168](experiments/E-0168/) | Preregistration — one instance question versus direct comparison | – | none | fail | 0.95 |
| [E-0167](experiments/E-0167/) | Preregistration — premise-witness priority versus first countermodel survivor | – | none | fail | 2.65 |
| [E-0166](experiments/E-0166/) | Preregistration — Paired break certification | – | none | fail | 0.00 |
| [E-0165](experiments/E-0165/) | Preregistration — Paraphrase sampling versus original-wording resampling | – | none | fail | 0.54 |
| [E-0164](experiments/E-0164/) | Preregistration — Strength-order selector versus proof-filtered plurality | – | none | fail | 0.45 |
| [E-0163](experiments/E-0163/) | Preregistration — Paired Part P proof baseline suite | – | hold | pass | 9.01 |
| [E-0162](experiments/E-0162/) | Preregistration — TTRL-style majority-reward RL versus the frozen frontier (pil… | – | – | – | 0.00 |
| [E-0161](experiments/E-0161/) | Preregistration — L1-style length RL versus the frozen frontier (pilot) | – | – | – | 0.00 |
| [E-0160](experiments/E-0160/) | Preregistration — Part B frozen decoding reference | promote | none | pass (promote) | 2.01 |
| [E-0159](experiments/E-0159/) | Preregistration — Part A answering frontier | – | none | ? | 22.63 |
| [E-0158](experiments/E-0158/) | Preregistration — Verify the supply of computed case splits | – | none | ? | 0.00 |
| [E-0157](experiments/E-0157/) | Preregistration — Joint-lateness gate against the restart-to-voting frontier | – | none | fail | 0.00 |
| [E-0156](experiments/E-0156/) | Preregistration — Reveal a computed value before program revision | – | none | fail | 0.00 |
| [E-0155](experiments/E-0155/) | Preregistration — Joint-lateness abstention replay | – | none | fail | 0.00 |
| [E-0154](experiments/E-0154/) | Preregistration — Can three seeds per problem shrink a valid loss certificate? | – | promote | pass | 0.00 |
| [E-0153](experiments/E-0153/) | Preregistration — 4k-token confidence abort on stored Euler attempts | – | none | ? | 0.00 |
| [E-0152](experiments/E-0152/) | Preregistration — Routing headroom among math solving modes | – | none | ? | 0.97 |
| [E-0151](experiments/E-0151/) | Preregistration — calibration cost of sequential certification | – | kill | ? | 0.00 |
| [E-0150](experiments/E-0150/) | Preregistration — abort-only stopping by correct answers per remaining token (E… | – | kill | ? | 0.00 |
| [E-0149](experiments/E-0149/) | Preregistration — SPLIT-SCREEN: can a judged split beat one long proof attempt … | – | none | pass | 0.00 |
| [E-0148](experiments/E-0148/) | Preregistration — Does cross-seed plurality add correctness signal among publis… | – | none | pass | 0.00 |
| [E-0147](experiments/E-0147/) | Preregistration — Label-free finish-short RL versus frozen decoding (pilot) | – | none | fail | 13.26 |
| [E-0146](experiments/E-0146/) | Preregistration — FINUP-6: KL-dosed one-step finish update of Qwen3-4B with a p… | – | none | fail | 10.44 |
| [E-0145](experiments/E-0145/) | Preregistration — FINUP-5: KL-dosed one-step finish update of Qwen3-4B, measure… | – | none | fail | 0.00 |
| [E-0144](experiments/E-0144/) | Preregistration — FINUP-4: dose-corrected, label-controlled one-step finish-onl… | – | none | fail | 5.19 |
| [E-0143](experiments/E-0143/) | Preregistration — PROBE-SKIP CPU screen (medium-effort probe skips cap-bound hi… | – | kill | pass | 0.00 |
| [E-0142](experiments/E-0142/) | Preregistration — STAGE0-GATE-ABORT: completion-risk early abort for proof atte… | – | hold | pass | 0.00 |
| [E-0141](experiments/E-0141/) | Preregistration — TURN-STOP: hazard-priced turn cap vs. uncapped attempt and ca… | – | kill | pass | 0.06 |
| [E-0140](experiments/E-0140/) | Preregistration — OWNADJ-5: scoring redesign for the PI adjudication of the str… | – | none | pass | 0.00 |
| [E-0139](experiments/E-0139/) | Preregistration — ACCOUNTING-SENSITIVITY: overlapping vs non-overlapping re-sen… | – | none | pass | 0.00 |
| [E-0138](experiments/E-0138/) | Preregistration — EFFORT-0: sizing against the registered comparator, census of… | – | none | ? | 0.00 |
| [E-0137](experiments/E-0137/) | Preregistration — OWNADJ-4: PI-adjudicated invalid count among the strict judge… | – | none | fail | 0.00 |
| [E-0136](experiments/E-0136/) | Preregistration — RG1: reminder-gated second attempt versus termination-trigger… | – | hold | ? | 0.00 |
| [E-0135](experiments/E-0135/) | Preregistration — FINUP-3 (redesign of E-0130): does a one-step label-free fini… | – | none | fail | 1.37 |
| [E-0134](experiments/E-0134/) | Preregistration — LENGRADE-R3: repaired known-answer stage for the aligned, gem… | – | hold | pass | 0.00 |
| [E-0133](experiments/E-0133/) | Preregistration — OWNADJ-3: bounded blind audit of the strict judge's precision… | – | none | fail | 0.00 |
| [E-0132](experiments/E-0132/) | Preregistration — CONFFLOOR: token-level confidence signals within Euler pairs … | – | none | fail | 0.00 |
| [E-0131](experiments/E-0131/) | Preregistration — LENGRADE-R2: aligned, gemini-excluded length test of the proo… | – | none | fail | 0.00 |
| [E-0130](experiments/E-0130/) | Preregistration — FINUP-2: does a one-step label-free finish-only LoRA update o… | – | none | fail | 0.00 |
| [E-0129](experiments/E-0129/) | Preregistration — EVALFULL: lossless regrade, two-sided pair census, endpoint r… | – | kill | pass | 0.00 |
| [E-0128](experiments/E-0128/) | Preregistration — OWNADJ: blind adjudication of the strict judge on our own com… | – | – | – | 0.00 |
| [E-0127](experiments/E-0127/) | Preregistration — LENGRADE-R: rubric-matched, within-problem test of length-dep… | – | none | fail | 0.17 |
| [E-0126](experiments/E-0126/) | Preregistration — PGRADE: does the strict offline proof judge's false-accept ra… | – | none | fail | 0.02 |
| [E-0125](experiments/E-0125/) | Preregistration — PCASC: token cost of the gpt-oss-20b to gpt-oss-120b completi… | – | kill | ? | 0.46 |
| [E-0124](experiments/E-0124/) | Preregistration — PFORCE: forced proof at 16k from stored prefixes (kill-or-siz… | – | none | fail | 0.39 |
| [E-0123](experiments/E-0123/) | Preregistration — Prefix vs terminal confidence within problems on the E-0107 E… | – | none | ? | 0.00 |
| [E-0122](experiments/E-0122/) | Preregistration — Any-position printed-gold scan: hindsight ceiling on wrong E-… | – | none | fail | 0.00 |
| [E-0121](experiments/E-0121/) | Preregistration — FINUP: one accumulated finish-only label-free LoRA step of Qw… | – | none | fail | 0.00 |
| [E-0120](experiments/E-0120/) | Preregistration disposition — no experiment admitted | – | none | fail | 0.00 |
| [E-0119](experiments/E-0119/) | Preregistration disposition — no experiment admitted | – | none | fail | 0.00 |
| [E-0118](experiments/E-0118/) | Preregistration disposition — no experiment admitted | – | none | fail | 0.00 |
| [E-0117](experiments/E-0117/) | Preregistration — Printed-value reader replay on the E-0107 Euler bank | – | kill | ? | 0.00 |
| [E-0116](experiments/E-0116/) | Preregistration — NOT ADMITTED: unchanged submission-objective restart | – | none | fail | 0.00 |
| [E-0115](experiments/E-0115/) | Preregistration — RESTART-k accounting and feasibility screen on the E-0107 Eul… | – | hold | ? | 0.00 |
| [E-0114](experiments/E-0114/) | Preregistration — PSCREEN-CAL: calibration bank for restart, medium effort and … | – | none | ? | 2.59 |
| [E-0113](experiments/E-0113/) | Preregistration — First-reminder restart admission screen | – | kill | ? | 0.00 |
| [E-0112](experiments/E-0112/) | Preregistration — Frozen continue-or-force on capped Qwen3-4B attempts (explora… | – | hold | ? | 1.45 |
| [E-0111](experiments/E-0111/) | Preregistration — T08 F1: bounded feedback replay for ONE inside the self-test-… | – | hold | ? | 0.00 |
| [E-0110](experiments/E-0110/) | Preregistration — T08 S0: fresh no-check reader panel (text vs canonical reader… | – | none | ? | 1.78 |
| [E-0109](experiments/E-0109/) | Preregistration — Finite submission-objective restart versus one measured rival | – | none | fail | 0.00 |
| [E-0108](experiments/E-0108/) | Preregistration — PSCREEN-DEV: restart-at-cutoff versus one attempt on a fresh … | – | none | fail | 0.00 |
| [E-0107](experiments/E-0107/) | Preregistration — Pilot 2: fresh logged Euler bank (noise model for the C-0146 … | – | none | pass | 2.88 |
| [E-0106](experiments/E-0106/) | Preregistration — Pilot 1: cap-association probes and fixed-history logprob com… | – | – | ? | 2.03 |
| [E-0105](experiments/E-0105/) | Preregistration — P1: reader-validity comparison on E-0102's panel (T08) | – | – | pass | 0.00 |
| [E-0104](experiments/E-0104/) | Preregistration — P0: preparation and dry run for the reader-validity check (T0… | – | – | pass | 0.00 |
| [E-0103](experiments/E-0103/) | Preregistration — T05 Stage 0 (rev. 79, final): hard-cap truncation replay and … | – | – | pass | 0.00 |
| [E-0102](experiments/E-0102/) | Preregistration — Fresh Qwen3-4B capability and reward screen | – | – | fail | 2.51 |
| [E-0101](experiments/E-0101/) | Preregistration — E-0101: RESTART confirmation on fresh MathConstruct seeds (co… | – | – | – | 0.00 |
| [E-0100](experiments/E-0100/) | Preregistration — E-0100: RESTART confirmation on fresh Euler seeds (confirm ti… | – | – | – | 0.00 |
| [E-0052](experiments/E-0052/) | Preregistration — Stored Euler selector ceilings and fallback decomposition | – | – | ? | 0.00 |
| [E-0051](experiments/E-0051/) | Preregistration — Historical provenance evidence and paired logging | – | – | ? | 0.00 |
| [E-0050](experiments/E-0050/) | Preregistration — Stored MathConstruct matching prerequisites | – | – | ? | 0.00 |
| [E-0049](experiments/E-0049/) | Preregistration — E-0049: Euler identification and precision preparation | – | – | ? | 0.00 |
| [E-0048](experiments/E-0048/) | Preregistration — Project Euler binary failure-partition diagnostic | – | – | ? | 0.00 |
| [E-0047](experiments/E-0047/) | Preregistration — E-0047: GATE-NC (revised after pre-flight), standard NO-CHECK… | – | – | pass | 0.00 |
| [E-0046](experiments/E-0046/) | Preregistration — E-0046: GATE-NC, a token-gated second attempt with a label-fr… | – | – | – | 0.00 |
| [E-0045](experiments/E-0045/) | Preregistration — E-0045: CHK-EUL, execution-based checker vs PHP / ASC-2 / ONE… | – | – | – | 0.00 |
| [E-0044](experiments/E-0044/) | Preregistration — E-0044: G1LADDER-8 (zero GPU) | – | – | – | 0.00 |
| [E-0043](experiments/E-0043/) | Preregistration — E-0043: G1LADDER-7 (zero GPU) | – | – | – | 0.00 |
| [E-0042](experiments/E-0042/) | Preregistration — Restricted STRAT-LEDGER | – | – | ? | 0.00 |
| [E-0041](experiments/E-0041/) | Preregistration — E-0041: G1LADDER-6 (zero GPU) | – | – | – | 0.00 |
| [E-0040](experiments/E-0040/) | Preregistration — E-0040: DISCORD-2 (zero GPU) | – | – | pass | 0.00 |
| [E-0039](experiments/E-0039/) | Preregistration — E-0039: DISCORD, within-discordant-pair signal accuracy (zero… | – | – | – | 0.00 |
| [E-0038](experiments/E-0038/) | Preregistration — E-0038: G1LADDER-5 (zero GPU) | – | – | – | 0.00 |
| [E-0037](experiments/E-0037/) | Preregistration — E-0037: G1LADDER-4 (zero GPU) | – | – | – | 0.00 |
| [E-0036](experiments/E-0036/) | Preregistration — E-0036: G1LADDER-3, depth-only ladder on stored G1 dev failur… | – | – | – | 0.00 |
| [E-0035](experiments/E-0035/) | Preregistration — E-0035: HEADROOM-3 | – | – | pass | 0.00 |
| [E-0034](experiments/E-0034/) | Preregistration — E-0034: HEADROOM-3 | – | – | – | 0.00 |
| [E-0033](experiments/E-0033/) | Preregistration — E-0033: G1LADDER-2, depth-only ladder on stored G1 dev failur… | – | – | – | 0.00 |
| [E-0032](experiments/E-0032/) | Preregistration — E-0032: HEADROOM (revised after pre-flight), recorded-label p… | – | – | – | 0.00 |
| [E-0031](experiments/E-0031/) | Preregistration — E-0031: G1LADDER, resource-limit ladder on stored G1 dev fail… | – | – | – | 0.00 |
| [E-0030](experiments/E-0030/) | Preregistration — E-0030: HEADROOM, priced sequential-oracle headroom over ASC-… | – | – | – | 0.00 |
| [E-0028](experiments/E-0028/) | Preregistration — E-0027 revision draft: Fixed-class headroom and operational s… | – | – | – | 0.00 |
| [E-0027](experiments/E-0027/) | Preregistration — E-0027: Same-class decision headroom and signal conversion on… | – | – | – | 0.00 |
| [E-0026](experiments/E-0026/) | Preregistration — E-0026: PHP-OR-R, the PHP baseline on OR with a gold-independ… | – | – | pass | 0.00 |
| [E-0025](experiments/E-0025/) | Preregistration — E-0025: PHP-OR-C, the PHP baseline on OR under the corrected … | – | – | – | 0.00 |
| [E-0024](experiments/E-0024/) | Preregistration — E-0024: NUMHINT numerically located roots as a prover hint | – | – | pass | 0.00 |
| [E-0023](experiments/E-0023/) | Preregistration — E-0023: FALSE-STEPS false-step enrichment among holes | – | – | pass | 0.00 |
| [E-0022](experiments/E-0022/) | Preregistration — E-0022: BLOCKER single-hole discharge | – | – | pass | 0.00 |
| [E-0021](experiments/E-0021/) | Preregistration — E-0021: DONOR-ENTAIL sibling-lemma entailment | – | – | pass | 0.00 |
| [E-0020](experiments/E-0020/) | Preregistration — E-0020: REFUTE gate on failing proof obligations | – | – | pass | 0.00 |
| [E-0019](experiments/E-0019/) | Preregistration — E-0019: SPEC-AGG specification completeness vs aggregation | – | – | pass | 0.00 |
| [E-0018](experiments/E-0018/) | Preregistration — E-0018: G2-2 provenance beyond agreement multiplicity (Euler) | – | – | pass | 0.00 |
| [E-0017](experiments/E-0017/) | Preregistration — E-0017: G-a provenance beyond difficulty | – | – | pass | 0.00 |
| [E-0016](experiments/E-0016/) | Preregistration — E-0016: P-PHP-R prospective replication | – | – | pass | 0.00 |
| [E-0015](experiments/E-0015/) | Preregistration — E-0015: LOSSY-HINT and P-PHP (cycle 15) | – | – | pass | 0.00 |
| [E-0014](experiments/E-0014/) | Preregistration — E-0014: HINT-DIST wrong-hint closeness | – | – | pass | 0.00 |
| [E-0013](experiments/E-0013/) | Preregistration — E-0013: ADOPT-FIT hint-adoption mixture model | – | – | pass | 0.00 |
| [E-0012](experiments/E-0012/) | Preregistration — E-0012: THEORY-ZIBB / THEORY-DIST finite-budget failure models | – | – | pass | 0.00 |
| [E-0011](experiments/E-0011/) | Preregistration — E-0011: OEIS-REF referenced-sequence names in the fresh-OEIS … | – | – | pass | 0.00 |
| [E-0010](experiments/E-0010/) | Preregistration — E-0010: CPS-ORACLE CP-SAT oracle on hard MathConstruct famili… | – | – | pass | 0.00 |
| [E-0009](experiments/E-0009/) | Preregistration — E-0009: SWI small-witness induction + SWI-R replication | – | – | pass | 0.00 |
| [E-0008](experiments/E-0008/) | Preregistration — E-0008: MCOP MathConstruct operator arms | – | – | pass | 0.00 |
| [E-0007](experiments/E-0007/) | Preregistration — E-0007: TOREPLAY clean-state replay of timed-out Euler sessio… | – | – | pass | 0.00 |
| [E-0006](experiments/E-0006/) | Preregistration — E-0006: OR wrong-answer audit (Claude labels) | – | – | pass | 0.00 |
| [E-0005](experiments/E-0005/) | Preregistration — E-0005: OR-REGRADE grading artifact inside PHP's OR gain | – | – | pass | 0.00 |
| [E-0004](experiments/E-0004/) | Preregistration — E-0004: MUTVER self-verifier mutation discrimination on MathC… | – | – | pass | 0.00 |
| [E-0003](experiments/E-0003/) | Preregistration — E-0003: MENU-PROBE reduction menu on never-right Euler | – | – | pass | 0.00 |
| [E-0002](experiments/E-0002/) | Preregistration — E-0002: KIT-G Goedel-Prover-V2-8B whole-proof baseline (S0 ca… | – | – | pass | 0.00 |
| [E-0001](experiments/E-0001/) | Preregistration — E-0001: PHP baselines on OR / Euler / MathConstraint (S0 cali… | – | – | pass | 0.00 |

## Graveyard (newest first)

- G-0074 up-front per-model errata of wrong library calls, built by tools from the model's own failures (no … — E-0233 (audit pass): every use loses to the baseline frontier at its own cost on all 5 OR tasks; the errata costs +76% …
- G-0073 error-type routing without examples: one tool-FEEDBACK cheap repair per branch + two-branch agreeme… — E-0232 (audit_2 pass): -3.77 pt [-4.46,-3.12] vs the baseline frontier at equal in+out tokens; ~0 on MAMO, -9 to -13 on…
- G-0072 small-model semantic refutation gate + fresh resample on the teammate's typed matching route (Qwen3… — E-0229: SEM 9/36 = FRESH 9/36 at +80.7k tokens; detection works (11/17, 0 false rejections), recovery 0/10; CASC 2/18 <…
- G-0071 restart with a fresh context that keeps the live Python workspace (Euler, gpt-oss-20b) — E-0212: -3.6 pt vs the matched-token hull [-6.3, -1.4]; plain continuation (FULL) dominates; restarts lose 5.9 pt vs co…
- G-0070 E-0211: Confirm countermodel-veto selection on gpt-oss-20b on an enlarged matching panel — 288 fresh matching theorems, gpt-oss-20b: countermodel first survivor 0.969 @3.55k ties the 7-arm hull (lean-first-4 0.…
- G-0069 E-0171: Preregistration — countermodel-veto self-training versus valid-sample self-training — Self-training Qwen3-4B on its own countermodel-surviving translations adds no worthwhile faithful one-shot accuracy ove…
- G-0068 On candidate Lean translations of plane-geometry theorems in one typed fragment, a sampler that res… — killed at iter 490 by both voters: Two preregistered experiments are queued: agreement stopping against first-survivor …
- G-0067 A per-theorem draw cap chosen from the survival rate of the first two Lean translations under a cou… — It is a tuned knob on top of the early-stopping rule with no mechanism of its own, and its parent rule has not yet been…
- G-0066 For Euclidean geometry translations that survive the countermodel veto, rejecting a survivor whose … — killed at iter 472 by both voters: The source-guard veto is confirmed dead (1 catch in 25, no change in replay); redesi…
- G-0065 On bipartite-graph matching lemmas with theorem structures held out from training, fine-tuning Qwen… — engine KILL verdict of E-0171: kill condition met: gain_vs_valid_ci_high veto_student = 0.06641 (< 0.1: met)
- G-0064 The fixed gpt-oss-120b policy that extends from 32,000 to 36,000 generated tokens after final-chann… — The audited E-0191 development replay stopped because the 4.09-percentage-point upper bound against the matched uninter…
- G-0063 The Project Euler policy that buys a fresh attempt after an external worked-example mismatch is par… — E-0190 stopped at its registered precision gate before held-out evaluation. Its unaudited calibration analysis showed a…
- G-0062 For Euclidean geometry translations that survive the countermodel veto, rejecting a survivor whose … — engine KILL verdict of E-0195: kill condition met: n_fires_plus_unresolved_of_25 guard_veto = 1 (< 2.5: met)
- G-0061 Reserving part of a fixed countermodel-draw budget for boundary configurations (collinearity, point… — C-0328 measured a paired gap of 0.000 between the samplers on 46 unfaithful translations, and the audited E-0187 showed…
- G-0060 One repair turn that shows Qwen3-4B the small graph disproving its matching-lemma translation was p… — In the audited E-0188 bound over 128 synthetic matching theorems x 2 wordings x 4 replicates, the repair-favouring gain…
- G-0059 Drop-one hypothesis-necessity veto for geometry translations (reject any countermodel survivor with… — The parked rule G-0053 requires evidence that at least 10% of survivors fail the test and that on at least 5% of theore…
- G-0058 The fixed gpt-oss-120b critique and rewrite workflow is parked with its matched-cost human-validity… — The audited proof baseline suite found a negative judge-only contrast, while blind human labels and decision-grade two-…
- G-0057 Entailment-closure vote: score each surviving Lean translation class by the number of draws whose c… — Every survivor of the countermodel veto is true on all tested instances, so whole-statement implication on that ensembl…
- G-0056 The hypothesis that Qwen3-4B's wrong Lean translation meanings are diffuse, so the faithful class w… — Plurality success rose only 0.016 (exact keys) and 0.037 (finite-model classes) from 8 to 32 draws, with interval upper…
- G-0055 The hypothesis that Qwen3-4B's wrong Lean translation meanings concentrate on one class at least as… — On 111 theorems with 32 draws each the cross-fitted wrong-beats-faithful rate was 0.40 with a 95% interval of 0.28 to 0…
- G-0054 The phrasing-breadth vote over proved Lean translations is parked before any run. — It cannot run without a reviewer retry_ok, and whether wrong meanings decorrelate across wordings, the premise of the v…
- G-0053 Preferring a countermodel-surviving translation in which every assumption is needed, over the first… — On 64 unseen synthetic bipartite-graph theorems the rule gave 0 rescues and 0 regressions (one-sided 95% upper bound 0.…
- G-0052 Parked: asking the translating model one question about a concrete small graph to choose between tw… — E-0168 could not pass its power gate, only 2 of 12 development theorems had an eligible pair, and after hand correction…
- G-0051 The intermediate-result reveal experiment is parked for the frozen AIME, Project Euler, IndustryOR,… — The audited E-0158 supply screen put every evaluation split below the required 90 eligible clusters at the registered s…
- G-0050 Parked, not killed: abandoning gpt-oss-120b Project Euler attempts at 4,000 generated tokens when l… — The stored-attempt replay E-0153 stopped at its precision gate with no verdict, the stored problems are not blind, and …
- G-0049 Cancelling running gpt-oss-120b Project Euler attempts at one checkpoint by estimated eventual corr… — In the audited replay E-0150 (119 held-out problems x 3 seeds) the rule was 0.33 points below matched random cancellati…
- G-0048 On gpt-oss-120b Project Euler attempts in the no-check setting, aborting still-running attempts at … — engine KILL verdict of E-0150: kill condition met: diff_random_ci_high abort_rule = 0.003931 (< 0.02: met); diff_fronti…
- G-0047 Sequential betting confidence sequences, checked after every calibration problem, as a cheaper way … — In the audited CPU simulation E-0151 (10,000 paired runs, lost-correct rate 1%) the implemented plug-in betting procedu…
- G-0046 For a frozen stopping rule that must pass both a lost-correct limit and a minimum token saving, seq… — engine KILL verdict of E-0151: kill condition met: mean_calibration_problems betting vs two_look (relative) = 0.08234 (…
- G-0045 Splitting a proof token budget into several capped attempts with judge selection, and the related q… — E-0149 gave a 95% upper bound of 0.0 accuracy points for the best judged allocation against one uninterrupted attempt a…
- G-0044 Matching the cross-seed plurality answer was tested as an extra correctness signal among submitted … — E-0148 found a lift of +1.7 points (95% interval -2.9 to +5.9, 7 selected instances) against a 10-point threshold; the …
- G-0043 PROBE-SKIP for gpt-oss-120b hard natural-language proofs: generate one medium-effort proof first, s… — The audited CPU screen E-0143 on 30 stored problems gave a cross-fitted certificate of -3.24 utility units (one-sided 9…
- G-0042 Completion-risk early abort for gpt-oss-120b high-effort proof attempts: stop an attempt at 8k, 16k… — The registered Stage-0 CPU screen of E-0142 found a best in-sample guarantee of 0.533 utility units per attempt against…
- G-0041 ABORT-PILOT (iteration 210 design): regenerate 30 problems x 3 attempts at high effort and select t… — It is underpowered by its own sizing (30 clusters, assumed spread 12 U, MDE about 6.1 U against a plausible effect of 2…
- G-0040 UNIFORM-REPAIR: a re-read of the 35 proofs labelled by the older Claude pass under the newer four-c… — Every outcome row led to the same next step (keep labels separate, relabel the bank, or wait for the PI's labels), the …
- G-0039 The K=2 hindsight decomposition of stored headroom, with the perfect-verifier policy that buys atte… — Parked because no live acquisition method needs it; the identity remains valid, and only its generated-token approximat…
- G-0038 The hypothesis that on eligible stored Euler attempt pairs, the opportunity to profit from buying a… — Parked because no active method needs this stopped-thread stored-row diagnostic; it was not tested and remains scientif…
- G-0037 On Euler (170 problems), the held-out value of a gate whose cell signs on the submitted-status part… — killed at iter 209 by both voters: Queue the revised TURN-STOP test (a turn cap from the falling chance of a correct an…
- G-0036 The theory that buying a second attempt is worth 100*p(1-p)(2r-1) minus the acquisition cost, inver… — Parked for lack of an active application; its conditional expected-value identity remains valid when the cost is the ex…
- G-0035 The hypothesis that apparent trace-signal value on stored attempts comes from features identifying … — Testing needs attempts in matched execution states, which no stored bank provides, and no live Part A policy pools trac…
- G-0034 The hypothesis that on 170 Project Euler problems the held-out value of a gate whose submitted-stat… — Killed as a relevance decision, not an empirical falsification: it is a power statement about one endpoint of the stopp…
- G-0033 Solution that runs sequential gpt-oss-120b high-effort proof attempts with a development-selected t… — The per-problem paired utility spread of about 32.7 units on the E-0114 bank means a held-out test of a 2-unit gain nee…
- G-0032 Hypothesis that one gpt-oss-120b proof attempt at medium reasoning effort is non-inferior in utilit… — The audited E-0138 sizing showed that the registered noninferiority test against one high-effort 48k attempt needs abou…
- G-0031 RG1 (parked): on Project Euler with gpt-oss-120b in the no-check tool loop, buy a fresh second atte… — The preregistered E-0136 development screen on the stored E-0107 bank found RG1 minus termination-triggered RESTART at …
- G-0030 Parked token-confidence diagnostics on the stored E-0107 Euler bank: reversed final-message confide… — Their only test, E-0132, was audited infeasible: 29 eligible problems against the 31 required, a final-message definiti…
- G-0029 Parked hypothesis that restricting Euler discordant pairs to finished, submitted members changes th… — Parked untested and unresolved: the contrast is not needed for the current policy comparison, since non-submitted attem…
- G-0028 Parked hypothesis that on Project Euler whether more tool calls mark the right attempt depends on t… — Parked untested, not refuted: testing needs four or more attempts per problem and an outcome-blind route label, and no …
- G-0027 The hypothesis that the offline gpt-oss-120b proof judge's false-accept rate on invalid proofs diff… — In E-0134, which passed all known-answer tests, the long-minus-short false-accept gap on aligned gemini-excluded Open P…
- G-0026 For hard natural-language proofs in the no-check setting, running one gpt-oss-20b attempt capped at… — killed at iter 187 by both voters: Two of the three results could not be read as designed: redesign the judge-precision…
- G-0025 For hard natural-language proofs in the no-check setting, a cascade that runs one gpt-oss-20b high-… — The cascade charged 7.9 to 19.3 thousand more generated tokens per problem at every cap (smallest one-sided 95% lower b…

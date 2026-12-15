# Model-written scalar IR + deterministic lowering vs the one-repair frontier (Qwen3-4B / 8B, MAMO and OptiBench)

- Id: E-0270
- Gap: IR2Solve (arXiv:2608.02641 §4.4) leaves "LLM versus deterministic compilation" unisolated (GPT-4o only); no record compares deterministic lowering with model-written lowering from the same IR on small general models against repair recipes at matched tokens.
- Parent: E-0267 (abandoned: spec right, code unfaithful in 11/26 read units); E-0268 p1/p2 (First test, development, go after the compiler fix). This run settles on untouched units what E-0268 saw on development units whose failures shaped the compiler rules.
- Premises: E-0268 p2 (development, not audited; the compiler rules L1-L5 were written after reading p1's failure causes): q4b MAMO G 0.13, DET 74.0% @2,459 tok, +14.5 pt over H2 [+3.1, +26.0]; q8b MAMO G 0.05, DET 88.5% @2,229, +9.0 [+1.8, +17.2]; OptiBench G 0.30 / 0.43, gaps -3.1 / -5.9 (n 40). Same-IR DET vs IRCODE discordant pairs: q4b MAMO 51 / 6, q8b MAMO 37 / 7. Compiler gold test 34/34 post-verification (same author as the compiler).
- Author: claude
- Design route: scouts/261215-0221-Ack2 K1
- accept_if: none
- Gate objections:
  - Codex: "The revised named frontier remains insufficient ... stored FACT-3 already achieves 75.8% at that cost ... E-0264's 8B OptiBench FRAME-1 beats FACT-1 by 8.5 points ... Omitting that eligible rival permits selection of the wrong recipe." -> H2 (the decision hull) includes FACT-3 (labelled historical multi-repair, D-054/D-108), FRAME-1 (q8b OptiBench labelled: failed historical sanity), FRESH+FB>T, SD-1, FB-1>T, THINK, CHEAP, FACT-1, IRCODE and abstention mixtures; H1 (without FACT-3) is reported, never decides.
  - Codex: "Use the identical post-verification IR in both lowering arms and distinguish verifier changes from lowering in a separate diagnostic." -> one IR call per unit forks to DET and IRCODE; IR-only (pre-verification lowering) reported as the verifier diagnostic.
  - Codex: "Restrict conclusions about the cause of a loss to what the paired IR and translation diagnostics establish." -> causes only from the paired DET/IRCODE table and the G-by-cause table.
  - Codex: "No observed paired compiler variance is available ... original nine-GPU-hour estimate exceeds the revised eight-hour allowance." -> paired SD from E-0268 p2 (Sample size); new generation only IR + IRCODE (controls stored), <= 6 GPU-h.
  - Claude: "Feasibility of G on 4B/8B is unknown and decides the run" -> measured in E-0268 (G 0.05-0.13 on MAMO after the compiler fix); G is re-measured here and counts as failure in the full cell.
  - Claude: "State whether the model-code arm sees the problem text plus the IR or the IR only" -> IRCODE sees the CHEAP prompt (problem text) + the post-verification IR, as E-0268.
  - Claude: "a unit test of the reimplemented compiler on gold formulations ... so a compiler bug is not read as G" -> E-0268 p2 gold test 34/34; re-run as the sanity test; OptiBench non-LP/MILP units count as G (full-cell accounting).
  - Both: rules written after seeing development failures (overfitting risk) -> compiler frozen at E-0268 code hash 4b0bf2f472c20c81 (code/h2/irlower.py) before any evaluation unit is generated; no rule change during this run.
- Strongest comparator: on these cells, the measured one-repair frontier (FB-1>T 82.4% q8b MAMO dev; FRESH+FB>T; FRAME-1) and historical FACT-3, all stored for the same IDs; IRCODE (same IR, model code + FACT-1) is the "structure carries it" rival. IR2Solve's own LLM-compiled path is IRCODE's analogue.
- Published reference numbers: IR2Solve Table 3 (GPT-4o, Gurobi, 153 cleaned IndustryOR + ComplexLP): R0 direct code 7.2%, R1 IR 35.9%, R2 scalar 57.5%, R3 verified 68.6%; 1,603 tok/inst on NL4Opt COST-10. Our setting differs in model (Qwen3-4B/8B, no thinking), solver (OR-Tools SCIP), data (MAMO, OptiBench) and compiler (reimplemented from App. C-D, no release); no reproduction of their numbers is attempted (proxy only).
- Gate lines: scouts/261215-0221-Ack2. shown (Codex): "IR2Solve uses GPT-4o-2024-08-06 and Gurobi ... direct code scored 7.2%, structured IR 35.9%, scalar IR 57.5% and verified scalar IR 68.6% ... Section 4.4 explicitly leaves LLM versus deterministic compilation unisolated ... E-0267's SPEC then code lost to CHEAP on both MAMO models." open (Codex): "Does deterministic lowering of the identical finalized scalar IR improve the deployable accuracy–token frontier over model-written lowering with one repair and the strongest existing code-generation recipes on each Qwen cell?"
- Suite: CHARTER 3b; deviation: tasks MAMO and OptiBench only (the compiler covers LP/MILP; BWOR, LogiOR, optc not in this run, their test needs its own gate).
- Estimand: per task x model, DET accuracy minus H2(c_DET), the upper concave hull of the stored arms (with mixtures and abstention) at DET's mean charged in+out tokens c_DET, on the E-0267 evaluation IDs, seed 1.
- Hypothesis: small models write a correct scalar IR more often than they write faithful solver code for it; deterministic lowering removes the translation loss (API invention, unfaithful constraints, integrality), so DET beats the one-repair frontier on MAMO at ~2.2-2.5k tokens.
- Rival mechanism: (a) the development gain came from compiler rules fitted to the development failures -> on untouched units G rises toward p1 levels (0.21-0.23) and the gap shrinks below +3; (b) the gain is from the structured IR prompt, not the lowering -> IRCODE from the same IR matches DET (discordant pairs balanced).
- Code change: none to the compiler (frozen); small: an evaluation lane and analyzer copied from E-0268 (code/h2, gen268.py, lane268.sh, analyze_p1.py).
- Inputs: experiments/E-0267/results/split.json (eval IDs), experiments/E-0268/code (hash 4b0bf2f472c20c81), stored control rows as joined in E-0268 p1 (E-0267 units file, E-0258 FACT-3, E-0264 FRAME-1, E-0246 ffb rows, nlp_data/rloop_raw), MAMO corrected keys (clean_or), run_nlopt grader.
- Units: one problem ID at seed 1. Evaluation IDs of E-0267 split.json (never generated for DET / IRCODE; E-0268 used dev IDs only).
- Units per arm: per model, MAMO 525, OptiBench 162.
- Pairing: paired (every arm on the same IDs).
- Arms: IR (one call + one blind retry on schema / compile / not-expressible, both charged) -> DET (deterministic lowering of verify(IR)); IR-only (lowering of the raw IR, diagnostic); IRCODE (CHEAP prompt + post-verification IR -> model code, + one FACT-1 repair on a visible failure); stored controls CHEAP, CHEAP+FACT-1, FB-1>T, THINK, SD-1, FRAME-1, FRESH+FB>T, FACT-3 (historical).
- Runs on: any
- Scorer: run_nlopt.correct via experiments/E-0268/code/analyze_p1.py (copied unchanged)
- Breakdown: task, model; MAMO source (easy / complex); OptiBench source (linear/nonlinear x table/notable); G cause.
- Recorded: per unit and arm: IR text, lowering log, rules fired, answer, tokens in/out per call, finish reason; code text for IRCODE.
- Sanity test: the E-0268 p2 compiler gold test (34 cases) must pass 34/34 post-verification; stored-control regrade must match stored flags 100%.
- Sample size: E-0268 p2 half-widths at n = 131: q8b MAMO 7.7 pt, q4b MAMO 11.5 pt -> at n = 525 about 3.8 and 5.7 pt (scaling by sqrt(131/525)); 80%-power MDE for "lower bound > 0" about 5.4 / 8.1 pt. OptiBench n = 162 (half-width ~13-15 pt from n = 40): estimate only, it cannot decide a +3 margin; reported, never pooled.
- Test: paired problem-clustered basic bootstrap, 20,000 draws, seed 270, hull recomputed on every draw; Holm over the two MAMO cells (q4b, q8b) for WIN.
- Threshold basis: +3 pt is the batch's registered practical margin (both gates); the lower bound > 0 guards noise.
- Budget: <= 6 GPU-h (gs07 GPUs 4-7 + Slurm), executor $ 30, wall <= 2 h to the verdict.
- Where: gs07 GPUs 4-7 (each < 1 GB at start; never 0-3); Slurm (D-113/D-114, nlp_E-0270-* jobs). Release on finalize.
- Revises: none
- Decision table (per MAMO cell):
  - WIN: point >= +3 pt over H2 and Holm-adjusted 95% lower bound > 0 -> adopt IR + deterministic lowering for that cell; claim supported; K3 (short thinking + compile) eligible for its repaired gate.
  - KILL: 95% upper bound < +3 -> retire DET for that cell; keep the one-repair frontier.
  - HOLD: otherwise -> incumbent kept; record the estimate.
  - Boundary: point exactly +3 -> HOLD unless lower bound > 0. G > 0.30 in a cell -> reported as format limit regardless of the gap.
  - OptiBench cells: estimate only (no WIN / KILL at this n).
  - Under rival (a): G rises and gap < +3 -> KILL/HOLD; under rival (b): DET-IRCODE discordance balanced (reported) while the hull gap can still differ; the actions differ, so the run is informative.
- Probes needed: none (E-0268 p1/p2 measured G, cost and paired SD).
- Verdict of record: the analyzer copied to code/ writing results/verdict_record.json.
- Reviewed:
- Fix-checked:

```predictions
- {role: win, metric: accuracy, group: DET, vs: H2, direction: above, threshold: 0.03}
- {role: kill, metric: accuracy, group: DET, vs: H2, direction: below, threshold: 0.03}
```

## Review dispositions

## Revision history

# Model-written scalar IR + deterministic lowering vs the one-repair frontier (Qwen3-4B / 8B, MAMO and OptiBench)

- Id: E-0272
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
- Estimand: per task x model, (E1) DET accuracy minus H2(c_DET), the upper concave hull of the stored arms (with mixtures and abstention) at DET's mean charged in+out tokens c_DET; (E2) DET minus IRCODE accuracy on the identical finalized IR (the lowering contrast); E-0267 evaluation IDs, seeds 1-3, problem-clustered.
- Hypothesis: small models write a correct scalar IR more often than they write faithful solver code for it; deterministic lowering removes the translation loss (API invention, unfaithful constraints, integrality), so DET beats the one-repair frontier on MAMO at ~2.2-2.5k tokens.
- Rival mechanism: (a) the development gain came from compiler rules fitted to the development failures -> on untouched units G rises toward p1 levels (0.21-0.23) and the gap shrinks below +3; (b) the gain is from the structured IR prompt, not the lowering -> IRCODE from the same IR matches DET (discordant pairs balanced).
- Code change: none to the compiler (frozen); small (seeds 2-3 added to the E-0268 lane): an evaluation lane and analyzer copied from E-0268 (code/h2, gen268.py, lane268.sh, analyze_p1.py).
- Inputs: experiments/E-0267/results/split.json (eval IDs), experiments/E-0268/code (hash 4b0bf2f472c20c81), stored control rows as joined in E-0268 p1 (E-0267 units file, E-0258 FACT-3, E-0264 FRAME-1, E-0246 ffb rows, nlp_data/rloop_raw), MAMO corrected keys (clean_or), run_nlopt grader.
- Units: one problem ID (the cluster), observed at seeds 1, 2, 3 (one IR call per ID x seed). Evaluation IDs of E-0267 split.json (never generated for DET / IRCODE; E-0268 used dev IDs at seed 1 only).
- Units per arm: per model, MAMO 525 problems x 3 seeds (1,575 rows), OptiBench 162 x 3 (486 rows). Controls are stored for MAMO / OptiBench seeds 1-3 (E-0258 free / fact / fresh / repplain*, E-0239 freet, E-0264 FRAME-1); a control row not stored for an ID x seed is generated with its stored harness before the analysis (listed in the smoke manifest), never dropped.
- Pairing: paired (every arm on the same IDs).
- Arms: IR (one call + one blind retry on schema / compile / not-expressible, both charged) -> DET (deterministic lowering of verify(IR)); IR-only (lowering of the raw IR, diagnostic); IRCODE (CHEAP prompt + post-verification IR -> model code, + one FACT-1 repair on a visible failure); stored controls CHEAP, CHEAP+FACT-1, FB-1>T, THINK, SD-1, FRAME-1, FRESH+FB>T, FACT-3 (historical).
- Runs on: any
- Scorer: run_nlopt.correct via experiments/E-0268/code/analyze_p1.py (copied unchanged)
- Breakdown: task, model; MAMO source (easy / complex); OptiBench source (linear/nonlinear x table/notable); G cause.
- Recorded: per unit and arm: IR text, lowering log, rules fired, answer, tokens in/out per call, finish reason; code text for IRCODE. Finish reason per call; cap-hit (length) rows count as failures with their full charged tokens, and their share and contribution to E1 are reported per cell and source.
- Sanity test: the E-0268 p2 compiler gold test (34 cases) must pass 34/34 post-verification; stored-control regrade must match stored flags 100%.
- Sample size: E-0268 p2 (seed 1, n = 131) half-widths of E1: q8b MAMO 7.7 pt, q4b MAMO 11.5 pt; at 525 problems x 3 seeds, with the seed-to-seed correlation of the per-problem difference rho unmeasured, half-width = h131 x sqrt(131/525) x sqrt((1+2 rho)/3): rho 0.5 -> 3.1 / 4.7 pt, rho 1 (no gain from seeds) -> 3.8 / 5.7 pt. 80%-power MDE for E1 > 0: 4.4-5.4 pt (8B), 6.6-8.1 pt (4B), below the development estimates (+9.0, +14.5) and decided at margin 0 (Threshold basis). E2 (paired DET vs IRCODE, dev discordant pairs 37 / 7 and 51 / 6): dev differences +23 / +34 pt with half-widths ~8 / ~9 at n = 131 -> ~3-4 pt at the evaluation size; MDE for E2 > +3: about 7-9 pt, below the development differences. OptiBench: estimate only.
- Test: paired problem-clustered basic bootstrap (resample problem IDs with all their seeds and arms), 20,000 draws, seed 270, hull recomputed on every draw; Holm over the two MAMO cells within each of E1 and E2.
- Threshold basis: E1 is decided at margin 0 because the project goal (CHARTER 1, G-1) is accuracy kept or up at fewer tokens vs measured baselines and the hull already prices every cheaper rival at DET's cost; the batch's +3 pt is kept for E2 (the lowering question the gates rated) and as the practical bar reported for E1. Review 1 showed a +3 margin for E1 cannot be decided at this size.
- Budget: <= 10 GPU-h (IR + IRCODE + FACT-1 for 2 models x 2,061 rows; E-0268 dev used ~1.5 GPU-h for 342 rows incl. failed starts), gs07 GPUs 4-7 + Slurm; executor $ 30; wall <= 3 h to the verdict.
- Where: gs07 GPUs 4-7 (each < 1 GB at start; never 0-3); Slurm (D-113/D-114, nlp_E-0270-* jobs). Release on finalize.
- Revises: E-0270 (round cap reached after review 2; its only blocker, the cap-hit readout, measured in E-0270 p1 = results/probes/p1.md here; design unchanged)
- Decision table (per MAMO cell; Holm within E1 and within E2):
  - E1 WIN (lower bound > 0): DET is above the frontier at its own cost -> adopt IR + deterministic lowering as the recipe for that cell (claim supported; the point estimate vs +3 is reported); K3 eligible for its re-gate.
  - E1 KILL (upper bound < 0): DET below the frontier -> keep the frontier recipe for that cell; claim refuted for the cell.
  - E1 HOLD (interval spans 0): incumbent kept, estimate recorded.
  - E2 WIN (lower bound > +3): deterministic lowering beats model-written lowering of the same IR (the lowering question answered, whatever E1 says); E2 KILL (upper bound < +3): the structure, not the lowering, carries any gain (rival b); otherwise HOLD.
  - Boundary: a bound exactly at its margin counts as not crossing. G > 0.30 in a cell -> reported as a format limit regardless.
  - OptiBench cells: estimates only.
  - Rival (a) (rules fitted to dev) predicts G back near 0.21-0.23 and E1 KILL / HOLD; rival (b) predicts E2 KILL; the hypothesis predicts E1 WIN and E2 WIN. Different actions follow, so the run is informative.
- Probes needed: none (E-0268 p1/p2 measured G, cost and paired SD).
- Verdict of record: the analyzer copied to code/ writing results/verdict_record.json.
- Reviewed:
- Fix-checked:

```predictions
- {role: win, metric: accuracy, group: DET, vs: H2, direction: above, threshold: 0.0}
- {role: kill, metric: accuracy, group: DET, vs: H2, direction: below, threshold: 0.0}
```

## Review dispositions
- Review 1 issue 1: accepted — E1 decided at margin 0 (Threshold basis, Decision table) with seeds 1-3 added (Units, Sample size: MDE 4.4-5.4 / 6.6-8.1 pt below the dev estimates); the lowering question moved to the direct paired contrast E2 on the identical IR (the reviewer's fix), keeping +3 there; cap-hit share and contribution reported (Recorded).

- Review 2 issue 1: measure — probe p1 (results/probes/p1.md): 0 cap hits in IR / DET calls, 3 of 342 IRCODE units; under the rule E1 unchanged in every cell, E2 moves <= 0.7 pt; excluding cap rows moves E1 <= 1.7 pt (q8b MAMO lower bound +2.0 -> +1.0, still > 0). The rule stays as registered.

## Revision history
- Revision 1 (12-15, review 1): Estimand had only E1 at seed 1 with WIN = point >= +3 and lower > 0, KILL = upper < +3, Units per arm MAMO 525 / OptiBench 162 at seed 1, budget <= 6 GPU-h, wall <= 2 h; replaced as above (review 1: the +3 separation was not decidable at n = 525).

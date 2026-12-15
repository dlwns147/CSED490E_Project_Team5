# E-0252 · Idea-1 inference on top of small trained OR models (SIRL-COPT-7B, OptMATH-7B, PEARL-Qwen3-4B), per task x model

**In plain words**: published OR-specialist small models are trained to write solver programs, but under our strict harness
they still fail visibly (e.g. OptiMind-SFT 63% strict vs 88% with its own reader, E-0228). Our one-extra-call policies
target exactly visible failures; E-0246 showed that re-solving without the failed code helps weak models most. Win -> the
policies add accuracy at matched cost on top of trained models; kill -> trained models gain nothing from them. No training
(user D-067).

- Id: E-0252
- Type: discriminative
- Models: chenyitian-shanshu/SIRL-COPT (Qwen2.5-7B), Aurora-Gem/OptMATH-Qwen2.5-7B, Aurora-Gem/PEARL-Qwen3-4B-Instruct-2507
  (E-0240's weights and serving settings; each model's own published prompt and output format, as E-0240).
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem; seeds 1..3 averaged.
- CHEAP = each model's E-0240 rows (reused; same seeds); visible failure = no answer under the strict reader after running
  the program in the production sandbox (E-0240 protocol, minimal objective-print wrapper as registered there).
- Code change: small (E-0240 runners + E-0246 fresh prompt builders + E-0247 feedback_v2 facts, which introspect whatever
  solver library the program imports: coptpy / gurobipy / pyomo / pulp / ortools).
- Arms (one extra call on a visible failure, same model, its own system prompt; all tokens charged):
  FB-1 (failed program + stderr + facts, E-0239 frame), SD-1 (stderr only), SYM-C-1 (failing symbol names + solver list +
  contract line), RESAMPLE-1 (fresh draw), FRESH+FB (original prompt + fact block, no failed code; E-0246), FRESH+SYM.
- Primary decision (per cell = model x task, 15 cells; two tested policies FB-1 and FRESH+FB = 30 tests): gain = policy minus
  the upper hull of {CHEAP, SD-1, SYM-C-1, RESAMPLE-1, FRESH+SYM} (+ null, mixtures, free disposal) at the policy's in+out
  tokens (common hull excludes both tested policies); paired bootstrap 2,000 draws seed 0, hull rebuilt per draw,
  studentized max-t over 30 tests; WIN gain >= +0.01 and lcb > 0; FUTILE ucb < +0.01; E-0246 boundary rule for all-zero cells.
  Rows: models_improved = models with >= 1 winning test. WIN iff >= 2 of 3; KILL iff all 30 tests FUTILE; else HOLD.
- Secondary (every cell): fact use FRESH+FB - FRESH+SYM on informative attempts; code anchoring FB-1 - FRESH+FB (descriptive);
  CHEAP failure categories (E-0231) per model; share of failures from solvers not importable in the sandbox (B), reported
  and excluded from the fact-use stratum.
- Hypothesis: trained models fail mostly by contract and API slips; facts and a fresh re-solve recover them.
- Rival: their failures are mostly formulation errors (runs-but-wrong, as E-0249 found for Qwen3 on hard tasks) or solver
  licence / environment failures that no prompt fixes; all cells futile or unresolved.
- Sanity: (0) E-0240 rows reproduce its per-cell accuracy; (1) the fact extractor resolves symbols for each model's solver
  library on 5 stored failures per model; (2) smoke 2 tasks x 5 problems x every arm through the production scorer.
- Budget: ~4 GPU-h; executor $12. Where: gpu-server + gs11 (D-064/066); queue lines first, analysis code while they run.
- Actions: win -> the named (model, task) pairs; slides show trained model + policy beside Qwen3 + policy; hold -> named cells;
  kill -> the policies are not recommended on top of trained OR models.

```predictions
- {role: win, metric: models_improved, group: policy, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: tests_not_futile, group: policy, direction: below, threshold: 0.5, p: 0.25}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; override the lines above where they differ):
- Code-and-stderr control (issue 1): new arm SD+CODE-1 = FB-1's frame, failed program, stderr and paired seed, without the
  library facts (= E-0239 SD-1 when SD-1 already carries the program; the executor states which); in the common hull.
- Futility on the fixed benchmarks (issue 2): the claim is about these benchmark problems. A policy's possible gain in a cell
  is capped by the share of triggered attempts (all other outputs equal CHEAP); a cap < 1 pt establishes FUTILE for that
  cell. The E-0246 boundary rule is replaced by this cap.
- Decision population (issue 3): before any retry is scored, the executor verifies for each model the five task row sets of
  E-0240: problem x seed coverage, stored program text, stderr, in/out token counts; a recorded execution failure is kept,
  a missing execution is recovered through the E-0240 production path. A model whose rows cannot be completed is dropped
  BEFORE scoring and the WIN row becomes ">= 2 of the models that remain, at least 2 remaining" (else infeasible).
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).

Revision 2 (2026-12-08 00:5x, user directive D-083: "cut unimportant baselines, no time"; SIRL lanes done with all 6 arms,
OptMATH not yet generated, no scoring done): remaining lanes run FB-1 (standard repair: failed program + error), RESAMPLE-1
(fresh draw) and FRESH+FB (ours) only; SD-1, SYM-C-1, FRESH+SYM dropped for OptMATH. PEARL lanes parked (tool-loop model,
moved to the tool-loop track). Primary hull per cell = {CHEAP, RESAMPLE-1} plus, where generated (SIRL), SD-1, SYM-C-1,
FRESH+SYM; tests FB-1 and FRESH+FB as before. models_improved counts SIRL and OptMATH (WIN iff both; KILL iff all tests FUTILE).

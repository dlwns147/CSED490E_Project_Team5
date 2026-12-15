# E-0248 · Facts as decoding constraints, and a whole-program API check before running (one repair), per task x model

**In plain words**: E-0245: weak models copy the failed program (gemma: unchanged 57-72%), repeat the same answer line
(phi: 82%), or fix the first error and die at the next (llama: correct among rows past the original error 0-16% vs Qwen3-8B
59-78%). Two methods, each one extra call:
(M1) CONSTRAIN: the tool facts become decoding constraints of the one re-solve: the failing non-existent call sequences are
banned tokens, and the final answer line follows a grammar (bare number); the model need not "read and obey" the fact.
(M2) LINT-ALL: before running CHEAP s, a static pass checks EVERY library call of the program against the installed
libraries (existence, arity / keywords, import path, final print form); if anything is wrong, all facts go in ONE re-solve
(run is skipped); else run as usual and FB-1-style repair on a visible failure is NOT added (one extra call max).

- Id: E-0248
- Type: discriminative
- Depends on: E-0247 (fact extractor v2 is used iff its registered gate passes, else v1); E-0246 (FRESH+FB arms, reused as
  rows and as controls; if E-0246 is not done when E-0248's rows are ready, E-0248 waits).
- Models: the 8 of E-0246; tasks: the 5 of E-0239; seeds 1..3; unit = problem x model; 40 cells.
- Arms (non-thinking; every call's input+output tokens charged incl. CHEAP s and the lint pass's 0 model tokens):
  - M1 CONSTRAIN: FRESH+FB's prompt + seed, plus vLLM decoding constraints: bad-word sequences = the failing call text for
    each non-existent symbol / wrong import path of this row (from the fact extractor, max 8 sequences); answer line
    grammar enforced via guided decoding on the final print statement's output contract (program must end with
    print(<expr>) of one value). No other change.
  - M1-RANDOM (control): same constraints, but the banned sequences are the same number of library call texts drawn from
    OTHER rows' failing calls of the same task (seed 0) that do not occur in this row's failed program; same grammar.
    M1 - M1-RANDOM isolates banning the actually wrong call.
  - M2 LINT-ALL: static pass on CHEAP s (AST walk; resolve each attribute chain on the imported module; inspect.signature
    or v2 overloads for arity / keywords; import path check; final print check). Flag -> one FRESH+FB-style re-solve whose
    fact block lists ALL flagged calls; no flag -> CHEAP s is run and its answer (or failure) is final.
  - M2-FIRST (control): the same static pass but only the FIRST flagged call goes into the fact block. M2 - M2-FIRST
    isolates "all errors at once".
  - Lint validity (reported): precision of the static pass = share of flagged programs that indeed fail when run (stored
    CHEAP s outcome); recall = share of stored A/B/D visible failures that the pass flags.
  - Reused: CHEAP, RESAMPLE-1, FB-1, SD-1, SD+C-1, SYM-C-1, THINK (where stored), E-0243 policies (Qwen3, Nemotron),
    E-0246 FRESH+FB / FRESH+SYM / FRESH+FB+CODE.
- Primary decision (per cell, each method separately, as E-0246): method minus the upper hull of all reused arms + the other
  method + its own control (+ null point, randomized mixtures, free disposal) at the method's tokens; paired bootstrap over
  problems (2,000 draws, seed 0, hull rebuilt per draw); studentized max-t over 80 tests (2 methods x 40 cells). WIN iff gain
  >= +0.01 and simultaneous lcb > 0; FUTILE iff ucb < +0.01; E-0246's boundary rule for all-zero cells.
- Mechanism contrasts (every cell, 95% problem-clustered bootstrap, reported): M1 - M1-RANDOM; M2 - M2-FIRST; M1 - FRESH+FB.
- Decision rows: for each method, models_winning = models with >= 1 winning cell; WIN iff >= 2 and >= 1 non-Qwen; KILL iff
  every cell FUTILE for both methods; else HOLD. Claims name (model, task, method) only.
- Hypothesis: M1 helps where the repair copies the failed call (gemma, phi); M2 helps where errors chain (llama, nemotron,
  Qwen3 BWOR / LogiOR / optc).
- Rival: banned tokens push weak models to another wrong call (M1 - M1-RANDOM ~ 0); chains are formulation errors the
  static pass cannot see (M2 - M2-FIRST ~ 0, lint recall < 50%).
- Sanity: (0) constraint plumbing: on 20 rows the banned sequence never appears in M1 output and the answer-line grammar
  holds; (1) lint pass reproduces the stored failing call on >= 90% of stored A failures it flags; (2) smoke: 8 models x 2
  tasks x 5 problems x 4 new arms through the production scorer.
- Budget: ~12 GPU-h; executor $15. Where: gpu-server + gs11 queue + Slurm (exclude n46,n62,n63,n64,n85).
- Actions: win -> the named (model, task) pairs use the winning method as the one repair; slides show it beside FB-1,
  FRESH+FB, RESAMPLE-1 and THINK; hold -> named pairs only; kill -> neither constraint nor whole-program checking rescues weak
  models; the claim stays Qwen3-4B/8B MAMO.

```predictions
- {role: win, metric: models_winning, group: m1_or_m2, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: cells_not_futile, group: m1_and_m2, direction: below, threshold: 0.5, p: 0.25}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; these override the lines above where they differ):
- Decision (issue 1): each method is tested against the hull of the reused policies + its OWN control only (M1: M1-RANDOM;
  M2: M2-FIRST), not the other method. M1 vs M2 paired comparison chooses between qualifying methods; a tie keeps both.
  KILL iff both methods are futile against their own hulls.
- Answer contract (issue 2): M1's grammar enforces a final single-expression print statement (source form). On the same
  triggered attempts, record final statement, actual stdout and production-parser acceptance for M1, M1-RANDOM, FRESH+FB;
  contract-failure reduction is decided by parser acceptance; a negative verdict is restricted to this source constraint.
- Lint receivers (issue 3): the static pass resolves receiver types of supported solver factories and assignments
  (e.g. s = pywraplp.Solver.CreateSolver(...) -> s: Solver). Pre-lock check (sanity 3): a two-error program on the
  production path, first call corrected, execution reaches the second flagged error. Record first vs additional resolved
  calls per task x model. Deployment uses the full-cell hull; the error-chain claim uses ALL - FIRST only on attempts with
  an additional valid fact.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).
- Revision 2: 2026-12-07 18:1x KST, before any generation (sanity (1) failed at 85.7% < 90%; exec_1 report). The static pass
  of M2 / M2-FIRST adds (i) argument-type checks of calls on supported solver objects against the validated overload
  prototypes of E-0247 v2 (e.g. Solver.NumVar(lb, ub, name) with a non-numeric bound), (ii) expression receivers
  (LinearExpr / SumArray / VariableExpr results of solver calls), (iii) tuple-unpacking of single Variable returns. Flags
  still carry only library-sourced facts. Sanity (1) is re-run on the extended pass with the same >= 90% threshold; if it
  still fails, the full run proceeds and the report names the uncovered error kinds (M2's recall is reported per cell anyway).
  Estimand, arms, controls, hull and verdict rule unchanged, so no new review.
- Revision 3: 2026-12-07 19:2x KST, before any full-run data (smoke sanity (0) FAIL: the last-line grammar masked the closing
  fence after non-print endings such as main(), so 156/207 M1 rows hit the token cap). M1 and M1-RANDOM keep the bad-word
  bans; the grammar constrains only the block structure (one closed python block), no last-line rule. The answer contract is
  judged after generation by the production parser (already recorded per review_1 issue 2); a negative verdict on M1 is
  restricted to "bans + block structure". Every Slurm-image lane probes structured-output support at start and exits 9 if
  absent. Estimand, arms, controls, hull and verdict rule unchanged.

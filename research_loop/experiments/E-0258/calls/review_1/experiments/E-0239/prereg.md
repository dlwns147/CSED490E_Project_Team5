# E-0239 · Tool-sourced repair feedback on small models vs execution-feedback agents and recent baselines, per task

- Id: E-0239
- Gap: E-0238 shows that for small models most wrong answers are tool-fixable (share of wrong answers that are API +
  environment + output-contract failures, OptiBench third: Qwen3-1.7B 0.92, 4B 0.79, 8B 0.75 vs 32B 0.55, gpt-oss-20b
  0.42). Whether FB (on a visible failure, deterministic code extracts the failing call from the traceback and gives its
  introspected signature / non-existence + real names, solver list, output contract) beats execution-feedback repair as
  published for these exact models (OptiCycle, arXiv 2610.30917: Qwen3-1.7B / 4B / 8B, traceback-feedback revision up to 10
  rounds), Self-Debug, OptiMind-style multi-turn solver feedback (arXiv 2509.22979), documentation retrieval (DAG++,
  arXiv 2407.09726) and ReAct, at equal cost, is open (D-042, D-045). Decided per task (D-039).
- Estimand: per task (OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128), for each FB policy, its accuracy
  minus the upper hull of the baseline (input + output tokens, accuracy) points at its tokens, problem-weighted over the
  task's small-model cells (Qwen3-1.7B, Qwen3-4B, Qwen3-8B).
- Hypothesis (mechanism): a small model's failing program lacks one library fact; the traceback names the call, and the
  installed library states the fact; giving it directly costs one short turn, while execution-only feedback leaves the
  model to guess (it re-makes the same wrong call: E-0231 shows the same wrong calls recur across problems), a doc retriever
  keyed on the problem text returns the wrong page, and ReAct spends turns deciding what to look up. Predicted: FB above
  every baseline at equal tokens on the tasks where the tool-fixable share of wrong answers is high, with the margin
  largest for 1.7B / 4B and on rows whose first failure is an API error.
- Rival mechanism: repair gains are resampling (E-0232: one FEEDBACK repair fixed 33% of API failures, stderr-only 30%, a
  fresh draw 27%); a small model cannot use a correct signature it is given, and a fixed crash becomes a silently wrong
  program (records 10-18: 30% -> 38%). Opposite prediction: FB - SD within +-1 pt per task at equal turns; FB's repaired
  programs wrong at a higher rate than SD's; OptiCycle-style 10-round loop at or above FB at equal tokens.
- Code change: new
- Inputs: experiments/E-0234/code (FB / SD / SD+C / ReAct harness, strict reader, budgets, hull, studentized max-t; copy),
  E-0236 raw rows (Qwen3-1.7B / 4B CHEAP / THINK s1-3 and first repairs) and E-0232 / E-0234 raw rows (Qwen3-8B) read-only,
  experiments/E-0232/inputs/run_nlopt.py, eval_ids.json; OptiMind's released hint library (github.com/microsoft/OptiGuide,
  optimind) if its licence allows use; the installed libraries' own docstrings (for the DAG++-style retriever index).
- Arms (Qwen3-1.7B, Qwen3-4B, Qwen3-8B; seeds 1..3; non-thinking unless named; every call's input + output tokens charged;
  turn caps fixed here, the same for every repair arm):
  - Ours: FB-K (CHEAP s; on a visible failure, FEEDBACK -> repair; up to K turns) for K = 3 and K = 10; FB-THINK-2.
  - SD-K: FB-K with stderr / status only (Self-Debug; the OptiCycle feedback as described: traceback + output), K = 3, 10.
  - SD+C-K: SD-K + the same solver list and output-contract line (no symbol facts), K = 3, 10.
  - SYM-C-K (review_1 issue 2): SD+C-K + the exact symbol labels FB selected from the same failure (names only, e.g.
    "Library symbols named in the error: Problem.add_constraints, pywraplp.Solver.Constraint"), no introspected facts;
    K = 3, 10. Isolates "which call failed" from "the fact about it".
  - SD-THINK-2, SD+C-THINK-2, SYM-C-THINK-2 (review_1 issue 1): FB-THINK-2's procedure (same initial THINK s, cap, stopping
    rule) with the respective feedback.
  - DOC-K (DAG++-style): SD-K + the top-3 docstring chunks of the installed libraries retrieved by BM25 over the failing
    program's error text and code (index built once from the libraries' docstrings; doctest lines stripped), K = 3, 10.
  - OPTIMIND-5: up to 5 turns of solver-feedback revision as OptiMind's inference recipe (without and, if available, with
    its hint library); tokens charged.
  - Reused / single-pass: CHEAP, THINK, SC-3, DIFF, RESAMPLE-K (fresh draws on a visible failure, up to K).
  - Reported reference rows (not in any hull): the same model writing no code (E-0237 NL-CHEAP / NL-THINK), trained OR
    models of similar size (E-0235: STORM-Qwen3-4B, SIRL-7B, ORLM-8B), OptiCycle's reported numbers (cited, different
    harness).
- Hull (per task): upper hull of every non-FB arm above (incl. SYM-C-K and the three THINK-repair controls) (+ null point, randomised mixtures, free disposal), per model cell,
  at the FB policy's input + output tokens; task gain = problem-weighted mean over the 3 small-model cells.
- Decision with uncertainty: E-0234's paired bootstrap within task (2,000 draws, seed 0; all models / seeds / arms carried
  together; hulls rebuilt per draw) and studentized simultaneous max-t band over the tests (3 FB policies x 5 tasks = 15).
  A test WINS iff gain >= +0.01 and lcb > 0; a task is FUTILE iff every FB policy's ucb < +0.01. WIN iff tasks_won >= 1;
  KILL iff tasks_not_futile = 0; else HOLD. Per-task table of all tests is the primary report (no pooled number).
- Fact credit (review_1 issues 1-2): the introspected facts are credited for a winning FB policy on a task only if its
  paired accuracy difference with its own SYM-C control (FB-K vs SYM-C-K; FB-THINK-2 vs SYM-C-THINK-2) has lcb > 0.
- Equivalence to execution feedback (review_1 issue 3): stated for a task only if the paired FB-K - SD-K interval (same
  bootstrap, matched K) lies wholly within [-0.01, +0.01]; KILL alone means "below the baseline frontier", not equivalence.
- Mechanism (reported, per task x model): for each first-failure category (E-0231 / E-0238), fix rate per repair turn of FB
  vs SD vs SD+C vs DOC vs RESAMPLE, and the share of repaired programs that run but are wrong; whether the wrong call
  recurs after SD feedback vs FB feedback.
- Units: problem x small-model cell (3 x 1,160 = 3,480), 3 seeds averaged into the unit.
- Units per arm: 3480
- Scorer: E-0232's strict reader and run_nlopt.correct against OR_CLEAN keys; scripts/score.py on results/per_unit.jsonl.
- Sanity test: (0) FB / SD / SD+C / DOC prompts differ only in the detail block (byte check on 10 stored failures);
  (1) DOC retriever returns a chunk naming the failing symbol on >= 1 of 10 fixtures (reported, no threshold); (2) the
  hull / max-t fixture; (3) smoke 1.7B and 4B x 2 tasks x 5 problems x every arm through the production scorer.
- Threshold basis: as E-0234 (+1 pt; studentized simultaneous bounds; futility below +1 pt).
- Budget: 28 GPU-h (small models; 10-turn arms dominate); executor $25.
- Where (D-035, D-044, D-045): gpu-server unified queue process/gpu-serverq (small-model lines first) + Slurm -p
  RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64; pack several 1.7B / 4B servers per GPU where memory allows.
- Actions: win on a task -> idea 1 = FB for small models on that task; hold -> per-task report with the mechanism rows;
  kill -> FB is not deployed for small models on these five tasks (below the frontier); its relation to SD is read from the
  equivalence rule only.

```predictions
- {role: win, metric: tasks_won, group: fb, direction: above, threshold: 0.5, p: 0.4}
- {role: kill, metric: tasks_not_futile, group: fb, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted): thinking-repair controls SD-THINK-2 / SD+C-THINK-2 (+ SYM-C-THINK-2) in the hull;
SYM-C control (failing-symbol names without facts) in the hull, fact credit only against it; equivalence to SD only from the
paired FB-SD interval within +-1 pt, KILL means below the frontier.

Amendment 1 (2026-12-07, before any full-run generation; user decision D-051 "걍 react는 안재도 될거 같음"): the ReAct arms
(REACT, REACT-THINK, REACT-B) are removed from the arms and from every hull. v1 is kept as prereg_v1.md / prereg_v1.lock. Any WIN
is stated against the measured comparators only (execution / stderr feedback, SD+C, SYM-C, DOC, OptiMind-style, RESAMPLE, single
pass, THINK-repair controls); no claim against agents that choose their own tool calls.

Amendment 2 (2026-12-07, before any full-run generation; user decision D-052 "우리는 수리 한번만 하지 않나"): the method is ONE
repair. Arms reduced to:
  - Ours: FB-1 (CHEAP s; on a visible failure, one FEEDBACK non-thinking repair; answer = the repaired program's answer).
  - One-repair controls (same trigger, one non-thinking repair, same prompt frame): SD-1 (stderr / status), SD+C-1 (+ solver list
    and contract line), SYM-C-1 (+ the failing-symbol names FB selected, no facts), DOC-1 (+ BM25 top-3 docstring chunks),
    RESAMPLE-1 (a fresh draw).
  - Published multi-turn baselines kept as hull arms: OptiCycle-style SD-10 (up to 10 stderr-feedback rounds) and OPTIMIND-5.
  - Single pass: CHEAP, THINK, SC-3, DIFF.
  Removed: FB-3, FB-10, FB-THINK-2, all K = 3 / 10 variants of the controls except SD-10, the THINK-repair controls, ReAct
  (Amendment 1). Tests: 1 FB policy x 5 tasks (studentized max-t over 5); futility: FB-1 ucb < +0.01; fact credit: FB-1 vs
  SYM-C-1 paired lcb > 0; equivalence to execution feedback: FB-1 - SD-1 paired interval within +-0.01. v2 kept as
  prereg_v2.md / prereg_v2.lock.

Amendment 3 (2026-12-07, user decision D-054 "여러번 고치지 말라고 일단"; after generation, before any SD-10 / OPTIMIND-5 or hull
number was read): SD-10 and OPTIMIND-5 are removed from the hull and every table. Hull = CHEAP, THINK, SC-3, DIFF, RESAMPLE-1, SD-1,
SD+C-1, SYM-C-1, DOC-1. Their rows stay on disk, unused. Recorded as a user-decision deviation; any WIN is stated against one-repair
and single-pass comparators only, not against multi-turn execution-feedback loops. v3 kept as prereg_v3.md / prereg_v3.lock.

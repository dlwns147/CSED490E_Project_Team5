# E-0256 · Tool-loop OR specialists under a 2-turn, token-budgeted loop: our cheap-first + fact-only re-solve vs turn / token caps (D-086)

**In plain words**: STORM-4B and PEARL-4B solve by writing code, running it, reading the output and trying again. Most of their
cost is long thinking inside a turn (STORM, 5-9k tokens per turn) or many turns on problems they get wrong (PEARL, 3+ turns on
32-55% of BWOR / LogiOR / optc problems). We cap both at 2 turns and at a token budget, and test our policy: one cheap capped
attempt; only on a visible failure signal, one fresh re-solve that gets the checked facts but not the failed code.

- Id: E-0256 · Type: discriminative
- Models (each alone): STORM-Qwen3-4B (E-0235 harness: prompt, sampling, sandbox), PEARL-Qwen3-4B (E-0240 harness).
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem; seeds 1..3 (E-0235 /
  E-0240 seed formula); all problems (no subset).
- Budget choice (from E-0255 usage; model's own generated tokens over the whole episode, tool outputs excluded; s1-style
  budget forcing as E-0253 loop_one: at the cap the FORCE text closes thinking once and the answer continues):
  STORM B in {2048, 4096} (its mean output is 7.5-14.6k per problem, 5.4-9.3k per turn); PEARL B = 2048 (mean 2.1-8.4k per
  problem, 1.5-2.6k per turn).
- Arms (generated; every token charged; in+out tokens per problem):
  - T2: at most 2 tool executions, then the model is told to give its final answer (one forced-answer call); no token budget.
  - T2-B: T2 plus budget B.
  - OURS-B: attempt 1 = the first turn of T2-B with 1 tool execution (same prompt / seed / budget; then forced answer). If
    attempt 1 shows a visible failure signal -> ONE fresh re-solve under the same 1-execution cap and budget: original prompt +
    fact block (E-0246 fresh.py / E-0252 FRESH+FB facts: checked symbol, contract and status facts from attempt 1's error, plus
    "your previous answer X was not printed by any of your program runs" when that holds), no failed code. Answer = re-solve's
    answer if it has one, else attempt 1's. At most 2 executions per problem.
  - Visible failure signal (label-free, fixed): no boxed / parseable answer; last tool call errored or timed out; boxed number
    not printed by any tool output of the attempt; "No Best Solution" / infeasible / unbounded printed.
- Reused (no generation): FULL (E-0235 STORM / E-0240 PEARL stored rows, same seeds); STORM NOTHINK-P rows from E-0253 where
  complete per task x seed (else that arm is absent in that cell, stated).
- Primary decision (per cell = model x task: STORM 5 cells x 2 budgets, PEARL 5 cells x 1 budget; tested policies OURS-B):
  gain = OURS-B minus the upper hull of {FULL, T2, T2-B (all B of that model), NOTHINK-P where present} (+ null, mixtures,
  free disposal) at OURS-B's in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt per draw);
  studentized max-t over the 15 tests; WIN gain >= +0.01 and lcb > 0; FUTILE ucb < +0.01. Rows: models_improved = models
  with >= 1 winning test. WIN iff both; KILL iff all 15 FUTILE; else HOLD.
- Secondary (every cell): accuracy and tokens of each arm vs FULL (share of FULL's tokens; accuracy difference with 95%
  paired CI); trigger rate and precision; turns used; how often the budget binds.
- Hypothesis: most of the specialists' tokens buy nothing on problems they solve in one short turn; a failure-triggered fresh
  re-solve recovers what the second turn of a plain cap recovers, at fewer tokens.
- Rival: the budget itself does the work (T2-B matches OURS-B), or the triggers miss the silent errors that dominate STORM.
- Sanity: (0) reused FULL rows reproduce E-0235 / E-0240 per-cell accuracy and tokens; (1) budget forcing: no capped row
  exceeds B own tokens + the forced answer; (2) 2 tasks x 5 problems x all arms through the production scorer.
- Budget: STORM ~3 arms x 1,160 x 3 seeds at <= 1/2 of FULL tokens; PEARL 2 arms; est. ~15-20 GPU-h on gpu-server + gs11 + gpu-server-2.
  Executor $20. Lanes small (model x task x seed x arm); queue after E-0252 / E-0254 lines.
- Actions: win -> the tool-loop specialists are deployed with OURS-B in the named cells; hold -> named cells; kill -> no.

```predictions
- {role: win, metric: models_improved, group: ours, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: tests_not_futile, group: ours, direction: below, threshold: 0.5, p: 0.25}
```

Revision 1 (2026-12-08, after review 1 and the user's point "a token cap cuts the code at the end"; before any data;
overrides the lines above where they differ):
- Budget = THINKING tokens only (inside <think>), s1 budget forcing: at B the FORCE text closes thinking once; the code, the
  tool call and the answer after it are NOT capped. PEARL emits no thinking block (its turn = formulation text + code), so
  PEARL gets NO token budget: PEARL arms are T2 and OURS (1 execution per attempt) only.
- STORM: B = 4096 thinking tokens per attempt (2048 dropped: STORM writes 5.4-9.3k tokens per turn, mostly thinking; 2k is
  ~1/3 of that). Deployment constraint (issue 2): at most 2 attempts x B each. Rivals get the same worst case: T2-B4k (one
  episode, thinking budget 4096) and T2-B8k (episode budget 8192 = OURS's worst case), both in the hull.
- ATTEMPT-1 (issue 1): OURS's first attempt alone (forced answer after 1 execution, no retry), scored by the production
  reader and charged its tokens, is in every hull (STORM: ATTEMPT-1-B4k; PEARL: ATTEMPT-1). STORM E-0253 BUDGET-4k rows join
  the hull for any task x seed where they are complete (else absent, stated).
- Tests: STORM 5 cells (OURS-B4k), PEARL 5 cells (OURS); 10 tests, max-t over 10. KILL iff all 10 FUTILE.
- Degenerate contrasts (issue 3): if a cell's paired bootstrap spread is 0, its upper bound on gain is the larger of the
  bootstrap ucb and the exact one-sided 95% bound 1 - 0.05^(1/n) (n = problems; BWOR 82 -> 3.6%); FUTILE needs that < 0.01.
  Seeds are averaged within problem (n = problems).

Review 2 (Codex, 3 blocking, all accepted as proposed; overrides the lines above where they differ):
- Sparse / degenerate cells (issues 1, 2): the bounds are the E-0253 Review-2 finite-sample rule: per problem, the paired
  three-seed difference takes one of 7 values (-1, -2/3, ..., +1); simultaneous multinomial bounds on those class masses
  (inverting the paired-difference test around the observed differences, unseen classes allowed), cost uncertainty
  propagated through the hull, selection of arm / mixture accounted for; FUTILE iff the resulting upper gain < 0.01 (an
  observed deficit against a cost-feasible rival can establish FUTILE). Replaces the Revision-1 fallback.
- FRESH rival (issue 3): on the same triggered rows (identical attempt 1 and trigger), a fresh re-solve with the ORIGINAL
  prompt only (no fact block), same retry seed, cap and answer rule, actual tokens charged; this policy (FRESH-B / FRESH) is in
  every hull of its model x task.
- Revision 2: 2026-12-08, before any data. Locked after review 2 (fixes as the reviewer proposed).

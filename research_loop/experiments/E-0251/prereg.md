# E-0251 · Routing silent wrong answers to THINK: (A) "No Best Solution" as a visible failure, (B) confidence-router feasibility

**In plain words**: E-0249: outside MAMO, FB-1>T loses to THINK mainly because CHEAP's runs-but-wrong answers are accepted
(8B BWOR: 11.4% of rows; formulation errors 45-79%, "No Best Solution" printed although an optimum exists 21-50%). An
oracle router (escalate every wrong accepted answer) would put 8B BWOR at 42.3% vs THINK 37.8%. (A) tests the free signal;
(B) measures whether the model's own token confidence separates wrong from right accepted answers well enough to route.

- Id: E-0251
- Type: (A) discriminative, offline; (B) feasibility gate (decides whether a full router experiment is run)
- Models / tasks: Qwen3-4B and Qwen3-8B; OptiBench third 202, BWOR 82, LogiOR 92, optc 128 (decision cells), MAMO 656
  (contrast); seeds 1..3; unit = problem (seeds averaged).

## (A) NBS escalation (CPU, stored E-0239 rows, E-0243 replay code unchanged except the trigger)
- Policies: FB-1>T+N and CHEAP>T+N = FB-1>T / CHEAP>T where an answer equal to the "No Best Solution" string (CHEAP or repair)
  is treated as a visible failure (escalates; tokens charged). Gold infeasible share per task reported (if a task has
  infeasible golds, the trigger costs them).
- Decision (per cell, 10 cells = 2 models x 5 tasks; MAMO included): FB-1>T+N minus the upper hull of E-0243's full policy
  set incl. FB-1>T and CHEAP>T+N (+ null, mixtures, free disposal) at its tokens; paired bootstrap 2,000 draws seed 0, hull
  rebuilt per draw, studentized max-t over 10 cells; WIN gain >= +0.01 and lcb > 0; FUTILE ucb < +0.01. Also FB-1>T+N vs THINK
  alone per cell (paired, 95%).
- Rows: cells_won_A. WIN iff >= 1; KILL iff all FUTILE; else HOLD.

## (B) Confidence-router feasibility (GPU, small)
- Generate CHEAP (E-0239 prompt, non-thinking, same sampling and seeds formula, seeds 1..3) with per-token log-probs of the
  sampled tokens (top-1 and top-5 alternatives) for both models on the 5 tasks; run and grade with the production harness.
  Check: CHEAP accuracy reproduces E-0239 within the seed noise (|diff| <= 3 pt per cell), else report.
- Features (label-free, from the program only): mean / min token log-prob over the code block; mean log-prob over numeric
  literals and over the objective / constraint lines; margin top1-top2 on those tokens; program length; plus the E-0249
  execution signals (NBS, status). Accepted = runs and prints a parseable number.
- Gate metrics per model x task, on accepted rows: AUROC (wrong vs right) of each single feature and of a logistic model on
  all features, 2-fold cross-fitted by problem id (folds fixed by sha256(id) mod 2). Routing simulation: CHEAP accepted
  unless the cross-fitted score crosses a threshold chosen on the other fold to maximize accuracy at <= THINK's mean tokens;
  routed and visibly failed rows go to the stored THINK row (same seed); FB-1 repair kept as in FB-1>T. Report policy
  accuracy and tokens vs THINK and vs FB-1>T per cell with paired 95% bootstrap.
- Gate (registered): PASS iff cross-fitted AUROC >= 0.75 on >= 2 of the 4 non-MAMO tasks for Qwen3-8B AND the simulated
  router's accuracy minus THINK has a positive point estimate at lower mean tokens on >= 2 of those tasks. PASS -> a full
  router experiment is preregistered on fresh seeds; FAIL (AUROC < 0.65 on all four) -> report that cheap-first does not pay
  on these tasks and recommend task-level THINK; otherwise unresolved.
- Breakdown: every number per model x task; logprob distributions per class; 10 quoted wrong-high-confidence rows per task.
- Budget: (A) CPU; (B) ~2 GPU-h (CHEAP only, ~0.7-2k tokens per row; 2 models x 1,160 problems x 3 seeds). Executor $12.
- Where: gpu-server + gs11 (D-064); one server per GPU, process/serve/ allowed (SJ_SERVE=1).

```predictions
- {role: win, metric: cells_won_A, group: nbs, direction: above, threshold: 0.5, p: 0.3}
- {role: kill, metric: cells_not_futile_A, group: nbs, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; override the lines above where they differ):
- (A) decision (issue 1): primary = frontier WITH NBS escalation (E-0243 policy set + CHEAP>T+N + FB-1>T+N) minus the
  original E-0243 frontier, both at the registered policy costs, rebuilt per paired draw (max-t over 10 cells; WIN / FUTILE
  as above). Whether repair adds value once NBS escalates = FB-1>T+N vs CHEAP>T+N (paired), reported.
- (B) gate (issue 2): the gate is the held-out (other-fold) routing gain at matched cost against the existing policy frontier
  (E-0243 set + the (A) NBS policies), paired bootstrap; PASS iff gain >= +0.01 with lcb > 0 on >= 2 of the 4 non-MAMO tasks
  for Qwen3-8B; REJECT the router iff the paired upper bound < +0.01 on all four; else unresolved. AUROC is a diagnostic only.
- (B) attribution (issue 3): the same fresh CHEAP rows are replayed with the learned threshold ENABLED and DISABLED (identical
  NBS escalation, repair and fallback); the enabled policy must beat the matched-cost frontier that includes the disabled
  policy on the qualifying tasks.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).

# E-0234 · Tool-sourced repair feedback vs agents that decide for themselves (Self-Debug, ReAct), per task

- Id: E-0234
- Gap: in E-0232 the agent baselines AGENT-3 and AGENT-THINK-2 received the project's own FEEDBACK (introspected
  signatures, non-existence + dir() names, importable solvers, output contract), so they were not the published agents:
  Self-Debugging (Chen et al. 2023) gives execution feedback only, and ReAct (Yao et al. 2023) lets the model choose its
  own actions (run code, read docs, test, submit). Whether feedback chosen by deterministic code beats agents that choose
  for themselves, at equal cost, is open (D-040). Decided per task (D-039).
- Estimand: per task (OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; 3 models each: Qwen3-8B,
  gpt-oss-20b, Qwen3-32B-AWQ), each FB policy's accuracy minus the upper hull of the baseline (tokens, accuracy) points
  at the FB policy's tokens (input + output), problem-weighted over the task's 3 model cells.
- Hypothesis (mechanism): a small model in a failing program does not know which fact it lacks; a ReAct agent spends
  turns and re-read context looking (or does not look), and Self-Debug's stderr names the failure but not the fix. Code
  that reads the failing call from the traceback and introspects it delivers the missing fact in one turn. Predicted:
  FB-3 >= SD-3 and REACT at equal tokens, largest on Qwen3-8B and on API-failure rows; FB-THINK-2 >= SD-THINK-2 and
  REACT-THINK.
- Rival mechanism: the gain of a repair loop is resampling: any second attempt helps about equally (E-0232: one FEEDBACK
  repair fixed 33% of API failures, PLAIN 30%, a fresh draw 27%); a ReAct agent that can test its own code fixes silent
  formulation errors that no crash-time feedback reaches. Opposite prediction: FB-3 - SD-3 within +-1 pt on every task;
  REACT above FB-3 on BWOR / LogiOR / optc.
- Code change: new
- Inputs: experiments/E-0232/code (gen.py, feedback.py, lane.sh, build.py, finalize.sh, submit.sh, gpu-server_*.sh; copy, the
  fix-round-1 strict parser), E-0232 raw rows (nlp_data/rloop_raw/E-0232/raw: CHEAP / THINK s1-3, AGENT-3 = FB-3 and
  AGENT-THINK-2 = FB-THINK-2 chains, plain1 repairs, RESAMPLE, REVISE, DIFF / SC-3 inputs), experiments/E-0232/inputs/
  run_nlopt.py (P_FREE, P_MIP on MAMO, correct(), OR_CLEAN=1), experiments/E-0232/results/eval_ids.json.
- Arms (seeds 1..3; E-0232 settings: Qwen3 no-think / think, gpt-oss low / medium; sandbox 60 s / 4 GiB per execution;
  every call's input + output tokens charged):
  - Ours (reused from E-0232, unchanged): FB-3 (= E-0232 AGENT-3: CHEAP s; on a visible failure, FEEDBACK -> non-thinking
    repair, up to 3 turns) and FB-THINK-2 (= AGENT-THINK-2: THINK s; FEEDBACK -> thinking repair, up to 2 turns).
  - SD-3 (Self-Debug, generated): FB-3 with PLAIN feedback (stderr / status line only, the same single-turn repair prompt);
    turn 1 = E-0232's plain1 row where its prompt is byte-identical (checked), turns 2-3 generated.
  - SD-THINK-2 (generated): FB-THINK-2 with PLAIN feedback.
  - REACT (generated): one multi-turn conversation per problem with full history. Tools: `python(code, kind)` runs code in the
    same sandbox and returns stdout + stderr (last 1,500 chars); kind = "candidate" (a full solution program) or "test"
    (anything else: docs lookup, small checks), declared by the model before execution (review_2 issue 2);
    `submit(program)` ends the episode. The model decides
    which calls to make (it may read help(), dir(), inspect, test snippets, check solvers). The submitted program is
    graded by the common reader under the strict contract (as every arm); no submit -> the most recent completed,
    contract-valid "candidate" call; none -> failure.
    Non-thinking; cap 8 tool calls and 12k output tokens per problem. The system prompt names the tools and the output
    contract only (no hints about libraries or debugging).
  - REACT-THINK (generated): REACT with thinking; cap 4 tool calls and E-0232's THINK output cap per call (q8b / oss20
    16k, q32b 32k), 40k output tokens per problem.
  - REACT-B / REACT-THINK-B (review_1 issue 1; budget-matched ReAct): the same episodes, but the agent's CURRENT complete
    solution (the most recent completed "candidate" call whose output is contract-valid; none -> failure; "test" calls
    never count, review_2 issue 2) is returned as soon as the episode's
    input + output tokens reach a budget B; B per model x task cell = the mean input + output tokens of FB-3 (for
    REACT-B) and of FB-THINK-2 (for REACT-THINK-B) in the reused E-0232 rows, fixed in results/budgets.json before any
    ReAct generation. Read offline from the logged episodes (token count at every turn); actual tokens charged.
  - SD+C (review_1 issue 2; generated): FB-3 with feedback = stderr / status + the identical importable-solver list +
    the identical output-contract line, no symbol facts (no signatures, docstrings or dir() names). SD+C-THINK likewise for
    FB-THINK-2. In the decision hull (review_2 issue 1); lookup credit for a winning FB policy comes from its own paired
    comparison with its control (FB-3 vs SD+C, FB-THINK-2 vs SD+C-THINK).
  - Reused baselines: CHEAP, THINK, SC-3, DIFF, RESAMPLE, REVISE.
- Hull (decision, per task): upper hull of CHEAP, THINK, SC-3, DIFF, RESAMPLE, REVISE, SD-3, SD-THINK-2, REACT,
  REACT-THINK, REACT-B, REACT-THINK-B, SD+C, SD+C-THINK (+ null point, randomised mixtures, free disposal), per model cell, at the FB policy's input + output tokens;
  the task gain = problem-weighted mean of its 3 cell gains. Not in the hull: FB-3, FB-THINK-2, OURS, OURS-PLAIN.
- Decision with uncertainty: paired bootstrap (2,000 draws, seed 0) over problem ids within task, all models / seeds /
  arms carried together, every cell hull rebuilt per draw. 10 tests (2 FB policies x 5 tasks) with a STUDENTIZED
  simultaneous max-t band (review_2 issue 3): se_k = bootstrap standard deviation of test k's draws; c_lo = q95 over draws
  of max_j (draw_j - gain_j) / se_j, c_hi = q95 of max_j (gain_j - draw_j) / se_j (tests with se_j = 0 excluded from the
  maxima); lcb_k = gain_k - c_lo * se_k, ucb_k = gain_k + c_hi * se_k; a test with se_k = 0 has lcb_k = ucb_k = gain_k. Test k WINS
  iff gain_k >= +0.01 and lcb_k > 0; LOSES iff ucb_k < 0. tasks_won = number of winning tests; tests_not_lost = number of
  tests not losing. Futility (review_1 issue 3): a task is FUTILE iff both FB policies' ucb_k < +0.01 (a worthwhile gain
  ruled out); tasks_not_futile = number of tasks not futile. WIN iff tasks_won >= 1; KILL iff tasks_not_futile = 0 (FB
  dropped on all five tasks; tests_not_lost = 0 additionally reported as demonstrated harm); else HOLD. A futile task
  drops FB there even under HOLD. Per-task table of
  all 10 tests is the primary report (no pooled number).
- Mechanism credit (review_1 issue 2, review_2 issue 1): traceback-specific lookup is credited for a winning FB policy on
  a task only if its own paired accuracy difference with its control (FB-3 - SD+C, FB-THINK-2 - SD+C-THINK) has lcb > 0 (same bootstrap); otherwise a win is
  reported as a policy win without the lookup mechanism.
- Reported (not decided), per task and per model with the same bootstrap: FB-3 - SD-3 and FB-THINK-2 - SD-THINK-2 paired
  accuracy at their own tokens (the FEEDBACK effect); REACT's tool-call mix (help / dir / inspect / test / submit counts)
  and whether it ever inspects the failing symbol; fix rate per E-0231 category on CHEAP s visible failures for FB-3, SD-3
  and REACT; output-token-only hulls.
- Units: problem x model cell (3,480), 3 seeds averaged into the unit.
- Units per arm: 3480
- Scorer: E-0232's strict common reader and run_nlopt.correct against OR_CLEAN keys; scripts/score.py on
  results/per_unit.jsonl (finalize.sh writes tasks_won, tasks_not_futile and tests_not_lost as constant columns).
- Sanity test: (0) SD-3 turn-1 prompts byte-identical to the reused plain1 prompts (else regenerate turn 1, counted);
  (1) REACT harness on 3 fixtures: a program that crashes on a wrong signature, a "No Best Solution" case, a submit
  without a terminal answer; tool outputs and the graded program logged; (2) the hull / max-t fixture (two tasks, known
  draws -> known band); (3) smoke: 1 model x 2 tasks x 5 problems x every generated arm through the production scorer.
- Threshold basis: +1 pt as in E-0232 (the pooled CI half-width there; per-task CIs are wider, so a WIN needs a larger
  margin in practice); LOSE when the simultaneous upper bound is below the frontier.
- Budget: 16 GPU-h (REACT-THINK dominates); executor $20.
- Where (D-035): gpu-server GPUs with < 1 GB used immediately before start first (never GPUs in use by others), then parallel
  Slurm shards on -p RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64.
- Actions: win on a task -> idea 1's method there = tool-sourced feedback repair (FB-3 or FB-THINK-2), with the FEEDBACK
  effect over SD as the mechanism evidence; hold -> report per task; kill -> deterministic feedback is dropped for these
  five tasks; the REACT tool-call mix says whether models look up the facts themselves.

```predictions
- {role: win, metric: tasks_won, group: fb, direction: above, threshold: 0.5, p: 0.35}
- {role: kill, metric: tasks_not_futile, group: fb, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted): budget-matched ReAct (current solution returned at the FB policies' reused
costs, fixed before generation) in the hull; SD+C control (stderr + the same solver list and contract line) gates credit
for traceback-specific lookup; futility rule (both FB ucb < +1 pt on a task -> drop there; all five -> KILL).

Review 2 (Codex, 3 blocking, all accepted): SD+C / SD+C-THINK in the decision hull, lookup credit from each FB policy's own
paired control; ReAct calls declared candidate / test before execution, budget cutoff scores the last valid candidate
(none -> failure); studentized max-t band (per-test bootstrap SE; zero-width bounds for constant contrasts).

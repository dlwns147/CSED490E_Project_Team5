status: abandoned        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0256 · STORM / PEARL 2-turn token-budgeted loop: OURS vs caps

## Milestones
- [x] code written (files): code/gen256.py (generation: STORM tool loop with thinking budget, execution cap, fork after execution 1,
  triggers, facts, OURS / FRESH retries; PEARL loop the same without budget), code/lane.sh, code/gpu-server_{launch,run,watch,pull}.sh,
  code/analyze256.py (production scorer: hull gain, max-t bootstrap, finite-sample upper gain, tables, sanity (0) / (1)), code/early.sh
  (D-079 early per-task tables), code/finalize.sh. Harness copies: code/storm/ (E-0253 code: E-0235 spec.py, e0232 reader, fb/, gen253.py
  for loop pieces / FORCE / facts), code/pearl/ (E-0252 code: E-0240 spec.py, e0232, fb/, gen252.py for clean_err / facts setup).
- [x] sanity (0): stored FULL rows reproduce E-0235 / E-0240 tables, 10/10 cells (accuracy tol 0.05 pt, in+out tokens tol 1):
  results/sanity0.md "ALL OK".
- [ ] smoke through the production scorer (2 tasks x 5 problems x all arms; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Implementation choices (prereg leaves these open; fixed before any data)
- STORM thinking: STORM runs with its harness's empty think block (E-0235: enable_thinking False), so it writes no `<think>` content; its
  reasoning text outside ```python blocks is counted as its thinking (Revision 1: "the code, the tool call and the answer after it are NOT
  capped"). Thinking tokens per call = completion tokens minus vLLM-tokenized code-block text. Cap hit outside code -> E-0253 FORCE text once,
  then no budget; cap hit inside an open code block -> the code continues uncapped until the block closes (counted `susp`), then the budget
  resumes. After forcing nothing is capped (as E-0253 loop_one).
- T2 cap: the harness's own [SYSTEM] "exceeded the allowed number of code executions" note after execution 2 (ATTEMPT-1: after execution 1),
  then one final call. No program is executed in that final call (E-0235's loop could run one there). PEARL: the same note text ending
  "Please write your final answer block now." (no literal `<answer>` tag: PEARL's parser rejects an answer span containing another tag;
  found with a mocked client before any data).
- ATTEMPT-1 is a fork of the T2-B4k (STORM) / T2 (PEARL) episode right after its first execution: identical first turn.
- Fact block (OURS): HEADER + v2 symbol facts of the last program's error + its status line when it failed (or the NBS line it printed) +
  "Your previous answer X was not printed by any of your program runs." when that holds + solver-package line + output contract.
- FUTILE bound (Review 2): per rival arm, finite-sample multinomial bound on the 7-class paired accuracy difference + one-sided t bound on the
  paired cost difference, all Bonferroni-simultaneous (alpha 0.05 / 10 per test, split over rivals x {acc, cost}); U = min over cost-feasible
  arms and two-arm mixtures (null always feasible). WIN = gain >= 0.01 and bootstrap max-t lcb > 0 (base rule).

## Calls
- 2026-12-08 exec_1: implemented code (files above), sanity (0), mocked-client tests (scratchpad), smoke lanes queued.

## Breakdown and outputs
(pending)

## Deviations from the prereg
(none yet beyond the implementation choices above)

## Problems / what a fix round needs
(none yet)
- 2026-12-08 01:1x: abandoned by D-088 (specialists out of scope); lanes stopped, queued lines in process/gpu-serverq/parked_specialists_D088.txt; rows kept.

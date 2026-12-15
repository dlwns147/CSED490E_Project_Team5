# Preregistration — Printed-value reader replay on the E-0107 Euler bank

- Type: poc (pilot tier, CPU only; a retrospective screen on the bank that suggested the idea, preparation for a fresh paired pilot; no claim-status change)
- Target claims: C-0191 (primary), C-0174; related: C-0186, C-0117
- Code change: small (one new analysis script reusing the E-0115 rebuild, grading and bootstrap code)
- Depends on: none
- Inputs (check each exists at launch):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_attempts.jsonl` (510 attempt rows)
  - `.../E-0107/results/bank_events.jsonl` (tool events with code and output, keyed by attempt)
  - `.../E-0107/results/bank_http.jsonl` and `.../E-0107/results/detok.jsonl` (responses, token ids, usage)
  - `.../E-0107/code/e0107_bank.py` (grader returned by `problems()`)
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0115/code/e0115_restartk.py` (rebuild, selection chain, bootstrap)
  - `~/SJ/POSTECH/nlp/poc/tir_native.py` and `~/SJ/POSTECH/nlp/poc/e0103_core.py` (tool-output and logging boundary)
- Start from: `e0115_restartk.py` (attempt rebuild, `capped_restart`, grader call, problem-clustered bootstrap); the new parts are the reader and the shuffle diagnostic.
- One-item command: `python <engine-assigned experiment dir>/code/e0xxx_printfb.py <E-0107 results dir> <new results dir> onecheck` (problem pe153, 3 seeds, as in E-0115's one-item check).
- Expected fields: per attempt `submitted`, `candidate_R1`, `candidate_R2`, `n_tool_cells`, `max_out_len`, `output_kind` (stdout, traceback, timeout), `correct_text_fallback`, `correct_R1`, `correct_R2`, `gold_le_100`.
- Question: On never-submitting attempts, how often is the last integer printed by the attempt's own code the right answer, and what is the net utility change (rescues minus harms) from using it instead of the text fallback, at unchanged generated tokens?

```predictions
- claim: C-0191
  role: win
  metric: U_gen
  group: ONE_PF
  vs: ONE
  direction: above
  threshold: 1.0
  why: "the frozen reader rescues at least about 4.1% of never-submitters net of harm, worth at least one utility unit at unchanged tokens"
- claim: C-0191
  role: win
  metric: U_gen
  group: ONE_PF
  vs: ONE_PFSHUF
  direction: above
  threshold: 0.75
  why: "the gain exceeds what a number printed in another problem's transcript earns by coincidence (diagnostic, not a mechanism proof)"
- claim: C-0191
  role: kill
  metric: U_gen
  group: ONE_PF
  vs: ONE
  direction: below
  threshold: 0.25
  why: "fewer than about 2 net hits in 125 never-submitters means this frozen reader has no value worth chasing; the broader C-0174 stays open"
- claim: C-0174
  metric: U_gen
  group: RESTART_PF
  vs: RESTART
  direction: above
  threshold: 0.5
  why: "shown, not used for the verdict: the reader also applies to a second attempt that again fails to submit"
```

## Design
- **Frozen rule R1 (primary), fixed before any label is read.**
  - For an attempt with no submission, take the cells of the final solver try, drop every cell whose code contains `submit(`, and keep the last cell with non-empty output.
  - Output eligibility is frozen before labels. Tracebacks and timeout messages are ineligible, and the candidate comes only from stdout that is not an error line.
  - The candidate is the last standalone integer literal (optional leading minus, at most 40 digits). Digits inside decimals, scientific notation, and substrings of longer integers are not candidates.
  - If no candidate exists, the answer stays the runner's text fallback. R2 (most frequent printed integer, ties to the latest) is secondary.
- **Arms** (same 510 attempts, tokens identical): ONE (runner rules), ONE_PF (submission, else R1, else text), ONE_PFSHUF (R1 candidate from another problem's never-submitted attempt of the same seed, 1,000 draws, diagnostic), RESTART (E-0115 baseline), and RESTART_PF (a2 submission, else a2 R1, else a1 R1, else the RESTART text chain).
- **Utility.** Report rescue and harm counts separately: ΔU = 100·P(N)·(rescue − harm).
- **Power.** The script first writes `mde.json` with s_D of the ONE_PF − ONE problem-level differences and MDE = 2.80·s_D/√170. It also writes the MDE projected for a fresh bank. The run is a screen that can advance, kill the frozen reader, or report imprecise.
- **Sanity tests.**
  - (a) The rebuilt ONE and RESTART reproduce E-0107's 50.98% and E-0115's 53.92%.
  - (b) A whole-bank check of tool-output length and of the logger versus tool-driver truncation. If logs do not match what the deployed policy sees, the run is infeasible.
  - (c) Fixtures: empty output, submit-only cell, negative integer, 40+ digit integer, two integers in one cell, a traceback with a line number, a timeout message with a duration, a decimal, and scientific notation.
  - (d) A planted synthetic bank recovers its known rescue rate and the analytic ΔU exactly.
  - (e) Adjudication of 30 reader hits and 30 random misses against the problem statement.
  - (f) Grading reported strict and numeric-equivalence-corrected, as in E-0115.
- **Accounting.** Report generated tokens, input tokens and active-parameter tokens beside the contrasts (identical across reader arms). No deployment-specific input coefficient is asserted.
- **Controlled.** Same 170 problems, attempts, grader and selection rules; 20,000 problem-clustered bootstrap resamples (seed 0).

## Metrics
- **Primary:** the U_gen difference ONE_PF − ONE, with rescue and harm counts; the hit rate over the 125 never-submitters with a problem-clustered interval; and ONE_PF − ONE_PFSHUF.
- **Secondary:** R2, RESTART_PF − RESTART, strata (gold ≤ 100 versus > 100, never-submitters versus late submitters), and the share of never-submitters with any eligible candidate. Also finish reason and failure kind for hits and misses.

## Decision rule
| Outcome | Interpretation | Claim status change | Next |
|---|---|---|---|
| Net gain ≥ +1.0, ≥ shuffle + 0.75, adjudication confirms | Advance as an answer-recovery baseline | none (pilot) | Freeze R1, then a fresh paired reader pilot sized from the fresh-bank MDE; admit it only if the MDE is below the observed gain |
| Net gain below +0.25 | Killed for this frozen reader only | none; C-0174 stays open | A: record the result and consider a broader reader |
| Otherwise | Imprecise hold | none | Fold into any fresh bank only if the projected MDE is below the observed gain |
| Logs truncated or incompatible, baseline not reproduced, or fixtures fail | Infeasible or pipeline bug | none | Void, fix, rerun |

## Budget
0 GPU-hours; at most 1 hour of CPU wall-clock.

## Pseudocode
```
A = load(bank_attempts); E = group(bank_events 'tool' by attempt key, final solver try); G = grader from e0107_bank.problems()
for each attempt with submitted == False:
    cells = [e for e in E[key] if 'submit(' not in e.code and eligible_stdout(e.out)]
    cand = last_standalone_int(cells[-1].out) if cells else None
assert ONE and RESTART reproduce E-0107 / E-0115 numbers; run fixtures; check logger vs tool-driver boundary
arms: ONE, ONE_PF, ONE_PFSHUF, RESTART, RESTART_PF
write mde.json first; then paired problem-clustered bootstrap -> metrics.json; adjudicate 30 hits and 30 misses
```

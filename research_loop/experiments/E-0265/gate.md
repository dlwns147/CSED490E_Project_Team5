# E-0265 gate note (user-assigned, no value gate: user 12-14 "1 해봐", D-108)

## Question (user-assigned)
Does an execution-signal escalation policy beat the idea-1 pipeline on the accuracy-tokens trade-off: CHEAP solve ->
on a visible failure one FACT repair (D-054: one repair) -> when the final program output shows a label-free execution
signal of a silent wrong answer (first of all the program's own "No Best Solution" (NBS) branch for a non-optimal solver
status; also the EXEC union: NBS, 0, extreme values, stderr, status words), escalate to THINK on that problem?
Computed from stored rows only (CPU; no GPU, no new generation).

## Measured premises (E-0258 stored rows, post-hoc CPU analysis, not audited:
## experiments/E-0258/results/post_d102/d102_results.md "Q3 compact"; NOTE.md)
- NBS precision on wrong answers 0.82-1.00 across cells; recall on silent wrong answers 15-81% (e.g. q4b MAMO cheap
  72/175 = 0.41, fact_final 48/319 = 0.15; q4b OptiBench 0.17-0.18; q4b optc 0.45-0.81); false alarms on correct ~0
  except q4b BWOR (0.14-0.18).
- E-0258 arms per model x task x seed 1-3 (nlp_data/rloop_raw/E-0258/raw): dag, fact (up to 3 rounds; round 1 = one
  repair), free, freet, fresh, repplain1-3 (Self-Debugging rounds). Models: q4b (Qwen3-4B), q8b (Qwen3-8B), goss
  (gpt-oss-20b), nemo8b; tasks MAMO, OptiBench, BWOR, LogiOR, optc. Which arm is the THINK baseline and whether
  every (problem, seed) has a THINK row is a fact to verify by probe, not to assume.
- Related audited results: C-0384 / E-0243 FB-1>T (one tool-sourced repair, THINK only if the repair still fails)
  beat the control hull on Qwen3-4B / 8B MAMO by +2.1 / +3.2 pt at matched tokens; E-0258 HOLD (FACT wins Qwen MAMO);
  E-0264: FACT's 4B MAMO gain is the diagnostic block (C-0385).

## Constraints the design must keep
- Per task x model results and decisions; never a pooled average (D-039). Tokens = all input + output of every call
  the policy makes, the same accounting for every arm, re-sent input counted (D-027; no post-hoc cost redefinition).
- One repair only (D-054). No check / no gold labels inside the policy (G-1 no-check setting).
- Comparators at matched cost: CHEAP+FACT-1 (no escalation), THINK alone, FACT-1>T (escalate only on a still-visible
  failure, the C-0384 form), FACT-1 + escalation on visible failure OR execution signal, and a random-escalation control
  at the same escalation rate per cell (does the signal itself matter?). Self-Debugging (repplain1) beside them.
- Stored rows are reused: the selection of signal and thresholds must be fixed before looking at the outcome of the
  policy; if any knob is fitted, fit on a split and evaluate on the other (the d102 numbers above were already seen).
- Code exists at nlp/code (analysis/, method/); executors write new analysis code under the experiment folder.

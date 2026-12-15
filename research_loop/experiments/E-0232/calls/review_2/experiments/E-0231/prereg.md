# E-0231 · Failure analysis of no-example cheap OR programs (descriptive; D-036)

- Id: E-0231
- Gap: idea 1's "missing fact" drifted from the API fact the model lacks (records 10-17/18: hand-written 6-line OR-Tools
  snippet; gain grows as the model shrinks) to a BM25-retrieved multi-model solved program (formx), which also carries the
  formulation. Which facts the models actually lack on the current 5 OR tasks is not measured.
- Estimand: per model x task, the distribution of failure causes of no-example cheap programs, and which causes the formx
  example and full thinking remove (paired on problem x seed).
- Code change: new (analysis only; CPU; no generation; no decision rule: descriptive, no predictions block)
- Inputs: stored no-example cheap rows (P_FREE / P_MIP): the reused / generated CHEAP-N files listed in
  experiments/E-0230/results/reuse.json and the E-0230 raw dir; E-0228 per_unit / raw rows for formx (CHEAP-M) and formxt
  (THINK-M); run_nlopt.correct and OR_CLEAN keys. Only rows already on disk; if a model x task has no no-example rows yet,
  say so.
- Units: problem x seed rows, by model (Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ) x task (OptiBench third 202, MAMO audited 656,
  BWOR 82, LogiOR 92, optc 128).
- Categories (fixed before reading rows; refine only by splitting "other", and say so):
  A API misuse: non-existent attribute / method (name it), wrong signature / argument types, wrong enum / constant;
  B environment: stdin read, missing import, library absent, timeout / memory;
  C solver-status handling: value printed for a non-optimal status, "No Best Solution", infeasible / unbounded printed;
  D output contract: no value, extra text, several numbers, value unreadable by the common reader;
  E runs, wrong value, auto-classified where possible: integrality (fractional where integer required, or answer equals the
    LP relaxation), objective sense (value equals the opposite-sense optimum when cheaply computable, else unknown),
    scale / units (ratio to gold in {10^k, 1/10^k, 100, 60, ...}), constant offset; else E-other (formulation);
  F correct.
- Also: (1) top 20 wrong API names / calls per library with counts and models; (2) for each category, the share of rows the
  paired formx row turns correct, and the share the paired formxt (think) row turns correct; (3) 30 randomly sampled (seed 0)
  E-other rows per model read by the executor and labelled (missing constraint, wrong coefficient / data reading, wrong
  variable domain, wrong objective, misread question), each with a one-line quote; (4) which solver library each model uses.
- Outputs: results/failure_table.md (counts and % per model x task x category), results/api_errors.md, results/fixes.md
  (category x what fixes it), results/eother_labels.md, report.md (one page: what the facts the models lack are, by model).
- Budget: CPU only; executor $10.

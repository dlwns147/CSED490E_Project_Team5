# E-0233 · Idea 1 as an up-front, tool-built, per-model errata (no examples) inside error-type routing

- Id: E-0233
- Gap: idea 1's evidence is that a missing library fact given BEFORE generation helps small models (records 10-17: a
  hand-written 6-line OR-Tools snippet, Qwen3-8B 34.3% -> 51.7%; failure-triggered docs never beat it, N16), but the
  snippet was hand-written. E-0232 gave tool-sourced facts only AFTER a failure: one repair fixed 33% of API failures vs
  27% for a fresh redraw, and OURS tied RESAMPLE (72.8 vs 72.9%). E-0231 shows each model's API failures concentrate on a
  few calls (Qwen3-8B: MakeRowConstraint signature 152 rows, SumArray.Value 80, Objective.Minimize 47, cvxpy ones 43,
  sum_entries 31; gpt-oss-20b: float coefficients in CP-SAT 30). Whether a fact list built automatically from the model's
  OWN failures on non-evaluated problems, given up front, beats agents and cascades at equal cost is open (D-038).
- Estimand: pooled over the 15 cells of E-0232 (Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ x OptiBench third 202, MAMO audited
  656, BWOR 82, LogiOR 92, optc 128), for each of the four errata policies P in {E-CHEAP, E-DIFF, E-AGENT-3, E-OURS},
  P's accuracy minus the upper hull of E-0232's baseline (tokens, accuracy) points at P's own tokens (input + output,
  errata build charged); the errata decision uses the best of the four (review_1 issue 1, review_2 issue 1). Second decision (routing adoption, metrics.json "routing"): E-OURS against the hull EXTENDED with E-CHEAP,
  E-DIFF and E-AGENT-3 (review_1 issue 2).
- Hypothesis (mechanism): a model's API misuse is a stable property of the model (it re-makes the same wrong call across
  problems), so the facts that correct it can be read once from the tools on unrelated problems and prevent the failure
  at the price of a few hundred input tokens, instead of being paid for per problem after the fact (agent) or by thinking
  (cascade). Predicted signature: the drop in visible failures is concentrated on calls the errata covers, is larger with
  the model's own errata than with another model's, and E-CHEAP's accuracy rises without its tokens rising more than the
  errata length; with more cheap pairs agreeing, E-OURS reaches OURS-level accuracy with fewer THINK fallbacks.
- Rival mechanism: the gain from up-front facts (records 10-17) came from a worked code pattern, not from facts; a list of
  signatures / non-existence statements is ignored, or fixing the API turns crashes into running-but-wrong programs
  (records 10-18: pass-but-wrong 30% -> 38%). Opposite prediction: E-CHEAP's visible-failure drop on covered calls is no
  larger than on uncovered calls and no larger than with X (another model's errata) or R (random API facts of equal
  length); E-OURS <= OURS + 0.5 pt; the accepted-but-wrong rate rises.
- Code change: new
- Inputs: experiments/E-0232/code (gen.py, lane.sh, feedback.py, build.py, finalize.sh, submit.sh, gpu-server_*.sh; copy, after
  E-0232 exec_4's strict answer-contract parser and doctest stripping), experiments/E-0232/results (per_unit.jsonl,
  metrics.json and the raw rows under nlp_data/rloop_raw/E-0232/raw as rebuilt by exec_4: every baseline arm and E-0232's
  THINK s rows, reused unchanged), experiments/E-0231/code/classify.py (failure categories and the wrong-call key; copy),
  experiments/E-0232/inputs/run_nlopt.py (P_FREE, P_MIP on MAMO as E-0232, correct(), OR_CLEAN=1), E-0230's evaluated /
  non-evaluated id lists (results/eval_ids.json and the OptiBench / MAMO complements).
- ERRATA (built once per model, before any evaluated generation, no labels read; review_1 issue 3): BUILD SET = every OptiBench problem
  outside the evaluated third (403) + every MAMO problem outside the audited 656 (207); 0 overlap with evaluated ids
  (checked). One CHEAP draw (E-0232 CHEAP settings, seed 0, no errata) per build problem per model; run in the same
  sandbox; every visible failure (strict contract) classified by classify.py into its wrong-call key, and each key RESOLVED
  to the Python object it concerns from the failing program and traceback (the attribute / name looked up for a
  non-existent symbol; for a wrong-signature key the Python-level callable invoked on the failing line, e.g.
  pywraplp.Solver.RowConstraint / Constraint.SetCoefficient for "ortools C++ signature (MPSolver::MakeRowConstraint)";
  for a modelling-rule key the operator / function on the failing line). Keys are ranked by row count among RESOLVED keys
  (ties: key string); unresolved keys and their row counts are written to errata/unresolved_<model>.json and the
  coverage (share of build failures whose key is rendered) is reported before evaluation; a key enters iff it occurs >= 2 times; entries are appended in rank order until the errata
  reaches 400 tokens (model tokenizer). Entry text, built by tools only, fixed field labels: non-existent name / attribute
  -> "`<name>` does not exist in `<parent>`" + the 5 public names of dir(parent) closest by difflib ratio; wrong signature
  -> inspect.signature or the pybind first docstring line (no doctest / example lines); modelling rule -> the library's own
  exception message (most frequent text for the key, 300 chars). No example code, no human-written text beyond the field
  labels, no other model's output. Build tokens (input + output of the 610 draws) / 1,160 evaluated problems are charged to
  every E- arm of that model (also reported uncharged). The three errata files and their token counts are written before
  evaluated generation and not changed after.
- Arms (generated; E-0232 settings, seeds 1..3, s' = s%3+1; the errata is prepended to the CHEAP prompt only):
  - E-CHEAP (errata decision): errata + CHEAP s.
  - E-AGENT-3: E-CHEAP s; on a visible failure, E-0232 FEEDBACK -> non-thinking repair (errata kept in the prompt), up to 3 turns.
  - E-OURS (routing adoption): E-CHEAP s and s', each with ONE non-thinking FEEDBACK repair (E-0232 FEEDBACK, strict contract) on a
    visible failure; both answer and agree (run_nlopt.correct tolerance) -> accept; else THINK s (E-0232's THINK s row,
    reused, tokens charged as recorded).
  - E-DIFF: E-CHEAP s and s' agree -> accept, else THINK s (no repair; offline from the same rows).
  - X-CHEAP / X-DIFF (control): the errata of ANOTHER model (q8b <- oss20's, oss20 <- q32b's, q32b <- q8b's), same length cap.
  - R-CHEAP / R-DIFF (control): an equal-token list of the same entry types for symbols drawn uniformly (seed 0) from the
    public API of the libraries the model's build programs imported, excluding the model's errata keys.
- Baselines (reused from E-0232 after its fix round, not regenerated): CHEAP, THINK, SC-3, DIFF, AGENT-3, AGENT-THINK-2,
  RESAMPLE, REVISE, OURS, OURS-PLAIN.
- Hull (errata decision): per cell, the upper hull of E-0232's CHEAP, THINK, SC-3, DIFF, AGENT-3, AGENT-THINK-2, RESAMPLE,
  REVISE (+ null point, randomised mixtures, free disposal) at E-CHEAP's input + output tokens (build charged); not OURS,
  OURS-PLAIN or any E- / X- / R- arm. gain_vs_hull = problem-weighted mean of cell gains (E-0232's fixture). The same
  hull at E-OURS's tokens gives E-OURS's gain (used only in the kill row). Output-only hulls reported.
- Personalization (review_2 issue 2; metrics.json "personalization", not a scored row): paired pooled E-CHEAP minus
  X-CHEAP accuracy (same bootstrap; charged tokens reported beside it); the per-model build is adopted over a transferred
  list iff its lcb > 0. A transferred list that clears the errata decision remains eligible for deployment.
- Routing adoption (review_1 issue 2; scoped to the measured policies, review_2 issue 3; metrics.json "routing", not a scored row): E-OURS vs the upper hull of the eight
  E-0232 baselines + E-CHEAP + E-DIFF + E-AGENT-3 (each charged its build and prompt tokens) at E-OURS's tokens; adopt
  routing iff gain >= +0.01 and its lcb > 0. THINK-family rivals are not given the errata (review_1 issue 2, part
  rejected): E-OURS's THINK fallback is E-0232's THINK s without errata, so the errata reaches only cheap calls in every
  E- policy and THINK-family rivals are matched to what E-OURS's THINK calls receive. No THINK-with-errata policy is
  generated, so T-1's same-fact question (check vs think when both get the fact) is left open by this run.
- Mechanism rows (reported): per model, visible-failure rate of CHEAP vs E-CHEAP vs X-CHEAP vs R-CHEAP, split into rows whose
  CHEAP s failure key is covered by the model's errata vs not covered; pass-but-wrong rate; E-OURS vs OURS accepted share,
  accepted-but-wrong rate and THINK-fallback share; E-OURS - OURS and E-DIFF - DIFF (accuracy, tokens) per cell with the
  same bootstrap CI; errata coverage (share of build failures whose key is in the errata).
- Units: problem x cell (3,480), 3 seeds averaged into the unit.
- Units per arm: 3480
- Scorer: E-0232's (strict, after exec_4) common reader and run_nlopt.correct against OR_CLEAN keys; scripts/score.py on
  results/per_unit.jsonl.
- Sanity test: (0) build-set ids disjoint from evaluated ids (0 overlap); (1) every errata entry resolves by introspection
  in the evaluation sandbox and contains no code line (no "=", "(" ... ")" statement lines, no ">>>"); a fixture key of
  each type renders to the expected text; (1b) the historical Qwen3-8B MakeRowConstraint failure renders as an entry naming the Python overload
  actually called (fixture); (2) the rebuilt E-0232 OURS number is reproduced from the reused rows
  (+-0.1 pt / 10 tokens); (3) smoke: 1 model x 2 tasks x 5 problems x every generated arm through the production scorer.
- Decision with uncertainty: E-0232's paired bootstrap (2,000 draws, seed 0, problem ids within task, all models / seeds /
  arms carried together, every cell's hull rebuilt per draw); WIN iff gain_vs_hull >= +0.01 AND gain_lcb > 0; KILL iff
  gain_ucb < 0; else HOLD. Here (review_2 issue 1): gain_vs_hull = the largest of the four policies' pooled gains (the
  selected policy, named in metrics.json); gain_lcb = its SIMULTANEOUS lower bound: its point gain minus the 95th
  percentile over the bootstrap draws of max over the four policies of (draw gain - point gain); KILL needs ALL four to lose: all_ucb = max over the four policies of their gain_ucb < 0. finalize.sh
  writes gain_vs_hull, gain_lcb and all_ucb into every per_unit row (constant columns).
- Threshold basis: as E-0232 (+1 pt = the pooled CI half-width at this size; KILL if below the frontier at its own tokens).
- Budget: 16 GPU-h (charter cap; build 1,830 cheap draws + ~3 x 10,440 short cheap draws + repairs; THINK reused); executor $20.
- Where (D-035): gpu-server GPUs with < 1 GB used immediately before start first (never GPUs in use by others), then parallel
  Slurm shards on -p RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64.
- Order: E-0232's fix round (exec_4) must finish first; the build and smoke may run before it, evaluated scoring after.
- Actions: win -> idea 1 = tool-built errata up front in the selected policy (per-model only if personalization passes) (+ error-type routing only if the routing adoption rule
  passes); the mechanism rows are the analysis. hold -> report the errata effect and the covered / uncovered split as the
  finding. kill (all four uses lose) -> the up-front errata is dropped for this five-task mixture; X / R rows say whether the
  facts did anything at all.

```predictions
- {role: win, metric: gain_vs_hull, group: errata, direction: above, threshold: 0.0099, p: 0.35}
- {role: win, metric: gain_lcb, group: errata, direction: above, threshold: 0.0, p: 0.35}
- {role: kill, metric: all_ucb, group: errata, direction: below, threshold: 0.0, p: 0.3}
```

Review 1 (Codex, 3 blocking): issue 1 accepted (decision on E-CHEAP at its own cost; KILL only if E-CHEAP and E-OURS both
lose); issue 2 accepted in part (routing adopted only against a hull with E-CHEAP, E-DIFF, E-AGENT-3; THINK-family rivals
not given errata because E-OURS's THINK fallback has none); issue 3 accepted (keys resolved to the Python object before
ranking, MakeRowConstraint fixture, unresolved keys and coverage recorded).

Review 2 (Codex, 3 blocking, all accepted): errata decision over all four E policies at their own costs (best policy, simultaneous
lower bound; KILL only if all four upper bounds < 0); personalization a separate paired E-CHEAP - X-CHEAP decision; routing
adoption scoped to the measured policies, T-1's same-fact think comparison left open (no THINK-with-errata arm, budget).

# E-0266 · Executable assignment check + one fresh retry for silent wrong OR programs from small models

- Id: E-0266
- Gap: After one tool-sourced repair with THINK fallback (FB-1>T), the residual error of Qwen3-4B / 8B OR programs is
  mostly silent (the program runs and prints a wrong answer). No paper runs an executable assignment check (requirement
  predicates, an independent simulator, or a falsification battery) followed by a retry on small general models with
  every token charged against the one-repair frontier (process/frontier.md, G-23 row "What no method here does yet").
- Parent: C-0384 / E-0243 (FB-1>T, audited promote on Qwen MAMO) — this asks what to add after it; E-0265 (NBS-triggered
  THINK, infeasible: NBS reach 1.6-17%) — this replaces the trigger with an executable check of the printed solution.
- Premises: (1) FB-1>T Qwen3-4B MAMO 0.616 @ 4503, Qwen3-8B MAMO 0.813 @ 3038, OptiBench 0.389 @ 5924 / 0.543 @ 4476
  (E-0258 tests.md, from E-0239 rows; E-0243 audited). (2) Silent wrong 19-58% of answered runs after repair (d102,
  NOT audited; recomputed here on corrected keys). (3) E-0229: 0 faithful retries of 10 retry-eligible refutations
  (audited KILL; Lean route). (4) NEMO simulator loop fired on 1.2-5% of problems and fixed 11/15 with o3 (published).
- Author: claude (scout K2 of scouts/261214-1905-RSWS; the PI writes it)
- Design route: scouts/261214-1905-RSWS K2 (provisional claim C-0387; design confirmed: design_confirm_K2/answer.md)
- accept_if: none
- Gate objections: every open value-gate objection, quoted, -> its correction (review 1 checks each and blocks on any open)
  - Codex regate_1 O1: "'only for arms with UB ≥ 6 pt in a cell' can screen out P with 5-point reach, 80% recovery,
    zero damage and +4 at +950, allowing S with 8-point reach and +3.5 at +1,300 to ship in both MAMO cells. No
    applicable evidence bounds recovery at 50%." -> No 6 pt screen. The only stage-0 exclusion is analytic: an arm's
    accuracy gain over its base cannot exceed UB (the share of all problem-seeds it correctly flags as silent wrong;
    recovery <= 1, damage >= 0), so an arm is not run in stage 1 only if its UB upper 95% bound < 3.0 pt in every
    decisive cell (Arms, Decision table).
  - Codex regate_1 O2: "the estimand includes other-arm mixtures but WIN uses the baseline hull. In its own example P
    gains 3.5 while C's mixture gains 1.74, making the complete-envelope difference 1.76. Those rules reverse P's
    adoption." -> One envelope E for every margin: the upper hull of {base rows, THINK, A, C} and their mixtures
    (non-checker recipes, all charged). WIN for a checker arm X is measured against E only. Selection among qualifying
    checker arms is a separate, registered step (Decision table, selection).
  - Codex regate_1 O3: "'No arm ≥ +3 with CI > 0' retires an unresolved +2.8 [1.1,4.5]." -> KILL only when the arm's
    Holm-adjusted upper bound vs E is < +3.0, or by the analytic UB exclusion; every other result is HOLD.
  - Codex regate_1 O4: "the promised deployment layers do not establish faithful slot binding, and unavailable D is not
    evidence of zero detector reach." -> D is run only if probe p1 shows faithful slot binding on >= 90% of 40
    hand-checked development programs within the token ceiling; otherwise D is recorded "not built: <reason>", its
    comparison stays unresolved, and no zero-reach claim is made.
  - Codex regate_1 O5: "the FACT-1 fallback needs its base accuracy minus the actual matched-cost frontier added to its
    rescue ceiling." -> Base = FB-1>T final rows from E-0239 (p1 verifies). Only if they are unrecoverable does the base
    fall back to FACT-1; then SD-1 and FRAME-1 join E, and each arm's ceiling is UB minus (E at the arm's tokens minus
    the FACT-1 base accuracy), reported per cell.
  - Codex regate_1 O6: "The clustered precision and complete charged run cost remain projected." -> Probe p1 (before
    review 1) measures on development IDs: per-arm token cost, flag rates, paired SD and the problem-clustered
    bootstrap SE; the MDE is computed from them (Sample size).
  - Codex regate_1 O7: "The published simulator's objective agreement cannot in general detect over-restriction at a
    feasible suboptimal assignment." -> S's reach predictions are restricted to infeasible assignments and objective
    mismatches; over-restriction is predicted for no arm and reported as a separate error class.
  - Codex regate_1 repair: "Run all potentially winning recipes or leave their comparison unresolved ... separately
    select the cheapest qualifying efficient recipe ... Measure clustered variance and all live-arm costs." -> as O1,
    O2, O6; an arm not run is "unresolved", never "lost".
  - Claude gate missing: "stage-0 upper bound UB ... per arm (P, S, D, P0), on the stored FB-1>T final rows of q4b and
    q8b MAMO, re-scored on corrected keys" -> stage 0 of this run on evaluation IDs, after p1 on development IDs; keys =
    the corrected OR_CLEAN golds (as in E-0265 p1). Its 6 pt rule is replaced by the analytic rule of O1 (Codex O1).
  - Claude gate design (1)-(6): "(1) FB-1>T base rows come from the E-0239 rows behind E-0243's offline replay" -> O5.
    "(2) Re-score silent-wrong rows on corrected keys before stage 0" -> yes. "(3) Replace the point-estimate rule ...
    with paired arm-vs-arm intervals ... otherwise ship the cheaper arm under a stated NI margin" -> selection rule,
    NI margin 1.0 pt. "(4) Close the 3 <= UB < 6 gap: one stage-1 threshold" -> O1 (UB upper bound >= 3). "(5) Scope S's
    result as 'small-model simulator within +2.5k tokens, without self-test validation'" -> Scope line of the
    decision table. "(6) Cite 2612.02965 as P's nearest prior and its §2.2 no-review ablation as the recall prior" ->
    Strongest comparator / Premises.
- Strongest comparator: NEMO (arXiv:2601.21372) executable simulator loop, run here as arm S rebuilt with the same small
  model and charged (its o3 / Claude 3.7 pipeline is not run: superiority over full NEMO stays unresolved). Nearest
  prior of P: neuro-symbolic refinement (arXiv:2612.02965; its no-review ablation, LLM-verified rules, IndustryOR 30.91
  -> 34.55%, is the recall prior). Falsification battery (arXiv:2607.16646) as arm D if bindable (O4).
- Published reference numbers: NEMO Table 2 simulator ablation MAMO-Complex 50.9 -> 54.2%, BWOR 71.9 -> 75.6% (o3 +
  Claude 3.7, no tokens reported); arXiv:2607.16646 Table 7.1 deployment omission detection 0.0% vs 42.9% annotated.
  Models, tasks and accounting differ; no reproduction is attempted, no tolerance applies.
- Gate lines: scouts/261214-1905-RSWS K2 — Codex regate_1 shown/open/design and Claude gate_claude K2 (quoted above).
- Suite: CHARTER 3b Part A, standard no-check setting (3a); the checker is model-written, a check of kind (ii) under
  3e, so any WIN is reported as a check-assisted extension, not a no-check result.
- Estimand: per task x model cell, accuracy of checker arm X minus the envelope E at X's fully charged mean in+out
  tokens per problem-seed, paired over problems (seeds nested).
- Hypothesis: (M1, P) when the objective is right and the program's feasible set relaxes the true one, the optimum
  of the program violates a stated requirement, so substituting the printed solution into independently extracted
  requirement predicates flags it with ~0 false flags on correct runs; (M2, S) an independent small-model simulator also
  evaluates the objective, so it flags objective mismatches that P misses, at a build cost. One fresh retry naming the
  violation (failed program withheld; D-054 one repair after the base's) recovers part of the flagged runs.
- Rival mechanism: the extraction or simulator repeats the program's misreading (correlated error), so flags miss
  silent errors (low UB), and the named retry does no better than a blind retry (A) or than giving the unchecked
  requirement list to every run (C). Prediction on the same units: every checker arm's gain vs E <= 0 + noise.
- Code change: new
- Inputs: E-0239 raw rows behind E-0243 (FB-1>T, FACT-1, SD-1, THINK, with token ledgers; exact files frozen by p1),
  E-0258 eval_ids.json and corrected OR_CLEAN keys, E-0258 grader (feedback.answer_of, run_nlopt.correct), gs07 vLLM
  Qwen3-4B / 8B (/SSD/huggingface/Qwen), sandbox /SSD/sj_nlp/venvs/sbx.
- Units: one problem x seed (seeds 1-3), clustered by problem; split by SHA-256("E-0266|<task>|<id>"): lowest 20%
  development (p1 only), the rest evaluation.
- Units per arm: evaluation MAMO 525 problems x 3 seeds per model, OptiBench 162 x 3 per model.
- Pairing: paired
- Arms (all start from the stored base final row of the same problem-seed; one new retry at most):
  - BASE: FB-1>T final row (stored). E also contains THINK (stored), A, C, and their mixtures.
  - P: one call sees the problem text + the program's variable names and printed values (not code or constraints) and
    writes executable requirement predicates; the printed assignment is checked; any violation -> one fresh re-solve
    naming the violated requirement.
  - P0: as P with predicates written from the text alone (two calls), then mapped (sensitivity: value bias).
  - S: one call builds an independent simulator from the text (reads a decision vector, returns feasibility,
    objective, violated constraints); flag on infeasibility or objective mismatch > 1e-6 relative -> one fresh re-solve
    naming it.
  - P∪S: flag on either.
  - D: deployment falsification battery on a slot table from the same mapping pass (only if p1 binding holds, O4).
  - A: blind fresh re-solve on P's flags (no violation named).
  - C: the extracted requirement list given to a fresh re-solve for every run (unchecked specification).
  - Value exposure: stored programs re-executed with a value-dump harness; no exposed assignment -> no flag, counted in
    the full denominator. Ceiling: mean extra tokens <= +2,500 per problem-seed over BASE; an arm above it is ineligible.
- Runs on: gs07 RTX 3090 (vLLM bf16, non-thinking for checker / retry calls); every per_unit row carries ran_on.
- Scorer: E-0258 feedback.answer_of + run_nlopt.correct on corrected OR_CLEAN keys, all arms and the base re-scored.
- Breakdown: model, task, seed, arm, flag (yes / no), base status (silent wrong / correct / visible), error class of
  flagged runs (relaxation / over-restriction / objective, 60-row hand sample per decisive cell), exposure success.
- Recorded: predicates and simulator code, check outputs, retry program and output, in / out tokens per call, finish
  reasons, logprobs where the server returns them.
- Sanity test: planted programs (correct; missing constraint; wrong objective coefficient; over-restricted) give the
  expected P / S flags; base re-score reproduces E-0243 FB-1>T accuracy per cell within 0.5 pt (key corrections
  reported separately); token sums equal per-call ledgers exactly.
- Sample size: projected (not measured): discordance ~0.07 -> problem-level SE ~1.0 pt (MAMO 525 x 3, design effect
  ~1.3 -> 95% half-width ~2.6 pt), OptiBench half-width ~4.7 pt. p1 replaces this with measured paired SD and bootstrap
  SE per arm on development IDs; a MAMO cell whose projected MDE (80% power, Holm level) >= 3.0 pt is not decisive.
- Test: paired problem-clustered bootstrap, 10,000 draws, seed 266, E rebuilt per draw; Holm over every (arm, decisive
  cell) run in stage 1, one-sided for WIN at 2.5% family-wise; selection by paired arm-vs-arm intervals.
- Threshold basis: +3.0 pt = the smallest gain worth an extra checker call at <= +2,500 tokens (FB-1>T -> THINK costs
  +3.6k for <= +0.5 pt on 8B OptiBench); NI margin 1.0 pt for choosing the cheaper qualifying arm.
- Budget: <= 16 GPU-h (stage 0 ~2 GPU-h, stage 1 ~6-8 GPU-h), executor <= $15, each stage readable within 4 h wall
  clock on gs07 GPUs 4-7.
- Where: gs07 GPUs 4-7 (0-3 only if < 1 GB used), ssh gs02-gs07; released when stage 1 ends.
- Revises: none
- Decision table (per decisive cell = Qwen3-4B MAMO, Qwen3-8B MAMO; per model; OptiBench descriptive unless its CI
  excludes 0 positively):
  - Stage 0 exclusion: arm with UB upper 95% bound < 3.0 pt in both decisive cells -> not run in stage 1, retired for
    this trigger (analytic). Arms not built (D) -> unresolved.
  - WIN (arm X, cell): gain vs E >= +3.0 pt and Holm-adjusted lower bound > 0 -> X qualifies in that cell.
  - Selection among qualifying arms: the cheapest qualifying arm ships, unless a costlier one beats it at matched tokens
    with a paired lower bound > +1.0 pt (NI margin); ties within the margin -> cheaper.
  - KILL (arm X, cell): Holm-adjusted upper bound vs E < +3.0 pt -> X retired for that cell.
  - HOLD: anything else (incl. +2.8 [1.1, 4.5]) -> no claim; FB-1>T stays; next step a larger fresh-problem run.
  - A or C qualifies and no checker beats it beyond the NI margin -> the non-checker recipe ships; checkers retired.
  - Scope: S results read as "small-model simulator within +2.5k tokens, without self-test validation"; a P >= S result
    does not retire NEMO's full pipeline.
  - Under the rival (correlated misreading): low UB and/or A = C = P -> stage-0 exclusion or KILL; FB-1>T stays.
- Probes needed: p1 (development IDs, before review 1): freeze base rows (FB-1>T from E-0239, or the fallback and its
  ceiling); exposure rate per cell; per-arm flag rates, recall on silent wrong and false-flag rate on correct runs;
  per-arm charged tokens; D slot-binding on 40 hand-checked programs; paired SD and clustered bootstrap SE -> MDE.
- Verdict of record: locked code/analyze.py writes results/verdict_record.json (envelope with mixtures, Holm, selection
  rule: score.py cannot express it).
- Reviewed:
- Fix-checked:

```predictions
- {role: win, metric: accuracy, group: best_checker_arm, vs: envelope_E, direction: above, threshold: 0.03}
- {role: kill, metric: accuracy, group: best_checker_arm, vs: envelope_E, direction: below, threshold: 0.03}
```

## Review dispositions

## Revision history

# E-0262 · Solver-status trigger and status facts for the fact re-solve on hard OR tasks (D-102 P4)

**In plain words**: our re-solve loop (FACT, E-0258) fires only on visible failures (crash, timeout, no number). On the hard
tasks most wrong answers are silent, and a large share of them is the program's own "No Best Solution" (NBS) branch: the
solver did not return an optimal status. That is an execution signal like a crash (no gold answer, no judge). Here NBS also
triggers the loop, and the facts add what the solver itself reports (status; for infeasible models the constraints of an
irreducible infeasible subset; for unbounded ones the unbounded variables). Does this lift the hard tasks where FACT ~ FRESH?

- Id: E-0262 · Type: discriminative
- Gap: FACT's trigger ignores non-optimal solver exits; on bwor / logior / optc FACT-k minus FRESH-k is ~0 (E-0258) and
  FACT ends in more silent wrong answers than FRESH (d102: q4b optc .326 vs .185 of units).
- Parent: E-0258 (HOLD; FACT wins Qwen MAMO, ~SD elsewhere). Leaves open why the hard tasks get nothing; this tests one
  account (wrong formulation reported by the solver, not wrong API).
- Premises (stored rows, d102 analysis 2026-12-13, not audited; scratchpad d102/d102_results.md): among answered-but-wrong
  runs, NBS flags 20-55% (FACT final) / 24-81% (CHEAP) with precision 0.86-1.0 on Qwen hard cells; false alarms on correct
  runs 0-0.15; gold is never NBS in logior / optc and on 2 bwor problems. NBS-wrong share of all units after FACT-3:
  q4b bwor .07, logior .06, optc .15; q8b bwor .11, logior .12, optc .13.
- Strongest comparator: self-repair from execution feedback with solver diagnostics is not a published method on these
  tasks we know of; the closest are Self-Debugging (Chen et al. 2024; stored SD-1..3) and EvoR (Su et al. 2024; parked by
  the user, D-102, so superiority over EvoR stays unresolved). The rival that matters here is S-FRESH (same new trigger,
  no facts): it separates "more samples on flagged units" from "the solver's facts".
- Published reference numbers: none comparable (our tasks, models and loop); reported vs E-0258 stored arms.
- Gate lines: none (user-picked follow-up of E-0258, D-102; no scout batch).
- Suite: CHARTER 3b idea-1 suite restricted to the three hard tasks (BWOR 82, LogiOR 92, optc 128); MAMO / OptiBench left
  out because NBS-wrong runs there are few (d102) and FACT already wins MAMO.
- Estimand (Revision 1, after review 1): CONDITIONAL repair rate on diagnostic-eligible failures. Eligible unit = a
  (problem, seed) whose CHEAP or FACT program (stored rows, E-0239 / E-0258) ends in NBS AND whose replay in the sandbox
  captures a non-optimal solver status with a usable diagnostic (infeasible -> IIS found; unbounded -> unbounded variables
  found). From the SAME failed program, one re-solve per arm at the same max_tokens; repair = the re-solve's answer is
  correct. Contrast: repair(S-FACT) - repair(S-FEEDBACK), paired, clustered by problem.
- Hypothesis: verified diagnostics (which constraints conflict, which variables are unbounded) repair formulation errors
  more often than the raw solver status / log the model would otherwise see.
- Rival mechanism: the status alone (or any retry) does the work: S-FACT = S-FEEDBACK (= S-FRESH).
- Code change: new (status capture by replaying the stored program; IIS / unbounded extraction; three re-solve prompts) in
  nlp/code, frozen (sha recorded) before any eval lane.
- Arms (one re-solve each, Qwen enable_thinking false, max_tokens 8,192, E-0258 round-1 seed formula, same eligible units):
  - S-FACT (ours): original prompt + solver-package line + output-contract line + the verified diagnostic facts
    (status; IIS constraints by name / printed form; unbounded variables), <= 400 tokens, no failed code.
  - S-FEEDBACK (strongest comparator, OptiMind-style solver feedback, arXiv 2509.22979 sec. A.9): original prompt + same two
    lines + the failed program + its solver status and log text (stdout / stderr, truncated to the same 400-token budget).
  - S-FRESH (rival, frame-only control from the d102 P1 confound): original prompt + the same two lines, nothing else.
- Models: Qwen3-4B, Qwen3-8B. Tasks: all five (BWOR, LogiOR, optc, MAMO, OptiBench): probe p1 found 78 / 78 eligible
  problems on the hard three (below the 80 lock floor) and 146 / 169 on all five (gold not NBS). The decided contrast is per
  model over the eligible units of all five tasks (a conditional repair rate on one failure population, not an average of
  task accuracies; D-039: every task's repair rates are reported beside it and no task-level claim is made from it).
- Inputs: nlp/code; E-0239/raw CHEAP rows, E-0258/raw fact rows (the failed programs); DATA_DIR problems.
- Units: eligible (problem, seed) = replay reproduces NBS + usable diagnostic (infeasible -> verified IIS; unbounded ->
  ray variables) + gold not NBS; cluster = problem. Units per arm (probe p1): q4b 233 units / 146 problems, q8b 240 / 169
  (results/probes/p1_units.jsonl is the frozen unit list). The re-solve starts from the replayed program (the last NBS of
  the CHEAP / FACT chain).
- Pairing: paired (same failed program in all three arms).
- Runs on: gs07 RTX 3090 (ran_on from nvidia-smi).
- Scorer: analysis/analyze_main.py grader; repair indicator per (unit, arm).
- Breakdown: model x task; status kind (infeasible / unbounded / other); IIS size; tokens; outcome (repaired, new NBS,
  other wrong, crash).
- Recorded: per call program, stdout, full stderr, captured status, diagnostic text, tokens.
- Sanity test: (1) replay of 20 stored NBS programs reproduces the NBS output for >= 18; (2) IIS on 5 hand-made infeasible
  LPs correct; (3) smoke 5 eligible units x 3 arms through the scorer.
- Sample size (probe p1): stored FRESH round-1 repair on these problems is low (q4b .00-.11, q8b .05-.32 by task; all five
  q4b .048, q8b .141). Independent-arms bound sqrt(2p(1-p)/n) at n = 146 / 169 problems with p = 0.15 (planning, above the
  stored rates) -> SE ~4.2 / 3.9 pt; with p = 0.3 -> 5.4 / 5.0 pt. Paired correlation (same starting program) can only
  lower it. One-sided 95% detectable ~7-9 pt.
- Test: paired bootstrap over problems (10k, seed 0), per model, Holm over the 2 models; S-FACT vs S-FEEDBACK primary,
  S-FACT vs S-FRESH secondary.
- Threshold basis: worthwhile conditional gain = +15 pt (eligible units are ~5-10% of all units, so +15 pt conditional is
  ~+1 pt overall, the smallest gain worth adding a component for); kill = ucb < +5 pt. Gap 10 pt > detectable ~7-9 pt.
- Decision table:
  | S-FACT - S-FEEDBACK (conditional) | reading | action |
  |---|---|---|
  | Holm lcb > 0 and estimate >= +15 pt in >= 1 model | verified diagnostics beat raw solver feedback | WIN: add trigger + diagnostics to FACT; then re-run hard-task cells end to end |
  | ucb < +5 pt in both models | raw feedback is as good | KILL: P4 closed; report "solver feedback, not facts" if S-FEEDBACK > S-FRESH |
  | otherwise | unresolved at this n | HOLD: report, no method change |
  Under the rival the reachable outcome is KILL (different action from WIN).
- Budget: eligible units x 3 arms x 1 call x ~1.5k tokens (expected < 2k units -> < 10M tokens); <= 3 GPU-h; executor $12;
  readable <= 4 h.
- Where: ssh gs02-gs07, GPUs 0-3 (E-0263 gets 4-7); released at the last end line.
- Actions: win -> trigger + diagnostics join the method, hard cells re-run end to end; kill -> hard tasks stated as a limit.
- Revision 2 (probe p1, before review 2): units = all five tasks' eligible failures per model (hard three alone = 78 / 78
  problems); sample size from probe p1.
- Review 1 issue 1: accepted — suite-wide cell decision replaced by one conditional paired contrast on eligible failures
  vs OptiMind-style solver feedback (new S-FEEDBACK arm), probe p1 (replay eligibility, paired variance, timing) before
  review 2; S-FRESH kept as frame-only control (d102 P1 confound).
- Revision history: Revision 0 = prereg.r1.md (review 1, blocked).

```predictions
- {role: win, metric: repair_rate, group: sfact, vs: sfeedback, direction: above, threshold: 0.15}
- {role: kill, metric: repair_rate, group: sfact, vs: sfeedback, direction: below, threshold: 0.05}
```

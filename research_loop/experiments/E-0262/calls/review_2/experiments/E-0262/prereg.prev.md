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
- Estimand: per model x task, accuracy of S-FACT-3 minus FACT-3 (stored E-0258), and S-FACT-3 minus S-FRESH-3, paired over
  problems (seeds 1..3 averaged per problem).
- Hypothesis: on hard tasks part of the silent failures are formulation errors the solver reports (infeasible / unbounded);
  giving the status and the conflicting constraints lets the model fix the formulation, which API facts cannot.
- Rival mechanism: NBS units are hard problems; any extra sample on them helps equally, so S-FACT-3 = S-FRESH-3 (gain
  over FACT-3 comes only from the trigger); or the model cannot use the diagnostics: S-FACT-3 = FACT-3.
- Code change: new (status capture in the sandbox run; IIS / unbounded-variable extraction; trigger rule) in nlp/code
  (method/, evaluation/), frozen (sha recorded) before any eval lane.
- Visible failure (new, label-free, fixed): E-0258 rule OR the printed answer is "No Best Solution" / no objective because
  the solver status is not optimal (captured from the run, not from the gold).
- Status facts (frozen, <= 400 tokens per round, only what the solver returns): status name; infeasible -> the names /
  printed forms of the constraints of one irreducible infeasible subset (solver IIS when available, else a deletion filter
  by re-solving the captured model); unbounded -> the variables with an unbounded ray or no bound in the improving
  direction; time / iteration limit -> the limit hit. API facts of E-0258 unchanged for API failures.
- Inputs: nlp/code (E-0258 code consolidated, verified identical); E-0239/raw CHEAP rows (Qwen, the start of every loop),
  E-0258/raw fact + fresh rows (stored FACT-k / FRESH-k), problems in nlp_data (DATA_DIR).
- Units: (problem, seed); scored per problem (mean over seeds 1..3). Units per arm: 82 / 92 / 128 problems x 3 seeds.
- Pairing: paired (same problems, seeds and CHEAP start in every arm).
- Arms (tokens = in + out of every call charged, CHEAP included):
  - Stored: CHEAP, THINK, SD-1..3, FACT-1..3, FRESH-1..3 (E-0239 / E-0258).
  - New: S-FACT-k (k = 1..3): CHEAP; on a visible failure under the new rule, re-solve with the original prompt + the facts
    of every failure so far (API facts and status facts), at most 3 re-solves, E-0258 seed formula.
  - New: S-FRESH-k: the same loop and trigger, original prompt only.
- Models: Qwen3-4B, Qwen3-8B (each alone; E-0239 serving and sampling). gpt-oss-20b not run (Ampere support unverified;
  its NBS-wrong share is similar but FACT-FRESH there is ~0 for API reasons too, E-0258).
- Runs on: gs07 RTX 3090 (ran_on from nvidia-smi at run time).
- Scorer: code/analysis/analyze_main.py grader and token rule, extended to the S- arms (same paired bootstrap).
- Breakdown: model x task; per round; failure kind that fired (API / NBS-infeasible / NBS-unbounded / other); round outcome
  (fixed, new failure, silent wrong); fact length.
- Recorded: per call the program, stdout, stderr (full, not 300 chars), captured solver status, the facts text, tokens.
- Sanity test: (0) S-arms on units without any NBS reproduce FACT / FRESH trigger decisions (rule check on stored rows);
  (1) status capture on 20 stored programs known to print NBS returns a non-optimal status for >= 18; (2) IIS facts on 5
  hand-made infeasible LPs return a correct IIS; (3) smoke 2 tasks x 5 problems through the scorer.
- Sample size: paired difference, discordant share ~0.08-0.15 (d102 NBS-wrong shares) -> SD of the per-problem mean
  difference ~1.7-2.4 pt at 82-128 problems; detectable at 95% two-sided ~3.5-4.7 pt per cell. Win needs lcb > 0, kill uses
  ucb < +2 pt; the gap is covered only cell-wise near 4 pt, so the decision is on the 6 cells jointly (below).
- Test: paired bootstrap over problems (10k resamples, seed 0), Holm over the 6 cells for each contrast.
- Threshold basis: +2 pt = the E-0258 minimal worthwhile gain on hard tasks; 3-15% of units are NBS-wrong, so a 30% fix
  rate gives +1-4.5 pt.
- Decision table (filled before review):
  | S-FACT-3 - FACT-3 | S-FACT-3 - S-FRESH-3 | reading | action |
  |---|---|---|---|
  | Holm lcb > 0 in >= 2 cells | Holm lcb > 0 in >= 1 of those | status facts help | WIN: add trigger + status facts to the method; rerun main table cells on hard tasks |
  | lcb > 0 in >= 2 cells | all ucb < +2 | trigger helps, facts do not | TRIGGER-ONLY: adopt the trigger, report facts as no effect |
  | all 6 ucb < +2 | any | no gain | KILL: hard tasks stay a stated limit; P4 closed |
  | otherwise | | unclear | HOLD: report per cell, no method change |
  Boundary: a cell with lcb > 0 but gain < +2 pt counts as a win cell only if tokens per unit rise by < 20%.
  Under the rival (more samples), the reachable outcome is TRIGGER-ONLY: different action from WIN.
- Budget: ~ (246 + 276 + 384) units x 2 models x 2 arms x <= 3 rounds, flagged share ~0.5 -> ~5k re-solves x ~1.5k tokens;
  <= 6 GPU-h; executor $12; readable in <= 4 h (Cycle).
- Where: ssh gs02-gs07, GPUs 0-3 (E-0263 gets 4-7); released when the last lane writes its end line.
- Actions: win -> status trigger + facts become part of FACT, hard-task cells re-reported; kill -> hard tasks stated as a
  limit (formulation errors not fixed by facts).

```predictions
- {role: win, metric: cells_won, group: sfact, vs: fact, direction: above, threshold: 1.5}
- {role: kill, metric: cells_ucb_over_2pt, group: sfact, vs: fact, direction: below, threshold: 0.5}
```

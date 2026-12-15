# E-0243 · FB-1 with a thinking fallback (use THINK only when needed), offline replay, per task x model

**In plain words**: our method was cut to one cheap repair (D-052). The earlier form escalated to the thinking mode only when
the cheap path still failed or two cheap answers disagreed. That escalation costs no extra repair, and its THINK runs exist
on disk, so we can replay it from stored rows without GPU. Win -> the method is "FB-1, THINK when needed"; kill -> FB-1 alone.

- Id: E-0243
- Type: discriminative (offline replay; CPU only)
- Code change: small (replay over stored per-row outputs)
- Depends on: E-0239 (done: its finalized per-row outputs); E-0242 cells added when E-0242 is done (same rule, reported with it).
- Inputs: E-0239 per-row outputs (Qwen3-1.7B / 4B / 8B; CHEAP s1-3, THINK s1-3, FB-1 / SD-1 / SD+C-1 / SYM-C-1 / RESAMPLE-1
  repairs, DIFF, SC-3), E-0239 scorer (strict reader, hull, bootstrap, studentized max-t).
- Policies (ours; no new generation; every stored call's input + output tokens charged; THINK tokens charged only when used):
  - FB-1>T: CHEAP s; on a visible failure one FEEDBACK repair; if the repaired program still has a visible failure -> THINK s.
  - FB-1-AGREE: CHEAP s and CHEAP s' (s' = next seed, cyclic); ONE repair in total (D-052): the first branch in seed order
    (s, then s') with a visible failure gets one FEEDBACK repair, any other failing branch none; both give values and agree
    -> accept; else THINK s (E-0232's OURS rule, one-repair version).
- Controls (same rules, feedback swapped; in the hull): SD-1>T, SD+C-1>T, SYM-C-1>T, RESAMPLE-1>T, SD-1-AGREE,
  SD+C-1-AGREE, SYM-C-1-AGREE, RESAMPLE-1-AGREE (same one-repair-total rule); CHEAP>T (review_1 issue 1: CHEAP s, accept a
  visible answer, THINK s on a visible failure, actual routed tokens); plus CHEAP, THINK, DIFF, SC-3, and every one-repair arm of
  E-0239.
- Decision (per cell = task x model; 2 policies x 15 cells = 30 tests, studentized max-t; paired bootstrap within task, 2,000
  draws, seed 0, hull rebuilt per draw): a test WINS iff policy minus the control hull at its tokens >= +0.01 with lcb > 0;
  FUTILE iff ucb < +0.01. WIN iff >= 1 winning cell; KILL iff every cell is futile for both policies; else HOLD.
  Fact credit: each winning policy vs its SYM-C counterpart, paired lcb > 0. Reported beside: FB-1 alone (E-0239 verdict).
- Rival mechanism: the escalation's gain is THINK's own accuracy bought at THINK's cost; DIFF and SD-1>T reach the same
  (tokens, accuracy) points, so the policies sit on, not above, the control hull.
- Threshold basis: as E-0239 (+1 pt; simultaneous bounds).
- Units: problem x model (3,480); seeds averaged into the unit.
- Budget: CPU only, executor $5 (Sonnet).
- Actions: win -> the method shown is FB-1 with the winning fallback on the winning cells; kill -> FB-1 alone stays the method.

```predictions
- {role: win, metric: cells_won, group: fb_fallback, direction: above, threshold: 0.5, p: 0.4}
- {role: kill, metric: cells_not_futile, group: fb_fallback, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted, fixes as proposed): CHEAP>T (straight to THINK on failure) in the hull; AGREE
policies use one repair in total (first failing branch in seed order); SD-10 and OPTIMIND-5 carried into every hull.
- Revision 2 (2026-12-07, before data; user decision D-054 "여러번 고치지 말라고 일단"): SD-10 and OPTIMIND-5 removed from the
  hull (overrides review_1 issue 3 by user decision); any WIN is stated against one-repair and single-pass comparators only.

# E-0263 · One fact re-solve after a failed THINK solve (D-102 P2)

**In plain words**: THINK fixes many API errors by itself (E-0260) but still fails visibly on part of the problems (crash,
missing package, truncated output). After such a failure we run one cheap non-thinking re-solve with the checked facts of
the failing calls and the list of installed solver libraries, instead of the 2x-cost facts-inside-thinking of E-0259.
Does THINK + one fact re-solve beat THINK and THINK + one self-debug / one fresh re-solve at about the same added tokens?

- Id: E-0263 · Type: discriminative
- Gap: whether FACT adds anything on top of THINK; E-0259 injected facts into the thinking stream at > 2x tokens (1 WIN of 4).
- Parent: E-0258 (FACT on CHEAP) and E-0259 (facts in THINK, costly). This variant could change E-0259's conclusion "facts
  do not combine cheaply with THINK".
- Premises (d102 analysis on stored rows, 2026-12-13, not audited): THINK visible-failure share q4b mamo .51, q8b mamo .10,
  goss bwor .12 / logior .26 / optc .08, Qwen hard .44-.85; THINK failures on Qwen are mostly ImportError / ModuleNotFound
  (packages missing in the sandbox) and truncation; FACT round-1 fix rates on CHEAP failures .02-.62. Optimistic ceilings
  THINK -> THINK+F: q4b mamo .405 -> .568, goss logior .471 -> .559, Qwen hard <= +3 pt.
- Strongest comparator: Self-Debugging (Chen et al. 2024) applied to the THINK output (THINK + SD-1, run here), and a fresh
  non-thinking re-solve (THINK + FRESH-1, the more-samples rival). EvoR parked (D-102).
- Published reference numbers: none comparable.
- Gate lines: none (user-picked, D-102).
- Suite: CHARTER 3b idea-1 suite, all 5 tasks (MAMO 656, OptiBench 202, BWOR 82, LogiOR 92, optc 128).
- Estimand (Revision 1, after review 1): CONDITIONAL repair rate on THINK visible failures in ONE regime: Qwen3-4B on
  MAMO + OptiBench (where THINK fails visibly most: ~1,000 + ~330 problem-seed rows; AttributeError / ImportError
  dominate, d102). Contrast: repair(THINK+F) - max-arm repair(THINK+S, THINK+R) at a common max_tokens, paired, clustered
  by problem. Other models / tasks are secondary (reported, not decided).
- Hypothesis: a failed THINK program is mostly a wrong API or a missing package; checked facts + the installed-library line
  repair it more often than self-debug or a retry with the same frame.
- Rival mechanism: any retry with the frame lines repairs as much (THINK+F = THINK+R), or the failed code is what helps
  (THINK+S >= THINK+F).
- Code change: small (trigger source = THINK row; installed-library fact line; three re-solve prompts reusing
  method/fact_loop and baselines/self_debug) in nlp/code, frozen before eval lanes.
- Arms (one non-thinking re-solve each, max_tokens 8,192, E-0258 round-1 seed formula, same THINK failures):
  - THINK+F (ours): original prompt + solver-package line + output-contract line + installed-library line + facts of the
    failing calls (E-0258 extractor), no failed code.
  - THINK+S (strongest comparator, Self-Debugging, Chen et al. 2024): original prompt + same three lines + THINK's final
    program + its error.
  - THINK+R (rival, frame-only control, d102 P1 confound): original prompt + the same three lines.
- Models: decided regime Qwen3-4B; secondary Qwen3-8B (MAMO, OptiBench) and gpt-oss-20b (all tasks, if probe p1 serves
  it on RTX 3090).
- Inputs: THINK rows (Qwen E-0239/raw freet s1..3; gpt-oss E-0258/raw_tmed s1..3); nlp/code; DATA_DIR.
- Units: THINK visible-failure (problem, seed) in the regime; cluster = problem. Truncated THINK starts included (their
  program is absent: THINK+S then gets the error "no final program (output cut at the cap)").
- Pairing: paired. Runs on: gs07 RTX 3090.
- Scorer: analyze_main grader; repair indicator per (unit, arm); tokens = THINK row + re-solve.
- Breakdown: task; THINK failure kind (AttributeError, other API, ImportError, truncation, timeout); outcome.
- Recorded: per re-solve program, stdout, stderr, facts text, tokens.
- Sanity test: (0) stored THINK rows reproduce the E-0258 THINK cells; (1) installed-library line equals the sandbox import
  check; (2) timed smoke 10 failures x 3 arms (probe p2) incl. truncated starts.
- Sample size (probe p2, results/probes/p2.md): 1,330 eligible rows on 728 distinct problems (MAMO 571, OptiBench 157).
  Timed smoke (30 units): repair rates F .07, S .13, R .13; pairwise discordance .07-.20. With discordance <= .20 over 728
  problems (1.8 rows each) the SE of the paired conditional difference is <= sqrt(.20/1330) ~ 1.2 pt (unclustered) and
  ~1.6 pt clustered by problem (planning); one-sided 95% detectable ~2.7 pt.
- Test: paired bootstrap over problems (10k, seed 0); one decided contrast (max over the two comparators taken per draw).
- Threshold basis: worthwhile conditional gain +6 pt (THINK fails visibly on 52% of regime rows, so +6 pt conditional ~
  +3 pt overall at ~5% added tokens, measured ~1k per re-solve vs THINK's 9.4k); kill = ucb < +2 pt. Gap 4 pt > detectable
  ~2.7 pt.
- Decision table:
  | THINK+F - max(THINK+S, THINK+R) | THINK+R - THINK (= repair rate of R) | reading | action |
  |---|---|---|---|
  | lcb > 0 and estimate >= +6 pt | any | facts add to THINK cheaply | WIN: THINK+F is the method's THINK line (replaces E-0259) |
  | ucb < +2 pt | lcb > 0 | a cheap retry helps, facts do not | RE-SOLVE: report the retry as a baseline; no fact claim on THINK |
  | ucb < +2 pt | ~0 | nothing to add | KILL: facts not combined with THINK |
  | otherwise | | unresolved | HOLD |
  Under the rival the reachable outcome is RE-SOLVE (different action from WIN).
- Budget: regime 1,330 rows x 3 arms (~1k tokens / call) + secondary 629 rows x 3 arms (q8b 335, goss 294); projected
  15-30 min on 4 GPUs (p2); cap 2 GPU-h; executor $10; readable <= 4 h.
- Where: ssh gs02-gs07, GPUs 4-7; released at the last end line.
- Actions: win -> THINK+F in the method and the paper's THINK comparison; kill -> state that facts do not add to THINK.
- Revision 2 (probe p2, before review 2): sample size and thresholds from measured rates (win +6 pt, kill ucb < +2 pt);
  code frozen = method/think_resolve.py sha256 b3f54ed4...7f2b; F's empty fact block when no symbol is named is the method
  as registered (F = R on those units; counted and reported).
- Review 1 issue 1: accepted — narrowed to one regime (Qwen3-4B MAMO + OptiBench) and one conditional paired contrast at a
  common cap; probe p2 (stored-row eligibility audit + timed paired 3-arm smoke on the 3090) before review 2; THINK+R and
  THINK+S get the same frame lines (d102 P1 confound).
- Revision history: Revision 0 = prereg.r1.md (review 1, blocked).

```predictions
- {role: win, metric: repair_rate, group: thinkf, vs: max_thinks_thinkr, direction: above, threshold: 0.06}
- {role: kill, metric: repair_rate, group: thinkf, vs: max_thinks_thinkr, direction: below, threshold: 0.02}
```

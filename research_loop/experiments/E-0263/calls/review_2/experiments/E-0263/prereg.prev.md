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
- Estimand: per model x task, accuracy of THINK+F minus max-arm of {THINK+S, THINK+R}, paired over problems; and THINK+F
  minus THINK with its added tokens.
- Hypothesis: a THINK failure is mostly an API / environment error (E-0260), which checked facts and the installed-library
  list fix in one cheap round; self-debug keeps the wrong call, fresh resampling repeats it.
- Rival mechanism: THINK failures are the hard tail; any extra sample helps equally (THINK+F = THINK+R), or the failed code
  carries the needed context (THINK+S >= THINK+F).
- Code change: small (new trigger source = THINK row; installed-library fact line; non-thinking re-solve reuses
  method/fact_loop and baselines/self_debug) in nlp/code, frozen before eval lanes.
- Visible failure: E-0258 rule on the THINK row (runtime error, timeout, no parseable answer incl. truncated output).
- Inputs: THINK rows (Qwen E-0239/raw freet seeds 1..3; gpt-oss E-0258/raw_tmed medium seeds 1..3), nlp/code, DATA_DIR.
- Units: (problem, seed), scored per problem (mean over seeds). Pairing: paired.
- Arms (tokens = THINK row + the re-solve call, in + out):
  - THINK (stored).
  - THINK+F (ours): on a THINK visible failure, one non-thinking re-solve = original prompt + facts of the failing calls
    (E-0258 extractor) + one line listing the solver libraries installed in the sandbox; seed formula of E-0258 round 1.
  - THINK+S: one non-thinking self-debug = original prompt + THINK's final program + its error (E-0239 repplain prompt).
  - THINK+R: one non-thinking fresh re-solve, original prompt only.
  Non-thinking = Qwen enable_thinking false; gpt-oss reasoning effort low.
- Models: Qwen3-4B, Qwen3-8B, gpt-oss-20b. gpt-oss runs only if the setup probe p1 serves it on RTX 3090; the probe result
  is in the packet before lock, so the model list is fixed at lock.
- Runs on: gs07 RTX 3090.
- Scorer: analysis/analyze_main.py grader and token rule; new scorer function for the THINK+ arms.
- Breakdown: model x task; THINK failure kind (ImportError, other API error, truncation, timeout); re-solve outcome.
- Recorded: per re-solve the program, stdout, stderr, facts text, tokens.
- Sanity test: (0) stored THINK rows reproduce the E-0258 THINK cells; (1) installed-library line equals the sandbox's
  import check; (2) smoke 2 tasks x 5 failures per arm through the scorer.
- Sample size: q4b mamo: discordant ~.15, 656 problems -> SD ~1.5 pt; goss logior: ~.09, 92 problems -> SD ~3.1 pt;
  detectable 3-6 pt. Qwen hard cells are expected below detection (ceiling <= 3 pt) and are reported, not decided.
- Test: paired bootstrap over problems (10k, seed 0), Holm over the decided cells (Qwen mamo, optibench; goss all 5).
- Threshold basis: +2 pt minimal worthwhile; added tokens are one non-thinking round (~1-2k) on failed units only.
- Decision table (filled before review):
  | THINK+F - max(THINK+S, THINK+R) | THINK+F - THINK | reading | action |
  |---|---|---|---|
  | Holm lcb > 0 in >= 2 decided cells | > 0 | facts add to THINK cheaply | WIN: THINK+F becomes the method's THINK line; replaces E-0259 design |
  | all decided ucb < +2 | lcb > 0 | any re-solve helps, facts do not | RE-SOLVE: report "a cheap retry after THINK" as a baseline, FACT not claimed on THINK |
  | all decided ucb < +2 | ucb < +2 | nothing to add | KILL: THINK + FACT not combined; E-0259 stays the record |
  | otherwise | | unclear | HOLD |
  Under the rival (more samples) the reachable outcome is RE-SOLVE: different action from WIN.
- Budget: THINK visible failures ~ 3 seeds x (q4b ~1,600, q8b ~800, goss ~300) units x 3 arms x 1 call x ~1.5k tokens;
  <= 4 GPU-h; executor $10; readable in <= 4 h.
- Where: ssh gs02-gs07, GPUs 4-7; released at the last end line.
- Actions: win -> THINK+F in the method and the paper's THINK comparison; kill -> state that facts do not add to THINK.

```predictions
- {role: win, metric: cells_won, group: thinkf, vs: max_thinks_thinkr, direction: above, threshold: 1.5}
- {role: kill, metric: cells_ucb_over_2pt, group: thinkf, vs: max_thinks_thinkr, direction: below, threshold: 0.5}
```

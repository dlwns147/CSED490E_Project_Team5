# E-0257 · An automatic tool card built from the model's own API errors: fewer tokens than thinking at THINK's accuracy? (Qwen3-8B; D-089)

**In plain words**: small LLMs fail OR program synthesis mostly by inventing solver API members (E-0246 analysis: 30-72% runtime
errors on Qwen3-8B, most AttributeError / TypeError on OR-Tools). Thinking mode removes many of them but costs ~10x tokens.
We give the model, before it solves, a short card of verified API facts built automatically from the installed tool and the
model's own errors on a separate calibration set (no training, no hand writing). Question: does the card let the cheap
(no-thinking) mode reach THINK's accuracy at a fraction of the tokens, and does it make THINK cheaper or better?

- Id: E-0257 · Type: discriminative
- Model: Qwen3-8B only (E-0239 serving, sampling, sandbox, strict answer reader). Tasks: OptiBench third 202, MAMO audited
  656, BWOR 82, LogiOR 92, optc 128; seeds 1..3 (E-0239 seed formula); all problems.
- Prompt: E-0239 CHEAP prompt (P_FREE, free choice of solver library) and THINK prompt (same, thinking on), plus a card
  appended after the problem text in the arms that have one.
- AUTO card (ours; frozen before any evaluation generation; build script and card text saved):
  1. Calibration set: 200 problems from OptMATH-Train (nlp_data/optmath_train/OptMATH-Train.jsonl; fixed sample, seed 0;
     disjoint from the five eval sets by id and by normalized text), Qwen3-8B CHEAP once each (no gold used).
  2. Collect every failing library reference in the runtime errors (AttributeError / TypeError / ImportError /
     ModuleNotFoundError / NameError on a library symbol); map each to verified facts with the E-0247 v2 fact extractor
     (existing member names, validated signatures, top similar real names, import path); keep the most frequent until the
     card reaches 450 tokens; render as "Verified API facts for the installed solver libraries: ..." lines. No hand edits.
  3. Report the card, its token length, and the share of calibration failures it covers.
- Arms (generated unless stored; all tokens charged, in+out per problem):
  - CHEAP, THINK: stored E-0239 rows (seeds 1-3; same prompt / sampling). FB-1 (self-debugging: failed program + error,
    one repair), RESAMPLE-1, DOC-1 (BM25 docstrings in the repair): stored E-0239 rows (CHEAP then one extra call).
  - CHEAP+HAND: CHEAP prompt + the hand-written OR-Tools card RN.SNIP (489 chars; reference, not a rival to beat).
  - CHEAP+AUTO (ours), THINK+AUTO (ours).
  - AUTO+FIX (ours): CHEAP+AUTO, then on a visible failure (runtime error, no parseable answer) ONE fresh re-solve with the
    same card + the E-0247 v2 facts of that failure, no failed code (E-0246 FRESH+FB frame).
- Primary decisions (per task; 5 tasks):
  (D1, cost) CHEAP+AUTO and AUTO+FIX vs THINK: "matches THINK at lower cost" iff accuracy >= THINK - 1 pt (one-sided paired
  95% bound over problems, seeds averaged within problem) AND mean in+out tokens <= 0.5 x THINK's.
  (D2, frontier) gain of each of CHEAP+AUTO, AUTO+FIX, THINK+AUTO vs the upper hull of {CHEAP, THINK, FB-1, RESAMPLE-1, DOC-1}
  (+ null, mixtures, free disposal) at its in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt
  per draw); studentized max-t over 15 tests, with the E-0253 Review-2 finite-sample rule for sparse / zero-spread cells;
  WIN gain >= +0.01 and lcb > 0; FUTILE upper bound < +0.01.
  Rows: tasks_won = tasks with >= 1 D2 WIN or a D1 match. WIN iff >= 2 of 5; KILL iff all 15 D2 tests FUTILE and no D1 match.
- Secondary: CHEAP+AUTO vs CHEAP+HAND (how close the automatic card gets to a hand card); runtime-error share per arm; which
  library the model picks per arm; THINK+AUTO thinking tokens vs THINK.
- Hypothesis: most Qwen3-8B failures are a few recurring invented API members; a card of their verified facts removes them
  up front, so cheap mode gets most of THINK's gain at ~1/5 of its tokens.
- Rival: the card only helps OR-Tools calls on MAMO-like problems; on BWOR / LogiOR / optc the remaining errors are
  formulation, and THINK stays better.
- Sanity: (0) stored CHEAP / THINK rows reproduce E-0239 per-task accuracy and tokens; (1) card frozen (sha256 recorded)
  before eval lanes; calibration ids disjoint from eval; (2) smoke 2 tasks x 5 problems x new arms through the production scorer.
- Budget: generation CHEAP+HAND, CHEAP+AUTO, AUTO+FIX (~1-2k tokens per problem) and THINK+AUTO (~8-13k) on 1,160 x 3;
  ~8-12 GPU-h; gpu-server + gs11 (+ gpu-server-2). Executor $15. Speed first (D-087): small lanes, queue immediately after smoke.
- Actions: win -> the automatic card is the method's first step on general models; next model family; kill -> drop the card.

```predictions
- {role: win, metric: tasks_won, group: auto, direction: above, threshold: 1.5, p: 0.45}
- {role: kill, metric: tests_not_futile, group: auto, direction: below, threshold: 0.5, p: 0.15}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; overrides the lines above where they differ):
- FIX rival (issue 1): add FRESH+FB-NOCARD = CHEAP, then on the same visible-failure rule the same fresh re-solve with v2
  facts, no card in either call; actual tokens charged; in the D2 hull. An AUTO+FIX win is credited to the card only if it
  also beats FRESH+FB-NOCARD.
- D1 on no-card policies (issue 2): D1 is applied to CHEAP and FRESH+FB-NOCARD too, per task; both results reported. A task
  counts toward card adoption by D1 only if the carded policy passes D1 AND improves the matched-cost frontier (D2 gain > 0
  with lcb > 0) over the no-card policies.
- Task split (issue 3): WIN additionally needs >= 1 qualifying task among BWOR, LogiOR, optc. Wins confined to MAMO /
  OptiBench -> report a task-specific use (HOLD for the broad claim); the broad claim is closed when the other three tasks are FUTILE.
- Revision 1: 2026-12-08, before any data. Locked after review 1 (fixes as the reviewer proposed).

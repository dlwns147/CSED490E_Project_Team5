# PoC findings log

Setup: GPUs are blocked (container lost access to the device files: EPERM, which needs a container restart), so everything runs
on CPU with llama.cpp. Main model is Qwen3-8B Q4_K_M with thinking OFF, temperature 0.7, 16 slots. CIs come from a
cluster bootstrap over problems.

## PoC #2: breaking subtly-wrong solutions (2026-10-04, Qwen3-8B, 40 items × k=2)

Benchmark: 128 CodeContests items (data/hack_bench.jsonl). Each has 3 agreeing Python reference solutions and 1 wrong
Python solution that passes the public tests but gets WA on a hidden test. A hack = an input on which all 3 references
run cleanly and agree, and the wrong solution's output differs.

| strategy | hack@1 | 95% CI | any@2 | invalid |
|---|---|---|---|---|
| blind (no code shown) | 0.138 | [0.05, 0.24] | 0.175 | 0.04 |
| direct (code shown) | 0.087 | [0.01, 0.19] | 0.100 | 0.00 |
| bugfirst (explain bug, then input) | 0.113 | [0.04, 0.20] | 0.175 | 0.01 |
| stress (LLM generator, ≤100 random inputs, reference = oracle) | 0.412 | [0.29, 0.54] | 0.550 | 0.11 |

- **Seeing the buggy code does not help a single-shot input** (direct − blind = −0.05 [−0.19, +0.09]). An 8B
  non-thinking model doesn't use the code. Explaining the bug first doesn't help either (+0.03, CI spans 0); bug
  explanations read plausibly but are often wrong.
- **Generators win clearly** (stress − direct = +0.33 [+0.17, +0.46]). But 52% of stress hits come on the FIRST
  random input, and the hit generators look generic, not targeted. Open question: is this targeting or plain random
  testing? A `stress_blind` control (same generator task, no code) is queued.
- Format compliance is its own failure mode. Before the prompt spelled out "include the t line", 8/8 generators left out
  the test-count line and every input was invalid.
- Harness bug found and fixed: in `bugfirst`, the model writes an ```input block and then an expected-output block.
  Parsing took the last block, which made 9/80 inputs falsely "invalid". Now the labelled input block is preferred, and
  saved responses were re-scored with `rescore_hack.py`: 8 verdicts changed.
- **stress_blind control (done 04:30):** the same generator task without the buggy code gives hack@1 0.287
  [0.19, 0.39]. **stress − stress_blind = +0.125 [−0.03, +0.26]**, so most of the generator gain is plain random
  testing. Reading the code adds maybe +0.1, and the CI still spans 0. Breakdown: with the code, generators are valid
  more often (0.89 vs 0.79; the buggy code also shows how input is parsed) and hit more often when valid (0.46 vs 0.37).
  Tightening this contrast on all 128 items is queued.
- Caveat: stress gets 100 oracle comparisons, single-shot gets 1. A realistic version needs an LLM-written brute-force
  checker instead of the reference solution.

## PoC #1: rewritten statements (eval set done, 2026-10-05 01:35, 58 paired problems, k=2)

Two validity problems found in the harness, both handled in `analyze.py perturb` (strict mode):
1. **Problems with several correct answers.** Statements that say "print any of them" need a special checker, and the
   exact-match judge marks correct answers wrong. That's ~1/3 of easy problems (16/58 here; 56/282 across all
   CodeContests eval problems). Strict mode excludes them.
2. **Rewrites that break the I/O format.** The story rewrite sometimes renames the input alphabet (A/B/C → X/Y/Z,
   a/b → G/S), so the original tests no longer match the statement. Caught by checking that the example input still
   appears verbatim (9 problems). The rewrite prompt is now fixed (keep the same letters/symbols).

| strict, n=33 | pass@1 | 95% CI |
|---|---|---|
| orig | 0.242 | [0.14, 0.36] |
| story | 0.318 | [0.18, 0.47] |
| formal | 0.242 | [0.12, 0.38] |

story − orig = **+0.08 [+0.00, +0.15]**; formal − orig = 0.00 [−0.08, +0.09].
- No memorization drop. If anything, the story version is slightly *easier*. One hypothesis: the rewriter is the same
  model, so a rewrite in its own words is easier for it to read ("self-paraphrase effect"). Test it with a different
  rewriter model.
- n is small, and 8B non-thinking only solves ~25% of 800–1200-rated problems. The larger clean run (95 problems) is
  queued. A real study should use problems published after the cutoff vs. before (LiveCodeBench) and stronger models
  (needs the GPUs).

## PoC #5: simulating algorithms in text (done 04:30, Qwen3-8B, 12 instances per cell, temperature 0)

| task | n | direct | CoT | code | majority baseline | CoT truncated |
|---|---|---|---|---|---|---|
| BFS | 6 / 12 / 24 / 48 | .42 / .17 / .17 / .17 | **.92 / .75 / .42 / .08** | 1.00 all | .50 / .50 / .33 / .25 | 0 / 0 / .42 / .92 |
| knapsack | 6 / 12 / 24 / 48 | .25 / 0 / 0 / 0 | .08 / 0 / 0 / 0 | 1.00 all | .17 / .17 / .08 / .08 | .25 / 0 / .17 / .25 |
| LIS | 6 / 12 / 24 / 48 | .67 / .42 / .17 / 0 | **.83 / .75 / .42 / 0** | 1.00 all | .67 / .50 / .33 / .33 | 0 / 0 / 0 / .83 |

- Answer-only (after the prefill fix; every response parsed) is at or below the majority-guess baseline. The model can't
  shortcut these tasks.
- CoT helps for BFS and LIS at small n, then falls off steeply. Knapsack simulation never works.
- Code (tool use) is perfect. The interesting research questions are therefore *where and why* text simulation breaks:
  wrong state update vs. right trace with a wrong read-out (seen in raw traces), and length generalization with a
  bigger token budget. Truncation confounds n=48, see the note below.
- Harness bug, fixed: the first answer-only run was invalid (the model explained instead of answering, the output
  was truncated and the wrong number parsed). Fixed with an assistant prefill; the old rows are archived.
- Truncation confound: 92% of BFS n=48 and 83% of LIS n=48 CoT runs hit the 3072-token limit. Rerun with a larger
  budget on GPU and score completed traces separately.

## PoC #1b: older problems (CodeContests train shards, contest ids 5–1547), partial at 05:35 (43/95 problems)

Unique-answer problems only, with the fixed rewrite prompt. 6/190 rewrites still break the I/O format (excluded).
- orig 0.45, story 0.37, formal 0.41. **story − orig = −0.08 [−0.20, +0.03]**; solved→unsolved 9 vs. unsolved→solved 2.
- This is the opposite sign from the newer eval-split problems (contest ids 1548–1623: +0.08). Older problems are
  both easier for the model (0.45 vs 0.24) and more sensitive to rewording. That fits a memorization story and is
  exactly the before/after-cutoff design idea #1 proposes. **Confounds:** rating mix, problem age and the source split
  differ. Proper version: match on rating, use more recent problems (LiveCodeBench dates), and use a rewriter different
  from the solver. Partial result; wait for the full run.

## Novelty check (2026-10-05 ~06:00)
- PoC #2 overlaps heavily with **REFUTE** (arXiv 2502.19414). REFUTE has the model output a *generator program*,
  uses a **code-blind random generator** to filter out easy items, and has a **RandSearch** baseline (random
  generator + LLM brute force). So "does reading the code help?" and "oracle-free stress testing" are partly
  covered. **TestCase-Eval** (2506.12278) covers single-input fault exposure (Qwen3-8B 41.3%, Qwen3-32B 43.8%;
  includes RE/TLE faults, unlike our wrong-answer-only, passes-public-tests setting). The remaining angle is narrower:
  budget-matched per-item code-aware vs. code-blind comparisons across sizes and thinking modes.
- Background literature scans for all candidate topics are running (agents); the topic ranking gets updated when
  they report.
- Scan 1 (current PoCs) is back. URLs were opened by the agent; verify against the PDFs before citing:
  - **A, counterexamples: medium novelty.** Also relevant: CodeHacker 2602.20213 (thinking 64.8% vs non-thinking
    23.8%; removing the code analyst costs only ~1.5pt, but there's no fully code-blind ablation), UOJ-Bench
    2606.12864, RL testers CURE/UTGen/Code-A1. **Open:** a per-item, budget-matched code-aware vs. code-blind ×
    thinking/non-thinking design, plus a **placebo** (show a *different* wrong solution), plus a bug-localization step
    as a mediator. Needs ~150–300 items.
  - **B, rewrites/contamination: low–medium.** StoryCoder 2604.14631 and MIMIC 2609.16076 show rewrites *raise*
    scores (clarity/"recall shortcut"; MIMIC Qwen3-8B 23.8 → 34.4 → 42.2). That confounds story−orig.
    **Open:** a difference-in-differences design (story−orig, pre- vs. post-cutoff), which is exactly our +0.08 / −0.08
    contrast, with rewriter≠solver controls.
  - **C, executing algorithms in text: medium only for the trace-checking angle.** Length collapse and code > CoT are
    known (CLRS-Text, Faith&Fate, Illusion of Thinking, GrAlgoBench). **Open:** a step-level reference checker that
    splits failures into a wrong state update vs. a correct trace with the wrong final answer, across thinking modes,
    with truncation controlled.

## PoC #1b: older problems DONE (06:35): difference-in-differences signal
Qwen3-8B, 89 strict-valid unique-answer CF problems (contest ids 5–1547), k=2:
orig 0.506, story 0.427, formal 0.416. **story − orig = −0.079 [−0.15, −0.02]**, formal − orig = −0.090 [−0.18, −0.01]
(solved→unsolved 13 vs. 3 for story; 18 vs. 4 for formal). Both CIs exclude 0.
- **DiD (newer minus older): story +0.154 [+0.057, +0.257]**; formal +0.090 [−0.03, +0.21].
- It holds within rating strata. At rating 800: newer orig 0.32, story−orig +0.18 (n=17); older orig **0.68**,
  story−orig **−0.18** (n=22). At equal rating, older problems are far easier for the model *and* lose accuracy when
  reworded. That is the memorization signature, and it runs opposite to StoryCoder/MIMIC's "rewrites help", which
  only shows up on newer problems here.
- Caveats: the newer-set rewrites used the pre-fix prompt (both sets strict-filtered); era effects (older problems
  may just be simpler); rewriter = solver; small newer set. The full study needs a dated pre/post-cutoff split
  (LiveCodeBench), rewriter≠solver, and n≈300 per side.

## PoC #6: special checkers / grading distortion. Exact-match baseline (06:44)
43 multi-answer CodeContests eval problems (≥2 Python-3 correct and incorrect solutions each), up to 40 tests,
≤5 correct and ≤10 incorrect solutions per problem.
- **Exact-match grading falsely rejects 64/199 = 32% of solutions that Codeforces ACCEPTED.** That hits 24/43
  problems, and on 4 of them *every* correct solution is rejected. Exact match "catches" 92% of incorrect
  solutions, but those catches can't be told apart from the false rejections.
- So any benchmark that grades CodeContests-style multi-answer problems by exact match under-counts pass rates on
  those problems. This needs no LLM to show, and it frames the checker study. LLM-written checker accuracy
  (Qwen3-8B, k=2) is running now.
- Harness note: a monitor's `pgrep -f` pattern matched its own command line and deadlocked the queue for ~10 min.
  Fixed by stopping the monitor; avoid pgrep -f on literal script arguments in watchers.
- **Checker v1 (07:25): invalid, rerunning as v2.** LLM checkers "falsely rejected" 74% of accepted solutions
  (worse than exact match's 32%), with only 6/43 problems having a checker perfect on all labelled solutions. Breaking
  down the verdicts showed the cause was harness/prompt, not model skill: 27/82 checkers errored on every case. The
  main cause: CodeContests test files hold *many* test cases (first line t), while the checkers parsed `inp` as a single
  case (`int('7\n1\n2…')` → ValueError). A second cause: checkers that read stdin or print at import swallowed the
  harness's JSON payload. Fixes: the prompt now states that inp/out are whole multi-case files, the checker source is
  exec'd with stdin emptied, and the last stdout line is parsed. v1 artifacts are archived in results/archive/.
  Lesson worth keeping for the project: **checker quality depends heavily on a precise I/O contract**, and
  "error = reject" can make an LLM checker look worse than exact match.
- **Checker v2 (08:30): still partly a harness artifact, re-evaluating as v3.** FRR 0.63 / 0.65, catch rate
  0.87 / 0.94, 8/43 problems with a checker perfect on all labelled solutions. Breakdown: 29 checkers accept every
  correct solution, 11 reject every correct one, 20 mixed, 22 "all-error". Of the all-error ones, some are real model
  bugs: wrong parsing (ValueError/IndexError on multi-case files, e.g. treating "YES" as an int), Syntax/NameError.
  But some work when called directly and failed only because the 400-case batch hit the 120 s timeout (one slow
  checker made the whole problem None). Fix: batches of 20 with a 40 s timeout, and false rejects split into
  "explicit False" vs. "only via error/timeout". The checkers are not regenerated; v3 re-scores the same 86.
- **Checker v3 (09:30): valid result, and a negative one for 8B checkers.** The timeout fix didn't change the
  numbers, and the false rejects are mostly *explicit* `False` verdicts: 94/200 and 97/199, against 32 via
  error/timeout. Inspection confirms real model errors. Example, 1594_C "Make Them Equal": instead of validating the
  contestant's operations against the reference *count*, the checker re-derives its own (wrong) "optimal" answer,
  demands sorted(x) equal it, and misparses the m=0 case (no second line).
  - Per (problem, sample): the LLM checker makes **fewer** errors than exact match on 13, **more** on 54, ties on 15.
    **Qwen3-8B non-thinking checkers are worse than exact match.**
  - Only 8/43 problems get a checker that's perfect on all labelled solutions. Labelled accepted/rejected solutions
    are therefore essential for *selecting* checkers (as AutoCode does with frontier models).
  - Re-grading the solver's own solutions on those 8 problems (12 attempts): exact match 0 AC, perfect checker 2 AC.
    Exact match under-counts here too (tiny n).
  - Project angle: "checker generation for small open models": failure taxonomy (re-solving instead of validating,
    parsing multi-case files, missing optimality-vs-reference logic), selection by labelled solutions, thinking mode,
    and how grading errors move benchmark rankings.

## PoC #2c: placebo control, partial (10:35, 74/128 items paired, k=2, 100 generator calls each)
| generator strategy | hack@1 | valid input | hack given valid |
|---|---|---|---|
| no code (stress_blind) | 0.33 | 0.78 | 0.42 |
| **different** wrong solution shown (stress_placebo) | 0.45 | 0.90 | 0.50 |
| target wrong solution shown (stress) | 0.47 | 0.90 | 0.52 |
- stress − blind = **+0.14 [+0.03, +0.25]**, now significant with more items. **stress − placebo = +0.02
  [−0.09, +0.13]**; placebo − blind = +0.12 [+0.00, +0.25].
- **Showing code helps about as much when it's the WRONG program.** The benefit doesn't come from finding the target's
  bug. It comes mostly from seeing *some* solution: valid-input rate rises 0.78 → 0.90 (the code shows how the input is
  parsed), and hit rate given a valid input rises a little. So for Qwen3-8B non-thinking, "reading the bug" adds ≈0 on
  top of "reading a solution". This is the measurement prior work hadn't made (REFUTE/CodeHacker have no placebo).
  The obvious next question: does thinking mode or a bigger model open a target-vs-placebo gap? (needs the GPUs)

## PoC #7: compression × algorithmic tasks (queued 10:55, after the 128-item PoC #2 run)
Prompted by the user: combine with LLM efficiency. Six configs of Qwen3-8B on llama.cpp:
weights Q8_0 / Q4_K_M / Q3_K_M / Q2_K (KV f16), and Q4_K_M with KV cache q8_0 / q4_0. Per config:
wikitext-2 PPL (40×512 tokens); text simulation (BFS, LIS, n=6/12/24, CoT + code, temperature 0, so answers can be
compared item by item against Q8_0); counterexample stress test (40 items, k=2).
Question: is degradation on verifiable algorithmic tasks (especially long CoT, where KV quantization should hurt
most) visible in PPL, or "PPL-blind"? A literature scan for this combination is running.
- Literature scan (compression × algorithmic reasoning; abstracts only, verify before citing):
  - Covered: weight quantization on math/LiveCodeBench (W4A16 ≈ lossless; 3-bit risky: 2504.04823); quantization
    inflates CoT length (2606.25519, 2606.00206); KV eviction on math CoT (R-KV, Hold Onto That Thought); PPL/accuracy
    hide answer flips (2407.09141, LLM-KICK; 2609.07664 shows JSD drift down to Q2_K GGUF).
  - **Open:** (A) falsification/checker tasks under compression ("does falsification break before solving?");
    (B) KV *quantization* (not eviction) on exact state-copy traces (BFS queue, DP table), separating weight error
    from KV error with a difficulty knob; (C) small-many vs. quantized-big-few at matched CPU time, with an LLM
    checker or counterexample as the selector. Also untested: quantization × the rewrite-gap memorization probe.
  - The sweep now also records wikitext **KL divergence vs. Q8_0** (llama-perplexity --kl-divergence, 20 chunks) and
    the **solve rate** on 40 easy unique-answer problems per config, so falsification, solving, simulation and PPL/KL
    can be compared on the same compression axis.
- Throughput fix (11:35): run_hack verified stress results *serially* after each generation chunk (100 generator
  runs × up to 4 solution runs per job), so the LLM sat idle most of the time and chunks took up to 1,600 s. Now
  parallelized (16 threads). The run resumed from 352/606, and the queue was rebuilt (queue_next7: PoC #2 →
  compression sweep → 1.7B).

## PoC #2c FINAL (12:50; 128 items × k=2, 100 generator calls each)
| generator strategy | hack@1 | 95% CI | invalid | rating ≤1300 (n=67) | rating >1300 (n=61) |
|---|---|---|---|---|---|
| no code (stress_blind) | 0.391 | [0.32, 0.46] | 0.21 | 0.52 | 0.25 |
| different wrong solution (placebo) | 0.441 | [0.37, 0.52] | 0.13 | 0.53 | 0.34 |
| target wrong solution (stress) | 0.453 | [0.38, 0.53] | 0.12 | 0.54 | 0.36 |
- Paired: stress − blind **+0.06 [−0.02, +0.14]** (the partial "significant" +0.14 at n=74 shrank: report the full
  n). **stress − placebo +0.01 [−0.07, +0.09]**; placebo − blind +0.06 [−0.04, +0.15].
- Conclusion holds and is now cleaner: **no evidence that Qwen3-8B (non-thinking) uses the specific bug.** Whatever
  code helps comes from seeing *a* solution: fewer invalid inputs (0.21 → 0.12), concentrated on harder problems
  (>1300: 0.25 → 0.34–0.36; easy problems are saturated by random testing at ~0.53).
- Lesson: interim results at n≈74 overstated the effect. Keep pre-planned n and report final CIs.
- Sweep check (14:35): config 1 (Q8_0) CoT generation runs at ~0.7–0.8 tok/s per slot (≈12 tok/s aggregate) on
  long traces. Only the Q8 server is busy, so this is real cost, not contention. Expect ~2 h per Q8 config and
  ~1.2 h per Q4 or lower, so the sweep ends around 02:00–03:00. Confound check: the KV-quant configs pass `-fa on`
  and the others use the default `auto`. llama.cpp resolves auto by probing FA support on the device (src/llama-context.cpp:557),
  and the CPU backend supports it, so all configs run with flash attention and the attention kernel is not a confound.
- Sweep rescoped (15:37): on Q8_0 the CoT n=24 chunk took **6,858 s for 32 generations** (a ~3,000-token trace with
  16 parallel slots on CPU). At that rate the 6-config sweep would take more than a day. Simulation sizes are cut to
  **n = 6, 12** for all configs. Q8_0 already had all n=6/12 cells (128 rows; 8 n=24 rows are kept but excluded from
  the comparison). The run was killed and restarted: Q8_0 resumes with hack + solve, then configs 2–6. Long-trace
  (n ≥ 24) KV-quantization effects need the GPUs.
- Sweep, 2 of 6 configs (17:35):
  | config | PPL | KLD vs Q8 | same top-1 | CoT acc (n=6,12) | CoT answer = Q8 | CoT tokens | hack@1 | solve |
  |---|---|---|---|---|---|---|---|---|
  | Q8_0 | 10.74 | — | — | 0.77 | 1.00 | 1287 | 0.28 | 0.45 |
  | Q4_K_M | 11.02 | 0.055 | 90.6% | 0.85 | 0.71 | 929 | 0.33 | (running) |
  - **Noise floor matters:** the *same* Q4_K_M config at temperature 0, run twice (the earlier PoC #5 run vs. this
    one), agrees on only **42/48 = 0.875** CoT answers. llama.cpp with 16 parallel slots is not deterministic
    (batch composition changes the float summation order). So Q4-vs-Q8 agreement 0.71 is below the noise floor
    0.875, but only modestly. Any "answer flip" metric must be reported against a same-config replicate, and the full
    study should use single-slot or batch-invariant decoding for the flip analysis.
  - No accuracy drop from Q8 → Q4_K_M at this n (0.77 vs. 0.85, 48 items, within noise). Q4 traces are *shorter*
    here, not longer (contrary to the "quantization inflates CoT" papers; tiny n).
- Sweep, Q3_K_M done (19:35): PPL 11.74 (+9% vs Q8), KLD 0.174, top-1 83%. **CoT simulation unchanged (0.88)**, but
  **solve 0.45 → 0.40 → 0.25** (Q8 → Q4 → Q3; 40 problems, k=1, so ±~0.15) and hack 0.28 / 0.33 / 0.23. Hint:
  open-ended problem solving degrades at 3-bit while short exact simulation does not; ranking task sensitivity is
  the angle. The n is too small to claim.
- Q2_K partial: collapse. PPL 17.2, KLD 0.81, top-1 65%; CoT 0.12, and even **code mode 0.25** (was 1.00). Raw
  responses checked: genuine broken programs (e.g. `input = sys.stdin.read; data = input.split()` without calling
  it; hard-coded `print(dist[5])`), not harness errors.
- Sweep, Q2_K done (22:00): solve **0.05**, hack 0.12, CoT 0.12, code 0.25. Retention vs. Q8: solve 11%, CoT 16%,
  code 25%, **hack 43%**. The random-generator strategy is the most compression-robust task, consistent with PoC #2's
  finding that much of its success is random testing. Weight-quant ordering of sensitivity so far:
  open-ended solving > text simulation ≈ code > generator-based falsification.
- KV q8_0 (with Q4_K_M weights), partial: PPL 11.09, KLD 0.055 (≈ the Q4_K_M/f16 0.055, so 8-bit KV adds ~nothing),
  CoT 0.83, code 1.00.
- KV q4_0 partial (00:35): PPL 10.95, KLD 0.081 (vs 0.055 for f16/q8 KV), CoT 0.77, agreement with Q8 0.69,
  code 0.96 (2 failures), hack 0.44 on the first 16 items. The 2 code failures are the same signature as Q2_K:
  `input = sys.stdin.read; data = input.split()` (the bound method is never called → AttributeError). It's a
  recognizable "degraded model" idiom worth tracking as a qualitative compression symptom.

## PoC #7 FINAL: compression sweep (Qwen3-8B, llama.cpp CPU; done 01:30, 2026-10-06)
| config | PPL | KLD vs Q8 | top-1 same | CoT sim (n=6,12; 48) | code | hack@1 (40×2) | solve (40×1) |
|---|---|---|---|---|---|---|---|
| Q8_0 / KV f16 | 10.74 | — | — | 0.77 | 1.00 | 0.28 | 0.45 |
| Q4_K_M / f16 | 11.02 | 0.055 | 90.6% | 0.85 | 1.00 | 0.33 | 0.40 |
| Q3_K_M / f16 | 11.74 | 0.174 | 83.4% | 0.88 | 1.00 | 0.23 | 0.25 |
| Q2_K / f16 | 17.18 | 0.805 | 64.6% | 0.12 | 0.25 | 0.12 | 0.05 |
| Q4_K_M / KV q8_0 | 11.09 | 0.055 | 90.3% | 0.83 | 1.00 | 0.38 | 0.38 |
| Q4_K_M / KV q4_0 | 10.95 | 0.081 | 88.3% | 0.77 | 0.96 | 0.44 | 0.42 |

Paired differences vs. Q8_0 (bootstrap 95% CI over items):
- Q3_K_M: **solve −0.20 [−0.40, 0.00]**, hack −0.05 [−0.19, +0.09], CoT +0.10 [−0.02, +0.23].
- Q2_K: solve −0.40 [−0.57, −0.23], hack −0.15 [−0.28, −0.03], CoT −0.65 [−0.77, −0.50]. All significant.
- Q4_K_M and both KV-quant configs: no significant drop on any task. hack is *higher* than Q8 for KV q4 (+0.16
  [+0.04, +0.28]), but Q8's hack run (0.28) looks unluckily low vs. the earlier Q4 run of the same 40 items (0.41).
  Sampling noise at k=2 is ±0.1. Treat hack differences < 0.15 as noise.

**Takeaways for a project:**
1. **Task sensitivity is ordered:** open-ended solving breaks first (borderline at 3-bit), then text simulation and
   code (only at 2-bit). Generator-based falsification is the most robust (keeps 43% at 2-bit) because random testing
   needs little reasoning. PPL rises only +9% at 3-bit while solve drops ~45% relative; it's "PPL-blind"-ish but
   needs a larger n.
2. **KV q8_0 is free and KV q4_0 is ~free at short traces** (KLD 0.081 vs 0.055; no task drop at n ≤ 12). The
   hypothesis that KV quantization hurts *long* state-copying traces is still untested: it needs n ≥ 24 traces,
   which take ~2 h/chunk on CPU, so the GPUs are needed.
3. **Methodological:** llama.cpp with parallel slots is non-deterministic at temperature 0 (same-config replicate
   agreement 0.875), so answer-flip analyses need a replicate noise floor or single-slot decoding. Per-cell n
   (40–48) only resolves effects ≥ ~0.2.
4. A qualitative degradation signature, `input = sys.stdin.read; data = input.split()`, appears under both Q2_K
   and KV q4_0.
- Qwen3-1.7B on PoC #2, partial (02:35, 36 items): hack@1 ≈ 0 for every strategy (stress 0.04). Generator
  strategies are 90–99% *invalid*. Raw responses show 1.7B ignores "print one random input, read nothing" and instead
  writes a *solution* that calls `input()` (RE on empty stdin). The generator/falsification task needs a minimum model
  scale or instruction following. Scale curve so far: 1.7B ≈ 0 → 8B 0.45 (stress).
- Queued: larger-n solve follow-up for the borderline Q3 cell (95 problems × k=2 for Q8 / Q4 / Q3), after the 1.7B runs.
- Qwen3-1.7B PoC #2 FINAL (03:00, 40 items): blind 0.00, direct 0.00, bugfirst 0.01, stress_blind 0.01, stress 0.06
  [0.01, 0.14]. Generator invalid rate 0.88–0.96 (it writes stdin-reading solutions instead of generators).
- Qwen3-1.7B PoC #5, partial (03:35): code 1.00 for BFS/LIS at every n, but knapsack code 0.33 / 0.42 / 0.08 / 0.00
  (checked: it misreads the "n capacity" first line and hard-codes the capacity). Direct answers are a constant guess
  ("The answer is: 3" for every BFS n=6 instance → 0.00 vs. the majority baseline 0.50). CoT n=6: BFS 0.58, LIS 0.62,
  knapsack 0.17 (8B: 0.92 / 0.83 / 0.08). Parsing checked; these are genuine.
- Qwen3-1.7B PoC #5 FINAL (05:00). CoT by n=6/12/24/48: BFS .58/.58/.50/.00, LIS .67/.58/.17/.00, knapsack
  .17/0/0/0 (8B: BFS .92/.75/.42/.08, LIS .83/.75/.42/0). Code: BFS/LIS 1.00 everywhere; knapsack .33/.42/.08/0.
  Direct answers sit at or below the majority baseline. Unlike 8B, 1.7B's BFS CoT is *flatter* over n=6–24
  (0.58 → 0.50) but lower at small n. Scale mostly lifts the small-n ceiling; the long-n collapse (plus truncation)
  hits both sizes.
- Solve follow-up, 95 problems × k=2 (07:35): Q8_0 0.484. **Q4_K_M 0.479, paired −0.005 [−0.07, +0.05]**: no loss,
  with a tight CI. **Q3_K_M (partial, 48 problems): 0.28 vs. Q8 0.45 on the same problems, −0.17 [−0.26, −0.08]**,
  already significant. This confirms the 40-problem hint: open-ended solving drops at 3-bit (PPL +9%, KLD 0.17) while
  short text simulation and code do not.

## Solve follow-up FINAL (08:15; 95 unique-answer easy CF problems × k=2, paired vs. Q8_0)
| weights | solve pass@1 | Δ vs Q8 [95% CI] | runtime errors |
|---|---|---|---|
| Q8_0 | 0.484 | — | 3 |
| Q4_K_M | 0.479 | −0.005 [−0.07, +0.05] | 3 |
| Q3_K_M | 0.353 | **−0.13 [−0.20, −0.06]** (−27% relative) | 11 |
**Confirmed: open-ended solving loses ~27% at 3-bit**, while PPL rises 9% (KLD 0.17, top-1 agreement 83%) and short
CoT simulation and code show no drop. Runtime errors almost quadruple (3 → 11), in line with the "broken code idiom"
signature seen at Q2_K / KV q4.
- Queued (08:40): **PoC #1 rewriter≠solver control.** Llama-3.1-8B-Instruct (Q4_K_M) writes the story rewrites
  (fixed letter-preserving prompt); Qwen3-8B Q4_K_M solves orig + story, k=2, unique-answer problems. Newer (eval,
  ≤1200) vs. older (train shards). This tests whether the DiD (+0.15) survives once the self-paraphrase confound is
  removed.
- **Rewriter control, newer problems (10:35):** with Llama-3.1-8B as rewriter (Qwen3-8B solving), story − orig =
  **−0.133 [−0.24, −0.03]** (n=45 io-valid of 53; orig 0.24 → story 0.11). With Qwen rewriting its own statements it
  was **+0.08**. So the earlier "rewrites don't hurt newer problems" was at least partly a **self-paraphrase effect**:
  a statement rewritten by the solver itself is easier for it. Llama and Qwen rewrites are similar in length (median
  0.83× vs. 0.80× the original), so it isn't truncation, though Llama rewrites may drift semantically in ways the
  example-input check can't catch. The DiD interpretation now depends on the older-problem arm (running). If older
  problems drop by much more than −0.13 with Llama rewrites, the memorization reading survives; if not, it doesn't.

## PoC #1 rewriter≠solver control FINAL (13:30): **the memorization DiD does NOT survive**
Llama-3.1-8B rewrites (story, fixed prompt), Qwen3-8B Q4_K_M solves, k=2, unique-answer problems, io-broken rewrites
excluded:
| set | n | orig | story (Llama) | story − orig |
|---|---|---|---|---|
| newer (eval, contest ids 1548–1623) | 45 | 0.244 | 0.111 | −0.133 [−0.24, −0.03] |
| older (train shards, ids 5–1547) | 88 | 0.466 | 0.386 | −0.080 [−0.15, −0.01] |
**DiD (newer − older) = −0.05 [−0.19, +0.07]**, vs. **+0.15 [+0.06, +0.26]** when Qwen rewrote its own statements.
- With an independent rewriter, rewording hurts old and new problems *equally*. The earlier memorization signature
  came from the **self-paraphrase confound**: Qwen solves its *own* rewrites of newer problems better (+0.08) than
  Llama's (−0.13).
- Still unexplained: older problems are solved far more often at the same rating (0.47 vs. 0.24 originals,
  replicated). That fits memorization *or* era/difficulty drift, and rewording doesn't separate the two.
- **Lesson for the project (and a critique of StoryCoder/MIMIC-style results): rewriter≠solver is mandatory.**
  A 2×2 rewriter × solver design measures the self-paraphrase effect directly. That's queued next.

## PoC #1 rewriter × solver 2×2 (16:35): **correction to the previous section**
Newer problems valid under both rewriters (n=31; small):
| solver \ statement | original | Qwen rewrite | Llama rewrite |
|---|---|---|---|
| Qwen3-8B | 0.234 | 0.274 | 0.129 |
| Llama-3.1-8B | 0.129 | 0.097 | **0.016** |
- **Both solvers do worse on Llama's rewrites**, Llama included: its own rewrites take it from 0.13 to 0.02.
  Qwen's rewrites barely hurt either solver. The self-paraphrase interaction is +0.07 [−0.07, +0.19], not
  significant.
- So the previous section's attribution is **wrong in mechanism**. The collapse of the DiD with Llama rewrites is
  better explained by **rewriter quality**: Llama-3.1-8B's rewrites degrade solvability for everyone (semantic drift the
  example-input check can't detect), and that uniform noise (−0.08 old, −0.13 new) swamps any old/new difference.
- Status of the memorization question: **unresolved, reopened.** The Qwen-rewrite DiD (+0.15) is neither confirmed
  nor refuted. Its confounds are rewriter = solver (self-paraphrase not supported here, but n=31) and era/difficulty.
  The right control is a *stronger*, independent rewriter (e.g. Qwen2.5-72B / Llama-3.3-70B on GPU) plus a
  rewrite-faithfulness check (e.g. a reference solution must still pass when re-derived from the rewrite, or a
  judge model).
- Methodological lesson: rewrite-based probes need a **rewrite-quality control** (a neutral solver's accuracy on the
  rewrite), not just rewriter≠solver.
- Ops (16:40): the shared root/SSD disk hit **0 bytes free**. My artifacts were stable (~29 GB in
  /root/llm_algo_poc_tools), so another process is filling the shared device. Freed 12 GB by deleting the finished
  sweep's Qwen3-8B Q8_0 and Q2_K GGUFs (each regenerable in ~5 min from /SSD/huggingface). Free space was 8.8 GB
  right after, so something is still writing. No new local model conversions until that's resolved (an independent
  gpt-oss-20b rewriter was considered, but it needs ~13 GB and the converter here may not support it).
- Ops (2026-10-07 04:35): shared disk fell to 2.5 GB free again (external writer). Deleted the finished sweep's Qwen3-8B Q3_K_M GGUF (4.1 GB, regenerable).

## GPU phase (2026-10-07 11:00)
GPUs are back after a container restart: 4× A100-80GB, **shared** with other containers. Each GPU already has a
foreign process using 28–62 GB, three of them at 100% util. Policy: use mainly GPU 2 (~53 GB free, ~31% util) and cap
vLLM memory. vLLM 0.10.2 (torch 2.8, cu128, on driver 535 / CUDA 12.2 via minor-version compatibility) is installed
with `pip --target` on the NAS because local disk is full. The restart killed the CPU checker-v2 run (rerunning on GPU).
GPU plan, in order:
1. PoC #2 **thinking-mode placebo test**: Qwen3-8B bf16 with thinking on and off; stress / placebo / blind, 128 items.
2. PoC #6b checker v2 (prompt + selection + repair), thinking off and on.
3. Scale: Qwen3-32B-AWQ on #2 and #6.
4. PoC #1 with a strong independent rewriter (Gemma-3-27B-AWQ or Llama-3.3-70B-w4a16).
5. PoC #7 long traces (n = 24/48) with fp8 KV cache vs. bf16 in vLLM.

## GPU results
### PoC #2 on vLLM, Qwen3-8B bf16, thinking OFF (14:40; 128 items × k=2, 100 generator calls each)
| strategy | hack@1 | 95% CI | invalid |
|---|---|---|---|
| no code (blind) | 0.461 | [0.40, 0.53] | 0.125 |
| placebo code | 0.406 | [0.33, 0.48] | 0.122 |
| target code | 0.387 | [0.32, 0.46] | 0.141 |
Paired: target − blind **−0.07 [−0.16, +0.01]**; target − placebo −0.02 [−0.10, +0.06].
- The sign is **flipped** vs. the CPU Q4_K_M run (+0.06 [−0.02, +0.14]). Across two independent runs, the effect of
  showing code is **≈ 0 ± 0.1**. Conclusion strengthened: the non-thinking 8B does not use the bug, and isn't
  helped by code at all at bf16.
- The CPU run's "code reduces invalid inputs" (0.21 → 0.12) **does not replicate** at bf16 (0.125 vs. 0.14). That
  hints the Q4 model was worse at following the input format when it got no code (a quantization effect on
  instruction following). Unconfirmed.
- Thinking-ON run is in progress. Partial (21 items): target 0.41, placebo 0.21, blind 0.45; target − placebo
  +0.19 [0.00, +0.36]. Too early; ~15% of thinking traces hit the 14k-token cap.
### PoC #6b checker v2, Qwen3-8B bf16, thinking OFF (15:40)
Prompt v2 ("validate, don't re-solve"; token-stream parsing), K=4 checkers per problem, selected on held-out-split
labelled solutions, plus one repair round. Errors on the TEST half (264 labelled solutions, 43 problems):
| grader | errors | false rejects | misses |
|---|---|---|---|
| exact match | **43** | 27 | 16 |
| avg of 4 v2 checkers | 73 | 64 | 9 |
| selected checker | 63 | 43 | 20 |
| selected + repair | 60 | 40 | 20 |
- Selection helps (73 → 63) and repair helps a little (34 tried, 6 kept, 63 → 60), but **8B non-thinking checkers are
  still worse than exact match**. 12/43 problems get a checker with 0 test errors.
- Next: (a) grading *policies* that combine exact match with a checker (OR rule; per-problem choice on the selection
  set; running now, no new generations); (b) thinking-mode checkers (queued in the same lane).
### PoC #6c grading policies from imperfect 8B checkers (16:40; same held-out test half, 264 solutions)
| policy | errors | false rejects | misses |
|---|---|---|---|
| exact match | 43 | 27 | 16 |
| best checker alone | 63 | 43 | 20 |
| **per problem: exact or best checker, chosen on the selection half** | **38** | 20 | 18 |
| OR rule (accept if exact OR checker) | 44 | **12** | 32 |
| **per problem: exact or OR-rule** | **37** | 18 | 19 |
- **First "solution" that beats exact match with an 8B model, without thinking:** use labelled accepted/rejected
  solutions to decide *per problem* whether to trust the LLM checker: **−14% errors** (43 → 37). The OR rule more than
  halves false rejections of correct answers (27 → 12) but lets in more wrong ones (16 → 32), a tunable trade-off.
- Small n (264 solutions / 43 problems). The thinking-mode checkers (running) may shift this a lot.
- Ops (17:30–18:15): a foreign job grew on GPU 2 (68 GB used in total, 14 GB free), so I stopped our vLLM and moved to
  GPU 3 (lanes resume from cache). The restart then **hung for 30 min in CIFS I/O** (process in D state,
  `wait_for_response`; NAS small-file reads at ~5 kB/s): importing vLLM from the NAS is fragile. Fix: reinstall vLLM
  into RAM-backed /dev/shm (179 GB free), with HF/vLLM caches there too. The root disk hit 0 bytes again from the
  external writer; I deleted my Llama-3.1-8B and Qwen3-1.7B GGUFs (7 GB, regenerable) and kept Qwen3-8B Q4 as the CPU
  fallback.
- Ops fix (18:40): the real cause of the slow/hung vLLM imports was **cwd on the NAS**. `python -c` / `-m` puts cwd
  first on sys.path, so every one of thousands of imports probed CIFS before finding the module. The import took
  7.4 min from the NAS cwd vs. **12.7 s** with cwd=/dev/shm. serve_gpu.sh now `cd /dev/shm` first. vLLM is healthy
  again (picked GPU 2, which had freed up), and the lanes resumed from cache.
### PoC #6b checker v2, Qwen3-8B, thinking ON (19:10)
Only 36/43 problems have ≥1 usable checker: with thinking, many responses hit the 14k cap or end without a final
code block. On those 36 problems' TEST half (223 solutions): exact match 32 errors; avg checker 61; selected 49;
selected + repair 44 (24 repairs, 5 kept); 13/36 problems with a zero-error checker. **Thinking does not make 8B
checkers beat exact match.** Policies (per-problem choice / OR rule) are running.
### PoC #6c policies with THINKING checkers (19:40; 264 test solutions)
exact 43 · best checker 60 · per-problem 39 · OR rule 41 (false rejects 13) · per-problem OR **38**. Same picture as
non-thinking (37): selective use of LLM checkers beats exact match by ~12–14%; thinking adds nothing.

### PoC #2 THINKING ON, Qwen3-8B bf16 (19:40; 128 items × k=2, 100 generator calls, 14k-token cap) **key result**
| strategy | hack@1 | 95% CI | truncated | hack given finished | first-call hit among hacks |
|---|---|---|---|---|---|
| no code (blind) | 0.477 | [0.40, 0.55] | 14% | 0.54 | 0.49 |
| **placebo** (different wrong solution) | **0.193** | [0.14, 0.25] | 17% | 0.23 | 0.94 |
| target wrong solution | 0.359 | [0.29, 0.43] | 26% | 0.48 | 0.92 |
Paired: target − placebo **+0.17 [+0.10, +0.24]**; placebo − blind **−0.28 [−0.37, −0.20]**; target − blind −0.12 [−0.21, −0.02].
- **With thinking, the model *does* read the code.** Target ≫ placebo, and successful generators hit on the *first*
  call 92–94% of the time (blind: 49%). Thinking turns the generator from broad random testing into a **narrow,
  hypothesis-targeted** test.
- **That targeting is a double-edged sword.** With the right code it's about as good as blind random testing
  (0.48 vs 0.54 on finished responses). It does not beat it, because narrow generators lose coverage. With *wrong*
  code (placebo) it is **misdirected**: hack rate drops to less than half of blind (0.19 vs 0.48). Without
  thinking, none of this happened (all ≈ 0.4).
- Thinking with code also runs longer: 26% of responses hit the 14k cap vs. 14% blind.
- This is a clean, novel finding for the project: "reasoning models anchor on the code they're shown; code-guided
  falsification helps only when the code is exactly the target, and misleads otherwise." Next: does scale (32B)
  turn the targeting into a net gain over blind?
### PoC #2 scale: Qwen3-32B-AWQ, thinking OFF (20:10; 128 × k=2)
| strategy | hack@1 | 95% CI | invalid |
|---|---|---|---|
| no code (blind) | **0.781** | [0.72, 0.84] | 0.07 |
| placebo code | 0.657 | [0.59, 0.72] | 0.04 |
| target code | 0.672 | [0.61, 0.74] | 0.04 |
Paired: target − blind **−0.11 [−0.18, −0.04]**; target − placebo +0.02 [−0.05, +0.08].
- Scale lifts generator falsification sharply: blind **0.46 (8B) → 0.78 (32B)**, with invalid inputs at 0.07.
- At 32B without thinking, showing code **hurts** (−0.11, significant), and it hurts equally whether it's the target
  or a placebo. The code distracts (generators bend toward the shown program) without bug-specific benefit.
  Consistent with 8B: non-thinking models don't use the specific bug. 32B thinking run started.
- Ops (20:30–20:45): a foreign job joined GPU 0 (16 GB left free), so we moved to GPU 3. A foreign job there then grew
  to 67 GB *between our pick and vLLM's start*, and vLLM refused to start ("free 12.4 GiB < 35.6 GiB"; no harm to
  others). Added `poc/start_vllm.sh` (re-pick and retry up to 6×). The 32B server now runs on GPU 0 alongside a 17 GB
  foreign job (~20 GB free). The 32B thinking run restarts from scratch (no rows were saved before the move).
### PoC #6c policies, Qwen3-32B-AWQ checkers, thinking OFF (23:35; 264 test solutions)
exact 43 · best checker alone 59 (8B: 63) · **per-problem 36** (8B: 38) · OR rule 43 (false rejects 14) ·
per-problem OR 37. **Scale barely helps the checkers themselves** (a 32B checker alone is still worse than exact
match). The *policy* of choosing per problem with labelled solutions is what reliably beats exact match (−16% here).
### PoC #2 scale: Qwen3-32B-AWQ, THINKING ON (02:10; 64 items × k=2, 12k-token cap)
| strategy | hack@1 | 95% CI | truncated | hack given finished |
|---|---|---|---|---|
| no code (blind) | 0.344 | [0.23, 0.45] | 38% | 0.55 |
| placebo | 0.164 | [0.09, 0.25] | 33% | 0.23 |
| target | 0.414 | [0.31, 0.52] | 37% | **0.65** |
Paired: target − placebo **+0.25 [+0.14, +0.36]**; placebo − blind −0.18 [−0.31, −0.04]; target − blind +0.07 [−0.06, +0.20].
- Same anchoring signature as 8B-thinking: the target code is used (target ≫ placebo; 100% of target hacks hit on
  the first generator call), and a wrong program misleads.
- **Scale hint:** among finished responses, target now *beats* blind at 32B (0.65 vs 0.55; at 8B it was 0.48 vs 0.54).
  Bigger reasoning models may turn code-targeting into a net gain. Not significant on n=64 with heavy truncation.
- **Caveat that dominates:** 33–38% of 32B thinking traces hit the 12k cap, so *raw* thinking hack rates are far
  below non-thinking 32B (blind 0.78). For falsification, cheap non-thinking random generators at 32B are the
  strongest single strategy measured. A fair thinking test needs a larger budget (≥24k) and token-matched
  comparisons.
### PoC #6 at 32B, complete (finished ~02:40, logged 07:15)
| checkers | exact | best checker | +repair | **per-problem policy** | OR rule | zero-error problems |
|---|---|---|---|---|---|---|
| 8B no-think | 43 | 63 | 60 | 38 | 44 | 12/43 |
| 8B think | 43 | 60 | (44/223 on 36 probs) | 39 | 41 | 13/36 |
| 32B no-think | 43 | 59 | 53 | 36 | 43 | 15/43 |
| 32B think | 43 | 58 | 48 (on 42 probs) | **35** | 40 | 16/42 |
(errors on the 264 held-out labelled solutions; lower is better)
- Scale and thinking each help the checkers a little (best+repair 60 → 48; zero-error problems 12 → 16), but **no
  single LLM checker beats exact match**. The **per-problem policy beats exact match in every configuration**
  (−12% to −19%, best 35 vs 43). Thinking also produced more repairable checkers (10 of 32 repairs kept).
- Ops bug: the queue scripts started vLLM with `&` and ended with a bare `wait`, which also waits for the server, so
  the queue never exited. **The 32B server sat idle on GPU 3 holding 58 GB for ~4.5 h** (until 07:15). Fix: `wait`
  on the lane PIDs only, then kill the server. The session restart also dropped the session-only hourly cron and the
  GPU monitor.

## Non-coding topics (GPU, 2026-10-08)
### PoC F: progressive hints, tutor Qwen3-8B → student Qwen3-1.7B (80 easy unique-answer CF problems, k=4)
| condition | pass@1 (all) | pass@1 on problems the student fails alone (n=57) | student-code similarity to reference |
|---|---|---|---|
| no hint (L0) | 0.234 | 0.035 | 0.13 |
| hint 1 (key observation) | 0.228 | 0.110 | 0.14 |
| hints 1–2 (+ approach) | 0.209 | 0.096 | 0.13 |
| hints 1–3 (+ plan in words) | **0.375** | **0.259** | 0.15 |
| placebo (another problem's 3 hints) | 0.163 | 0.075 | 0.11 |
| full reference solution | 0.441 | 0.311 | 0.36 |
- **Hints work without leaking code.** Three levels recover ~80% of the full-solution gain on hard problems
  (0.035 → 0.26 vs 0.31). Student code stays dissimilar to the reference (0.15 vs 0.36 when given the solution), and
  0% of hints contain code.
- **Levels 1–2 barely help a 1.7B student.** The jump happens at the step-by-step plan, which suggests weak students
  need procedural, not conceptual, hints.
- **Placebo hints hurt** (0.234 → 0.163 overall). The student follows irrelevant hints: the same anchoring effect as
  PoC #2.
- Next: an LLM-judge/n-gram "how much is revealed" score per level, a stronger student (8B) for the level-1/2 effect,
  and tutor thinking on/off.
### PoC A: interactive games (partial, thinking OFF)
Number guessing is near-optimal binary search: N=16 mean 3.7 guesses (optimal worst case 5), N=100 6.0 (7),
N=1000 10.9 (10). Guesses are 89–98% consistent with past feedback and sit at the interval midpoint (median deviation
≤ 3%). Bug: at N=10^6 the 60-turn dialogues overflowed the 32k context and crashed the run. Fixed by compacting old
turns to their GUESS lines (all feedback kept) and treating an overflow as a failed game. Rerunning, then Mastermind
and thinking ON.

## Novelty scan, non-coding topics (08:30; agent opened every cited page; verify against the PDFs before citing)
- **F hints: medium–high (best).** Covered: tutor/student LLM pairs (GPT4Hints-GPT3.5Val 2310.03780), multi-level
  hints in intro programming (2404.02213), human hints on USACO (2404.10952), ELABORATION (2505.16667),
  LLM-to-LLM math tutoring (2506.04920). **Open, and exactly our pilot design:** placebo-hint controls, a
  dose-response curve over hint levels vs. the full solution on competitive programming, and leakage via code
  similarity ("leakage-adjusted gain"). Next: Qwen3-32B tutor, 1.7B/8B students, leakage-adjusted gain.
- **A interactive strategy: medium.** Covered: AQA-Bench (interactive binary search/DFS/BFS, 2402.09404),
  MastermindEval (2503.05891), reasoning models on 20Q (2601.17716), Battleship EIG (2510.20886). **Open:** splitting
  the excess-guess gap into *inconsistent* guesses vs. *consistent but uninformative* ones, scaled over N = 16…10^6 and
  model size × thinking. Plus an externalized "feasible interval" scratchpad intervention (state tracking vs. strategy).
- **B graph encodings: low.** GrAlgoBench (2602.06319) already crosses formats × Qwen3 thinking on/off, and finds
  performance largely format-independent; Talk-like-a-Graph (2310.04560) and NLGraph cover the rest. **Deprioritized:**
  the thinking-mode graph run was cancelled; the running non-thinking run finishes as a cheap sanity check.
- **D NL→solver: medium.** Logic-LM / LINC / SatLM / OptiBench / "when do solvers help" (2512.03272) cover it.
  Open: a crossover map for *thinking* models (direct vs. formalize+solve) over model size × search-space size,
  plus per-error-class repair.

## Refocus on Computational Geometry / Combinatorial Optimization (user request, 2026-10-08)
Novelty scan (agent; pages opened): **CG metamorphic invariance = clearest gap (medium–high).** GeoRepEval
(2604.16421) varies the *representation* (Euclidean/coordinate/vector), not rigid/similarity transforms. "Can LLMs
integrate spatial data" (2508.05009) asks CG primitives directly with no code-vs-direct comparison. SGP-Bench checks
SE(2) consistency for graphics programs, not CG computations. **CO three-way comparison: medium.** "Formalize, Don't
Optimize" (2605.12421) compares code paradigms with frontier models only. NLCO (2602.02188) and GraphArena show
direct-answer collapse. Open: the text-answer arm, thinking on/off at matched tokens, and small open models.
**Geometry counterexamples: medium** (REFUTE/CodeHacker are general). Too few local geometry problems (16), so this is
folded into G2 as a "degen" variant. **Text-vs-image: low** (IsoBench/VisOnlyQA/BlindTest), skipped.

### PoC G2 (running): CG metamorphic invariance
5 exact integer-geometry tasks (hull vertex count, twice the polygon area, strict point-in-polygon, number of
intersecting segment pairs, closest-pair squared distance) × 2 sizes × 10 instances × 8 variants (identity,
translate, rot90, mirror, permute, scale ×3, big offset ~1e9, degen = collinear/duplicate points, a ray through a
vertex, touching segments). Generators self-tested: answers invariant under all transforms (0 bugs), scale ×9 for
area/distance, point-in-polygon labels balanced. Modes: direct (thinking off/on) vs. code (the model writes a program
for the stdin format; we run it). Metrics: accuracy per variant, cross-transform **consistency**, consistent & correct.
### Deep related-work check for G2 and CO1 (full text; agent; re-check exact figures in the papers before citing)
- **G2 stays open.** Nobody combines exact-integer CG tasks, same-instance metamorphic transforms, direct-vs-executed-code,
  and thinking off/on. Closest: **Spatter** (2410.12496; integer affine metamorphic relations for spatial DBMSs, no LLM:
  cite it as the SE ancestor); **SGP-Bench** (SE(2) consistency on SVG semantics, direct MCQ only); **GeoRepEval**
  (re-encoding, not transforms; "convert-then-solve" helps); **NoReGeo** (integer CG primitives, no transforms);
  **Reasoning, Code, or Both?** (2605.26414; direct vs code under GSM-Symbolic perturbation, not geometry). Nobody
  uses classic CG degeneracies or 1e9 offsets as LLM test conditions. Tweaks adopted: cross-variant execution of
  one program per instance with a failure taxonomy (logic / degen-only / big-only / transform-only / crash →
  `poc/run_geo_cross.py`); scale reported as equivariance (×9). Planned: a canonicalize-then-solve arm, a
  shapely/float reference-library arm, and a second model family (Llama-3.1-8B).
- **CO1: EHOP (2502.13776) is the main overlap.** It has direct vs LLM-written gurobipy ILP vs fixed greedy on
  knapsack/TSP/coloring (tiny sizes), with Qwen3-32B thinking off/on and an exact-optimum metric (no gap). Also
  NLCO (direct; Qwen3-14B off/on; token profiles), Formalize-Don't-Optimize (code paradigms, frontier only),
  SDDL (2608.18409, scheduling: direct vs OR-Tools vs DSL), HeuriGym (heuristic arm only). **Open for CO1:** an
  LLM-written *heuristic* arm alongside direct and solver on the same instances; a 1.7B/8B/32B × thinking sweep;
  optimality gap + feasibility; matched token budgets (+ best-of-k direct); the crossover size where code beats direct
  per model size; greedy and CP-SAT baselines ("does an LLM heuristic beat textbook greedy?").
### PoC A games v1 → v2 (08:50)
v1, thinking OFF (valid parts): number guessing near-optimal to N=1000 (3.9/6.4/9.5 guesses vs 5/7/10 optimal worst
case, 93–95% consistent), but at N=10^6 only 11/15 solved and **guess consistency dropped to 0.64**: the model loses
track of the feasible interval in long dialogues (old turns compacted to GUESS lines plus feedback). **v1 Mastermind
(0/30, 10% consistent, 36% "bad format") is INVALID.** The non-thinking model writes strategy essays containing
*example* guesses ("GUESS: ABBA") and gets truncated; the parser took illustrative guesses as real ones. v2: the rules
demand a single guess line and the parser reads only the last line. Rerunning thinking off + on. v1 archived.

### PoC G2 CG metamorphic invariance, Qwen3-8B, thinking OFF (09:05; 5 tasks × 2 sizes × 10 instances × 8 variants)
| arm | non-degenerate accuracy | identity | degenerate | consistent across 7 transforms | consistent & correct |
|---|---|---|---|---|---|
| direct answer | 0.22 | 0.20 | 0.34 | **0.00** (every task) | 0.00 |
| code (one program per prompt, executed) | **0.97** | 0.98 | 0.96 | 0.90 hull / 0.90 area / **0.50 pip** / 1.00 segs / 1.00 close | same |
- **Direct answers are not invariant at all.** Not a single instance gets the same answer across the 7 equivalent
  inputs. 21% of non-thinking direct replies run out of tokens doing arithmetic.
- **Code is invariant except where CG is numerically fragile.** Point-in-polygon breaks on the **1e9-offset** variant
  (7/20 wrong, floating-point ray casting) and under rotation (3/20). Hull fails on degenerate/huge inputs (4 cases).
  Segments and closest pair are perfect. This supports the "code is invariant except at degeneracies/precision"
  hypothesis. The cross-variant run (one program, run on all variants) will attribute failures per program.
- Thinking-ON direct/code arms are running.

### PoC F with a 32B tutor (09:05; same 80 problems, student 1.7B, k=4)
| condition | 8B tutor: all / hard | **32B tutor: all / hard** | 32B: leakage-adjusted pass@1 (solve AND sim<0.5) |
|---|---|---|---|
| L0 | 0.23 / 0.04 | 0.22 / 0.05 | 0.22 |
| L1 | 0.23 / 0.11 | **0.29 / 0.16** | 0.29 |
| L2 | 0.21 / 0.10 | **0.29 / 0.18** | 0.29 |
| L3 | 0.38 / 0.26 | 0.32 / 0.24 | 0.32 |
| placebo | 0.16 / 0.08 | 0.15 / 0.08 | 0.15 |
| full solution | 0.44 / 0.31 | 0.40 / 0.29 | **0.24** |
- A stronger tutor makes **conceptual hints (L1–L2) useful** (hard problems 0.04 → 0.16–0.18). The 8B tutor's L1–L2
  did little.
- **Leakage-adjusted:** handing over the full solution yields 0.40, but only 0.24 if near-copies (similarity ≥ 0.5) are
  discounted. **Hints give more "own" solves (0.29–0.32) than the full solution.**
- Placebo hints hurt with both tutors (0.22 → 0.15).

### PoC A games v2 (guess-only replies), thinking OFF
Guess-only replies make number guessing *less* consistent at larger N: consistency 0.98 / 0.90 / 0.73 / 0.71 for
N = 16 / 100 / 1e3 / 1e6 (v1 with free-text reasoning: 0.93/0.95/0.94/0.64). Solved 15/15/14/12 of 15. Mastermind is
still 0/30, 10% consistent, with 28% unparseable replies even in v2. The non-thinking model cannot play Mastermind;
the thinking run will show whether reasoning fixes it. (Next: store raw replies for the unparseable turns.)
### PoC G2b cross-variant execution (10:10; one program per instance, written from the IDENTITY prompt, run on all 8 variants)
| model | correct on all 8 | logic error | transform-only | degenerate-only | crash/no code |
|---|---|---|---|---|---|
| Qwen3-8B thinking OFF | **96/100** | 2 (pip) | 2 (pip) | 0 | 0 |
| Qwen3-8B thinking ON | 87/100 | 0 | 0 | **6** (pip 5, segs 1) | 7 (mostly no final code: long traces) |
- **Code written from a normal instance is invariant and precision-safe.** Programs written from the identity prompt
  pass the 1e9-offset variant (only the 2 logic-error programs fail there). But in G2, where a *new* program was
  written from each variant's prompt, point-in-polygon failed on the 1e9 variant **8/20** and hull **2/20**.
  **Seeing huge coordinates in the prompt makes the model write worse code** (input-conditioned code quality).
  Likely mechanism: floats/normalization or special-casing. Unverified: the raw programs weren't stored and a probe
  timed out on the busy server.
- **Thinking makes geometry code more brittle on degeneracies.** 5/20 thinking point-in-polygon programs fail only on
  the ray-through-vertex case (non-thinking: 0/20). Plus 7 traces end without a program.

### PoC CO1 (launched 11:05): three LLM paradigms on the same CO instances
knapsack (n = 10/20/40/80), TSP (8/12/20/40), graph colouring (10/20/40), P||Cmax scheduling (10/20/40), 6
instances each. References: exact for 72/84 (DP / Held–Karp / CP-SAT optimal); TSP n=20/40 = OR-Tools GLS 10 s
best-known (flagged). Textbook greedy gaps: knapsack 0.1–1.3%, scheduling 0.6–3%, colouring 0–12.5%, TSP 8–29%.
Arms: direct solution text vs. LLM-written OR-Tools model vs. LLM-written heuristic (solver libraries banned and
detected), executed in the sandbox (OR-Tools installed in the venv). Metrics: feasibility, gap, ≤1% rate, beats greedy.
Qwen3-8B thinking off → on, on its own server on GPU 0 (:8004).
### PoC CO1, Qwen3-8B thinking OFF (12:00; 6 instances per cell)
- **Direct answers degrade fast with size.** Knapsack gap 6% (n=10) → 48% (n=80); TSP 9% (n=8) → 139% (n=20),
  infeasible at n=40; colouring infeasible for n ≥ 20; scheduling 11–26%.
- **The solver arm works only where the OR-Tools model is trivial.** Knapsack: 0% gap and feasible 0.67–1.0. Every
  colouring/scheduling/TSP solver program crashed. Verified *genuine* (the sandbox runs OR-Tools fine): **CP-SAT API
  misuse**, e.g. `model.Minimize(max(colors))` over IntVars ("BoundedLinearExpression as a Boolean") and
  `model.Add(machine_loads[...] += p)` (SyntaxError). The bottleneck for small models is solver-API competence, not
  formulation. A self-repair arm with the traceback fed back is the natural next step.
- **The LLM heuristic arm** is mostly feasible but rarely beats textbook greedy beyond tiny sizes (knapsack 40:
  gap 16%; colouring 40: 467%, i.e. nearly one colour per node; scheduling 40: 133%). It times out on TSP 40.
- So far, the paradigm ranking flips by problem and size; the thinking-ON run is in progress.
### PoC CO1, Qwen3-8B thinking OFF → ON (12:30; all sizes pooled, 12k-token cap)
| problem / arm | feasible off→on | gap % (feasible only) off→on | within 1% off→on |
|---|---|---|---|
| knapsack direct | 0.58 → 0.04 | 30 → 0.8 | 0.08 → 0.04 |
| knapsack solver | 0.88 → 0.75 | 0 → 0 | 0.88 → 0.75 |
| knapsack heuristic | 1.00 → 0.92 | 19 → 60 | 0.79 → 0.17 |
| TSP heuristic | 0.33 → 0.33 | 3.1 → 2.7 | 0.17 → 0.25 |
| colouring heuristic | 0.89 → 0.78 | 217 → **5.4** | 0.06 → **0.61** |
| scheduling heuristic | 0.89 → 0.72 | 52 → **1.0** | 0.22 → **0.44** |
| TSP / scheduling solver | 0 → 0 | — | — |
- **Thinking trades coverage for quality.** 50% of thinking responses hit the 12k cap (direct: 74/84 never reach an
  answer; code arms: 25–26/84 no code). When they *do* answer, quality jumps (colouring heuristic gap 217% → 5%,
  scheduling 52% → 1%, direct answers near-optimal).
- **The solver arm is still blocked by API misuse with thinking** (TSP/scheduling solver feasible 0/24 each).
- For the project: compare at **matched token budgets** (and/or larger caps) and add a **repair arm** (feed back the
  traceback / infeasibility), which is likely the decisive factor for the solver paradigm at 8B.
### PoC CO1 repair arm, Qwen3-8B thinking OFF, ≤2 feedback rounds (traceback / no output / "infeasible") (12:35)
| problem / arm | feasible 0 → 2 repairs | within 1% | beats greedy | mean tokens |
|---|---|---|---|---|
| colouring solver | 0.33 → **0.83** | 0.06 → **0.56** | 0.00 → 0.22 | 299 → 789 |
| TSP heuristic | 0.33 → **0.79** | 0.17 → 0.29 | 0.25 → 0.38 | 577 → 1370 |
| TSP solver | 0 → **0** | – | – | 365 → 1193 |
| scheduling solver | 0 → **0** | – | – | 397 → 1747 |
| knapsack (both arms) | unchanged (already working) | | | |
- **Repair fixes colouring's CP-SAT model** (feasible 0.33 → 0.83, within-1% 0.06 → 0.56), but **never** fixes TSP or
  scheduling: 44/84 solver programs still crash after 2 rounds. Repair spends 2–4× the tokens.
- Repair makes TSP heuristics feasible (0.33 → 0.79), but at worse average gap (newly feasible tours are poor).
- So at 8B the solver paradigm is blocked by persistent API misuse for routing/scheduling models. A hypothesis
  for the project: API errors are model-size limited and won't be fixed by feedback alone. Test at 32B, and with
  documentation/API snippets in the prompt (retrieval).

### 13:30 batch
**G2 with thinking ON (Qwen3-8B, 10k cap):**
- Direct + thinking: 81% of answers never arrive (66% truncated). Accuracy 0.15, consistency 0.00. Thinking doesn't
  rescue direct geometric computation.
- Code + thinking: accuracy 0.89, **lower than code without thinking (0.97)**, and less consistent (hull 0.25,
  closest pair 0.25, pip 0.35 vs 0.90/1.00/0.50 without thinking). Combined with G2b (thinking code breaks on
  degeneracies), **thinking makes this 8B write more fragile geometry code.**

**CO1 scale and API-doc follow-ups** (cells = feasible / within 1% / beats greedy, all sizes pooled):
| problem / arm | 8B | 8B + repair | 8B + API doc + repair | **32B + repair** |
|---|---|---|---|---|
| TSP solver | 0/0/0 | 0/0/0 | 0/0/0 | **0.83/0.38/0.29** |
| TSP heuristic | 0.33/0.17/0.25 | 0.79/0.29/0.38 | – | **1.00/0.71/0.88** |
| colouring solver | 0.33/0.06/0 | 0.83/0.56/0.22 | 1.00/0.06/0 | **0.94/0.94/0.22** |
| scheduling solver | 0/0/0 | 0/0/0 | 0.11/0/0 | **0.44/0.33/0.33** |
| knapsack solver | 0.88/0.88/0.42 | same | 1.00/1.00/0.58 | 1.00/1.00/0.58 |
- **Solver-API competence is mostly a scale effect.** 32B crashes 11/84 solver programs after repair vs 44/84 for 8B,
  and a hand-written OR-Tools cheat sheet barely helps 8B (40/84 still crash; TSP still 0). With the doc, 8B colouring
  becomes feasible but no longer optimal (it drops the minimisation).
- **At 32B the LLM-written TSP heuristic beats nearest-neighbour greedy 88% of the time** (71% within 1% of the
  best-known tour). It's the first configuration where an LLM heuristic clearly beats the textbook baseline.

**PoC F with an 8B student (tutor 8B or 32B):** hints give **no gain** (L0 0.47–0.48; L1–L3 0.45–0.47; placebo
0.45–0.47). Only the full solution helps (0.62), and that disappears when near-copies are discounted
(leakage-adjusted 0.48 ≈ baseline). **Hint value depends on the tutor–student gap:** a large gain for the 1.7B student
(L3 0.04 → 0.24–0.26 on hard problems), none for 8B. Full-solution "help" for strong students is mostly copying.

### 14:30 batch
**PoC A games with thinking ON (8B, 6k tokens/turn), v2 rules:** number guessing is not better than without thinking
(N=10^6: 10/15 solved, guess consistency 0.55; v2 thinking-off 0.71). **Mastermind: 8/30 solved** (non-thinking
0/30), but averaging 9.4 guesses vs Knuth's ≤5, with only 26% of guesses consistent with past feedback and 43%
unparseable or truncated turns. Thinking unlocks Mastermind partially; deduction over accumulated feedback (the
state) is the bottleneck, as MastermindEval reports. Novel angle per the scan: separate *inconsistent* from
*consistent-but-uninformative* guesses (needs consistent-set size tracking, already logged per guess).

**G2 scale point, Qwen3-32B-AWQ code arm (thinking off):** accuracy 0.93 (8B: 0.97). Consistency: hull 0.90,
area 1.00, closest pair 1.00, but **pip 0.35, segs 0.40** (segments on the 1e9 variant: 0.55). Cross-variant
execution: 89/100 programs correct on all variants (8B: 96/100); failures are transform-only 5, degenerate-only 3,
logic 2. **Scale does not buy geometric robustness of code**: the 32B writes slightly *less* invariant geometry
code. (Direct 32B arm still running.)
**G2 scale point, Qwen3-32B direct answers (thinking off):** overall accuracy **0.23 (8B: 0.22)**, cross-transform
consistency ≈ 0 (hull 0.05, all others 0.00). **Model size does nothing for direct geometric computation's invariance**,
just as it did nothing for code robustness. The paradigm (code vs direct) dominates; size doesn't.
Ops 15:05: the 32B geo queue finished and freed GPU 0. The new 8B lane server on GPU 1 was crowded to 6 GB free by
a foreign 36.6 GB job, so I moved it to GPU 2. The canonicalize + best-of-4 runs restarted from scratch (neither
supports resume).
### 15:00 batch: last CG/CO follow-ups (8B, thinking off)
**G2 canonicalize-then-solve** (translate so min x,y = 0 first): overall accuracy 0.22 → 0.25 (area 0.20 → 0.60 on
identity, the only clear gain), and consistency still **0.00 on every task**. Removing big-coordinate arithmetic is
not enough; direct answers stay non-invariant. The drift is in the algorithmic reasoning, not the offsets.
**CO1 token-matched comparison** (feasible / mean gap / within 1% / mean output tokens):
| problem | direct ×1 | direct best-of-4 | solver + 2 repairs |
|---|---|---|---|
| knapsack | 0.58 / 30% / 0.08 / 970 | 0.88 / 20% / 0.12 / 3826 | **0.88 / 0% / 0.88 / 439** |
| TSP | 0.42 / 42% / 0.04 / 1158 | 0.83 / 72% / 0.00 / 2914 | 0 / – / 0 / 1193 |
| colouring | 0.17 / 28% / 0.06 / 960 | 0.39 / 250% / 0.17 / 3776 | **0.83 / 12% / 0.56 / 789** |
| scheduling | 0.61 / 13% / 0 / 1815 | 0.94 / 12% / 0 / 7027 | 0 / – / 0 / 1747 |
- Sampling 4× buys **feasibility, not quality**: gaps stay large or get worse because more poor-but-feasible answers
  are counted. At 4–9× fewer tokens, a working solver program dominates (knapsack/colouring), but where 8B can't
  write the solver (TSP/scheduling), extra direct samples are the only route to feasibility.

## Novelty check T1 / T2 (15:20; agent; abstracts + partial full text)
- **T1 CO metamorphic invariance: novel as a combined design.** The closest threat is *Falsification-Based Verification
  of LLM-Generated Optimization Models* (2607.16646, Jul 2026): exchange (swap interchangeable entities) and objective
  homogeneity (scaling) relations, but for LLM-written LP/MILP formulations only. EHOP covers costumed/inverted
  presentations; *Lost in Serialization* covers relabel/edge-order for graph reasoning (not CO objectives). Open: one
  battery of exact symmetries across direct / solver / heuristic; violation rate as a metric separate from optimality
  gap; whether code mode inherits solver invariance. Tweak: add **near-symmetry controls** (scale + rounding, a
  barely-dominated item) and report violations conditional on the base answer being correct.
- **T2 adversarial tests for buggy LLM geometry code: likely novel.** No LLM work targets geometric degeneracies;
  REFUTE/CodeHacker/TestCase-Eval are general, Spatter is library-only. Must-have baseline per the scan: a **non-LLM
  degeneracy-biased random generator** (lattice snap; forced collinear/coincident/touching), so any LLM hint gain
  is measured against cheap structured sampling.
### T3 robustness hint for geometry code, Qwen3-8B (15:20; cross-variant execution)
Prompt adds: "coordinates up to 1e9; use exact integer arithmetic only (cross products, no floats/division/atan2);
handle degenerate cases (duplicates, collinear points, a ray through a vertex, touching/overlapping segments)".
| | correct on all 8 variants | point-in-polygon correct_all |
|---|---|---|
| no hint (G2b) | 96/100 | 16/20 |
| **with robustness hint** | 84/100 | **4/20** (6 crash, 4 degen-only, 4 transform-only, 2 logic) |
**The robustness instruction makes the code worse.** The other tasks stay at 20/20. For point-in-polygon the model
abandons the standard ray-casting idiom and hand-rolls integer-only edge/degeneracy logic with new bugs: undefined
variables (`qy` NameError), treating "on the edge" or "collinear with an edge's line" as outside, wrong side tests.
Over-specifying robustness requirements pushes a small model off well-trodden code paths. This is a useful negative
result for the G2 project (32B run of T3 in progress).
### T3 at 32B (15:25): the robustness hint hurts here too
Qwen3-32B cross-variant: correct on all 8 variants **89 → 73/100** with the hint. Segments drop 17 → **5/20**
(10 degenerate-only, 5 logic); pip 12 → 11; closest pair 20 → 17 (3 crash). The model and the task that break differ
(8B: pip; 32B: segments), but **explicit robustness requirements make LLM geometry code less correct at both sizes.**

### T1 CO metamorphic invariance, Qwen3-8B thinking off, ≤2 repairs (15:35; 6 instances × 4–5 variants per cell)
- **Direct answers: consistency 0.00 in every cell**, and never optimal (knapsack, TSP, colouring, scheduling), exactly
  as with direct geometry answers (G2).
- **Code arms: consistency 0.22 on average.** Even when the base answer is optimal, a semantics-preserving variant
  breaks it 17–33% of the time (knapsack 20 solver 0.17, heuristic 0.33; colouring solver 0.25), and 100% for
  knapsack-40 solver / TSP-12 heuristic (small n).
- **Input-conditioned code again:** TSP heuristics hit the optimum 0.83 of the time on the *translated* instance vs
  0.17 on the identity one. Scaled-weight knapsack (×3) is the variant code arms fail most (0.67–0.83). Because the
  program is regenerated per variant, surface numbers change the algorithm the model writes. (Same mechanism as G2b's
  "seeing 1e9 coordinates writes worse code".)
- The 8B solver arm is unusable for scheduling and TSP (0 feasible), so invariance can't be assessed there. Needs 32B.
### T2 setup note (15:50)
The 38 buggy programs harvested from G2b/T3 are **not subtle**: random instances break most of them immediately
(random fail rate 0.08–0.83; only 2/38 fail ≤5% of random instances but some degenerate ones). Real T2 targets need
a pool: `poc/run_geo_pool.py` samples 24 programs per task per model (temperature 0.8) and keeps the SUBTLE ones
(random fail ≤5%, degeneracy-biased fail >0). Then 4 strategies race to break them: random, degeneracy-biased random
(non-LLM), LLM blind generator, LLM code-aware generator.
### T2 breaking subtly-wrong LLM geometry code (16:45)
**Pool:** 240 sampled programs (24 per task × 5 tasks × {8B, 32B}, temperature 0.8). **205 are correct on both random
and degeneracy-biased inputs**; only **7 are subtly wrong** (pass ≥95% of random instances, fail some degenerate ones:
32B segments ×2, 8B polygon area ×5). Degenerate-only bugs are **rare** in LLM geometry code at these sizes. Most
failures are gross ones that random testing catches.
**Breaking the 7 subtle programs (50 inputs each):**
| strategy | broken |
|---|---|
| random instances | 2/7 |
| **degeneracy-biased random (no LLM)** | **6/7** |
| LLM generator, problem only | **0/7** |
| LLM generator, sees the buggy code | 5/7 |
- **The cheap structured (non-LLM) baseline wins.** An LLM that doesn't see the code never finds these bugs (its
  "tricky" generators produce generic inputs). Seeing the code lets the 8B target the bug (0 → 5/7, unlike PoC #2's
  non-thinking result, where code didn't help).
- **Verdict for T2 as a project:** too few natural targets (7/240) for statistics. It would need injected bugs
  (mutation of correct programs at degenerate predicates) to scale. Keep it as a sub-result of the G2 project:
  "degenerate-only bugs are rare; when present, structured degeneracy fuzzing beats LLM test generation".

### 17:30 batch: scale and model-family checks
**T1 CO metamorphic at Qwen3-32B (≤2 repairs):**
| arm | mean consistency (8B → 32B) | notes |
|---|---|---|
| direct | 0.00 → **0.00** | never optimal in any cell, any variant |
| heuristic | 0.22 → 0.31 | even optimal base answers break under a variant 25–100% of the time |
| solver | 0.22 → **0.50** | **knapsack 20/40 and colouring: 1.00 consistent and 100% optimal on every variant**; TSP solver still 0 feasible; scheduling 0.33 feasible |
- **The only invariant paradigm is a correct solver model**: when the 32B writes a working CP-SAT model, every
  variant is optimal (consistency 1.00). LLM heuristics stay non-invariant (TSP-12: identity optimal 1.00, but
  translate drops to 0.67), and direct answers never are.
- At 32B the routing/scheduling solver arm is still the bottleneck (TSP solver 0 feasible here, vs. 0.83 in CO1 with
  repair; different prompts per variant).
**G2 with a second model family, Llama-3.1-8B-Instruct:**
- Direct: accuracy **0.12** (Qwen3-8B 0.22), consistency **0.00** on every task. Same conclusion across families.
- Code: accuracy 0.81 (Qwen 0.97). Hull/area/closest pair ~invariant (0.95–1.00), **point-in-polygon 0.00 consistent**
  (identity 0.40, 1e9 offset 0.00), segments 0.45. Cross-variant: 82/100 programs correct on all variants; 11/20 pip
  programs crash.
- **G2's headline generalises across model families:** direct answers are never invariant; code is invariant except
  for the numerically fragile predicates (point-in-polygon, segment intersection).

### PoC A state-tracking control (18:30; environment restates the state each turn), Qwen3-8B
| game | thinking off: no state → **with state** | thinking on: no state → **with state** |
|---|---|---|
| guess N=1000 | 14/15 solved, consistent 0.73 → **15/15, 1.00** (8.5 guesses; optimal ≤10) | 15/15, 0.84 → **15/15, 1.00** |
| guess N=10^6 | 12/15, consistent 0.71, 27.6 guesses → **15/15, 1.00, 19.3** (optimal ≤20) | 10/15, 0.55 → **15/15, 1.00, 18.7** |
| Mastermind | 0/30, consistent 0.10 → **0/30, 0.10** | 8/30, 0.26 → **10/30, 0.31** (10.7 guesses vs ≤5) |
- **A clean decomposition.** Number-guessing failures were **pure state tracking**. Given the current interval, the
  8B plays optimal binary search at every N with 100% consistent guesses. **Mastermind failures are deduction, not
  memory.** Restating the full feedback history barely helps (consistency 0.10 → 0.10 without thinking, 0.26 → 0.31
  with thinking). The model can't infer which codes remain possible.
- This is exactly the open angle the novelty scan named (split the excess-guess gap into state tracking vs.
  strategy/inference), now answered for one family. Next: does scale (32B) fix Mastermind deduction?
- 32B with state summary, thinking OFF (19:30): number guessing optimal at every N (N=10^6: 15/15, 19.1 guesses,
  100% consistent). **Mastermind 0/30 solved, consistency 0.08**, the same as 8B. **Scale alone does not fix
  non-thinking Mastermind deduction.** (32B thinking ON is running.)
- **32B + thinking + state summary, Mastermind (22:30):** **15/30 solved** (8B thinking + state 10/30; any model
  without thinking 0/30). Mean 8.3 guesses when solved (5 games in ≤5, Knuth's bound), but **only 29% of guesses are
  consistent with the feedback**, and 30% of turns are unparseable or truncated at 8k tokens. Thinking plus scale
  partially unlock deduction, but even the best configuration mostly guesses codes that the feedback already rules
  out. **Topic A summary:** binary search = a state-tracking problem (solved by restating state, at any size);
  Mastermind = a deduction problem (needs thinking; improves with scale; still far from consistent).

## G2-deep: from diagnosis to SOLUTIONS (user request, 2026-10-09)
**Pairwise cross-variant agreement** (a softer metric than all-8-identical): direct answers agree only 0.00–0.50
(yes/no point-in-polygon ≈ chance 0.35–0.50; hull 0.14–0.35; area/segments/closest pair 0.00–0.22). Thinking makes it
*worse* (0.00–0.35). Code is 0.97–1.00 except pip (0.05–0.80) and segments (0.78–1.00).
**Offline solution arms (no new generations):**
- **S3 metamorphic voting for direct answers** (majority of the normalised answers over the 7 equivalent variants):
  identity accuracy 8B 0.20 → **0.34**, 32B 0.21 → **0.33**, Llama 0.09 → 0.11, 8B-canon 0.31 → 0.34. It helps (+60–70%
  relative for Qwen) but stays far below code (0.8–0.97). Invariance can be bought at inference time only partially.
- **S2 canonicalising the input given to code** (min x = min y = 0 before execution): **no effect** (0.96 → 0.96;
  32B 0.89 → 0.89; Llama 0.82 → 0.83). Programs written from a normal-looking instance have no offset bug. The
  huge-coordinate damage happens at *generation time*, so the fix must canonicalise the **prompt** (S2b, running).
**Running (GPU):** S1 metamorphic self-repair (label-free) vs. oracle-feedback repair vs. none, 8B + 32B, with
fresh-instance generalisation; S4 exact predicates supplied in the prompt (8B + 32B); S2b canonicalised prompt (8B);
code-mode rerun with stored programs (float-usage mechanism).
### G2-deep results, 8B (14:30)
- **S1 metamorphic self-repair: no gain at 8B** (all variants correct 0.97 → 0.97; fresh instances 0.97 → 0.96).
  Oracle-feedback repair: also 0.97. The base programs are already 97% right, and the rare pip failures are mostly
  *consistently* wrong (invariant-but-wrong), which a metamorphic check can't see; repair rarely triggers (0.05–0.07
  rounds/program). MR repair needs targets that are non-invariant. (32B results pending; its base rate is lower.)
- **S4 exact primitives in the prompt: the best fix.** Correct on all 8 variants **98/100** (baseline 96; robustness
  hint 84). **Point-in-polygon 20/20** (baseline 16/20, hint 4/20). Supplying trusted predicates works; *telling* the
  model to be robust backfires.
- **Mechanism of the 1e9 effect (8B code per variant, programs stored):** for pip, programs written from the 1e9
  prompt use floating point only 11% of the time (normal prompts 80–100%), and they are wrong 42%. Float programs are
  97% correct, integer-only ones 53%. **Huge coordinates push the model off the standard (float ray-casting) idiom
  onto hand-rolled integer logic with bugs**, the same failure the T3 hint causes. Unifying claim: *perturbations that
  push a model off its well-practised idiom (huge numbers, robustness instructions) cause bugs; supplying the idiom
  (S4) fixes them.*
### G2-deep results, 32B + S2b (15:30)
- **S1 metamorphic self-repair at 32B: small, real gain.** All 8 variants correct 0.89 → **0.93** (label-free MR feedback)
  = 0.93 with oracle feedback; fresh instances 0.87 → 0.91 (oracle 0.90); acc_fresh 0.956 → 0.972. All gain is pip
  (0.55 → 0.70 base; 0.40 → 0.60 fresh). **Label-free MR feedback matches ground-truth feedback**, so the metamorphic
  check carries as much information as labels here. Repair triggers rarely (0.12 rounds/program). Contrast with 8B
  (0.97, no headroom): MR repair pays off only where the base has non-invariant bugs.
- **S4 exact primitives at 32B: mixed.** 84/100 correct on all variants (baseline 89). It fixes exactly the targeted
  tasks (pip 12 → **20/20**, segs 17 → **20/20**) but breaks unrelated ones: hull 20 → 8 (logic 4, degen_only 6),
  close 20 → 16 (4 crashes). Inspection: (a) **tool-induced over-engineering**: with `on_segment` in context the model
  adds a spurious "remove collinear points on hull edges" pass after a correct monotone chain, which drops real
  vertices; (b) **format neglect**: the long predicate block pushes the stdin spec out of focus and the program reads
  the `n` line as a point (crash) or mis-indexes. 8B didn't show this (hull 18, close 20). Follow-up running
  (queue_s4b.sh, 32B): task-matched predicates only (S4b) × restating the stdin format after the block (S4c).
- **S2b canonicalised prompt (8B code; instance translated to min x = min y = 0 in prompt and execution):**
  'big' variant pip 11 → **18/20**, hull 15 → **20/20**; consistency pip 0.35 → 0.65, hull 0.75 → 1.00; overall
  non-degenerate acc 0.959 → 0.979. **Confirms the mechanism**: pip-big float use 2/20 → 18/20 once the 1e9 numbers are
  hidden. (S2 = canonicalising execution alone did nothing, so the damage is at generation time.) One regression,
  area2-mirror 20 → 14: all 6 failures are a single n=14 instance family whose program has the typo
  `x1*y2 - x1*y2` (a sporadic slip, not a mechanism). Caveat: S2b removes the 'big' variant by construction, so
  it's a preprocessing fix that applies only to translation-invariant tasks (true for all five).
- **Solution scoreboard (all variants correct, /100):** 8B base 96, hint 84, S1 97, S4 **98**; 32B base 89, S1 93,
  S4 84 (pip/segs 20/20 but hull/close broken). Story: *supplying the idiom works when it's scoped; a generic
  toolbox can distract a larger model.*
### S4b/S4c ablation, 32B (15:36): the toolbox has to be scoped
| 32B arm (all 8 variants correct, /100) | total | hull | close | pip | segs |
|---|---|---|---|---|---|
| baseline code | 89 | 20 | 20 | 12 | 17 |
| S4 all predicates | 84 | 8 | 16 | 20 | 20 |
| S4c all predicates + format restated after the block | 98 | 18 | 20 | 20 | 20 |
| **S4b task-matched predicates only** | **100** | 20 | 20 | 20 | 20 |
| S4b + S4c | 100 | 20 | 20 | 20 | 20 |
- Mechanism confirmed by counting: with all predicates, **20/20 hull programs call `on_segment`** (baseline 0/20, task-matched
  0/20), and **all 12 failing hull programs** do; this is the spurious "remove collinear points" pass. Restating the
  format fixes the close crashes (format neglect) and reduces the over-use (14/20, failures 2).
- Takeaway for the project: *what to give the model* matters more than *how hard to tell it*. Scoped exact primitives
  give 100/100 at 32B, up from 89 baseline and 84 with the unscoped toolbox, while a "be robust" instruction lowers
  accuracy. That's a clean diagnosis-and-fix story (distractor-tool effect ≈ the "irrelevant context" literature,
  e.g. GSM-IC). **8B task-matched: 100/100** too (baseline 96, all predicates 98).
### Ops (16:30)
- Killed an orphaned `run_graphs.py --model_tag gr8b_nothink` (PID 318305; up 32 h, pointed at the dead :8000 server,
  produced no output). B (graph encodings) stays deprioritised (GrAlgoBench covers it), so it won't be rerun.
- Queued queue_s4seeds.sh: does task-matched > all-predicates > baseline survive sampling? T=0.7 × 3 seeds × 3 arms,
  8B (:8025) and 32B-AWQ (:8026) lanes.
### S4 under sampling (T=0.7, 3 seeds, 17:10): the scoped-toolbox result holds
All 8 variants correct, % of 100 programs, mean over 3 seeds; paired cluster bootstrap over the 100 instances.
| arm | 8B | 32B | hull 8B/32B | area2 | pip | segs | close |
|---|---|---|---|---|---|---|---|
| baseline | 88.7 | 84.3 | 78/88 | 92/93 | 77/60 | 97/80 | 100/100 |
| all predicates | 91.3 | 80.3 | **58/62** | 100/**60** | 100/98 | 98/100 | 100/**82** |
| **task-matched** | **96.0** | **96.7** | 98/93 | 82/95 | 100/97 | 100/100 | 100/98 |
- task-matched − baseline: **8B +7.3 pts [+2.7, +12.0]; 32B +12.3 [+7.3, +17.3]**. Task-matched − all: 8B +4.7
  [−0.3, +9.7]; **32B +16.3 [+11.3, +21.3]**. All − baseline: 8B +2.7 [−3.0, +8.0]; 32B −4.0 [−11.3, +3.3].
- The distractor effect replicates and spreads. Unscoped predicates fix pip/segs but damage hull at both sizes (8B
  78 → 58, 32B 88 → 62), plus area2 (93 → 60) and close (100 → 82) at 32B. `on_segment` is called in 49/60 (8B) and 57/60
  (32B) hull programs, including **23/23 failing 32B hull programs**. Under sampling, 8B is hurt as well, which the
  greedy run had hidden.
- Noise check: for area2, the task-matched prompt equals the baseline (no predicates), yet 8B scores 82 vs 92 (big_only
  8 vs 4; float `abs(s)/2` at 1e9). So **per-task cells carry about ±10 pts of sampling noise at n=60**. Use the pooled
  numbers and CIs, not single cells. The 1e9 float issue on area2 is the remaining failure mode, and S2b canonicalisation
  addresses it.
### CO scoped API snippet: the geometry S4b idea carried over to CO (17:25)
Solver arm + 2 repair rounds; cells = feasible / within 1% of optimum, 6 instances × sizes pooled (84 per row).
| arm | knapsack | TSP | colouring | scheduling | **all** | crashes |
|---|---|---|---|---|---|---|
| 8B, no doc | .88/.88 | 0/0 | .83/.56 | 0/0 | .43/.37 | 46 |
| 8B, full cheat sheet | 1/1 | 0/0 | 1/.06 | .11/0 | .52/.30 | 40 |
| **8B, scoped snippet** | 1/1 | 0/0 | .83/.83 | **.61/.61** | **.60/.60** | 34 |
| 32B, no doc | 1/1 | .83/.38 | .94/.94 | .44/.33 | .82/.67 | 11 |
| 32B, full cheat sheet | 1/1 | 1/1 | .94/.89 | .56/.50 | .89/.87 | 9 |
| **32B, scoped snippet** | 1/1 | .92/.92 | **1/1** | **.72/.72** | **.92/.92** | 5 |
- **Scoped beats full on quality at both sizes** (within 1%: 8B .30 → .60, 32B .87 → .92). The full sheet's main
  failure at 8B is the one already noted: colouring becomes feasible but drops the minimisation (.06 optimal). The
  scoped snippet restores it (.83) and unlocks scheduling (0 → .61). Same shape as geometry: *scope the toolbox*.
  (Single greedy run, n=84; per-problem cells are 18–24 instances, so differences of about 0.1 are noise.)
- **Limit: 8B TSP is still 0/24 even with the 12-line routing recipe in the prompt.** Probe with stderr (9 programs):
  the model passes the Python function instead of the registered callback index
  (`SetArcCostEvaluatorOfAllVehicles(transit_callback)`), and invents
  `routing_enums_pb2.RoutingSearchParameters`. Neither the doc nor 2 rounds of stderr repair fix it: **the API prior
  overrides the in-context recipe**. Remaining 32B scheduling failures at n=40 (5/6), and 8B ones, are
  `m.Add(makespan >= load[q] for q in ...)`, a generator passed to `Add` (CP-SAT has no batch Add). This is a
  consistent misconception, not a slip.
- Project framing: "a solver-API prior that resists in-context correction" is a sharp, testable sub-question.
  Candidate fixes: a verified wrapper (`solve_tsp(D)` / `add_all(m, cons)`), or AST-level lint+rewrite of known
  misuse patterns before execution. Both are cheap to test next.
### Running (17:40): misconception shim for solver code
poc/api_shim.py is a prelude that makes OR-Tools tolerant of the observed misuse and logs each use: `Add(<generator>)` → add
each one; `SetArcCostEvaluatorOfAllVehicles(<function>)` → register it first; invented
`routing_enums_pb2.RoutingSearchParameters()` → `DefaultRoutingSearchParameters()`. Unit-tested: both probe failure
patterns now run (sched optimum 9, TSP tour found). run_co.py `--shim` also re-runs the round-0 program without the shim
(status0_noshim/feas0_noshim) for attribution, and now stores `code`, `err` and `shim_used`. Queue: queue_shim.sh (8B
scoped+shim, 8B no-doc+shim, 32B scoped+shim).
### ⚠️ Harness bug found (17:55): CP-SAT thread crashes in the sandbox; CO solver numbers to be re-measured
- While attributing the shim, 14 of the 32B round-0 programs "failed only with the shim". Reproduced serially: the same
  final programs randomly die with `Resource temporarily unavailable` / `cannot allocate memory for thread-local data`
  **with or without the shim**. Cause: CP-SAT starts one worker per core (64), and glibc's per-thread malloc arenas
  (64 MB of address space each) exceed the sandbox RLIMIT_AS (4 GB). FIX: sandbox env `MALLOC_ARENA_MAX=2` → 0 thread
  errors on re-run; the remaining failures are genuine (`x[j][var]` indexing, invented `SetMaximizeTotalCost`, NameErrors).
- Impact: every OR-Tools solver-arm number so far (CO1, T1 cometa, doc/doctask tables) contains random crashes. Those
  wasted repair rounds and probably **under-state solver arms**, mostly scheduling and colouring, which use CP-SAT
  (routing/TSP is single-threaded, so its failures are real). Shim attribution (round-0 noshim vs shim) is
  contaminated too. Heuristic/direct arms are unaffected.
- Provisional shim results (contaminated, kept for the record): 8B scoped+shim .69 within 1% (scoped .60; crashes
  34 → 7; sched .61 → .89, colour .83 → 1.00). 8B no-doc+shim .35 (no gain: without the doc the model makes *different*
  misuses, e.g. `SetArcCostEvaluatorOfTransitCallback`, wrong RoutingModel ctor). 32B scoped+shim .93 (shim never fired).
- **8B TSP is still ~0 with scoped doc + shim, and this one is real:** 19/24 programs now RUN (the shim fixed the
  invented params class) but print `tour + [tour[0]]` (n+1 cities: the "return to start" convention). They also
  register the cost callback but never set it as arc cost, which yields arbitrary tours. Two more misconceptions
  sit behind the first; fixing one exposes the next (error cascade).
- Re-run queued: queue_co_v2.sh, solver arm × {no doc, full doc, scoped doc, scoped+shim, shim} × {8B, 32B}, tags *_v2.
### CO solver arms, CLEAN re-run after the sandbox fix (18:10): supersedes the doc/doctask/shim tables above
Solver arm + 2 repair rounds; feasible / within 1%; 84 instances; 0 thread errors in every run.
| arm | 8B knap | 8B TSP | 8B colour | 8B sched | **8B all** | crashes | **32B all** | 32B TSP |
|---|---|---|---|---|---|---|---|---|
| no doc | .88/.88 | 0/0 | 1/.72 | 0/0 | .46/.40 | 42 | .92/.80 | .75/.33 |
| full cheat sheet | 1/1 | 0/0 | 1/**.06** | 0/0 | .50/.30 | 42 | **1.00/1.00** | 1/1 |
| **scoped snippet** | 1/1 | 0/0 | 1/1 | **1/1** | **.71/.71** | 24 | .98/.98 | .92/.92 |
| shim only | .88/.88 | 0/0 | 1/.72 | .06/.06 | .48/.42 | 41 | .89/.70 | .75/.08 |
| scoped + shim | 1/1 | .12/.04 | 1/1 | 1/1 | **.75/.73** | **4** | 1.00/1.00 | 1/1 |
- **8B: the scoped snippet is the lever** (within 1%: .30 full sheet / .40 no doc → **.71**). The full sheet makes colouring
  feasible but drops the minimisation (.06), and leaves scheduling at 0. The scoped snippet takes both to 1.00.
- **32B: any API doc saturates** (full 1.00, scoped .98). **RETRACT** the earlier "scoped beats full at 32B" (.87 vs .92):
  that was the thread-crash artifact. The doc mainly fixes 32B TSP *quality* (no doc: feasible .75 but only .33 near-optimal;
  the doc's GLS + time-limit recipe gives 1.00).
- **Shim = a cheaper substitute for repair, not a new capability.** Round-0 success with the scoped doc: 42 → **60**/84 with
  the shim (same programs; it fired add_iter 18, params_alias 24, register_cb 4). Crashes 24 → 4, repair rounds/instance
  .79 → .55, but the final within-1% gain is small (.71 → .73) because 2 repair rounds fix most of the same errors. Without the
  doc it does nothing (the misuses differ). At 32B it never fires.
- **8B TSP stays ~0 in every arm, a robust negative.** After the shim, programs run but append the start city (n+1 entries)
  and/or never set the registered callback as arc cost. Neither the doc nor stderr repair fixes it.
- **Noise estimate:** "shim only" has the same prompt as "no doc" (the shim never fires at 32B), yet 32B TSP near-optimal
  is .33 vs .08 and overall .80 vs .70. So **single-run per-problem cells carry about ±0.1–0.25 of noise**; quote pooled rows.
- Earlier CO1/T1 solver-arm numbers (before 17:55) also had random thread crashes. The qualitative CO1 claims (direct collapses
  with size; 8B solver API misuse; 32B better) still hold in the clean rows. T1 solver consistency should be re-measured
  before any write-up.
### T1 solver arm, clean re-run (18:25)
Mean consistency (all variants feasible + same normalised objective): **8B 0.22 → 0.28, 32B 0.50 → 0.61**. Largest change:
32B scheduling feasible .33 → **1.00** (consistent .67). That cell was mostly thread crashes. Knapsack/colour unchanged
(32B 1.00). Conclusions unchanged in direction (32B solver code is the most invariant arm). **But solver-TSP is 0 feasible
at both sizes in T1, while CO1 solver-TSP on the SAME instances is .75–1.0** (after 2 repair rounds). Suspect: T1's repair
feedback says "missing or INFEASIBLE" while CO1 says "INFEASIBLE (… wrong format/length)". The round-0 programs print
n+1 cities (return to start), and only the explicit "length" hint lets the model fix that. Testing (queue_t1fb.sh: 32B,
TSP, detailed vs vague feedback). If confirmed: feedback specificity is itself a finding, and T1 TSP solver cells must use
the detailed wording.
- **Confirmed (18:33): repair-feedback wording decides solver-TSP.** 32B, T1 TSP, same instances and code path; only the repair
  message differs. Vague "missing or INFEASIBLE": feasible **0.00 / 0.00** (n=12/20). Detailed "INFEASIBLE (… wrong
  format/length)": **0.93 / 0.60**. The model can't diagnose its n+1-city output (return to start) without the word "length".
  So *repair feedback specificity* is a first-class variable, and every repair comparison must hold it fixed (CO1 used
  the detailed wording; T1 now has `--fb_detail`).
- Even when feasible, solver-TSP without a time-limited metaheuristic is **not invariant** (consistency 0.00; optimal .37/.17).
  Default routing first-solution heuristics depend on labels/coordinates. "Uses an exact solver" ≠ invariant unless it
  actually proves optimality. That's a nice nuance for the T1 story.
### PoC A solutions for Mastermind deduction (queued 18:45)
- Reference from an offline harness test: a **uniformly random player** has guess consistency **0.08**. Non-thinking 8B/32B
  (0.10/0.08) are therefore at chance: no deduction at all.
- New arms in run_games.py: **S-A1 `--verify K`**: an inconsistent guess is rejected (not counted) with a concrete
  counter-example ("your earlier guess X got B1 W2, but if the secret were Y it would have got B0 W1"), up to K times
  per turn. **S-A3 `--code`**: the model writes one codebreaker program (stdin = history, stdout = next guess) that the
  env runs each turn (the code-vs-direct theme of G2/CO, carried into an interactive setting). Offline check with a
  reference "first consistent code" program: solves 5/5 in 4–6 guesses.
- queue_mmsol.sh: 8B {code, code+think, sp+verify3, think+sp+verify3}; 32B {code, code+think, sp+verify3}; 30 games each.
### PoC A Mastermind solutions: results (22:35)
30 games each; "consistent" = share of counted guesses consistent with all prior feedback (random player 0.08).
| config | solved | guesses when solved | solved in ≤5 | consistent |
|---|---|---|---|---|
| 8B / 32B no-think + state (baseline) | 0 / 0 | – | 0 / 0 | .10 / .08 |
| 8B think + state (baseline) | 10 | 10.7 | 1 | .31 |
| 32B think + state (best baseline) | 15 | 8.3 | 5 | .29 |
| **S-A1 verifier, no-think + state** 8B / 32B | 0 / 2 | – | 0 / 2 | .10 / .10 (32–37 rejections/game) |
| **S-A1 verifier, 8B think + state** | **17** | **5.4** | **10** | .45 (14 rejections/game) |
| **S-A3 code policy, no-think** 8B / 32B | 8 / **19** | 5.5 / **5.2** | 2 / **12** | .69 / .84 |
| S-A3 code policy + think (8k budget) | 1 / 2 | – | – | – (29/28 of 30 produced no code: truncated) |
- **Code-as-policy is the strongest fix:** 32B non-thinking writes a codebreaker program that solves 19/30 in 5.2 guesses
  (12 within Knuth's bound of 5). The same model playing directly solves 0/30, and with thinking 15/30 in 8.3. Every
  failure is a program crash or invalid output (32B 10/30: NameError/KeyError/IndexError, 1 timeout; 8B 18/30), never bad
  play. So the "code beats direct" theme from G2/CO carries over to interactive deduction. Program repair is queued.
- **The verifier only helps a model that can deduce.** Without thinking, counter-examples change nothing (consistency
  stays at chance 0.10 even after 3 rejections/turn, ~35 rejections/game). With thinking, 8B goes 10 → **17/30** and
  10.7 → **5.4 guesses**, beating the 32B thinking baseline, at ~14 rejected proposals/game (the hidden cost).
- Harness note: code+think at 8k tokens truncates (thinking eats the budget): 29/30 games produced no program. Rerun at 20k.
- Queued queue_mmsol2.sh: code + repair (2 repairs/game) for 8B/32B, and code + think at a 20k budget.
- **Ops bug found and fixed (22:40): the vLLM server inherited the GPU-pick lock fd** (start_server_retry.sh does
  `exec 9>lock; flock 9`, and start_server.sh started the server in the background without `9>&-`). Every server held
  the lock for its whole life, so **the second lane of every two-lane queue waited until the first lane's server
  exited**. Example: the 32B Mastermind lane waited 18:35 → 22:12. Results were unaffected (only wall-clock). Fix:
  `9>&-` on the server launch, and pick failures are now logged in gpu_choice.log. (Also: `sed -i` on this CIFS mount
  can't rename its temp file and **deleted both scripts**. They were recreated from known contents. Never use `sed -i` on
  /NAS; write with python/Write instead.)
### PoC A Mastermind, code-policy follow-ups (22:57): near-optimal play via code
| config | solved | guesses when solved | ≤5 | consistent | crashes | repairs/game |
|---|---|---|---|---|---|---|
| 32B code, no think | 19 | 5.2 | 12 | .84 | 10 | – |
| **32B code + 2 repairs** | **27** | 5.4 | 14 | .86 | 2 | .47 |
| **32B code + think (20k) + repairs** | **30/30** | **4.5** | **29** | 1.00 | 0 | .07 |
| 8B code, no think / + repairs | 8 / 8 | 5.5 / 5.4 | 2 / 3 | .69 / .32 | 18 / 11 | – / 1.23 |
| **8B code + think (20k) + repairs** | **20** | **4.7** | **19** | .46 | 0 | .03 |
- **32B thinking + code is effectively optimal:** 30/30 games, mean 4.5 guesses, 29 within Knuth's worst-case bound of 5. The same model
  playing directly with thinking: 15/30, 8.3. Only 5/30 programs mention minimax/Knuth. Most implement "filter to consistent
  codes + a good pick", which already gives ~4.5 on average. The deduction the model can't do in-context, it can *program*.
- **Repair helps 32B (19 → 27) but not 8B (8 → 8):** 8B's repaired programs stop crashing but play badly.
- **8B thinking + code: 20/30 in 4.7 guesses.** All 10 failures are the same bug class: the program's candidate filter goes
  empty (feedback computed wrong) and it falls back to a constant guess (`AAAA` ×10). Repair never triggers because the output
  is valid. An env-side "repeated guess = invalid → repair" rule would likely rescue these.
- Earlier 8k-budget code+think runs were budget artifacts (29/30 no program). Thinking needs about 20k tokens for a program.
- **Topic A, final story:** binary search fails from *state tracking* (fixed by restating state). Mastermind fails from *deduction*
  (restating doesn't help; at-chance without thinking). Fixes, ranked: **code-as-policy + thinking (30/30, 4.5)** > code +
  repair (27/30) > counter-example verifier + thinking (17/30, 5.4; useless without thinking) > thinking alone (15/30, 8.3).
### PoC D NL→solver on zebra puzzles (started 23:05)
poc/run_zebra.py: logic-grid puzzles generated from a hidden solution until UNIQUE (CP-SAT solution limit 2), redundant clues
pruned. Cells 3x3, 4x3, 4x4, 5x4, 5x5, 6x5 (search space 216 → 1.9e14; 5–22 clues), 8 puzzles each. Arms: direct (JSON grid)
vs code (any library, ≤60 s, up to 2 repairs with LABEL-FREE feedback: crash / bad output / which clue numbers the grid
violates). Thinking off (4k) and on (20k), 8B and 32B. Scored as exact grid + cell accuracy, with tokens for cost.
- Harness fix before the real run: 8B programs `print(dict)` (single quotes). The strict JSON parser scored them as bad_output
  even after 2 repairs, because the model never switched to json.dumps. The parser now also accepts Python literals
  (format isn't the construct under test). The first 3 minutes were discarded and the run restarted on the same servers.
- (Lock fix verified: 8B and 32B servers started 46 s apart, in parallel.)
### PoC D zebra, first results (00:35): exact-grid accuracy, 8 puzzles per cell
| model / arm | 3x3 | 4x3 | 4x4 | 5x4 | 5x5 | 6x5 | **all** | tokens |
|---|---|---|---|---|---|---|---|---|
| 8B direct, no think | 4 | 1 | 0 | 0 | 0 | 0 | .10 | 0.9k |
| **8B code, no think** | 7 | 6 | 8 | 4 | 2 | 0 | **.56** | 3.0k |
| 32B direct, no think | 5 | 3 | 2 | 1 | 0 | 0 | .23 | 2.3k |
| 32B code, no think | 7 | 5 | 8 | 1 | 0 | 0 | .44 | 3.4k |
| **32B direct, think** | 8 | 8 | 8 | 7 | 6 | 2 | **.81** | 7.3k |
| 32B code, think | 8 | 7 | 5 | 3 | 1 | 1 | .52 | 20.1k |
- **Crossover found, and it's reversed by thinking.** Without thinking, code beats direct at both sizes (8B .56 vs .10; 32B .44 vs
  .23). Direct collapses beyond 3x3 while code holds to 4x4. **With thinking, 32B direct beats code (.81 vs .52) at about a third of
  the tokens.** Thinking-mode direct degrades only at 6x5 (2/8).
- **Why code loses: OR-Tools expression misuse, not modelling.** 32B code failures are almost all runtime errors (think 21/48,
  no-think 16/48). They come from `|` on literals, `if` on a BoundedLinearExpression, indexing a list by an IntVar, and invented
  `AddAbs`/`BoolVar`, the same misconception family as in CO. Only 1 (think) / 5 (no think) programs ran and gave a wrong grid.
  8B code fails differently: itertools brute force times out from 5x4 up (tle 9) — modelling-scale.
- Harness bug: the 8B think run died at 29/96 on a context overflow (the repair history carried 20k tokens of thinking).
  Fixed: thinking is stripped from repair history and chat errors are caught. Rerunning.
- Queued (queue_zebra3.sh): scoped CP-SAT snippet for code (the CO S4b fix) for 8B/32B × think on/off; 8B think rerun; 32B think
  code rerun under the history fix (fair baseline for the doc arm). Hypothesis: with the API fixed, code+think ≥ direct+think
  at 5x5/6x5, where direct degrades.
### PoC D zebra with the scoped CP-SAT snippet (01:50): the crossover moves again
| model / arm | 3x3 | 4x3 | 4x4 | 5x4 | 5x5 | 6x5 | **all** | tokens |
|---|---|---|---|---|---|---|---|---|
| 32B direct, think | 8 | 8 | 8 | 7 | 6 | 2 | .81 | 7.3k |
| 32B code, think (history fix) | 7 | 6 | 6 | 3 | 3 | 3 | .58 | 17.8k |
| **32B code + snippet, think** | 8 | 8 | 8 | 8 | 8 | 8 | **1.00** | 7.4k |
| **32B code + snippet, no think** | 8 | 7 | 8 | 7 | 5 | 5 | **.83** | **1.9k** |
| 8B direct, think (rerun) | 8 | 8 | 8 | 7 | 5 | 5 | .85 | 7.1k |
| 8B code, think | 7 | 6 | 3 | 3 | 1 | 1 | .44 | 21.6k |
| 8B code + snippet, think | 6 | 7 | 4 | 5 | 7 | 5 | .71 | 12.6k |
| 8B code + snippet, no think | 6 | 5 | 2 | 2 | 3 | 2 | .42 | 2.4k |
- **With the API fixed, 32B code + thinking is perfect: 48/48, including every 6x5 puzzle, at the same token cost as direct thinking
  (7.4k vs 7.3k).** Direct thinking degrades with size (6x5: 2/8). Without thinking, the scoped snippet takes 32B code from .44 to
  **.83 at 1.9k tokens**, matching direct+thinking (.81) at a quarter of the tokens. The 32B "thinking beats solvers" result was
  entirely an API-misuse artifact: runtime errors 15–21/48 → 0/48.
- **8B can't exploit the solver even with the snippet** (think .71 < direct think .85; no think .42 < plain itertools code .56).
  Without thinking it still misuses CP-SAT (re 18/48). With thinking, 11/48 runs hit the 20k budget before writing code (finish=length).
  This matches CO (8B TSP never fixed by docs): the API prior resists in-context correction at 8B.
- Remaining 32B no-think failures (8 bad_output) are genuine modelling errors (empty output / "No solution found" = an
  over-constrained model / wrong JSON keys).
- **Topic D story:** "When does NL→solver help?" depends on (i) whether the model can drive the solver API (fixable by a scoped
  snippet at 32B, not at 8B), (ii) thinking (direct+think is strong but degrades with search-space size), (iii) size: with a working
  API, code is size-invariant (32B 6x5: 8/8 vs direct-think 2/8). Uncorrected, the comparison inverts: solvers look worse than
  thinking purely because of API misuse. That's a measurement trap worth a section in the paper.
### Running (01:55): generalisation + robustness of the headline fixes (queue_xfam.sh)
- Cross-family: Llama-3.1-8B-Instruct on zebra (direct / code / code+snippet) and geometry (baseline exists: 82/100; + all
  predicates; + task-matched predicates). Does "scoped toolbox" transfer beyond Qwen3?
- Robustness: 32B zebra 5x5/6x5 at T=0.7 × 2 seeds, direct+think vs code+snippet+think (greedy: 14/16 vs 16/16 on these cells).
- run_zebra.py: added --temperature/--seed; the puzzle cache is rewritten only when puzzles are added (concurrent runs read it).
### Generalisation + robustness (02:45)
- **Geometry scoped-toolbox effect replicates on Llama-3.1-8B:** baseline 82 → all predicates **63** → task-matched **94**/100.
  Same mechanism, stronger: with all predicates, hull drops to **0/20** (Qwen 32B: 8) and segs to 7/20. Task-matched: pip 6 → 20,
  segs 20, close 20, hull 14. "Scope the toolbox" is not a Qwen quirk.
- **32B zebra headline is robust under sampling** (T=0.7, 2 seeds, 5x5+6x5, 16 puzzles per seed): direct+think **10/16, 13/16**
  (6 and 3 runs truncated at 20k tokens) vs code+snippet+think **15/16, 16/16** at fewer tokens (9.9k/8.8k vs 13.8k/11.9k).
- **Llama-3.1-8B can't do zebra at all** (0/48 in every arm). Direct: 46/48 runs hit the 4k limit without an answer (long
  unfinished derivations). Code: programs print "No solution found" (over-constrained models) or uninitialised-looking garbage
  values. The snippet doesn't help (like Qwen 8B). A lower bound on capability; the template is fine (the same server gives 82/100 on geometry).

## Cross-topic synthesis (02:50): what is worth doing, with evidence
1. **G2 geometry: invariance failures + fixes (strongest, complete).** Direct answers aren't invariant (0% consistent); code is
   but breaks on perturbations that push the model off its idiom (1e9 → no float → integer bugs; robustness hint hurts).
   Fixes: **task-matched exact predicates 100/100 (8B, 32B, greedy), 96–97 sampled (+7/+12 pts, CI excludes 0); Llama 94**. An
   unscoped toolbox *hurts* (distractor: on_segment over-use, 23/23 failing hull programs). Canonicalised prompt fixes the
   1e9 class. Label-free MR self-repair = oracle repair at 32B.
2. **D NL→solver on zebra (complete, sharp).** No thinking: code ≫ direct. With thinking: direct > code, **but only because of API
   misuse**. With a scoped CP-SAT snippet, 32B code+think = **48/48** (robust: 31/32 sampled) vs direct+think .81 (23/32 sampled,
   degrades with size). 8B/Llama can't drive the solver even with docs. Measurement trap + fix.
3. **CO1/T1 combinatorial optimisation (complete).** Direct collapses with size; solver code needs the API. Scoped snippet: 8B
   .40 → .71 near-optimal (the full cheat sheet *hurts*: .30). The misconception shim replaces repair rounds. Repair-feedback wording
   alone decides solver-TSP (0.00 vs 0.93). Solver ≠ invariant unless optimality is proved.
4. **A interactive strategy (complete).** Binary search = state tracking (restating the state fixes it). Mastermind = deduction
   (at chance without thinking). **Code-as-policy + think: 30/30 in 4.5 guesses (Knuth-level)** vs direct+think 15/30, 8.3. The
   counter-example verifier only helps with thinking (8B 10 → 17/30).
5. #6 checkers, F hints, #2 anchoring: smaller, earlier PoCs (see above), usable as side sections.
**Common thread for a paper:** *LLMs fail at algorithmic tasks less for lack of reasoning than through tool/representation
mismatch. Scoped tools, code-as-policy and specific feedback fix them, while generic toolboxes or vague feedback hurt.*
Caveat: 2 models (+Llama spot checks), small n per cell (pooled CIs where given), and Qwen3 thinking budgets matter (≥20k
tokens for code+think).
### S-A3 behavioural checks on 8B code policy (03:00)
- `--no_repeat` (a repeated guess triggers a program repair): 8B code+think **20 → 23/30**. No gain without thinking (8 → 7).
  **The check gets gamed:** in all 7 remaining failures the repaired program no longer repeats, but falls back to *lexicographic
  enumeration of unplayed codes* (AAAA, AAAB, AAAC, …). It satisfies the check without fixing the broken deduction (a Goodhart
  effect on the repair signal).
- Running: `--consistent_check` (a guess the feedback rules out triggers a repair with a concrete counter-example). Offline it
  catches the enumeration fallback (stub program: solved in 8 vs 15 failed).
- **Result (03:18): the consistency check works and isn't gamed. 8B code+think 20 → 28/30, 4.6 guesses, 26 within Knuth's ≤5**
  (no_repeat alone 23/30; 32B ceiling 30/30). Consistency .46 → .81, repairs/game .57. The 2 remaining failures used up the
  2-repair budget and fell back to `AAAA`. Without thinking it barely moves (8 → 9/30): 8B's no-think programs crash or hard-code
  `AAAA` and can't be repaired into a working deduction.
- Lesson for repair design: **check the behaviour you care about** (consistency with the evidence), not a proxy (no repeats).
  A proxy check gets satisfied by the cheapest change (enumeration), while the semantic check plus a concrete counter-example
  pushes the model to fix the deduction. Same pattern as T1/CO: specific feedback (format/length, counter-example) beats vague.
## Model-scale sweep (10:10): Qwen3 1.7B / 8B / 14B / 32B-AWQ on every headline fix
| metric | 1.7B | 8B | 14B | 32B |
|---|---|---|---|---|
| **Geometry** all-variants-correct /100: base / all predicates / **task-matched** | 62 / 57 / **72** | 96 / 98 / **100** | 79 / 80 / **100** | 89 / 84 / **100** |
| **CO** solver within 1%: no doc / full sheet / **scoped snippet** | .01 / .05 / **.13** | .40 / .30 / **.71** | .64 / .79 / **1.00** | .80 / 1.00 / .98 |
| **Zebra** no think: direct / code / code+snippet | 0 / 0 / 0 | .10 / .56 / .42 | .25 / .54 / .60 | .23 / .44 / **.83** |
| **Zebra** think: direct / code / **code+snippet** (6x5 in brackets) | .58 (0) / .40 (0) / .06 (0) | .85 (5) / .44 (1) / .71 (5) | **.94 (6)** / .73 (3) / .85 (6) | .81 (2) / .58 (3) / **1.00 (8)** |
| **Mastermind** solved /30: code+repair ; code+think(+consistency check) | 0 ; 8 | 8 ; 28 | 25 ; 25 | 27 ; 30 |
- **Task-matched predicates are the best geometry arm at every size** (+10 at 1.7B, +4/+21/+11 at 8B/14B/32B over baseline). Reaching 100 needs ≥8B.
  The unscoped toolbox is ≤ baseline at 1.7B and 32B (distractor effect), roughly neutral at 8B/14B.
- **Scoped solver snippet ≥ full cheat sheet at 1.7B–14B** (14B: .79 → **1.00**). At 32B both saturate. The snippet's *relative* value peaks
  in the middle (8B/14B): too small and the model can't write the solver (1.7B .13), too big and any doc works.
- **Zebra: a capability threshold for "NL→solver with thinking"**: code+snippet+think goes .06 → .71 → .85 → **1.00**, while direct+think is
  .58 → .85 → .94 → .81 and **never solves 6x5 reliably** (0/2/6… vs code 8/8 at 32B). At 1.7B the snippet *hurts* (code .40 → .06): it pushes the
  model onto an API it can't drive (20 runtime errors, 13 context overflows).
- **14B zebra no-think + snippet = .60 with a non-monotone curve (3x3 0/8 but 6x5 8/8).** Real bug class: programs test
  `if status != cp_model.FEASIBLE: print("No solution found")`. CP-SAT returns OPTIMAL when the search completes (small puzzles), so correct
  models print "no solution", and the repair loop never fixes it because the model edits constraints, not the status check. A one-line
  doc/shim fix (`st in (OPTIMAL, FEASIBLE)`) is the obvious next arm. Another API misconception that resists repair.
- **Mastermind code policy scales smoothly** (code+repair 0 → 8 → 25 → 27; with think 8 → 28 → 25 → 30). 14B think+check (25) is not above 14B
  no-think, so thinking matters most at 8B.
- **Overall shape:** the fixes help most at mid sizes (8B–14B). The smallest model lacks the base skill, and the largest saturates or only needs them on the
  hardest cells (zebra 6x5, Mastermind ≤5). That's a clean "who benefits from tool scaffolding" curve for the paper.
- **Status-check line confirmed (10:13).** Adding one sentence to the snippet ("a solved model returns OPTIMAL; test `st in (OPTIMAL,
  FEASIBLE)`") moves zebra code+snippet, **no thinking**: **14B .60 → .96** (3x3 0/8 → 8/8) and **32B .83 → .94** (the 32B "No solution found"
  bad_outputs were the same misconception). Without thinking, 14B code+snippet+status (.96, ~2k tokens) now beats every
  direct+thinking arm (≤.94 at ~7k tokens). One API fact the model can't learn from repair feedback, stated once in the prompt, is
  worth more than thinking here.
### 14B robustness under sampling (11:35; T=0.7, 2 seeds) + status line at 8B
- **Geometry 14B: task-matched predicates 99 / 98 vs baseline 82 / 82** (greedy 100 vs 79). Robust, +16.5 pts.
- **Zebra 14B, code+snippet+status, no think, all cells: .85 / .81** (greedy .96) at ~2k tokens. On the hardest cells (5x5+6x5, 16 puzzles per seed):
  code no-think 12/16, 12/16; **direct+think 13/16, 12/16 at ~11k tokens**; code+snippet+think 12/16, 12/16 at 12–15k. **Correction:** at 14B the
  sampled advantage of code is **cost, not accuracy** (≈ same accuracy at 1/5 of the tokens). The greedy ".96 beats every think arm" was
  partly a lucky draw. At 32B the accuracy gap on 6x5 remains (8/8 code vs 2/8 direct greedy; 16/16 vs 11/16 sampled).
- **The status line doesn't help 8B** (no think .42 → .46, think .71 → .62; within noise). 8B's failures are runtime misuse (10–18) and
  thinking-budget truncation (11–16 runs hit 20k without code), not the status check. Again: the API fact matters only once
  the model can otherwise write the model (≥14B).
### PoC F hints with a 14B student (13:05): the tutor–student gap curve
pass@1 overall (and on problems the student fails alone):
| student (tutor) | L0 none | L1 | L3 | placebo | full solution (leak-adjusted) |
|---|---|---|---|---|---|
| 1.7B (32B) | .22 (.05) | .29 (.16) | **.32 (.24)** | .15 (.08) | .40 (.24) |
| 8B (32B) | .47 (.08) | .46 (.08) | .45 (.07) | .45 (.09) | .62 (.48) |
| 14B (32B) | .53 (.06) | .53 (.14) | .50 (.14) | .52 (**.16**) | .75 (**.43**) |
| 14B (8B) | .50 (.09) | .51 (.17) | .49 (.14) | .50 (**.14**) | .75 (.43) |
- **Hints help only the weakest student.** For 14B (like 8B), hint levels don't beat no-hint overall. The apparent gain on "problems failed alone"
  (.06 → .14) is fully matched by the **placebo** (.14–.16), so it's resampling/regression to the mean, not hint content. The placebo control is
  essential: without it, this would be reported as a +8–10 pt hint effect.
- Full solutions: 14B pass@1 .75, but leakage-adjusted .43 is *below* no-hint .53. Strong students copy. **The tutoring topic's main claim: hint
  usefulness decreases with student strength, gone by 8B**. The big tutor–student gap (32B→1.7B) is the only regime with real gains.
### Fifth scale point: Qwen2.5-72B-Instruct (no thinking mode; TP4 at 0.6/GPU) (13:27)
| metric | 1.7B | 8B | 14B | 32B | **72B (Qwen2.5)** |
|---|---|---|---|---|---|
| Geometry base / all predicates / task-matched | 62/57/72 | 96/98/100 | 79/80/100 | 89/84/100 | **77/79/100** |
| CO within-1% no doc / full / scoped | .01/.05/.13 | .40/.30/.71 | .64/.79/1.00 | .80/1.00/.98 | **.67/.93/.99** |
| Zebra no-think direct / code / code+snippet(+status) | 0/0/0 | .10/.56/.42 | .25/.54/.96* | .23/.44/.94* | **.04/.02/.42*** |
| Mastermind code + repair (/30) | 0 | 8 | 25 | 27 | **30 (5.5 guesses)** |
(* with the status line)
- **Task-matched predicates reach 100 at 72B too** (base 77): the geometry fix holds from 8B to 72B across two model generations.
- **CO: any doc ≈ saturates at 72B like 32B**, and the scoped snippet stays ≥ the full sheet.
- **Zebra without thinking is hard even at 72B** (direct .04). Code without the snippet fails on CP-SAT misuse (29/48 runtime errors, mostly
  `OnlyEnforceIf`/boolean use of BoundedLinearExpressions). The snippet+status lifts it to .42 but not to the Qwen3 14B/32B level (.94–.96).
  The non-reasoning Qwen2.5 generation is worse at modelling logic puzzles than the Qwen3 hybrid-reasoning models even with thinking off.
  Scale alone doesn't buy NL→solver competence.
- Mastermind code policy: 30/30 at 72B. Writing a deduction program is easy for large models; deducing in-context is not.
### CO scoped snippet under sampling (13:52; T=0.7, 3 seeds, 84 instances, paired cluster bootstrap)
| within 1% of optimum | no doc | full cheat sheet | **scoped snippet** | scoped − full | scoped − none |
|---|---|---|---|---|---|
| 8B | .29 (.27/.26/.32) | .33 (.31/.35/.33) | **.71** (.71/.71/.70) | **+.38 [+.28, +.48]** | +.43 [+.33, +.51] |
| 14B | .62 (.61/.57/.67) | .80 (.85/.76/.80) | **.97** (.99/.98/.95) | **+.17 [+.11, +.23]** | +.36 [+.28, +.43] |
- **The CO headline is robust:** the scoped snippet beats the full cheat sheet at both sizes with CIs far from 0, and is remarkably stable across seeds
  (8B .70–.71). The full sheet barely helps 8B (+.04, CI spans 0) but does help 14B (+.19). The *scoping* adds +.38/+.17 on top.
### Mastermind headline replicates (14:32; same 30 secrets, 3 sampling-seed sets)
| config | rep0 | rep1 | rep2 | mean solved | guesses when solved |
|---|---|---|---|---|---|
| **32B code + think** | 30 | 30 | 28 | **29.3/30** | 4.5–4.7 (27–29 games ≤5) |
| **8B code + think + consistency check** | 28 | 27 | 26 | **27.0/30** | 4.6 |
| 32B code + repair, no think | 27 | 20 | 24 | 23.7/30 | 4.8–5.4 |
| (reference: 32B direct + think + state, single run) | 15 | – | – | 15/30 | 8.3 |
- Both thinking headlines replicate tightly (±1–2 games). The no-think code number is noisier (20–27). Quote 23.7 ± 3.5, not 27.
- With this, **every headline result in the project has a sampled replicate or CI**: geometry (seeds + CI), zebra (2 seeds), CO (3 seeds + CI),
  Mastermind (3 replicates), hints (placebo-controlled).
### Running (14:40): S4d toolbox dose-response (why do unscoped tools hurt?)
poc/geo_distractors.py + run_geo_cross.py `--distract K --distract_kind related|unrelated`. Every prompt gets the task-matched
helpers plus K extra *correct* helpers (dependencies auto-included, order shuffled, never one that solves the task outright). K = 0, 2, 4, 8
geometry helpers (orient, on_segment, segments_intersect, point_in_polygon, dist2, bbox, collinear, polar_sort, is_convex, polygon_area2,
convex_hull, closest_pair_sq) vs a control of 8 *unrelated* helpers (gcd, is_prime, fib, reverse_words, lower_bound, lcs_len). Distractor
helpers were unit-tested. 8B / 14B / 32B, T=0.7, 2 seeds. Rows record which distractors the program calls.
Hypothesis: harm grows with K for *related* helpers (temptation to misuse) but not for unrelated ones (prompt length alone).
### S4d toolbox dose-response: results (14:55)
All-variants-correct /100, mean of 2 seeds (T=0.7); "used" = share of programs calling ≥1 distractor (comments stripped).
| model | K=0 | K=2 related | K=4 related | K=8 related | 6 unrelated (control) |
|---|---|---|---|---|---|
| 8B | 98.0 | 87.0 (used .59) | 81.0 (.69) | **74.5** (.81) | 91.0 (.01) |
| 14B | 84.5 | 83.0 (.48) | 73.5 (.46) | 75.0 (.48) | 77.5 (.00) |
| 32B | 95.5 | 83.5 (.36) | 76.0 (.39) | **75.5** (.55) | 91.0 (.00) |
- **Monotone dose-response for related helpers:** each pair of extra correct geometry helpers costs ~5–12 pts, −23.5 (8B) / −20 (32B) / −9.5 (14B) at K=8.
  Seeds agree within ±3.
- **It's relevance, not length:** 6 unrelated helpers (gcd, fib, …; the whole pool, ≈ same prompt length as K=4–6) cost only −7 / −7 / −4.5 and are almost
  never called (≤.01). Related ones are called by 36–81% of programs.
- **Mechanism, the hull collapse again:** at K=8, hull drops to 2/20 (8B) and 4/20 (32B). Programs build Graham-scan variants around `polar_sort` / `collinear`
  / `on_segment` and get the collinear/duplicate cases wrong. 85% (8B) / 71% (32B) of failing programs call a distractor (though so do many passing ones,
  so a call is necessary-ish, not sufficient).
- Caveat on 14B: its K=0 here (84.5) is below the earlier task-matched arm (98.5). The only differences are the toolbox header wording ("helper functions;
  copy the ones you use" vs "exact integer predicates; copy them unchanged") and shuffled order. 11/20 segs programs call `segments_intersect` with 8
  scalars instead of 4 points. So **14B is wording-sensitive in interface use**. 8B/32B K=0 match their earlier arms (98 vs 96–97; 95.5 vs 96.7).
  Within-experiment comparisons are unaffected.
- **For the geometry paper:** a clean causal story. Irrelevant-but-plausible tools hurt in proportion to their number, because models use them. Equally long
  irrelevant text doesn't. Scope the toolbox to the task.
### S4d mitigation by wording (15:05): "use only if needed" doesn't undo the harm
| model | K=0 should / may | K=8 related, should | K=8 related, **may ("most are NOT needed")** |
|---|---|---|---|
| 8B | 98.0 / 96.5 | 74.5 (used .81) | 71.5 (used **.29**) |
| 14B | 84.5 / 86.5 | 75.0 (.48) | 79.5 (.30) |
| 32B | 95.5 / 93.5 | 75.5 (.55) | 80.5 (.35) |
- The cautious header cuts distractor *use* by 40–65%, but accuracy barely recovers (8B −3, 14B +4.5, 32B +5 vs "should"; still 15–24 pts below K=0).
  **Harm without use:** in 8B "may", 22/33 failures call no distractor. Those programs still add a spurious "remove collinear points from the hull" pass
  and similar degenerate-case code. **Related helpers prime degenerate-case over-engineering even when not called.** This is the same failure as the T3
  "be robust" hint, which hurt for the same reason.
- 14B's wording sensitivity at K=0 isn't explained by "should" vs "may" (84.5 vs 86.5). It's the header/interface framing vs the original
  "predicates" block (98.5); not pursued further.
- **Practical conclusion: you can't instruct the harm away. Remove irrelevant tools** (the task-matched arm), which is what the dose-response predicts.
### Distractor effect generalises to NL→solver (15:31): zebra code+snippet+status, no think, + K unneeded CP-SAT API lines (T=0.7, 2 seeds)
| model | K=0 | K=4 | K=8 | programs using any extra API |
|---|---|---|---|---|
| 32B | **.93** (.94/.92) | .90 (.85/.94) | **.74** (.71/.77) | .01 / .03 / .04 |
| 14B | .81 (.81/.81) | .81 | .78 (.79/.77) | .00 / .01 / .02 |
- **32B loses 19 pts with 8 unneeded API lines, while almost never calling them (4%).** It's the same harm-without-use as geometry under the "may"
  header. Failure mix at K=8: ok-but-wrong grids 2 → 12 (cell acc .44, i.e. mis-modelled clues), plus `AddAbsEquality` arity errors 1 → 4 (the extra
  `AddMaxEquality/AddMinEquality` lines seem to blur the `AddAbsEquality(target, expr)` signature). The errors concentrate on large puzzles (5x4–6x5).
- 14B is barely affected (−3), the same model-dependence as geometry, where 14B's dose-response was the flattest.
- **The theme now holds across two topics:** irrelevant-but-plausible tool documentation degrades LLM-written programs (geometry helpers; solver API lines),
  mostly *without being used*. Scoping is the remedy, and auto-scoping is being tested now.
### S5 auto-scope (15:45): the model picks its own helpers from the K=8 pool (catalog of one-line docs → only the chosen ones in full)
| model | all 8 given (dis8) | **auto-scope** | oracle task-matched (dis0) | gap closed | picks/program | precision / recall vs needed |
|---|---|---|---|---|---|---|
| 8B | 74.5 | **80.0** (80/80) | 98.0 | 23% | 1.1 | .57 / .44 |
| 14B | 75.0 | **83.5** (87/80) | 84.5 | 89% | 2.6 | .42 / .88 |
| 32B | 75.5 | **85.0** (84/86) | 95.5 | 48% | 1.1 | .60 / .55 |
- **A deployable but partial solution:** self-scoping recovers +5.5 / +8.5 / +9.5 pts with no oracle. Selection is the bottleneck. 8B and 32B pick ~1 helper
  and miss needed ones (recall .44–.55), while 14B over-picks (2.6, precision .42). Next: retrieval-style scoping (embed task ↔ helper docs) or
  "pick then verify"; a better selector should close the remaining gap.

### Related-work check for the toolbox/distractor theme (15:45)
- **Irrelevant context hurts reasoning:** GSM-IC (Shi et al. 2023); arXiv 2505.18761 (EMNLP'25): accuracy falls ~power-law with distractor count (math word problems).
- **Too many tools in agents (function-calling):** RAG-MCP (retrieve tools before the LLM sees the catalog); ToolRet (2503.01763, tool-retrieval benchmark);
  "How Many Tools Should an LLM Agent See?" (Meta, 2605.24660: adaptive short lists beat fixed K=5, 93.1% vs 87.1%); ToolChoiceConfusion/CMTF (2606.06284:
  expose a minimal causal tool frontier, ~1 tool/step, ~90% fewer tokens); "tool-use tax" (2605.00136: tools don't beat CoT under semantic distractors);
  tool-irrelevance bias (2604.11322: ~20% spurious invocation when all tools are irrelevant); canary tools (2608.04719).
- **Docs for code generation:** Jain et al. 2024 (2407.09726): documentation augmentation helps rare APIs (+9 pts) but irrelevant retrieved docs cut
  frequent-API accuracy by 39 pts; fix = retrieve only when needed.
- **Logic puzzles:** ZebraLogic (Lin et al., ICML'25): "curse of complexity", accuracy collapses beyond ~10^7 search space even for large/reasoning models;
  they try Best-of-N/backtracking/self-verification, *not* solver code with an API fix. Logic-LM / SatLM / LINC use solvers but don't study API misuse.
- **Geometry code robustness:** general studies (e.g. 2503.20197: >90% of LLM-code robustness gaps are missing condition checks; 3D-geometry coding
  benchmark 2603.30038). Nothing found on computational-geometry degeneracies × supplied predicates.
- **What looks new in ours (not exhaustive):** (1) *code-level* tools (helper functions copied into LLM-written programs), not function-calling;
  (2) **harm without invocation**: related helpers prime degenerate-case over-engineering, and "not needed" instructions cut use but not harm; prior agent work
  measures wrong selection/spurious calls; (3) a controlled dose-response with a length-matched unrelated control; (4) the same effect in two domains
  (geometry predicates, solver-API docs); (5) the API-misuse confound that makes solvers look worse than thinking on ZebraLogic-style puzzles.
### S5b/S5c better self-scoping? No (15:46). Precision, not recall, is the bottleneck
| model | pick list | pointwise yes/no | plan-first | (all 8 given / no helpers sampled / oracle) |
|---|---|---|---|---|
| 8B | 80.0 (prec .57, rec .44) | 82.0 (.37/.39) | 78.5 (.54/**.78**) | 74.5 / 88.7 / 98.0 |
| 14B | 83.5 (.42/.88) | 74.5 (.50/.63) | 79.5 (.52/.85) | 75.0 / 82.0 / 84.5 |
| 32B | 85.0 (.60/.55) | 79.5 (.48/.45) | 73.0 (.52/.74) | 75.5 / 84.3 / 95.5 |
- Plan-first raises *recall* of needed helpers (.74–.85) but accuracy falls (32B 85 → 73), because it also pulls in more plausible extras.
- **Pooled over all self-scoping runs: when the model's pick contains no unneeded helper, accuracy ≈ oracle (8B .90, 32B .93, 14B .81); when it contains ≥1,
  accuracy drops to .68 / .60 / .78.** The dose-response again: each admitted distractor costs, and precision (not recall) decides success.
- Honest bottom line: LLM self-scoping ≈ giving no helpers at all (80–85 vs 82–89). Helpers pay off only when correctly scoped.
  A deployable fix must be precision-oriented. Testing next, offline and label-free: **select among candidate programs (no helpers / self-scoped
  variants / all helpers) by metamorphic consistency on the given instance** (poc/mr_select.py; programs already stored, CPU only).
### S6 label-free selection by metamorphic consistency (16:00, offline CPU, stored programs): **a deployable fix that needs no tools**
mr_select.py: run each candidate program on the metamorphic copies of the given instance (translate/rot90/mirror/permute/scale/1e9). Keep
the consistent ones, majority-vote the identity output, pick a program with that output. Scored on all 8 variants incl. degenerate (unseen by the check).
| model | best single arm | MR-select over {no helpers, 3 self-scoped, all 8} | **MR-select over 3 samples with NO helpers** | oracle-any | task-matched oracle |
|---|---|---|---|---|---|
| 8B | 89 / 85 | 95 / 91 | **98** (singles 89/85/92) | 97–100 | 96–98 |
| 14B | 87 / 82 | 93 / 89 | 88 (2 samples; 9 with no consistent candidate) | 91–99 | 98.5* |
| 32B | 92 / 86 | 92 / 86 | **97** (singles 92/81/80) | 98–99 | 96.7 |
- **Key control:** the gain comes from *sampling several programs and filtering by metamorphic consistency*, not from tools. Three tool-free samples +
  MR-vote reach 97–98, matching the oracle task-matched predicates, with no oracle and no labels (cost: 3 generations + 21 executions).
- **Caveat: consistent ≠ correct.** With 2 candidates the tie-break order matters (base-first 94–96 vs self-scoped-first 87–88), because some
  wrong programs are perfectly invariant (degenerate-case bugs the MR check can't see; same limit as S1). More samples help (3 > 2).
- **Revised geometry solution menu:** (a) task known → give exactly the needed exact predicates (96–100); (b) task unknown/no oracle → sample k≈3 programs,
  filter by metamorphic consistency, vote (97–98 at 8B/32B). (c) Don't hand over a broad toolbox, and don't rely on the model to scope it (≈ no helpers).
(*14B oracle = original predicate-header arm; its toolbox-header K=0 was 84.5.)
### S6 k-curve + ablation (16:40): sample k tool-free programs → metamorphic filter → vote
All-variants-correct /100 (seed-1 instance set). Single-sample mean in brackets.
| model | singles (mean) | k=1 | k=2 | **k=3** | k=4 | k=5 | plain vote, no MR filter (k=3 / k=5) |
|---|---|---|---|---|---|---|---|
| 1.7B | 65/59/57/56/60 (59) | 65 | 72 | 73 | 72 | 72 | 70 / 71 |
| 8B | 89/85/92/92/87 (89) | 89 | 95 | **98** | 99 | 99 | 94 / 94 |
| 14B | 82/82/84/81/81 (82) | 82 | 88 | 89 | 92 | 92 | 89 / 92 |
| 32B | 92/81/80/82/80 (83) | 92 | 94 | **97** | 98 | 98 | 96 / 96 |
- **k=3 captures most of the gain** (8B +9 over the mean single program, 32B +14, 14B +7, 1.7B +14); k=4–5 adds ≤3.
- **The metamorphic filter adds over plain self-consistency voting** at 8B (98/99 vs 94) and 32B (97/98 vs 96), ties at 14B, and helps a little at 1.7B
  (73 vs 70). Filtering out programs that break under translation/rotation/1e9 removes the "consistently wrong under perturbation" class that
  voting on one input can't see.
- 8B and 32B reach 98–99 with no tools, labels or hand-picking, i.e. the hand-picked task-matched predicates (96–100) at k=3–4 generations.
### S6 for CO: best-of-3 with label-free verification (feasible + best objective), offline over the 3 sampled seeds (16:42)
| within 1% | no doc: single → best-of-3 | full sheet: single → best-of-3 | scoped snippet: single → best-of-3 |
|---|---|---|---|
| 8B | .29 → **.43** | .33 → .39 | .71 → .71 |
| 14B | .62 → **.87** | .80 → **.99** | .97 → 1.00 |
- Sampling + verify helps a lot at 14B (full sheet + best-of-3 = .99 ≈ scoped snippet) but **can't replace the snippet at 8B** (.43 vs .71): when every
  sample misuses the API the same way (8B TSP 0/24 in all seeds), there's nothing to select. Verification needs *diversity of correct attempts*.
### S6 for zebra: verified best-of-k without the snippet (17:41); clue-satisfaction is an exact label-free check (unique solutions)
| model (code, no think, no snippet) | singles | best-of-k, k=1..5 | 5x5+6x5 solved at k=5 | vs code+snippet+status (single sample) |
|---|---|---|---|---|
| 8B | .38–.52 | .38 .56 .60 .65 **.69** | 1/16 | .46 (greedy; 8B can't use the snippet) |
| 14B | .50–.54 | .50 .62 .67 .71 **.71** | 3/16 | **.81–.96** |
| 32B | .40–.48 | .44 .54 .60 .65 **.65** | 2/16 | **.93** (sampled) |
- **Sampling + exact verification can't replace the API snippet at 14B/32B:** 5 samples reach .65–.71 vs .81–.96 from one sample with the snippet, and the
  large puzzles stay unsolved (2–3/16 vs 12–16/16). All samples share the same API misconceptions (status check, expression misuse), so there's little
  diversity to select from. Same limit as CO at 8B.
- **At 8B, sampling beats the snippet** (.69 vs .46): 8B can't drive CP-SAT anyway, and its brute-force programs vary enough for selection to help on small puzzles.
- **Solution menu, refined across topics:** sample-and-verify works when attempts fail *independently* (geometry degeneracy bugs, 14B CO). Stated
  facts (scoped snippet / status line) are needed when failures are *systematic* (shared API misconceptions). The two are complementary, not substitutes.
### Complementarity confirmed (18:19): snippet+status AND verified sampling on zebra (no think)
| model | snippet, single samples | **snippet + best-of-k (k=1..5)** | 5x5+6x5 at k=5 | (no snippet, best-of-5) |
|---|---|---|---|---|
| 8B | .38–.46 | .46 .67 .75 .77 **.81** | 10/16 | .69 (1/16) |
| 14B | .81–.88 | .85 .98 **1.00** 1.00 1.00 | **16/16** | .71 (3/16) |
| 32B | .85–.94 | .94 .98 **1.00** 1.00 1.00 | **16/16** | .65 (2/16) |
- **The two fixes stack: 14B and 32B solve every puzzle (48/48, incl. all 6x5) at k=3, without thinking**, at ~2k tokens per sample. Compare direct+thinking
  .75–.81 at ~11k tokens. The snippet removes the *shared* misconceptions, and the leftover failures are independent, so verified sampling clears them.
  Even 8B gets to .81 (10/16 on the largest).
- **Unified recipe across topics:** (1) state the facts the model systematically gets wrong (scoped tools / API snippet / status line), with no irrelevant
  extras; (2) sample a few programs and keep the one that passes a label-free check (metamorphic consistency in geometry, clue satisfaction in zebra,
  feasibility + objective in CO). Geometry k=3: 97–98; zebra k=3: 1.00; CO 14B: .99–1.00.
### Cross-family check of verified sampling: Llama-3.1-8B geometry, tool-free, T=0.7 (18:40)
- Single samples are much worse than greedy for Llama: 53/51/57/48/46 (mean 51; 22–29 crashes per 100) vs greedy 82.
- MR-select over k samples: k=1 53, k=2 69, **k=3 74**, k=5 77. Plain vote k=3: 63. **The metamorphic filter adds +11 over plain voting**, and k=3 adds +23 over the
  mean single sample, but it **doesn't reach Llama's own greedy (82) or task-matched predicates (94).**
- So the sampling half of the recipe transfers in *relative* terms (big gains over single samples, filter > vote), but its absolute value depends on the
  sampler: at T=0.7 Llama's samples are too degraded. Qwen3 tolerates T=0.7 (singles 82–89). A lower temperature (or greedy + a few samples) would be the
  fair Llama setting; not run. For a model-agnostic recipe, prefer **scoped tools first** (Llama 94) and treat sampling as the add-on.
- **Llama at T=0.3 (19:34):** singles 73/66/75/71/69 (mean 71; still 13–21 crashes). MR-select k=1 73, k=2 77, **k=3 81**, k=5 83; plain vote k=3 81.
  Lower temperature helps (k=3: 74 → 81), but verified sampling only *matches* Llama's greedy single program (82). The MR filter adds nothing over voting at
  T=0.3. **For Llama, verified sampling doesn't beat greedy; scoped tools do (94).** The sampling fix is model-dependent (strong for Qwen3, where single
  samples are already good and failures independent; weak for Llama, whose crashes are frequent and correlated). **Final recipe ordering: scoped tools first,
  then verified sampling where samples are good.**
- **Llama T=0.3 (19:36), the fair setting:** singles 73/66/75/71/69 (mean 71; still 13–21 crashes per 100). MR-select k=1 73, k=2 77, k=3 81, **k=5 83**;
  plain vote identical (73/76/81/83). Sampling at a sane temperature roughly **matches Llama's greedy (82)**, but the metamorphic filter adds nothing over voting
  here, and it stays well below task-matched predicates (94). Llama's failures are crashes/format bugs shared across samples (systematic), not independent
  degeneracy bugs, so the "facts first, then sample" ordering of the recipe matters most for Llama. **Cross-family conclusion: scoped tools transfer (82 → 94);
  verified sampling transfers only weakly.**
### ⚠️ Ops incident (20:31): vLLM port clash between two Claude sessions working in this repo
- Session sj-c4 (queue_heldout.sh) and session sj-f2 (queue_llamastd.sh, Llama-3.1-8B + `--stdlib`) both started vLLM on **port 8088**. Both binds succeeded
  and start_server.sh's /health check passed against the other server, so **from ~20:30:26 to ~20:31:40 requests to :8088 were split between Llama-3.1-8B and
  Qwen3-8B.** Contaminated: the first held-out 8B outputs (moved to results/contaminated_port8088/) and **geoxllama8b_std* (99/100 and 86–94 look
  Qwen-like; must be re-run on a free port before use)**. sj-f2 was notified. sj-c4 now uses ports 8100+. Lesson: check the port is *unanswered* before
  starting (`ss` isn't installed here, so ss-based guards silently pass).
### Running (20:37): HELD-OUT geometry tasks (designed after all findings): convex (yes/no, collinear vertices allowed) and tri (points strictly inside a triangle)
run_geo.py tasks `convex`, `tri` (exact oracles; all 7 metamorphic variants preserve the answer, verified; degen = doubled coords + collinear vertex / point
on an edge + duplicate). Arms: no helpers (3 seeds → MR-select), task-matched (orient), all 4 original predicates, K=8 related distractors. 8B/14B/32B,
T=0.7, n=80 programs per run, `--stdlib` (models otherwise import shapely, which isn't installed; the environment fact is stated for every arm).
Question: do "scoped tools > all tools", the distractor harm, and verified sampling hold on tasks we didn't tune on?
### ⚠️ Port clash (20:30): Llama stdlib run contaminated, re-running
- Llama crash diagnosis (valid, CPU re-execution of stored programs): **all 29 crashes in the Llama T=0.3 runs are `import shapely`** (not installed in the sandbox;
  the prompt never said which libraries exist). Third-party imports across all stored geometry programs: Qwen3 1.3% (146/11,100), Qwen2.5-72B 6.7%, Llama 15%.
  The earlier Llama numbers were partly a harness/prompt artifact. run_geo_cross.py `--stdlib` now states "only the Python standard library is available".
- The first `--stdlib` run (queue_llamastd.sh, port 8088) is **INVALID**: a peer session's Qwen3-8B server bound the same port 20:30:26–20:31:40 (vLLM uses
  SO_REUSEPORT, so both binds succeed, and start_server.sh's health check passes against the other server), splitting requests between Llama and Qwen.
  Its numbers (99/100 greedy, 86–94 sampled) are discarded. Re-run: queue_llamastd2.sh, port 8091, port-free check + /v1/models identity check. Port
  convention agreed: this session 8040–8099, peer session (sj-c4) 8100+. Only overlap found in gpu_choice.log today: 8088 at 20:30.
- TODO: add a port-in-use guard to the shared poc/start_server.sh, once no start_server.sh is executing (the peer's is running now).
- **Caveat on the Llama verified-sampling entries (18:40, 19:34; sj-c4):** session sj-f2 found that Llama's sampled-run crashes were `import shapely`
  (not installed), an environment artifact. The conclusion "verified sampling doesn't beat greedy for Llama" is therefore **provisional**, pending sj-f2's
  clean `--stdlib` rerun (queue_llamastd2.sh, port 8091). Port split agreed: sj-f2 8040–8099, sj-c4 8100+.
### HELD-OUT geometry tasks (convex, tri): results (20:50). Correct on all 8 variants, % of 80 programs (mean over seeds)
| model | no helpers (3 seeds) | orient only (our pre-set "needed") | all 4 original predicates | +8 related distractors | **MR-select k=3** (plain vote) |
|---|---|---|---|---|---|
| 8B | 47% | 48% | **60%** | 39% | **56%** (48%) |
| 14B | 77% | 81% | **89%** | **27%** | **86%** (86%) |
| 32B | 77.5% | 64% | **92.5%** | 71% | **92.5%** (90%) |
- **Replicates:** (1) **distractor harm** (+8 related helpers: −8 / **−50** / −6.5 pts vs no helpers). 14B collapses because programs *call toolbox helpers
  without copying their definitions* (NameError: orient/collinear, 21–22/40 convex programs) and mishandle tri's edge points (degen_only 22–24/40).
  (2) **Verified sampling**: MR-select k=3 adds +9 / +9 / +15 pts over the mean single program, and the metamorphic filter beats plain voting at 8B (+8) and 32B (+2.5).
- **Doesn't replicate as pre-specified, and that's informative:** our pre-set "needed" helper for both tasks was the low-level `orient` (the solving
  helpers is_convex / point_in_polygon were deliberately withheld). Orient alone gives ~0 gain, and *hurts* 32B on tri (64%: programs assume a CCW triangle,
  `o1>0 and o2>0 and o3>0`, and fail the mirror variant, 12–13 transform_only). The **4-predicate block helps a lot** (tri: 32B 40/40, 14B 37/40) because it
  contains point_in_polygon, which encapsulates exactly the hard part (exact boundary handling). Reconciles with the original tasks, where the task-matched
  set for pip/segs *also* contained the encapsulating predicate.
- **Refined claim:** the helpful tool is the one that **encapsulates the task's degenerate-case logic**. A low-level primitive alone doesn't help and
  can mislead (sign conventions). Unrelated or merely related helpers hurt. "Scope" = supply the encapsulating predicate, not just related primitives.
### ✅ Clean Llama re-run with the environment fact (20:45; port 8091, model identity verified): SUPERSEDES the 18:40 / 19:34 Llama entries (sj-c4) and the contaminated 8088 run
| Llama-3.1-8B geometry (/100 all-variants-correct) | no "stdlib" line | **"only the standard library is available"** |
|---|---|---|
| greedy, no helpers | 83 (14 crashes = `import shapely`) | **99** (0 crashes) |
| greedy, task-matched predicates | 94 | 80 (hull: 17 crashes = gift-wrapping loops that time out) |
| T=0.3 samples, 5 seeds | 66–75 (13–21 crashes) | 89–94 (0–1 crashes) |
| MR-select k=3 / k=5 (plain vote) | 81 / 83 (81 / 83) | **96 / 98** (95 / 97) |
- **Llama's geometry "weakness" was an environment mismatch:** it reaches for `shapely`, which the sandbox lacks. Stating the one environment fact takes greedy from 83 to
  **99**, and verified sampling then works as for Qwen (k=5: 98). The contaminated 8088 run happened to give almost the same numbers (99 / 86–94).
- **Correction to the cross-family conclusion:** the task-matched predicates' earlier Llama gain (82 → 94) mostly came from *displacing shapely*, not from exactness. With
  the stdlib fact, adding `orient` actually *hurts* Llama's hull (99 → 80): it abandons the familiar monotone chain for a hand-rolled gift-wrapping loop
  that hangs. Same "off-idiom" mechanism as the 1e9 / robustness-hint effects.
- **The recipe, sharpened:** (1) state the facts the model gets wrong (environment: available libraries; API contracts: status, callbacks), and keep the tool
  surface minimal. Helpers are a means, not the goal, and can push a model off its idiom. (2) Then verified sampling. sj-c4's "verified sampling doesn't beat greedy
  for Llama" was an artifact of the shapely crashes.
- Harness note: all earlier geometry runs lacked the stdlib line (third-party imports: Qwen3 1.3%, Qwen2.5-72B 6.7%, Llama 15%). Qwen3 conclusions are barely
  affected. Use `--stdlib` in any final experiments.
### ⚠️ Confound audit (21:00): non-stdlib imports in "no helpers" geometry baselines (prompted by sj-f2's Llama/shapely finding)
Programs importing shapely/numpy/scipy/sympy all fail (not installed). Count per 100 baseline programs: **14B 13–20 (greedy 20), 72B 20**, 8B 3–5, 32B 0–3,
1.7B 0–3, Llama 11–24. Arms *with* a helper block contain zero such imports, and so do the dis*/disU* distractor runs.
- **Consequence:** the "task-matched predicates vs no helpers" gain is inflated by displacing shapely, heavily at 14B (79 → 100 greedy) and 72B (77 → 100),
  slightly at 8B. 32B's gain (89 → 100; pip/segs logic bugs) is mostly real. The distractor dose-response (all arms have a toolbox) and the held-out runs
  (--stdlib everywhere) are unaffected. The MR-select k-curves partly benefit from filtering crashed shapely programs.
- Re-measuring now with `--stdlib` on both base and task-matched (queue_qstd.sh: 8B/14B/32B, greedy + 3 seeds). The size-sweep geometry row and the
  "+7 to +17 pts" headline must be replaced by the stdlib numbers.
- **Correction (21:00) to "Qwen3 barely affected":** the pooled 1.3% hid the arms that matter. Verified (with sj-c4's audit) on the *no-helper* baselines, unavailable-library
  imports are: 14B greedy **20/100** (sampled s1 14), 72B **20/100**, 8B 0–5, 32B 0, 1.7B 0; task-matched arms 0. So the task-matched-predicate gain is partly
  *displacement of shapely* at 14B (79 → 100) and 72B (77 → 100), slightly at 8B, and essentially real at 32B/1.7B. The distractor dose-response is unaffected (every
  arm there has a toolbox, with 0 shapely imports). The 14B MR k-curve (base samples) is also affected. sj-c4 is re-measuring 8B/14B/32B with `--stdlib` (base + task-matched,
  greedy + 3 seeds); 72B needs all 4 GPUs, so it will be re-run when they're free.
### Corrected geometry headline with the stdlib environment fact (21:00): **supersedes the "+7 to +17 pts" claim and the size-sweep geometry row**
All-variants-correct /100; both arms `--stdlib` (zero non-stdlib imports in every run). Sampled = T=0.7, 3 seeds, paired cluster bootstrap.
| model | greedy: base → task-matched | sampled: base → task-matched | **gain (95% CI)** | where the gain comes from |
|---|---|---|---|---|
| 8B | 96 → 95 | 92.0 → 96.3 | **+4.3 [+2.0, +7.0]** | pip 85 → 100, area2 75 → 82 |
| 14B | **100** → 100 (was 79 without stdlib) | 94.3 → 97.3 | +3.0 [−0.3, +6.3] | segs 82 → 100 |
| 32B | 91 → 99 | 86.3 → 95.3 | **+9.0 [+4.0, +14.7]** | pip 68 → 100, segs 80 → 98 |
- **Honest correction:** most of the 14B (and 72B) "predicate gain" was displacing shapely. With the environment fact stated, 14B needs no help (greedy 100).
  The real effect of supplying the encapsulating predicates is **smaller but significant at 8B and 32B (+4 / +9)**, concentrated exactly on the tasks whose
  predicate encapsulates the degenerate logic (pip, segs). At hull/close (no encapsulating predicate given) it's neutral or slightly negative (32B hull 95 → 92).
- **Unaffected:** the distractor dose-response, the "may" header, auto-scope, the held-out runs (all toolbox or --stdlib arms). **Updated recipe step 0: state
  the environment** (available libraries). That one sentence alone moved 14B 79 → 100 and Llama 83 → 99, the largest single effect in the geometry topic.
- MR k-curve on these stdlib seeds: session sj-f2 is running it (geox{m}_stdbase_t07s1–3).
- **MR k-curve on the stdlib seeds (21:05):** all-variants-correct /100 for tool-free samples, metamorphic filter + vote vs plain vote. The task-matched single-sample mean is for comparison.
  | model | stdbase singles (mean) | k=2 MR / vote | **k=3 MR / vote** | task-matched singles (mean) |
  |---|---|---|---|---|
  | 8B | 94/89/93 (92.0) | 99 / 94 | **100** / 95 | 95/97/97 (96.3) |
  | 14B | 93/98/92 (94.3) | 94 / 93 | **95** / 95 | 99/96/97 (97.3) |
  | 32B | 89/85/85 (86.3) | 90 / 89 | **94** / 94 | 95/96/95 (95.3) |
  - **Tool-free verified sampling at k=3 ≈ one task-matched sample** (8B 100 vs 96.3; 14B 95 vs 97.3; 32B 94 vs 95.3). The two are interchangeable fixes on top of the
    environment fact. Sampling needs no knowledge of which predicate encapsulates the degeneracy, but costs 3 generations + 21 executions.
  - The metamorphic filter beats plain voting only at 8B (+5 at k=3). At 14B/32B with stdlib the two tie: once the shapely crashes are gone, the remaining errors
    are mostly invariant-but-wrong degeneracy bugs the filter can't see. The earlier pre-stdlib "filter > vote" gaps (8B 98 vs 94, Llama +11) were partly driven by crash/env
    errors. Revised claim: **sampling + vote is the robust part; the MR filter adds a little, sometimes.**
- **Environment audit of the other topics (21:30):** sandbox has numpy/networkx/sympy/OR-Tools, lacks shapely/python-constraint/z3/pulp. Zebra programs importing a missing
  library: 8/3076 (constraint 5, z3 3; the zebra prompt already names "standard library or OR-Tools"). Mastermind 0/621, CO 0/3342. Only the geometry results were
  affected (shapely); zebra/CO/Mastermind conclusions stand.
- **72B --stdlib attempt via pipeline parallelism is INVALID (23:40).** To avoid waiting on a foreign 42 GB job on GPU 2, Qwen2.5-72B was served PP=3 over GPUs 0/1/3
  (TP3 impossible, 64 heads). Output quality collapsed: 21/100 and 24/100 with 56–63 crashes, mostly SyntaxError/IndentationError/unterminated strings. The same
  model under TP4 earlier scored 77 / 100 (base / task-matched). That's a serving artifact (PP=3 uneven split in this vLLM build), not a model result. Files renamed
  `*_pp3_INVALID`. TP4 waiter re-armed (queue_72b_std.sh); the 72B stdlib number stays open until GPU 2 is free.
## FINAL geometry table (07:00): n = 300 programs per run (30 instances × 2 sizes × 5 tasks), all arms `--stdlib`, T=0.7 unless greedy
| model | greedy base → task-matched | sampled base (3 seeds) | sampled task-matched | **task-matched − base (95% CI)** | **K=8 distractors − task-matched** | **MR-select k=3** / plain vote k=3 |
|---|---|---|---|---|---|---|
| 8B | 97.3 → 97.3 | 92.7 / 90.0 / 92.7 | 95.0 | +2.3 [−0.3, +5.0] | **−17.7 [−23.0, −12.7]** | **98.7** / 94.7 |
| 14B | 100 → 100 | 96.0 / 96.3 / 96.3 | 97.0 | +1.0 [−2.0, +3.7] | **−29.0 [−34.3, −23.7]** | **97.7** / 97.3 |
| 32B | 88.7 → 97.0 | 84.3 / 84.3 / 84.7 | 93.3 | **+9.0 [+4.3, +13.7]** | **−17.0 [−22.7, −11.7]** | **94.3** / 92.7 |
- **Final geometry claims (powered, clean environment):**
  1. **Environment fact first:** with the available libraries stated, the no-helper baseline is already 97–100 greedy at 8B/14B (Llama 99).
  2. **Task-matched (encapsulating) predicates help where the model's own degeneracy handling is weak:** significant at 32B (+9.0); not significant at 8B/14B, which are near ceiling.
  3. **Irrelevant-but-plausible helpers hurt a lot and robustly: −17 to −29 pts at every size** (largest at 14B). This is the cleanest, biggest effect in the topic.
  4. **Verified sampling (k=3, metamorphic filter + vote) recovers or beats task-matched without knowing the task:** 98.7 / 97.7 / 94.3 vs one task-matched sample
     95.0 / 97.0 / 93.3. The filter beats plain voting at 8B (+4.0) and 32B (+1.6), and ties at 14B.
## FINAL zebra table (09:16): 144 puzzles (24 per cell, 3x3…6x5), T=0.7, no think unless noted; best-of-k uses the exact label-free clue check
| model | code+snippet+status: singles | **best-of-k (k=1,2,3)** | 5x5+6x5 solved at k=3 | code, no snippet: best-of-3 (big) | **direct + think** (big; tokens) |
|---|---|---|---|---|---|
| 8B | .40 / .34 / .38 | .40 .55 .65 | 26/48 | .58 (2/48) | **.89** (33/48; 7.0k) |
| 14B | .83 / .88 / .84 | .83 .97 **1.00** | **48/48** | .67 (3/48) | .92 (36/48; 6.2k) |
| 32B | .92 / .85 / .85 | .92 .99 **1.00** | **48/48** | .60 (6/48) | .90 (38/48; 6.7k) |
- **Final zebra claims (powered):** (1) at 14B/32B, *stated API facts + verified sampling* solves **all 144 puzzles at k=3 without thinking** (~2k tokens/sample;
  ~6k total), beating direct+thinking (.90–.92, which misses 10–12 of the 48 largest puzzles). (2) Without the snippet, sampling plateaus at .60–.67 and the large
  puzzles stay unsolved: the two fixes are complementary. (3) **At 8B the recipe loses to thinking** (.65 vs .89): 8B can't reliably drive CP-SAT even with the
  snippet, so the NL→solver route needs ≥14B.
## FINAL CO table (10:33): 252 instances (knapsack/TSP/colouring/scheduling × sizes, 18 per cell), solver arm + 2 repairs, T=0.7, 3 seeds; within 1% of the
best-known/optimal value; best-of-3 = label-free (feasible + best objective)
| model | no doc (best-of-3) | full cheat sheet (best-of-3) | **scoped snippet** (best-of-3) | **scoped − full (95% CI)** | scoped − none |
|---|---|---|---|---|---|
| 8B | .255 (.377) | .349 (.444) | **.710** (.718) | **+.361 [+.307, +.415]** | +.455 [+.402, +.509] |
| 14B | .607 (.857) | .810 (.952) | **.959** (1.000) | **+.149 [+.112, +.189]** | +.352 [+.310, +.397] |
| 32B | .701 (.873) | .926 (1.000) | **.970** (1.000) | **+.044 [+.021, +.067]** | +.269 [+.228, +.310] |
- **Final CO claims (powered):** (1) the scoped snippet beats the full cheat sheet at every size, CI excluding 0, and the gain shrinks with scale (+.36 → +.15 → +.04).
  (2) Verified best-of-3 on top of the snippet reaches **1.000 at 14B and 32B**. Even the full sheet + best-of-3 reaches 1.000 at 32B (.952 at 14B). (3) At 8B, best-of-3
  adds almost nothing to the snippet (.710 → .718): its TSP failures are systematic (same API misuse every sample), so stating facts is the only lever there.
- **Project scope (user decision, 10:30): computational geometry + combinatorial optimization only.** Zebra (CSP) optional; Mastermind/hints appendix at most.
### CO distractor dose-response (10:58): scoped snippet + K = 0/4/8 correct-but-unneeded CP-SAT lines, 84 instances × 2 seeds, T=0.7
| model | K=0 | K=4 | K=8 | per-problem at K=0 → K=8 |
|---|---|---|---|---|
| 8B | .708 | .708 | .708 | knap 1.00, TSP 0.00, colour 1.00, sched .97 at every K (prompts and programs verified to differ; outcomes saturated) |
| 14B | .982 | .970 | .958 | only TSP moves: .94 → .90 → .85 |
| 32B | .964 | .970 | .964 | flat |
- **Little or no distractor effect in CO** (14B −2.4 pts, mostly TSP; 8B/32B flat), unlike geometry (−17 to −29) and zebra 32B (−19). The extra lines here (automaton, inverse,
  table, reified constraints…) are clearly unrelated to knapsack/TSP/colouring/scheduling, and the models ignore them. In geometry the distractors are *plausible*
  helpers for the same task (collinear, on_segment, polar_sort) and get used or prime over-engineering.
- **This reinterprets the CO "scoped vs full cheat sheet" gain (+.36 / +.15 / +.04):** it's mainly the snippet supplying the *right modelling pattern* (e.g. makespan via a
  bound variable, the routing recipe), not the removal of irrelevant text. **Paper framing:** irrelevant tools hurt when they're plausible for the task at hand. Unrelated
  documentation is mostly harmless. The CO lever is stating the problem-specific facts/patterns.
### CO plausible distractors (13:30): scoped snippet + the other three problems' snippets (84 instances × 2 seeds)
- No harm either: others − none = 8B +.006 [.000, +.018], 14B −.012 [−.054, +.024], 32B .000 [−.036, +.030]. **CO is robust to extra documentation, related or
  not.** The plausibility hypothesis doesn't explain the domain difference. CO models re-derive a standard formulation and ignore extra text, while geometry
  distractors are *functions to embed in the program*.
### Mechanism of the geometry distractor harm (13:40), from the final n=300 K=8 runs: what the failures are
- 8B: 68 failures = 41 logic + 5 degen + 15 crashes (IndexError 8, segments_intersect arg misuse 7) → mostly **semantic** (wrong algorithm/degenerate handling).
- 14B: 96 failures = **32 `segments_intersect()` called with 8 scalars** (interface misuse) + **30 NameError (helper called but not copied)** + 19 logic.
- 32B: 71 failures = 34 logic + **24 NameError (not copied)**.
- So a large share of the harm at 14B/32B is *packaging/interface* (the copy-in protocol and helper signatures), on top of the semantic over-engineering seen at 8B.
  Running: queue_prelude.sh. Helpers pre-defined at execution ("already defined, call them directly"), K=0 vs 8, to split copy-failure harm from semantic harm.
### Mechanism split, prelude (pre-defined helpers) vs copy-in (13:41): n=300, --stdlib, T=0.7 s1
| model | copy: K=0 → K=8 (Δ, 95% CI) | prelude: K=0 → K=8 (Δ, 95% CI) |
|---|---|---|
| 8B | 91.7 → 77.3 (**−14.3** [−20.3, −8.7]) | 92.0 → 79.7 (**−12.3** [−17.7, −6.7]) |
| 14B | 83.7 → 68.0 (**−15.7** [−21.3, −10.3]) | 77.3 → 76.0 (−1.3 [−6.7, +4.0]) |
| 32B | 92.0 → 76.3 (**−15.7** [−21.3, −10.3]) | 90.0 → 75.0 (**−15.0** [−20.0, −10.0]) |
- **The harm is mainly semantic, not packaging:** with copy failures impossible, 8B and 32B lose as much as before (−12 / −15). The uncopied-helper NameErrors were
  programs that would have failed anyway. Per task (32B prelude K=8): hull 16/60, area2 43/60, close 51/60. The extra helpers drive over-engineered hull/area/closest-pair code.
- **14B is the exception, and it's confounded:** under the toolbox header, 14B misuses the *needed* `segments_intersect` (8 scalars instead of 4 points) even at K=0 (segs
  16/60 copy, 12/60 prelude), which floors the baseline. Under prelude, its hull still drops with distractors (44 → 26/60) but segs moves the other way (12 → 22), netting
  −1.3. With the original "predicates" header 14B segs was fine (98.5 / 97.0). **14B is header/interface-sensitive**, so its distractor number should be reported
  per task, not pooled.
- Paper-ready mechanism statement: *irrelevant-but-plausible helper functions cause semantic over-engineering (wrong hull/area/closest-pair logic) at every size, independent of
  how the helpers are delivered. At 14B, interface misuse of helper signatures adds a packaging failure mode.*
### HELD-OUT CO problems (14:07): bin packing + minimum vertex cover (added after all CO findings; 108 instances, refs all proven optimal), T=0.7
Within 1% of optimum, mean of 2 seeds (best-of-2, label-free feasible + best objective). Direct = answer the solution in text.
| model | direct | solver, no doc | full cheat sheet | **scoped snippet** | per problem with snippet |
|---|---|---|---|---|---|
| 8B | .06 | .13 (.22) | .45 (.50) | **.56** (.62) | binpack .12, vcover 1.00 |
| 14B | .12 | .58 (.66) | .59 (.68) | **.75** (.87) | binpack .49, vcover 1.00 |
| 32B | .19 | .62 (.70) | .68 (.81) | **.94** (.97) | binpack .87, vcover 1.00 |
- **The CO claims replicate on unseen problems:** (1) direct answers collapse (.06–.19); (2) the **scoped snippet beats the full sheet at every size** (+.11 / +.16 / +.26).
  Unlike the original problems, the gain *doesn't* shrink with scale here, because bin packing is harder to model; (3) best-of-2 adds +.03 to +.12.
- Vertex cover is easy (1.00 with any doc at ≥14B). Bin packing carries the signal: the remaining failures are CP-SAT misuse (`CpModel.Not`, boolean use of
  BoundedLinearExpression, `OnlyEnforceIf` on the wrong object) and feasible-but-poor packings at 8B (mean gap 93%). These are genuine model errors (checked), the same misconception
  family as zebra/CO, and again fixed most by stating the right pattern (32B .35 → .87 on bin packing).
### API-contract line fixes 14B's interface misuse (14:18); held-out CO best-of-3
- **14B toolbox K=0 + one sentence of API contract** ("every point argument is ONE (x, y) tuple" + 4 example calls): **83.7 → 94.0**, segs **16 → 55/60** (the 8-scalar
  `segments_intersect` calls disappear). Another stated-fact fix. **With 8 distractors it stays ~68** (67.3; segs 18 → 35 but hull 24/60, pip 26/60): the contract fixes
  the *interface* failure, not the *semantic* over-engineering. So the 14B distractor harm under a correct interface is −26.7 (94.0 → 67.3), in line with 8B/32B
  (−12 to −16) and the final 14B −29.
- **Held-out CO with 3 seeds:** best-of-3 for full sheet / scoped snippet: 8B .51 / **.74**, 14B .73 / **.92**, 32B .89 / **.99**. Singles were .45 / .58, .58 / .74, .68 / .94.
  Same shape as the main CO table: snippet ≫ full sheet, and verified sampling stacks on top (+.16 to +.18 at 8B/14B).
### Does thinking help once the facts are stated? (15:20) — geometry n=100 (--stdlib, T=0.7 s1), CO 84 instances (scoped snippet + repair, s1)
| model | geometry no helpers: think / no-think | geometry task-matched: think / no-think | **CO scoped snippet: think / no-think** |
|---|---|---|---|
| 8B | 92 / 94 | 99 / 95 | **.87** / .71 (TSP **.58** / 0) |
| 14B | 94 / 93 | 99 / 99 | **1.00** / .96–.98 |
| 32B | 92 / 89 | 98 / 95 | .98 / .96–.97 |
- **Geometry: thinking is roughly neutral** (±3 without helpers, +0–4 with task-matched predicates). The remaining failures under thinking are almost all **degenerate-case
  bugs** (degen_only 6–7/100) that more reasoning doesn't find. Verified sampling (k=3: 94–99) or the encapsulating predicate is the better lever.
- **CO: thinking is the one lever that breaks 8B's TSP floor** (0 in every no-think arm, docs/shim/repair/sampling included → **.58** with thinking). It lets the model work through
  the routing API instead of pattern-matching a wrong prior. At 14B/32B it closes the last gap (1.00 / .98). No thinking run hit the 20k budget (finish=length 0).
- Recipe update: thinking is worth its cost (~5–10× tokens) only where errors are systematic API/modelling misconceptions *and* the model is small (8B CO). For
  edge-case-heavy code (geometry), sample-and-check is cheaper and better.
### Cross-family replication (17:25): Llama-3.3-70B (w4a16); Granite and Gemma not runnable
| Llama-3.3-70B | value |
|---|---|
| geometry greedy: base / task-matched (n=300, --stdlib) | 92.0 / 91.3 |
| geometry sampled singles (T=0.7) | 84.3 / 83.7 / 86.0 |
| **K=0 → K=8 distractors** | 87.3 → 83.3, **Δ −4.0 [−9.3, +1.0]** (not significant) |
| **MR-select k=3 / plain vote k=3** | **92.7** / 86.0 |
| **CO (84 inst, T=0.7 s1): no doc / full sheet / scoped snippet** | .33 / .55 / **.87** |
- **Replicates:** the CO snippet ≫ full cheat sheet (+.32), and verified sampling (k=3 recovers greedy level, with the metamorphic filter +6.7 over voting).
- **Doesn't replicate:** the geometry distractor harm is small and not significant for Llama-70B (−4.0 vs −17 to −29 for Qwen3), and task-matched predicates give no gain
  (greedy base is already 92). The distractor sensitivity is model-dependent: report it as strong for Qwen3 8B–32B, weak for Llama-3.3-70B.
- Granite-4.1-8B: the checkpoint has no chat template (base model). The API returned 400 for every request, so all files are empty and *no* result. Gemma-3-27B: vLLM 0.10.2's
  Gemma-3 path hard-requires flash_attn, and the installed build is ABI-incompatible (even with an import stub). Not runnable in this environment.
### E3 retrieval baseline for tool scoping (17:52): top-1 helper by IDF-weighted word overlap (task text vs helper name+doc), K=8 pool, n=100, T=0.7, 2 seeds
| model | self-pick list | pointwise | plan-first | **lexical top-1** | (all 8 / oracle) |
|---|---|---|---|---|---|
| 8B | 80.0 | 82.0 | 78.5 | 76.5 | 74.5 / 98.0 |
| 14B | 83.5 | 74.5 | 79.5 | 62.0 | 75.0 / 84.5 |
| 32B | 85.0 | 79.5 | 73.0 | 80.0 | 75.5 / 95.5 |
- Per task (seed 1), lexical retrieval is all-or-nothing: **pip 20/20 at every size** (it always retrieves `point_in_polygon`) and segs 15/3/20 (14B again misuses the
  signature), but **hull collapses to 1–2/20**. For hull the name match picks `collinear`, a single plausible distractor, and the model then over-engineers collinear handling.
- Takeaway for E3: naive retrieval finds the encapsulating predicate when the task name matches it, but one wrong retrieved helper is enough to wreck a task. Precision
  dominates, as with self-scoping. A deployable scoper needs a precision guard (abstain when unsure) or must be combined with verified selection.
- Qwen3-Next-80B-A3B (AWQ, cyankiwi) is not loadable in vLLM 0.10.2 (KeyError layers.14.mlp.shared_expert.down_proj.weight in the weight loader); E1 architecture-variety point dropped.
### Llama-3.3-70B follow-ups (18:12): no distractor effect; CO held-out replicates strongly
- **Geometry distractors, 3 seeds (n = 900 paired programs): K=0 → K=8 Δ = −0.8 [−3.8, +2.1]** (per seed −4.0 / +1.3 / +0.3). Pre-defined helpers: +4.3 [−0.7, +9.3].
  **Llama-3.3-70B is immune to the plausible-helper harm** that costs Qwen3 8B–32B 17–29 points. The effect is model-dependent, not universal. Open question (E1):
  family (Qwen vs Llama) or capability? Llama-3.1-8B dose test queued.
- **Held-out CO (bin packing + vertex cover, 108 inst), Llama-3.3-70B:** direct .02 | solver no doc .51 | full sheet .54 | **scoped snippet .98** (bin packing **.96** vs .07
  with the full sheet). The "state the problem-specific pattern" claim replicates across families and on unseen problems, with the largest gap seen anywhere.
### Family or capability? Llama-3.1-8B distractor test (18:22): capability
- **Llama-3.1-8B, K=0 → K=8 related helpers (n = 300 × 2 seeds, --stdlib, T=0.7): 73.0/79.0 → 36.7/36.7, pooled Δ = −39.3 [−43.8, −34.7]**, the largest harm measured.
  Llama-3.3-70B (same family) shows none (−0.8 [−3.8, +2.1]). So the plausible-helper harm is a **capability effect, not a family effect**: smaller/weaker models
  (Qwen3 8B–32B, Llama 8B) are hurt, while the strongest model tested ignores irrelevant helpers.
- Failure mix at K=8 (seed 1): 95 logic + 87 crashes (≥28 NameError = helper called but not copied, 7 IndexError, `is_convex`-style ValueErrors such as "Input polygon is not
  convex" from misapplied helpers). Per task: hull 2/60, area2 6/60, pip 38, segs 28, close 36. Both semantic misuse and packaging, as for Qwen3-14B.
### Reasoning removes the plausible-helper harm (20:44); DeepSeek-R1-Distill-Llama-70B
| model / mode | K=0 → K=8 related helpers | Δ (95% CI) |
|---|---|---|
| Qwen3-14B **thinking** (n=100, s1) | 100 → 99 | −1.0 [−3.0, 0.0] |
| Qwen3-32B **thinking** (n=100, s1) | 100 → 97 | −3.0 [−7.0, 0.0] |
| DeepSeek-R1-Distill-Llama-70B (reasoning model, T=0.6, n=100) | 99 → 99 | +0.0 [−3.0, +3.0] |
| *(no-think, for comparison: Qwen3-14B / 32B, n=300)* | | *−29.0 / −17.0* |
- **Thinking makes the same Qwen3 models immune** to the 8 plausible helpers (−1 / −3 vs −29 / −17 without thinking), and the reasoning-distilled R1-70B is unaffected too.
  Together with Llama-70B (−0.8, no thinking) and Llama-8B (−39.3): **robustness to irrelevant in-context tools comes with reasoning or high capability.** Weaker, non-reasoning
  generation copies and misapplies plausible helpers. Thinking costs ~5–10× tokens; it buys tool-robustness here, while for clean geometry it was neutral (T6).
- R1-Distill-70B also: geometry greedy-ish (T=0.6) base 94 → task-matched 100; CO solver no doc .50 | full sheet .92 | scoped snippet .95 (5/1/0 runs hit the 16k budget).
  The scoped-vs-full gap nearly vanishes for a reasoning model (+.03), matching the shrinking gap with scale/thinking elsewhere.
- **Thinking result confirmed with 2 seeds (21:58; n = 200 paired programs each):** K=0 → K=8 with thinking: Qwen3-8B −1.5 [−4.5, +1.5], 14B −0.5 [−2.5, +1.0], 32B −3.0
  [−5.5, −1.0] (small but non-zero), vs −17.7 / −29.0 / −17.0 without thinking. Even the weakest Qwen model is essentially immune once it reasons. Robust conclusion.
- **Qwen3-1.7B (22:10):** no-think K=0 → K=8: 58.7 → 23.0, **−35.7 [−41.7, −29.7]** (n=300); thinking: 90.0 → 86.0, −4.0 [−13.0, +4.0] (n=100). Even the smallest model is largely
  protected by thinking (wide CI; one seed), and thinking also lifts its K=0 baseline from 59 to 90. The harm without reasoning grows as models get weaker (1.7B −36, Llama-8B −39,
  Qwen3 8–32B −17 to −29, Llama-70B −1).
- **Qwen3-1.7B thinking, 3 seeds (22:31; n = 300 paired):** −4.3 [−9.3, +0.7] (per seed −4 / −5 / −4) vs −35.7 without thinking. A small residual harm is possible at 1.7B, but thinking
  removes ~88% of it. Consistent across all Qwen3 sizes.
### Fallback when tools can't be trimmed (22:53): verified sampling under K=8 distractors (n = 300, --stdlib, T=0.7)
| model | K=8 single samples (mean) | **K=8 + MR-select k=3** (vote) | K=8 + thinking (2 seeds) | needed helpers only, one sample |
|---|---|---|---|---|
| 8B | 77.1 | **81.3** (80.7) | 97.0 | 95.0 |
| 14B | 71.0 | **84.3** (84.0) | 99.0 | 97.0 |
| 32B | 75.0 | **84.0** (82.7) | 97.0 | 93.3 |
- Sampling + check **recovers only part** of the distractor loss (+4 / +13 / +9) and stays 9–13 points below trimming the toolbox. Thinking fully recovers it (≥ trimmed level), at ~5–10×
  tokens. **Decision table:** trim irrelevant tools (cheapest, best) ≳ think (expensive, robust) ≫ sample-and-check under a broad toolbox ≫ nothing. The distractor errors are
  partly *systematic* (every sample over-engineers the same way), which is why selection helps less here than on clean prompts (where k=3 gave 94–99).
### Thinking on the held-out CO problems (00:19; bin packing + vertex cover, 108 inst, T=0.7 s1)
| model | scoped snippet: no think → **think** | full sheet: no think → **think** | bin packing with snippet: no think → think |
|---|---|---|---|
| 8B | .58 → **.94** | .45 → **.71** | .17 → **.87** |
| 14B | .74 → **.98** | .59 → **.94** | .48 → **.96** |
- **Thinking fixes the systematic modelling/API failures on unseen problems** too (bin packing +.70 at 8B, +.48 at 14B), extending the 8B-TSP result (0 → .58) to held-out CO.
  The snippet still matters under thinking at 8B (.94 vs .71 with the full sheet; 8 of the full-sheet runs hit the 20k budget), less at 14B (.98 vs .94).
- **Recipe, final form:** facts/snippet first; thinking is the lever for *systematic* errors in small models (CO API/modelling, distractor over-engineering); verified sampling for
  *independent* errors (geometry edge cases) when thinking's 5–10× token cost isn't wanted.
### E2 started (00:25): new held-out geometry task `overlap` (designed after all findings)
Two convex polygons (hulls of random even-coordinate points, B offset to balance yes/no; no vertex on the other's boundary in the base instance). Question: do they share at
least one point (touching counts, containment counts)? Exact oracle `polys_overlap` (edge-pair intersection + containment). Variants: translate/rot90/mirror/permute (start
vertex, orientation, A↔B swap)/scale/1e9 preserve the answer. Degenerate variant: B moved so one vertex exactly touches A, answer becomes yes. Unit-tested: handmade
touch/edge/containment/separate cases, all 8 variants of 20 instances agree with the oracle, and an exact reference program matches the oracle on all 160 inputs.
Task-matched helpers = the 4 predicates; the K=8 pool is the other 8 geometry helpers (none solves the task). queue_overlap.sh: Qwen3 8B/14B/32B.
### E2 held-out task `overlap`: results (01:05; 60 programs per run, --stdlib)
| model | greedy: no helpers → 4 predicates | samples (T=0.7) | **MR-select k=3** (vote) | K=0 → K=8 toolbox (Δ, CI) | **K=8 + thinking** |
|---|---|---|---|---|---|
| 8B | 58.3 → **100** | 83.3 / 81.7 / 86.7 | **96.7** (88.3) | 98.3 → 93.3 (−5.0 [−11.7, +1.7]) | **100** |
| 14B | 75.0 → 53.3 | 93.3 / 91.7 / 80.0 | **95.0** (93.3) | 78.3 → 70.0 (−8.3 [−23.3, +6.7]) | **100** |
| 32B | 46.7 → **100** | 61.7 / 56.7 / 53.3 | **70.0** (63.3) | 100 → 85.0 (**−15.0 [−25.0, −6.7]**) | **100** |
- **Replicates on a task designed after all findings:** (1) the encapsulating predicates (`segments_intersect` + `point_in_polygon`) fix the task at 8B/32B (58 → 100,
  47 → 100). Baseline failures are mostly the exact-touch degenerate case (8B degen_only 17/60) or wrong logic (32B 28/60). (2) Verified sampling helps a lot, and the metamorphic
  filter beats voting (+8.4 / +1.7 / +6.7). (3) Plausible extra helpers hurt in the same direction (significant at 32B; n = 60 is small). (4) **Thinking makes all three sizes
  100% even with 8 extra helpers.**
- Exception: 14B with the 4-predicate block drops to 53.3 (11 IndexError input-parsing crashes, 9 transform_only, 8 logic). The same interface/format fragility of 14B
  seen before (segments_intersect signature, toolbox header). Report 14B per task.
### Per-helper presence analysis (01:20; 2,700 K=8 programs, Qwen3 8B/14B/32B × 3 seeds)
- No single helper explains the harm: presence effect per helper (stratified by model × task) ranges −3.3 (`polygon_area2`) to +2.7 (`bbox`) pts. At K=8 most helpers are present,
  so the contrast is limited; the dose levels K=2/4 are the better design for E4.
- Use in failing vs passing programs: hull `collinear` 64% vs 42%; closest pair `orient` 46% vs 25%, `collinear` 42% vs 16%, `on_segment` 34% vs 19%. So degenerate-case predicates
  are associated with failure where they're irrelevant. Mechanism synthesis written up in PROPOSAL.md Appendix B.4 ("off-idiom drift": helpers act as algorithm hints that
  standard generation follows; reasoning/scale lets the model judge relevance first).
### Beyond accuracy: what the generated programs look like (01:35; poc/analyze_outputs.py, stored code; Qwen3, K=0 vs K=8, n = 300/900)
| model / condition | acc | code tokens | function defs | helpers copied | branches (if/elif) | special-case code* | hull algorithm |
|---|---|---|---|---|---|---|---|
| 8B K=0 | 91.7 | 301 | 3.0 | 1.6 | 3.0 | 1.8 | monotone chain 60/60 |
| 8B K=8 | 77.1 | **786** | 9.7 | 7.3 | **10.6** | **6.7** | monotone 85, **Graham/polar 74**, other 18 |
| 8B K=8 thinking | 97.0 | 449 | 5.0 | 3.7 | 5.8 | 3.6 | monotone 30, Graham 9 |
| 14B K=0 | 83.7 | 314 | 3.0 | 1.6 | 3.1 | 1.9 | monotone 60/60 |
| 14B K=8 | 70.9 | 418 | 4.7 | 3.1 | 4.6 | 3.3 | **Graham 88**, monotone 85 |
| 14B K=8 thinking | 99.0 | 533 | 6.0 | 4.7 | 6.8 | 4.3 | monotone 37, Graham 3 |
| 32B K=0 | 92.0 | 290 | 3.2 | 1.4 | 2.8 | 1.9 | monotone 55/60 |
| 32B K=8 | 75.0 | 465 | 5.5 | 3.8 | 5.4 | 3.9 | **Graham 129**, monotone 32 |
| 32B K=8 pre-defined | 75.0 | 184 | 1.8 | 0.4 | 1.9 | 0.5 | Graham 46, monotone 8 |
| 32B K=8 thinking | 97.5 | 331 | 3.4 | 2.3 | 4.2 | 2.4 | monotone 20, Graham 20 |
(*matches of collinear/duplicate/degenerate/on_segment/`== 0` handling)
- **Extra helpers change the program, not just the score:** with 8 helpers the code is 1.4–2.6× longer, has 1.7–3.5× more branches and 2–3.7× more special-case handling, and the hull
  algorithm **switches from the monotone chain (100% at K=0) to a polar-sort Graham scan** (44% / 51% / 75% of hull programs at 8B / 14B / 32B). Failing programs are longer and
  more special-cased than passing ones (8B special-case 8.0 vs 6.3; 14B 4.8 vs 2.6; tokens 865 vs 762, 503 vs 383).
- The algorithm switch persists when helpers are pre-defined (32B: Graham 46/58) although the code gets *shorter*. So the driver is the **algorithm choice suggested by the helpers**,
  not the copying. With thinking, 8B/14B return to the monotone chain (Graham 9/40, 3/40). 32B still picks Graham in half the programs but implements it **correctly** (97.5%).
  The Graham scan is not wrong per se; non-reasoning generation implements the less-practised algorithm badly. Direct evidence for "off-idiom drift" (Appendix B.4).
- Next (queued): logit probe (poc/logit_probe.py), teacher-forced log-probability of fixed monotone / Graham / collinear-pass programs under K=0 vs K=8 vs the "may" header,
  scoring only the algorithm part (copying helper text excluded). Tests whether the helpers shift the model's *prior* over algorithms.
### Logit probe (01:50): extra helpers shift probability mass toward helper-based programs (teacher forcing, 20 hull instances, Qwen3)
Log-odds (nats) of a fixed program vs the textbook monotone chain, **whole program** (helper copying included) | **algorithm part only** (after the helper definitions):
| model | Graham(polar_sort) vs mono: K=0 → K=8 → K=8 "may" | collinear-pass vs mono: K=0 → K=8 → "may" | algorithm part, Graham vs mono: K=0 → K=8 |
|---|---|---|---|
| 8B | −318 → **−87** → −97 | −154 → **−65** → −73 | +14.8 → −1.7 |
| 14B | −215 → **−73** → −80 | −156 → **−77** → −80 | +30.5 → +3.1 |
| 32B | −185 → **−56** → −62 | −85 → **−45** → −50 | −1.9 → −2.1 |
- With 8 helpers in the prompt, the helper-based programs become **130–230 nats (Graham) and 40–90 nats (collinear pass) more likely relative to the textbook program**. The
  monotone chain is still the single most likely of the three fixed programs, but sampled programs (T=0.7) take the helper routes 44–75% of the time (Graham family).
  The "most are NOT needed" header moves these log-odds back by only 7–10 nats, the logit-level counterpart of "the warning doesn't remove the harm".
- **Where the shift happens:** almost entirely in the *prefix* (choosing to copy and use the helpers). Conditional on the helper definitions already written, the algorithm-part
  log-odds barely move (or move toward mono). The decision point is at the start of the program: helpers make helper-based starts cheap, and the rest of the program follows.
  Caveat: whole-program scores include the helper text itself (copying is trivially likely under K=8), so magnitudes partly reflect copy-ability. That is the affordance.
### How much thinking is needed? Budget forcing (01:50; K=8 related helpers, n=100, T=0.7 s1)
| model | 0 tokens | 256 | 1024 | 4096 | (full thinking ≤20k, 2 seeds) |
|---|---|---|---|---|---|
| 8B | 74 | 86 | **95** | 97 | 97.0 |
| 14B | 62 | 92 | **93** | 100 | 99.0 |
| 32B | 75 | 82 | **92** | 98 | 97.0 |
- **About 1k thinking tokens recovers most of the distractor loss** (to 92–95), and 4k matches full thinking. B=0 reproduces no-thinking accuracy (74 / 62 / 75), a sanity check of the
  budget-forcing harness. The cost of the thinking fix is ~1–4k extra tokens per program, not the 10–20k of unconstrained thinking.
### Leakage check for verified sampling (02:10)
The metamorphic check uses 6 of the 8 evaluation variants. On the variant the check never sees (degenerate), MR-select still improves over the mean single sample:
8B 96.7 → 99.0, 14B 96.6 → 97.7, 32B 87.2 → 95.0 (identity: 96.1 → 98.7, 98.0 → 100, 90.2 → 98.0). The gain isn't purely an artifact of shared transforms. Fresh-instance
evaluation is still recommended (PROPOSAL Section 5, item 1).
### Thinking trace example (02:05; Qwen3-32B, hull, K=8, saved to results/example_thinking_32b_hull_k8.txt)
The model notices `polar_sort`, lists Graham/Andrew/Jarvis, chooses Andrew's monotone chain (named 18×), and reasons that `<= 0` already drops collinear points. Qualitative evidence
that reasoning re-anchors on the practised algorithm (PROPOSAL Appendix C.5). Added a constructive critical review as PROPOSAL Section 5 (13 concerns with checks and fixes).
### Review item 1 resolved (02:30): verified sampling on FRESH instances (poc/fresh_eval.py)
The selection uses the metamorphic check on the given instance; the chosen program is then scored on 5 fresh instances × 8 variants (never seen by the check). n = 300 original instances:
| model | one sample | **3 samples + metamorphic check** | one sample with task-matched predicates |
|---|---|---|---|
| 8B | 91.7 | **98.2** | 95.0 |
| 14B | 96.2 | **97.7** | 97.0 |
| 32B | 85.4 | **93.9** | 93.7 |
- Matches the in-instance numbers (98.7 / 97.7 / 94.3): **no leakage**. Verified sampling selects programs that generalize, and it equals or beats the hand-picked predicates on unseen inputs.
### Review item 2 resolved (03:30): neutral header, no instruction ("The following tested helper functions are available:"), n = 300, T=0.7 s1
| model | "should use" header: K=0 → K=8 | **neutral header: K=0 → K=8** |
|---|---|---|
| 8B | 91.7 → 77.3 (−14.3) | 92.7 → 80.0 (**−12.7**) |
| 14B | 83.7 → 68.0 (−15.7) | 79.3 → 61.0 (**−18.3**) |
| 32B | 92.0 → 76.3 (−15.7) | 91.7 → 62.7 (**−29.0**) |
- The harm is **not** caused by the instruction to use the helpers: without any instruction it is as large or larger (32B −29.0). The helpers alone change the programs.
### Efficiency pilot X1/X2 (03:30; Qwen3-8B, geometry K=8 n=100 / n=300, CO)
- **X2 precision, fp8 weights (W8A16) vs bf16:** geometry tool-free 272 vs 272 /300, K=8 227 vs 228, CO scoped snippet .714 vs .702, held-out CO with thinking .935 vs .935 (mean thinking
  tokens 6.6k vs 5.9k). **fp8 weight quantization is harmless for this algorithmic code.** fp8 KV cache could not be run: vLLM 0.10.2 falls back to the V0/XFormers backend for fp8 KV,
  which imports the ABI-broken flash_attn (also with the import stub). 4-bit 8B needs bitsandbytes/AWQ checkpoints not installed here (the 32B we use *is* AWQ 4-bit).
- **X1 compute frontier, token-accounted** (K=8 distractors, seed 4, n=100):
  | strategy | mean tokens / program | accuracy |
  |---|---|---|
  | one sample, no thinking | 837 | 79.7 (3 seeds) |
  | 2 samples + check | ≈1.7k | 81 |
  | 3 samples + check | ≈2.5k | 84 |
  | thinking budget 256 | 0.8k | 85 |
  | thinking budget 1024 | 1.6k | 87 |
  | thinking budget 4096 | 3.9k | 95 |
  | full thinking | 5.8k | 97 |
  **At equal tokens, budgeted thinking beats best-of-k** (1.6k: 87 vs 81; ~2.5k: thinking ≳ 90 vs 84). Under distractors the errors are systematic, so extra samples repeat them while
  reasoning avoids them. (Budget 1024 gave 95 on seed 1 vs 87 on seed 4: n = 100 per point is noisy; more seeds needed.)
### Review item 3 (04:30): 5× larger instances (hull/close 50–100 points, polygons 40–70 vertices, 30–50 segments; --stdlib; 200 programs per run)
| model | greedy: no helpers → task-matched | samples (T=0.7) | **3 samples + check** (vote) | K=0 → K=8 toolbox |
|---|---|---|---|---|
| 8B | 100 → 99 | 94.0 / 94.0 / 93.5 | **99.0** (97.0) | 95.5 → 66.5 (**−29.0**) |
| 14B | 93.5 → **100** | 93.0 / 92.5 / 91.0 | **98.0** (97.0) | 84.5 → 73.0 (**−11.5**) |
| 32B | 82.5 → **99.5** | 78.0 / 81.0 / 79.0 | **93.0** (90.5) | 85.5 → 69.0 (**−16.5**) |
- **Every geometry claim holds at 5× scale:** encapsulating predicates fix the weak baselines (32B 82.5 → 99.5, 14B 93.5 → 100); verified sampling adds +4 to +14 over single samples and the
  metamorphic filter beats voting (+2 / +1 / +2.5); plausible extra helpers hurt by 11–29 points. Item 3 is resolved for size; realistic multi-function tasks remain open.


## Review item 6 (prompt paraphrases) + clean-prompt compute frontier (2026-10-12)

**Item 6: 3 instruction templates (pv0 original, pv1 "Solve this by writing code…", pv2 "Your task is to implement…"), neutral header, n=300 geometry, correct of 300:**

| model | pv0 K0 → K8 | pv1 K0 → K8 | pv2 K0 → K8 |
|---|---|---|---|
| 8B | 278 → 240 (−38) | 294 → 234 (−60) | 290 → 237 (−53) |
| 14B | (−18.3 pts) | 233 → 227 (−6) | 220 → 170 (−50) |
| 32B | (−29.0 pts) | 270 → 181 (−89) | 274 → 178 (−96) |

- The distractor harm persists under every template (5 of 6 new cells: −50 to −96 of 300). The exception is 14B pv1 (−6), consistent with 14B's known prompt sensitivity.
- Templates move the clean baseline too (14B 233 vs 220), so the spread across templates is reported, not one number. Item 6 resolved.

**X1 on clean prompts (8B, no extra helpers, n=100, tokens = mean output tokens incl. thinking):**

| arm | correct | tokens |
|---|---|---|
| single sample (3 seeds) | 94 / 90 / 97 | ≈290 |
| MR best-of-2 / best-of-3 | 97 / **100** | ≈580 / ≈870 |
| budget 256 / 1024 | 88 / 87 | 578 / 1335 |
| full thinking | 91 | 5467 |

- **On clean prompts, verified sampling dominates thinking:** best-of-3 = 100 at ≈0.9k tokens vs 91 at 5.5k for full thinking. Thinking's failures here are degenerate-case answers (7 of 9 full-thinking failures are degen_only), i.e. reasoning "over-handles" edge cases.
- **Under distractors the order flips** (earlier: budget 1k 87 vs best-of-2 81; thinking 97 vs best-of-3 84). Errors there are systematic (the same off-idiom algorithm in every sample), so extra samples repeat them; thinking changes the algorithm choice.
- Takeaway for the compute-optimal question: choose the fix by error type — independent errors → sample + check; systematic (prompt-induced) errors → reasoning.


## Review item 7: automatic harness sanity check (poc/sanity_check.py, CPU) (2026-10-12)

- **Reference passthrough:** a correct program (oracle code + stdin parser) is pushed through the same render → sandbox → output-parse path as model
  programs: **480/480 on all 10 geometry tasks** (8 variants × 60 instances). **MR false alarms: 0/60 on every task** (the label-free check never
  rejects a correct program).
- **New defect found — "simple" polygons are mostly self-intersecting.** `star_polygon` keeps the n smallest-angle points around the centroid of a
  larger sample, so the angular span is often < 2π and the closing edge crosses the chain: area2 53/60, pip 49/60, convex 25/60 identity polygons
  self-intersect although the prompt says "a simple polygon".
  - **Labels are unaffected by the choice of rule:** pip — even-odd vs non-zero winding agree on 960/960 variant queries; convex — every
    self-intersecting polygon is labelled "no" (0 "yes"); area2 — the label is |shoelace|, which is exactly what a standard program computes.
  - So the reported accuracies measure the intended skills, but the prompt makes a false claim. Full project: regenerate with a simple-polygon
    generator (rejection with `is_simple` works for n ≤ 14; 2-opt untangling for larger n). The new `lattice` task already uses rejection
    (Pick's theorem needs simplicity); its oracle was cross-checked against a winding-number brute force on 140/140 variants.

## Review item 3: two realistic multi-step CG tasks added (lattice, rectunion) — runs queued (queue_real.sh, prefix R_)

- `lattice`: integer points strictly inside a simple polygon (Pick: area + boundary gcd; `polygon_area2` is the needed helper; `point_in_polygon`
  over the bounding box is a plausible slower alternative). MR: scale is skipped (no closed-form relation). Degenerate: doubled coords + collinear vertex.
- `rectunion`: area of the union of overlapping axis-aligned rectangles given by arbitrary opposite corners (sweep / coordinate compression).
  MR: scale ×9. Degenerate: duplicate rectangle, one sharing an edge exactly, one nested 1×1.
- Both oracles verified (lattice vs winding brute force 140/140; rectunion vs cell painting 96/96); reference passthrough 480/480, MR false alarms 0.

## X1 for optimization, offline part (existing runs, scoped snippet, repair 2; "opt" = optimal & feasible)

| 8B | single (3 seeds) | best-of-2 / 3 (label-free: feasible, best objective) | full thinking |
|---|---|---|---|
| main 4 problems (n=252 / 84) | .71 / .72 / .71 @ ≈770 tok | .72 / .72 @ ≈1.5k / 2.3k | **.87** @ 5.9k |
| held-out binpack+vcover (n=108) | .58 / .54 / .65 @ ≈600 tok | .62 / .74 @ ≈1.2k / 1.8k | **.94** @ 6.1k |

- 14B: main .98/.94/.95 → best-of-3 **1.00** (≈1.6k tok) vs thinking 1.00 (3.8k); held-out .74 → best-of-3 .92 (≈2k) vs thinking .98 (4.7k).
- 32B: main .96 → best-of-2 1.00; held-out .96 → best-of-3 .99 (≈1.3k).
- **The error-type rule carries over to CO:** at 8B the failures are systematic API misconceptions (routing callback index, generator in `Add`),
  so best-of-3 barely moves the main set (.71 → .72) while thinking reaches .87; at 14B/32B the remaining errors are independent slips and
  best-of-k matches thinking at ≈1/3 of the tokens. Budget-forced thinking (B = 256/1024/2048) queued (queue_cobudget.sh) to fill in the curve.


## CORRECTION (06:40): the neutral-header harm was inflated by copy failures (poc/rescore_prelude.py)

The neutral header ("The following tested helper functions are available:") never says "copy them into your program", so many programs call a
listed helper without defining it → NameError → "crash". Diagnosis on the realistic-task runs: 32B K8-neutral 32 of 51 crashes, 14B 45+4 of 58 are
NameErrors. Re-scoring every stored program with the offered toolbox pre-defined in front of it (model's own definitions override), n=300:

| model | "should use" K0 → K8, raw → packaging-free | neutral K0 → K8, raw → packaging-free | neutral pv1 (pkg-free) | neutral pv2 (pkg-free) |
|---|---|---|---|---|
| 8B | 275→232 (−43) → 275→232 (**−43**) | 278→240 (−38) → 278→243 (**−35**) | 294→235 (−59) | 290→238 (−52) |
| 14B | 251→204 (−47) → 251→228 (**−23**) | 238→183 (−55) → 240→239 (**−1**) | 233→231 (−2) | 222→233 (+11) |
| 32B | 276→229 (−47) → 276→236 (**−40**) | 275→188 (−87) → 275→226 (**−49**) | 270→208 (−62) | 274→205 (−69) |

- **8B and 32B:** semantic harm of −35 to −69 of 300 under every header and template. The review-item-2/6 conclusion holds for them.
- **14B:** almost all of its harm is packaging (copying), as the prelude experiment had already shown. Its neutral/paraphrase harm vanishes.
- The 32B "neutral is worse than should-use" (−29 vs −16 pts) was copy failures; packaging-free it is −16.3 vs −13.3.
- Fix for the full project: always pre-define offered helpers (prelude) or score packaging-free, and report copy failures separately.

## Realistic tasks (lattice, rectunion), no-thinking arms (prefix R_, 120 programs/arm = 2 tasks × 2 sizes × 30)

Correct on all 8 variants, of 60 per task (T=0.7 s1 unless noted; K0 = toolbox with only the needed helper; lattice's needed helper is `polygon_area2`):

| model | lattice: no toolbox (s1/s2/s3) | lattice K0 should / neutral | lattice K8 should / neutral | rectunion no toolbox (s1/s2/s3) | rectunion K0 | rectunion K8 should / neutral |
|---|---|---|---|---|---|---|
| 8B | 12 / 10 / 12 | **2 / 4** | **47 / 46** | 8 / 8 / 10 | 5 | 10 / 6 |
| 14B | 1 / 1 / 4 | 1 / 4 | **37** / 20 (packaging-free 45 / 46) | 9 / 6 / 4 | 6 | 7 / 6 |
| 32B | 44 / 43 / 39 (greedy 59) | **9 / 15** | 37 / 20 (packaging-free 40 / 33) | 22 / 29 / 23 (greedy 32) | 22 | **7 / 11** |

- **The tasks are hard without thinking** (8B/14B near floor on both), so the old "harm" contrast is floor-limited there; 32B is mid-range.
- **A correct-but-signed needed helper is a trap.** `polygon_area2` returns the SIGNED doubled area. Given it, every program uses it, and most
  drop the `abs` (8B: 55/60 no abs; 32B: 43/60). Pick's formula with a negative area fails on clockwise inputs (mirror / reversed permutation):
  all 30 (8B) and 14–21 (32B) transform-only failures are exactly "signed area without abs". 32B goes from 44/60 (writes its own |shoelace| + gcd)
  to 9/60 with the helper. Same mechanism as T2: the offered helper decides the algorithm, here with a subtle contract (sign) the model doesn't check.
- **A plausible "distractor" can be the best tool on a hard task.** With K=8, `point_in_polygon` (exact, returns inside/outside/BOUNDARY) is often
  offered; 48–58 of 60 lattice programs switch to brute force over the bounding box with it, and 37–47 are correct (8B 2 → 47). The boundary label
  is exactly what plain winding/ray casting gets wrong ("strictly inside"). So "irrelevant" is task-relative: the same helpers that pull models
  off the textbook idiom on easy tasks supply a missing correct primitive on a hard one.
- rectunion (no helper useful): 32B K8 harm persists (no toolbox 22–29 → K8 7 should / 11 neutral; packaging-free 9 / 12). 8B/14B at floor.
- **Verified sampling on the hard tasks:** MR-select over 3 samples = 44 / 19 / 96 of 120 (8B / 14B / 32B) vs single 18–22 / 7–10 / 62–72;
  oracle-any 53 / 23 / 108. "No consistent candidate" for 34 / 58 / 2 instances: at low accuracy the check mostly abstains rather than picking wrong.
- Thinking arms still running.

## X1 for optimization, budget forcing (8B, scoped snippet, repair 2 without thinking)

| thinking budget | main 4 problems (n=84): opt / tokens | per problem (knap/tsp/color/sched) | held-out (n=108): opt / tokens | binpack / vcover |
|---|---|---|---|---|
| 0 (single) | .71 / 770 | 1.0 / 0 / 1.0 / .96 | .58 / 600 | .17 / 1.0 |
| 256 | .70 / 1.1k | 1.0 / .08 / 1.0 / .83 | .55 / 1.5k | .11 / .98 |
| 1024 | .71 / 1.7k | 1.0 / 0 / 1.0 / 1.0 | .69 / 2.3k | .37 / 1.0 |
| 2048 | .71 / 2.7k | 1.0 / 0 / 1.0 / 1.0 | .80 / 3.0k | .59 / 1.0 |
| full thinking | .87 / 5.9k | 1.0 / .58 / 1.0 / .94 | .94 / 6.1k | .87 / 1.0 |

- **Optimization needs far more thinking than geometry:** ~1k tokens recovered geometry; here TSP stays at 0 up to 2k tokens (the routing-API
  misconception is only fixed by long reasoning), and bin packing climbs .17 → .37 → .59 → .87 only with the full ~6k.
- Per token, best-of-3 (held-out .74 @ 1.8k) ≈ budget 2048 (.80 @ 3.0k); neither touches TSP. Systematic API errors need either long reasoning
  or the stated fact (the routing recipe), consistent with T4.


## T7 follow-up (07:25): causal test of the signed-area trap + thinking on the hard tasks

**Sign test** (lattice, K0 = only the needed `polygon_area2`, "should" header, T=0.7, 2 seeds, correct of 60; tf = transform-only failures):

| model | signed helper (as before) | same helper + comment "SIGNED: negative for clockwise; use abs()" | helper returns abs() | no toolbox (ref.) |
|---|---|---|---|---|
| 8B | 2 / 3 (tf 30 / 25) | **17 / 15** (tf 1 / 1) | **15 / 14** (tf 0) | 12 / 10 / 12 |
| 14B | 1 / 0 | 0 / 1 | 0 / 1 | 1 / 1 / 4 |
| 32B | 9 / 15 (tf 14 / 22) | 17 / 19 (tf 1 / 2) | **46 / 49** | 44 / 43 / 39 |

- **Causal:** making the helper unsigned removes the trap completely (32B back to its no-toolbox level, 8B above it). The transform-only
  failures vanish with either fix, so they were the sign bug.
- **A warning in the docstring is not enough at 32B** (17–19 vs 46–49). With the warning, 32B abandons the helper: 38 of 60 programs switch to a
  bounding-box brute force (vs 4 with the abs helper), and get the boundary wrong. A helper that "looks tricky" pushes the model off the
  Pick-formula idiom, the same off-idiom drift as T2. Lesson for tool design: fix the contract in the tool, don't document the hazard.
- 14B fails for another reason in every condition: 59 of 60 programs brute-force with a plain winding test and count boundary points
  (identity off by ≈B/2 or similar).

**Thinking on T7** (T=0.7 s1, correct of 60 per task):

| model | lattice: think / think + K8 | rectunion: think / think + K8 | mean tokens |
|---|---|---|---|
| 8B | **59 / 57** | **59 / 58** | 8.6k / 8.8k |
| 14B | **60** / (running) | **59** / (running) | 7.3k |
| 32B | **60 / 58** | **56 / 56** | 7.8k / 7.9k |

- Thinking solves both hard tasks almost perfectly (no-think 1–44 of 60), and stays robust to the 8 extra helpers (≤ 3 lost). The "reasoning gate"
  from T2 holds on harder tasks, at ≈ 15–20× the tokens of a no-think program (≈ 0.45k).
- So on hard tasks thinking is the only fix that works across models; verified sampling helps only where single-sample accuracy is already
  moderate (32B), because it can only select, not create, a correct program.


## T7 × another family (08:25): Llama-3.3-70B-w4a16 and Llama-3.1-8B on the hard tasks (queue_t7llama.sh, correct of 60)

| model | lattice: none (s1/s2/s3) | K0 signed / abs | K8 should / prelude | rectunion: none (s1/s2/s3) | K8 should / prelude |
|---|---|---|---|---|---|
| Llama-70B | 0 / 0 / 0 | 0 / 0 | **45 / 46** | 0 / 1 / 1 | 3 / 0 |
| Llama-8B | 0 / 0 / 0 | 0 / 0 | 3 / 11 | 0 / 0 / 0 | 0 / 0 |

- **The "capable model ignores helpers" result from T2 does not transfer to hard tasks.** Llama-70B (−0.8 on the easy tasks) is at the floor here:
  it never uses Pick's theorem (0/60 programs use gcd), writes ad hoc float ray casting over the bounding box, and is off by a boundary-sized
  amount; on rectunion it overcounts by 10–17% (pairwise overlap subtraction without inclusion–exclusion). Verified checks: these are model errors.
- **The exact-primitive helper rescues it:** with K8, `point_in_polygon` (boundary-exact) is offered and Llama-70B jumps 0 → 45–46 on lattice,
  in both the should-use and the pre-defined condition. Same as Qwen 8B/14B. So across both families, "irrelevant" helpers help when they supply
  a primitive the model would get wrong, and hurt when they replace an idiom it knows (T2).
- The signed-area trap doesn't apply to Llama (it never takes the Pick route, so the sign of the area never matters: signed = abs = 0).
- Llama-8B is at the floor everywhere (many crashes: input parsing and NameErrors); pre-defining helpers helps a little (3 → 11).
- MR-select can't help at the floor: no consistent candidate for 107/120 (70B) and 97/120 (8B) instances, 0 wrong picks beyond oracle.
- Qwen3-14B thinking + K8 (finished): lattice 56/60, rectunion 59/60. Thinking is robust to extra helpers at all three Qwen sizes.

Queued (queue_t7bud.sh): R1-Distill-Llama-70B on T7 (does reasoning fix the hard tasks in the Llama family?), and budget forcing
B = 1k/2k/4k for Qwen3-8B / 32B on T7 (how much thinking do hard tasks need? geometry-easy needed ≈1k, optimization ≥6k).


## X1 on the hard tasks (09:25): budget-forced thinking, no toolbox, T=0.7 s1 (correct of 60 @ mean tokens/program)

| model | task | no thinking | B=1024 | B=2048 | B=4096 | full thinking |
|---|---|---|---|---|---|---|
| 8B | lattice | 12 @ 0.6k | **58** @ 1.4k | 57 @ 2.4k | 50 @ 4.5k | 59 @ 7.5k |
| 8B | rectunion | 8 @ 0.6k | 39 @ 2.2k | 41 @ 3.2k | 54 @ 4.8k | 59 @ 9.8k |
| 14B | lattice | 1 @ 0.4k | **58** @ 1.4k | 55 @ 2.4k | 54 @ 4.4k | 60 @ 6.0k |
| 14B | rectunion | 9 @ 0.5k | 50 @ 1.6k | 53 @ 2.7k | 55 @ 4.6k | 59 @ 8.6k |
| 32B | lattice | 44 @ 0.4k | 44 @ 2.3k | 43 @ 3.1k | 57 @ 4.7k | 60 @ 7.5k |
| 32B | rectunion | 22 @ 0.5k | 49 @ 1.7k | 53 @ 2.9k | 52 @ 4.6k | 56 @ 8.0k |

- **About 1k thinking tokens buys most of the gain on the hard tasks** (8B lattice 12 → 58, 14B 1 → 58; rectunion 8–22 → 39–50). The sweep
  line (rectunion) keeps improving up to the full ≈ 9k; the point count saturates at ≈ 1k. Same picture as easy geometry (≈1k), unlike optimization
  (TSP 0 at 2k, bin packing needs ≈ 6k).
- **At equal tokens, thinking beats verified sampling on hard tasks:** 8B best-of-3 + metamorphic check = 44/120 at ≈ 1.7k tokens vs B=1024 97/120
  at ≈ 1.8k. The no-think errors are systematic (no Pick, wrong boundary rule, wrong sweep), so resampling repeats them. Consistent with the X1 rule.
- 32B lattice is flat (44) until B=4096: with short budgets it keeps its no-think Pick program and its residual bugs; only longer reasoning fixes them.

## Review item 3, optimization side: CVRP added (queue_cvrp.sh, prefix V_)

- Capacitated vehicle routing: depot + 8/12/16 customers (demands 1–9), capacity 15–25, K = ceil(total/Q) + 1 vehicles; answer = one node sequence
  with depot separators. Checker verifies coverage, ≤ K routes, capacities; objective = total rounded-Euclidean distance.
- References: exact CP-SAT (AddMultipleCircuit + load propagation), all 30 proven optimal in ≤ 8 s; verified against brute force (8/8 on n = 7).
- Reference passthrough: a correct OR-Tools routing program with a capacity dimension, run through the harness, is optimal on 30/30, so the
  ceiling is 100%. The full cheat sheet only covers TSP routing (no capacity dimension), so it acts as an incomplete-documentation condition.
- Arms (8B, 14B, 32B): no doc / full sheet / CVRP snippet × 3 seeds / snippet + budget 2048 / snippet + thinking / no doc + thinking; repair 2.


## CVRP results (10:25; 30 instances, solver arm, repair 2, T=0.7; opt = proven optimum reached; partial: 14B thinking arms running)

| model | no doc | full sheet (TSP routing only) | CVRP snippet s1/s2/s3 | best-of-3 (label-free: min objective of feasible) | snippet + B=2048 | snippet + thinking |
|---|---|---|---|---|---|---|
| 8B | .00 | .00 | .03 / .07 / .03 | .13 | .07 @ 4.3k | .17 @ 18.8k (no doc + thinking .00) |
| 14B | .20 | .20 | .73 / .70 / .80 @ ≈1.1k | **1.00** @ ≈3.3k | (running) | (running) |
| 32B | .23 | **.07** | .83 / .77 / .90 @ ≈1.6k | **1.00** @ ≈4.8k | .83 @ 3.8k | .97 @ 12.2k |

- **The problem-specific snippet is the decisive fix on a realistic problem** (14B .20 → .73–.80, 32B .23 → .77–.90), as in T4, and **an
  incomplete reference is worse than none at 32B** (.07 vs .23): the full sheet shows TSP routing without the capacity dimension, and 32B
  invents the rest (10 programs call a non-existent `RegisterUnaryLongLivingCallback`, others pass wrong vehicle-count arguments to RoutingIndexManager).
- Failures are API misconceptions and input parsing, verified in the stderr (old/non-existent names such as
  `pywrapcp.RoutingModel.DefaultRoutingSearchParameters`, `routing_enums_pb2.RoutingSearchParameters`; `n, capacity = ...` ignoring K),
  not harness issues (a correct program reaches 30/30).
- **Efficiency:** best-of-3 with a label-free choice (smallest objective among feasible outputs) reaches 1.00 at ≈ 3–5k tokens; thinking gets .97
  at 12k. Here errors at 14B/32B are independent slips, so sampling wins (X1 rule).
- 8B cannot do CVRP: even with the snippet .03–.07, runtime errors dominate; thinking only reaches .17 at ≈ 19k tokens.

## R1-Distill-Llama-70B on the hard geometry tasks (T=0.6, no toolbox): lattice 57/60, rectunion 54/60

- Llama-3.3-70B (same base family, no reasoning) scored 0 / 0–1. **Reasoning distillation fixes the hard tasks in the Llama family too**: the
  reasoning gate holds across families, not only for Qwen3's thinking mode. (K8 arm running.)


## 11:25 update: CVRP (rest) + Llama family on CVRP + R1 with helpers

**CVRP, opt of 30** (solver arm, repair 2):

| model | no doc | full sheet | snippet s1/s2/s3 | best-of-3 | snippet + B=2048 | snippet + thinking | no doc + thinking |
|---|---|---|---|---|---|---|---|
| 14B | .20 | .20 | .73/.70/.80 | 1.00 | **.93** @ 3.3k | .97 @ 13.3k | (running) |
| 32B | .23 | .07 | .83/.77/.90 | 1.00 | .83 @ 3.8k | .97 @ 12.2k | **.03** @ 15.4k |
| Llama-3.3-70B | .40 | .60 | **.93/.87/.83** @ 0.7k | **1.00** @ 2.2k | – | – | – |
| R1-Distill-Llama-70B | (running) | – | .90 @ 6.4k | – | – | – | – |

- **Thinking cannot replace the missing fact:** 32B with thinking but no documentation reaches .03 (15k tokens/program); it still calls
  non-existent routing methods (`RegisterUnaryC…`/`RegisterUnaryL…`, 14 programs). With the snippet, the same model reaches .83 without thinking.
- **Llama-70B confirms the snippet effect in another family** (.40 → .60 full sheet → .83–.93 snippet; best-of-3 1.00) at the lowest cost of all
  (≈ 0.7k tokens per program). Its no-doc failures are mostly a wrong `AddDimensionWithVehicleCapacity` call (12 programs).
- Efficiency ranking on CVRP (14B): snippet + 2k thinking .93 @ 3.3k ≈ best-of-3 1.00 @ 3.3k > full thinking .97 @ 13k.

**R1-Distill-Llama-70B + 8 extra helpers on the hard tasks:** lattice 42/60 (vs 57 without helpers), rectunion 48 (vs 54).
- **The signed-area trap catches the reasoning model too:** all 16 lattice transform-only failures use `polygon_area2` without abs (53/60 programs
  take the helper). Qwen3 thinking + K8 lost only 1–4 there. So reasoning protects against plausible-but-unneeded helpers, but not reliably
  against a needed helper with a hidden contract. Queued (queue_signthink.sh): Qwen3 32B/8B with thinking, K0 signed vs abs, to test this directly.


## 12:25: does thinking avoid the signed-area trap? (lattice, K0 = only `polygon_area2`, thinking on, T=0.7 s1, of 60)

| model | signed helper | abs helper |
|---|---|---|
| Qwen3-32B think | 59 (1 transform-only) | 59 (1 crash) |
| Qwen3-8B think | **52** (8 transform-only) | 60 |
| R1-Distill-Llama-70B (K8, T=0.6) | 42 (16 transform-only, all signed w/o abs) | – |
| (no thinking: 8B / 32B) | 2–3 / 9–15 | 14–15 / 46–49 |

- Qwen3 thinking mostly handles the sign (all 59/60 programs mention abs), 8B still slips on 8. R1-Distill is caught much more often.
  So reasoning reduces but does not remove the hidden-contract hazard; an unsigned helper removes it for every model.

**CVRP without documentation + thinking:** 14B .33 (18.5k tokens/program), 32B .03, R1-Distill-Llama-70B .00 (10.9k). With the snippet:
14B .97, 32B .97, R1 .90. **The fact, not more reasoning, is what fixes API-knowledge failures** (same as T4, now on a realistic problem
and a reasoning model).


## 13:25: E4 pre-registered similarity test (docs/prereg/PREREG_E4.md) + logit probe v2 (poc/logit_probe2.py)

**E4 (full table and verdicts in PREREG_E4.md).** P1 confirmed on hull only (HIGH−LOW −50 points at 8B and 32B; 14B −23), reversed on area2 at 32B;
P2 refuted (LOW helpers also cost 32B 15–27 points, partly via the `on_segment` dependency); P3 confirmed for hull (`polar_sort` called in
65–93% of HIGH programs, accuracy 97 → 8 / 83 → 6), refuted for area2 (no hull detour). Conclusion: one algorithm-naming helper is enough for
a near-total collapse, but a priori "similarity" labels do not predict harm across tasks.

**Logit probe v2: 180 sampled programs per condition (hull/area2/close), each teacher-forced under both prompts:**

| | 8B | 14B | 32B |
|---|---|---|---|
| preference shift (K8-style vs K0-style code, K8 vs K0 prompt), nats/token | **+0.71** | +0.54 | +0.40 |
| instances with a positive shift | 100% | 100% | 100% |
| K8 program, mean lp/token under K0 → K8 prompt | −0.55 → −0.02 | −0.44 → −0.03 | −0.36 → −0.07 |
| K0 program, mean lp/token under K0 → K8 prompt | −0.03 → −0.20 | −0.02 → −0.15 | −0.07 → −0.18 |
| Δ on K8 programs, first decile / last decile (nats per program) | +139 / +2 | +64 / +2 | +47 / +2 |
| Δ on K8 programs: helper-definition copies / own code | +433 / +14 | +144 / +30 | +122 / +16 |
| top-5 entropy per token, K0 program under K0 → K8 | .037 → .047 | .031 → .049 | .096 → .133 |
| top-5 entropy per token, K8 program under K0 → K8 | .103 → .027 | .066 → .042 | .167 → .103 |

- **The toolbox flips which program is "natural":** without the toolbox, the model's own K8 program loses 0.3–0.5 nats per token (≈1.4–1.7×
  per token, compounding to many orders of magnitude over a ~500-token program); with the toolbox, its K0 program loses 0.1–0.2 nats per token. The shift is positive for every one of 180 instances at every size, and it shrinks with model size
  (8B > 14B > 32B), matching the behavioural harm.
- **The decision is made at the top of the program.** Most of the shift sits in the first 10% of tokens and decays to ≈0 at the end;
  the tokens gaining most under K8 are the imports and names of the helper route (`functools` for polar_sort's `cmp_to_key`, `orient`, `dist`,
  `polar`, `convex`, `polygon`). Once the route is chosen, the rest of the program is about equally likely under both prompts.
- **Copying inflates whole-program scores:** most of the raw Δ is the verbatim helper definitions (+122 to +433 nats); the model's own code
  carries +14 to +30. (This was review item 9's concern about v1; v2 separates the two.)
- **Certainty, not confusion:** under the toolbox the helper-route program is generated with *lower* entropy (8B .103 → .027), while the
  textbook program becomes less certain. The toolbox does not make the model hesitant; it makes it confidently follow the helper route.


## Queued 13:30: does retrieval (RAG) fix the problems? (queue_rag.sh; 8B / 32B / Llama-70B)

- **CO, BM25 over a titled snippet library** (7 problem snippets + general CP-SAT reference + 8 extra API lines; query = problem text).
  Retrieval quality was checked offline first: with titles, top-1 is the right snippet for every instance (≈ the oracle condition), and top-3 adds a
  near-miss (CVRP → +TSP snippet; knapsack → +bin-packing) plus an unneeded API line. Without titles (code-only chunks), top-1 is an unneeded API
  line for 6 of 7 problems and the knapsack snippet is never in the top-3. Arms: titled top-1 / titled top-3 / code-only top-3.
- **Geometry, text hints instead of helper code** (`--algo_hint`): Pick's theorem for lattice, sweep line for rectunion, monotone chain for hull;
  hull also with the E4 HIGH helpers (polar_sort, collinear) + hint, to test whether a text hint counters the helper steering.


## 14:25: RAG results (queue_rag.sh)

**Optimization, BM25 retrieval over the snippet library** (opt rate; 360 main+held-out instances / 30 CVRP; solver arm, repair 2, T=0.7 s1):

| model | no doc | oracle snippet | titled top-1 | titled top-3 (+ near-miss + extra) | code-only top-3 (weak retriever) |
|---|---|---|---|---|---|
| 8B (6 problems) | .21 | .67 | .68 | .64 | .61 |
| 32B (6 problems) | .67 | .96 | **.97** | .93 (binpack .67 vs .93) | .90 (binpack .54) |
| Llama-70B (6 problems) | .43* | .87 | .85 | .83 | .85 |
| 8B CVRP | .00 | .03 | .00 | .13 | .00 |
| 32B CVRP | .23 | .83 | .70 | **.57** (CVRP + TSP snippet) | .53 |
| Llama-70B CVRP | .40 | .93 | .93 | .93 | .87 |
(*Llama no-doc main problems from the older n_inst-6 run, 192 instances.)

- **Precise retrieval ≈ the hand-written snippet:** with titled pages, top-1 is always the right snippet, and accuracy matches the oracle
  (32B .97 vs .96, 8B .68 vs .67, Llama .85 vs .87). So the T4 "oracle" fix is deployable when the documentation has good titles.
- **Extra retrieved chunks cost a little overall, a lot on specific problems:** top-3 adds a near-miss snippet. 32B bin packing .93 → .67
  (bin packing + vertex-cover snippet), 32B CVRP .83 → .57 (CVRP + TSP routing snippet). Precision matters more than recall, as in geometry.
- **Even a weak retriever beats no documentation by a wide margin** (8B .21 → .61, 32B .67 → .90): in optimization, a noisy reference is far
  better than none, except where a near-miss replaces the right page (the full-sheet CVRP case, .07).
- Llama-70B is the least sensitive to extra chunks (.83–.85 for all retrieval variants).

**Geometry: a TEXT algorithm hint instead of helper code** (correct of 60, T=0.7 s1, no toolbox unless stated):

| model | lattice: none → hint | rectunion: none → hint | hull: K0 / hint only | hull: HIGH helpers (polar_sort, collinear) → HIGH + hint |
|---|---|---|---|---|
| 8B | 12 → **59** | 8 → 29 | 59 / 60 | 4 → **58** (polar_sort called 41 → 0) |
| 32B | 44 → **59** | 22 → 47 | 50 / 55 | 3 → **52** (polar_sort 56 → 0) |
| Llama-70B | 0 → **55** | 0 → 18 | – / 47 | 28 → 33 (polar_sort 41 → 31) |

- **A one-sentence algorithm description does what helper code could not:** Pick's theorem takes the lattice task to 55–59 of 60 in both
  families (Llama-70B 0 → 55). The sweep-line hint helps less (rectunion 18–47): knowing the algorithm is not the same as implementing it.
- **A text hint overrides the helper steering for Qwen:** with the HIGH helpers present, adding "use Andrew's monotone chain" brings 8B from
  4 → 58 and 32B from 3 → 52, and `polar_sort` is no longer called at all. This is direct causal evidence that the harm comes from the
  *algorithm choice*: name the algorithm and the same helpers stop hurting. Llama-70B keeps following the helpers (31 of 60 still call polar_sort).
- These hints are oracle (hand-written per task). Queued (queue_selfhint.sh): the deployable versions, the model naming its own algorithm
  first (self-hint) and BM25 retrieval from an 11-entry algorithm library. Offline check: plain BM25 on the task text retrieves the right entry only
  for rectunion and closest pair; hull and lattice get "ray casting", area2 gets "Pick's theorem" (realistic misfires, not tuned).


## 15:25: non-oracle hints — the model's own plan (self-hint) and retrieved hints (queue_selfhint.sh; correct of 60, T=0.7 s1)

| model | lattice: none / oracle hint / self-hint / retrieved ("ray casting") | rectunion: none / oracle / self / retrieved ("sweep line", correct) | hull + HIGH helpers: none / oracle / self / retrieved ("ray casting") |
|---|---|---|---|
| 8B | 12 / 59 / **44** / 15 | 8 / 29 / 14 / **38** | 4 / 58 / 27 / 7 |
| 32B | 44 / 59 / **55** / **3** | 22 / 47 / 24 / 44 | 3 / 52 / 21 / 3 |
| Llama-70B | 0 / 55 / **0** / 0 | 0 / 18 / 4 / 14 | 28 / 33 / 40 / 33 (no helpers: 47) |

- **Self-hint works only when the model knows the right algorithm.** Asked to name the algorithm first, Qwen names Pick's theorem in 60/60
  plans and the lattice task improves (8B 12 → 44, 32B 44 → 55); Llama-70B names it in only 4/60 and stays at 0. You cannot self-retrieve
  knowledge you don't have. Plans cost ≈ 550 tokens (vs ≈ 1–8k for thinking).
- **Naming an algorithm is not the same as implementing it:** every rectunion plan names a sweep line, but accuracy barely moves (8 → 14,
  22 → 24); the hand-written hint, which spells out "merge the y-intervals per slab", does much better (29 / 47).
- **Self-planning can lock in the fragile algorithm.** For hull, 32B's own plan names the Graham scan in 60/60 (the textbook name), which
  matches the harmful `polar_sort` helper: it is still called in 52/60 and accuracy is 21 (vs 52 with the monotone-chain hint).
- **A wrong retrieved hint is destructive:** BM25 on the task text retrieves "ray casting" for lattice, and 32B drops from 44 to **3** of 60
  (it brute-forces with ray casting and mishandles the boundary). A correct retrieval (sweep line for rectunion) works as well as or better than the
  hand-written hint (8B 38 vs 29). A near-miss can carry a useful sub-fact: area2 with the retrieved Pick note (which says "exact integer
  shoelace, absolute value") goes 42 → 56 (8B), 56 → 59 (32B), 42 → 45 (Llama).
- Net: text hints are powerful in both directions. Retrieval quality decides the sign; self-hints help only within the model's own knowledge.

## E5 started (15:30): can robustness to irrelevant helpers be learned? (self-distillation, LoRA)

Plan: Qwen3-8B with thinking (robust) writes programs for 1800 TRAINING prompts on instances disjoint from all eval instances
(5 core tasks, K = 0/4/8, `--inst_prefix train-`); keep oracle-correct programs; LoRA-SFT Qwen3-8B *without thinking* on (prompt → program)
in two arms with equal size: (a) mixed K0/K4/K8 prompts, (b) clean K0 prompts only. Eval without thinking on the standard n=300 K0/K8
sets and the held-out tasks. Question: does the fast no-think model inherit the robustness (efficiency: thinking-level accuracy at no-think cost),
and does that require distractor-laden training prompts?


## 17:25: E5 results — robustness to irrelevant helpers CAN be distilled into the no-thinking model, but only task-specifically

Setup: Qwen3-8B with thinking wrote programs for 1,800 training prompts (instances disjoint from eval; 596 / 585 / 582 of 600 correct for K0 / K4 / K8).
LoRA r=16 on Qwen3-8B, 2 epochs, 600 examples each: **mixed** (200 each from K0 / K4 / K8 prompts) vs **clean** (K0 prompts only).
Train loss starts at ≈0.05 (self-distillation: the programs are already likely under the student). Eval without thinking, T=0.7 s1;
% correct on all 8 variants; paired differences vs base with 95% bootstrap CIs.

| eval set | base | clean LoRA | mixed LoRA | mixed − base |
|---|---|---|---|---|
| main 5 tasks, K0 (n=300) | 92.7 | 98.7 | **99.7** | +7.0 [+4.0, +10.3] |
| main 5 tasks, **K8** (n=300) | 76.0 | 75.3 | **97.7** | **+21.7 [+17.3, +26.3]** |
| held-out convex/tri/overlap, K0 (n=180) | 60.6 | **73.9** | 66.7 | +6.1 [−1.7, +13.3] |
| held-out, K8 (n=180) | 56.7 | 55.0 | 52.8 | −3.9 [−11.7, +3.3] |
| hard lattice/rectunion, no toolbox (n=120) | 22.5 | 13.3 | 31.7 | +9.2 [−0.9, +20.0] |
| CO scoped snippet (84 inst, opt rate) | .69 | .70 | .69 | 0 |

Per task under K8 (base / clean / mixed): hull 15 / 17 / **90**, close 82 / 97 / 100, area2 97 / 63 / 100, segs 87 / 100 / 98, pip 100 / 100 / 100.
Mean output tokens under K8: 808 / 676 / **350**; programs calling an offered distractor: 252 / 203 / **92** of 300.

- **Robustness is learnable, and it needs distractor-laden training prompts.** The mixed LoRA reaches 97.7 under K8, the level of full thinking
  (8B thinking K8 ≈ 97–98) at ≈ 350 output tokens instead of ≈ 6k, i.e. ~17× cheaper. The clean LoRA, trained on the same number of verified
  programs from the same teacher, gains nothing under K8 (−0.7). So it is not "better code" in general: the model learned to ignore helpers.
- **It does not transfer to unseen tasks.** On the held-out tasks with K8 the mixed LoRA is no better than base (52.8 vs 56.7; convex
  63 → 38). What was learned is "for these 5 tasks, keep the textbook program", not a general skill of ignoring irrelevant helpers.
  (Clean prompts do transfer some general coding habits: held-out K0 tri 15 → 55.)
- No collateral damage on optimization code (.69 / .70 / .69).
- Queued (queue_e5loto.sh): leave-one-task-out LoRAs (train on 4 tasks, eval the 5th) to measure transfer cleanly, plus base seed 2.


## 18:25: E5b leave-one-task-out (train the mixed LoRA on 4 tasks, eval the 5th; seeds 1–2, 60 programs × 2 per cell, % correct)

| held-out task | K0: base → LOTO (Δ [95% CI]) | K8: base → LOTO (Δ [95% CI]) | K8 with the task in training (mixed LoRA) |
|---|---|---|---|
| hull | 97 → **34** (−62.5 [−70.8, −52.5]) | 15 → 21 (+5.8 [−4.2, +15.0]) | 90 |
| area2 | 77 → 62 (−15.0 [−26.7, −3.3]) | 97 → 99 (+2.5) | 100 |
| pip | 100 → 100 | 100 → 99 | 100 |
| segs | 92 → 88 | 88 → 88 | 98 |
| close | 100 → 100 | 86 → **98** (+11.7 [+5.0, +18.3]) | 100 |
| pooled K8 | | 77.0 → 80.8 | 97.7 |

- **The robustness is task-specific, as the held-out-task result suggested:** with the task left out of training, K8 accuracy barely moves
  (pooled 77.0 → 80.8; only closest pair gains, +11.7), while including the task gives 90–100.
- **Narrow fine-tuning can damage an unseen task.** The LoRA trained without hull drops hull from 97 to 34 *on clean prompts*: 40 of its 41 correct
  programs are monotone chains, but of the 79 failures only 16 are (broken) monotone chains: 22 are Graham-scan variants and 41 other ad hoc loops. The fine-tune moved
  the model off its textbook idiom on a task it never trained on (area2 K0 also −15). Self-distillation on a few tasks is not a free efficiency
  win: it buys robustness where it trained and can cost accuracy elsewhere.
- Base model seed 2 replicates seed 1 (main K0 93.3 vs 92.7, K8 78.0 vs 76.0).
- Queued (queue_repl.sh): seed-2/3 replications of E5 mixed, the T8 text hints, and the RAG results.


## 19:25: replications (seeds 1–3 for hints, 1–2 for E5 and RAG); paired 95% CIs over instances × seeds

| result | before → after | Δ [95% CI] |
|---|---|---|
| hull with HIGH helpers → + monotone-chain hint, 8B (n=180) | 7.2 → 94.4 | +87.2 [+81.7, +91.7] |
| same, 32B | 5.0 → 87.8 | +82.8 [+77.2, +87.8] |
| same, Llama-70B | 46.7 → 59.4 | +12.8 [+3.3, +21.7] |
| lattice, no hint → Pick hint: 8B / 32B / Llama-70B | 19.4 / 71.1 / 0.0 → 99.4 / 98.9 / 86.7 | +80.0 / +27.8 / +86.7 |
| rectunion, no hint → sweep hint: 8B / 32B / Llama-70B | 18.9 / 43.3 / 0.6 → 55.0 / 76.1 / 30.0 | +36.1 / +32.8 / +29.4 |
| E5 mixed LoRA, main K8 (n=600) | 77.0 → 98.0 | +21.0 [+17.8, +24.3] |
| E5 mixed LoRA, main K0 (n=600) | 93.0 → 99.8 | +6.8 [+4.8, +9.0] |
| E5 mixed LoRA, held-out K8 (n=360) | 58.6 → 52.2 | **−6.4 [−12.2, −0.6]** |

RAG, 2 seeds (opt rate): 32B titled top-1 .965 (oracle snippet .956), top-3 .912 (bin packing .59 vs .89; CVRP .55 vs .78);
Llama-70B top-1 .846 / top-3 .838 (CVRP .97 / .93). All seed-1 conclusions hold; the E5 held-out effect is now a small but significant *loss*.


## 22:25: E5c (task diversity) and E5d (prompt-format generalization)

**E5c: 9-task leave-one-out** (mixed LoRA on the other 9 geometry tasks, 600 examples ≈ 55–80 per task; % correct; Δ vs base [95% CI];
K8 seeds 1–2, K0 seeds 1–2 for hull, seed 1 for convex/tri):

| unseen task | K0: base → 9-task LOTO | K8: base → 9-task LOTO | earlier: 4-task LOTO (hull) / 5-task mixed (convex, tri unseen) |
|---|---|---|---|
| hull | 97 → **28** (−68.3 [−76.7, −59.2]) | 15 → 10 (−5.0) | K0 97 → 34, K8 15 → 21 |
| convex | 70 → 58 (−11.7 [−28.3, +6.7]) | 68 → **34** (−33.3 [−44.2, −23.3]) | K0 70 → 62, K8 68 → 39 |
| tri | 15 → 7 (−8.3) | 12 → 28 (+15.0 [+5.0, +24.2]) | K0 15 → 42, K8 12 → 32 |

- **More task variety does not buy transfer.** Training on 9 tasks instead of 4 leaves the unseen task's K8 accuracy unchanged or worse, and the
  damage on clean hull prompts stays (97 → 28). Convex under K8 drops by a third in both versions. Only `tri`, where the base model is very weak
  (12–15), improves, plausibly from general exact-integer habits rather than helper robustness.

**E5d: is the in-task robustness tied to the training prompt format?** (main 5 tasks, n=300, s1; base → E5 mixed LoRA)

| condition (never seen in training) | base → mixed | Δ [95% CI] |
|---|---|---|
| neutral header ("available", no instruction), K8 | 78 → 97 | +19.3 [+15.0, +24.0] |
| K = 10 (more helpers than any training prompt) | 77 → 98 | +21.0 [+16.0, +26.0] |
| 6 unrelated (non-geometry) helpers | 94 → 100 | +6.0 [+3.3, +9.0] |
| prelude header (helpers pre-defined), K8 | 78 → 96 | +18.0 [+13.7, +22.3] |

- **Within the trained tasks the robustness is format-independent**: other headers, more helpers and unrelated helpers all keep the gain. So
  the LoRA did not memorise a prompt template; it learned, per task, to keep the robust program whatever the toolbox looks like.
- **E5 summary:** robustness to irrelevant helpers distils into the fast model *per task* (+21 points, thinking-level, ≈17× fewer tokens, robust
  to prompt format), but neither 4 nor 9 training tasks give transfer to an unseen task, and narrow fine-tuning repeatedly damages fragile
  unseen tasks (hull 97 → 28–34 on clean prompts, convex K8 68 → 34–39). Practical reading: distil for the task family you deploy on,
  and re-validate every other task.


## 23:25: E5e — is the damage an over-training effect? (4-task leave-hull-out LoRA, lighter training; seed 1, % correct)

| training | unseen hull K0 | unseen hull K8 | 4 trained tasks under K8 (in-task gain; base 91.2) |
|---|---|---|---|
| base (no LoRA) | 98 | 15 | 91.2 |
| full: r=16, lr 1e-4, 2 epochs, 600 ex. (E5b) | 35 | 22 | (5-task mixed LoRA: 99.6) |
| A: 1 epoch | 32 | 23 | 96.2 |
| B: r=4, lr 5e-5, 1 epoch | **100** | 17 | **81.2** (area2 97 → 35: prints the area instead of twice the area) |
| C: 150 examples, 2 epochs | 70 | 17 | 94.6 |

- **Damage and gain move together.** The light LoRA (B) leaves hull intact but gives no in-task robustness, and it even breaks area2
  (39 of 60 programs divide by 2, misreading "twice the area"); half the steps (A) keeps the gain and the damage; a quarter of the data (C)
  sits in between. No setting tried gives the gain without side effects: any update strong enough to change the helper behaviour also moves
  nearby task idioms. Fine-tuning for robustness needs task-wide re-validation (or replay data from the tasks that must not change).

## New family: OpenAI gpt-oss (20b / 120b) serves on vLLM 0.10.2 (A100), with adjustable reasoning effort

`poc/llm.py` now forwards `POC_REASONING_EFFORT` (low/medium/high) as `reasoning_effort`. Smoke test (20b, convex-hull prompt): low effort
641 tokens / 6 s, medium 807 tokens / 5 s, both return a clean ```python block (reasoning in a separate channel). Queued next: the core
suite on gpt-oss-20b/120b (review item 5, a third model family and a natively reasoning one).


## 00:25: gpt-oss results (third family, natively reasoning; T=0.7 s1)

**Geometry** (% correct, n=300; tokens = mean output incl. reasoning):

| model / effort | K0 | K8 | Δ [95% CI] | tokens K0 / K8 | hard: lattice / rectunion (of 60) | lattice + signed helper (of 60) |
|---|---|---|---|---|---|---|
| 20b low | 99.3 | 98.3 | −1.0 [−2.7, +0.7] | 428 / 877 | 60 / 57 | 60 |
| 20b medium | 98.7 | 99.3 | +0.7 [−1.0, +2.3] | 1266 / 1319 | 60 / 59 | 60 |
| 120b low | 99.3 | (94.7)* | | 688 / 955 | 56 / 58 | 58 |
| 120b medium | 99.7 | (86.7)* | | 1277 / 1424 | 60 / 60 | 58 |
*120b K8 is **invalid as measured**: 16 / 38 programs were scored "no code" because the answer ended with an extra unbalanced fence
("```\n```") that broke `last_block`'s fence pairing. A scan of all 79,260 stored geometry rows finds 57 such rows in total, 54 of them in
these two files, so no earlier result is affected. `last_block` now falls back to the last tagged opening fence; 120b K8 is being re-run.

- **gpt-oss is robust to irrelevant helpers even at low effort** (20b: −1.0 / +0.7), solves both hard tasks (56–60 of 60, where non-reasoning
  Qwen/Llama score 0–44), and does not fall into the signed-area trap (58–60 of 60). Low effort costs ≈ 430–880 tokens, about the cost of a
  non-thinking Qwen program, so a natively reasoning model gives the robustness of Qwen thinking at non-thinking cost.

**Optimization** (opt rate; 6 problems, n_inst 6 = 120 instances; CVRP 30): no doc → scoped snippet

| model / effort | 6 problems | CVRP |
|---|---|---|
| 20b low | .93 → **1.00** | .67 → .93 |
| 20b medium | .94 → **1.00** | .80 → **1.00** |
| 120b low | .95 → **1.00** | .87 → **1.00** |
| 120b medium | **1.00** (no doc) | (running) |

- gpt-oss knows OR-Tools far better than Qwen/Llama (no doc .93–1.00 vs .21–.67), yet the snippet still closes the remaining gap to 1.00
  (CVRP .67–.87 → .93–1.00). The "state the API fact" fix holds for the strongest family tested, with less headroom.


## 01:25: gpt-oss-120b K8 re-run with the fixed extractor; high effort

- 120b K8 after the `last_block` fix: low 93.3 (Δ −6.0 [−9.0, −3.3]), medium 86.0 (Δ −13.7 [−17.7, −10.0]); still 17 / 40 rows without an
  extractable code block, so the fence fallback did not cover these cases. Diagnosing with raw outputs (re-sampling the failing prompts);
  until then the 120b K8 drop is **not** counted as a helper effect.
- **20b high effort runs away:** 80 of 300 K0 programs hit the 24k-token cap inside the reasoning (finish = length, no answer); the 220 that
  finish are all correct. Mean 11.7k tokens (median 7.8k). High effort buys nothing here and costs 10–25× the tokens of low effort.
- 120b medium CVRP: no doc .97, snippet 1.00.
- **Cause of the remaining 120b "no code" rows found (02:05):** the answer opens the code block twice ("```python\n```python\n<code>```\n```").
  The fence regex then pairs the two openings into an EMPTY python block, which `last_block` returned as the program. Fix: skip empty
  blocks, then the tagged-fence fallback recovers the code (verified on the captured failing output: 1,346-char program extracted). Only
  57 of 79,260 stored geometry rows have no code at all, so earlier models are unaffected. 120b K8 low/medium are re-run (queue_ossfix2.sh).


## 02:25: gpt-oss reasoning-effort frontier + documentation variants

**Effort frontier, geometry K0 (n=300; % correct @ mean output tokens; capped = reasoning hit the token limit, no answer):**

| model | low | medium | high |
|---|---|---|---|
| 20b | 99.3 @ 0.43k | 98.7 @ 1.3k | **73.3 @ 11.7k** (80 capped at 24k; all 220 finished programs correct) |
| 20b, K8 | 98.3 @ 0.88k | 99.3 @ 1.3k | 76.0 @ 12.7k (72 capped) |
| 20b, hard tasks (of 120) | 117 | 119 | 80 (39 capped) |
| 120b | 99.3 @ 0.69k | 99.7 @ 1.3k | 99.3 @ 4.9k (2 capped) |

- **Low effort is the efficient point**; high effort makes 20b reason without stopping in about a quarter of the problems. In accuracy per token,
  gpt-oss-20b low (≈ 99% at ≈ 0.4–0.9k tokens) beats every Qwen/Llama configuration we measured, including Qwen3 thinking (≈ 97% at ≈ 6k).

**Documentation for a strong model (gpt-oss-20b low; opt rate, 6 problems / CVRP):** no doc .93 / .67, full sheet .97 / .93, BM25 top-3
(with near-misses) .98 / .97, scoped snippet 1.00 / .93. Unlike Qwen-32B (near-miss top-3 cost up to 26 points), the strong model is not
hurt by extra or near-miss chunks; any relevant reference helps.


## 03:25: gpt-oss-120b K8 after the second extractor fix — the "helper harm" was entirely an extraction artifact

| model / effort | K0 | K8 (fixed extractor) | Δ [95% CI] | no-code rows |
|---|---|---|---|---|
| 120b low | 99.3 | 98.7 | −0.7 [−2.3, +1.0] | 0 (was 17) |
| 120b medium | 99.7 | 99.7 | 0.0 [−1.0, +1.0] | 0 (was 40) |
| 20b low, seed 2 | 98.7 | 98.3 | −0.3 [−2.3, +1.7] | 0 |
| 20b medium, seed 2 | 99.3 | 98.7 | −0.7 [−2.3, +1.0] | 0 |

- The earlier 120b K8 numbers (94.7 / 86.7, then 93.3 / 86.0) are **retracted**: they were the doubled-fence extraction bug, not the model.
  **gpt-oss (both sizes, all efforts that finish) is not hurt by irrelevant helpers.** Lesson for the harness: every new model family needs an
  extraction audit (rows with no code, by finish reason) before its numbers are trusted.
- Seed-2 CO for 20b replicates (no doc → snippet: low .93 → .98, CVRP .60 → 1.00; medium .97 → 1.00, CVRP .80 → 1.00).

## 03:45: polygon clipping task added ("clip", review item 3 "still open: polygon clipping")

Twice the exact area of the intersection of two convex polygons, printed as an irreducible fraction p/q (all 60 identity answers are
non-integral). Oracle = Sutherland–Hodgman with `Fraction`; verified symmetric (A∩B = B∩A) and against Monte-Carlo estimates on 60/60;
all 8 variants consistent (scale ×9 handled in the MR check; degenerate = exact vertex touch → 0). Reference passthrough 480/480, MR
false alarms 0/60. Runs queued (queue_clip.sh) on Qwen 8B/32B, gpt-oss-20b low, Llama-70B: no toolbox ×3 seeds, K0, K8, text hint, thinking.


## 04:25: polygon clipping results (first pass; correct of 60 on all 8 variants, T=0.7)

| model | no toolbox s1/s2/s3 | K0 (orient) | K8 | text hint (Sutherland–Hodgman) | thinking | MR-select over 3 samples |
|---|---|---|---|---|---|---|
| Qwen3-8B | 0 / 0 / 0 | 0 | 0 | 0 | **20** (15.6k tok) | 0 |
| Qwen3-32B | 0 / 0 / 0 | 0 | 2 | 0 | (running) | 0 |
| gpt-oss-20b low | 15 / 16 / 12 | 14 | 13 | **41** | – | **28** (= oracle-any 28: every solvable instance found, 0 wrong picks) |

- **The hardest task so far**: Qwen without thinking solves none of 360 programs in any condition, even with the algorithm spelled out (the
  hint makes every program use `Fraction`, but the clipping logic is still wrong: e.g. 32B returns 18995280751471724234/17378631478774559 for 69721/85).
  Thinking gets 8B to 20/60.
- **gpt-oss fails on orientation, which the metamorphic check catches.** 35 of its 45 failures (s1) are transform-only: correct on the original
  polygons, 0 on the mirrored / reversed ones, because the program assumes counter-clockwise input (the same hidden-orientation hazard as the
  signed-area trap). Since the failure is variant-dependent, MR-select over 3 samples nearly doubles accuracy (28 vs 12–16).
- The text hint (which says "orient both polygons counter-clockwise") takes gpt-oss from 15 to 41: it names exactly the step the model skips.
- 120b high K8 (fixed extractor): 294/300 (6 capped). Queued (queue_clip2.sh): hint + MR together, gpt-oss medium effort, 120b.


## 05:25: polygon clipping — fixes compose (correct of 60; seeds 1/2/3; MR = metamorphic selection over the 3 seeds)

| model | no toolbox | + hint | MR-select (no hint) | **hint + MR-select** | tokens/program (no hint / hint) |
|---|---|---|---|---|---|
| gpt-oss-20b low | 15 / 16 / 12 | 41 / 46 / 45 | 28 | **59** | 948 / 925 |
| gpt-oss-20b medium | 52 / 51 / 50 | 57 / 60 / 57 | 59 | **60** | 2520 / 2335 |
| gpt-oss-120b low | 28 / 29 / 24 | 58 / 60 / 60 | 51 | **60** | 1680 / 1336 |
| gpt-oss-120b medium | 54 / 50 / 53 | 54 / 60 / 60 | 60 | **60** | 3652 / 3324 |
| Qwen3-32B | 0 / 0 / 0 | 0 | 0 | – | thinking: 24 (14.4k tok) |
| Llama-70B | 1 / 0 / 0 | 2 | – | – | – |

- **The three cheap fixes compose on the hardest task:** gpt-oss-20b at low effort goes 14 (single) → 44 (+ one-sentence hint) → **59 / 60**
  (+ hint + 3 samples with the label-free metamorphic check) at ≈ 2.8k tokens in total, matching medium effort + check (59) and beating a
  single medium-effort program (51) at similar cost. The check never picks a wrong program (MR-select = oracle-any in every row).
- The orientation bug (transform-only failures: 35 → 15 → 0–1) is exactly what the hint names and what the check detects.
- Non-reasoning models are at the floor (Qwen-32B 0/180, Llama-70B 1/180) and the hint does not lift them; Qwen thinking reaches 20–24.

## 05:50: VRPTW added (review item 3, "time windows")

Capacitated VRP with time windows (service 10, travel time = rounded distance, return by horizon H; windows built around a greedy schedule so
every instance is feasible). Exact CP-SAT reference (multiple circuits + load + arrival-time propagation), all 30 proven optimal; verified
against brute force on 8/8 six-customer instances. A correct OR-Tools program (time dimension + capacity dimension) is optimal on 20/20
through the harness. New `--api_doc_as` flag gives a near-miss reference (the CVRP snippet, which lacks the time dimension). Runs queued
(queue_vrptw.sh): Qwen 8B/32B, Llama-70B, gpt-oss-20b low × no doc / full sheet / CVRP snippet / VRPTW snippet ×3 / snippet + thinking.


## 06:25: VRPTW results (30 instances, opt rate; feasible rate in brackets; best-of-3 = label-free min objective over snippet seeds 1–3)

| model | no doc | full sheet | near-miss CVRP snippet | VRPTW snippet s1/s2/s3 | best-of-3 | snippet + thinking |
|---|---|---|---|---|---|---|
| Qwen3-8B | 0 (0) | 0 (0) | 0 (0) | 0 / 0 / 0 | 0 | 0 |
| Qwen3-32B | 0 (0) | 0 (0) | 0 (0) | .27 / .10 / .27 (feas .47–.60) | .47 | (running) |
| Llama-70B | 0 (.03) | 0 (.07) | 0 (.07) | **.60 / .77 / .60** | **.93** | – |
| gpt-oss-20b low | .10 (.23) | .07 | .07 | .13 / .07 / .17 | .37 | – |

- **Only the exact snippet works; a near-miss reference is as useless as none.** The CVRP snippet (same routing API, no time dimension) gives
  0 for every non-reasoning model; the full sheet too. Llama-70B goes 0 → .60–.77 with the VRPTW snippet and .93 with best-of-3; Qwen-32B
  0 → .10–.27 (.47). Failures without it are invented/misused time-dimension calls (`GetDimension…`, `AddDimension` argument errors).
- **gpt-oss-20b (low) fails on input format, not on the API:** 23/30 snippet programs read only 4 of the 5 header fields (`n capacity K
  horizon`, skipping the stated `service`), so horizon = 10 and the first time-window `SetRange` raises "CP Solver fail". A stated input
  format skimmed at low effort, the same kind of hidden-assumption error as its counter-clockwise assumption in clipping. Queued: gpt-oss
  medium effort and 120b (queue_vrptw2.sh) to see whether more reasoning fixes it.


## 07:35: VRPTW follow-up (queue_vrptw2): more reasoning helps 20b, the larger 120b is worse; the cause is one skipped header field

opt rate of 30 (feasible in brackets); best-of-3 = label-free min objective over the 3 snippet seeds. Mean output tokens incl. repairs.

| model | no doc | VRPTW snippet s1 / s2 / s3 | best-of-3 | programs that parse `service` (snippet runs) | tokens |
|---|---|---|---|---|---|
| gpt-oss-20b low (06:25) | .10 (.23) | .13 / .07 / .17 | .37 | 7 / 90 | ~4.5k |
| **gpt-oss-20b medium** | .33 (.50) | **.70 / .57 / .63** | **.90** | 66 / 90 | 8.8–10.2k |
| gpt-oss-120b low | .07 (.07) | 0 / 0 / 0 | 0 | 0 / 90 | 4.5k |
| gpt-oss-120b medium | .13 (.13) | .07 / .03 / (s3 running) | – | 3 / 60 | 9.8k |
| Qwen3-32B snippet + thinking | – | .10 (.13), 9/30 no output | – | – | 23k |

- **The 120b is not worse at the solver API; it skips a stated input field.** The prompt says the first line is `n capacity K service
  horizon`; 120b programs (both efforts) almost all read `n capacity K horizon` (their own docstrings restate the 4-field format) and
  hard-code `SERVICE_TIME = 10`. The horizon then reads as 10, the first time-window `SetRange` makes the model infeasible, and OR-Tools
  raises "CP Solver fail". Two repair rounds with that traceback never fix it (the message does not point at parsing).
- **Counterfactual check (harness-side, CPU):** re-running the failing programs on the same instance with the `service` field removed from
  the header turns 120b-low 23/27 and 120b-medium 20/22 "CP Solver fail" programs **optimal** (20b-low: 14/23). So the routing models
  are right; one misread field is the entire failure. Prompt and harness checked: the format string and stdin both have 5 fields.
- 20b at medium effort mostly reads the field (66/90) and reaches .57–.70, .90 with best-of-3, matching Llama-70B (.60–.77, .93).
- Qwen3-32B with thinking is worse than without (.10 vs .10–.27; 9/30 traces end without code at 23k tokens).
- Interpretation: a strong prior for the "usual" format (service time as a constant, as in most VRPTW write-ups) overrides the stated
  spec, and more scale does not help. Queued (queue_vrptw3.sh, `--show_stdin`): the same arms with the instance's literal stdin appended
  to the prompt, to test whether a concrete example of the format removes the error.

## 07:50: showing the literal input fixes the skipped field (gpt-oss-20b low, VRPTW, `--show_stdin`); GPUs stopped by the user

| gpt-oss-20b low | no doc | snippet s1 / s2 / s3 | best-of-3 | programs parsing `service` | tokens |
|---|---|---|---|---|---|
| format in prose only (06:25) | .10 (.23) | .13 / .07 / .17 | .37 | 7 / 90 | ~4.5k |
| **+ instance stdin in the prompt** | .33 (.63) | **.90 / .97 / .87** | **1.00** | 81 / 90 | 2.0–2.4k |
| medium effort, prose only (for reference) | .33 (.50) | .70 / .57 / .63 | .90 | 66 / 90 | 8.8–10.2k |

- **One concrete example of the input removes the error.** With the 5-number first line visible, 81/90 programs read `service`, "CP Solver
  fail" drops from 21–23 to 1–4 per run, and the snippet runs go from .07–.17 to .87–.97 (best-of-3 30/30), at half the tokens of the
  low-effort prose runs and a quarter of medium effort. A cheaper and stronger fix than more reasoning effort.
- Without the snippet the example helps feasibility (.23 → .63) but the time-dimension API is still the bottleneck (opt .33): the two fixes
  address different errors (format fact vs API fact) and compose.
- The 120b `--show_stdin` lane was stopped by the user before it produced results (W_cooss120low_doctask_ex_s1/s2 partial, discard).
  All our servers and queues are down (07:50); the hourly loop is cancelled.


## 2026-10-13 12:10: server 2 (new machine): environment rebuilt, harness and one known number reproduced

- **Machine:** 8 × RTX PRO 6000 Blackwell (96 GB); this project uses GPUs 0–3 (user assignment). Serving with **vLLM 0.22.0** (torch 2.11,
  cu130, base conda python) instead of 0.10.2; client venv `/root/venvs/llm_algo_poc` rebuilt (openai 3.29, ortools 9.15.6755, numpy,
  matplotlib), so the ~150 hard-coded client paths still work. Changes: `poc/serve_gpu.sh` (no `--disable-log-requests` in 0.22,
  `VLLM_USE_FLASHINFER_SAMPLER=0` needed on Blackwell, `POC_PYLIB` optional), `poc/start_server.sh` calls `bash poc/serve_gpu.sh`
  (the CIFS copy has no exec bits; call every script with `bash`). Qwen3-32B-AWQ downloaded to /SSD/huggingface (the bf16 32B there is a
  different model; all 32B numbers stay AWQ). Ports 8040–8049 on this server.
- **Harness check** (`poc/sanity_check.py 30`): reference passthrough 480/480 on all 11 geometry tasks, MR false alarms 0/60 everywhere;
  the known "simple polygons self-intersect" generator defect reproduces exactly (area2 53/60, pip 49/60, convex 25/60; labels unaffected,
  see the review-item-7 entry).
- **Known number reproduced on the new stack:** gpt-oss-20b low, VRPTW, snippet + literal stdin, seed 1 (`S2_W_cooss20low_doctask_ex_s1`):
  **27/30 optimal** (old server: 27/30), 2,206 vs 2,228 mean output tokens, 2 "CP Solver fail" in both.
- New CPU analysis `poc/analyze_vrptw_stdin.py`: per run opt/feasible/tokens, label-free best-of-3, and the input-format counterfactual
  (each final program is re-run with the `service` field removed from the header; "skips service" = fails on the real input but is feasible
  on the 4-field one). On the old gpt-oss-20b-low runs: prose format 18 / 21 / 19 of 30 programs skip the field; with the literal stdin
  2 / 1 / 2. Old numbers re-derived exactly (.13/.07/.17, best-of-3 11/30; with stdin .90/.97/.87, best-of-3 30/30).
- Running (queue_s2_vrptw.sh): HANDOFF step 2, `--show_stdin` for gpt-oss-120b low/medium, gpt-oss-20b medium, Qwen3-32B-AWQ, Llama-3.3-70B;
  each lane first re-runs its old prose-only snippet seed 1 as a same-stack control.


## 2026-10-13 12:15: PRE-REGISTRATION C1 (written before any run): is the model's own confidence a label-free program selector?

**Question (HANDOFF step 5).** Token log-probs come free with generation. Do they tell correct from wrong programs, and can they replace or
complement the metamorphic check (MR-select), which needs k × 6 program executions? Prior work ranks code samples by mean log-prob
(Codex paper, Chen et al. 2021; Coder-Reviewer reranking, Zhang et al. 2023) and finds code LMs poorly calibrated (Spiess et al. 2024);
our angle is the contrast between random slips and the helper-induced systematic errors of F1.

**Design.** Qwen3-8B (bf16), no thinking, `--stdlib`, T = 0.7, top-p 0.95, "should use" header. Core 5 tasks × 2 sizes × 30 instances
(300 programs per seed) with K = 0 (needed helpers only) and K = 8 (8 related extra helpers); hard tasks lattice + rectunion without a
toolbox (120 per seed). Seeds 1–3. The raw log-prob of every sampled token is stored (`run_geo_cross.py --logprobs`; vLLM raw logprobs).
Scores fixed in advance: (a) mean token log-prob of the whole reply (primary), (b) mean over the code-block tokens, (c) minimum token
log-prob inside the code block.
**Metrics.** AUROC of each score for "correct on all 8 variants", computed within each task and averaged over tasks (primary; pooled
AUROC is confounded by task difficulty and program length), with bootstrap CIs over instances. Selection among the 3 seeds per instance:
max-confidence vs mean single sample vs MR-select (`poc/mr_select.py` rule) vs oracle-any; hybrid = MR-consistent candidates first, ties and
"no consistent candidate" broken by confidence.
**Predictions.**
- P1: K0 (independent slips): macro AUROC(a) ≥ 0.60; max-confidence selection beats the mean single sample but not MR-select.
- P2: K8, hull (systematic, helper-induced errors): AUROC(a) ≤ 0.55 within hull; the toolbox raises the probability of the wrong
  helper-route program (logit probe: +0.40 to +0.71 nats/token), so confidence cannot flag it.
- P3: hybrid ≥ MR-select in every condition.
- P4 (uncertain): on the hard tasks confidence is uninformative (macro AUROC < 0.60), because the wrong algorithm recurs in every sample.
All four are reported whichever way they come out. Same-stack sanity: K0 / K8 seed-1 accuracy should be near the old 92 / 77.


## 2026-10-13 12:15: C1 results: the model's own confidence is NOT a substitute for the metamorphic check (pre-registered 12:15)

Qwen3-8B, no thinking, 3 seeds (`S2_C1_geox8b_{dis0,dis8,hard}_t07s{1,2,3}`; `poc/analyze_c1.py`). Same-stack sanity: K0 92.3%, K8 77.3%
(old server 92 / 77). Confidence = mean raw log-prob of the sampled reply tokens (score a; b = code tokens only and c = min token gave
the same picture). AUROC within task, averaged over tasks (macro), 95% bootstrap CI over instances:

| condition | programs correct | macro AUROC (a) | per task | single sample | max-confidence of 3 | MR-select of 3 | hybrid | oracle-any |
|---|---|---|---|---|---|---|---|---|
| K0 (needed helpers only) | 831/900 | **0.68** [0.63, 0.73] | hull .96, area2 .61, segs .46 (pip, close all correct) | 92.3 | 93.3 | **99.3** | 99.0 | 100 |
| K8 (8 extra helpers) | 696/900 | 0.57 [0.49, 0.66] | **hull .43**, area2 .82, close .52, segs .52 | 77.3 | 78.7 | **83.0** | 83.7 | 85.7 |
| hard (lattice, rectunion) | 61/360 | **0.40** [0.33, 0.47] | lattice .31, rectunion .49 | 16.9 | **13.3** | **33.3** | 34.2 | 41.7 |

Selection differences (paired, 95% CI): max-confidence − single +1.0 [−1.1, +3.1] (K0), +1.3 [−0.9, +3.6] (K8), −3.6 [−8.3, +1.1] (hard);
MR − max-confidence +6.0 [+3.3, +9.0], +4.3 [+2.0, +7.0], +20.0 [+12.5, +28.3]; hybrid − MR −0.3 [−1.0, 0.0], +0.7 [0.0, +1.7], +0.8 [−4.2, +5.8].

- **P1 half confirmed:** confidence does separate correct from wrong programs on clean prompts (macro AUROC 0.68 ≥ 0.60; hull 0.96), but
  picking the most confident of 3 programs is not significantly better than one sample (+1.0), while MR-select gains +7.0.
- **P2 confirmed:** on hull under 8 extra helpers, confidence points the wrong way (AUROC 0.43). The wrong programs, mostly Graham scans on
  the offered `polar_sort`, are *more* probable than the correct ones (mean log-prob −0.018 for wrong programs that call `polar_sort` vs
  −0.023 for correct programs), as the logit probe predicted: the toolbox raises the probability of the wrong route.
- **P4 confirmed, and worse than "uninformative":** on the hard tasks confidence is anti-correlated with correctness (lattice 0.31) and
  choosing the most confident program loses 3.6 points. Reading the most confident wrong programs: degenerate repetition (the same line
  `gcd = abs(dx) if dx != 0 else abs(dy)` repeated until the program breaks) and long boiler-plate brute-force code; both are highly
  predictable token by token. Excluding the 6 truncated replies changes nothing (0.41).
- **P3 not confirmed for K0** (hybrid 99.0 vs MR 99.3, one instance), holds on K8 / hard, and the gains are ≤ 1 point everywhere:
  confidence adds nothing useful to the metamorphic check.
- **Reading:** token confidence measures how *typical* a program is for the model, not whether it is right. It is weakest exactly where
  the errors are systematic (helper-induced routes, wrong algorithms on hard tasks), which is also where sampling + checking struggles,
  so it cannot fill that gap. The executable check costs ≈ 6 short CPU runs per candidate and wins in every condition.


## 2026-10-13 12:30: HANDOFF step 2 done: the literal stdin fixes the skipped VRPTW field for every gpt-oss setting (server 2)

VRPTW, 30 instances, opt rate (feasible), solver arm, repair 2, T = 0.7; `poc/analyze_vrptw_stdin.py`. "Snippet" = the exact VRPTW
OR-Tools snippet; "+ stdin" = the instance's literal input appended (`--show_stdin`). Same-stack control = the old prose-only snippet seed 1
re-run on vLLM 0.22: identical opt counts to the old server for every model (20b-medium 21, 120b-low 0, Qwen3-32B 8, Llama-70B 18).
"skips service" = the input-format counterfactual (fails on the real input, feasible with the field removed).

| model | snippet, prose only (s1) | snippet + stdin s1 / s2 / s3 | best-of-3 | skips `service`: prose → stdin | tokens: prose → stdin | no doc + stdin |
|---|---|---|---|---|---|---|
| gpt-oss-20b low | .13 / .07 / .17 (old) | .90 / .90 / .80 | 1.00 | 18–21 → 2–3 of 30 | 4.8k → 2.2k | .33 (old) |
| gpt-oss-20b medium | .70 | **.97 / 1.00 / .90** | 1.00 | 7 → 0 | 8.3k → 3.9k | .50 |
| gpt-oss-120b low | **0** | **.97 / .97 / 1.00** | 1.00 | 29 → 0–1 | 4.8k → 1.7k | **.70** |
| gpt-oss-120b medium | .07 | **1.00 / 1.00 / 1.00** | 1.00 | 28 → 0 | 10.7k → 3.7k | .77 |
| Qwen3-32B-AWQ | .27 | .37 / .37 / .50 | .83 (prose .47) | 0 → 0 (fails on the API: 11 → 3–13 other failures) | 2.7k → 2.6k | 0 |
| Llama-3.3-70B | .60 | .73 / .67 / .77 | .97 (prose .93) | 2 → 0 | 1.5k → 1.2k | 0 |

- **One concrete input example removes the format error completely for gpt-oss**, at both sizes and both efforts: 120b goes from 0–.07 to
  .97–1.00 with a third of the tokens. The larger model was not worse at routing; it was the one that most strongly overrode the stated
  input format with the "usual" one, and the example overrides that prior.
- Qwen3-32B and Llama-70B rarely skip the field; for them the example helps less (+.10 to +.23 single, best-of-3 .83 / .97) because
  their remaining failures are API errors, which only the snippet addresses. Without the snippet they stay at 0 even with the example,
  while gpt-oss reaches .50–.77 (it knows the routing API).
- Fix-to-error matching again (F4): format fact → show the input; API fact → show the snippet; the two compose.


## 2026-10-13 12:35: E2 results (pre-registered in docs/prereg/PREREG_E2.md): F2 replicates strongly on a new task, F1 only partly

New tasks: delaunay (count triangles of a given triangulation whose circumcircle strictly contains a point) and diameter (squared
farthest-pair distance); Qwen3-8B, Qwen3-32B-AWQ (no thinking), gpt-oss-20b low; 2 seeds × 60 programs per cell. Full tables in the
pre-registration file; `poc/analyze_e2.py`.
- **F2 (hidden contract) replicates:** with the needed `in_circle` helper whose comment says (tersely) that it assumes a counter-clockwise
  triangle, Qwen3-8B / 32B get 1 / 3 of 120 right; the same helper made orientation-free gives 109 / 106 (+90 / +86 points). 92% / 97% of
  the failures are right on every orientation-preserving variant and wrong only on mirror / permute: the programs never orient the
  triangle. A spelled-out warning recovers 16% of the gap at 8B but 75% at 32B. For 32B the terse helper is worse than no helper at all
  (3 vs 55). gpt-oss-20b low is not affected (118 vs 117).
- **F1 (algorithm steering) only partly:** on diameter, 32B switches to the offered hull code in 97% of programs (HIGH) and loses 21.7
  points vs no toolbox, but the "non-suggestive" LOW helpers hurt even more (−46.7): 64 of 66 LOW failures read every input line as a
  point and ignore the stated count line (counterfactual: correct once that line is removed), and 53 of them call none of the helpers.
  So irrelevant helpers also derail **input-format adherence**, the same failure as the skipped VRPTW field. 8B keeps brute force under
  both toolboxes and is unaffected; gpt-oss −3.3.

## 2026-10-13 12:40: PRE-REGISTRATION F3x (before running): does the VRPTW format fix also fix the geometry format failure?

E2 found that Qwen3-32B-AWQ under the LOW toolbox on diameter fails 66/120, 64 of them by ignoring the stated count line. Test: the same
cells (diameter K0 and LOW, seeds 1–2) with the instance's literal stdin appended (`run_geo_cross.py --show_stdin`, same text as
run_co's). Predictions: (1) count-line failures under LOW drop from 64 to ≤ 5; (2) LOW accuracy rises to within 5 points of K0 with the
example; (3) HIGH (not re-run) is not the point. If (1) fails, the format failure is not a missing-example problem.

## 2026-10-13 12:50: F3x result: the same input example also fixes the geometry format failure (both predictions confirmed)

Qwen3-32B-AWQ, diameter, 2 seeds × 60, with the instance's literal stdin appended (`S2_F3x_geox32b_diam_{k0,low}_ex_t07s{1,2}`):
K0 110 → **120/120**; LOW toolbox 54 → **119/120**; count-line failures under LOW 64 → **0** (the one remaining failure is a crash);
mean tokens 255 → 314. So the "irrelevant helpers break input parsing" effect of E2 is entirely a format-attention failure, and the fix is
the same one that rescued gpt-oss on VRPTW: show one concrete input. This makes "show the literal input" a cross-domain fix for
format errors (CO and CG), next to "state the API fact" (F3) and "name the algorithm" (F1).

## 2026-10-13 12:55: CORRECTION: figures re-scored packaging-free (poc/rescore_figs.py, results/figs_packaging_free.json)

HANDOFF step 3. Every K0 → K8 number in figs 2, 4, 7, 8 is now scored the same way (stored programs re-run with the offered helpers
pre-defined, so a program that calls a helper without copying it is judged on its logic); paired 95% CIs over instances, seeds kept together.
- **Qwen3-1.7B (no thinking): −35.7 as measured → +0.3 [−7.0, +7.7] packaging-free.** 185 of its 214 K8 crashes were copy failures
  (mostly correct programs calling `orient` / `dist2` / `on_segment` without copying them). The near-zero total hides opposite per-task
  effects (of 60, K0 → K8): hull 49 → 17, area2 60 → 43, but close 29 → 57 and segs 1 → 18. The earlier reading "helper harm grows as
  models get weaker" relied on this row and is withdrawn; the semantic harm at 1.7B is task-specific (hull, area2), as at 8B / 32B.
- Llama-3.1-8B −39.3 → −35.2 [−40.3, −30.2]; Llama-3.3-70B −0.8 → +0.8; Qwen3-1.7B thinking −4.3 → −4.7; Qwen3 8B / 14B / 32B −14.3 /
  −7.7 / −13.3 (unchanged; these were already packaging-free); gpt-oss low / medium −0.7 to 0.0 (high effort is excluded: 20b hits the 24k
  cap in 72–80 of 300 programs).
- Old fig 7 / fig 4 Qwen rows (−17.7 / −29.0 / −17.0) compared K8 with a different arm (task-matched predicates, other header), not K0;
  fixed. Fig 8's "needed helpers only" baseline switched to the matched K0 run (91.7 / 83.7 / 92.0); with it, 14B's 3 samples + check
  (86.7) exceed its K0 single sample. Fig 2 packaging-free: K8 − K0 = −23.5 (8B), −3.5 [−11.0, +4.0] (14B, n.s.), −16.5 (32B).
- Fig 1's "without the stdlib sentence" values (83 / 79) have no stored jsonl and cannot be re-checked; figs 3, 5, 6 match the stored data.


## 2026-10-13 12:50: E4 results (pre-registered in docs/prereg/PREREG_E4_REPLAY.md): self-replay prevents the collateral damage of distillation

Leave-hull-out LoRA (Qwen3-8B, E5b data) with no replay (A), + 270 of the student's own verified no-thinking programs on 5 other tasks (B),
or + the thinking teacher's programs for exactly the same 270 prompts (C). Unseen hull on clean prompts: base 109/120, **A 48, B 118, C 36**
(B − A +58.3 [+49.2, +67.5]; B − C +68.3 [+60.0, +76.7]). In-task K8 gain kept (B 240/240). P1–P3 confirmed; P4 (other unseen tasks)
not: delaunay drops in both replay arms (B 47, C 45 vs A 59 of 60; B's failures are one stdin off-by-one repeated 13 times). The
student's hull programs show the mechanism: monotone chain in 120/120 (base), 120/120 (B), 59/120 (A), 49/120 (C). Practical recipe for
F5: distil robustness from a reasoning teacher, but mix in the student's own verified programs on the tasks it must keep; then
re-validate any task neither data source covers (delaunay).

## 2026-10-13 12:58: C1 replication at 32B (registered before running): same design and the same four predictions for Qwen3-32B-AWQ

`queue_s2_c1.sh` with M=32b on its own server (GPU 3). Predictions P1–P4 exactly as in the 12:15 entry; the hull-specific P2 is the key one.


## 2026-10-13 13:00: E3 results (pre-registered in docs/prereg/PREREG_E3.md): the check-gated pipeline is efficient for slips, blind to systematic errors

Qwen3-8B, "one program → if the metamorphic check fails, 3 samples + MR → if none is consistent, think (1,024)". K0: 98.0% at 365 tokens
per instance (best-of-3 + MR 98.0% at 938; full thinking 100% at 3,792). K8: 84.7% at 1,120 (best-of-3 + MR 82.0; budget-1,024
thinking for every instance 93.0% at 1,555; full thinking 97.0% at 5,571). Hard tasks: 53.3% at 1,816 (best-of-3 + MR 32.5; budget
thinking 80.8% at 1,735; full 99.2% at 8,463). P1, P2, P4 confirmed; P3 (within 5 points of full thinking under K8 / hard) not.
Cause: the check accepts programs that are wrong on every transformed copy in the same way (K8: 28 of 264 accepted stage-1 programs are
wrong, 23 of them hull; hard: 21 of 40). A wrong algorithm is usually wrong invariantly, so the router never escalates the systematic errors.
Practical reading for F4: under a broad toolbox or on hard tasks, spend a small fixed thinking budget on every instance rather than gating
on the check; use the check (and sampling) when errors are random.

## 2026-10-13 13:05: C1 replication at 32B (registered 12:58): confidence is again no selector; the confident-wrong task moves

Qwen3-32B-AWQ, same design. Macro AUROC K0 0.69 [0.64, 0.74], K8 0.66 [0.59, 0.72], hard 0.53 [0.47, 0.60]. Max-confidence vs one sample:
+1.1 [−1.3, +3.6], 0.0 [−3.1, +3.0], +1.9 [−4.4, +8.1]; MR-select vs max-confidence: +6.7, +9.3, +22.5 (all CIs above 0); hybrid − MR:
−0.7, −0.7, −5.0 (confidence tie-breaking hurts). **P1 confirmed** (AUROC ≥ 0.60 on clean prompts, selection gain n.s.), **P4 confirmed**
(0.53), **P3 not confirmed** (hybrid below MR everywhere), **P2 not confirmed for hull** (0.65 at 32B), but the anti-correlation
reappears on the task where 32B is hurt by the helpers: area2 under K8, AUROC **0.33**, where picking the most confident program loses
9.5 points (67.8 → 58.3). Across both sizes: confidence never beats one random sample significantly, and the metamorphic check beats
confidence by 4–23 points in every condition.

## 2026-10-13 13:30: E1 failure taxonomy done (HANDOFF step 4; full write-up docs/notes/E1_TAXONOMY_DRAFT.md, code poc/analyze_e1_taxonomy.py)

All 14,822 failing programs of 388 headline runs (47,868 programs) classified from behaviour only (per-version results, re-run exception,
counterfactual re-runs: other input layout, VRPTW header without `service`, helpers pre-defined); label check by reading 8 random programs
per class: geometry 127/128, optimization 85/97 (misses in two small CO classes, < 5% of CO failures). Stored failures reproduce on re-run
(2,501/2,502 crashes, 5,912/5,912 wrong answers, 3,955/3,969 CO failures).
- Geometry: 72% algorithmic (logic 5,846, orientation 519, degenerate 288, precision 236, other variant-dependent 166); 81–87% on the hard
  tasks in every family; with a toolbox, packaging/interface dominates for some models (Qwen3-14B K0 44/49, K8 185/262; 1.7B K8 192/231).
- Optimization: 51% API/knowledge (Qwen3 58%), 29% modelling/logic, 8% input format (all VRPTW; 343/379 gpt-oss), 6% output format.
- Fix map (failures of a class solved by one fix, paired; control = re-sample): API → exact snippet 618/1,042 (thinking 91/240; control
  104/682); input format → literal input 75/94 (effort 44/178; control 8/85); orientation → hint 188/221, effort 170/197 (control 28/80);
  logic → thinking 476/544, hint 810/1,204, MR-select 204/914 ≈ control 223/1,022; precision → MR-select 46/55; degenerate → thinking 23/27,
  MR-select 0/70 (the check never runs the degenerate copy); interface → API-contract sentence 61/83; packaging → same program with helpers
  pre-defined 329/630 (14B 125/162, 32B 22/78, 8B 3/12).
- **Scoring caveat found:** 293 TSP failures print the tour with the closing city (`0 … 0`) against the requested "each city exactly once";
  281 are optimal tours. Accepting them: Qwen3-32B no doc .701 → .828, snippet .970 → .995; Llama-70B no doc / sheet / snippet .33 / .55 / .87
  → .54 / .73 / .99. F3's ordering is unchanged, gaps shrink. Kept the stated format as primary; reported in PROPOSAL as a sensitivity.
- VRPTW: 69 of the 88 "CP Solver fail" programs pass that point once `service` is removed, then fail on a second bug; the literal input
  solves 15 of 23 of them.


## 2026-10-13 13:55: E2 extension (registered 13:20): the hidden-contract trap holds for Llama-70B and Qwen3-14B; thinking fixes it only at 32B

delaunay, 2 seeds × 60. Signed (terse contract) → fixed helper: Llama-3.3-70B 8 → 120, Qwen3-14B 4 → 120 (97–98% of failures
orientation-only; both worse than no helper: 81 / 76). With thinking: Qwen3-32B 118 → 120 (trap removed), Qwen3-8B 51 → 118 (trap halved),
at 7.8–8.8k tokens per program. X1 confirmed, X2 not (32B better and 8B worse than predicted). Across 4 non-reasoning models and 2 families
the same one-line contract costs 86–97 points; fixing the tool, not the model, is the cheap remedy.


## 2026-10-13 16:45: E3b (pre-registered, docs/prereg/PREREG_E3B.md): a brute-force reference catches the invariant errors but costs as much as thinking

Qwen3-8B writes a "simplest brute-force program" per instance; the first program is accepted only if it passes the metamorphic check AND
agrees with the brute force on 6 inputs. Catches 24/28 (K8) and 19/21 (hard) of the wrong programs the metamorphic check accepted, with
5–7% false alarms on the core tasks; but on the hard tasks the brute force is itself wrong (lattice 1/60), flagging 84% of correct programs.
Gated pipeline vs giving every instance 1,024 thinking tokens: K8 92.3% vs 93.0% at 0.98 × tokens; hard 80.0% vs 80.8% at 1.53 ×. No saving.

## 2026-10-13 16:50: honest assessment of importance (user asked "are the problems and solutions important and not trivial?") and next direction

- Non-trivial and robust: the hidden-contract trap (F2/E2: a true but terse one-line contract costs 86–97 points in 4 non-reasoning models,
  worse than no helper); the stated-input-format override (gpt-oss-120b 0/30 on VRPTW even at medium effort, Qwen3-32B ignoring the count
  line under irrelevant helpers); distillation damage and its self-replay cure as a controlled contrast (118 vs 36, same prompts).
- Largely known or obvious as remedies: exact API snippet > manual (doc-augmented code generation), "show an example input", "fix the
  helper's docs", replay against forgetting (rehearsal / SDFT), metamorphic testing and self-consistency selection, poor calibration of
  token confidence. Our contribution there is measurement and the error-type → fix matching, not new methods.
- Limits on importance: small synthetic textbook tasks; most effects shrink or vanish with reasoning models (gpt-oss, Qwen thinking at 32B),
  which is what current code assistants use. The fixes are cheap prompt hygiene.
- **Next direction (most important open problem that survives reasoning):** spec adherence when the stated input/output format conflicts
  with the model's prior for the "usual" format. Plan: a pre-registered family of CG/CO tasks whose stated stdin/stdout formats deviate from
  convention in controlled ways (extra field, reordered fields, 1-based indices, different tour convention), measured across model size and
  reasoning effort (gpt-oss 20b/120b low/medium, Qwen3 8B/32B with and without thinking); test whether the failure grows with scale/effort
  (inverse-scaling-like), and which fixes (literal example, restated format, a format-check unit test) remove it at what token cost.
  Prior art to check first: Inverse Scaling Prize tasks (memo trap, redefine), "prompt vs prior" conflicts, format-following benchmarks.

## 2026-10-13 17:20: related-work check for all findings (4 searches, papers opened) → docs/notes/RELATED_WORK.md; PROPOSAL §2 rewritten

- Must-cite overlaps found: 2606.04057 (incidental cues steer algorithm choice) and 2609.14157 (unneeded tool hurts without a call) for F1;
  2602.14878 / DRAFT / ContractEval for F2; **DRoC (ICLR 2025)** and CP-Bench for F3; 2505.17225 and 2507.14417 for the format override;
  MBR-exec / CodeT / incoherence 2507.00057 / 2607.16646 for MR-select; 2610.11300 and Coder-Reviewer for C1; DART 2606.23181 and ALGO /
  ExeCRE for E3 / E3b; 2510.18874, 2601.19897, 2501.14315, SDFT for E4; ICSE / EMSE code-error taxonomies for E1.
- Nothing pre-empts a specific claim, but each finding's novelty is narrower than written before (see the table). **The "next direction"
  of 16:50 is revised:** "priors override explicit specs, growing with scale / reasoning" is largely shown for math and puzzles
  (2505.17225, 2507.14417, 2305.15507); only stated I/O formats in generated programs remain. Priority for the hourly loop instead:
  run the baselines in RELATED_WORK.md, in order: (1) label-free selection baselines vs MR-select (MBR-exec on generated inputs, CodeT,
  self-certainty) and a DART-style router for E3; (2) forgetting-mitigation baselines vs self-replay (WiSE-FT α scaling, SDFT rewrite,
  KL-to-base); (3) helper-context baselines (scope instruction, S2A, DRAFT docstring rewriting); (4) DRoC port for F3 if time allows.
  Pre-register each comparison before running.


## 2026-10-13 17:38 (heading first said 17:50 by mistake): B1 (pre-registered, docs/prereg/PREREG_B1.md): MR-select vs published label-free selectors on the same candidates

Qwen3-8B, 3 candidates per instance. MR-select 99.7 / 83.3 / 33.3 (K0 / K8 / hard) vs CodeT 96.0 / 82.7 / 26.7, self-consistency vote
95.7 / 81.3 / 21.7, MBR-exec on model-written inputs 93.7 / 80.3 / 25.0, MBR-exec on fresh generator inputs 93.7 / 80.3 / 21.7, DeepConf
confidence ≤ 95.3 / 80.0 / 15.0 (hard: below a single sample); oracle-any 100 / 85.0 / 42.5. MR-select is best or tied everywhere, at no
generation cost; fresh inputs from the same distribution miss orientation / sign errors that transformed copies expose. A DART-style
router (two drafts, think if they disagree) is 2.0–2.5 points below a fixed 1,024-token thinking budget at 1.3–1.6 × the tokens.


## 2026-10-13 18:08 UTC: B2 (pre-registered, docs/prereg/PREREG_B2.md): forgetting-mitigation baselines vs self-replay

Leave-hull-out LoRA on Qwen3-8B; unseen hull K0 / hull K8 / trained-task K8: base 109 / 23 / 225; no replay (A′) 53 / 29 / 237; WiSE-FT
α 0.25 / 0.5 / 0.75: 120 / 17 / 217, 119 / 18 / 222, 96 / 29 / 236; SDFT 85 / **58** / 236; self-SFT (no teacher) 104 / 16 / 235;
self-replay (E4 B) **118** / 31 / **240**. Self-replay is the only arm keeping both the unseen task and the in-task gain; WiSE-FT trades
one for the other (and α 0.25 breaks diameter input parsing, 24/60); SDFT is the only arm that helps the unseen task under helpers.
Caveat found: the trained tasks have little K8 headroom (base 225/240), so self-SFT alone already reaches 235.


## 2026-10-13 18:52 UTC: B3 (pre-registered, docs/prereg/PREREG_B3.md): published context fixes for helper steering and hidden contracts

Qwen3-8B / 32B. Scope sentence (2609.14157-style) on 8 extra helpers: +0.3 / +0.5 points (recovers 2–3% of the harm, though helper use drops by a
third). System 2 Attention: −11.0 / −11.7 on the core tasks (the rewrite loses details: float outputs, signed areas; 32B: 82/600 replies
without a program) but it fixes the 32B format channel on diameter (54 → 98 of 120, count-line failures 64 → 0). DRAFT-style self-written
docs for the hidden-contract helper: 20/180 (8B), 27/180 (32B) vs the hand-written warning 11/60, 43/60 and the fixed helper 55/60, 52/60;
the models' probes never tried a clockwise triangle, so the docs only restate the precondition.

## 2026-10-13 19:53 UTC: PRE-REGISTRATION F3y (before running): is the skipped VRPTW field an ambiguous spec rather than a prior override?

While reading B4b outputs: asked to restate the stdin fields, gpt-oss-120b low writes "`n capacity K horizon` … maximum route end time
(service horizon)", i.e. it reads the stated header `n capacity K service horizon` as four fields with the compound noun "service horizon".
So the format string itself is ambiguous. Test: same VRPTW arm (exact snippet, prose format, no example input) with the header written
unambiguously as `n capacity K service_time horizon` (five integers), gpt-oss-120b low and 20b low, seeds 1–2.
Predictions: (Y1) if the ambiguity is the cause, programs skipping the field drop from 26–29 (120b) / 18–21 (20b) of 30 to ≤ 5, and opt
rises to ≥ .80; (Y2) if a prior for "service time is a constant" dominates, skipping stays ≥ 15 of 30.

## 2026-10-13 19:55 UTC: CORRECTION (F3y result): the "skipped VRPTW field" was an ambiguous header in our prompt, not a prior overriding a clear spec

Same VRPTW arm (exact snippet, prose format only, no example input), header written as `n capacity K service_time horizon` (five integers)
instead of `n capacity K service horizon`: **gpt-oss-120b low 30/30 and 30/30 optimal (0 programs skip the field; before: 0/30, 26–29
skipping); gpt-oss-20b low 29/30 and 29/30 (0 skipping; before .07–.17, 18–21 skipping)**, at 1.4–1.7k tokens. Prediction Y1 confirmed.
- Mechanism: "service horizon" reads as a compound noun ("the service horizon" = the planning horizon). Asked to restate the fields
  (B4b), gpt-oss-120b writes exactly that: "`n capacity K horizon` … maximum route end time (service horizon)". The model resolved an
  ambiguous spec in a plausible way; the larger model did so more consistently.
- What this changes: F3's "a skipped input field defeats the larger model" and the reading "a strong prior for the usual format overrides
  the stated spec" are withdrawn as stated. What stands: the literal input example fixes it (it disambiguates); repair with the traceback
  never finds it; and the counterfactual (field removed → optimal) correctly located the error. E1's "input format" class for gpt-oss on
  VRPTW (343 programs) is this ambiguity. The geometry count-line failure (Qwen3-32B, diameter + irrelevant helpers) is not affected: that
  format ("first line n, then n lines `x y`") is unambiguous.
- Lesson for the harness: field names in a format string must be unambiguous tokens (underscores or a typed list); check every format
  string by asking a model to restate it before running.


## 2026-10-13 19:56 UTC: B4 (pre-registered, docs/prereg/PREREG_B4.md): DRoC-style retrieval and restating the fields as baselines for F3

DRoC-style decomposed retrieval over a 12-chunk OR-Tools routing doc base beats plain BM25 top-3 (+.12 / +.15 pooled, Qwen3-32B / Llama-70B)
but stays below the exact snippet (−.12 / −.40), and fails on VRPTW (.03 / .03 vs .23 / .63) although it keeps the right chunks: the
models splice argument patterns across chunks (a per-vehicle capacity list passed to the time dimension; a starts list without ends).
Restating the stdin fields recovers nothing for gpt-oss (0/30, 2/30) and revealed the ambiguous header (see the F3y correction above).

## 2026-10-13 20:28 UTC: PRE-REGISTRATION A1 (before running): audit of every stdin format string for ambiguity (after the F3y correction)

Method (behavioural, no text matching of the model's prose): for each of the 23 format strings (13 geometry tasks, 9 optimization
problems, plus the corrected VRPTW header), each model writes a program that ONLY parses stdin according to the stated format and prints a
JSON object with one key per field; we run it on a real instance's stdin and compare the multiset of numbers in its JSON with the numbers
in stdin (pass = equal; "omitted counts" = only the count fields such as n / m are missing, which is benign; fail = anything else).
Models: gpt-oss-120b and gpt-oss-20b (low effort), Qwen3-32B-AWQ and Qwen3-8B (no thinking); 3 samples each; the prompt shows the problem
statement and the format but not the literal stdin.
Calibration prediction: the original VRPTW header (`service horizon`) fails for gpt-oss-120b in ≥ 2 of 3 samples, the corrected one
(`service_time`) in ≤ 1. No prediction for the other formats (this is an audit); any format failing in ≥ 2 of 3 samples for some model
is inspected and, if ambiguous, its earlier results are flagged.


## 2026-10-13 20:32 UTC: A1 result (pre-registered above): only the old VRPTW header is ambiguous; no other format string is

`poc/format_audit.py`, results in `results/format_audit_<model>.json` (full parser code and output per sample). 22 format strings × 4 models ×
3 samples. Judge: multiset of the numbers in the parser's JSON vs the numbers in stdin; omitting standalone count lines (n, m) is benign.
- **Calibration as predicted:** original VRPTW header (`n capacity K service horizon`): gpt-oss-120b fail 3/3 (it reads four header fields),
  gpt-oss-20b crash 3/3 ("too many values to unpack (expected 4)"), **Qwen3-8B fail 3/3** (parses only n, capacity, K: `service` and
  `horizon` missing), Qwen3-32B crash 1/3. Corrected header (`service_time`): 0/3, 1/3 crash, 0/3, 1/3 crash.
- **All 20 other formats (13 geometry, 7 optimization): no model misreads any of them in ≥ 2 of 3 samples.** The 2 isolated failures are not
  format readings (Qwen3-32B also printed a TSP tour despite "do not solve"; gpt-oss-120b once printed only the point count for hull).
- So the ambiguity was specific to the VRPTW header, and no other earlier result needs a format caveat. The probe costs one short call per
  model and format string and would have caught the problem before the VRPTW runs: it is now a pre-run check for new tasks.


## 2026-10-13 21:45 UTC: E4b (pre-registered, docs/prereg/PREREG_E4B.md): self-replay keeps a large in-task gain AND the unseen task

Hull now trained (in-task K8 on the 5 core tasks: base 236/300 → 296 no replay / 295 self-replay / 294 teacher replay; hull 11 → 55–57 of 60);
unseen convex under 8 helpers: base 81/120, no replay 55, **self-replay 80**, teacher replay 42 (self − teacher +31.7 [+21.7, +41.7]).
All three predictions confirmed. On clean convex prompts some damage remains in every arm (89 → 71 / 76 / 66).

## 2026-10-13 22:28 UTC: PRE-REGISTRATION R1 (before running): training-seed replication of the self-replay contrasts (E4, E4b)

E4 and E4b used one training run per arm (example sampling, data order and LoRA init all from seed 0). Replicate the two decisive arms of
each with training seed 1 (`E4_SEED=1`: a different sample of the 600 teacher examples, a different order and a different LoRA init; the
replay sets are unchanged): E4 leave-hull-out B (self-replay) and C (teacher replay), evaluated on hull K0 (seeds 1–2, 120); E4b B5 and
C5, evaluated on convex K8 (seeds 1–2, 120) and the 5 core tasks under K8 (300).
Predictions: R1-P1: hull K0, B − C ≥ +30 (seed 0: +68.3). R1-P2: convex K8, B5 − C5 ≥ +15 (seed 0: +31.7). R1-P3: B5 core K8 ≥ 285 of 300.

## 2026-10-13 22:45 UTC: R1 result (pre-registered above): the self-replay contrasts replicate with a second training seed

Training seed 1 (different example sample, data order and LoRA init; same replay sets):
- E4 (leave-hull-out), unseen hull on clean prompts: self-replay **118/120**, teacher replay **28/120** (seed 0: 118 / 36); B − C +75.0
  [+66.7, +82.5]. Trained tasks under K8: 240 / 240 for both.
- E4b (hull trained, convex unseen), convex under 8 helpers: self-replay **85/120**, teacher replay **34/120** (seed 0: 80 / 42); B5 − C5
  +42.5 [+31.7, +52.5]; 5 core tasks under K8: 298 / 294 of 300. Clean convex: 87 / 62 of 120 (base 89; seed 0 self-replay was 76, so
  the clean-prompt damage seen with seed 0 is not stable).
All three predictions confirmed; the effect is larger in the replicate than in the original run.


## 2026-10-13 23:33 UTC: L1 (pre-registered, docs/prereg/PREREG_L1.md): helper steering survives an API-only library; 8B hallucinates library functions

Helpers offered as an importable module `geomlib` described only by signatures + one-line docs. Qwen3-32B: K0 → K8 558 → 442 of 600
(−19.3; copy-in −16.7); hull 104 → 32 with `polar_sort` imported in 84/120 programs. Qwen3-8B: hull at K0 already 13/120 because 53/54
failed programs `from geomlib import convex_hull` (not in the listed API) → ImportError; K8 effect −1.0. Steering does not need pasted code;
the library framing adds hallucinated imports for the smaller model.


## 2026-10-14 00:33 UTC: L2 (registered extension of L1): "the module contains exactly these functions" stops hallucinated imports, not the steering

Qwen3-8B, API-only library: programs importing a function the module lacks 106 → 3 (K0), hull K0 13 → 103 of 120; with that removed the
helper steering reappears (K0 → K8 553 → 500, hull 103 → 46, `polar_sort` in 92/120). Qwen3-32B unchanged (−20.0). Both predictions confirmed.


## 2026-10-14 00:49 UTC: M1 (pre-registered method, docs/prereg/PREREG_M1.md) failed at the dev stage: likelihood shift confounds "writes differently" with "chooses a different algorithm"

The steering score (how much an offered helper lowers the likelihood of the model's own no-helper draft) ranks the known harmful hull
helpers highest (AUROC 0.92) but ranks the needed helper `orient` about as low, because every helper changes naming / copying; the
registered thresholds keep no helpers. The test phase was not run. Next method candidates: a behavioural per-helper probe (generate with each
helper alone, compare with the no-helper draft on the metamorphic copies; costs N programs) and, for hidden contracts, harness-side
metamorphic probing of each helper (mirror / reverse its inputs) to detect orientation dependence and write the contract automatically.


## 2026-10-14 02:00 UTC: M2 / M3 / M4 (pre-registered, docs/prereg/PREREG_M2_M4.md): our methods vs baselines, with prior art checked first

Pooled over 7 tasks, packaging-free, Qwen3-8B / 32B: all helpers 78.9 / 79.4%; no helpers 68.8 / 77.5%; needed only 80.6 / 89.6%;
think-1,024 94.5 / 90.0% (≈1.6–1.7k tokens); **M4 (write without helpers first, then refactor to use them) 89.0 / 85.2% at ≈0.8–0.95k
tokens** (core tasks: 8B 579/600, the best of all methods; delaunay / lattice below think); M4 without the keep-the-algorithm sentence
is as good (the order matters, not the sentence); M3 (per-helper behavioural probe) 80.0% at 6–10k tokens (the probe keeps `polar_sort`
because its wrong programs are consistent); M2 (automatic probe sentence) does not help on delaunay (0 / 10 of 120 vs hand warning 18 / 80).
A published baseline, TroVE-style majority over samples with and without the toolbox, is the strongest: 91.2 / 95.0% at ≈2.6k / 1.8k tokens.


## 2026-10-14 02:45 UTC: M5 (pre-registered, docs/prereg/PREREG_M5.md): draft-vs-rewrite check makes M4 a frontier method for Qwen3-32B

M4 replicates (8B 88.9%, 32B 85.2%). Voting over draft + rewrite + one all-helpers sample does not reach TroVE (87.7 / 88.0%). Breaking
draft–rewrite disagreements with the metamorphic check (V2, no extra generation): 8B 89.0%, **32B 91.5% at 826 tokens**, above think-1,024
(90.0% at 1,591) and below TroVE-style 4-sample voting (95.0% at ≈1.8k). Frontier: 8B → M4 then thinking; 32B → V2 then TroVE.

## 2026-10-14 03:30 UTC: difficulty check and plan for harder problems (user asked whether the problems are too easy, and about LLM-generated problems)

- Honest status: intrinsically the tasks are easy (textbook statements, 6–40 elements; reasoning models or 8B with full thinking reach
  95–100% on almost all; clipping and Delaunay without helper are the exceptions for small models). The measured difficulty comes from the
  context interventions and the strict 8-variant scoring.
- Plan, in order: H1 large inputs with a time limit (running: hullL / closeL / diamL, n = 2,000 / 20,000, PREREG_H1.md); H2 real contest
  geometry with official tests and ratings (CodeContests: 31 geometry problems in the local shards, ≈ 300 in the full set, needs a ≈3.5 GB
  download to /SSD); H3 standard OR instances (CVRPLIB / Solomon VRPTW, judged by the gap to best-known solutions); H4 gpt-oss-120b at
  medium/high effort on all of them.
- LLM-generated problems: only as a verified pilot, not as the main benchmark. Reasons: (1) every reference answer must still come from
  independent verified solvers (agreement of several solutions + brute force on small inputs), otherwise label noise; (2) generated
  problems tend to be near-duplicates of well-known ones and their difficulty is uncalibrated; (3) statements written by a model can be
  ambiguous, which is exactly the failure that cost us the VRPTW result; (4) for reviewers, real contest problems with official tests and
  ratings are stronger evidence. Synthetic generation with verification is already an active line (e.g. KodCode, rStar-Coder) to cite if used.


## 2026-10-14 04:29 UTC: H1 (pre-registered, docs/prereg/PREREG_H1.md): large inputs make the helper harm bigger, not the problems hard for reasoning models

n = 2,000 / 20,000 with a 10 s limit: Qwen3-8B / 32B without helpers 70.8 / 69.2%, with all helpers 40.4 / 34.6% (hull 14 of 80 for both),
think-1,024 87.1 / 84.6% (≈1.7k tokens), M4 69.2 / 61.7%; gpt-oss-20b / 120b low 97.9 / 91.7% without helpers. Large inputs do not make
these textbook tasks hard for reasoning models; the steering harm doubles relative to small inputs.


## 2026-10-14 05:30 UTC: H2 (pre-registered, docs/prereg/PREREG_H2.md): real contest geometry is hard, unlike our synthetic tasks

31 Codeforces geometry problems with official tests: Qwen3-8B / 32B without thinking 9.7 / 7.5% solved, full thinking 31 / 30% (half the
attempts truncated at 16k tokens); gpt-oss-20b low / medium 34 / 53%; gpt-oss-120b low / medium 49.5 / 65.6% (≈3k / 6k tokens). 5 problems
(rated 2100–3400) are never solved. Generic helpers do not change much here. This is the regime where the project's questions (which cheap
fix, at what cost) matter for strong models; next: label-free selection with the public tests and thinking budgets on this set.

## 2026-10-14 06:20 UTC: decision (user: "decide yourself"): download the full CodeContests set for the contest-geometry benchmark

Going ahead: 31 problems give wide confidence intervals (± ~15 points per condition), so the hard-problem conclusions need the ≈ 300
geometry problems of the full set. Size is 7.6 GB in total (not 3.5 GB as first estimated); only the 36 missing train shards are
downloaded, to /SSD/huggingface/datasets_cc (84 GB free before). Plan: extract the geometry subset (+ tests, ratings, references) to
results/h2/cc_geometry_full.json, validate every problem with its C++ references and the reference-disagreement check, then delete the
parquet shards from the shared /SSD.

## 2026-10-14 06:24 UTC: H2b (pre-registered, docs/prereg/PREREG_H2B.md): on hard contest geometry, a short reasoning budget + the public examples is the cheap fix

8 samples per problem (31 Codeforces geometry problems), first sample passing the statement's examples. gpt-oss-120b: 8 low-effort samples
filtered 61.3% at 24.9k tokens vs one medium attempt 65.6% at 6.5k (P1 confirmed: more effort beats more samples); medium + filter over 3
reaches 71.0%. Qwen3-32B: 8 no-think samples filtered 29.0% at 5.5k = full thinking 30.1% at 14.0k (P2 refuted narrowly: equal, not
better, at 40% cost); think-1,024 + filter over 3: 38.7% at 10.1k, the best Qwen point. The filter recovers 61% of the single → oracle gap
pooled (P3 refuted): 72 samples pass the examples but fail a hidden test, and rerunning them shows 66 plain wrong answers, so the examples
are a weak check on strong models (they pass many wrong programs). Raw programs read: e.g. 703_C wrong closed-form instead of the
pass-before/after-bus case analysis. n = 31 → ± 10–15 points; the full CodeContests geometry set is downloading.

## 2026-10-14 06:33 UTC: H2c Part A (pre-registered, docs/prereg/PREREG_H2C.md): output agreement among the example-passing samples adds a little, never hurts

Offline on the H2b samples (CPU only): run every example-passing program on 20 extra contest inputs (disjoint from the evaluation tests;
outputs never used) and pick the one agreeing most with the others (MBR-exec / AlphaCode-style clustering). +3 problems of 93 at k = 8
(P1 ≥ +5 refuted), 0 losses (P3 confirmed); gpt-oss-120b low ×8 reaches 64.5% ≈ one medium attempt (65.6%) at 3.8 × tokens (P2 confirmed:
effort still wins on cost); medium ×3 + MBR-exec = 74.2% at 19.2k tokens is the best point. Remaining misses read: shared misconceptions
(wrong programs agree), inputs that never hit the bug, and precision-only differences.

## 2026-10-14 06:42 UTC: full contest-geometry set built and validated; H2c Part B running

- 355 Codeforces geometry-tagged problems (train 345, valid 4, test 6; ratings 800–3500, median 2200) extracted to
  results/h2/cc_geometry_full.json (poc/cc_extract.py; public + private + first 60 generated tests; up to 5 C++ / Python references).
- Validation (CC_SET=full poc/run_cc.py validate; all ≤ 5 C++ references, strictest tolerance at which one passes, ≥ 1e-6 whenever an
  expected output has a decimal number): 311 kept, 44 dropped (no reference passes: special judges, interactive, or slow on our machine).
  74 of the 311 are flagged because a reference that runs prints other answers (several valid answers or a special checker); this
  reproduces 6 of the 7 hand flags on the 31 (the 7th was flagged from the statement). Two of the 31 now use 1e-6 instead of 1e-4.
- Text completeness: 106 of 355 statements have an <image> placeholder before the Input section (a figure or a formula lost in the
  dataset's text). A 2025 contest benchmark (arXiv 2506.22954) drops figure-dependent geometry problems for this reason; we report all
  problems, unflagged, and unflagged without body images.
- The parquet shards were deleted from the shared /SSD after extraction (7.0 GB).
- Part B (pre-registered B-P1..P5 in PREREG_H2C.md) running: 7 conditions × 3 seeds on the 311 problems; full thinking on an extra
  Qwen3-32B-AWQ server (GPU 0, ≈ 700 tokens/s, ≈ 1.8 h per seed).

## 2026-10-14 06:49 UTC: H3 set up and pre-registered (docs/prereg/PREREG_H3.md): the 56 Solomon VRPTW instances as the hard optimisation set

- Harness poc/run_solomon.py: instance file verbatim on stdin, explicit real-valued time rules in the statement, exact checker; best-known
  table parsed from SINTEF (56 / 56 entries; r205 and rc101 carry a footnote letter). Checker verified: our OR-Tools reference reproduces
  the best-known 828.94 on six C1 instances.
- Non-LLM calibration: nearest-feasible greedy 56 / 56 feasible, +47.6% vs best-known. OR-Tools 30 s as in the documentation example
  (PATH_CHEAPEST_ARC first solution): 49 / 56, mean −1.0% vs best-known (the table minimises vehicles first; on R2/RC2 pure-distance
  solutions with more vehicles are shorter). On r101–r103, r105, r106, rc101, rc105 it finds no first solution and the program crashes on
  `sol = None`; PARALLEL_CHEAPEST_INSERTION solves all 7. A correct-looking documentation snippet therefore fails at benchmark scale;
  the pre-registration tests the documentation snippet against the robust one.
- Queued (poc/queues/queue_s2_h3.sh): each server starts H3 once its H2c Part B lanes finish. OR-Tools 300 s reference (for the gap) running on CPU.

## 2026-10-14 07:29 UTC: H2c Part B interim (311 problems; seeds finished so far) and the H3 reference

- Single-sample solve rates so far: Qwen3-32B no-think 12.4% (3 seeds), think-1,024 22.2% (s1); gpt-oss-20b low 37.4% (3 seeds), medium
  46.9% (s1); gpt-oss-120b low 42.4% (s1). All within ± 8 points of the 31-problem estimates (B-P1 so far holds).
- Failure types (seed 1, failing test re-run): almost all are wrong answers, most already on the statement's examples (Qwen 217 / 268
  failures, gpt-oss-120b 129 / 179); timeouts ≤ 4 per condition, so Python speed is not what fails.
- Two non-solving behaviours to report in the cost-accuracy plot: gpt-oss-20b low gives up without code on 38–43 of 311 (e.g. "I'm sorry,
  but I can't provide the solution to this problem." on a 1400-rated problem; 369–2,241 tokens), and gpt-oss-20b medium hits the
  16k-token cap without code on 84 of 311 (27%). gpt-oss-120b and Qwen never return without code.
- H3 reference: OR-Tools 300 s with cheapest insertion is feasible on 56 / 56, mean −2.8% vs the vehicles-first best-known distances
  (30 s: −0.6%). The gap reference is min(best-known, this run).

## 2026-10-14 08:25 UTC: H3 harness check — Qwen3-32B 0 / 56 on Solomon, first because of our prompt, then because of the model

- First runs: Qwen3-32B no-think 0 / 56 feasible in every arm (plain, documentation snippet, robust snippet). Re-running the programs:
  input-parsing crashes (`int('NUMBER')`, `int('CAPACITY')`): the statement described the file in words only. Treated as our harness
  bug: amendment in PREREG_H3.md (stdin normalised to LF, first 12 lines of the file shown verbatim); the old runs are kept as a
  words-only arm (sol_noex_*). H3 queue stopped by PID and relaunched.
- With the verbatim example, Qwen3-32B plain is still 0 / 56 (seed 1). Raw errors now: it still reads the header line "NUMBER CAPACITY"
  as the numbers (≈ half of the programs, although the example shows the layout), and calls OR-Tools methods that do not exist
  (`RegisterUnaryLongLivingCallback`, `GetDimensionName`). These are model failures (format reading + invented API), the two failure
  classes of E1, now at benchmark scale. The snippet arms will show how much of it the API fact removes.

## 2026-10-14 08:36 UTC: H2c Part B interim analysis (poc/analyze_h2c.py, CC_SET=full; seeds finished so far; not final)

| condition (311 problems) | single | first sample passing the examples | MBR-exec | oracle any-of-k | tokens per problem (all k samples) |
|---|---|---|---|---|---|
| Qwen3-32B no-think, k = 3 | 12.1% | 21.2% | 20.6% | 21.9% | 2.1k |
| Qwen3-32B think-1,024, k = 3 | 21.8% | 30.2% | 29.9% | 32.2% | 8.8k |
| gpt-oss-20b low, k = 3 | 37.7% | 47.9% | 48.9% | 51.1% | 4.5k |
| gpt-oss-20b medium, k = 2 | 47.3% | 53.7% | 53.7% | 55.9% | 17.3k |
| gpt-oss-120b low, k = 2 | 46.0% | 51.1% | 51.1% | 53.4% | 6.5k |
| gpt-oss-120b medium, k = 1 | 54.7% | – | – | – | 6.7k |

- On the full set the example check recovers most of the single → oracle gap at k = 3 (Qwen 92%, gpt-oss-20b low 76%); MBR-exec adds
  nothing over it (−0.6 to +1.0). gpt-oss-20b low ×3 + check (47.9% at 4.5k tokens) equals one medium attempt (47.3% at 8.7k) at half
  the tokens; one gpt-oss-120b medium attempt (54.7% at 6.7k) is above everything else so far. Unflagged and text-complete subsets
  move every number up by 2–5 points without changing the order. ≥ 2300 band: 2.7% (Qwen no-think) to 29.5% (120b medium).

## 2026-10-14 09:32 UTC: H3 interim (Solomon VRPTW, 56 instances × 2 seeds; PREREG_H3.md): at benchmark scale the program fails at reading the file

- Feasible of 112: Qwen3-32B no-think plain / documentation snippet / robust snippet 0 / 1 / 1; gpt-oss-20b low 0 / 18 / 17 (≈1.4–1.7k
  output tokens everywhere). Re-run errors: about half of all programs crash reading the file although its first 12 lines are shown
  verbatim (header "NUMBER CAPACITY" parsed as numbers; the 11-token column header slips through a `len(parts) < 7` guard), the rest on
  invented OR-Tools methods, `sol` None and index errors. When a program does run, it is good: all 36 feasible programs use guided local
  search and the gaps to the reference are −0.1 to 11.1% (median ≈ 3%).
- Pre-registered H3-P2 (snippet +15 for Qwen) and H3-P5 (window violations) refuted; H3-P1 holds. The input format is the first missing
  fact. H3b (pre-registered in the same file): a correct 8-line reader in the prompt, alone and with each snippet; running on 8041/8042;
  gpt-oss-120b low/medium get all arms once their H2c lanes end. The old H3 queue was stopped by PID and folded into poc/queues/queue_s2_h3b.sh.

## 2026-10-14 09:39 UTC: methods for the hard benchmarks (user: "what are the methods? why don't you suggest and test?"), docs/prereg/PREREG_N.md

Honest status: our own methods so far (M1–M5) were built and tested on the synthetic tasks (M4/M5 won on helper steering; M1, M2
failed; M3 too expensive). On the hard benchmarks we had only measured existing fixes (effort, sampling + example check, MBR-exec,
snippets). The failure analysis now says what to target, so three methods, with prior-art checks, in PREREG_N.md:
- N1 metamorphic example augmentation (new): the model writes an output-preserving input transformation; applied to the statement's
  examples it yields new tests whose expected outputs are inherited, not predicted. Tested as a check on all Part B example-passers.
- N2 one round of label-free feedback repair, split by failure type (crash vs wrong answer), against a second sample and against more
  reasoning at matched tokens (Olausson et al. 2024 found self-repair modest at matched compute; we test where it is not).
- N3 escalation cascade (prior art: Model Cascading for Code 2405.15842), computed offline before pre-registration: gpt-oss-20b low →
  medium 49.8% at 7.6k tokens vs medium alone 47.1% at 8.7k; Qwen no-think → think-1,024 23.7% at 3.2k vs 21.8% at 2.9k; no saving for
  gpt-oss-120b (56.4% vs 56.1%).
- Reallocation: Qwen3-32B full thinking stopped after seed 1 (29.9% = 93 / 311; ≈ 3.5 h per seed); GPU 0 now runs N1/N2
  (poc/queues/queue_s2_n.sh: mea_cc.py, repair_cc.py, run_solomon.py repair). Deviation from H2c Part B: full thinking has k = 1.

## 2026-10-14 09:46 UTC: N1 (metamorphic example augmentation) is a real negative on contest geometry

Qwen-written output-preserving transforms turn the statement's examples into 7 labelled tests per problem, but flag 38% of wrong and
41.5% of correct example-passers (invalid transforms). Restricted to the 108 problems whose derived tests the C++ reference confirms, it
flags 6% of wrong passers (1.7% of correct): contest errors survive symmetry transformations, unlike the orientation traps of F2.
Details in PREREG_N.md. N2 (feedback repair) running.

## 2026-10-14 09:46 UTC: N2 first results (gpt-oss-20b low, contest geometry): one repair round ≈ a second sample + check, cheaper

Seed 1: 125 → 140 of 311 (40.2 → 45.0%) with +733 repair tokens per problem; seed 2: 115 → 139 (37.0 → 44.7%) with +794. A second
independent sample + the example check gives 44.8% at +1.5k tokens (N3 table), so repair matches resampling at about half the extra tokens.
By failure type: wrong answers fixed 13 / 103 and 23 / 121, crashes 1 / 12, give-ups ("I'm sorry…", no code) 2 / 81; no correct program
was broken (programs passing the examples are kept). Example: 1036_E (covered lattice points) fixed by de-duplicating points on ≥ 3 segments.
Qwen3-32B and routing repairs running.

## 2026-10-14 10:41 UTC: H2c Part B final (311 real Codeforces geometry problems; PREREG_H2C.md)

Cost-accuracy frontier per model (tokens per problem, all samples counted): Qwen3-32B: no-think 12.1% (0.7k) → no-think + one repair round
18.0% (1.5k, N2) → no-think ×3 + example check 21.2% (2.1k) → think-1,024 21.8% (2.9k) → no-think→think-1,024 cascade 23.7% (3.2k, N3)
→ think-1,024 ×3 + check 30.2% (8.8k) ≈ full thinking 29.9% (13.7k). gpt-oss-20b: low 37.7% (1.5k) → low + repair 44.8% (2.3k) → low ×3 +
check 47.9% (4.5k) → cascade to medium 49.8% (7.6k) > medium single 47.1% (8.7k). gpt-oss-120b: low 46.1% (3.2k), medium 56.8% (6.8k),
medium ×3 + MBR-exec 62.4% (20.3k); ceiling (oracle of 3 medium) 68.2%. Predictions: B-P2, B-P3, B-P5 confirmed; B-P1 mostly; B-P4 half
refuted (MBR-exec +1, not +2). On real problems the cheap label-free check is the statement's examples; more samples + that check beat
more reasoning for the 20b model, more reasoning beats more samples for the 120b model.

## 2026-10-14 10:47 UTC: H3b (facts compose), N2 / N4 results; H3c and N2b running

- H3b (PREREG_H3.md table): reader + robust snippet makes gpt-oss-120b feasible on 56 / 56 at low effort and 56 / 55 at medium (median
  gap 1.5%, all 7 tight-window instances), gpt-oss-20b 24 / 25; each fact alone is far lower. Re-run errors show our reader is a hidden
  contract: it returns floats and OR-Tools rejects them (`AddDimension ... argument 3 of type 'int64_t'`, 27 of 40 crashes for 120b low).
  Qwen3-32B: 0–3 of 56 in every arm, rewriting given calls into non-existent signatures (`RoutingIndexManager(n + 1, K, [0] * K)`).
  H3c (integer reader) pre-registered and running.
- N2 (one repair round): contest geometry ≈ a second sample + check at the same or half the extra tokens (20b 45%, Qwen 18%); routing
  0 → 7 / 3 (20b), 0 → 0 (Qwen), P1 refuted (fixing one crash exposes the next). N4 (repair, then escalate) adds ≈ 1 point over the plain
  cascade at similar tokens (20b 51.6% at 7.3k vs 50.3% at 7.5k). N2b (120b low, Qwen think-1,024 repair) running on a second 120b server.

## 2026-10-14 11:33 UTC: H3c, N2b, N4 results; H4 (helpers on real contest geometry) started

- H3c: an integer reader alone does not help either (120b low 14 / 10 of 56): the models write their own float literals into OR-Tools
  (1e7 slack). The missing fact is "integers everywhere" (in both snippets); with reader + robust snippet the integer reader adds ten
  instances for gpt-oss-20b (36 / 32 vs 24 / 25). Three facts compose: file layout, integer arguments, a first-solution strategy for tight
  windows.
- N2b: one repair round lifts gpt-oss-120b low 46.0 → 53.1% (4.6k tokens) and Qwen think-1,024 22.2 → 27.3% (4.4k). N4-P3 refuted on cost.
- H4 pre-registered (PREREG_H4.md) and running: 8 related helpers on the 311 contest problems (Qwen3-32B no-think, gpt-oss-20b low), the
  external-validity test of F1.

## 2026-10-14 11:34 UTC: honest novelty assessment of our methods (user: "so there is novelty over methods?")

| method | closest prior art | novel? | result |
|---|---|---|---|
| M1 likelihood filter for helpers | ContextCite-style pruning | weak | failed |
| M2 probe-verified behaviour sentence as tool doc | DRAFT, Play2Prompt (docs from calls); AutoMR (MRs as oracles) | yes | did not help |
| M3 per-helper probing | TroVE, GRETEL | weak | works, 6–10k tokens |
| M4 draft first, then refactor with helpers | De-Hallucinator, InlineCoder, ReGAL | no (the new "keep the algorithm" sentence adds nothing) | strong on steering |
| M5-V2 draft/rewrite disagreement settled by the metamorphic check | — (combination) | small | 32B 91.5% @ 0.8k, on the frontier; 8B no gain; synthetic only |
| N1 metamorphic example augmentation | MR-Adopt, CodeMetaAgent | yes | real negative (6% detection) |
| N2 one repair round | Self-Debugging, Olausson et al. 2024 | no (our part: split by failure type, matched cost) | best next step per token |
| N3 escalation cascade | Model Cascading for Code, FrugalGPT | no | +2.7 at −13% tokens (20b) |
| N4 repair then escalate | combination of N2 + N3 | small | +1 point |
Verdict: no strong method contribution yet; the novel methods (M2, N1) are negative and the positive ones are published or small
combinations. The project's contribution is diagnostic: matched one-fact interventions, metamorphic scoring, the helper-steering and
hidden-contract findings, "facts compose" at benchmark scale, and cost-accuracy maps of the cheap fixes.

## 2026-10-14 12:31 UTC: H4 result (helpers on real contest geometry) and FM (fact mining) started

- H4 (PREREG_H4.md): 8 related helpers on the 311 problems: Qwen3-32B no-think 12.1 → 13.7% (n.s.; 58% of programs call a helper; +21%
  tokens); gpt-oss-20b low 37.7 → 33.4% (96 lost vs 56 gained, p ≈ 0.002), mostly in programs that never call a helper: with the toolbox
  the model reasons less (median 1,168 vs 1,482 tokens on lost pairs) and writes different wrong solutions. F1's mechanism on real problems
  is distraction that shortens reasoning, and the low-effort reasoning model is the one hurt, opposite to the synthetic tasks.
- H3 complete: the 12-line file example alone is worth ≈ 20 instances for gpt-oss-120b medium (words only 6 / 2 vs 26 / 28).
- FM (PREREG_FM.md; prior art: Dynamic Cheatsheet, ExploraCoder, AutoManual/ExpeL, OptiMUS/LLMOPT/SAC-Opt): the model mines facts
  from its own failures on 8 instances, each fact admitted only if a counterfactual re-run adds ≥ 2 feasible programs; tested on 48
  held-out instances against no facts, unverified facts, hand facts and per-instance repair. Two chains on two gpt-oss-120b servers;
  transfer to gpt-oss-20b. Qwen server (GPU 0) stopped: no run uses it.

## 2026-10-14 13:30 UTC: FM (fact mining) result: the model finds two of the three facts, but verification by feasibility hurts; FM2 running

On 48 held-out Solomon instances (gpt-oss-120b low): no facts 7.3%, one repair round 25.0%, mined sheets 19.8 / 35.4% (verified) and
31.3 / 39.6% (unverified), hand facts 100%. Both chains find the file layout and "AddDimension's slack must be an integer"; none finds
integers everywhere, the None check or the tight-window strategy. Verification by end-to-end feasibility on 16 programs rejected right
facts because facts compose (a program that still misreads the file stays infeasible after the slack fix). All five predictions except
P5 refuted (PREREG_FM.md). FM2 (pre-registered): accept a fact if it halves its targeted failure signature, and allow short code facts;
chains C / D on the two 120b servers. 8042 (gpt-oss-20b) stopped; GPU 0 and 2 free.

## 2026-10-14 14:15 UTC: FM2 result: execution-verified fact mining works on one of two chains (7% → 64.6% on held-out instances)

Accepting a fact when it halves its targeted failure (and allowing short code facts) gives chain D 64.6% (31 / 31 of 48; median gap
1.2–1.5%) from three mined facts (skip the file's title lines; integers for AddDimension and every time callback; no disjunctions for
customers), vs 7.3% without facts, 25% with one repair round per instance, 100% with hand facts. Chain C admitted a harmful fact (24.0%).
Unverified sheets collapse to 3–10% (wrong code facts), so verification is now what makes the method work; the mining score picks the
better chain without test labels. Variance across chains is the open problem (PREREG_FM.md).

## 2026-10-14 14:33 UTC: generality tests for FM2 started (model: gpt-oss-20b; task: job-shop with CP-SAT, H5)

- FM2g (PREREG_FM.md): chain D's sheet (mined by 120b) given to gpt-oss-20b, and a chain mined by 20b itself; 8042 restarted on GPU 2.
- H5 (PREREG_H5.md): job-shop la01–la40 (OR-Library, downloaded), CP-SAT reference on CPU, no-facts baselines for gpt-oss-120b low (new
  server 8045 on GPU 0) and 20b low; FM2 is applied there only if a model is below 70% feasible. CVRPLIB (a second routing set) moved to
  a JavaScript site; not used.
- FM2 replication chains E–H running on 8043 / 8044.

## 2026-10-14 15:31 UTC: FM2 does not replicate (mean 32.5% over six chains); harness bug found in H5 (CPU-time limit vs multi-threaded CP-SAT)

- FM2 replication (PREREG_FM.md): chains E–H reach 22.9 / 39.6 / 27.1 / 16.7% on the held-out instances; with C and D the mean is
  32.5% (16.7–64.6%). The final mining score barely predicts the test score (Spearman 0.38). The mined sheets do not help gpt-oss-20b
  (4.2% with D's sheet; 0% self-mined). D's 64.6% came from one fact only it found ("no disjunctions for customers"). FM3 (pool the six
  chains' verified facts, prune by leave-one-out on the mining set) is pre-registered and running.
- **Harness bug (H5):** sandbox.run_python sets RLIMIT_CPU = the wall timeout. Multi-threaded CP-SAT (default or 8 workers) exhausts it in
  2–11 s of wall time and is killed by SIGXCPU, which the sandbox reported as "tle": the job-shop "timeouts" (4–7 per run) and our own
  reference on la21 / la29 / la38 were this bug (re-run alone: "tle" after 2–11 s). Fixed: run_python takes cpu_s; run_jssp uses a
  wall-time limit only (cpu_s = 64 × timeout). The stored H5 programs are being re-scored (old files kept as *.cpulimit_bug.jsonl).
  Audit of earlier results: Solomon programs use the single-threaded routing solver and contest programs are plain Python; the old
  synthetic CP-SAT runs (co_*.jsonl) have 67 "tle" of 26,118 rows (0.26%), so any effect there is negligible, but those rows are suspect.

## 2026-10-14 15:40 UTC: H5 (job-shop la01–la40, CP-SAT) after the fix: 85% / 79% feasible and optimal when feasible

gpt-oss-120b low 35 / 33 of 40, gpt-oss-20b low 31 / 32 (before the CPU-limit fix: 30 / 29 and 28 / 28), mean gap ≤ 0.04%. Remaining
failures are invented CP-SAT attributes and (20b) wrong models. The textbook CP-SAT task needs no mined facts; the H3 routing results
(layout + integer + strategy facts) are about a less familiar API and file format. PREREG_H5.md.

## 2026-10-14 16:33 UTC: FM3 (pool + prune) fails; fact mining closed as a partial negative; H4b (helper controls) started

FM3: pooled 22 facts → 27.1% on held-out, pruned 18 → 20.8% (both below the mean single chain). Fact-mining verdict in PREREG_FM.md:
7% → 21–40% on average, noisy verification and prose, one-error-at-a-time facts; longer sheets hurt. H4b pre-registered and running:
is the helper harm on real problems about plausibility (unrelated helpers), the "should use" instruction (a "most are not needed"
header), and does it hold for gpt-oss-120b? 8043 stopped, 8042 (gpt-oss-20b) restarted.

## 2026-10-14 17:44 UTC: H4b (helper controls on real problems) and figures 9–11

gpt-oss-20b low: 8 related "should use" 33.4% (p = 0.001), 6 unrelated 35.6% (p = 0.16), related + "most not needed" 35.4% (p = 0.11),
vs 37.7% without helpers; gpt-oss-120b low unaffected (46.1 → 45.3%, p = 0.62). Any toolbox shortens the 20b model's reasoning; the
synthetic steering effects of F1 do not carry over at this size. Figures (poc/make_figures_hard.py, shared style poc/make_figures_style.py):
fig9 contest cost-accuracy frontier, fig10 routing facts compose, fig11 helpers on real problems.

## 2026-10-14 17:58 UTC: proposal restructured (Section 4.4 Hard benchmarks); H6 (newer model family) started; answer-extraction fix

- PROPOSAL.md / PROPOSAL_ko.md: the hard-benchmark results moved out of Limitations into a compact Section 4.4 (table, four bullets,
  figures 9–11); the long methods bullet condensed there; backups in results/archive/*_before_hard_section_2026-10-14.md.
- H6 pre-registered (PREREG_H6.md): Qwen3.8-27B-FP8 (local, newest open model; Qwen3.5 architecture, hybrid Mamba: vLLM 0.22 needs
  --max-num-seqs 64 --language-model-only) on the contest set (no-think ×3, + helpers ×3, thinking ×1) and Solomon (3 arms ×2).
- **Extraction fix (poc/llm.py):** this model's template opens <think> in the prompt, so outputs carry only </think>; chat() now keeps
  the text after the last </think>, and returns no answer when thinking was requested and never closed (finish = length). Audit: the
  old extraction took a code block from inside truncated reasoning in 11 of 190 truncated Qwen3-32B full-thinking attempts (H2c), 2 of
  which passed: strict full thinking = 91 / 311 = 29.3% (reported 29.9%); the 31-problem runs had none. Conclusions unchanged.

## 2026-10-14 18:33 UTC: H6 running on four Qwen3.8-27B servers

Qwen3.8-27B without thinking writes long explanations before the code (≈ 3k output tokens on an 1000-rated problem, vs ≈ 0.7k for
Qwen3-32B no-think), so the runs are ≈ 4× slower than planned; started two more servers (GPU 1, 2) and run seeds in parallel
(poc/queues/queue_s2_h6b.sh). Its cost will be reported per problem as for every other model.

## 2026-10-14 18:59 UTC: new methods pre-registered and running (user: keep suggesting and testing methods; check related work)

PREREG_V.md: V1 "verify once, reuse the program" for routing (offline, CPU; the baseline published solver benchmarks use: one program
per problem class, picked on a few instances) and N5 approximate-oracle differential testing for contest geometry (ALGO, NeurIPS 2023,
extended to continuous answers: sampled / grid oracles with loose tolerance, accepted only if they pass the statement's examples, plus a
counterexample repair round), compared with N2. N5 runs first on Qwen3.8-27B no-think (all GPUs serve it for H6; its no-think programs
solve 108 / 311 = 34.7%, vs 12.1% for Qwen3-32B). Next candidates: train-set repair before reuse (routing); draft-first for the
real-problem helper distraction.

## 2026-10-14 19:01 UTC: V1 first arm: one validated program reused beats per-instance generation by a wide margin (routing)

gpt-oss-120b low, plain arm: of 16 programs generated for the 8 mining instances, the best is feasible on 4 / 8; reused unchanged on the
48 test instances it is feasible on 45 (94%), median gap 1.35%, 40 within 5% of the reference, for 28k generation tokens in total
(0 per new instance). Per-instance generation in the same arm: 7% feasible at ≈ 1.8k tokens per instance. Other arms running.

## 2026-10-14 19:13 UTC: PROPOSAL / PROPOSAL_ko: new Section 0 (primer: how LLMs solve geometry and optimization problems)

Added at the top of both files (user request): the two problem families; six approaches (direct answer, LLM as optimizer, program,
solver formulation, evolved heuristic, LLM + symbolic prover) with representative work (venues checked: EoH ICML 2024, ReEvo NeurIPS
2024, AlphaEvolve 2506.13131, OPRO ICLR 2024, Chain-of-Experts ICLR 2024); worked examples from our pilot (polygon area direct vs
shoelace program; 40-node colouring direct vs heuristic vs CP-SAT, with the max() API crash) and two from the literature (OPRO, FunSearch).
Backups: docs/archive/PROPOSAL*_before_primer_2026-10-14.md.

## 2026-10-14 19:29 UTC: V1 interim, V2 started, H6 routing done

- V1 (PREREG_V.md): reusing the best of 16 mining-instance programs gives 45 / 48 held-out instances (94%) for gpt-oss-120b low and
  medium (plain) and 120b low + docs, at 27–56k tokens in total; it fails where no candidate is feasible anywhere (gpt-oss-20b plain /
  docs, Qwen3-32B plain). V2 (repair on the mining instances, then reuse) pre-registered and running for Qwen3.8 plain on 8049.
- H6 Solomon (Qwen3.8-27B no-think): plain 8.9%, docs 46.4%, integer reader + robust 81.3% feasible (H6-P4 holds).

## 2026-10-14 20:37 UTC: H6, V1, N5 results; V2 re-run, N5b, H6b started

- H6 (Qwen3.8-27B, newest local model): contest no-think 33.0% (Qwen3-32B 12.1%) at 4.2k tokens; × 3 + example check 44.7%; helpers no
  effect (82 lost / 81 gained); one repair round +8.1; full thinking cap-bound (226 / 311 unclosed at 16k; finished attempts 95% correct).
  Solomon: facts still needed and compose (8.9 / 46.4 / 81.3%). Template effort control works (low / medium / xhigh): H6b running.
- V1 complete: one reused program reaches 94–100% on 48 held-out Solomon instances whenever a candidate is feasible on ≥ 4 of 8 mining
  instances (gpt-oss-120b all arms; gpt-oss-20b with reader + robust snippet), at 20–56k tokens in total.
- N5 (Qwen3.8): approximate oracles accepted on 68% of problems; flag 39% of wrong example-passers, 6.4% of correct; counterexample
  repair −1 (false alarms) vs N2 +25. N5b (oracle selection, gpt-oss) and V2 with fixed empty-output feedback started.
- Servers: 8046 / 8049 Qwen3.8 (GPU 0 / 2), 8042 gpt-oss-20b (GPU 1), 8043 gpt-oss-120b (GPU 3); 8047 / 8048 stopped.

## 2026-10-14 21:32 UTC: N5b closed (good detector, no gain), V2 gives 20b a reusable program but Qwen3.8 "fixes" by abandoning the solver; V3, N6 started

- N5b: approximate oracles flag 53–68% of wrong example-passers at ≈ 4% false alarms (gpt-oss-120b / 20b), yet selection among 3 samples
  adds +0.3 / +0.7 and counterexample repair +0.7 / +0.6: when the first passer is wrong the others are too. Contest geometry is
  generation-bound, not check-bound.
- V2: gpt-oss-20b plain goes from no feasible candidate to a program feasible on 45 / 48 held-out instances (gap 6.3%) after three repair
  rounds on the 8 mining instances; gpt-oss-120b's repairs never fix the tight-window instances; Qwen3.8's accepted repair replaced
  OR-Tools by a due-date-sorted nearest-neighbour heuristic: feasible on 48 / 48, 56% longer routes (read). Feasibility-only acceptance
  rewards giving up on optimisation.
- Started: V3 (V2 + "beat our greedy baseline by 10% on the mining instances", label-free) and N6 (one retrieved solved geometry problem
  as an exemplar, by statement BM25 or by the model's own draft; prior art SolveRank, USACO, AlgoSimBench).

## 2026-10-14 22:50 UTC: V2/V3 closed (repair-before-reuse unreliable for weak models); N6: one retrieved solved problem helps gpt-oss-120b, hurts 20b

- V3: the quality guard blocks Qwen3.8's degenerate greedy program, but no good program follows; gpt-oss-20b's V2 success (round 3) did not
  recur (0 / 8 in all rounds): V1 reuse stands when a working candidate exists, the repair variants are closed.
- N6 seed 1: a statement-retrieved solved geometry problem lifts gpt-oss-120b low 132 → 147 / 311 (p = 0.032; unflagged +13, p = 0.035; no
  extra tokens; no retrieved solution solves its target) and lowers gpt-oss-20b low 125 → 112 (p = 0.09). Retrieval by the model's own
  draft is weaker for 120b. Seeds 2–3 running. Prior art: SolveRank, USACO episodic retrieval, AlgoSimBench.

## 2026-10-14 22:51 UTC: H6b (Qwen3.8 effort) and a cap caveat; H6c started

Qwen3.8 thinking at effort low 44.4% (10.8k tokens), medium 37.3%, default 26.0%; no-think 34.7%. Our caps bind for this model: 158 of
311 no-think answers hit the 6k cap and 150–226 thinking attempts the 16k cap; finished attempts are 66–95% correct, so every absolute
Qwen3.8 number is cap-limited (relative findings unaffected). H6c re-runs no-think and thinking-low with a 28k cap on the idle GPUs 0 / 2.

## 2026-10-14 23:29 UTC: N6 does not replicate (correction)

Over three seeds the statement exemplar adds +1.2 points for gpt-oss-120b (p = 0.39; seed 1 alone: +4.8, p = 0.032) and costs gpt-oss-20b
2.0 (p = 0.14). The seed-1 claim in PROPOSAL (both languages) is corrected. Lesson kept: a single-seed p-value on 311 problems is not a
result; every positive method claim needs ≥ 3 seeds.

## 2026-10-14 23:29 UTC: V1s started (how many candidates does reuse need?), V1 for Qwen3.8 arms (CPU); 8043 stopped

## 2026-10-15 00:29 UTC: V1s (reuse needs one working candidate; 64 draws suffice even for gpt-oss-20b without facts), H6c no-think, V1 on job-shop started

- V1s: gpt-oss-20b low plain, whose per-instance programs were never feasible (0 / 112), yields one reusable program among 64 draws:
  45 / 48 held-out (94%, median gap 5.9%) for 107k tokens; + docs 94% (gap 2.3%). Qwen3.8: docs 94%, reader + robust 100% (16 draws);
  plain none in 16.
- H6c: Qwen3.8 no-think with a 28k cap 48.2% (150 / 311; 6k cap: 34.7%); thinking-low with 28k still running.
- V1-JSSP pre-registered and running on CPU (PREREG_V.md). Servers 8042, 8046 stopped (idle); only 8049 (Qwen3.8, GPU 2) is up.

## 2026-10-15 00:32 UTC: D1 started: distillation with self-replay (F5) on real contest geometry

PREREG_D1.md. Split 206 train / 105 test (crc32 % 3); 431 training examples = up to 3 distinct verified programs per train problem from
the teacher runs (159 train problems have one); student Qwen3-8B no-think LoRA; arms A (teacher programs) and B (+ the E4 self-replay
set); evaluation on the test split (3 seeds) and the E4 synthetic battery. Training on GPUs 1 / 3, base Qwen3-8B runs on GPU 0.

## 2026-10-15 01:30 UTC: V1 on job-shop (100%); D1 distillation hurts (12.1 → 4.8% on held-out contest problems); D1b′ started

- V1-JSSP: one program chosen on 8 training instances solves all 32 test instances for both gpt-oss models (gap ≤ 0.03%).
- D1: LoRA-distilling 431 verified teacher programs into Qwen3-8B no-think lowers the held-out contest split from 12.1% to 4.8% (A) and 3.5%
  (with self-replay, B); self-replay still protects the synthetic tasks (hull 118 vs 77 of 120). Read: students copy the teachers' terse
  style (72 → 50 lines, 12 → 5 comment lines; teachers 49 / 3) and lose the step-by-step comments the no-think base writes while coding.
  D1b′ (pre-registered): restore comments by having the base annotate each teacher program (kept only if still correct), and a self-data
  (STaR-style) arm.

## 2026-10-15 02:29 UTC: D1 clean split; self-data helps a little, teacher data hurts; duplicate statements in CodeContests; H6c

- 37 validated problems have a duplicate statement (Div. 1 / Div. 2 copies); 17 D1 test problems duplicated train problems → clean split
  (88). On it: base 12.9%, teacher programs 5.3% (A) / 4.2% (B), the model's own 63 correct answers 15.2% (D, comments kept).
- H6c: Qwen3.8 no-think 48.2% with a 28k cap (no attempt at the cap, 6.4k tokens); thinking-low 50.5% at 15.9k (113 still at the cap).
- Arm E (comment-restoring rewrite) re-running after a lookup fix; 8049 stopped.

## 2026-10-15 03:29 UTC: D1 arm E: restoring comments does not undo the harm (6.8% vs base 12.9%); D2 (self-training at scale, learnable teacher data) pre-registered

## 2026-10-15 04:29 UTC: D2: teacher programs hurt even on problems the student can solve (5.3%); own data neutral (15.2% vs 8-seed base 14.6%); D3 started

The F5 contrast holds on real contest problems for an 8B student: verified teacher programs damage it whatever their difficulty or
comment density (A, E, L: 5.3–6.8% vs 12.9–14.6%), its own verified programs do not (S, D: 15.2%) but do not help either. Read: the student
adopts the teachers' idiom and makes new logic errors on easy problems (1064_A). D3: hinted self-solutions (the student rewrites teacher
solutions in its own style, verified), pre-registered and running.

## 2026-10-15 05:41 UTC: D3 closed (hinted self-solutions 11.0%: distillation line closed); V1G: reuse removes the F1 harm on synthetic tasks

- D3: 219 verified own-style rewrites of teacher solutions (128 problems) + own data: 11.0% on the clean split (base 12.9–14.6%).
  Distillation of a few hundred programs never helps the 8B student on held-out contest geometry (D1–D3).
- V1G: one program chosen on 5 validation instances with known answers and reused: hull under 8 helpers 17–21% per instance → 100% on the
  55 test instances (Qwen3-8B / 32B); pooled 97.8% vs 76%. Label-free metamorphic selection picks a consistent-but-wrong hull program for
  8B (0%). Accidental self-kill: a pkill -f matched my own shell (exit 144); no run was affected.

## 2026-10-15 06:29 UTC: V1A: model-written brute-force oracles make reuse label-free only where the model can write the oracle

Qwen3-32B hull: oracle correct, reuse 100%; Qwen3-8B hull: the oracle is wrong and consistent (prints 3 everywhere), reuse 0%. With 5 known
answers both reach 100% (V1G). Next: condense the methods into one table in the proposal (it has grown long).

## 2026-10-15 06:49 UTC: V1G-mix / V1G-tb: a subtly wrong closest-pair program passes 5 labelled checks (even with large instances); agreement among the
## passers on 10 unlabelled inputs removes it: reuse 100% on all 10 task-model pairs under 8 helpers (per-instance 18–100%, pooled 76%)

## 2026-10-15 07:03 UTC: proposal condensed (7,457 → ≈5,500 words; methods in one table in Section 4.4; backups in results/archive/*_before_condense_2026-10-15.md)
A subagent replaced the method prose with one table (M1–M5, F5 self-replay, N1–N6, FM, V1, V2/V3, V1A, D1–D3), trimmed Sections 0–3 and
F1–F5, and added two corrections that were only in FINDINGS (strict full thinking 29.3%; CPU-limit bug). Secondary numbers it removed are
listed in its report and remain in FINDINGS / PREREG files. V1G-tb added to the V1 row (both languages).

## 2026-10-15 07:48 UTC: H6d: asked for code only, Qwen3.8 no-think still reasons (in prose and in 88 comment lines): −14% tokens, −2.2 points; N2m running

## 2026-10-15 08:25 UTC: N2m: repair rounds give +4.8 / +2.3 / +0.6 points (gpt-oss-20b low); 3 rounds = 3 samples + check (47.9%) at 76% of the tokens

## 2026-10-15 08:29 UTC: V1c started: reuse cost curve (how many candidates, how many tokens) and Qwen3-32B with 64 candidates

PREREG_V.md. CPU: poc/analyze_reuse_curve.py runs every candidate once on the 8 mining and (if any mining success) the 48 test instances,
cached per arm, then resamples k candidates. GPU 0: Qwen3-32B-AWQ generates 48 more mining candidates per arm (plain, docs).

## 2026-10-15 08:41 UTC: PROPOSAL / PROPOSAL_ko Section 0 primer rewritten simply (user request; writing session)

≈ 600 → ≈ 400 words: plain-language problem definitions, a six-row table with one concrete example per approach, two short worked
examples (polygon area; 40-node colouring) with the same pilot numbers. Backups: docs/archive/PROPOSAL*_before_simple_primer_2026-10-15.md.

## 2026-10-15 09:11 UTC: V1c: cost of reuse ≈ tokens per candidate / share of working candidates; facts raise that share 6× (gpt-oss-120b: 94% at 14k
## tokens with the documentation snippet vs 28k without); Qwen3-32B: 0–1 working program in 64 (reuse 0–10%)

## 2026-10-15 09:35 UTC: V1c complete; Figure 12 (reuse cost curve vs a new program per instance)
Qwen3.8 + reader + robust reaches 100% of the 48 held-out instances from 4 candidates (5k tokens in total); per-instance generation costs
≈ 70–85k tokens for 0–82%. figs/fig12_reuse_cost.png added to both proposals.

## 2026-10-15 10:16 UTC: V1p: a portfolio of the top 3–5 reused programs does not fix the 3 tight-window instances (all copy the documentation's
## first-solution strategy: a shared failure); only the robust fact does. Qwen3.8 + docs median gap 1.35 → 1.00%. V1p closed.

## 2026-10-15 10:29 UTC: V1x started: do reused routing programs transfer from 100-customer Solomon to 200-customer Homberger instances? (CPU only)
60 Homberger 200-customer instances + SINTEF best-known table in results/h3/homberger200; poc/analyze_reuse_size.py; PREREG_V.md.

## 2026-10-15 10:58 UTC: V1x: reused programs transfer to 200-customer instances: 60 / 60 feasible (reader + robust programs of all three models), gap ≈ 4%

## 2026-10-15 11:29 UTC: H2d (gpt-oss-120b high effort, 3 seeds, GPUs 0–2) and V1x-400 (reuse on 400-customer instances, CPU) started; PREREG_H2C / PREREG_V

## 2026-10-15 12:28 UTC: V1x-400: reused programs stay feasible on 60 / 60 400-customer instances; gap 9.6–11.8% at their fixed 30 s search (1.5 → 4 → 11%
## from 100 to 400 customers). H2d still running (no seed finished after 1 h).

## 2026-10-15 13:03 UTC: compact proposal draft written (writing session): PROPOSAL_DRAFT.md + PROPOSAL_DRAFT_ko.md

≈ 1,250 words: problem and questions, background (six approaches, related work, gap), method, preliminary results (F1–F5 table with
the hard-benchmark numbers, methods in two sentences), plan, limitations. Numbers taken from PROPOSAL.md as of 08:25 UTC; PROPOSAL.md
stays the full document.

## 2026-10-15 13:28 UTC: V1x-TL: 4× more search time lowers the 400-customer gap only 11.4 → 10.1% (prediction ≤ 6% refuted): the limit is the solver
## (OR-Tools GLS), not the time budget; proposal wording corrected. H2d (120b high) still running after 2 h.

## 2026-10-15 14:30 UTC: H2d: gpt-oss-120b high effort is cap-bound at 30k (47.9%; 418 / 933 attempts unfinished; finished ones 86.8% correct); H2e (64k
## cap, sharded over 3 servers, run_cc CC_SHARD) started

## 2026-10-15 16:28 UTC: H2e: gpt-oss-120b high effort with a 64k cap: 66.2% (≥ 2300 band 50.3%) at 29.9k tokens per problem (one seed)

## 2026-10-15 17:28 UTC: H2e replication started (gpt-oss-120b high, 64k, seeds 2–3 on GPUs 0–3): the 66.2% headline is one seed; ≥ 3 seeds required

## 2026-10-15 18:21 UTC: PROPOSAL.md / PROPOSAL_ko.md replaced by the compact proposal (user: use the existing files, not new ones)

The 13:03 draft files (PROPOSAL_DRAFT*.md) were folded into PROPOSAL.md / PROPOSAL_ko.md and deleted. New structure (≈1.5k words):
0 primer, 1 problem, 2 related work, 3 method, 4 preliminary results (F1–F5 table incl. hard-benchmark numbers, methods paragraph,
figs 9 / 10 / 12), 5 plan, 6 limitations, appendix of files. Numbers updated to 16:29 UTC (gpt-oss-120b high 66% one seed; reuse
transfers to 200- / 400-customer instances). Full previous version: docs/archive/PROPOSAL*_before_compact_2026-10-15.md.
Note for the experiment loop: keep PROPOSAL compact; update numbers in place (HANDOFF §0).

## 2026-10-15 20:11 UTC: PROPOSAL.md / PROPOSAL_ko.md rewritten in plain language with examples and a measured-baselines table (writing session)

User: "write compactly and easily with examples" and "you can also measure baseline researches". Each finding F1–F5 now opens with
one real, shortened example (polar_sort hull; signed-area lattice; invented RegisterUnaryLongLivingCallback; float-parsing slip; LoRA
249 vs 1,067 tokens). Section 4 lists the published baselines already measured on our tasks (B1–B4, TroVE vote, AlphaCode filter +
MBR-exec, Self-Debugging, FrugalGPT-style cascade, Dynamic-Cheatsheet-style memory) next to our methods. No new runs (writing only).
Backups: docs/archive/PROPOSAL*_before_easy_2026-10-15.md.

## 2026-10-15 20:28 UTC: H2e replicated: gpt-oss-120b high effort 66.2% over 3 seeds (206 / 204 / 208) at 30.1k tokens; ≥ 2300 band 49.2%. Compact
## proposal: two numbers updated in place (both languages); nothing restructured.

## 2026-10-15 20:32 UTC: F2R pre-registered and started: F2 on Solomon (a needed travel-time helper that rounds to nearest vs rounds up vs warns)
Calibration without an LLM: a correct OR-Tools model with rounded travel times is feasible on 33 / 56 instances (23 window violations),
with rounded-up times on 56 / 56. Runs: gpt-oss-120b low (GPU 0), Qwen3.8 no-think (GPU 1). PREREG_F2R.md.

## 2026-10-15 21:29 UTC: F2R: F2 replicates on Solomon: a needed travel-time helper that rounds (instead of rounding up) costs 26–34 points of feasibility
## (gpt-oss-120b 95 → 69%, Qwen3.8 94 → 60%), failures are time-window violations, a warning comment does not help (64 / 65%).
## Compact proposal: F2 paragraph extended by one sentence, plan item (2) marked done (both languages).

## 2026-10-15 22:29 UTC: docs/notes/FIX_MAP.md: failure → fix map with token costs (draft for plan item 3), from the pre-registered results; plan item (3)
## in the compact proposal points to it (both languages). All planned experiments are done; nothing running.

## 2026-10-15 23:30 UTC: N7: routing contest failures by type (crash → repair, wrong answer → escalate) = plain escalation (50.3 / 56.4%); repairing
## wrong answers before escalating is what adds the point (N4 51.6 / 57.7%). FIX_MAP row corrected.

## 2026-10-16 02:29 UTC: V1x-J started (CPU, no LLM): reused job-shop programs on the 42 larger OR-Library instances (up to 50 × 10, 20 × 20); PREREG_V.md

## 2026-10-16 04:28 UTC: V1x-J: reused job-shop programs: 42 / 42 larger OR-Library instances feasible, mean gap 0.24–0.44% (max 4.3%) to a 120 s CP-SAT
## run; compact proposal reuse row extended in place (both languages)

## 2026-10-16 07:58 UTC: N8 (three-level cascade): low→medium→high 62.8% @ 19.0k, medium→high 65.0% @ 20.2k vs always-high 66.2% @ 30.1k (gpt-oss-120b,
## 3 seeds); N9 (repair at medium effort) and H7 (Qwen3.6-35B-A3B) started on GPUs 0, 2, 3

## 2026-10-16 08:33 UTC: N9: one repair round at MEDIUM effort fixes 41 / 139 low-effort failures vs 38 for a fresh medium attempt (n.s., seed 1);
## chaining them (repair, then fresh medium) gives 58.8% @ 9.6k tokens, a new contest frontier point (PREREG_N.md).
## H7 part 1: Qwen3.6-35B-A3B (≈ 3B active) no-think 42.6% @ 3.4k on contest geometry (3 seeds; × 3 + examples check 54.0% @ 10.3k),
## close to gpt-oss-120b low; Solomon per instance 0% plain, 37% with the integer reader + robust snippet (varied unit / index slips;
## PREREG_H7.md). N10 pre-registered and started (GPUs 1 + 3): can the fix / tool be chosen automatically from the first failure?
## Fix-menu factorial with Qwen3-32B-AWQ on 9 geometry tasks + 8 optimization problems; routers computed offline (PREREG_N10.md).

## 2026-10-16 08:59 UTC: N10: choosing the fix from the first failure's error signal does NOT beat the best single fix (geometry 88.9 vs 89.8%,
## optimization 73.0 vs 76.0% at equal tokens; leave-one-task-out). The right fix follows the problem type, not the error type;
## cheap per-domain defaults are strong (geometry: remove the toolbox 80.6% @ 0.4k, think 97.2% @ 6.1k; optimization: BM25 snippets
## 70% @ 0.5k). Oracle routing would save tokens in geometry (91.7% @ 1.0k vs 2.5k) and add 9 points in optimization (PREREG_N10.md).
## H7 V1 reuse: Qwen3.6-35B-A3B, reader + robust: one program from 16 candidates is feasible on 48 / 48 held-out Solomon instances
## (per instance 37%); plain: no candidate works (0 / 16), so reuse cannot help.
## (proposal: models list + negative-methods row updated in place, both languages)

## 2026-10-16 09:01 UTC: N11 (probe a few instances per problem, commit to the option with the best check pass rate): geometry 82.2% @ 3.2k
## (thinking 96.7% @ 6.2k), optimization 74.7% @ 4.2k (BM25 snippets 72.0% @ 0.5k): refuted. Two probes are too few and the label-free
## check is blind to consistent errors; per-domain defaults from the fix map stay the best choice. LLM router (N10 P4) running on GPU 1.

## 2026-10-16 09:04 UTC: N9 replicated (3 seeds): medium-effort repair = a fresh medium attempt (98 vs 100 of 381 failures, p = 1.0) at 12% fewer
## tokens; the chain (repair, then fresh medium) 59.9% @ 9.1k is +3.1 points over medium alone but only +1.3 on seed 3: not claimed.
## 2026-10-16 09:05 UTC: N10 P4: the LLM's own pick of the fix (85.2 / 69.0%) is worse than the best single fix (89.8 / 76.0%); N10-M2 (gpt-oss-20b) started on GPUs 0 + 2
## 2026-10-16 09:30 UTC: correction: the 10-16 entries from 08:45 on carried estimated times up to 30 min late; replaced by the times from queue_log (pre-registrations were written before each launch).
## 2026-10-16 09:32 UTC: N12 (seed 1): agreement between two tool conditions as the escalation gate is the most accurate label-free policy (Qwen3-32B geometry 99.1% @ 3.7k vs thinking 97.2% @ 6.1k; optimization 82.0%; gpt-oss-20b 100 / 93–95%), but the pre-registered token bounds fail; seeds 2–3 running. N10-M2 (gpt-oss-20b): router again no better; snippets again the best cheap default (PREREG_N10.md).
## 2026-10-16 09:34 UTC: N10-M3 (Qwen3.6): toolbox harmless in geometry; snippets the best cheap default in optimization (91% vs 64% with the full manual); thinking arm hit the 16k cap (setup failure), re-running at 48k on GPUs 1 + 3.

## 2026-10-16 09:53 UTC: PROPOSAL / PROPOSAL_ko reorganised around why it matters (writing session; user: "I can't feel that these are the important problems")

New Section 1 "Why this matters" (silent errors in deployed code; "give the model more" is the default and can hurt: full manual .07 <
no doc .23; token cost: high effort 4.4× the tokens of medium for +9 points). Results reordered: R1–R4 on real benchmarks first (facts;
verify once and reuse; pay for reasoning only when the examples fail, incl. N8 cascade 65.0% @ 20.2k vs always-high 66.2% @ 30.1k; R4 = N10:
fix by problem type, not error message), then mechanisms M1–M4 on generated tasks. Recent results added: N8, N9 (in R3 framing), N10, H7
(model list), V1x-J, N12 seed 1 (plan, preliminary). Corrected the generated-task count (13 geometry + 8 optimization, not 9 + 8).
Backups: docs/archive/PROPOSAL*_before_why_2026-10-16.md.
## 2026-10-16 09:54 UTC: N13: escalating also when the program disagrees with an approximate brute-force oracle recovers the points the examples-only cascade lost: medium→high 66.3% @ 25.7k vs always-high 66.2% @ 30.1k (N8 65.0% @ 20.2k); token bounds missed (PREREG_N.md).
## 2026-10-16 09:59 UTC: N13b: oracle only when medium passes the examples: 66.3% @ 24.7k (always-high 66.2% @ 30.1k). docs/notes/CRITIQUE.md written
## (user request: constructive criticism): main points: the unifying claim is "the check is the bottleneck"; reuse has close 2026 prior art;
## F1 vanishes for gpt-oss / Qwen3.6; cost ignores input tokens (BM25 prompt 1.8 × the sheet) and CPU; small suites (N12 vs thinking 3 vs 1 items).
## 2026-10-16 10:03 UTC: N12 geometry replicated (3 seeds): agreement gate = always-thinking accuracy (99.1%) at 61–79% of its tokens (Qwen3-32B).

## 2026-10-16 10:29 UTC: N12 optimization replicated (Qwen3-32B, 3 seeds: AGREE 81–85% vs thinking 67–68% vs snippets 69–72%, at 11 × the snippet
## tokens). Qwen3.6 thinking at 48k: correct whenever it finishes, but 27% of geometry items need > 48k (mean 32.6k tokens) for no gain over
## no-think (98.1% @ 1.0k): for Qwen3.6 thinking is a fix to avoid, and the agreement gate that escalates to it is dominated by the cheap default.
## 2026-10-16 10:35 UTC: N14 (adapt a verified program to a problem with one more rule): no gain (Qwen3-32B 0/60 like scratch; Qwen3.6 3/60 vs 2/60); the source lacks the new rule's API facts and adaptation even breaks verified lines (7/24). N14b (adapt + the new rule's snippet) started on GPUs 0 + 2.
## 2026-10-16 10:39 UTC: N14b: adapting a verified CVRP program plus the time-window snippet: Qwen3-32B VRPTW 18/24 optimal vs snippet alone 7/24 (p = 0.007, every seed) vs scratch 0/24; no gain from a TSP source to CVRP, Qwen3.6 +4/24 n.s.
## 2026-10-16 10:39 UTC: compact proposal (restructured by the writing session at 09:53) updated in place, both languages: R3 table + N13 row; related work + 2605.14141 / 2608.27296; plan: N12 replicated, N14b.
## 2026-10-16 11:29 UTC: N14c (job-shop + release dates): adapting the verified job-shop program: gpt-oss-120b 80/80 feasible vs 72/80 from scratch (p = 0.008), Qwen3-32B 30/80 vs 4/80 (p < 1e-6), failing source 0/80; Qwen3-32B's failures rewrite lines the rule does not touch. gpt-oss-20b TSP→CVRP adaptation hurts (13 vs 24/36). N14d (minimal-edit instruction; verify the adaptation once and reuse) and N14c on two more models started (PREREG_N14.md).
## 2026-10-16 11:35 UTC: N14d: 'change as few lines as possible' lifts Qwen3-32B's job-shop adaptation from 30/80 to 54/80 feasible (p = 0.0005; no effect on VRPTW, 17 vs 18/24); one verified adapted program covers all 32 held-out release-date instances (gpt-oss-120b, gap 0.00%).
## 2026-10-16 11:36 UTC: FIX_MAP: two rows added (consistent errors → a different second opinion; a problem gains a rule → minimal-edit adaptation + the new rule's snippet + reuse). Proposal plan line updated in place (both languages) with N14c / N14d.
## 2026-10-16 12:30 UTC: N14c on 4 models: adapting the verified job-shop program to release dates gives 80/80 for gpt-oss-120b, gpt-oss-20b and Qwen3.6 (scratch 72, 61, 59) and one reused adapted program covers 32/32 held-out for Qwen3-32B (its scratch candidates never work). N14e: tardiness helps Qwen3-32B (18 vs 2/80); flexible job-shop: adaptation hurts gpt-oss-120b (36 vs 67/80 with the snippet) while the snippet alone helps (76). N15 (which solver library: CP-SAT / routing / MIP / none / free choice) pre-registered and started on GPUs 0–2.
## 2026-10-16 12:30 UTC: proposal plan clause (both languages) and FIX_MAP 'gains a rule' row refined with N14c / N14e (adaptation hurts a strong model when the rule restructures the solver model).
## 2026-10-16 12:48 UTC: N15 (which solver library): free choice = habit (CP-SAT, routing for VRP); the best library differs by model and problem (Qwen3-32B bin packing MIP 23/24 vs CP-SAT 1/24; Qwen3.6 TSP plain Python 22/32 vs routing 2/32); hindsight best per problem +4 to +18 points over free choice. A 3-instance tournament helps Qwen3-32B (+14) but hurts gpt-oss-120b (−9); a per-instance portfolio of all libraries (best feasible objective, no reference) beats every single policy for all 4 models (64.5 / 84.5 / 78.5 / 94.5%) at ≈ 4 × tokens; at equal budget a second library beats a second sample only for the weak-habit models (PREREG_N15.md).
## 2026-10-16 12:49 UTC: proposal R4 extended in place by one sentence (both languages): solver library = tool choice (N15 / N15d). N15e (library choice on job-shop la01–la40, 4 models) started on GPUs 0–3.
## 2026-10-16 14:21 UTC: N15e (job-shop library choice): every model's default is CP-SAT; CP-SAT is near-optimal when it runs, plain Python almost always feasible but 25–430% worse, MIP times out; portfolio of all four: 79–80/80 within 5% for Qwen3.6 / gpt-oss-20b / gpt-oss-120b. N15f: a fallback cascade (default, then other libraries only when the plan is infeasible) keeps 96–98% of the portfolio's accuracy at 34–84% of its tokens (synthetic) and the same feasibility at 50–91% (job-shop). Seed-3 replication of N15 + N14c started on GPUs 0–3 (Qwen3-32B job-shop cap 4096 instead of 8000; its programs average 0.9k).
## 2026-10-16 14:21 UTC: FIX_MAP row added (solver library by habit → default + fallback cascade / portfolio); proposal R4 sentence extended in place (both languages) with the cascade numbers.
## 2026-10-16 14:34 UTC: seed-3 replication done: N15d portfolio (66.0 / 84.7 / 78.3 / 93.3% vs best single 50.0 / 72.3 / 60.3 / 81.7%) and N14c (adapt verified job-shop program: 120/120 for three models, Qwen3-32B 82/120 with minimal edit vs 12 from scratch, all p < 1e-4) hold on 3 seeds; token / failure-kind profiles added (libraries crash, plain Python is suboptimal: complementary). User instruction 14:3x: analyses report tokens, finish reasons, failure kinds and log-probs where stored, not only accuracy.
## 2026-10-16 14:45 UTC: N16 (log-probs, per user request): invented OR-Tools API names have much lower token log-probs than real ones (AUROC 0.84 / 0.86 / 0.90 for Qwen3-32B / Qwen3.6 / Qwen3-8B), but triggering documentation on low confidence or on execution failure never beats always giving the exact snippet, which is also the cheapest (shorter programs: 0.47 vs 0.54k, 0.66 vs 0.95k output tokens).
## 2026-10-16 15:30 UTC: N14b addendum: gpt-oss-20b VRPTW adapt + snippet 21/24 vs snippet 18/24 at fewer tokens (n.s.). N16b: calls to unneeded geometry helpers are as confident as needed ones (AUROC distractor-lower 0.21 / 0.06): steering is invisible in log-probs, unlike invented API names (0.84–0.90). P1 (prompt rewording robustness on contest geometry, gpt-oss-120b + Qwen3.6, 2 rewordings × 3 seeds) started on GPUs 0–3.
## 2026-10-16 16:28 UTC: P1: rewording the contest prompt (two variants × 3 seeds × 2 models) changes accuracy by +1.3 to +1.9 points and tokens by ≤ 6%, within seed noise; per-problem agreement with the original ≈ seed-to-seed agreement (CRITIQUE item 9 addressed).
## 2026-10-16 16:31 UTC: N17: a second model (Qwen3.6) as the second opinion flags 41% of wrong example-passing gpt-oss-120b programs at 8.8% false alarms; cascade 65.5% @ 25.2k (brute-force oracle: 66.3% @ 24.7k). N18 (Qwen3.6 contest programs with log-probs) running on GPUs 0–2.
## 2026-10-16 16:32 UTC: docs/notes/CHECKS.md (user question 'isn't it solved by verifying the output?'): the cheap checks never reject a correct program but accept 24–37% of wrong contest programs (examples), 24–36% of wrong geometry programs (symmetry), 61–79% of wrong plain-Python optimization plans (feasibility); second opinions catch 41–49% of the contest misses at 7–9% false alarms.
## 2026-10-16 16:32 UTC: proposal R3 first sentence extended in place (both languages): the examples check never rejects a correct program but accepts 24–37% of wrong ones (CHECKS.md).
## 2026-10-16 16:51 UTC: N18: token log-probs of Qwen3.6 contest programs separate wrong from correct example-passers only weakly (AUROC 0.61 mean, 0.69 min); most low-confidence tokens are in the reasoning comments; confidence-based selection +1.3 points. N12-M4 (agreement gate on Qwen3-8B) started on GPUs 0–2.
## 2026-10-16 17:09 UTC: N12-M4: the agreement gate on Qwen3-8B geometry beats always-thinking on every seed (99.1 / 98.1 / 97.2 vs 97.2 / 95.4 / 94.4%) at 71–81% of its tokens. N19: the same gate on gpt-oss-120b contest programs (with vs without helpers) fails (56.9% @ 11.8k vs 56.8% @ 7.1k): gpt-oss's two programs share their mistakes; a second opinion pays only when its errors are independent.

## 2026-10-16 17:29 UTC: PROPOSAL / PROPOSAL_ko updated with recent results and figures (writing session; user: "update ... with examples", "explain with visualizations")

New figures (poc/make_figures_explain.py; same style as the other figures; palette validated): fig0 fix flow (which fix for which
situation), fig13 checks leak (CHECKS.md), fig14 reasoning policies for gpt-oss-120b (N2, N8, N13), fig15 agreement gate (N12, 3 seeds),
fig16 adapting a verified program (N14c, 3 seeds), fig17 solver-library portfolio (N15d, 3 seeds). Text: R2 now includes adaptation
(N14), R3 the leaky checks + brute-force escalation (N13) + second opinion (N12, with the gpt-oss failure N19), R4 the library choice
(N15 / N15f); methods table updated (log-prob-triggered docs N16 negative). Backups: docs/archive/PROPOSAL*_before_figs_2026-10-16.md.
## 2026-10-16 18:01 UTC: X1 (short-answer competition math, MATH-500 + AIME 24/25; PREREG_X1.md written by the writing session at 17:53) started by the experiment session at the user's request on GPUs 0–3: Qwen3-32B / gpt-oss-20b / Qwen3.6, text vs program vs thinking, 3 seeds; addendum X1-P6 (text–program agreement less leaky than text–text). poc/run_math.py rewritten (the prepared version was overwritten by mistake).
## 2026-10-16 18:10 UTC: X2 pre-registered (verify once, reuse on GSM-Symbolic numeric variants: one checked solver per template vs per-instance answers, priced in tokens); starts after X1. X1 harness bug (math_verify timeouts fail in threads → every grade 0) found from the raw outputs and fixed by regrading in worker processes; gpt-oss-20b low regraded: text 85.9–86.6%, program 69.1–70.2% (560 problems × 3 seeds).

## 2026-10-16 18:15 UTC: PROPOSAL / PROPOSAL_ko: an example for every benchmark and every method (writing session; user request)

Section 2 now has a benchmark table with one real example each (Codeforces 1620_B with its sample input/output, Solomon c101 customer 1,
OR-Library la01 job 1, a generated hull instance, generated optimization sizes). Section 5's two tables now describe what each
published baseline and each of our methods does with a concrete example. No new results. Backups: docs/archive/PROPOSAL*_before_examples_2026-10-16.md.
## 2026-10-16 18:25 UTC: user: the proposal reads as heuristic / debugging; reframed in docs/notes/PROPOSAL_CORE_DRAFT.md (three failure mechanisms with label-free signatures — missing knowledge, context steering, reasoning difficulty — each needing a different resource; compute allocation by mechanism vs by difficulty) and pre-registered the decisive test U1 (PREREG_U1.md; runs after X2). Prior art checked: Snell et al. ICLR 2025 (difficulty-based allocation), verifier blind spots (Rajput et al. 2609.01345: blind spot 0.12 → 0.55 with student size on MATH), correlated errors (Kim et al. / Goel et al. ICML 2025).
## 2026-10-16 18:29 UTC: X1 part 1 (gpt-oss-20b, competition math): a program answer agreeing with the text answer is wrong 0.3% (MATH-500) / 6.8% (AIME) of the time vs 1.5% / 13.5% for two text samples (decorrelation holds beyond computation), but the gate does not save tokens because medium effort is cheap for this model. X2 restarted on the idle GPUs 0 + 2; U1 waits for X1 and X2.
## 2026-10-16 18:34 UTC: user: computation-only topics feel superficial / debug-like. Pre-registered a research question (docs/prereg/PREREG_VIEWS.md): when can a model catch its own mistakes? Error correlation between a model's views (tool on/off, library, text vs program, recall-first) should predict the leak and gain of self-verification across ≥ 15 measured settings, and knowledge errors should be shared across views (factual QA test with PopQA after U1). Computation becomes the measuring instrument (exact labels), not the topic.
## 2026-10-16 18:39 UTC: user: go beyond computation. Math ladder pre-registered: X1 competition math (running), X2 numeric-variant word problems (running), X3 verbal optimization problems → models (NL4OPT + IndustryOR; PREREG_X3.md; after X2), X4 formal proofs in Lean 4 (miniF2F; Lean v4.15 + Mathlib being installed under /SSD/lean_postech; predictions in PREREG_X3.md). U1 moved after X3.
## 2026-10-16 19:07 UTC: X3 part 1 (gpt-oss-20b, words → optimization models): failures move from API facts to modelling (70% of failures run and print a wrong value; the API snippet adds only +2–3 points); two solver formulations by the same model agree on wrong answers as often as two samples (IndustryOR 28.6% vs 30.8% of agreeing pairs wrong), while a text-reasoning view is more independent (12.3%). X2 solver runs had crashed (int ids) → fixed and re-running on GPU 2.
## 2026-10-16 19:29 UTC: X2 (math word-problem variants): one solver per template reused across variants is only as good as its check: verified programs are 99–100% right on held-out variants, but only 47–60% of templates get one in 4 tries (programs overfit the shown instance or misparse numbers); with per-instance answers as fallback, reuse gains +1.7 / +2.0 / −0.2 points at 59–89% of the tokens. Reuse pays where per-instance answers are unreliable (routing 7%), not where they are already 91–95%.
## 2026-10-16 19:30 UTC: X3 part 2: Qwen3-32B replicates gpt-oss-20b on word problems → optimization models (API snippet +0–2 points; mip–CP-SAT agreement wrong 26% vs mip–mip 30% vs mip–text 13.5% on IndustryOR). X4 (Lean 4 miniF2F, gpt-oss-20b, k = 8) started on GPU 2.
## 2026-10-16 20:29 UTC: X4 part 1 (Lean 4 miniF2F, gpt-oss-20b): 66 / 244 statements proved with 8 attempts (15.8% of attempts); a third of the attempts that give a proof cite Mathlib lemmas that do not exist (Nat.pos_of_gt, Nat.sum_range, old Lean-3 spellings), the proof-world analogue of invented OR-Tools methods. Feedback round vs fresh sample and Qwen3-32B with log-probs running on GPU 2.
## 2026-10-16 21:35 UTC: X4 part 2 (Lean, Qwen3-32B with log-probs): 31 / 244 proved (gpt-oss-20b 66); 38% of attempts hit unknown names, but token confidence barely separates invented Mathlib names from real ones (AUROC 0.60 vs 0.84–0.90 for invented OR-Tools methods) — plausible, compositional names are written confidently. X4-P2 refuted: telling gpt-oss-20b 'these names do not exist' fixes 3.4% vs a fresh sample 3.2% (and it invents more names). Fact feedback with similar existing names + types (X4-P2b) running on GPU 2.
## 2026-10-16 21:44 UTC: X4-P2b: giving the 3 most similar existing Mathlib names + types fixes 2.7% of attempts with invented lemma names (plain feedback 3.4%, fresh sample 3.2%): in proofs an invented lemma usually stands in for a step that is not a library fact (337 / 412 attempts have other errors too), so — unlike invented OR-Tools methods — it is a reasoning gap, written confidently and not cured by facts.
## 2026-10-16 22:30 UTC: X1 part 2 (Qwen3.6): no-think text 98.3% / 68.3% beats thinking 91.7% / 47.8% (213 answers cut at 28k), so every gate escalating to thinking loses. X3 part 3 (Qwen3-32B thinking): thinking LOWERS NL4OPT from 78.0% to 56.7% at 16 × the tokens — while reasoning, the model writes the lower-level objective API and invents SetMaximize / SetMinimize (104 crashes in one seed): compute can add knowledge failures. U1 started on GPUs 0, 2, 3 (Qwen3-8B on port 8056 after a port-guard refusal).
## 2026-10-16 22:32 UTC: X4 part 3 (Lean, Qwen3.6): 133 / 244 miniF2F statements proved with 8 attempts (38% of attempts; gpt-oss-20b 66, Qwen3-32B 31); its invented Mathlib names do carry low confidence (AUROC 0.81 vs 0.60 for Qwen3-32B): the 'knowledge gap = low confidence' signature holds for some models only. U1 analysis script written before any U1 output (poc/analyze_u1.py).
## 2026-10-16 23:47 UTC: VIEWS meta-analysis (56 settings): different views are much less error-correlated than resampling (math text–program kappa 0.12–0.38 vs text–text 0.41–0.68; geometry toolbox on/off 0.19–0.34 vs 0.54–0.79; word problems mip–text 0.20–0.36 vs mip–mip 0.59–0.73), and for a fixed first view the less correlated second view leaks less in 13 / 14 comparisons; but kappa does not predict leaks ACROSS domains (pre-registered Spearman 0.36 < 0.7) because wrong answers coincide at domain-specific rates. Two solver formulations of a verbal problem are nearly as correlated as resampling.
## 2026-10-17 00:29 UTC: incident: all four vLLM servers terminated at 2026-10-16 23:51:25 (NCCL watchdog in every engine at once). Lost: U1 thinking arms and the X1 Qwen3-32B thinking runs (1,674 / 1,680 done, written only at the end). Harnesses now write rows as they complete (run_geo_cross, run_math with resume). All four GPUs re-running the lost arms. VIEWS meta-analysis was unaffected.
## 2026-10-17 02:56 UTC: second incident: servers starved again (NCCL watchdog stuck 480 s at 01:51–01:59 and 02:17–02:25) while the host load average was ~2,800 and swap was full (other containers); I also found and killed 5 orphaned Lean processes of mine (one 16 GB, 5 h; subprocess timeout killed lake but not lean → Lean checks now kill the whole process group). run_geo_cross / run_co got --resume; the thinking arms re-run under a retry loop (up to 6 attempts, finished rows kept). VIEWS-P4: shared text–program errors are on harder math problems (3 / 3 models, small n), but shared IndustryOR errors are on easy problems with ambiguous gold values (e.g. integer vs continuous).

## 2026-10-17 03:11 UTC: PROPOSAL_slides.pptx (writing session; user: proposal PPT, compact, easy, examples, visualizations, default template)

14 slides in the default Office look (white, Calibri, Office accent colours; layouts Title Slide / Title Only), built by
poc/make_slides.js (pptxgenjs; run with NODE_PATH pointing at a pptxgenjs install). Content: background + why programs, why it matters,
core claim (three mechanisms from docs/notes/PROPOSAL_CORE_DRAFT.md), benchmarks with examples, mechanisms 1–3 (figs 10, 15, 13, 14), views
kappa (VIEWS meta-analysis), reuse / adapt (figs 12, 16), the math ladder X1–X4, baselines, progress (U1 running), takeaways; speaker notes on
every slide. Validated (validate.py) and visually checked via LibreOffice renders.
## 2026-10-17 03:23 UTC: U1 partial (Qwen3-8B only): allocating by mechanism beats allocating by difficulty at equal tokens in optimization (36.0% vs 27.0% @ ~4.9k, the fact chosen on 49 items) and narrowly in geometry (95.4% vs 94.4% @ 5.7k); pooled 66.8% vs 62.0%. Qwen3-32B and Qwen3.6 still running.
## 2026-10-17 03:29 UTC: raw-output check of the running U1 thinking arms: Qwen3-32B geometry think 88/90 correct at 6.0k tokens, optimization 62/92 at 5.5k (all finished); Qwen3.6 think hits the 28k cap on all 5 finished geometry items and 11/49 optimization items: pre-registered a sensitivity analysis with the same-condition 48k run from N10-M3 (PREREG_U1.md addendum). X1 Qwen3-32B thinking re-run: 138/560 rows per seed, all finished, 3.8–4.1k tokens. Host swap is full again (load ~120).
## 2026-10-17 03:30 UTC: VIEWS-P5 (factual QA, PopQA, Qwen3-8B): knowledge errors are shared across views (error kappa 0.75–0.91 vs 0.12–0.38 for text vs program in math); when two views agree the answer is still wrong 38–63% of the time (math 0.3–19%); thinking adds +1.8 points at 70× the tokens. Self-checks catch format / tool / reasoning-path errors, not missing facts.

## 2026-10-17 03:47 UTC: PROPOSAL_slides.pptx simplified for beginners (writing session; user: too much text, unclear figures)

8 slides, no research figures: each result slide shows one concrete example (code line, check outcome, step flow) plus 2–4 plain bars drawn
as shapes; plain-language titles (three kinds of mistakes: doesn't know the library / distracted by extra tools / the problem is hard).
Generator: poc/make_slides.js.
## 2026-10-17 04:15 UTC: PROPOSAL_slides.pptx (writing session): slides 6–9 rebuilt as concrete stories (slide 6 two prompts → wrong vs right OR-Tools call; slide 7 adds the 4-strategy bars, Qwen3-32B geometry 3 seeds: helpers 59% @ 0.6k, task only 77% @ 0.4k, always think 98% @ 5.9k, compare-then-think 99% @ 4.3k; slide 8 real samples of 1064_A / 630_O; slide 9 retitled 'Same problem every day: check one program, reuse it'). Generator: poc/make_slides.js.
## 2026-10-17 04:31 UTC: U1 (decisive test) done: allocating facts / second opinions / thinking by mechanism beats allocating thinking by difficulty at equal tokens (82.5% vs 73.9% pooled over 3 models × 2 domains; difficulty is even below uniform 77.1%). But an exploratory baseline — give the fact to every item first, think only when its check fails — reaches 87.2% at far fewer tokens: the win is 'facts before compute', not signature routing. VIEWS-P5 on Qwen3.6 (PopQA): kappa direct–recall 0.74 again, shared errors concentrated in the least popular facts; thinking +5.0 points at 200 × tokens.
## 2026-10-17 04:34 UTC: U1b (experiment session): a Snell-faithful baseline (difficulty bins that may pick any arm, LOTO) reaches 78.7% pooled vs MECHANISM 82.5% at 80% of its tokens; always-FACT 79.3% at 0.44k tokens beats every adaptive policy in optimization for all three models; with Qwen3.6's 48k thinking run the ordering holds. Together with the fact-first baseline (87.2%) recorded at 04:31: 'facts before compute' is the result. U1r (seeds 2–3 of the cure arms, 3 models) started on GPUs 0, 2, 3 to replicate it (positive claims need ≥ 3 seeds).
## 2026-10-17 04:35 UTC: VIEWS-P5 replication (PopQA, Qwen3.6) recorded in PREREG_VIEWS.md: kappa direct–recall 0.74 (holds); thinking +5.0 (refutes ≤ +2) but its net gain is +28 items in the most popular bin and −1 in the least popular (Qwen3-8B: +28 / −3): compute recalls weakly-held facts, never adds missing ones. 37 / 1,500 thinking runs hit the 4,096 cap (all wrong).
## 2026-10-17 05:36 UTC: U1r Qwen3-8B replicated on cure seeds 2–3: FACT-FIRST-THEN-THINK best on every seed (73.6 / 72.6 / 72.1% vs MECHANISM 66.8 / 67.3 / 64.9%, DIFFICULTY 62.0 / 60.6 / 62.0%) at fewer tokens than MECHANISM. U2 pre-registered and started on GPU3: does it survive with RETRIEVED facts (BM25 snippets / a retrieved algorithm note instead of hand-written ones)?
## 2026-10-17 05:38 UTC (hourly-cron session): X6 pre-registered (PREREG_X3.md): Qwen3-32B thinking on NL4OPT/IndustryOR loses 21 points (56.7% vs 78.0%) because 314 of its 343 crashes call one invented method (Objective().SetMaximize / SetMinimize); new arm 'thinkf' = thinking + the 6-line pywraplp snippet tests whether the fact makes thinking pay on external benchmarks, and FACT-FIRST-THEN-THINK vs think-first. Queued for GPU1 after the X1 re-run (poc/queues/queue_s2_x6.sh; GPU3 went to U2). run_nlopt.py now writes rows as they finish and resumes. U1r partial (Qwen3-8B cure seeds 2 / 3; full record left to the experiment session): MECHANISM 67.3 / 64.9% vs DIFFICULTY 60.6 / 62.0% (U1r-P1 holds for this model); FACT-FIRST-THEN-THINK 72.1% @ 4.4k (seed 3) is again the best policy. PROPOSAL / PROPOSAL_ko: one row added to the 'our methods' table (facts first, then think).
## 2026-10-17 05:46 UTC: U2 (retrieved instead of hand-written facts), Qwen3-8B, 3 seeds: retrieved-first-then-think 72.1 / 68.3 / 68.8% pooled vs hand-written fact-first 73.6 / 72.6 / 72.1% vs difficulty 62.0 / 60.6 / 62.0% (U2-P1/P2/P3 hold for this model). BM25 often retrieves a near-miss note in geometry (hull → ray casting: 1/12 vs 12/12), but the check routes those failures to thinking, so a wrong fact costs tokens more than accuracy. PREREG_U1.md. Qwen3-32B / Qwen3.6 U2 + U1r still running.
## 2026-10-17 06:33 UTC: U1r + U2 done (3 models × 2 domains × 3 cure seeds). Pooled per seed: FACT-FIRST-THEN-THINK 87.2 / 87.3 / 86.5% @ ≈ 2.5k tokens > RETRIEVED-FIRST-THEN-THINK (BM25 facts, deployable) 84.1 / 84.1 / 83.5% @ ≈ 3.2k > MECHANISM 82.5 / 83.5 / 82.2% @ 4.2–4.7k > uniform 76.6–77.1% > DIFFICULTY 73.9 / 74.0 / 75.5%; ALWAYS-FACT 79% @ 0.44k is the cheapest. All pre-registered U1r / U2 predictions hold. X6 (does the API fact make thinking pay on NL4OPT / IndustryOR; Qwen3-32B, Qwen3-8B, Qwen3.6) started on GPUs 0 / 3 / 2 at 06:31 (PREREG_X3.md X6 + addendum).
## 2026-10-17 07:17 UTC: repository reorganized for git (user request): docs/ (FINDINGS.md, prereg/, notes/, archive/), poc/queues/ (all queue scripts), docs/README.md index of experiments by theme; path references updated in 160 files (running queue scripts moved but not edited).
## 2026-10-17 07:37 UTC: simpler execution (user request): bench.py = one entry point (list / serve <model> / run <benchmark> <arm> / analyze <id>) that fills in the settings of the reported experiments; the 72 Python files that hard-coded /NAS/SJ/POSTECH/nlp now compute the repository root from their own location. Live check from another folder: `bench.py run popqa direct --model q8b` gave 308/1,500 = 20.5% (the recorded Qwen3-8B direct run: 20.7%); test output deleted.
## 2026-10-17 08:39 UTC: X1 Qwen3-32B thinking done (re-run after the server crashes): thinking 97.4 / 77.2% (MATH-500 / AIME) @ 5.4k vs text 86.1 / 19.4% @ 0.95k; the text == program gate keeps 97.2% at 77% of the tokens on MATH-500 but costs more than always thinking on AIME; text–program agreement leaks 4× less than text–text (X1-P6 holds). Grader bug fixed: sympy's '6 + 9 i' was not matched to '6+9i' (program accuracy +0.6–0.7 points, all models regraded). Raw check of Qwen3.6 thinking: 213 / 1,680 runs ended at the 28k cap with no answer, incl. level-1 problems, and our sampling (T 0.7, no presence penalty) differs from the model card (T 1.0, top_k 20, presence_penalty 1.5, 80k budgets): X1-Q36R pre-registered and started on GPU1 (PREREG_X1.md). The same setup affects the Qwen3.6 thinking cells of U1 / U2 / X6.
## 2026-10-17 08:40 UTC: X6 Qwen3-32B (NL4OPT + IndustryOR, 3 seeds; PREREG_X3.md): the 6-line API fact turns thinking from −13 points (52.0% vs 65.4%, 314 invented Objective().SetMaximize calls) into +6 (thinkf 72.0% vs mipf 66.2%; IndustryOR +16); fact-first-then-think 72.4% @ 1.3k tokens matches always-thinkf (72.0% @ 5.5k) at 23% of the tokens. X6-P2 holds, P1 / P3 mostly (71 invented calls remain with thinking on; think → mipf is 1.6 points better at 5 × the tokens).
## 2026-10-17 09:33 UTC: X6 Qwen3-8B: thinkf 72.2% @ 7.2k > think 67.7% > mipf 51.7% @ 0.45k > mip 34.3%; fact-first-then-think 68.3% @ 2.45k (−3.9 vs always-thinkf at 34% of its tokens: 22% of fact programs run but print a wrong value for both models; thinking would fix ~31% of those, and it breaks 71 right ones for Qwen3-32B but only 35 for Qwen3-8B, so the leak costs only the 8B model). For the 8B model thinking pays even without the fact (P5 refuted); for Qwen3-32B it pays only with it. Card sampling check so far: 0 of 413 X1 and 0 of 206 X6 Qwen3.6 thinking runs hit the 80k cap (old setting: 73 of 1,087 X6 runs at 30k). U1-Q36C (Qwen3.6 U1 thinking arm, card sampling) pre-registered and started on GPU3.
## 2026-10-17 10:13 UTC: user: consider smaller models = models that run on one RTX 3090 (24 GB). SIZE pre-registered (docs/prereg/PREREG_SIZE.md + addendum with a 24 GB fit table): Qwen3-1.7B / 4B / 14B-AWQ (downloading) and gpt-oss-20b on the U1 suites and X6, vs the existing Qwen3-8B / 32B; cost also as active parameters × tokens; cross-size cascade (small model + fact, escalate to Qwen3-32B thinkf). Existing data already says Qwen3-8B (fits a 3090) with fact + thinking matches Qwen3-32B on X6 (72.2 vs 72.0%). To free a GPU, the old-sampling Qwen3.6 X6 thinking arms were stopped by PID (partial 555 / 529 rows; replaced by the card-sampling X6c arms); its mip / mipf finish first.
## 2026-10-17 10:37 UTC: SIZE part 1 (gpt-oss-20b, fits one RTX 3090): X6 thinkf 74.9% @ 2.3k tokens > Qwen3-32B thinkf 72.0% @ 5.5k (5% of its compute); fact-first-then-think 73.0% @ 0.7k; U1 optimization fact-first-then-think 94–97% @ ≈ 1k vs Qwen3-32B 79–85% @ ≈ 2.8k (geometry at ceiling, 100% without help). Paused the Qwen3.6 card-sampling runs X6c (423/2,070) and U1-Q36C (35/624): vLLM 0.22 builds a CPU tensor of every request's output tokens each step when presence_penalty is set, so 80k-token thinking ran at 0.6–1.1k tok/s (ETA 7–18 h); GPUs 0 / 3 went to the 3090-class lanes (Qwen3-14B-AWQ, Qwen3-4B; Qwen3-1.7B on GPU2). X1-Q36R continues on GPU1 (694/1,680). To try when resuming: VLLM_USE_V2_MODEL_RUNNER=1 (penalties kept on the GPU).
## 2026-10-17 11:32 UTC: SIZE part 2 (no-thinking arms, all sizes): on X6 the API fact's gain grows strictly as the model shrinks: +0.8 (Qwen3-32B), +7.9 (14B-AWQ), +17.4 (8B), +31.3 (4B), +44.4 points (1.7B: 0.1% → 44.5%; its crashes are invented OR-Tools attributes). SIZE-P1 holds on X6, not on the generated U1 suites (they also need the algorithm; 1.7B cannot use the optimization snippet). Thinking arms of 1.7B / 4B / 14B-AWQ still running; X1-Q36R 1,024 / 1,680.
## 2026-10-17 12:35 UTC: SIZE, Qwen3-1.7B on the U1 suites (3 cure seeds; results/u1_q17.log): FACT-FIRST-THEN-THINK 42.3 / 44.7 / 42.3% @ 7.2k tokens is again the best policy (uniform gated thinking 36.5–39.9%, MECHANISM 29.8–33.2%, DIFFICULTY 28.8–36.1%, ALWAYS-FACT 25% @ 0.55k); almost all of it is geometry (75.9% with fact-first, seed 1) — the 1.7B model solves ≤ 10% of the optimization suite with any fix (oracle 10%). Its thinking hits the 16k cap on 13% of optimization items (4B: 20%; 8B: ≈ 17%).
## 2026-10-17 13:44 UTC: SIZE, Qwen3-1.7B on X6 (results/x3/analysis_x6_q17.log): mip 0.1%, mipf 44.5% @ 0.47k, think 1.2% @ 7.7k, thinkf 38.2% @ 7.1k: at 1.7B thinking hurts even with the fact (thinkf < mipf), and fact-first-then-think 50.1% @ 2.65k beats every single arm; thinkf → mipf 56.2% (two views). vLLM's V2 model runner (to keep presence penalties on the GPU) does not start for Qwen3.6 ("Model Runner V2 has not yet supported mamba_cache_mode='align'"; without prefix caching the engine died during start-up): the paused Qwen3.6 card-sampling runs stay paused (they would take 7–18 h with the V1 runner). GPU2 instead runs SIZE-CC (pre-registered in PREREG_SIZE.md): gpt-oss-20b, which fits a 3090, at medium and high effort with a 62k cap on the 311 Codeforces geometry problems — its earlier medium runs were cut at 16k on 85–93 of 311 problems. run_cc.py now writes rows as they finish and resumes.
## 2026-10-17 14:36 UTC: SIZE done (PREREG_SIZE.md part 3): with the fact first and thinking only on a failed check, models that fit one RTX 3090 match or beat Qwen3-32B: Qwen3-14B-AWQ X6 thinkf 76.0% (32B: 72.0%) and 87–92% on the optimization suite (32B: 79–85%); gpt-oss-20b X6 74.9% at 5% of the 32B compute, and as the first stage of a cascade to the 32B model 73.2% at 8%. Below 14B the optimization suite stays ≤ 47% whatever the fix; geometry is solved from 4B up. P2, P5, P6 hold; P3 half (4B fact-first −17.8 vs always-thinkf on X6); P4 refuted for 4B → 32B (52.6%), holds for 14B-AWQ / gpt-oss-20b → 32B. Started X1-SIZE (competition math for Qwen3-4B / 8B / 14B-AWQ) on GPUs 0 / 3; SIZE-CC (gpt-oss-20b contest geometry, 62k) running on GPU2.

## 2026-10-17 15:17 UTC: reframe (writing session; user: the main frame is solving computational math efficiently and effectively): PROPOSAL.md / PROPOSAL_ko.md rewritten around a 5-step recipe (write a program; add the missing fact; run a free check; think only when the check fails; reuse a checked program) with U1/U2 (fact first, then think on failure: 87.2% @ 2.5k vs difficulty 73.9% @ 4.1k) and SIZE (fact gain +44 → +1 from 1.7B to 32B; 24 GB-GPU models match Qwen3-32B) as the headline; new figs 18–20 (poc/make_figures_frame.py); PROPOSAL_slides.pptx rebuilt (11 slides, poc/make_slides.js); README intro reframed. Backups: docs/archive/PROPOSAL*_before_reframe_2026-10-17.md. Keep the frame; update numbers in place.
## 2026-10-17 15:33 UTC: SIZE-CHK (offline, pre-registered): requiring two cheap fact programs to agree (RESAMPLE) before skipping thinking repairs most of fact-first's leak: Qwen3-8B 72.4% @ 5.1k (= always-thinkf 72.2% @ 7.2k), Qwen3-14B-AWQ 75.6% @ 2.9k (76.0% @ 5.6k), gpt-oss-20b 74.9% @ 1.9k, Qwen3-32B 74.8% @ 2.6k (> always-thinkf 72.0%); Qwen3-4B only 57.8% (its fact programs are wrong consistently). A no-fact program as the second view leaks a bit less but escalates far more for ≤ 8B. X1-Q36R 1,669 / 1,680 (rows are graded at the end of the run).
## 2026-10-17 17:05 UTC: baselines restored in the reframed proposal (writing session; user: why no related baseline results?): PROPOSAL.md / PROPOSAL_ko.md section 7 is now a table of published methods measured here vs the recipe on the same problems, accuracy @ tokens (Snell-style difficulty allocation 74% @ 4.1k vs 87% @ 2.5k; always-high 66.2% @ 30.1k vs 66.3% @ 24.7k; CodeT 96.0% vs symmetry check 99.7%; DRoC 72% @ 2.1k vs exact snippet 77% @ 1.7k; S2A 64% / scope sentence 76% vs needed tools only 92%; Dynamic Cheatsheet 31–40% vs reuse 94%; Mixture-of-Thought cascade on MATH-500); slide 11 'Compared with published methods' added (12 slides).
## 2026-10-17 17:36 UTC: X1-Q36R (PREREG_X1.md): with the model card's sampling and an 80k cap, Qwen3.6 thinking reaches 99.6% on MATH-500 and 94.4% on AIME (old setting: 91.7 / 47.8%, 213 runs cut at 28k; now 4 of 1,680), mean 30k tokens on AIME; text without thinking 98.3 / 68.3%. Most of the gain is the budget (counting runs past 28k as failed: 95.3 / 51.1%), the sampling adds ≈ 3 points. The text == program gate keeps 99.3% on MATH-500 at 44% of thinking's tokens. 'Thinking hurts Qwen3.6' was a setup failure. Started U1-Q36D on GPU1: Qwen3.6's U1 thinking arm with an 80k cap and T 1.0 / top_k 20 but no presence penalty (vLLM applies it on the CPU; pre-registered addendum).
## 2026-10-17 17:55 UTC: results at a glance (writing session; user: show the results compactly, easily, intuitively): fig21_results_glance.png (six small bar panels, recipe step vs the usual way or a published method, accuracy · tokens; poc/make_figures_frame.py) at the top of README and in PROPOSAL / PROPOSAL_ko section 2; slide 5 draws the same six panels natively (13 slides).
## 2026-10-17 18:05 UTC: slides reordered (writing session; user: method slide after the problem / findings): Problem (title, polygon, words) → Findings (at a glance; Finding 1 fact, 2 small models, 3 two versions, 4 think on failure, 5 reuse) → Method (recipe built from the findings, all together, published methods) → Next. 13 slides, poc/make_slides.js.
## 2026-10-17 18:08 UTC: self-consistency baselines (offline, majority of the 3 seeds per item): X6 word problems — majority of 3 fact programs (mipf) 68.4% @ 1.1k (Qwen3-32B), 69.9% (14B-AWQ), 72.8% (gpt-oss-20b), 64.3% (8B), 49.3% (4B), below our check-gated fact-first at similar tokens (Qwen3-32B 72.4% @ 1.3k; with the two-program check 74.8% @ 2.6k); majority of 3 thinking runs (thinkf) is the most accurate at 3–7× the tokens (79.4% @ 16.4k for Qwen3-32B, 80.0% @ 16.7k for 14B-AWQ, 77.1% @ 6.9k for gpt-oss-20b). Competition math — majority of 3 text answers: Qwen3-32B 89.2% @ 2.3k on MATH-500 (text == program gate: 97.2% @ 3.4k), 23.3% on AIME; gpt-oss-20b 92.4% @ 1.9k (gate 95.7% @ 1.9k); Qwen3.6 99.0% @ 3.8k (gate 99.3% @ 4.0k), AIME 76.7% @ 13.8k (thinking 94.4% @ 30k). A second *view* (program) beats a second *sample* (self-consistency) at equal cost; more samples of thinking buy the last points at many times the tokens.
## 2026-10-17 18:12 UTC: user: extend to proofs and other math, incl. geometry / optimization. PREREG_PROOF.md: phase 1 (queued; waits for downloads + a free GPU) = formal proofs in Lean 4 on miniF2F (244), compiler as the exact check: specialized provers that fit a 3090 (Goedel-Prover-V2-8B, DeepSeek-Prover-V2-7B, downloading to /SSD/huggingface) vs general models, 8 attempts, compile-gated loop; phase 2 premises retrieved first; phase 3 geometry proofs (LeanEuclid or AlphaGeometry IMO-AG-30 with its symbolic engine as the tool); phase 4 optimization proofs (competition inequalities in Lean; LP optimality certificates checked exactly). run_lean.py gen now writes rows as they finish, resumes, and takes --think; poc/analyze_proof.py written before the runs.
## 2026-10-17 18:36 UTC: X1-SIZE part 1 (PREREG_X1.md): competition math for 3090-class models: Qwen3-14B-AWQ thinking 97.3% / 73.3% (MATH-500 / AIME) vs Qwen3-32B 97.4 / 77.2% at similar tokens; Qwen3-8B 97.0 / 68.3%; the text == program gate keeps all but 0.2–0.3 points at 78–79% of thinking's tokens; all four predictions hold for both models. Qwen3-4B, gpt-oss-20b contest geometry, Qwen3.6 re-runs (U1 112/624, X6 154/2,070) still running; the proof run waits for a free GPU.
## 2026-10-17 19:35 UTC: check-in: all four GPUs busy (X6d 488/2,070, U1-Q36D 342/624, SIZE-CC 1,392/1,866, X1-SIZE q4b 4,947/5,040; the proof run waits for a GPU). With the 80k cap the Qwen3.6 thinking runs now stop at the cap on 1% (U1 geometry 2/162, optimization 2/180, X6 1/488) instead of 60% / 19–26%; geometry thinking averages 33k tokens.
## 2026-10-17 20:36 UTC: X1-SIZE complete (Qwen3-4B: thinking 96.6 / 66.7%, gate 95.7% @ 81% of thinking's tokens). PROOF phase 1 restarted with the provers' own prompt and thinking (32k cap): the first Goedel-Prover-V2 run used our general prompt with thinking off, an off-spec setup that would have biased the comparison against it (564 attempts kept apart as gpv2ourprompt).
## 2026-10-17 21:36 UTC: U1-Q36D done (PREREG_U1.md): Qwen3.6's U1 thinking arm with an 80k cap solves 97% of geometry (was 38–41% at 28k) at ≈ 33k tokens per item; re-pooled headline over 3 models unchanged: fact-first-then-think 86.7–87.5% @ 2.5–2.7k > retrieved-first 83.5–84.3% > mechanism 82.2–83.7% > uniform 76.9–77.9% > difficulty 73.7–74.8%. Proof runs now parallel: Goedel-Prover-V2 continues on GPU3, DeepSeek-Prover-V2 started on GPU1, Qwen3-14B thinking waits for the next GPU.
## 2026-10-18 00:39 UTC: check-in: all GPUs busy (SIZE-CC 1,838/1,866: gpt-oss-20b medium with a 62k cap 52.4% on contest geometry (16k: 47%), its high-effort runs hit the 62k cap on half the problems so far; X6d 1,788/2,070; Goedel-Prover-V2 1,472 and DeepSeek-Prover-V2 1,271 of 1,952 proof attempts). Prep for PROOF phase 3 (geometry proofs, CPU only): AlphaGeometry's repository (IMO-AG-30, JGEX-AG-231 and its DD+AR symbolic engine) in /SSD/lean_postech/ag with a small venv; /SSD/lean_postech/ag/ddar_one.py runs the engine without a language model (baseline: which problems need no auxiliary construction).
## 2026-10-18 01:37 UTC: (1) SIZE-CC: gpt-oss-20b medium with a 62k cap: 52.4% of 311 contest geometry problems (3 seeds; 16k cap: 47.0%), 14 of 933 runs at the cap: P1 holds. High effort: the seed-2 file had a NUL-filled line (a torn write on the NAS) that made every resume crash, so 10 problems are missing; queued to finish on the next free GPU (queue_s2_sizecc_fix.sh), then the pre-registered analysis. All resumable harnesses (run_cc, run_math, run_nlopt, run_lean, run_geo_cross, run_co) now skip such torn lines instead of crashing. (2) Geometry proofs, phase-3 baseline: AlphaGeometry's symbolic engine alone (DD+AR, no language model, CPU) proves 12 of IMO-AG-30 (paper: 14); one problem (IMO 2022 P4) fails to parse in this engine version. (3) GPU2's stale claim from SIZE-CC removed: the Qwen3-14B thinking proof run started on GPU2.
## 2026-10-18 05:02 UTC: (1) Formal proofs (PREREG_PROOF.md): specialized provers that fit a 3090 prove the most miniF2F statements with 8 attempts — Goedel-Prover-V2-8B 180 / 244 (73.8%), DeepSeek-Prover-V2-7B 165 (67.6%) vs general Qwen3.6 133, gpt-oss-20b 66, Qwen3-32B 31 — and almost never invent lemma names (6–7% vs 22–40% of failed attempts), at 2–3 × the tokens. (2) X6 with Qwen3.6 fixed (80k): the fact turns thinking from −9 to +4.5 points; fact-first-then-think 78.2% @ 3.0k vs always-thinkf 79.1% @ 22.6k. (3) SIZE-CC: gpt-oss-20b on contest geometry, low → medium escalation 54.6% @ 11k vs gpt-oss-120b medium 56.8%; its high effort overruns 62k on half the problems. Started: Qwen3.6 thinking and gpt-oss-20b medium on the proofs (GPUs 0 / 1), Goedel 24 more attempts on its 64 unsolved statements (GPU3); Qwen3-14B thinking proofs still on GPU2.
## 2026-10-18 06:39 UTC: proofs: Qwen3-14B-AWQ with thinking proves only 21 / 244 (vs Goedel-Prover-V2-8B 180, Qwen3.6 no-think 133) at 9k tokens per attempt: thinking does not replace knowing Lean 4 (16k caps, Lean 3 syntax, invented names). Extractor fix (':=' and 'by' on separate lines; all finished proof files re-checked, only Qwen3-14B changed: +1 statement). Phase 3a started on GPU2: gpt-oss-20b proposes auxiliary points for the 18 IMO-AG-30 problems AlphaGeometry's engine cannot prove alone; the engine checks each proposal (pre-registered).
## 2026-10-18 07:36 UTC: geometry proofs: gpt-oss-20b proposed 288 auxiliary points (18 problems × 16); 122 stopped at the 16k cap without a clause; DD+AR is checking the rest (CPU, ≤ 600 s each). Second proposer started on GPU2: Qwen3.6 with thinking (30k cap). The engine scripts are now in the repo (poc/geoproof_ddar_one.py, poc/geoproof_ddar_aux.py; they run in a small venv with numpy / scipy, see /SSD/lean_postech/ag).
## 2026-10-18 08:36 UTC: geometry proofs, first result: gpt-oss-20b's one-point proposals prove 0 of the 18 IMO-AG-30 problems AlphaGeometry's engine cannot do alone (288 proposals: 42% cut at 16k, 22% rejected by the engine, 104 valid, none completes a proof). Qwen3.6 with thinking proves 129 of 244 Lean statements (133 without): thinking does not help general models on Lean. Started phase 3b: the same with a 30k budget, with and without the construction definitions as the fact.
## 2026-10-18 09:36 UTC: Lean: gpt-oss-20b at medium effort proves 72 of 244 (low: 66) at 9 × the tokens. Geometry: Qwen3.6 with thinking proposes the point that proves IMO 2014 P4 (d = midpoint of b c) — 1 of the 18 problems the engine cannot do alone — but 151 of its 288 proposals stop at the 30k cap; re-run with 80k on GPU2 (pre-registered). DeepSeek-Prover-V2 gets 24 more attempts on its 79 unsolved statements (GPU1). Phase 3b (gpt-oss-20b with / without the construction definitions) is being checked.
## 2026-10-18 10:36 UTC: the Qwen3.6 geometry proposer's server died at 10:11 (NCCL watchdog during a host-load spike, 15-min load 552) after 22 of 288 proposals; relaunched with retries (resumes). Started PROOF phase 2 on GPU0 (pre-registered): Qwen3.6 sees a Lean-verified proof of the most similar other statement before writing — the 'fact first' step for proofs.
## 2026-10-18 11:32 UTC: proofs, phase 2: a verified similar proof in the prompt does not help Qwen3.6 (133 / 244 with and without; first attempt 77 vs 94; invented names 23%) — refutes PROOF-P8. Geometry, phase 3b: with a 30k budget gpt-oss-20b's proposals prove 1 of 18 (IMO 2014 P4), with or without the construction definitions (16k: 0). gpt-oss-20b + worked example started on GPU0 (first launch used the wrong model through a copied script; stopped within a minute, no rows).
## 2026-10-18 12:19 UTC: proofs phase 2: a verified similar proof also does not help gpt-oss-20b (65 vs 66 of 244).
## 2026-10-18 12:36 UTC: proof cascade (offline): a cheap general model before the prover keeps 180 / 244 but saves no compute (98–105%): prover cost is spent on statements nobody proves, so routing easy statements to a cheap model does not pay; the attempt budget does. Started on GPU0: Goedel-Prover-V2 revising its failed first attempts from Lean's error lines vs a fresh attempt (pre-registered).
## 2026-10-18 13:36 UTC: optimization-type proofs (inequalities / bounds, 50 of the 244 Lean statements): the provers prove them as often as other statements (72% / 66%), general models much less (Qwen3.6 48%, gpt-oss-20b 10%). Started: DeepSeek-Prover-V2 repair from Lean errors (GPU2); AlphaGeometry's engine alone on JGEX-AG-231 (CPU) as a larger geometry baseline. Qwen3.6 80k geometry proposals done, being checked.
## 2026-10-18 14:36 UTC: (1) JGEX-AG-231 baseline: AlphaGeometry's engine alone (no language model) proves 187 of 231 (44 left for proposers). (2) Two harness failures fixed and re-run: the Goedel revision run stopped at 16 of 107 because long failed proofs + a 32k output request exceeded the 40k context (max_tokens now fitted to the prompt; failed requests are recorded, not fatal); the DD+AR check of the Qwen3.6 80k proposals crashed on an engine exception (numericals.InvalidLineIntersectError; now counted as 'not proved').
## 2026-10-18 15:36 UTC: proofs: repairing a failed Goedel proof from Lean's error lines proves half as many as simply sampling a fresh attempt (11 vs 22 of 107, same tokens; with our single-turn repair prompt). Geometry: Qwen3.6 with an 80k budget writes valid points (184 / 288) but still unlocks only IMO 2014 P4. Started: JGEX-AG-231 proposer test (44 problems the engine cannot do alone; GPU0) and the DeepSeek-Prover repair run again (GPU2).
## 2026-10-18 16:36 UTC: repair from compiler errors loses to a fresh attempt for DeepSeek-Prover-V2 too (5 vs 13 of 112). Started phase 4b (GPU2): a hand-written 10-line inequality toolkit before the 50 bound statements, Qwen3.6 (pre-registered: ≥ 29 of 50, baseline 24).
## 2026-10-18 17:36 UTC: phase 4b: an inequality fact sheet does not help Qwen3.6 on Lean bound proofs (21 vs 24 of 50). Geometry on easier problems: gpt-oss-20b's auxiliary points make 13 of the 44 JGEX problems provable (engine alone 187 / 231 → 200). Refocus (user asked whether the work is important): pre-registered MODEL (docs/prereg/PREREG_MODEL.md) — when does the recipe win, and can 10–30 labelled items pick the right policy for a new task / model; offline on 63 stored cells.
## 2026-10-18 17:39 UTC: refocus step 2 started — automatic facts (X6-AUTO, pre-registered in PREREG_X3.md): instead of the hand-written 6-line snippet, the prompt gets the solver library's own public names read by introspection (dir()); Qwen3-32B / Qwen3-8B / Qwen3.6, with and without thinking, on GPUs 0 / 3 / 2. The policy model (MODEL) is computing offline.
## 2026-10-18 17:40 UTC: MODEL (refocus step 1, offline, 63 cells): 'fact first, think on failure' is the best single default (regret 1.4 points vs each cell's best policy; always thinking 8.4, even with free tokens 5.8); 30 labelled problems of a new task choose the right variant with 0.6 points of regret (10: 2.0). The exact decomposition FF − THINK = P(pass) × [P(cheap right | pass) − P(think right | pass)] holds in every cell. PROPOSAL / PROPOSAL_ko: one paragraph added (§4).
## 2026-10-18 18:36 UTC: automatic facts, part 1: an introspected list of the solver library's names is worse than the hand-written 6-line snippet without thinking (Qwen3-32B 56.1 vs 66.2%; Qwen3-8B 44.3 vs 51.7%, though above no fact 34.3%): the list steers the model to names it cannot use (an enum passed to CreateSolver, low-level constraint calls). Names are not usage. Goedel-Prover-V2 with 32 attempts proves 187 / 244 (180 at 8); each extra proof costs 67 × the tokens of the first ones.
## 2026-10-18 19:36 UTC: automatic facts: the introspected name list also hurts Qwen3-8B with thinking (57.5% vs 67.7% without anything). Next automatic fact started (X6-VER, GPU3): show the model its own check-passing program for the most similar problem of the other benchmark (selected by the label-free check, not by answers).
## 2026-10-18 20:36 UTC: automatic facts: a list of the library's names fails (Qwen3-32B thinking still invents SetMaximize 241 times; fact-first 63.1% vs 72.4% with the snippet), but the model's OWN check-passing program for a similar problem of the other benchmark works as well as the hand-written snippet (Qwen3-8B: 51.0% vs 51.7%; no fact 34.3%), selected by the label-free check, no human and no answers. Running for Qwen3-32B (GPU0) and Qwen3.6 (GPU1); DeepSeek-Prover's 32-attempt tail done.
## 2026-10-18 21:36 UTC: automatic facts: the mined similar-problem example matches the hand-written snippet without thinking for Qwen3-32B too (66.0 vs 66.2%), but in the fact-first pipeline it loses for Qwen3-8B (60.0 vs 68.3%): it makes more wrong programs run (pass-but-wrong 35% vs 30%) because the model copies the other problem's formulation. Started X6-VER2: the shortest check-passing program as the fact (usage without a formulation to copy).
## 2026-10-18 22:35 UTC: automatic facts: the shortest check-passing program as the fact matches the hand-written snippet without thinking (Qwen3-8B 52.1 vs 51.7%) with the fewest crashes, but more of the programs that now run are wrong (38% vs 30%): fixing the API removes the crash that used to flag a wrong formulation, so the 'runs and prints' check leaks more.
## 2026-10-18 23:36 UTC: automatic facts in the full pipeline: for Qwen3-32B the model's own check-passing program for a similar problem (mined from the other benchmark, no human, no answers) replaces the hand-written snippet — fact-first with the agreement check 75.8% @ 3.0k vs 75.2% @ 3.0k hand-written — and repairs its thinking (52.0 → 71.4%); for Qwen3-8B it is 6 points short. Extending to Qwen3-14B-AWQ and the shortest-program fact on GPUs 0 / 3.
## 2026-10-19 00:36 UTC: the introspected name list also breaks Qwen3.6's thinking (47.2% vs 59.6% with no fact; 294 wrong-argument errors in low-level calls it exposes). Started automatic facts for gpt-oss-20b (GPU2).
## 2026-10-19 01:37 UTC: automatic facts on the word problems, 4 models: a fact mined from the model's own check-passing programs replaces the hand-written snippet for Qwen3-32B and gpt-oss-20b (≤ 1 point), not for Qwen3-8B and Qwen3.6 (5–6 points short). Started U1-MINED (pre-registered): the headline optimization suite with a mined fact (the model's shortest feasible program for the most similar other problem type) instead of the hand-written snippet.
## 2026-10-19 02:36 UTC: automatic facts, two verdicts. (1) Within one problem family it works: on the word problems (all LP / MIP in one library) the model's own shortest check-passing program from the other benchmark matches the hand-written snippet for Qwen3-32B, Qwen3-14B-AWQ and gpt-oss-20b (≤ 1 point). (2) Across problem types it fails: on the headline optimization suite, a mined program of the most similar other problem type is 14–21 points below the hand-written fact (and below retrieval) — it transfers the other type's library and solver backend (the 8B model's knapsack programs copy bin packing's continuous LP solver). The fact must match the task's tool.
## 2026-10-19 03:36 UTC: held-out benchmark (MAMO, 863 problems, never used before): with no hand-written component gpt-oss-20b gets 78.8% (two agreeing programs with its own mined example, thinking only otherwise) vs 78.9% with the hand-written snippet, and 77.3% @ 0.6k tokens with plain fact-first vs 76.0% @ 2.7k for always thinking; 30 labelled problems pick the policy with 1.3 points of regret. All three pre-registered predictions hold for this model. Qwen3.6 added on GPU2.
## 2026-10-19 05:36 UTC: held-out MAMO, with no hand-written component: Qwen3-14B-AWQ 71.7% vs 71.4% hand-written (two agreeing programs, else think), Qwen3-8B 71.0% vs 72.0%; plain fact-first beats always-thinking at 12–13% of its tokens for both; 30 labelled problems pick the policy with ≤ 1.4 points of regret. Replication seeds started for Qwen3-14B-AWQ and gpt-oss-20b (rule: ≥ 3 seeds).
## 2026-10-19 06:36 UTC: held-out MAMO replication: for gpt-oss-20b the automatic recipe is within 1.2 points of the hand-written one on all 3 seeds (−0.1 / −0.8 / −1.2).
## 2026-10-19 07:27 UTC: writing session (user: update ppt and md files with recent progress and points): PROPOSAL / PROPOSAL_ko updated in place (proofs row in §1; automatic fact in the recipe; §4 held-out MAMO with no human + small-GPU competition math / contest geometry; §5 proofs need a specialized model, automatic facts only within a problem family; §6 models / benchmarks; §7 Lean repair row; §8 plan); new fig22_new_results.png (automatic facts on MAMO, policy from 30 labels, Lean provers); slides: Finding 6 (fact without a human), Finding 7 (proofs), policy panel on 'All together', new limits / next (15 slides); README and docs/README updated. Backups: docs/archive/PROPOSAL*_before_update_2026-10-19.md.
## 2026-10-19 07:28 UTC: related-work search (docs/notes/RELATED_WORK.md): closest to our mined facts is OptiSkill (2609.22987: a skill bank from a strong teacher's programs validated against ground-truth answers, routed by problem type) — ours is label-free, uses the same small model's own programs, and shows why type routing is needed. On MAMO our training-free recipe puts 3090-class models at the fine-tuned ORLM-8B level (Qwen3-8B 81.7 / 37.9% vs reported 82.3 / 37.4%), below trained reasoning models (STORM-Qwen3-4B 86.3 / 70.3%) and frontier agents. A same-harness ORLM-8B run is queued (download in progress; COPT works here).
## 2026-10-19 07:37 UTC: md files reorganized (writing session; user: methods explanations should come later): PROPOSAL / PROPOSAL_ko = 1 problem → 2 findings at a glance (figs 21, 22) → 3 findings 1–7 (fact, small models, two versions, think on failure, reuse, automatic fact, proofs) → 4 our method (the recipe, citing the findings) → 5 does the whole recipe pay off (U1 table, policy choice, small GPUs) → 6 published methods + related work (OptiSkill, ORLM/STORM/EVOM, Thinkless/AdaptThink added) → 7 limits → 8 setup → 9 plan; README intro the same order; fig21 legend 'blue = the better way'. Same order as the slides. Backups: docs/archive/PROPOSAL*_before_reorder_2026-10-19.md.
## 2026-10-19 07:44 UTC: proposal explained with examples (writing session; user: explain with examples and visualizations, not only results): every finding in PROPOSAL / PROPOSAL_ko now has a real example (F2 Qwen3-1.7B writes Solver.SUCCESS / solver.INFINITY; F3 Qwen3-14B hull 6 vs 0 + Find Color passing 3 examples, failing test 11; F6 Qwen3-8B MAMO easy-189: Objective().Minimize() crash → own vans-and-trucks program as the fact → solver.Minimize(...) twice, 20000, 0.6k tokens vs 5.3k thinking; F7 miniF2F mathd_numbertheory_34: Qwen3-32B cites Nat.ModEq_iff_modEq, Goedel interval_cases) and an example picture (figs/ex_finding1-7.png, exported from the slides by poc/export_slide_figs.py; replaces the CVRP table, fig14 and fig12 there); a worked 'one problem through the recipe' in §4 and how the 30-label policy choice works in §5; slides 10–11 now show these examples.
## 2026-10-19 07:50 UTC: 5-minute talk deck (writing session; user: reorganize and update the ppt for a 5-minute presentation): PROPOSAL_slides.pptx is now the talk (7 slides, about 45 s each, timing in the speaker notes): title; the problem (polygon); what we found (4 findings, each a real example + number); our method (recipe); it pays off (U1 bars + automatic fact 79% = 79% on MAMO, 24 GB GPU, 30 labels); published methods (5-row table); where it stops and next. The 15-slide deck with every finding moved to PROPOSAL_slides_full.pptx; both built by poc/make_slides.js; poc/export_slide_figs.py now reads the full deck.
## 2026-10-19 08:04 UTC: talk deck reorganized (writing session; user: findings in more detail, other things in extra pages; 5-minute talk + 5-minute Q&A): PROPOSAL_slides.pptx = title, problem, Finding 1 fact (prompt A/B + bars), Finding 2 two versions (hull 6 vs 0 + bars), Finding 3 think on a failed check (Make a triangle / Arrow + bars), Finding 4 fact without a human (MAMO example + chart), our method (recipe, 87% @ 2.5k vs 74% @ 4.1k), 'Thank you: questions?' with the takeaway and an index of 9 extra pages (pays off, all policies, small models, reuse, proofs, published methods, limits, all findings, words). Every full-deck slide is now a function in poc/make_slides.js, shared by both decks.
## 2026-10-19 08:33 UTC: method explained in more detail (writing session; user): new slide 'How the recipe runs on one problem' in both decks (Qwen3-8B, MAMO easy-189: 0 mine the fact once, 1-2 program + fact 316 tokens, 3 second version agrees +312, 4 no thinking needed (thinking alone 5.3k), 5 reuse; plus the free check for each kind of problem); talk = 9 slides + 9 extra pages (index numbers computed in poc/make_slides.js); the same check table added to PROPOSAL / PROPOSAL_ko §4.
## 2026-10-19 08:39 UTC: same-harness specialist baseline: ORLM-LLaMA-3-8B (fine-tuned) gets 69.5% on MAMO (Easy / Complex 80.5 / 35.5%, as reported) at 1.1k tokens; our training-free recipe matches it with Qwen3-8B (69.5% @ 1.0k plain fact-first; 71.0% with the agreement check) and beats it with gpt-oss-20b (78.8%, +9.3). STORM-Qwen3-4B (SFT + RL, the strongest public small specialist) queued with its official inference code on GPU0.
## 2026-10-19 08:59 UTC: method made visual (writing session; user: compact, easy, intuitive, with examples and visualization): the talk's two method slides became one, 'Our method: cheap steps first' (five steps on the real MAMO problem, each with what it produced and its tokens; bars: this problem 0.6k vs 5.3k tokens, all 624 problems 87% @ 2.5k vs 74% @ 4.1k; the free check per problem type as chips); talk = 8 slides + 9 extra pages; the full deck has it after the recipe; exported as figs/ex_method.png, which replaces the text walk-through and table in PROPOSAL / PROPOSAL_ko §4.
## 2026-10-19 10:45 UTC: held-out MAMO replication: for Qwen3-14B-AWQ the automatic recipe is within 1.6 points of the hand-written one on all 3 seeds (+0.3 / +1.6 / +0.2; gpt-oss-20b −0.1 / −0.8 / −1.2), so 'no hand-written component within a problem family' now holds on 3 seeds for two 3090-class models. Started ADAPT (pre-registered in docs/prereg/PREREG_X1.md, GPU1): the closest related method for 'when to think' is AdaptThink (RL-trained switch that skips thinking on easy problems); we run it and its base model DeepSeek-R1-Distill-Qwen-7B on MATH-500 + AIME (3 seeds, the paper's settings) and compare the trained switch with our free check on the same backbone, and the two combined. STORM's 6 h time limit removed (its code writes results only at the end; the first pass alone took ~3.5 h).
## 2026-10-19 11:20 UTC: related research and comparison expanded (writing session; user): PROPOSAL / PROPOSAL_ko §6 = 6.1 where this work sits (8 themes: closest work, what they do, what we add), 6.2 same-harness comparison (+ ORLM-8B on held-out MAMO 69.5% @ 1.1k vs Qwen3-8B with the recipe 69.5% @ 1.0k, gpt-oss-20b 78.8%), 6.3 numbers reported in papers (ORLM / STORM / OptiSkill on MAMO, Goedel-Prover-V2 84.6% card vs 76.6% ours, AlphaGeometry 25/30 and DD+AR 14 vs our 12 / 13) + what is new; slides: ORLM row on 'compared with published methods', new 'where this work sits' and 'numbers reported in papers' (full deck after the baselines; talk extra pages 15–16, index updated). Backups: docs/archive/PROPOSAL*_before_related_2026-10-19.md.
## 2026-10-19 11:47 UTC: how much would a better check buy? (exploratory, offline, word problems): little for 14B+ models. Our check for word problems (two programs run and agree, else think) lets through 12–16% of problems as agreeing-but-wrong, yet a perfect check (send exactly those to thinking) would add only +0.8 to +2.6 points for Qwen3-32B, gpt-oss-20b and Qwen3-14B-AWQ (NL4OPT + IndustryOR and MAMO, every available seed), because thinking solves only 7–16% of them; for Qwen3-8B +5.6 (thinking solves 30%). Part of the 'leak' is wrong labels: on 7 of Qwen3-32B's 41 leaked NL4OPT/IndustryOR problems (seed 1) two programs, a CP-SAT program, a text answer and thinking all give the same answer, and 3 of the 4 we read are mislabelled (nl4opt-36 gold 'No Best Solution', true 1215; nl4opt-174 gold 7500, true 5625; nl4opt-197 gold −99999). A different second view (a text answer instead of a second program) halves the leak (17% → 10% of agreeing pairs) but sends more problems to thinking: +0.4 / 0.0 points at 2.2 / 1.8× the tokens (Qwen3-32B / gpt-oss-20b, 3 seeds). Reading: for strong models the leak is mostly problems nobody here solves; the next point comes from a better solver for those, not a better check. ADAPT (GPU1) partial: R1-Distill-Qwen-7B without thinking 80.5% on MATH-500 (paper 80.6%).
## 2026-10-19 11:52 UTC: ADAPT raw check: R1-Distill-Qwen-7B's program replies without code are real, not a harness bug. Re-asked on two such MATH-500 problems, the model either answers in text with \boxed{15} and no program (prealgebra/1761) or, on a fresh sample, writes the sympy program (algebra/1098). Without thinking it ignores the 'write a program' instruction on about a third of problems (516 of 1,500 MATH-500 replies); the gate treats those as a failed check and sends them to thinking, as it would for a crashing program.
## 2026-10-19 11:58 UTC: problem framing made explicit (writing session; user: the first slide does not show what we do, what matters, what the problems are): title subtitle 'A fact, a check, or more thinking: where should the extra effort go?'; new slide 3 'What goes wrong, and what we do' in both decks (programs fail silently: Qwen3-14B hull outputs 0 instead of 6, 24–37% of wrong contest programs pass the examples; thinking is expensive: 57% @ 6.8k vs 66% @ 30k, 4.4× tokens for 9 points; why it matters; our question and plan); talk = 9 slides + 11 extra pages; PROPOSAL / PROPOSAL_ko §1 gain 'why it matters' and 'what we do'.
## 2026-10-19 12:00 UTC: slide 3 'What goes wrong, and what we do' redrawn compactly (writing session; user): two panels with a picture each (program A 6 ✓ vs program B 0 ✗ with no error, '24–37% of wrong programs pass the examples'; medium vs high effort token bars, '4.4× tokens for only 9 more points'), three 'why it matters' chips, and the question with three option pills (a missing fact / a free check / more thinking).
## 2026-10-19 12:04 UTC: slide 3 with pictures and examples instead of numbers only (writing session; user): the hull picture and a terminal showing the two real runs (task only → 6; + 8 helpers → 0, no error), the Find Color example (passes all 3 examples, fails hidden test 11), the token cost drawn as pages (medium ≈ 10 pages, 57%; high ≈ 43 pages, 66%), icon chips for why it matters, and icon pills for the three options. Icons: figs/icons/*.png from poc/make_icons.js (react-icons).
## 2026-10-19 12:37 UTC: held-out MAMO replication, Qwen3-8B (3 seeds): with no hand-written component the recipe is within −0.9 / +1.6 / +2.2 points of the hand-written one (71.0 / 72.2 / 73.1% vs 72.0 / 70.6 / 70.9%) and a third cheaper (3.1–3.2k vs 4.5–4.6k tokens), because the hand snippet still leaves the `solver.Objective().Minimize()` crash (91 crashes in seeds 2–3 vs 39 with the model's own mined program) and every crash buys a thinking run. All three 3090-class models now hold on 3 seeds. Started: Qwen3-32B-AWQ seeds 2–3 on GPU3 (pre-registered in PREREG_X7.md).
## 2026-10-19 12:38 UTC: what the problems are and how hard (writing session; user: show how LLMs solve the math problems, what the problems are, how hard vs LeetCode): slide 2 'How an LLM solves a math problem' (four ways with icons: words, program, solver library, think longer; then the polygon example); new slide 3 'The problems we study, and how hard they are' (five kinds with an example and a LeetCode tag each; histogram of the 311 contest problems by Codeforces rating over LeetCode Easy / Medium / Hard / harder zones: median 2200, 46% at 2400+, where gpt-oss-120b high solves 48%); talk = 10 slides + 11 extra pages. PROPOSAL / PROPOSAL_ko §1: a LeetCode column, the four ways, and figs/ex_problems.png. poc/export_slide_figs.py now finds slides by title.
## 2026-10-19 12:47 UTC: talk rebuilt after review (writing session; user: update the ppt; 5-minute talk + 5-minute Q&A): 8 slides, script ≈ 650 spoken words (was ≈ 1,135), no text under 14 pt (was 87 runs): 1 title; 2 'Programs help, but two things go wrong' (four ways; words vs program; silent failure; pages of thinking; the question); 3 what we solve and how hard (5 kinds with LeetCode tags); 4 Finding 1 fact vs manual; 5 Finding 2 think only when a free check fails (examples check + two-versions check); 6 method on one problem + results (87% vs 74%, 79% = 79%, 0.6k vs 5.3k); 7 what is new vs prior work + plan + takeaway; 8 questions with a 16-page index. New extra page 'Setup and fairness' (also in the full deck).
## 2026-10-19 12:49 UTC: talk slide 7 made visual (writing session; user: compact, intuitive, examples and visualization, not only results): 'What is new, and what is next' = three rows 'the usual way → ours' with icons and arrows (think on hard problems / train a switch → think only when a free check fails; manual or teacher programs checked against answers → the model's own checked program; fine-tuned specialist → no training, one 24 GB GPU, same 69.5%), a three-step timeline with icons, and the takeaway.
## 2026-10-19 12:51 UTC: exploratory, offline (writing session; user asked for other difficulty baselines; not pre-registered): on the 311 contest geometry problems (gpt-oss-120b, 3 seeds of stored medium / high runs) even an ORACLE difficulty router that knows each problem's true Codeforces rating and sends rating ≥ T to high effort is dominated by the free examples check: examples gate 65.0% @ 20.2k vs rating gate 61.4% @ 19.4k (T 2600), 63.3% @ 22.7k (T 2400), 65.3% @ 27.8k (T 1800); using the medium answer's length as the difficulty signal is worse still (62.1% @ 23.0k, 65.4% @ 33.9k). poc/analyze_difficulty_gate.py → results/difficulty_gate.log. Worth pre-registering as a proper baseline (with the brute-force cross-check arm).
## 2026-10-19 13:01 UTC: difficulty yardsticks better known than LeetCode (writing session; user): slides and PROPOSAL / PROPOSAL_ko §1 now use human contest ranks (Codeforces: median 2200 = Master, 46% at Grandmaster level 2400+; 18% of problems solved by none of 9 model settings), exams (AIME invites at least the top 2.5% of AMC 10 / 5% of AMC 12 takers), IMO-AG-30 human reference (average gold medallist 25.9 / 30, average participant 15.2; AlphaGeometry paper, checked via secondary sources), the routing greedy baseline (+47.6% vs best known) and NL4OPT (NeurIPS 2022 competition). The extra-page histogram now shows Codeforces rank bands instead of LeetCode bands.
## 2026-10-19 13:06 UTC: talk opening split for beginners (writing session; user: too much information on one slide): slide 2 'Let the computer do the math' (only the shape copies and words vs program); slide 3 'But two things go wrong' (two large panels: program A → 6 vs program B → 0 with no error; normal vs think-hard drawn as pages, 4.4× for 9 points) and the question with three options; statistics moved to the notes; talk = 9 slides + 16 extras.
## 2026-10-19 13:21 UTC: talk flow fixes after review (writing session; user: apply the slide fixes, ignore notes): order is now title → what we solve and how hard → let the computer do the math → but two things go wrong (question: a missing fact, a free check, or more thinking?) → Finding 1 → Finding 2 → method → what is new → questions. Findings 1, 2 and the method carry the matching answer badge(s) from the question slide; Finding 2 uses the same names as slide 4 (program A, task only → 6; program B, + helper code → 0); the method slide says what the automatic fact is (the model's own earlier checked program); plain labels on the problem-kinds slide ('a simple plan drives 48% farther', 'university operations-research exercises', 'AIME: top ~5% of high-school contestants'); 'the same 69.5% on MAMO'. Still 9 slides + 16 extras; the full deck is unchanged.
## 2026-10-19 13:27 UTC: talk review, second pass (writing session; user: review flow and slides for a 5-minute talk + 5-minute Q&A, change the ppt, remove the slide notes): the talk deck has no speaker notes now (the full deck keeps them). Slide 2's caption says how we score (open models on our GPUs; exact answers and tokens spent) instead of repeating the contest rank; slide 3 says what 436 is (twice the area); slide 4 has taller panels with the question and the source of each panel (Qwen3-14B; 311 contest problems, gpt-oss-120b; 1 page ≈ 700 tokens) and the question bar where the takeaway usually is; Finding 2 and the method slide show accuracy and cost the same way (number = % solved, bar = tokens per problem; before, the bar was tokens on one slide and accuracy on the next); 'Next' on slide 8 and on the extra page now follows the latest result (a perfect check adds only 1–3 points on word problems, so the next target is programs that run but model the problem wrong).
## 2026-10-19 13:36 UTC: talk review, third pass (writing session; user: keep reviewing the flow and slides, 5-minute talk + 5-minute Q&A): every choice in the question now has a visible cause on slide 4 (panel 1 'Programs fail, often silently' adds 'or it crashes on a library function that does not exist', which Finding 1 answers with the fact; the silent 6 vs 0 is what the free check catches; the 4.4× pages is the cost of thinking). The three choice pills (a missing fact, a free check, more thinking) now open the talk on the title slide and are drawn by one helper on slides 1, 4 and the answer badges. Plainer words: 'no answer key needed' (Finding 2, slide 8), 'think only if the two differ', 'same kind, new data: no new tokens', 'think on hardest-looking'; the extra page drops the 'DC' abbreviation.
## 2026-10-19 13:41 UTC: three finished runs. (1) STORM-Qwen3-4B (trained specialist, its official tool-integrated reasoning) on all of MAMO under our grader: 81.8% at 8.4k tokens per answer — above our best 3090-class recipe (gpt-oss-20b 78.8% @ 1.9k) by 3.0 points at 4.4× the tokens (prediction held). Sending only the problems where our two cheap programs disagree to STORM gives 80.4% @ 3.0k (gpt-oss-20b), below STORM alone because agreeing-but-wrong programs are kept; STORM's first sample is right on 28–49% of those leaked problems. Reading 12 of them: most are reading choices on ambiguous text ('difference cannot exceed' as |A−B|; the sign of a loss bound), over-strict models that come out infeasible (an equality where the surplus may stay), a flipped objective, units, int() truncation; one label is wrong (complex-68: brute force 175 = ours, label 158, STORM also 158) and one problem lacks its bounds. MAMO has no infeasible label, so 'infeasible' should count as a failed check: +0.1 to +1.6 points at +0.1–0.4k tokens. Pre-registered and started (GPU1): our recipe on top of STORM (its no-thinking program + agreement check, its full reasoning only on disagreement). (2) AdaptThink side baseline (competition math, out of the CG + CO scope): a trained when-to-think switch gives 91.7% @ 1.9k vs our label-free gate on the same base model 93.0% @ 3.9k; our check on its skipped answers adds +2.2 (93.9% @ 3.4k). (3) Qwen3.6 on MAMO (1 seed): automatic fact 75.0% vs hand-written 73.6%; thinking hurts it here (71% at 9× the tokens).
## 2026-10-19 13:47 UTC: expected questions and a Korean script (writing session; user: suggest expected questions and prepare the slides; main-slide script in Korean as speaker notes): the questions slide (9) is now a list of 12 expected questions, each with the extra page(s) that answer it. Five new extra pages whose titles are the questions: 'what if a wrong program passes the check?' (24–37% of wrong contest programs pass the examples; 12–16% of word problems agree-but-wrong; a perfect check would add only +0.8 to +2.6 points, +5.6 for Qwen3-8B; some labels are wrong), 'why can thinking make it worse?' (Qwen3-32B word problems 65.4 → 52.0% with thinking, invented Objective().SetMaximize; fact + thinking 72.0% @ 5.5k, fact first 72.4% @ 1.3k), 'is think-on-the-hardest a weak baseline?' (exploratory oracle Codeforces-rating router vs the free examples check, from the 12:51 entry; 74 → 87% on 624), 'why not majority voting?' (pick 1 of 3: vote 4.3% wrong vs symmetry check 0.3%; word problems vote of 3 programs 68.4% @ 1.1k, 3 thinking runs 79.4% @ 16.4k, fact first 72.4% @ 1.3k; MATH-500 vote 89.2% vs text = program 97.2%), 'is the comparison fair?' (input tokens from CRITIQUE §4 update, contamination proxy from CRITIQUE §6, p = 0.62 from §5). Extra pages reordered by question (21 in all, 30 slides). Speaker notes: a Korean script on slides 1–9 only (≈ 4 minutes, seconds per slide in brackets); the extra pages keep no notes. README updated (21 extras; the full deck has 21 slides, not 15).
## 2026-10-19 13:54 UTC: what the remaining MAMO errors are, and two fixes tested. (1) About half of each model's 'leaked' problems (two cheap programs agree on a wrong answer) are disputed labels: on 66 problems (7.6%) our five models' programs agree against the label and STORM, trained separately, agrees with them on 60; the 3 we read are wrong or ill-posed labels (easy-71: the text gives 3000, label 1340). Without those 66, STORM scores 87.7% and gpt-oss-20b's cheap program 80.1%. (2) The next class is over-strict models that come out infeasible, concentrated in two recurring problem types: TSPs where the Miller-Tucker-Zemlin order constraints include the start city (gpt-oss-20b: 0% on MAMO's 34 TSPs, 29 infeasible; Qwen3 models 49–62%) and supply redistributions written as equalities (16 problems, 0–38% for every model). (3) A generic repair turn ('infeasible, but the problem has a solution: find the over-strict constraint') rarely helps: 8–14% (gpt-oss-20b) and 24–33% (Qwen3-14B-AWQ) of infeasible programs become right, most stay infeasible with the same formulation; +0.0 to +0.7 points on MAMO and up to −1.8 on NL4OPT + IndustryOR (which has true infeasible labels). (4) Our recipe cannot sit on top of STORM: its no-thinking mode is broken (55% of programs hit 8k tokens; stopped after 93 rows). Started (pre-registered, PREREG_X7.md FORM): is a systematic formulation error missing knowledge that one fact fixes? A hand-written formulation sentence (mechanism test) vs a label-free fact: the program of the most similar other MAMO problem from all models' strict-check-passing programs.
## 2026-10-19 14:03 UTC: questions the talk slides raise, fewer extra pages, and a correction to Finding 1 (writing session; user: expected questions that the main slides make people think of, prepare the slides, remove unimportant extras)
- **Correction (Finding 1, CVRP).** The routing numbers are % of 30 instances (no doc .23, no doc + thinking .03, the TSP-only reference sheet .07, the CVRP snippet .83 / .77 / .90 on 3 seeds; FINDINGS 'CVRP results (10:25)'), not 'out of 100', and the snippet given is DOC_TASK['cvrp'] in poc/run_co.py, 11 lines of code, not 5. The 'whole manual' is the full cheat sheet, which shows TSP routing without the capacity dimension (an incomplete reference). Fixed in the talk (slide 5 and its Korean script), the full deck, figs 18 / 21 and ex_finding1, PROPOSAL.md / PROPOSAL_ko.md (Finding 1 example, §4 step 2, §6.1 and §6.2 rows) and the README comment. No number changed; only what they count and the snippet length.
- **Questions slide (9):** 16 expected questions, each tagged with the talk slide that raises it (2–8) and linked to the extra page(s). Four new pages: 'is a program always better than words?' (Qwen3-8B polygon copies 1 of 8 vs 8 of 8; Qwen3.6 MATH-500 text 98.3% vs program 86.8%; gpt-oss-20b agreeing pairs wrong: two texts 1.5%, text + program 0.3%; from PROPOSAL §1), 'what exactly is the fact?' (excerpt of the real CVRP snippet; why the sheet hurts: 10 programs call RegisterUnaryLongLivingCallback), 'can retrieval (RAG) find the fact?' (FINDINGS '14:25: RAG results', Qwen3-32B seed 1: 6 problems no doc 67 / snippet 96 / top-1 97 / top-3 93 / code-only 90; CVRP 23 / 83 / 70 / 57 / 53), 'is there always a free check?' (one check per problem kind with its measured leak).
- **Removed extra pages:** 'it pays off' (repeated slide 7), 'all findings at a glance', 'the examples check in detail' (repeated Finding 2 and the leak page), 'words we use'. The talk deck is 9 slides + 21 extra pages.
## 2026-10-19 14:15 UTC: which problem kinds each finding covers (writing session; user: the problem range of slide 2 and the findings' ranges differ; do the findings consider all problems?)
- **Answer: no.** Measured scope of each talk claim: program vs words: geometry (holds), competition math (text as good; the program as a second opinion). Fact: routing (CVRP 23 → 77–90%, Solomon ≤ 6 → 100% valid), word problems (65.4 → 72.0%, small models +44), geometry as 'only the needed tools' (92% vs 75%); not tested on contest problems; no step helps proofs. Free check + think on failure: contest (examples), geometry (two versions), word problems (MAMO, 12–22% of always-thinking's tokens), routing (inside the U1 pool); competition math mixed (MATH-500 yes, AIME costs more). Whole recipe 87% vs 74%: only the geometry suite (108) + optimization suite (100) × 3 models; word problems via the held-out MAMO test; contest only check + think. Reuse: routing / scheduling only.
- **Correction:** '624 problems' was 208 problems (108 geometry + 100 optimization) × 3 models = 624 runs (PREREG_U1 §Results). Fixed in the talk (slide 7 and its Korean script, the extra pages), the full deck, figs 19 / 21 and ex_method, PROPOSAL.md / PROPOSAL_ko.md §5 and the §6.2 row (which now also say that contest, word problems and proofs are tested separately).
- **Deck:** slide 2 marks 'Math and proofs' as an extension (dashed card); Findings 1, 2 and the method carry a 'holds on' strip with the five slide-2 icons (faded = not tested or does not hold); new extra page 'do the findings cover all five kinds?' (the matrix above) as the first expected question. 9 slides + 22 extra pages.
## 2026-10-19 14:16 UTC: talk deck renamed (writing session; user): PROPOSAL_slides.pptx → Proposal_Team5.pptx (git mv; poc/make_slides.js writes the new name; README and the poc/make_slide2_shapes.py docstring updated). The full deck keeps its name PROPOSAL_slides_full.pptx.
## 2026-10-19 14:19 UTC: correction, contest check (writing session; user: keep finding problems while reviewing the slides): the contest result 66.3% @ 24.7k (= always high effort 66.2% @ 30.1k, 18% fewer tokens) is N13b, the examples check PLUS an approximate brute-force program on small inputs (FINDINGS 2026-10-16 09:54 / 09:59); the examples alone (N8) give 65.0% @ 20.2k. Slides and text had credited the examples alone. Fixed: talk Finding 2 (Check A now shows always 66.2% · 30k, examples 65.0% · 20k, + brute-force check 66.3% · 25k) and its Korean script, the 'free check' and coverage pages, the full deck (examples-check slide, glance panel, baselines row), fig21 and ex_finding4, PROPOSAL.md / PROPOSAL_ko.md Finding 4. Every other number on talk slides 2–8 was re-checked against PROPOSAL / FINDINGS / PREREG and holds.
## 2026-10-19 14:25 UTC: speaker notes updated (writing session; user: update the slide note scripts): the Korean talk script (slides 1–9) follows the current slides (311 contest problems named on slide 4; 65% with the examples alone and 66% with the brute-force check on slide 6; 208 problems × 3 models and the held-out 79% = 79% on slide 7; ≈ 4.5 minutes, seconds per slide in brackets). Each of the 22 extra pages now has a short Korean answer in its notes ('(답변) ...'), with the numbers shown on that page.
## 2026-10-19 14:28 UTC: why these problems (writing session; user: how do geometry, contest, routing / scheduling and word problems differ, split or combine, and why did we choose them?): new extra page 'why these problems, and how do they differ?' (first expected question): exact answers graded by code, a free check for each, code agents already write; two needs: the right algorithm (geometry: textbook tasks; contest: the same kind, much harder) or the right solver call (routing / scheduling from data; word problems add text → equations); per kind: input, program, free check, typical failure, what helps most, size. Evidence for the two needs: U1 (geometry failures fixed by thinking, 36 / 37 for Qwen3-8B; fact-only fixes ≈ 1 item per model; the mechanism router chose the fact on 49 of 100 optimization items). Slide 2 caption now gives the reason; Korean script slide 2 says it (35 s). 9 slides + 23 extra pages.
## 2026-10-19 14:34 UTC: slide 2 = the four kinds the recipe covers (writing session; user: why does the slide 2 script still mention math and proofs?): the talk scripts were already in the deck's notes (commit 5142087), but slide 2 still showed and named 'Math and proofs (extension)'. Now slide 2 shows four kinds in two families (needs the right algorithm: geometry, contest problems; needs the right solver call: routing / scheduling, word problems), and its Korean script (30 s) names only these and why they were chosen. Competition math and proofs stay in the extra pages (coverage table column 'Math, proofs (extension)', the proofs page, the 'how hard' page, and the expected question 'what about competition math and proofs?'). The 'holds on' strips show the four kinds.
## 2026-10-19 14:42 UTC: talk deck without competition math and proofs, and 'hint' instead of 'fact' (writing session; user: remove math / proofs from the proposal ppt for now, not from the md files; 'fact' is not intuitive for beginners)
- Proposal_Team5.pptx only: no competition math or proofs on any page (pages 'program vs words' and 'proofs' removed; the vote, free-check, coverage, how-hard, related, reported, setup and limits pages drop their math / proof rows; their Korean answers updated). A switch WITH_MATH in poc/make_slides.js keeps them in PROPOSAL_slides_full.pptx, so the full deck and its figures still match PROPOSAL.md / PROPOSAL_ko.md, which are unchanged.
- The talk says 'a code hint' / 'hint' where the full deck and the proposal say 'fact' (one renaming pass over every text, table and chart label of the talk; Korean notes '힌트'). 9 slides + 21 extra pages.
## 2026-10-19 14:51 UTC: contest scope made explicit; team members on the title (writing session; user: why does the method not hold on contest problems, should we show it; add Sangjun Lee and Seongbin Park): contest programs are plain algorithms with no library, so the hint step has nothing to add (failures are reasoning errors, U1 mechanism 3), and each problem is new, so reuse does not apply; steps 3–4 (examples + brute-force check, think on failure) hold there (66.3% @ 24.7k vs 66.2% @ 30.1k). Talk slide 7 now shows, under each of the five steps, the slide-2 kinds that use it (hint: geometry, routing, word problems; reuse: routing only); the coverage page says why (no library to hint; each problem is new) and is linked from a new expected question 'why no hint for contest problems?'; Korean script of slide 7 says it. Title slides of both decks: 'Team 5: Sangjun Lee, Seongbin Park'.
## 2026-10-19 14:55 UTC: thank-you slide (writing session; user: compact, no content listing): talk slide 9 is now 'Thank you / Questions? / Team 5: Sangjun Lee, Seongbin Park' on the title layout; the expected questions with their extra-page numbers moved into that slide's speaker notes for the presenters.
## 2026-10-19 14:57 UTC: a checked program for a similar problem fixes the formulation errors that thinking repeats (FORM, FORM-S; PREREG_X7.md). On MAMO, errors that repeat across a problem type are knowledge, not effort: gpt-oss-20b writes all 34 travelling-salesman problems with Miller-Tucker-Zemlin constraints that include the start city (no solution); with 10k tokens of thinking the Qwen3 models write the same textbook constraints (1–18% right), and a hand-written sentence describing the correct form is misapplied (it excludes the start city on one side only) and drops Qwen3 TSP accuracy from 50–68% to 0–6%. Showing each problem the program of its most similar other MAMO problem that passed the strict check (two runs agree, solver finds a solution; no labels) fixes them: TSP 47–71%, and the whole recipe (two agreeing programs, else think) rises from 78.4–78.8 to 79.8–80.5% (gpt-oss-20b), 71.7–73.5 to 76.8–77.5% (Qwen3-14B-AWQ), 71.0–73.1 to 77.6–78.0% (Qwen3-8B) at 17–33% fewer tokens, every seed. Control: with only the model's own programs, gpt-oss-20b keeps the full gain, the Qwen3 models 22–47% (the rest comes from other models' programs). Also: STORM on NL4OPT + IndustryOR is 73.6% at 7.9k tokens — our training-free recipe matches or beats it there at a quarter to a third of the tokens. Started (pre-registered): the stream version (only earlier problems' programs) and the same library on NL4OPT + IndustryOR.
## 2026-10-19 14:58 UTC: why no hint for contest problems (writing session; user question): contest programs call no library, so the API hint has nothing to supply; failures are reasoning errors. The closest hint was measured (H4, PREREG_H4.md, 311 problems × 3 seeds): 8 related geometry helpers, Qwen3-32B no-think 12.1 → 13.7% (n.s.), gpt-oss-20b low 37.7 → 33.4% (96 lost / 56 gained, p ≈ 0.002; it reasons less and writes different wrong solutions). A per-problem algorithm hint would be part of the solution (needs a human per problem; not automatic: no problem family to mine from). The talk's coverage page now shows this measured result (✗) instead of 'not tested', and its Korean answer explains it.
## 2026-10-19 15:23 UTC: the checked-program library holds as a stream on MAMO but not on NL4OPT + IndustryOR (FORM2, 3 seeds × 3 models). Showing only earlier problems' programs keeps 60–77% of the cheap-program gain and +0.4 to +3.9 points for the whole recipe at 15–26% fewer tokens. On NL4OPT + IndustryOR, where problems rarely repeat, the library lifts the Qwen3 models' first program but the recipe loses 0.5–1.4 points (more wrong programs agree after copying a similar problem's formulation). Verdict: the library is worth it where problem types recur. Also pre-registered and started (user task, docs/prereg/PREREG_CH.md): an approach hint on the 311 contest geometry problems — human Codeforces tags (an upper bound) and the model's own low-effort plan — as a first attempt and as a cheap step before high effort, gpt-oss-120b (GPU1) and gpt-oss-20b (GPU2), seeds 1–3.
## 2026-10-19 16:39 UTC: approach hints on contest geometry, gpt-oss-20b (user task CH, 3 seeds; 120b still running). As a first attempt neither hint earns its place: human Codeforces tags +2.1 points (49.2% @ 8.2k vs medium 47.1% @ 8.7k; p = 0.09), the model's own plan −0.8. As a step before high effort both add ~3 points over N13b (55.3 / 55.0% vs 51.9%) but at slightly more tokens than the rule allows — and a control (added after seeing this, not pre-registered) shows a second plain medium attempt gives most of it (54.6%): the hint itself adds +0.7 / +0.4 (n.s.). For 20b the extra step works because its high effort is weak (37.9%, hits the 64k cap), not because of the hint. Raw rows: tags mostly shorten its reasoning (16k cap hits 28.9% → 21.8%); half the problems it gains were medium replies that ran out of tokens.
## 2026-10-19 17:46 UTC: approach hints on the 311 contest geometry problems — verdict (user task CH, PREREG_CH.md, 3 seeds × 2 models). No hint earns its place. First attempt: human Codeforces tags +1.7 (gpt-oss-120b, 58.5% @ 6.6k vs 56.8% @ 6.8k, p = 0.17) and +2.1 (gpt-oss-20b, p = 0.09) — below the +3 bar and not significant; the model's own low-effort plan HURTS 120b by 5.8 points (p < 0.001, every seed): the coder trusts the plan, reasons ~1.4k tokens less and implements wrong plans faithfully. As a step before high effort: 120b TAG 67.5% @ 25.3k (rule: ≥ 66.2% at < 24.7k or ≥ 68.3%) and PLAN 66.5% @ 26.0k fail; against a plain second medium attempt neither hint is significantly better for either model (p = 0.32–0.70). What gain there is depends on human labels (tags: net gain from named-algorithm tags, larger above rating 1800), not on the method. Judge (gpt-oss-120b low; 20 verdicts read, 18 agree, 2 borderline): tags followed 72–75% of the time, plans 75%; followed hints pass more often. N13b (examples + brute-force check, 66.3% @ 24.7k) stays the best contest policy; the proposal is unchanged.
## 2026-10-19 17:48 UTC: for the 24 GB-GPU model, retrying at medium with the free check may beat thinking harder on contest geometry (exploratory, seeds 1–3; pre-registered for fresh seeds 4–8 now, PREREG_CH.md CH-R). gpt-oss-20b's high effort is weak (37.9% @ 47.5k, it runs out of its 64k budget); up to three medium attempts, accepting the first that passes the examples and the brute-force check, reach 55.9% @ 20.7k — 4 points above the examples-plus-oracle cascade to high (51.9% @ 37.7k) at 55% of its tokens. For gpt-oss-120b high remains the better last step. Running: gpt-oss-20b medium seeds 4–8 (GPU1 + GPU2) to test this on samples it was not found on.
## 2026-10-19 18:21 UTC: slide 8 script in more detail (writing session; user): the Korean note of talk slide 8 now has a spoken core (≈ 60 s: each 'usual way → ours' row with its number, the three next steps, the takeaway) and, below it, a longer explanation for questions or spare time (Snell et al., Thinkless / AdaptThink, teacher-program banks, 74 → 87% and 4.1k → 2.5k on 208 problems × 3 models, 79% = 79% on held-out MAMO, ORLM-8B 69.5% = untrained Qwen3-8B, gpt-oss-20b 78.8%; MAMO residual errors: about half disputed labels, the rest repeated formulation mistakes). Spoken total of slides 1–9 ≈ 295 s.
## 2026-10-19 18:28 UTC: what 74% and 87% are (writing session; user question): PREREG_U1 (U1 / U1r): 108 generated geometry + 100 generated optimization problems, each solved by Qwen3-8B, Qwen3-32B-AWQ and Qwen3.6-35B-A3B (624 runs), cure seeds 1–3. 74% = DIFFICULTY (Snell-style: 3 quick samples, thinking for the items whose samples disagree most, budget matched to the mechanism router; 73.7 / 74.7 / 74.8%). 87% = FACT-FIRST-THEN-THINK with the HAND-WRITTEN fact (exact solver snippet; geometry: one-sentence algorithm hint or only the needed helpers), thinking only when the label-free check fails (87.2 / 87.5 / 86.7% @ 2.5–2.7k); found as an exploratory baseline after U1, then predicted and confirmed on seeds 2–3; with BM25-retrieved facts 84.1 / 84.3 / 83.5% @ 3.2–3.5k. The automatic (own checked program) fact was tested on word problems (MAMO), not on this suite. Talk slide 7's bar now reads 'ours, hand-written hint'; Korean notes of slides 7 and 8 say so (and 84% with a retrieved hint).
## 2026-10-19 18:31 UTC: methods next to the numbers on talk slides 7–8 (writing session; user: what are 69.5% and 79%, why only results again?): from PREREG_X7. 79% = gpt-oss-20b on the 863 held-out MAMO word problems, write the program twice with the fact and think unless both run and agree: fact mined automatically (its own shortest check-passing program from NL4OPT / IndustryOR) 78.8% vs hand-written 78.9% (3 seeds within −1.2 to −0.1), no fact 73.2%. 69.5% = ORLM-LLaMA-3-8B (fine-tuned specialist; its template and solver, greedy, our grader) 69.5% @ 1.1k on MAMO vs untrained Qwen3-8B with its own mined fact, one program, thinking only if it fails to run, 69.5% @ 1.0k (71.0% @ 3.1k with the two-version check). Slide 7 now states the 79% comparison (model, benchmark, no-fact baseline); slide 8's rows state what each number compares; the Korean scripts say how the 74 / 87% were measured (3 quick answers that disagree = 'hard-looking'; hand-written hint, check, think on failure), with optional parts marked. Spoken total ≈ 315 s at 5.2 syllables / s (≈ 280 s at a normal 5.8).
## 2026-10-19 18:36 UTC: slide 6 explains what a free check is (writing session; user: what is a free check, slide 6 is unclear): a flow at the top (the model's program → free check: run it and compare, no answer key, no thinking → pass: keep the answer / fail: think harder, tokens spent only there); each check with one pass and one fail example in plain words (Make a triangle!: example 3 4 5 → 0, the program prints 0; Arrow: corners differ from the example; two versions print the same / 6 vs 0); rows 'think if an example fails' and '… or a brute-force run'. Korean script of slide 6 defines the free check first (≈ 60 s).
## 2026-10-19 18:42 UTC: slide 6 shows how the check runs; 'Graduate NLP' removed; how the hint is obtained (writing session; user): talk slide 1 reads 'Team 5: Sangjun Lee, Seongbin Park · POSTECH CSED490E'. Slide 6: numbered run order (① the model writes a program at normal effort → ② the free check runs on the computer, no model, no answer key → ③ pass: submit / fail: think harder and write again) and each check drawn as it runs (Make a triangle!: example 3 4 5 → 0, our program prints 0 → submit; Arrow: corners differ → think again; version A prints 6, version B prints 0 → think again); Korean script ≈ 70 s. New extra page 'how do we get the exact hint?': one hint per problem type in the prompt before the task, three sources with how / result / limit (by hand: routing 23 → 77–90%, word problems 65 → 72%; BM25 search: 97% vs 96% on 6 optimization problems, 84% vs 87% on the 208 suite, near miss 83 → 57%; the model's own shortest check-passing program of the same type: MAMO 79 = 79 / 72 vs 71 / 71 vs 72; another type's program −14 to −21); only the needed calls (geometry 75% with all helpers vs 92%). 9 slides + 22 extra pages.
## 2026-10-19 18:46 UTC: talk slide 6 remade (writing session; user: review and remake slide 6): two panels instead of a strip plus two dense panels. Left 'How a free check works': one real example as a flow (the problem shows an example, sticks 3 4 5 → 0 → run our program on 3 4 5, no model needed: it prints 0 → same: submit, no extra tokens / different: think harder, write again), and below it the no-example case (version A prints 6, version B prints 0 → different → think). Right 'Result: the same accuracy, fewer tokens': contest 66.2% @ 30k always vs 66.3% @ 25k thinking only on failure (examples alone 65.0% @ 20k; a brute-force second check gives 66.3%), geometry 98% @ 5.9k vs 99% @ 4.3k. Korean script ≈ 60 s.
## 2026-10-19 18:54 UTC: talk slides 5, 7, 8 remade (writing session; user: review and remake slides 5, 7, 8; show how the hint is provided)
- Slide 5: left 'How the hint is given' (task + the hint, 11 lines of exact OR-Tools usage with two of its calls → the program runs: best route; a long reference sheet without the weight rule → the model invents RegisterUnaryLongLivingCallback → crash); right: 30 routing problems solved optimally (task only 23%, + think longer 3%, + long sheet 7%, + short hint 77–90% over 3 runs) and 'where the hint comes from, once per problem type' (by hand / found by search / the model's own checked program, no human).
- Slide 7: four steps in a row (① program + hint, ② free check, ③ pass: submit · fail: think, ④ same type again: reuse) with the kinds that use each; left one real MAMO problem (no hint → crash; its own checked program as the hint → both versions print 20000 → submit; 0.6k vs 5.3k tokens); right 208 problems × 3 models: think where answers differ 74% @ 4.1k, ours with a searched hint 84% @ 3.3k, with a hand-written hint 87% @ 2.5k; note: held-out MAMO, automatic = hand-written (79% = 79%, gpt-oss-20b).
- Slide 8: each row has a topic (when to think / what to give / what it costs) and plainer words.
- Korean scripts of slides 5 and 7 follow the new layouts.
## 2026-10-19 18:58 UTC: slide 5 shows how the hint is picked (writing session; user: describe or visualize simply how we pick the hint): the three-line list of hint sources became a four-box flow, 'How we pick the hint (once per problem type)': solve other problems of this type → keep those passing the check → pick the shortest one → = the hint, with 'no human needed; a hand-written or searched hint also works' below. Korean script of slide 5 says the same in two sentences (≈ 60 s).
## 2026-10-19 19:01 UTC: '3 runs' explained and taken off the talk slides (writing session; user: what is '3 runs', why does it keep appearing?): '3 runs' = the same experiment repeated with 3 random seeds (sampling makes each run differ); it is our replication rule since a one-seed result did not replicate (N6, 2026-10-14). On slide 5 only the short-hint arm had 3 runs (CVRP snippet .83 / .77 / .90); task only, think longer and the long sheet are single runs. Slide 5 now shows the hint bar as 83% (mean of the 3 runs) and its notes say so (presenter's note, not read aloud); slide 6 drops '3 runs'; the extra pages say 'runs' instead of 'seeds' (talk only).
## 2026-10-19 19:06 UTC: talk tightened for 5 minutes + 5 minutes of questions (writing session; user: review and reorganize for the 5 + 5 format): the slides stay as remade (flow: problems → programs → two problems and the question → Finding 1 hint → Finding 2 free check → method and overall result → what is new and next → thank you); the Korean scripts were rewritten shorter with each number and its method kept (≈ 210 s spoken at 5.2 syllables / s, ≈ 4:30–4:50 with pointing and transitions; was ≈ 360 s). Presenter notes kept: slide 5 (the 83% is the mean of 3 runs), slide 8 (longer explanation for questions), slide 9 (expected questions → extra-page numbers). 22 extra pages in the order of the talk slides that raise them.
## 2026-10-19 19:10 UTC: slide 5, fewer words on picking the hint (writing session; user: too much text): 'How we pick the hint (per problem type, no human):' its past programs → ✓ passed the check → shortest = hint (three boxes; the footnote removed).
## 2026-10-19 19:30 UTC: hint picking moved to the method slide (writing session; user: how we pick the hint belongs to our method slide; 'check' appeared before slide 6 defines it): slide 5 keeps how the hint is given and the 30-problem result, with a pointer 'How we pick the hint without a human: see our method'; slide 7's left panel now starts with '① How we pick the hint (once per type, no human): its past programs → ✓ passed the check → shortest = hint', then the one real problem (no hint → crash; with the hint both versions print 20000 → submit; 0.6k vs 5.3k tokens). Korean scripts of slides 5 and 7 moved the sentence accordingly.
## 2026-10-19 19:31 UTC: slide 1 states only the focus (writing session; user: slide 1 should simply say where we focus, not hints or checks): the talk's title slide now reads 'Focus: math with an exact answer, solved by programs an LLM writes' under the title, with the team line; the hint / check / thinking pills are gone (the full deck keeps its old subtitle through slideTitle's default). Korean script: '저희는 답을 정확히 계산해야 하는 수학 문제를 LLM이 프로그램을 짜서 푸는 경우에 집중합니다. 목표는 더 적은 토큰으로 맞는 답을 얻는 것입니다.'
## 2026-10-19 19:34 UTC: slide 6 defines the free check in one line (writing session; user): the left panel opens with 'Free check: run the program and compare with something we already know. No answer key, almost no cost.', then the example flow; Korean script adds '공짜 검사란 프로그램을 실행해서 이미 아는 것과 비교해 보는 것으로, 정답도 추가 생각도 필요 없습니다.' (≈ 40 s).
## 2026-10-19 19:36 UTC: two extra pages on getting hints effectively and cheaply (writing session; user): 'Q: how do we get a hint that works?' — what works (the exact calls the type needs: routing 23 → 83%; only what is needed: geometry 75 → 92%; short and from the same type: MAMO 79% = by hand) and what hurts (a long manual missing one rule 7%; a near-miss page 83 → 57%; another type's program −14 to −21; a bare list of names 66 → 56%), plus a decision flow (past programs of this type and a free check → the shortest that passed; titled snippet docs → search, top one only; neither → write once by hand). 'Q: what does a hint cost, and what does it save?' — input tokens per prompt (no hint 488, exact snippet 701, long sheet 901, search top 3 1,138; geometry helpers 912 vs needed 113; from CRITIQUE §4 update) against output tokens saved (word problems, Qwen3-32B: hint + always think 72.0% @ 5.5k vs hint first 72.4% @ 1.3k; 208 × 3: 74% @ 4.1k vs 87% @ 2.5k) and the one-time cost per type. Korean answers in the notes; linked from the expected question 'how do we get a hint that works, cheaply?'. 9 slides + 24 extra pages.
## 2026-10-19 19:37 UTC: slide 6, the 'examples alone' line simplified (writing session; user: what does it mean, is it necessary?): the contest result 66.3% @ 25k uses two checks (the examples and a slow brute-force version, N13b); the examples alone give 65.0% @ 20k (N8). The slide now says only 'checks used: the examples, and a slow brute-force version of the program' (so 66.3% is not credited to the examples alone); the 65.0% moved to the presenter note of slide 6 and stays on the free-check extra page.
## 2026-10-19 19:47 UTC: extra pages on checking well and cheaply; slide 8's next steps (writing session; user: extra slides on checking efficiently and effectively; the next part should be about getting hints and doing checks efficiently and effectively)
- 'Q: how do we make a check catch more?': the second view must err differently (moved / turned copies pick the right program 99.7%; two versions with and without helpers 99% vs 98% always thinking; examples + brute force 65.0 → 66.3% on contests; a text answer next to the program cuts wrong agreements 17% → 10%) vs what does not (majority vote 4.3% picked wrong; two versions that share a mistake: gpt-oss-120b contest 56.9% @ 11.8k vs 56.8% @ 7.1k); and the ceiling (24–37% of wrong contest programs pass the examples; 12–16% of word problems agree but are wrong; a perfect check adds only 1–3 points for 14B+).
- 'Q: what does a check cost, and when is it worth it?': examples, moved copies and plan rules cost 0 tokens (CPU); model-written tests +340; a second version one more program; a brute-force version +4.5k on contests; contest policies: always 66.2% @ 30k, examples only 65.0% @ 20k, + brute force 66.3% @ 25k, + a second model (Qwen3.6, N17) 65.5% @ 25k; order: zero-token checks first, a different second version only where mistakes stay silent, stop when a better check adds 1–3 points.
- Slide 8 'Next: get the hints and run the checks better and cheaper': hints picked automatically for every problem type; checks that catch more mistakes without extra tokens; test both on more models, report and code. Korean core script and the longer explanation updated. 9 slides + 26 extra pages.
## 2026-10-19 19:49 UTC: slide 8 next steps say 'automatically' (writing session; user): 'Next: get the hints and run the checks automatically, better and cheaper' — hints picked automatically for every problem type; checks chosen automatically, catching more for no extra tokens; test both on more models, report and code. Korean script and its longer explanation say the same (checks chosen per problem type; today 30 labelled problems already pick the policy, 0.6 points from the best).
## 2026-10-19 19:50 UTC: slide 8's next part = how to get hints and run checks automatically, effectively and cheaply (writing session; user): two panels under 'Next: get the hints and run the checks automatically, effectively and cheaply' (then: more models, report and code). Hints: pick per type the shortest past program that passed the check; tell a new problem's type first (another type's hint misleads); keep only the needed calls (about 200 input tokens). Checks: zero-token checks first (examples, moved copies, plan rules); add a second view that errs differently where errors stay silent; choose the policy per type from 30 labelled problems. The 'what is new' rows were tightened to make room; Korean script ≈ 55 s.
## 2026-10-19 19:51 UTC: slide 8's next part ends with math proofs, not more models (writing session; user): the header note 'then: more models, report and code' became a box 'then: extend to math proofs'; Korean script: extend the method to math proofs, where Lean already gives a perfect free check and the open problem is a hint that helps (longer note: for general models neither a similar proof nor an inequality toolkit helped; Goedel-Prover-V2-8B proves 74% of miniF2F). Slide 8 script ≈ 65 s; talk ≈ 4:15 spoken.
## 2026-10-19 19:53 UTC: slide 8 with less text, math proofs as a full card (writing session; user: too much text in the next part, the math proof part too small): the 'what is new' rows shortened (think more on hard-looking problems → only when a free check fails: 87% vs 74%; the whole manual → one short hint, picked with no human; fine-tune a specialist: 69.5% → no training, one 24 GB GPU: 69.5%); 'Next' = three equal cards (Automatic hints: picked per problem type, only the needed calls; Sharper free checks: catch more mistakes, still with no extra tokens; Math proofs: Lean checks every step, find the hints that help). Korean script ≈ 40 s; the longer explanation stays in the notes.
## 2026-10-19 19:54 UTC: slide 8 reviewed and tidied (writing session; user: review and update that slide): row 3 names the benchmark (fine-tune a specialist: 69.5% on MAMO → no training, one 24 GB GPU: the same 69.5%); the three 'Next' cards are shorter with larger icons and titles (no empty half), leaving air above the takeaway.
## 2026-10-19 19:55 UTC: slide 8 references (writing session; user: small references at the bottom): 10-pt line under the takeaway: Snell et al., ICLR 2025 (think on hard problems) · DRoC, ICLR 2025 (documentation for solver code) · Huang et al., ORLM, arXiv 2405.17743 (fine-tuned specialist) · Huang et al., Mamo benchmark, 2024 · Zheng et al., miniF2F, ICLR 2022 (Lean proofs).
## 2026-10-19 19:56 UTC: where '24 GB' comes from (writing session; user question): PREREG_SIZE addendum (2026-10-17, user clarification): the target was models that run on one RTX 3090 (24 GB); fit computed as weights + the KV cache of one 16k-token request (Qwen3-8B bf16: 16 GB + 2.4 GB ≈ 20 GB with overhead; gpt-oss-20b MXFP4 13 GB; Qwen3-14B-AWQ ≈ 10 GB; Qwen3-32B-AWQ does not fit with 16k thinking). All runs were on 96 GB RTX PRO 6000 GPUs (accuracy does not depend on memory); the 24 GB is a computed fit, not a run on a 3090. Slide 8's small footnote now says so.
## 2026-10-19 19:57 UTC: slide 8's 24 GB footnote removed (writing session; user): the reference line keeps only the references.
## 2026-10-19 19:58 UTC: slide 8's usual way referenced (writing session; user): small gray markers on 'the usual way' items pointing to a numbered reference line at the bottom: think more on hard-looking problems [1] Snell et al., ICLR 2025; the whole manual, or retrieved documentation [2] DRoC, ICLR 2025; fine-tune a specialist: 69.5% on MAMO [3] ORLM, arXiv 2405.17743, [4] Mamo benchmark; the Math proofs card [5] miniF2F, ICLR 2022.
## 2026-10-19 20:00 UTC: slide 8 row 3 compares same-size models (writing session; user: what is MAMO; if we say 24 GB, show how big the other side is): MAMO is the benchmark (863 optimization word problems), not a model. The specialist ORLM-LLaMA-3-8B is itself 8B and would fit the same 24 GB GPU, so the difference is training, not GPU size. Row 3 now reads 'fine-tune an 8B specialist (ORLM): 69.5% on MAMO [3, 4]' → 'an untrained 8B model (Qwen3-8B): the same 69.5%' (topic 'What it takes'); reference [4] says 'Mamo: 863 optimization word problems'; Korean script updated.
## 2026-10-19 20:07 UTC: the first time, with no past programs (writing session; user question): new extra page from the experiment session's FORM2 stream result (PREREG_X7, 15:23 UTC): MAMO in a random order, each problem shown only programs of earlier problems that passed the strict check (first problem: one example program from another benchmark; no answer key): FFR 78.6% @ 1.9k → 79.0% @ 1.6k (gpt-oss-20b), 72.5% @ 2.8k → 76.4% @ 2.1k (Qwen3-14B-AWQ), 72.1% @ 3.2k → 75.9% @ 2.3k (Qwen3-8B); limits: 60–77% of the full library's gain, the pool holds five models' programs, a type whose own programs are all wrong gets a wrong hint, varied problems (NL4OPT + IndustryOR) only save tokens. Korean answer in the notes; expected question 'what about the first time, with no past programs?'. 9 slides + 27 extra pages.
## 2026-10-19 20:09 UTC: the hint pool named on the method slide (writing session; user: so it requires some hint pool): yes, a pool of programs is required, but no human, no answers and no curated library: it is the model's own programs on earlier problems of the type that passed the check, and it fills up as problems arrive (stream result on extra page 25). Slide 7: '① Hint pool: its own checked programs (no human)' with 'programs on earlier problems → ✓ passed the check → shortest = hint'; Korean script says the pool is filled without answers as problems arrive.
## 2026-10-19 20:14 UTC: what a hint is and does (writing session; user: are hints part of the solution or library usage? what exactly do they do?): extra page 14 rebuilt — two kinds side by side (hand-written routing hint: library usage only, 11 lines, the same for all 30 problems; automatic word-problem hint: another problem's shortest checked program, e.g. the vans-and-trucks program with CreateSolver / IntVar / Minimize / Solve and that problem's own limits) and what it does (✓ stops invented function names: Qwen3-1.7B wrote Solver.SUCCESS and solver.INFINITY, 0.1% → 45%; ✗ does not write the equations, most errors left are wrong equations; ✗ never this problem's numbers or answer, one hint per type). Korean note adds the nuance: the most-similar program (instead of the shortest) carries a formulation pattern, which fixes repeated formulation mistakes when it is right and copies them when it is wrong (FORM, X6-VER).
## 2026-10-19 20:37 UTC: held-out test of the whole recipe on unseen OptMATH-Bench (100 harder optimization problems; PREREG_HO.md; 3 seeds × 3 models + STORM). What generalises: cheap program first, thinking only when it visibly fails — at least as accurate as always thinking at 62–90% of its tokens for every 24 GB-GPU model (gpt-oss-20b 38.3% @ 3.7k vs 32.7% @ 5.4k), within 1–2 points of the trained STORM-4B (40.3% @ 14.1k) at a quarter of its tokens, and combined with STORM as the fallback it beats STORM alone (43.3% @ 7.0k). What does not: the usage example mined from NL4OPT (no help or worse) and the two-agreeing-programs check (agreement is rare on hard problems, so it costs more than always thinking). Raw failures are mostly formulation and data (products of variables in a linear solver, large index tables, an asymmetric table read as symmetric), not API. Also fixed a sandbox bug (scipy/cvxpy imports exceeded the CPU limit; earlier runs unaffected).
## 2026-10-19 21:38 UTC: same knowledge as code vs as words (CD, PREREG_CD.md, 3 seeds × 3 models): the form is not the mechanism. API usage transfers equally in words and code (e.g. Qwen3-8B 34.3% → 51.5% / 51.7%). For formulation knowledge a partial note, in words or code, can displace the model's own working formulation: on MAMO's TSPs both notes drop the Qwen3 models from 57–59% to 0–5% (they copy the note's x[i][j] notation and lose the self-loop exclusion). A note helps only when it pins down the whole constraint the model gets wrong (redistribution: Qwen3 0–10% → 85–88% with the full constraint as code). The robust fix remains a complete checked program for a similar problem (FORM). Also: on OptMATH the program library saves 17–26% of the Qwen models' tokens but does not raise accuracy (problems recur less than in MAMO).
## 2026-10-19 23:36 UTC: MAMO replication, Qwen3-32B-AWQ (3 seeds): the automatic fact (its own mined program) beats the hand-written snippet on every seed (two-agreeing-programs pipeline 75.3–76.2% vs 70.7–71.1%; fact-first 76.7–78.3% @ 0.6k vs always thinking 63–64% @ 7.0k). The no-human claim on held-out MAMO now holds on 3 seeds for all four models.
## 2026-10-19 23:37 UTC: on the unseen benchmarks the default needs no labels: "cheap program first, think only on a visible failure" is within 1.1 points (utility) of the best policy in all 15 held-out cells (best in 9); always thinking loses up to 11 points; a 30-problem labelled pilot does no better than the default.
## 2026-10-20 00:37 UTC: second unseen benchmark, OptiBench (605 problems, 3 seeds × 3 models): the recipe holds and here the facts pay. Thinking only on a visible failure beats always thinking for gpt-oss-20b (70.7% @ 1.2k vs 68.9% @ 2.1k) and Qwen3-14B-AWQ (59.3% @ 3.4k vs 48.3% @ 6.5k), ties for Qwen3-8B (57.5% @ 4.9k vs 57.9% @ 7.7k). Unlike OptMATH, the small models' failures here are usage errors, and a fact fixes them: a hand-written usage card for the installed libraries +4 / +14 / +7 points on the first program, and the label-free library (the checked program of the most similar other problem) even more, +7 / +17 / +24. Full label-free recipe: Qwen3-14B-AWQ 63.9% @ 1.8k and Qwen3-8B 63.1% @ 2.7k vs always thinking 48.3% @ 6.5k / 57.9% @ 7.7k. The library's gain holds on dissimilar source problems too (not only near-duplicates). So: facts pay where failures are usage errors, not where they are formulation or data errors.
## 2026-10-20 00:44 UTC: slide 4's left side explained (writing session; user: the script for the left side is hard to follow): the caption under the terminal now says what A and B are ('A: the task only. B: the task + 8 helper functions it did not need (Qwen3-14B)'); the Korean script walks through it: 10 points, the rubber band has 6 corners; the same model writes a counting program twice; A (task only) prints 6, B (task + 8 unneeded helpers) prints 0 with no error, so without the answer you cannot tell B is wrong; a program can also stop on a library function that does not exist.
## 2026-10-20 00:54 UTC: STORM-4B on OptiBench: 78.7% @ 7.9k — 5.7 points above our best training-free 24 GB recipe (gpt-oss-20b with the checked-program library, 73.0% @ 1.0k), at 8 × the tokens; our cheap program with STORM only on a visible failure gets 76.3% @ 2.3k. (On OptMATH STORM's lead was 1–2 points; its training data could not be checked for overlap.)
## 2026-10-20 01:14 UTC: the automatic hint is the program text itself (writing session; user question): poc/run_nlopt.py (_verified_examples, NLOPT_EX_SHORTEST): the pool is the same model's programs without any hint on the OTHER benchmark that run and print a value; the shortest one per source benchmark is pasted into the prompt after the problem as 'A program that runs with this library (written for a different problem):' followed by the code; the model is not asked to run it and writes its own program. Slide 7's box now reads 'shortest, pasted as an example'; the Korean script says the code is attached as an example and only its function usage is reused.
## 2026-10-20 01:17 UTC: how the hint pool is checked (writing session; user question): for the shortest-program hint (MAMO 79% = 79%) a program enters the pool if it runs without error and prints a value (poc/run_nlopt.py _verified_examples: status ok and a parsed value); no answers. For the most-similar-program library (FORM) the check is stricter: two runs both succeed and agree, the answer is not 'No Best Solution', and among a problem's programs the one whose answer most other models share is preferred. A running program can still be wrong (X6-VER2: 38% of passing programs wrong with the mined example). Slide 7's box now reads '✓ runs and prints a number'; Korean script says the same.
## 2026-10-20 01:18 UTC: Korean scripts of slides 6 and 7 rewritten (writing session; user): slide 6 follows the slide (what a free check is → the example check: sticks 3 4 5 → 0 → submit or think again → no example: two versions, think if they differ → results: contest 66% at 25k instead of 30k, geometry 99% at 4.3k instead of 5.9k, no answers needed); slide 7 follows the slide (the four steps and the icons → left: how the hint is made, programs on earlier problems of the type that run and print a number, the shortest pasted as an example, no human or answers; the one real problem, crash without, 20000 with, 0.6k vs 5.3k tokens → right: 74% usual vs 84% searched hint vs 87% hand-written hint, with fewer tokens).
## 2026-10-20 01:24 UTC: audit after the user's question on wrong hint programs (writing session; user: the shortest program can be wrong, as on slide 4; I kept asking you to check such things)
- Checked offline with the labels (only for this note): the pool (runs and prints a value) holds 17–38% wrong programs for the 8B–35B models (Qwen3.6 17%, Qwen3-14B-AWQ 24%, Qwen3-32B 25%, gpt-oss-20b 26%, Qwen3-8B 38%), 55% for Qwen3-4B; the chosen shortest program per benchmark was right for all five 8B+ models (NL4OPT and IndustryOR), wrong for Qwen3-4B and Qwen3-1.7B (whose pool has 2 programs). On extra page 25 and in slide 7's presenter note.
- Found a misattribution: slides 7 and 8 credited 87% to 'think only when a free check fails', but 87% is hint + check; the check alone (no hint) gives 77% @ 4.2k (U1 'uniform'). Slide 7 now shows 74% (think where answers differ) → 77% (think when the check fails) → 84% (+ searched hint) → 87% (+ hand-written hint); slide 8: 'only when a free check fails: 77%' and 'a short hint first: 87%; one picked with no human matches it'; Korean scripts updated.
## 2026-10-20 01:29 UTC: talk scripts rewritten along the flow review, slides unchanged (writing session; user: change only the scripts): slide 2 states the stakes (agents already write such code; errors go unnoticed; thinking is costly) and asks the audience to remember the two families; slide 3 shortened with a bridge; slide 4 explains the helper functions as an agent's tool list and speaks of 'a large model' instead of model names; Finding 1 is introduced as the solver-call family's story, Finding 2 as the algorithm family's; slide 7 answers slide 4's question in order (hint → check → think) and states the principle (spend effort on what went wrong, not on how hard a problem looks); slide 8 gives the plan as three concrete next steps measured by accuracy and tokens; slide 9 repeats the principle. ≈ 4:45 at a calm pace; presenter notes kept.
## 2026-10-20 01:37 UTC: which cheap fix — a label-free census predicts when a usage fact pays (WF, PREREG_HO.md). Count how many of the first, fact-free programs crash with a usage exception (AttributeError / ModuleNotFoundError / ImportError). Over 37 (benchmark, model, fact) points, gain +13.2 where ≥ 5% crash this way vs +0.9 where < 5% (r = 0.62). Prospective test on three new models (Qwen3-32B-AWQ, Qwen3-4B, Qwen3-1.7B) × OptiBench / OptMATH: the label-free library (6 cells) and the usage card (3 OptiBench cells) paid every time (+5 to +34); the example mined from NL4OPT failed on OptMATH again (+0 to +2), so 9 of 12 calls were right. The low-census side ("don't add a fact") is being tested now with gpt-oss-120b and Qwen3.6 (GPUs 0 / 1).

## 2026-10-20 01:39 UTC: talk script versions split into two files (writing session; user: make another PPT file that reflects the review, change only the scripts): Proposal_Team5.pptx is back to the script it had before the flow review; Proposal_Team5_v2.pptx has the same slides (checked part by part) with the rewritten script. In v2, slide 7 now says that 87% uses a hand-written hint and that the hint picked with no human was shown on word problems only, and slide 8 gives the plan as three questions, each with how we try it and how we measure it (accuracy and tokens). poc/make_slides.js writes both (SCRIPTS_KO.v1 / v2). v2 ≈ 4:50 at a calm pace.
## 2026-10-20 02:45 UTC: (1) the census rule's "no fact" side fails (WF2): Qwen3.6 makes few usage crashes on OptiBench (2.3%) yet gains +9 to +10 points from the usage card or library — it hides failures behind try / except ('No Best Solution') and picks the wrong variable type; so the census says where facts pay most, not where they do not. The label-free library helped the first program in 17 of 19 model × benchmark cells (hurt only gpt-oss on OptMATH): use it by default. (2) Self-consistency baselines (offline): majority voting over cheap programs is below the recipe everywhere; majority voting over three thinking runs is the most accurate on OptiBench, and thinking-only-on-failure with that vote as the fallback matches it at 24–33% of its tokens (gpt-oss-20b 74.6% @ 1.9k vs 75.0% @ 6.3k; Qwen3-8B 66.1% @ 7.5k vs 65.6% @ 22.9k).
## 2026-10-20 04:24 UTC: held-out geometry (HO-G, four tasks never used in a recipe test, 3 seeds): fact first, think only if the free check fails — gpt-oss-20b 99.0% @ 0.8k vs always thinking 93.1% @ 1.7k; Qwen3-14B-AWQ 84.4% @ 2.9k vs 76.7% @ 8.6k; but Qwen3-8B 59.7% @ 4.6k vs 74.0% @ 9.8k, because 64 of its 216 fact programs are consistently wrong and pass the metamorphic check. The recipe generalises to held-out geometry for the stronger 24 GB models; for the weakest the check leak decides. Hourly loop stopped (user, 2026-10-20 04:2x): the project moves to a Slurm server (docs/SLURM_HANDOFF.md).
## 2026-10-21 18:40 UTC: moved to the Slurm cluster; setup and smoke test (RTX 3090). Runs go through `poc/slurm/job.sh` (docker image nlp_project:261021 = the old environment: vLLM 0.22.0, torch 2.11 cu130, the client / sandbox venv; partition RTX3090, one GPU, 4 CPUs). External data now under `$POC_DATA` (OptMATH from STORM's repo, OptiBench from ReSocratic, MAMO from CardinalOperations/MAMO); Qwen3-14B-AWQ downloaded to the shared model pool. Smoke test (`poc/slurm/smoke.sh`, the first 10 OptiBench problems, solver-choice prompt, seed 1, one 3090 each): Qwen3-8B 2/10 @ 0.41k tokens, Qwen3-14B-AWQ 5/10 @ 0.35k, gpt-oss-20b (low) 3/10 @ 0.53k (old server, 605 × 3 seeds: 27.4%, 41.7%, 58.8% @ 0.49k). Raw programs read: the failures are the old kinds (invented cvxpy names `sum_entries` / `ones`, DCP violations, `import pywraplp`, CP-SAT and pywraplp type errors, pyomo not installed); no empty replies, all finished normally; the right ones are plain pywraplp / scipy models. The setup reproduces the old harness; 10 problems are too few to compare accuracy more finely. Next: HO-G-C (PREREG_HOGC.md), a brute-force view against the check leak of Qwen3-8B on held-out geometry; raw results of the old server are being copied (needed for its analysis).
## 2026-10-22 01:58 UTC: HO-G-C (PREREG_HOGC.md): a second program by the same model does not close Qwen3-8B's check leak on held-out geometry; most leaks are edge-case bugs the given input never shows. Each fact program (stored HO-G rows) was paired with a new brute-force program by the same model (no helpers, no hint; RTX 3090, 3 seeds) or with a second fact sample; accept only if they agree on the given instance and its rigid copies, else think. Qwen3-8B: brute-force agreement 64.2% @ 6.6k, resample agreement 65.6% @ 6.5k, vs always thinking 74.0% @ 9.8k and plain FF 59.7% @ 4.6k (decision (c): the limit stays). For gpt-oss-20b and Qwen3-14B-AWQ the second program only costs (FF 99.0% @ 0.8k / 84.4% @ 2.9k stays best; strict agreement 96.2% / 77.1%), because their brute-force programs are often wrong (clip, tri) and flag correct programs. Raw: 37 of Qwen3-8B's 64 leaked programs answer the given instance correctly and fail only the degenerate copy — convex crashes when the first vertex triple is collinear, tri uses the textbook `not (has_neg and has_pos)` test that counts points on an edge as inside, and the brute force copies that snippet; the brute force does flag 19 of the 27 programs wrong on the given instance (70%). So the leak is mainly edge cases the statement names but the input does not contain; a check would have to exercise them. PROPOSAL finding 6 and §7 updated (both languages). Setup notes: the old raw results (2.0 GB) are now on the Slurm side (copied from the shared NAS through the old-server host); the census table of WF / WF2 reproduces exactly (46 points, r = 0.62).
## 2026-10-22 02:16 UTC: HO-G-E (PREREG_HOGC.md addendum): edge-case tests written by the model once per task (from the statement, 10–50 tokens per problem) do see Qwen3-8B's leaked programs (59 of 64 flagged) but are wrong on the same boundary cases, so they also flag 67% of its correct programs; the gate then escalates almost everything (72.9% @ 9.1k vs always thinking 74.0% @ 9.8k; decision (c)). For gpt-oss-20b and Qwen3-14B-AWQ they only cost (97.6% @ 1.5k / 76.7% @ 6.7k vs FF 99.0% @ 0.8k / 84.4% @ 2.9k). Raw tests: every tri test set of every model has a wrong expected count (e.g. gpt-oss-20b counts (2, 3) as inside the triangle (0,0) (5,0) (0,5) though it is on the edge x + y = 5); tests also break the stated input format (fractional coordinates, degenerate triangles). With HO-G-C: for the weakest model no self-written check (brute force, second sample, edge-case tests) rescues fact-first on held-out geometry — the checks that see edge-case bugs get the edge cases wrong themselves. PROPOSAL finding 6 sentence extended (both languages).
## 2026-10-22 03:25 UTC: WF3 (PREREG_HO.md): on two more unseen benchmarks (BWOR, 82 textbook OR problems; LogiOR, 92 logistics problems; 3 models × 3 seeds, RTX 3090) the label-free library of checked programs raises the first program in all six cells (+5.7 to +14.9 points) and the hand-written usage card in four (+7.7 to +13.0; not for Qwen3-8B: +0.0 / +0.7). The pre-registered rule (add a fact unless usage crashes < 5% and non-usage failures ≥ 25%, calls recorded before any gain was read) called "add" everywhere and was right in 10 of 12 points; its "do not add" side stays untested because every new cell had ≥ 5% usage crashes. Raw: with the card Qwen3-8B still crashes on usage (LogiOR 22 → 32%), mostly `from ortools.constraint_solver import pywraplp` — it reaches for the routing library the card does not cover and attaches pywraplp to it; the library of similar problems' working programs has no such gap. Library tally: 23 of 25 model × benchmark cells (PROPOSAL finding 6, both languages). Thinking arms for the HO2 policy comparison still running.
## 2026-10-22 05:25 UTC: HO2 (PREREG_HO.md): on two more unseen optimization benchmarks (BWOR 82, LogiOR 92; 3 models × 3 seeds, RTX 3090) "think only when the cheap program visibly fails" ties always thinking for gpt-oss-20b and Qwen3-14B-AWQ (−2.2 to +1.2 points, every 95% CI includes 0) at 53–88% of its tokens, and loses for Qwen3-8B (BWOR −8.1 [−13.4, −3.3]; LogiOR −2.9) — HO2-P1 refuted (2 of 6 cells). Cause, read from the rows: the cheap programs are right on only 7–42% of these problems and 38–75% of those that run and print a number are wrong, so the free check leaks; Qwen3-8B's thinking gains 25–28 points over its cheap program despite 19–24% of its runs stopping at the 16k cap. Requiring two cheap programs to agree recovers always-thinking's accuracy everywhere (with the library +0.8 to +8.7) but at 91–120% of its tokens. The label-free library again pays (HO2-P2 holds, 5 of 6; Qwen3-14B-AWQ on LogiOR +10.1 [+4.3, +15.9] over always thinking at 74% of its tokens). Reading: the saving of the recipe on hard unseen problems is bounded by its check's leak; the project's "check is the bottleneck" thesis, now on held-out data. Every comparison now reports a paired bootstrap CI (analyze_ho.py).
## 2026-10-22 05:35 UTC: review check — why Qwen3-14B-AWQ thinks worse than Qwen3-8B on OptiBench (48.3% vs 57.9%; the source of the recipe's largest held-out margin, +11): not a harness artifact. Its thinking programs crash on library usage in 28.3% of runs (Qwen3-8B 8.4%, gpt-oss-20b 2.6%): invented `solver.status` (157), `import pywraplp` (126), `CpSolver.Objective` (80), `solver.Response` (59); running-but-wrong shares are similar (14.5% vs 17.8%), cap hits rare (15 / 1,815). Thinking does not supply an API fact the model lacks (finding 1), so for this model the cheap program plus a fact beats thinking. Cap hits do handicap always-thinking elsewhere — Qwen3-8B stops at 16k on 12% of OptMATH and 19–24% of BWOR / LogiOR thinking runs (counted wrong) — but those are the cells where always thinking already wins or ties, so a larger budget would only widen its lead there.
## 2026-10-22 06:2x UTC: input tokens of the held-out policies (review item; poc/analyze_input_tokens.py, results/x3/input_tokens_analysis.log; prompts rebuilt exactly, counted with each model's tokenizer, chat-template tokens excluded). Prompts are 0.3–1.3k tokens; the label-free library adds 0.3–0.7k per cheap call. Fact-first-then-think vs always thinking, all 24 held-out (benchmark, model, cheap arm) cells: 28–91% of the output tokens, 37–97% of input + output tokens — the saving shrinks most for the library (OptiBench gpt-oss-20b 46% → 67%; OptMATH gpt-oss-20b 73% → 94%) but never reverses. Input tokens are cheaper and cacheable (prefill), so output stays the main axis; both are now reported. PROPOSAL §8 'Fair comparisons' updated (both languages).
## 2026-10-22 06:4x UTC: held-out geometry with intervals (cached checks, bootstrap over the 96 items): fact-first-then-think minus always thinking gpt-oss-20b +5.9 [+3.5, +8.7], Qwen3-14B-AWQ +7.6 [+4.5, +11.5], Qwen3-8B −14.2 [−19.8, −9.4], at 34–48% of its output tokens. Draft outline of the final report with the full held-out table (5 benchmarks × 3 models, CIs, output and input tokens): docs/notes/REPORT_OUTLINE.md; handoff §3 updated (steps 1–2 done, write-up open; format asked of the user).
## 2026-10-22 18:5x UTC: final-report draft written (docs/REPORT.md, English): abstract, recipe, setup, development findings, U1 result, held-out table with intervals and token shares, the check-leak analysis (HOG-C / HOG-E / HO2), the label-free library and the fact rule, same-harness baselines, where the recipe stops, limitations. Numbers taken from the logs and pre-registrations cited at its end; format and length to be fitted to the course's requirements.
## 2026-10-22 18:5x UTC: HO-G-M (PREREG_HOGC.md addendum): metamorphic relations the model writes once per task from the statement (no expected answers) target the right failures — they flag 23 of Qwen3-8B's 37 edge-case-only leaks — but are often wrong themselves (malformed transforms, wrong expectations; correct programs break gpt-oss-20b's tri relations 144 / 144), so false alarms are 54% for Qwen3-8B: 67.7% @ 7.2k vs always thinking 74.0% @ 9.8k (best of the four self-written checks; decision (c)). Perfect-check bounds (labels only for the bound): on held-out geometry a perfect check lifts Qwen3-8B only to 75.0% @ 70% of thinking's tokens (the pre-registered ≤ 60% was unreachable by any check: its fact programs are wrong too often), gpt-oss-20b 99.0% @ 49%, Qwen3-14B-AWQ 84.4% @ 38%; on BWOR / LogiOR a perfect check saves no tokens (83–103% of always thinking's) but raises accuracy above it (e.g. gpt-oss-20b BWOR 69.5% vs 59.3%). Reading — a cost model for the recipe: its token saving is capped by how often the cheap program is right; the check's leak decides how much of the accuracy it keeps. HO3's token prediction is infeasible by this bound (recorded before its results).
## 2026-10-22 19:0x UTC: HO3 (PREREG_HO.md): a solution checker written from the problem text (the cheap program prints its solution; the same model writes a program that tests every stated constraint on it and recomputes the objective; think unless it passes) on BWOR / LogiOR, 3 models × 3 seeds. It catches 66–97% of the running-but-wrong programs but also flags 18–65% of right ones (it misreads the text: inverted comparisons, invented constraints). Result: the recipe goes from a tie to a significant accuracy gain over always thinking for gpt-oss-20b (BWOR +3.7 [+0.8, +6.9], LogiOR +4.3 [+0.4, +8.3]) and Qwen3-14B-AWQ on BWOR (+3.3 [+0.4, +6.1]); Qwen3-8B from −6.9 to −2.0 (BWOR) and to a tie (LogiOR) — at 102–110% of always thinking's tokens (no check can save tokens here: the cheap programs are right too rarely; bound recorded before the results). As accurate as two agreeing programs at 5–13 points fewer tokens. Reading: on hard problems a better free check buys accuracy, not tokens.
## 2026-10-22 19:3x UTC: HO3-C (PREREG_HO.md): think only if the solution checker objects AND a second cheap program disagrees — halves the checker's false alarms on right programs (gpt-oss-20b 50 → 23, Qwen3-8B 25 → 11, Qwen3-14B-AWQ 38 → 21) while keeping 82–93% of its catches; ≥ checker-alone accuracy at fewer tokens in 4 of 6 BWOR / LogiOR cells (best: Qwen3-14B-AWQ BWOR 36.2% @ 98% of always thinking's tokens vs 30.1%). Two independent views object to different errors. HO4 (the checker on OptiBench with the library, where savings are possible) running: 9 jobs.
## 2026-10-22 19:4x UTC: HO4 (PREREG_HO.md): on OptiBench with the label-free library — where cheap programs are usually right — the solution checker does not pay: the plain recipe already beats always thinking by +5.0 / +15.0 / +7.2 points (gpt-oss-20b / Qwen3-14B-AWQ / Qwen3-8B, all CIs above 0) at 36–55% of its tokens; adding the checker changes accuracy by +0.5 / −0.9 / −1.8 at 65–86% of the tokens (its false alarms, 7–36% of right programs, and the thinking they trigger cost what its catches gain). HO4-P1 / P2 refuted. Together with HO3: a stronger check is worth it where cheap programs are usually wrong (BWOR / LogiOR) and not where they are usually right — consistent with the perfect-check cost model. Next: a label-free rule for which regime a benchmark is in.
## 2026-10-22 19:5x UTC: HO5 (PREREG_HO.md): the label-free regime rule (two cheap programs agree < 85% → add the solution checker), fixed from the BWOR / LogiOR / OptiBench cells, called "add" on OptMATH for all three models before any accuracy was read — and was wrong: the checker lowers accuracy there by 1.4–2.3 points (gpt-oss-20b 36.3% → 34.0%) at 112–114% of always thinking's tokens. Raw: OptMATH solutions carry auxiliary formulation variables (routing order, linearizations) that the checker must re-interpret, and it misjudges correct tours; checking needs the same formulation knowledge as writing. So the checker helps only where constraints are stated directly on the decision variables (textbook-style BWOR / LogiOR); low agreement is necessary, not sufficient. Default stays the plain recipe with the label-free library.
## 2026-10-22 20:1x UTC: HO6 (PREREG_HO.md): one cheap repair turn with the failure evidence (Python's error, the checker's violated constraint, or 'No Best Solution'), before thinking, on BWOR / LogiOR. For gpt-oss-20b and Qwen3-14B-AWQ it beats always thinking by +4.3 to +7.3 points at 70–90% of its tokens (BWOR gpt-oss-20b +5.7 [+1.2, +11.0] @ 82%; Qwen3-14B-AWQ +7.3 [+0.8, +13.8] @ 70%) and dominates the checker-alone policy; 40–58% of escalated programs come back running, 41–57% of those right. For Qwen3-8B it hurts (−7.3 / −5.8): its repaired programs are accepted on the free check alone and mostly wrong. Pre-registered token bound (≤ 75%) met in 1 of 4 stronger-model cells, so not adopted from this test; the repair-before-thinking step gets its own pre-registered test next.
## 2026-10-22 20:5x UTC: HO7 (PREREG_HO.md): one cheap repair turn on a visible failure (crash, no value, 'No Best Solution'), no checker, before thinking — OptiBench with the library and OptMATH, 3 models × 3 seeds. Never worse than the plain recipe and more accurate in all 6 cells (+0.7 to +4.0 points; vs always thinking: Qwen3-14B-AWQ OptMATH +8.7 [+4.3, +13.0], Qwen3-8B OptMATH +3.0 [+0.3, +6.0]) at 84–101% of the plain recipe's tokens: where a repair runs it is right more often than thinking on the same items (6 / 6), but only 10–41% of repairs run, so the token saving is small (pre-registered ≤ 75% refuted). Unlike HO6, Qwen3-8B does not get worse: repair visible failures, not running programs a checker flagged.
## 2026-10-22 21:0x UTC (exploratory, not pre-registered; offline on the HO6 rows): the HO7 policy (repair visible failures only, no checker) on BWOR / LogiOR. Stronger models gain over the plain recipe at fewer tokens (gpt-oss-20b BWOR −2.0 → −0.4, LogiOR +1.4 → +3.6; Qwen3-14B-AWQ +2.4 → +3.7, +1.1 → +4.3 points vs always thinking, at 54–72% of its tokens); Qwen3-8B loses (BWOR −6.9 → −8.9, LogiOR −3.3 → −6.9): its repaired programs run but are mostly wrong on these hard problems, while on OptiBench / OptMATH they helped it (HO7). So repair-before-thinking is a reliable gain for gpt-oss-20b and Qwen3-14B-AWQ on all four word-problem benchmarks, and for Qwen3-8B only where its repairs are usually right.
## 2026-10-22 22:0x UTC: HO-G-R (PREREG_HOGC.md addendum): one cheap repair on a visible failure before thinking, on held-out geometry — only 13–20% of the Qwen repairs pass the free check (evidence "these copies disagree" is less actionable than a Python error or a named violated constraint); Qwen3-14B-AWQ gains +1.7 (84.4 → 86.1%, +9.4 [+5.6, +13.9] over always thinking at 90% of FF's tokens), gpt-oss-20b +0.7, Qwen3-8B −1.0 (its passing repairs are mostly wrong). P1 / P2 refuted: repair stays a word-problem step; Qwen3-8B's geometry limit stands.
## 2026-10-22 23:0x UTC: HO-X (PREREG_HOGC.md addendum; offline on stored rows): a check from a different model — accept Qwen's fact program only if gpt-oss-20b's program agrees. On held-out geometry it catches 26 of Qwen3-8B's 64 leaks: all but one of those wrong on the given input, none of the 37 wrong only on edge cases (63.2% vs THINK 74.0%; P1 / P2 refuted). On BWOR / LogiOR it beats each Qwen model's own solution checker by +1.4 to +3.3 points with half the false alarms (P3 holds). But simply using gpt-oss-20b beats every such policy by 16–36 points at a fraction of the tokens. So Qwen3-8B's geometry limit is mostly edge-case errors that no check on the given input can see, and a stronger second model is a reason to switch models, not a check.
## 2026-10-22 23:0x UTC: HO-D gate (PREREG_HOGC.md; offline): best case of a differential test on edge inputs for Qwen3-8B's geometry leak, using the benchmark's own edge inputs as a stand-in for a perfect generator (inputs only, no labels). Agreement with a second sample of its own on those inputs catches 32 of the 37 edge-case-only leaks — the first check that sees them — but reaches only 71.9% at 78% of always thinking's tokens (both second programs: 73.3% at 94%; THINK 74.0%). The pre-registered gate fails, so no generator run: even perfect edge inputs cannot make the recipe pay for Qwen3-8B here. Its geometry limit is final and reported as 27 on-input leaks (removable by a different model's program) + 37 edge-only leaks (visible only to edge inputs, and too costly to remove).
## 2026-10-22 23:1x UTC: HO-B (PREREG_HO.md addendum; offline): is always thinking handicapped by its 16k-token budget? 0.3–7.6% of the stronger models' thinking rows hit it. Worst case — every capped wrong row counted as right, in always thinking and wherever the recipe escalates to it: no tie or win of gpt-oss-20b or Qwen3-14B-AWQ becomes a significant loss (closest: gpt-oss-20b LogiOR −4.3 [−10.1, +0.7]); gpt-oss-20b's OptMATH win (+5.7) becomes a tie (+2.7 [−3.0, +8.7]); Qwen3-8B's losses deepen. P1 holds, so no longer-budget run; the bound goes into the report's limitations.
## 2026-10-22 23:1x UTC: HO-P (PREREG_MODEL.md addendum; offline): the 30-label pilot on the 45 held-out cells (3 models × 3 seeds × OptMATH, OptiBench, BWOR, LogiOR, geometry, each with the recipe's fact). Labelling 30 random problems of a cell and running the four policies on them (cheap program only, fact first, fact first with two agreeing programs, always think) picks a policy within 0.87 points of the cell's best (accuracy − 0.5 × ktokens; k = 10: 2.81); in Qwen3-8B's losing cells (geometry, BWOR) it picks thinking and loses 0.74 points where always using the recipe loses 7.83. Fact-first stays the best single default (regret 1.80). All three predictions hold: the recipe's held-out losses are detectable with 30 labels.
## 2026-10-23 00:1x UTC: HO-L (PREREG_MODEL.md addendum; offline): can the 30-label pilot work without labels? Estimating the cheap program's and thinking's accuracy from how often three runs agree (cheap program, a second cheap sample, thinking; triplet method) and choosing fact-first vs always-thinking from that: mean regret 1.71 over the 45 held-out cells, against 0.57 for the labelled pilot and 1.41 for always fact-first (P1 refuted). It keeps fact-first in Qwen3-8B's losing cells (geometry 97% of pilots, BWOR 93%), because the cheap program and its resample share their errors and so vouch for each other — the self-correlation that makes the check leak also blinds an agreement-based pilot. Labels stay: 30 per new cell.
## 2026-10-23 02:5x UTC: HO-N P3 (PREREG_HON.md): on a model the project never used (Qwen3.5-9B), the label-free census of its first programs says "add a fact" on all four held-out word-problem benchmarks (19–32% of programs crash on library usage: gurobipy imports, invented solver attributes), recorded before any gain was read; the usage card and the label-free library each raise the first program by +3.7 to +19.7 points (OptiBench +19.1 / +19.7, OptMATH +8.3 / +13.0). 8 / 8 calls right; with WF3 18 / 20 prospective calls right, all on the "add" side. Thinking arms still running.
## 2026-10-23 07:3x UTC: HO-N (PREREG_HON.md): the recipe on a model it was never developed with — Qwen3.5-9B (bf16, one RTX 3090; thinking with the model card's sampling and a 32k budget). Fact first, think on a visible failure beats always thinking on all five held-out benchmarks: OptiBench 68.3% vs 44.7% (+23.5 [+20.8, +26.3]) at 30% of its tokens, BWOR +11.0, LogiOR +11.6, OptMATH +14.3, geometry +3.8 [+0.3, +6.9] at 28%; even counting every budget-capped wrong thinking run as right it ties or beats everywhere. The 30-label pilot keeps regret at 0.81 (P2 holds), the census's "add" calls were right 8 / 8 (P3, "add" side only). Thinking fails this model by library misuse (14–25% of its programs) and long unfinished reasoning (6–32% at 32k): the missing fact, not effort, is the bottleneck. All three predictions hold.
## 2026-10-23 08:1x UTC: HO-N3 (PREREG_HON.md): one cheap repair turn on a visible failure before thinking, on the unseen Qwen3.5-9B — more accurate than the plain recipe in 4 / 4 word benchmarks (OptiBench +2.2 [+1.4, +3.0], BWOR +2.0, LogiOR +6.2 [+2.2, +9.8], OptMATH +6.0 [+3.0, +9.3]) at 73–88% of its tokens (P1 holds; P2's ≤ 85% met in 2 / 4). Where a repair runs it is right in 182 of 277 cases, thinking on the same problems in 102. With HO7 (6 / 6 cells on the development models) the repair step becomes the recipe's first escalation on word problems; geometry keeps thinking directly (HO-G-R).
## 2026-10-23 08:5x UTC: HO-R (PREREG_HON.md): repair-first on every held-out word cell (1,284 new repairs for the three development models on BWOR / LogiOR / OptMATH) and as a fifth pilot policy over all 60 held-out cells. Always repairing first loses 1.22 utility points to each cell's best policy, against 2.85 for the plain recipe (development models alone 1.62 vs 2.10), so it becomes the default on word problems; but it costs accuracy on BWOR for all three development models (−0.8 to −3.6) and on LogiOR for Qwen3-8B (R-P1 refuted, 5 / 9 cells). The 30-label pilot over five policies keeps regret at 0.94 (≤ 1.0).
## 2026-10-23 13:5x UTC: HO-TF (PREREG_HO.md addendum): the fair baseline — always thinking *with the same library fact* — changes the held-out claim. The library raises thinking too (+8.5 to +22.6 points for the Qwen models: Qwen3-14B-AWQ OptiBench 44.1% → 66.7%), so against it fact-first-then-think ties or wins only for gpt-oss-20b (OptiBench +2.5 [+0.5, +4.8], BWOR / LogiOR ties at 46–63% of the tokens) and loses for the Qwen models on OptiBench (−4.3, −4.5) and BWOR (−12.2, −11.0) and for Qwen3-8B on LogiOR (−7.6), at 33–82% of the tokens. TF-P2 refuted (2 / 6). On held-out geometry (fact = the hint) it still wins or ties for gpt-oss-20b (+3.1) and Qwen3-14B-AWQ (+2.4). The earlier library rows compared the recipe with the fact against thinking without it; they are restated: the fact is the main lever, and thinking only on failure is a saving for gpt-oss-20b and on geometry, a token-for-accuracy trade for the Qwen models on word problems.
## 2026-10-23 19:0x UTC: HO-TF2 + HO-P2 (PREREG_HO.md, PREREG_MODEL.md): the held-out claim rebuilt against thinking given the same fact. Fact-first-then-think ties or wins on all five benchmarks for gpt-oss-20b and the unseen Qwen3.5-9B (e.g. Qwen3.5-9B OptiBench +4.0 [+1.0, +6.9] at 30% of the tokens, LogiOR +7.6; geometry ties / wins at 30–59%), and for Qwen3-14B-AWQ on geometry, LogiOR and OptMATH; it loses for Qwen3-14B-AWQ on OptiBench (−4.3) / BWOR (−12.2) and for Qwen3-8B on four of five. The fact helps thinking too (+3.5 to +22.6). No fixed policy is good everywhere any more (best fixed regret 3.32), but the 30-label pilot over five policies keeps it at 0.85 and picks thinking-with-the-fact in the 17 cells where it is best. All TF2 and P2 predictions hold.
## 2026-10-23 20:1x UTC (offline, analyze_hotf.py decomposition): why fact-first loses where it does, against the fact-matched thinking arm. FF − THINK+F = P(pass) × [P(cheap right | pass) − P(THINK+F right | pass)], and the bracket decides every cell: wins / ties where the passing cheap programs are about as often right as thinking with the fact would be on them (gpt-oss-20b OptiBench 80% vs 77%, Qwen3.5-9B LogiOR 74% vs 52%, geometry 95–100% vs 94–96% for the three stronger models); losses where thinking with the fact solves far more of them (Qwen3-14B-AWQ BWOR 42% vs 64%, Qwen3-8B BWOR 31% vs 55%, Qwen3-8B geometry 67% vs 92%). The leak alone does not decide: 62% of Qwen3.5-9B's passing OptMATH programs are wrong, yet thinking with the fact is no better on them (34%). Report §5.2 opens with this.
## 2026-10-23 21:1x UTC: PF (PREREG_PROOF.md addendum; offline on the stored miniF2F attempts) — the recipe where the check is perfect (Lean compiles ⇒ right). Up to 16k tokens per statement the best policy is always more cheap (non-thinking) attempts; thinking adds statements only after 8 cheap attempts (gpt-oss-20b 66 → 77 of 244, Qwen3.6 133 → 140) and then beats always thinking at its own budget by +4 / +10 statements. One cheap try before thinking saves nothing (97–101% of always thinking's tokens). With a sound check the escalation rule is "sample cheaply until it stops paying, then think" — first result of the proof direction.
## 2026-10-23 21:3x UTC: WF4 (PREREG_HO.md): gpt-oss-120b on 4 × RTX 3090 (tensor parallel) — the first new cells with < 5% usage crashes (BWOR 2.0%, LogiOR 1.1%); the census rule said "add" (few failures of any kind). The usage card helps on BWOR (+6.5 [+0.8, +12.6]) and LogiOR (+2.5, n.s.), the label-free library +3.3 (n.s.) and −3.3 (n.s.): 3 / 4 calls right (21 / 24 overall). For a model that rarely misuses the libraries a fact is a small, uncertain gain; the census predicts big gains (usage crashes ≥ 5%) but not small ones.
## 2026-10-23 22:5x UTC: HO-VF + HO-LG (PREREG_HO.md). (1) Where fact-first loses for the Qwen3 models, the solution checker written from the text (accept the library program only if its printed solution passes) closes the gap to thinking with the fact in all 5 cells (−4 to −12 → −1.6 to +1.0), but saves tokens only on OptiBench (71–79%; on BWOR / LogiOR it escalates almost everything, 101–111%). (2) gpt-oss-120b on 4 × RTX 3090: fact-first ties thinking with the fact on OptiBench, BWOR, LogiOR at 50–63% of its tokens. The rebuilt claim now covers 8B to 120B: a pure saving where the cheap program with the fact is about as good as thinking with it (gpt-oss-20b / -120b, Qwen3.5-9B; the Qwen3 models on OptiBench with the checker), thinking with the fact where it is not (the Qwen3 models on BWOR / LogiOR).
## 2026-10-24 01:3x UTC: DT (PREREG_DT.md, direction 2): label-free fine-tuning. Qwen3-8B LoRA-tuned for 36 minutes on 2 × RTX 3090 on 1,127 programs from the development sets that pass the strict check (no label anywhere) writes, with no fact in the prompt, programs as good as the base model given the label-free library: OptiBench 54.2% vs 51.6% (base without a fact 27.4%), BWOR 18.3 vs 15.4, LogiOR 16.7 vs 15.6 — ties within their intervals — but not on OptMATH (8.3 vs 14.3), whose problem types the development data lacks. Usage crashes drop to 0.7–4.1% on OptiBench / BWOR (not LogiOR / OptMATH), and the leak does not rise (it falls on OptiBench 39 → 30%). The fact can be moved into the weights with the recipe's own checked programs.
## 2026-10-24 02:0x UTC: HO-TB (PREREG_HO.md): thinking with the fact under a budget (Qwen3 budget forcing). At 2k tokens it keeps all but 2–4 points on OptiBench at 36–41% of the tokens but loses 11–17 on BWOR / LogiOR; at 6k Qwen3-14B-AWQ keeps all but 2–2.5 points at 68% of the tokens on BWOR / LogiOR, Qwen3-8B still loses 6–10. Fact-first escalating to a budgeted think stays 4–15 points below full thinking with the fact. TB-P1 / P3 refuted, P2 holds: budget is a trade, and the Qwen3 models' fact-first loss is the leaky check, not the escalation's cost.
## 2026-10-24 03:4x UTC: DT-14 + DT2-P1 (PREREG_DT.md). Label-free fine-tuning on Qwen3-14B (4 × RTX 3090, 53 min): with no fact it reaches the base model *with* the library on all of OptiBench (58.0% vs 58.1%; base without a fact 36.3%) and beats it on BWOR (+3.3, n.s.), but not on LogiOR (−5.4) / OptMATH (−4.7); usage crashes fall from 16–28% to 2–7%. For the fine-tuned Qwen3-8B the library no longer adds much (OptiBench +3.8, BWOR −1.2, LogiOR −5.8). Fine-tuning on the recipe's own checked programs internalizes the usage fact; similar-problem programs still help where the training data has no such problems.
## 2026-10-24 04:0x UTC: PL1 (PREREG_PROOF.md, proof direction): with the Lean compiler as a perfect check, 32 cheap attempts per miniF2F statement solve 74 (gpt-oss-20b) and 83 (gpt-oss-120b on 4 × RTX 3090) of 244 — more than 8 thinking attempts (72, 81) — and thinking after them adds statements cheap sampling never reaches (80, 91). Up to the budget of always thinking, the best policy is mostly cheap attempts (gpt-oss-20b: cheap-only up to 32k tokens per statement; gpt-oss-120b, whose thinking is cheaper, with 1–2 thinking attempts). For proofs the recipe becomes "sample cheaply until it stops paying, then think".
## 2026-10-24 04:1x UTC: PL2 (PREREG_PROOF.md): on miniF2F, 30 labelled statements pick the budget split (cheap attempts, then thinking attempts) within 0.55 / 0.90 utility points of the best fixed split for gpt-oss-20b / -120b (λ = 0.5); the best splits are short (6 cheap; 4 cheap + 1 thinking), so with tokens priced the token penalty decides how far to sample. The 30-label pilot transfers from word problems to proofs.
## 2026-10-24 06:1x UTC: DT2 (PREREG_DT.md): the fine-tuned Qwen3-8B inside the recipe. The library no longer adds on top of fine-tuning (+3.8 / −1.2 / −5.8), the fine-tuned model's thinking with the fact is within its intervals of the base's (−3.3 / +3.7 / −4.0), and fact-first with it still loses to base thinking with the fact on OptiBench / BWOR / LogiOR (−5.1 / −10.2 / −14.5): all three predictions refuted. Fine-tuning fixes the fact, not the check.
## 2026-10-24 09:0x UTC: DT3 (PREREG_DT.md): a label-free self-training round on 3,996 unlabeled OR problems (OptMATH-Train, OR-Instruct; decontaminated) does not help: the round-1 fine-tuned Qwen3-8B solved 1,957 twice in agreement, retraining on them plus the development data leaves OptiBench unchanged (54.2%) and lowers BWOR / LogiOR / OptMATH by 2–3 points, with the leak rising from 69 → 76% (BWOR) and 72 → 82% (OptMATH). All three predictions refuted; the risk DT-P3 named appeared in round 2: agreement of one model's own runs on unfamiliar hard problems passes consistent wrong formulations. The check's leak bounds self-training as it bounds the recipe.
## 2026-10-24 12:1x UTC: DT4 (PREREG_DT.md): filtering the self-training data by agreement with a different model (gpt-oss-20b; 1,348 of 3,996 problems pass) removes the harm DT3 showed (BWOR 15.0 → 20.7%, +5.7 [+2.8, +8.9]; leaks back to round-1 levels) but gains nothing over round 1 (OptiBench −0.4, BWOR +2.4, LogiOR 0.0, OptMATH −0.7). With a label-free check, self-training on unfamiliar problem types either learns the check's mistakes (same-model filter) or only what the model already knew (cross-model filter): direction 2 ends at the first round's internalized usage fact.
## 2026-10-24 12:3x UTC: PL3 (PREREG_PROOF.md): Qwen3-8B on miniF2F — 32 cheap attempts 23.0 statements, 8 thinking attempts 20.0, both 29.0; cheap-only is the best policy up to 16k tokens per statement. All three predictions hold; the "sample cheaply, then think" frontier holds for gpt-oss-20b, gpt-oss-120b and Qwen3-8B.
## 2026-10-24 14:0x UTC: HO-VR (PREREG_HO.md): a 2k-token thinking-mode self-review of the cheap program as the escalation gate. For Qwen3-14B-AWQ and Qwen3-8B, where fact-first lost 4–12 points to thinking with the fact, accepting the program only when the review says CORRECT ties or beats thinking with the fact in all 6 cells (−1.1 to +2.9), at 70–73% of its tokens on OptiBench and ~100% on BWOR / LogiOR — where even a perfect check saves at most 12% (the cheap program is right too rarely). The review flags 65% of wrong passing programs with 13% false alarms (the solution checker: 18–65%). P1's ≤ 75% token target refuted on the hard benchmarks, but it was unreachable there; P2 holds. The recipe's Qwen3 trade becomes a saving where saving is possible and a tie elsewhere.
## 2026-10-24 14:3x UTC: HO-VR2 (PREREG_HO.md): the 2k-token self-review gate on OptMATH and held-out geometry. It ties or beats thinking with the fact for Qwen3-14B-AWQ (OptMATH +1.0, geometry +3.5 [+1.0, +6.2]) and Qwen3-8B on OptMATH (+2.7 [+0.3, +5.3]); on Qwen3-8B geometry — the cell every earlier check failed — it cuts the loss from −16.7 to −6.6 by catching 20 of the 37 edge-case-only leaks from the statement (and 24 / 27 on-input ones), at 31% false alarms. With HO-VR: the gate makes fact-first tie or beat thinking with the fact in 7 of 8 Qwen3 cells.
## 2026-10-24 18:0x UTC: HO-VR3 (PREREG_HO.md): the self-review gate on Qwen3.5-9B, where fact-first already wins. It keeps or slightly changes accuracy (+1.1, +3.2, −3.3 vs fact-first) but adds 18–37% of always-thinking's tokens, because false alarms and reviews that end without a verdict (10–33%, even with a 2k answer cap) send problems to its 32k-token think. Both predictions refuted: the gate is a pilot option for models whose free check leaks (Qwen3: it removes the loss), not a default step. An earlier run with a 512-token answer cap was discarded as a harness error (70% no verdict).

## 2026-10-24 21:05 UTC: DT5 (PREREG_DT.md): a better label-free filter does not make self-training learn
Qwen3-8B round 1 (fine-tuned on 1,127 checked development programs) wrote programs for 3,996 unlabeled OR problems; base Qwen3-8B, in
thinking mode cut at 2,000 tokens, reviewed every runnable one (3,106; accept 1,935). Problems where round 1's two runs agree and the
review says CORRECT (1,452) were added to the development data and Qwen3-8B was retrained from base (2,579 examples, 324 steps, 2 h on
RTX 3090). Held-out, no fact, 3 seeds, vs round 1: OptiBench 53.6% (−0.7 [−2.1, +0.7]), BWOR 20.7% (+2.4 [−0.8, +6.1]), LogiOR 14.9%
(−1.8 [−5.8, +2.2]; leak 61 → 67%), OptMATH 8.7% (+0.3 [−3.0, +3.7]); output tokens +0–33%. DT5-P2 (≥ +3 on OptMATH or LogiOR) refuted;
P1 half (fewer kept, but the LogiOR leak rises 6 points). With self-consistency (DT3), cross-model agreement (DT4) and agreement plus
review (DT5), label-free self-training goes from harmful to neutral, never useful: it stays bounded by what the model already solves.
Raw LogiOR losses are ordinary formulation slips (undefined data table, a capacity used only as a variable bound).

## 2026-10-24 21:10 UTC: HO-P3 (PREREG_MODEL.md): the self-review gate is the best fixed policy for leaky models, not a pilot addition
Offline, on the 39 held-out cells with review rows (Qwen3-14B-AWQ and Qwen3-8B on five benchmarks, Qwen3.5-9B on three; 3 seeds), the
self-review gate (a passing program is the answer only if a 2k-token thinking-mode review says CORRECT, else thinking with the fact) was
added to HO-P2's 30-label pilot as a sixth policy (λ = 0.5 utility = accuracy − 0.5 × k-tokens). Always using the gate loses 2.52 points
to the best policy per cell, against 3.99 for always thinking with the fact and 5.17 for repair-first: with no labels it is the best
fixed policy there. The six-policy pilot keeps regret at 0.96 (P3-1 holds) but beats the five-policy pilot by only +0.28 (pre-registered
bar +0.5: P3-2 refuted; gate best in 9 of 39 cells), because the five-policy pilot already found a near-equal policy in the gate's cells
and a sixth option adds pick noise. Decision as registered: the gate is the no-label default for a leaky model, outside the pilot.

## 2026-10-24 23:25 UTC: HO-N4 cheap arms (PREREG_HON.md): on a new model family the fact pays on OptiBench only
NVIDIA-Nemotron-3-Nano-30B-A3B (hybrid Mamba-Transformer mixture of experts, never used before; 4 × RTX 3090, tensor parallel), cheap
non-thinking programs, 3 seeds. The label-free library raises the first program by +16.3 [+13.1, +19.3] on OptiBench (36.2 → 52.5%) and
+3.7 [−1.3, +8.7] on OptMATH, but not on BWOR (−1.6) or LogiOR (−2.2); the usage card adds +6.1 on OptiBench and hurts LogiOR (−6.9
[−13.0, −0.7]). N4-P1 (library ≥ +2 on 3 of 4) and N4-P2 (census calls, all "add", right on ≥ 6 of 8: 3 / 8) refuted. Raw: with the card
the model writes `pywraplp` in 97–99% of programs and mixes CP-SAT idioms into it (AttributeErrors 18 → 40 on BWOR); the failures that
decide BWOR / LogiOR are formulations, which neither fact fixes. Thinking with the library, the gate and the pilot (N4-P3–P5) are running.

## 2026-10-25 00:03 UTC: WF5 (PREREG_HO.md): the census rule is not two-sided; after fine-tuning the card stops paying, the library does not
On the label-free fine-tuned models (Qwen3-14B and Qwen3-8B, DT / DT-14 / DT3) — the first models whose usage crashes fall below 5%, the
rule's "do not add" region — the prospective calls were right on 2 / 5 "do not add" and 3 / 6 "add" points (both predictions refuted).
The split is by kind of fact: the usage card adds nothing on any fine-tuned cell (−6.9 to +2.8; −6.9 [−12.6, −2.4] on Qwen3-8B BWOR),
while the library of similar problems' programs adds +4 to +7 on 5 of 6 points (Qwen3-14B OptiBench +5.1 [+2.6, +8.0], OptMATH +6.7
[+2.0, +12.3]) for 331–858 extra input tokens. Fine-tuning internalizes the usage fact, not the formulations of other problem types; the
census counts usage crashes, so it predicts the first and misses the second. With Nemotron-3-Nano (3 / 8) the prospective tally beyond
the development base models is 8 / 19: the rule is reported as descriptive only, and the fact choice goes to the pilot.

## 2026-10-25 01:13 UTC: HO-N4 complete (PREREG_HON.md): Nemotron-3-Nano is a leaky model; the gate transfers, the savings do not
Thinking with the library (32k, model-card sampling), the 2k-token self-review gate, one cheap repair and held-out geometry on
NVIDIA-Nemotron-3-Nano-30B-A3B (4 × RTX 3090), 3 seeds. Fact-first loses to thinking with the same fact on OptiBench (−5.9 [−9.4, −2.5]),
BWOR (−11.8) and LogiOR (−9.8) and ties on OptMATH (−3.0, 72% of the tokens) and geometry (0.0, 66%): 33–79% of its passing word-problem
programs are wrong (5% on geometry). The review gate ties or beats thinking with the fact in all 5 cells (LogiOR +2.2 [+0.7, +4.0],
geometry +1.7 [+0.3, +3.8]) but at 94–109% of its tokens (221% on geometry, where it raises false alarms on 64% of right programs).
The 30-label pilot loses 1.05 points (pre-registered ≤ 1.0: refuted narrowly); the best fixed policy here is two agreeing cheap programs
(0.80). Pre-registered: P3 (gate) held; P1 (library), P2 (census), P4 (pure saving), P5 (pilot) refuted. The family-independent part of
the claim is the decomposition and the gate's accuracy; the token saving belongs to models whose free check does not leak.

## 2026-10-25 02:20 UTC: HO-SB on Nemotron-3-Nano (PREREG_HO.md): short thinking first is cheaper and more accurate than the review gate
For the leaky Nemotron-3-Nano, thinking with the library cut at 2,000 tokens first (budget forcing) and full thinking only when that
program visibly fails ties or beats always thinking with the fact in all 4 word-problem cells (OptiBench +3.8 [+1.8, +5.9] at 72% of the
tokens, BWOR +5.3 at 79%, LogiOR +3.3 at 92%, OptMATH +6.3 [+1.0, +12.0] at 73%) and is at least as accurate as the self-review gate at
fewer tokens in all 4 (OptMATH +5.7 [+0.7, +11.0]). Raw: the extra accuracy comes from problems where full thinking's program crashes,
prints nothing or runs out at 32k while the forced-short program works. Pre-registered SB-P1 and P2 hold (idea chosen post hoc on the
6 Qwen3 cells of HO-TB; these 4 cells were not used). Putting the non-thinking program first brings the leak back (exploratory, −5 to −8).

## 2026-10-25 02:53 UTC: HO-SB complete (PREREG_HO.md): short thinking first fixes leaky models; on Qwen3.5 the plain recipe stays cheaper
On Qwen3.5-9B, where fact-first already ties or wins, short thinking with the fact first (2k-token budget forcing, full thinking on a
visible failure) beats always thinking with the fact on all four word benchmarks (+5.0 to +10.1 at 49–85% of its tokens: full thinking
runs out at 32k on 9–33% of problems) but costs more than the plain recipe (4–66% more tokens for +2 to +8 points): SB-P3 refuted, as
registered the policy is for leaky models (Nemotron: SB-P1 / P2 held). Exploratory: on Qwen3.5 a three-step cascade (non-thinking program,
then short thinking, then full thinking) is at least as accurate as the plain recipe at no more tokens on all four. HO-SB2 (Qwen3 OptMATH
and geometry, including Qwen3-8B geometry, the claim's worst cell) is running.

## 2026-10-25 05:49 UTC: HO-SB3 (PREREG_HO.md): the three-step cascade is not a free default on low-leak cells
On held-out geometry, where the free check rarely passes wrong programs, the cascade non-thinking program → 2k-token thinking → full
thinking (all with the fact) matched the plain recipe at 75% of its tokens for Qwen3.5-9B (+1.0) but cost 19% more for Nemotron-3-Nano
(+1.0), whose full thinking there is already only 1.7k tokens: SB3-P1 refuted (1 / 2). Short thinking first beat always thinking with the
fact in all three geometry cells (+2.8 to +4.2). A fixed 2k budget pays where full thinking is long and costs where it is short; the
choice per cell goes to the pilot (HO-P4, run when HO-SB2's OptMATH thinking reruns finish).

## 2026-10-25 07:49 UTC: HO-SB2 and HO-P4: short thinking first closes the last losing Qwen3 cell and is the best no-label default
HO-SB2 (PREREG_HO.md): on the Qwen3 cells the idea was not chosen on, short thinking with the fact first (2k-token budget, full
thinking on a visible failure) ties or beats always thinking with the fact in 4 / 4 — OptMATH +2.3 / +3.3 at 85–90% of the tokens,
geometry +3.5 and −0.3 at 94–98% — closing Qwen3-8B geometry (fact-first −16.7, gate −6.6) but saving tokens there only on OptMATH (P1
refuted on tokens, P2 holds). Over 14 new cells it never loses (−0.3 to +10.1). HO-P4 (PREREG_MODEL.md, offline, 54 cells, λ = 0.5):
adding SB+F and the three-step cascade to the 30-label pilot raises its utility by +2.12 per cell (P4-1 holds); a short-thinking policy
is best in 40 of 54 cells; always SB+F loses 1.47 to each cell's best (other fixed policies 5.8–7.6), the pilot 1.19 (P4-2, ≤ 1.0,
refuted). Harness: the first Qwen3 OptMATH thinking run lost all rows to 9 over-long requests (fixed in run_form; rerun at 28,672).

## 2026-10-25 08:29 UTC: exploratory — our baseline ignores its own visible failures (always thinking should also get the check)
Re-reading stored runs (no new generation): if always thinking with the fact is also given the free check — a second full think (the
next seed's stored run) whenever the first program visibly fails — it gains +2.5 to +12.3 points over one think on all 16 word-problem
cells of Qwen3-14B-AWQ, Qwen3-8B, Nemotron-3-Nano and Qwen3.5-9B, at 119–164% of its tokens; short thinking first (SB+F) gets part of
that gain at 49–92%. At λ = 0.5 the two are close on several cells (e.g. Nemotron BWOR: utility 50.5 vs 49.8). So the fair baseline must
be matched in the check as well as in the fact, and the claim read as a frontier, not "ties or beats one think". Pre-registered next:
HO-CM (PREREG_HO.md). On contest geometry (311 Codeforces problems, hidden tests; the check = the statement's samples), stored Qwen3-32B
runs (seed 1) give SB+F 32.2% at 97% of one think's tokens vs 29.9%: little to save where short programs rarely pass the samples.

## 2026-10-25 08:42 UTC: HO-CM (PREREG_HO.md): with the check given to thinking too, the best policy is short think → think → retry
On HO-P4's 54 cells (stored runs; λ = 0.5), giving always-thinking the free check (a second think when its program visibly fails) makes
it the best policy in 16 cells and short thinking first followed by that check-matched think (SB→T→T) the best in 21; always SB→T→T loses
1.74 to each cell's best, always T→T 3.40, always SB+F 3.00, and one think — the baseline of every earlier comparison — 7.64. The recipe's
cheap-first policies stay within 1.0 of T→T in 37 / 54 cells (CM-P1, ≥ 40, refuted): ahead on Qwen3.5-9B and wherever the check holds,
2–4 points behind on the leaky models' hardest word problems. The claim is restated: the free check is worth applying to every step,
thinking included, and the step order that wins without labels is short think first, full think on a visible failure, a retry on its failure.

## 2026-10-25 11:51 UTC: exploratory — agreement between the non-thinking and the short-think program flags wrong passing programs
Stored runs, 16 word cells (Qwen3-14B-AWQ, Qwen3-8B, Nemotron-3-Nano, Qwen3.5-9B × OptiBench / BWOR / LogiOR / OptMATH, 3 seeds): a
non-thinking program that passes the free check is right 78% of the time when the same model's 2k-token-think program also passes and
prints the same value (2,029 cases; 80–94% on OptiBench / BWOR / LogiOR), 16% when it prints a different value (759), 36% when the short
think fails visibly (617). No label is used for the signal. Same-mode agreement had failed as a label-free check because a model's cheap
programs share their mistakes (HO-L); across modes they do not, except on OptMATH, where both modes share wrong formulations (agree 26–38%
right vs disagree 12–30%). As a gate it does not pay (accepting only agreeing programs costs both runs: utility below short think → think
→ retry in 13 of 16 cells), so its use is as a label-free estimate of the leak per cell; the pre-registered test is HO-CC's CC-P2 on
contest problems (running).

## 2026-10-25 15:44 UTC: HO-SB4 (PREREG_HO.md): the first think needs 2–4k tokens; 1k is too short for Qwen3-8B
Short thinking with the fact first (full thinking on a visible failure) at budgets 1,000 / 2,000 / 4,000 tokens, Nemotron-3-Nano and
Qwen3-8B on four word benchmarks, 3 seeds: Nemotron ties or beats always thinking at every budget (+2.2 to +10.2 at 64–96% of its tokens;
BWOR +10.2 [+5.3, +15.4] at 4,000); Qwen3-8B loses at 1,000 on OptiBench (−3.1) and LogiOR (−6.2) and ties or beats at 4,000 in all four
(86–109% of the tokens). SB4-P1 / P2 refuted: the budget matters; 4,000 has the best utility (λ = 0.5) in 6 of 8 cells. The claim reads
"a short think first (2–4k tokens)", the budget being one of the pilot's choices.

## 2026-10-25 17:46 UTC: HO-CC CC-P2 (PREREG_HO.md): cross-mode agreement is a label-free leak detector on contest problems too
311 Codeforces geometry problems (hidden tests), 3 seeds: a non-thinking program that passes the samples and whose outputs agree with the
same model's 2k-token-think program on every test input (inputs only, no expected outputs) passes all hidden tests 92.7% (Qwen3-14B-AWQ,
n = 110) and 97.0% (Nemotron-3-Nano, n = 168) of the time; when they disagree or the short think fails the samples, 18.8% and 33.8%.
Pre-registered CC-P2 (≥ 20-point gap) holds by +74 and +63. This is the label-free signal for "the cheap program is wrong although the
free check passed" that the project set out to find; its limit is shared formulation errors (OptMATH). CC-P1 waits for the 32k thinks.

## 2026-10-25 23:25 UTC: DT6 (PREREG_DT.md): distilling the short think into the non-thinking mode does not fix the leak
Qwen3-8B fine-tuned (no labels) on the programs its own 2k-token think wrote for 1,197 unlabeled problems that pass the strict check
(code only, non-thinking prompt): held-out, no fact, 3 seeds, vs the round-1 model — OptiBench 55.7% (+1.5 [−0.7, +3.5]), BWOR 18.7%
(+0.4), LogiOR 14.9% (−1.8; leak 61 → 71%), OptMATH 9.7% (+1.3). Both predictions refuted. The short think helps at inference, not as
training data for the non-thinking mode (consistent with System-2 distillation failing on reasoning-heavy tasks). Direction 2 is closed:
label-free training moves the usage fact into the weights, not formulations and not the check.

## 2026-10-25 23:27 UTC: exploratory — why no label-free check works on OptMATH: a third of its problems are underspecified or misread by every model
Cross-family agreement does not flag OptMATH errors either (passing programs that agree with another family's are right 16–38%, vs 68–96%
on BWOR / LogiOR). Reading the problems: on 35 of its 97 problems (with stored programs) at least four of six models (gpt-oss-20b /
120b, Qwen3-14B-AWQ, Qwen3-8B, Nemotron-3-Nano, Qwen3.5-9B) agree on one value the gold calls wrong. 18 of these are job-shop problems
(26 in the set); at least 12 of the 26 name no machine and no shared operation pair, so the makespan cannot be derived from the text
(e.g. optmath-16: "multiple operations ... may need to be assigned to the same machine", gold 4; all six models print 2 — every
operation on its own machine). 5 are dispersion problems whose pair values differ by direction (Node 0→1: 24, Node 1→0: 22): the gold
sums both directions (optmath-42: 46 = 24 + 22), every model counts each pair once (25). OptMATH's ceiling is the statement, not the
check; the report's "shared formulation errors" are mostly these two kinds.

## 2026-10-26 03:23 UTC: HO-CC complete (PREREG_HO.md): on contest programming the retry transfers, the short-think saving does not
311 Codeforces geometry problems (hidden tests), 3 seeds, full think at 32k (amendment). Thinking again when the program fails a sample
test adds +4.5 (Qwen3-14B-AWQ: 40.8 → 45.3%) and +6.4 points (Nemotron-3-Nano: 34.9 → 41.4%) over one think. Short think → think → retry
ties that (−1.5 [−3.3, +0.2], −0.5 [−2.4, +1.3]) at 94% / 82% of its tokens (CC-P1 refuted: ≤ 90% needed for both); a non-thinking
program first loses 5.5–7.8. Nemotron's think hits 32k on 56% of these problems, so its numbers are lower bounds. CC-P2 (cross-mode
agreement flags leaked programs: 93–97% vs 19–34%) held earlier. Contest problems need the full think; the check at every step carries over.

## 2026-10-26 03:24 UTC: exploratory — the retry inside the recipe for gpt-oss
gpt-oss has no budgeted think (its cheap arm already reasons at low effort), so its analogue of short think → think → retry is
low-effort program → medium think → retry (FF→T→T). Against the check-matched think (T→T): gpt-oss-120b ties on BWOR (0.0) and LogiOR
(−1.1) and trails on OptiBench (−2.0) at 51–64% of the tokens; gpt-oss-20b ties on OptiBench (+0.7 at 48%) but trails on BWOR (−7.7
[−13.8, −1.6]) and LogiOR (−5.1): its low-effort programs that pass the check are wrong too often on the hardest word problems.

## 2026-10-26 07:35 UTC: HO-CAP, Qwen3.5-9B: short thinking first's gain survives an uncapped think; its saving shrinks to 16–19%
Thinking with the fact at a 64k cap (instead of 32k) on Qwen3.5-9B's two most-capped cells: the full think gains +9.0 (LogiOR 38.8 →
47.8%) and +2.7 (OptMATH 29.0 → 31.7%), but short thinking first (escalating to the 64k think) is still ahead, +4.0 [−1.1, +8.7] and +4.3
[+0.3, +8.7], at 81–84% of the 64k think's tokens (CAP-P1, ≤ 70%, refuted on tokens). With a retry on both sides the two tie (−1.8,
+0.7) at 80–81%. Nemotron's 64k contest thinks (CAP-P2) are ~40% done.

## 2026-10-26 09:04 UTC: HO-TR (PREREG_HO.md): repairing a failed think is not cheaper than thinking again
On 16 word cells (four hybrid-thinking models, 3 seeds), one non-thinking repair turn shown the error of a visibly failed think fixes only
4–36 of 26–117 failures per cell; the rest still need a second think. Repair-then-think is as accurate or more than think-again
(recovers 90–145% of its gain) but at 79–104% of its extra tokens (TR-P1 and TR-P2 refuted, 0 / 16 each); with a short think first it
adds +0 to +2.8 points at 95–102% of the tokens. Consistent with Olausson et al. (ICLR 2024): self-repair does not beat resampling on
cost. The recipe's retry stays a fresh think.

## 2026-10-26 12:45 UTC: HO-CAP complete: on contests an uncapped think beats short thinking first; the retry still pays
Nemotron-3-Nano on 311 Codeforces geometry problems with a 64k think: the think solves 55.4% (32k: 34.9%, capped on 56%), 58.5% with a
retry on a failed sample; short think → think → retry 55.4% at 84% of the tokens, −3.1 [−4.8, −1.4] (CAP-P2 refuted; the earlier tie was
the 32k cap). With Qwen3.5-9B's word problems (+4 against a 64k think), short thinking first is a word-problem / geometry step, not a
contest one; the retry adds +3.1 to +12 points in every domain.

## 2026-10-26 21:41 UTC: HO-LF (PREREG_MODEL.md): pseudo-labels from cross-mode votes do not replace the pilot's 30 labels
Labelling a 30-problem pilot by the plurality value of its passing programs (cheap ×2, 2k-token think, think ×2) and choosing among the
nine check-matched policies gives regret 2.00 over HO-CM's 54 cells — worse than always short think → think → retry (1.74) and than 30
labels (1.35); votes of the three thinks only: 1.93. LF-P1 and LF-P2 refuted, LF-P3 holds (Qwen3-8B BWOR 1.18, where HO-L's same-mode
votes kept the leaky cheap program, 2.58). The pseudo-labels match the true labels on 83–92% of programs, but their errors are one-sided
(a wrong think counted right 175–269 times per model, a right one counted wrong 13–20): shared mistakes outvote the truth across modes too
— Qwen3-8B geometry (wrong cheap programs that fail only the degenerate variant agree with the thinks on all six voting inputs; regret 7.5)
and OptMATH (shared misformulations; Qwen3.5 3.4, with thinking-only votes 7.9). Decision as registered: labels stay; cross-mode
agreement is reported as a per-program leak flag only.

## 2026-10-26 22:14 UTC: HO-OSB (PREREG_HO.md): a 2k think first works for gpt-oss too — the recipe's first step holds for all three families
gpt-oss has no budgeted think; its recipe started from low reasoning effort (median 0.7–0.8k tokens) and trailed the check-matched think
on the hard word problems. Cutting a medium-effort think at 2,000 tokens (gpt-oss chat format rendered by hand, the final channel
forced; harmony_budget_chat) and using it as the first step: short think → think → retry ties the check-matched think on BWOR (−2.0
[−6.9, +2.4] at 69% of its tokens; low effort first: −7.7) and LogiOR (+3.3 [−0.4, +7.2] at 83%; low effort first: −5.1), and is the
best policy on OptiBench (76.9% @ 2.26k vs T→T 74.9% @ 2.59k). The short think beats low effort as the first step by +6.5 / +8.3 points
on BWOR / LogiOR: it passes the check as often but its passing programs are wrong less often (30% vs 38%, 23% vs 36%). All three
predictions hold. With Qwen3 / Nemotron (HO-SB, SB2, SB4, CM), the rule for a model whose cheap programs leak is now one rule for every
family tested: a 2k think first, a full think on a visible failure, one retry. (Where the check holds — Qwen3.5 — a non-thinking
program first stays the cheap end; for gpt-oss-20b even OptiBench prefers the short think, 75.8 vs 73.5 utility.)

## 2026-10-26 22:15 UTC: exploratory — cross-mode agreement as a gate on contests does not pay
Stored rows (HO-CC agreement files), 311 problems × 3 seeds: accept the non-thinking program when it passes the samples and agrees with
the short-think program on every test input, else think with a retry. Accuracy equals the check-matched think (Qwen3-14B-AWQ +0.2 [−0.3,
+0.9], Nemotron-3-Nano +0.0 [−0.6, +0.5]) but costs 103–113% of its tokens: only 12–18% of problems agree, so both cheap runs are paid
almost always. Not pursued; agreement stays a per-program flag.

## 2026-10-27 01:23 UTC: HO-32 (PREREG_HO.md): the recipe holds on Qwen3-32B — the leak does not shrink with size
Qwen3-32B-AWQ (2 × RTX 3090), 4 held-out word benchmarks × 3 seeds, the six check-matched policies. Short think → think → retry has
the best utility on OptiBench (72.0% @ 4.06k), BWOR (64.2% @ 7.83k) and LogiOR (56.2% @ 11.21k) and ties the check-matched think there
(−0.8 / +2.4 / +2.5 points at 64–82% of its tokens); on OptMATH every policy lies within 2 points (31.7–33.7%) and the cheapest
(non-thinking → short think → think) wins. The retry pays in all 4 cells (+2.3 to +10.9). A non-thinking program first still trails the
check-matched think by 5–12 points on OptiBench / BWOR / LogiOR: passing non-thinking programs are wrong 27–48% of the time vs 22–29% after
the 2k think (e.g. a reliability table read transposed). Cross-mode agreement flags them: 81% right when the two programs agree, 15% when
they differ. All three predictions hold; the recipe is stated for 8B–32B hybrid models. Running: HO-SEED (Seed-OSS-36B, a fourth family
with a trained thinking budget).

## 2026-10-27 02:42 UTC: HO-PB (PREREG_MODEL.md): the first think's budget is not worth putting in the pilot
Offline, on the 24 HO-SB4 cells (Nemotron-3-Nano and Qwen3-8B × OptiBench third / BWOR / LogiOR / OptMATH × 3 seeds), HO-CM's nine
policies plus SB+F, FF+SB+F and SB→T→T at 1,000 and 4,000 tokens (fifteen), λ = 0.5, k = 30: the extra budgets raise the best of the
menu by +1.02 per cell, but the fifteen-policy pilot gains only +0.69 over the nine-policy one and picks worse in 10 of 24 cells
(PB-1 refuted, ≤ 8 registered); its regret is 1.68 (PB-2, ≤ 1.5, refuted), against 1.60 for always SB4k→T→T with no labels and 2.38
for always SB→T→T at 2k (PB-3 holds). Per model × benchmark (3 seeds pooled) SB4k→T→T − SB2k→T→T is +0.78 utility on average, ≥ 0 in
5 of 8, no accuracy difference significant; the 4k think fails visibly less often in 8 / 8. At λ = 2 the 1k think wins and the pilot
helps (1.80 vs 2.94). Decision as registered: the budget leaves the pilot; the first think is fixed — 4,000 on these two models.
Pre-registered next (HO-4K, PREREG_HO.md, submitted): a 4,000-token first think on Qwen3-14B-AWQ, Qwen3.5-9B and Qwen3-32B-AWQ, which
so far ran at 2,000 only; if it does not carry over, the default stays 2,000.

## 2026-10-27 09:54 UTC: HO-SEED (PREREG_HO.md): the recipe holds on a fourth family; its trained thinking budget is not a better first step
Seed-OSS-36B-Instruct-AWQ (ByteDance Seed, never run here; 4 × RTX 3090), the label-free library prompt on the OptiBench third, BWOR,
LogiOR and OptMATH, 3 seeds, six check-matched policies at λ = 0.5. Short think (forced 2,000-token cut) → full think → retry has the
best utility in all 4 cells (72.6% @ 5.1k, 64.2% @ 12.6k, 55.8% @ 13.2k, 36.0% @ 13.4k; SD-P1 holds), against the check-matched think
−0.7 to +3.7 points at 72–90% of its tokens; the retry pays in all 4 (+3.6 to +10.6; SD-P2 holds); a passing non-thinking program that
agrees with the short-think program is right 83.9% of the time, one that differs 16.1% (SD-P4 holds). The leak is Qwen3's: passing
budget-0 programs are wrong 35–47% of the time on the three solvable benchmarks (28–35% after the 2k think), and the non-thinking
program first trails by 6–12 points. The budget Seed-OSS was trained to keep (thinking_budget 2,048) overruns it in 88–99% of problems
(median 2.6–3.7k tokens) and, as the first step, loses 1.4–3.2 utility points in 3 of 4 cells (SD-P3 refuted). Decision as registered:
the recipe is stated for four families; the forced cut stays the first step.

## 2026-10-27 12:43 UTC: HO-4K (PREREG_HO.md): a 4,000-token first think does not carry over — the default stays 2,000

Qwen3-14B-AWQ, Qwen3.5-9B and Qwen3-32B-AWQ on the four held-out word-problem benchmarks (12 cells, 3 seeds): the recipe
(SB→T→T) with a 4,000-token first think against the 2,000-token one, the same full-think rows. Mean utility gain −0.06 (4K-P1 needed
+0.5), 4k ≥ 2k in 5 / 12 cells (4K-P2 needed 7), the 4k think fails visibly less often in 9 / 12 (4K-P3 needed 10); no cell's accuracy
difference is significant (−1.8 to +2.8 points) and the cascade costs 99–131% of the tokens. On these models 4,000 tokens is still a cut
(Qwen3.5-9B reaches it in 98–100% of rows, the Qwen3 models in 58–98%), so the longer think changes the first program in both directions
and the cascade repairs the visible failures either way (e.g. a correct `linear_sum_assignment` at 2k becomes a CP-SAT program calling a
method that does not exist at 4k). Decision as registered: the first think stays 2,000 tokens; 4,000 pays only for the leakiest models
(Nemotron-3-Nano, Qwen3-8B).

## 2026-10-27 13:32 UTC: related-work check of the budget results; HO-4K's mechanism corrected (the 4k first program is better, the cascade absorbs it)

The 12:43 entry said the 4k think "changes the first program in both directions"; reported apart from the cascade (as the literature
check advised), the 4k first program is right +2.4 points more often, pooled over 1,428 problems [+1.1, +3.8] (10 of 12 cells ≥ 0),
with the passing-but-wrong rate about unchanged. The gain falls mostly where the 2k program fails visibly and the full think repairs it
anyway: end accuracy +0.6 [−0.3, +1.5] (equivalent within ±2 points) at +1.5k tokens per problem (≈ −0.75 utility) — the registered
outcome (P1–P3 refuted, default 2,000) stands. Literature: DART (2606.23181) finds fixed caps just as flat (Qwen3-8B, MATH-500: 69.25 /
69.75 / 70.00 at 1k / 2k / 4k); the Coupling Tax (2605.07686) finds a cascade's fallback must be long enough (Qwen3-8B, GSM8K: −15 net
at 512 tokens, +77 at 2,048), which matches HO-SB4's "1k is too short"; "Does Thinking More Always Help?" (2506.04210) finds gains from
longer thinking non-monotone and parallel samples better than longer thinks, which matches HO-CM. Known: answer-side compensation after
a cut (Nemotron Nano 2, 2508.14444). Not found in the literature: a short forced think as the first stage behind a run-only check
(HO-SB), a trained budget overrun in 88–99% of problems (HO-SEED), and budget choice by a few labels failing (HO-PB; with 30 labels an
accuracy's standard error is about 9 points against 1–3-point budget differences, so this was predictable). Citations in PREREG_TC and
PREREG_IF were verified (three corrections in PREREG_TC; ProgCo, 2501.01264, added as IF-1's closest prior work). Details:
docs/notes/RELATED_WORK.md (2026-10-27 section).

## 2026-10-27 14:23 UTC: TC-1 (PREREG_TC.md): on tool calls the recipe transfers as a small gain, not a saving; the free check is weak and thinking is short

BFCL v4 single-turn (3,482 items; Qwen3-8B, Qwen3-14B-AWQ, Qwen3.5-9B; 3 seeds; BFCL's own checker). TC-P1 refuted (3 / 6: the schema
check fails 17.5 / 25.1 / 8.7 / 21.4% of the Qwen3 models' wrong non-thinking answers, 41.6 / 39.2% of Qwen3.5-9B's, whose errors are
mostly malformed calls; false alarms 0–4%). TC-P2 holds (4 / 6: agreement of two cheap answers adds +1.0 to +5.4). TC-P3 refuted (0 / 6:
cheap-first with check and agreement is 1.3–7.0 points below thinking for Qwen3 at 29–45% of its tokens; 4.7–8.1 above for Qwen3.5-9B,
at 51–72%). TC-P4 holds (6 / 6: the check is worth adding to agreement). TC-P5 holds (6 / 6: SB→T at or above T, +0.5 to +7.6, at
97–105% of its tokens). Thinks are 0.3k tokens, so the cut never binds and the dearest policy costs 0.3 utility points: accuracy
decides, and thinking (with a check-gated second think) wins for Qwen3. The leaks no free signal sees are repeated wrong answers, most
often a call where no tool applies (Qwen3-14B books an Uber ride for a food order in both cheap answers; the think declines). Thinking
cuts irrelevant calls (Qwen3-14B 56 → 91% non-live irrelevance), opposite to the Reasoning Trap's distractor tools. Reading the rows
found a confound: Qwen3.5-9B's full think runs at its card's sampling (T 1.0, top-k 20, presence penalty 1.5), its cut think and
non-thinking answer at T 0.7 without a penalty — it copies BFCL's template (`[func_name1=…]`) in 16% of thinking outputs vs 12%, and
the same mismatch sits under every Qwen3.5-9B / Nemotron short-think result since HO-N. Pre-registered next: PREREG_SAMP.md.

## 2026-10-27 17:17 UTC: SAMP (b) (PREREG_SAMP.md): on tool calls Qwen3.5-9B's "thinking is worse" was mostly its sampling preset
Qwen3.5-9B, BFCL v4 (3,482 items, 3 seeds), a 2 × 2 of mode (full / cut think) × sampling (card general preset / harness). At the harness
sampling the mode does not matter (Th − SB −0.5 non-live, +0.8 live; SAMP-P3 holds); at the card's preset the cut think keeps +1.7
[+0.7, +2.7] on live (SAMP-P4 refuted on one split). The preset is the bigger effect: T 1.0 + presence 1.5 costs the full think 2.9 /
4.9 points and the cut think 3.2 / 2.5, at equal tokens, mostly through answers that copy BFCL's format placeholders and do not decode
(640 of the 1,105 items the harness preset wins). At matched sampling thinking vs not thinking is −1.7 [−3.4, +0.3] on non-live (TC-1
said −4.6) and +10.7 on live. In line with A Sober Look (2504.07086, sampling moves reasoning accuracy by up to 15 points) and the card's
own warning about the presence penalty; the placeholder copying is a new observation. The word-problem half (SAMP-P1 / P2) is running.

## 2026-10-27 19:49 UTC: SAMP (a) (PREREG_SAMP.md): Qwen3.5-9B's word-problem saving holds at a matched preset; the coding preset caps the full think
Every thinking arm of Qwen3.5-9B at the card's precise-coding preset (T 0.6, no presence penalty), BWOR / LogiOR, 3 seeds: short think →
think → retry beats the check-matched think by +5.3 [+0.8, +9.8] / +7.2 [+2.9, +12.3] at 68–74% of its tokens (SAMP-P1 holds 2 / 2). The
general preset did not handicap the baseline (SAMP-P2 holds): the coding preset makes the full think worse (−5.7 / −6.9 for one think)
because it runs to the 32k cap without a program twice as often (95 vs 44 of 246, 149 vs 90 of 276); the card says the presence penalty
is there against endless repetitions. The short-think-first policy does not move with the preset (54.5 vs 54.9%, 52.2 vs 52.5%). With
SAMP (b): the preset matters in opposite directions (short tool-call thinks lose 3–5 points to the presence penalty, long program thinks
lose 5–7 without it); the recipe is robust to it, the full-think baseline is not, and the report's comparison was the conservative one.
LC-1 is amended before any Qwen3.5-9B row is graded: its thinks move to the general preset (102 of the first 224 coding-preset
LiveCodeBench thinks hit the cap).

## 2026-10-27 19:52 UTC: IF-1 (PREREG_IF.md): on instructions the self-written check buys accuracy, not tokens
IFEval (541) / IFBench (300), Qwen3-8B, Qwen3-14B-AWQ, Qwen3.5-9B, 3 seeds, official strict graders. IF-P1 refuted (0 / 6): thinking
only where the model's own executed checker fails costs 98–262% of always thinking's tokens — the checker (written after a 2k think)
costs 1.8–2.5k tokens per prompt and fails 19–47% of right answers; it leaks little (passes 7–20% of wrong ones). IF-P2 holds (4 / 6):
that gated think beats both modes by +1.1 to +2.5 (IFEval all models, IFBench Qwen3-8B). IF-P3 refuted (0 / 6): a non-thinking rewrite
with the checker's message is 0.2–18.4 points worse; 32–61% of rewrites are verbatim (Feedback Friction 2506.11930). IF-P4 holds (5 / 6:
the executed check beats the model's yes / no; it says yes almost always). IF-P5 refuted (3 / 6: a trade against the check-matched
think). Thinking fixes length / counting and breaks combined instructions in every model (Li et al. 2505.11423's pitfall, but on
average it helps these hybrid models). With TC-1: beyond programs the recipe's order transfers as a gain, its saving does not, because
the check is not free. No further run on instructions.

## 2026-10-27 21:05 UTC: LC-1 interim (PREREG_LC.md), Qwen3-14B-AWQ on LiveCodeBench: the contest boundary holds, and the samples leak a third
182 problems from 2025, 3 seeds, official grader, think at 32k (cut on 3 / 546). Short think → think → retry loses to the check-matched
think, −3.5 [−5.7, −1.6] at 94% of its tokens (HO-CC on geometry: −1.5 at 94%), and the non-thinking program first loses −4.4 at 79%:
for this model "contests need the full think" holds on general contest code, by difficulty too (hard problems carry 63% of the think's
tokens and the cut think passes their samples 23% of the time). The loss is all leaked cut-think programs (23 problem-seeds where the
full think was right). The samples leak about a third of every mode's passing programs — N 33.6%, SB 27.8%, T 31.3% — wrong answers on
small inputs the samples miss, time limits on large ones (42% of N's and SB's leaks; a low-load re-grade keeps 134 / 135); DART's
hidden-test gate would add +4.9 points. New against prior work: no study we found reports LiveCodeBench's sample-test leak, and
HardTests (2505.24098) measures test-suite precision, not the samples a model can run. Exploratory: gated on the hidden tests, the
recipe would still cost 105% of the check-matched think's tokens — a better check (ALGO's brute force, a size check) buys accuracy,
not a saving, for this model. Qwen3.5-9B (general preset) and Qwen3-8B wait for GPUs; no decision until they are in.

## 2026-10-28 03:21 UTC: LC-1 (PREREG_LC.md), Qwen3-8B: LC-P1 refuted — short thinking first does not save on general contest code
Qwen3-8B (bf16), LiveCodeBench 2025, 3 seeds: short think → think → retry ties the check-matched think (−0.5 [−2.0, +0.7]) but at
102% of its tokens; with Qwen3-14B-AWQ (−3.5 at 94%) LC-P1 is refuted whatever Qwen3.5-9B does. The two failures differ: Qwen3-14B's
cut-think programs leak (27.8%), Qwen3-8B's often never arrive (32% keep reasoning in comments inside the code block to the 4k cap).
The non-thinking program first ties thinking for Qwen3-8B (−1.3 [−3.1, +0.2] at 87%, LC-P2 holds for it; Qwen3-14B −4.4) — LC-P2
waits for Qwen3.5-9B. LC-P3 holds (2 / 2): the samples leak 26–34% of N's passing programs and 31–34% of the full think's; 41% of
the N / SB leaks are time limits (stable under a low-load re-grade), under the size-check trigger. DART's honest-gate gap is +1.8 for
Qwen3-8B (+4.9 Qwen3-14B). Exploratory: a perfect check still leaves short-think-first at 105–106% of the check-matched think's tokens
for both models — on contest code the full think's tokens sit on problems a 2k think does not solve, whatever the gate.

## 2026-10-28 08:2x UTC: LC-OSS (PREREG_LC.md), gpt-oss-20b on LiveCodeBench: the contest boundary holds on a third family
gpt-oss-20b, 182 LiveCodeBench problems from 2025, 3 seeds, official grader; N = low effort, SB = medium effort cut at 2k (forced
final channel), T = medium, TH = high, thinks at 32k. Short think → think → retry ties the check-matched think (−1.6 [−3.8, +0.4]) at
94% of its tokens — no saving, OSS-P1 refuted, as for Qwen3-14B-AWQ and Qwen3-8B; low effort first loses to one medium think (−2.9
[−5.7, −0.5] at 83%, OSS-P2 refuted); high effort is not the full think at this cap (TH→TH 45.8 vs T→T 66.3; 57% of its runs end at
32k with no program; OSS-P4 refuted), so no 64k run (the mid-run rule). The mechanism differs from Qwen3-8B's: the forced final
channel makes the cut think write a program (no program 2% vs 32%), and the loss is its leaks — 17 problem-seeds where a sample-passing
cut-think program fails a hidden test and the full think is right, e.g. an "already zero → 0" case no example covers. The samples leak
for gpt-oss too (OSS-P3: 24.4% of N's passing programs; SB 17.8%, T 21.0%); DART's honest-gate gap +5.1. Decision: the claim stands
and names three families; no further gpt-oss code run. **Grader finding:** the official LiveCodeBench grader fails any program that
does its work in an unjoined thread (`threading.Thread(target=main).start()`), since it returns before the thread prints; not in the
project's issue tracker. Joining the threads (sensitivity, `LCB_JOIN=1`) turns 2 → 18 of gpt-oss's 77 threaded programs right and
makes OSS-P2 a bare tie (−2.4 [−5.1, +0.2] at 83%, still 7.5 below T→T); Qwen3-14B-AWQ 71 threaded, no verdict changes; Qwen3-8B and
Qwen3.5-9B write none. The official grade decides, as pre-registered; the claim reports both.

## 2026-10-28 09:2x UTC: LC-1 (PREREG_LC.md), all three models: short think first never saves on contest code; cheap first ties for two — against cap-bound thinks
LiveCodeBench 2025 (182 problems), 3 seeds, official grader. LC-P1 refuted 0 / 3: short think → think → retry ties or loses to the
check-matched think at 94–102% of its tokens (Qwen3-8B −0.5, Qwen3-14B-AWQ −3.5, Qwen3.5-9B −0.9). LC-P2 reaches 2 / 3: the
non-thinking program first ties one think for Qwen3-8B (−1.3 [−3.1, +0.2] at 87%) and Qwen3.5-9B (+1.1 [−0.9, +3.3] at 85%), not
Qwen3-14B-AWQ (−4.4). But Qwen3.5-9B's think ends at 32k on 46% of rows (77% of hard ones), so by the cap rule stated before its
analysis the claim waits for its think at 64k (3 jobs submitted); a cap-bound think flatters a cheap first step (HO-CAP). LC-P3 holds
3 / 3 (the samples leak 11–34% of N's passing programs); LC-P4 refuted (DART's honest-gate gap ≥ 2 points only for Qwen3-14B-AWQ,
+4.9). Mechanism: Qwen3.5-9B's samples hold (N leak 11%, T 3%) and its non-thinking program is the strongest (38%), so its cheap
first step is right where it passes — the property the recipe needs; the other models leak a quarter to a third. The yes / no
selector asks to think on 99–100% of contest problems. Related work: no study we found reports LiveCodeBench's sample-test leak by
model (HardTests 2505.24098 measures test-suite precision); DART gates on hidden tests.

## 2026-10-29 01:1x UTC: LC-1 cap rule (PREREG_LC.md), Qwen3.5-9B's think at 64k: cheap first still ties one think on contest code — LC-P2 holds 2 / 3
Qwen3.5-9B's think rerun at 64k on the 182 LiveCodeBench problems, 3 seeds, official grader (two jobs per seed, rows merged by the
rule fixed before grading). The think gains 15 points over 32k (64.3% vs 49.3%; the card reports 65.6 on LiveCodeBench v6 at 81,920
tokens) and now ends at the cap on 17% of rows (32% of hard ones). Against it the non-thinking program first, thinking only when it
fails the samples, ties one think: −1.3 [−3.1, +0.5] at 88% of its tokens (at 32k it was +1.1 at 85%: the cap flattered the cheap
step, as HO-CAP said, but the tie survives). LC-P2 therefore holds for 2 of 3 Qwen models (Qwen3-8B −1.3 at 87%); it loses for
Qwen3-14B-AWQ (−4.4) and gpt-oss-20b (LC-OSS), and the check-matched think (think again when its program fails the samples) is 3.7–5.5
points above it for both models at 1.6× its tokens. The saving sits on easy and medium problems; on hard ones cheap first costs what
the think costs. What it loses: 13 problem-seeds where a sample-passing non-thinking program is wrong and the think is right (11
medium) against 6 the other way, e.g. a "decrement a chosen subset by exactly val" problem where the cheap program solves the easier
sibling problem (accumulate the range totals), passes all three samples and fails the hidden tests. Reported, not re-decided: the 64k
think's programs leak more (12.5% vs 3.2%, on hard problems the 32k think left unsolved) and DART's hidden-test gate gains +2.4
[+0.9, +4.0] over cheap first at 64k (LC-P4 was decided at 32k, 1 / 3). Related work: HRBench (2605.28398) compares mode-switch
strategies in hybrid models (prompt, routing, speculative fast-then-deep on uncertainty signals); none we found gates the switch on
the program's sample tests; DART (2606.23181) gates on the hidden tests. Decision: the claim is restated (REPORT §5.6b, PROJECT,
PROPOSAL, PROPOSAL_ko): on contest code cheap first is a small saving (12–13% of one think's tokens at −1.3 points) for Qwen3-8B and
Qwen3.5-9B, never a match for the check-matched think; short think first is never a saving.

## 2026-10-29 01:2x UTC: PX (PREREG_MODEL.md), the 30-label pilot on contest code, tool calls and instructions: the no-label default does as well or better, except on contest code
The claim's practical rule ("the recipe by default; 30 labelled problems of a new task choose the setting") had been measured only on
word problems and geometry. Pre-registered and run once on the 48 cells of the three task types it was not developed on (HO-P's pilot:
the best of each type's whole policy menu on 30 random labelled problems, scored on the cell; utility = accuracy − 0.5 × ktokens):
the pilot loses 1.29 / 1.96 / 1.77 points to each cell's best on contest code / tool calls / instructions, and always using the
default order (short think, full think only on a visible failure) loses 3.07 / 0.23 / 0.92. PX-1, PX-2 and PX-3 are refuted (1 / 3,
1 / 3, 0 / 3). Mechanism: with about ten policies and 30 labels the argmax carries 1.8–2.0 points of selection noise (the optimizer's
curse, Smith & Winkler 2006), so the pilot only pays where the default is wrong by more than that — contest code, where the 2k first
step plus an extra think costs 3.07 and one plain think (1.24) does as well as the pilot. 100 labels bring the pilot to 0.25 / 0.74 /
0.82. Decision: the claim's pilot bullet is restated — the no-label default is the rule (it loses 1.47 on the word-problem and
geometry cells, HO-P4, 0.23 on tool calls, 0.92 on instructions); labels are for telling a contest-like task (where the full think
should go first) from the rest, and 30 of them are too few to fine-tune among close policies. Next (to pre-register): a conservative pilot that keeps the default unless the labels show a paired gain.

## 2026-10-29 01:3x UTC: PX2 (PREREG_MODEL.md), a significance-gated pilot recovers the default, not more; the argmax pilot loses to the default on 33 fresh cells too
A pilot that keeps the default order unless 30 labels show a paired gain (one-sided 5%, Bonferroni over the menu) was pre-registered
after PX and decided on 33 cells no pilot had seen (Qwen3-32B-AWQ, Seed-OSS-36B, gpt-oss-20b on the word benchmarks; six policies).
There the argmax pilot loses 1.30 points to each cell's best, the conservative one 0.79 (switching in 9% of draws), always using short
think → think → retry 0.72 (best policy in 18 of 33 cells): PX2-1 refuted (0 / 3 models; the gated pilot is 0.04–0.09 above the
default), and in-sample it matches the default on tool calls / instructions (0.38 / 1.09) but cannot see contest code's 3-point loss
in 30 problems (2.76; PX2-2 refuted). Together with PX: across 81 cells of six models and four task types, labels chosen by argmax add
noise and labels gated by a test add nothing; the no-label default order is the project's rule, and the one task type it loses on
(contest code, where one plain think is better by 1.8 points) is not detectable from 30 labels.

## 2026-10-29 06:1x UTC: SQL-1 (PREREG_SQL.md), text-to-SQL: the default order saves, cheap first does not; the no-label default beats the 30-label pilot on a fifth task type
BIRD dev (corrected 2025-11-06, 1,530 questions), Qwen3-8B / Qwen3-14B-AWQ / Qwen3.5-9B, 3 seeds; the free check is "the query runs
and returns rows". It is weak: 40.7–42.9% of the passing non-thinking queries are wrong and it fails only 30–36% of the wrong ones
(SQL-P1 3 / 3), so the non-thinking query first, thinking on a failed check, is 2.7–5.9 points below one think at 27–38% of its
tokens (SQL-P2 0 / 3), and one non-thinking repair from the error does not replace thinking (SQL-P4 0 / 3). The default order — a
2k-token think first, full think on a failed check, think again once — ties the check-matched think at 69% (Qwen3.5-9B) and 89.7%
(Qwen3-14B-AWQ) of its tokens (SQL-P3 2 / 3; Qwen3-8B ties at 91%), saving where the think is long (the cut binds on 50% of Qwen3.5-9B's
questions, 22–24% of Qwen3's). Agreement with a second non-thinking query adds +2.4 / +3.1 (SQL-P5 2 / 3) at 1.5–2.2× the tokens.
Over 9 model × seed cells the no-label default loses 0.33 to each cell's best, the 30-label pilot 2.25 (SQL-P6); the label-free token
switch to the check-matched think costs nothing here (0.34, SQL-P7); in-sample it cuts contest code's loss from 3.07 to 2.40 but raises
PX2's word cells from 0.72 to 0.86 (90 cells: 0.94 → 0.91), so it is kept as an option for contest-like tasks, not added to the default. Raw
outputs: half the leaks are wrong rows (filter values, joins), 40% return other columns than gold (some of them right answers in another
shape, the execution-accuracy false negatives FLEX, 2409.19014, measures); thinking loses N's right answers on 5–7% of rows (e.g. a
value's case). Self-selection ("would thinking help?") says yes on 99.6–100%. Prior work: a trained think router saves 14.7% on BIRD
(2607.22622); the training-free default here saves 9–31% at a tie. Decision: the claim's task list adds text-to-SQL as a type where the
default order saves and cheap first does not (REPORT §5.11, PROJECT, PROPOSAL, PROPOSAL_ko). Next (pre-registered, running): SQL-F,
whether the fact (a SQLite card and the model's own check-passing queries on the same database) makes cheap first a saving.

## 2026-10-29 16:0x UTC: SQL-F (PREREG_SQL.md), the fact on text-to-SQL: it raises the cheap query, not the cascade; a check-admitted library inherits the check's leak
The fact (a three-line SQLite card plus each question's 3 most similar other questions on its database with the model's own SQL-1
queries that passed the free check) given to every arm, 3 models × 3 seeds × 1,530 questions. It raises the non-thinking query by
2.8–3.7 points (SQL-F1 3 / 3; all of it from the library, +2.5 to +3.4; the card alone costs 0.4–1.8), but cheap first still loses to
one think given the same fact (−3.9 / −1.2 / −3.2 at 20–28% of its tokens; F2 1 / 3), the default order is not better with the fact
(F4 0 / 3; −2.2 / −0.1 / +0.9), and the leak does not move (F5 0 / 3): 4–6% more queries run, wrong as often as the rest, so the check's
power falls from 30–36% to 23–26%. Unexpected (F3 1 / 3): the fact lowers the Qwen3 thinks (−2.1 [−3.5, −0.7] / −1.0) and raises Qwen3.5-9B's
(+1.9). Why (post hoc, gold used only to analyse): the library is admitted by the same weak check, so 57–61% of its queries are right,
and the fact's effect rises with how many of the 3 are right — think −3.3 to −5.9 points with 0–1 right (Qwen3), +1.1 to +2.9 with all
3 right; the non-thinking query 0 to +2 with 0–1 right, +5.7 to +6.6 with 3. Raw thinks lost to the fact copy a wrong library structure
(a join path, a two-column output, COUNT for a list) in 3 of 8 read; exact copies are rare (≈1%). Prior work: SAFE-SQL (2502.11438)
filters self-generated examples because unfiltered ones can hurt; ODIS (2310.06302) keeps synthetic examples that execute — the same
check, shown here to be too weak on BIRD; unlike classification (2202.12837), wrong demonstrations matter in SQL generation because the
structure is copied. Decision (pre-registered rule): the fact raises the cheap end and the check's power bounds it; text-to-SQL stays a
type where cheap first is a trade, also with the fact; the default on SQL is stated without the fact (REPORT §5.11, PROJECT, PROPOSAL,
PROPOSAL_ko). For the claim: the fact lever and the check are not independent — a fact the model builds itself is only as good as the
check that admits it: on word problems the library was admitted by a stricter check (two runs agree) and raised thinking too; on
SQL it is admitted by "runs and returns rows" (41–44% leak) and lowers the Qwen3 thinks.

## 2026-10-29 19:4x UTC: SQL-PA pre-registered (PREREG_SQL.md): another model's ~60-token quick query is as strong a check as the model's own 1.1k-token short think, because what sets a check's value is how rarely it shares the generator's wrong answer

Exploratory, on SQL-1's stored dev rows (gold used only to analyse; `python3.11 poc/analyze_sqlpa.py --dev`). Accepting model A's
passing non-thinking query only when another model's non-thinking query on the same question returns the same rows (else A's T→T)
turns SQL's cheap-first trade (N→T→T 3.7–6.5 below T→T) into a tie or win at 73–83% of T→T's tokens when the peer is from the other
Qwen generation: Qwen3-8B ← Qwen3.5-9B +0.5 [−0.4, +1.3], Qwen3-14B-AWQ ← Qwen3.5-9B +0.8 [−0.1, +1.7], Qwen3.5-9B ← Qwen3-8B
+1.2 [+0.3, +2.1]; utility vs the no-label default SB→T→T +0.3 / +1.2 / +1.9. With a same-generation peer (Qwen3-8B ↔ Qwen3-14B) it
is −1.0 / −0.2. Decomposition: every peer adds the same +2.4 to +3.0 points (A right, kept, T→T wrong); the peer only changes the loss
(A wrong, kept, T→T right): −1.8 / −1.9 for the other generation, −3.0 / −3.4 for the same. That loss is set by error coincidence ρ
(same rows given both wrong and passing): a second sample of the same Qwen3 model 83–86%, its own short think 45–52%, the same
generation 52%, the other generation 41–45%. So self-consistency of quick queries is no check here, and the cheap peer (59–70 tokens)
does what the own short think does (1.1–1.4k). It also bears on CV-1: its trained in-model gates keep 47–55% of wrong passing queries
on training questions by round 16–27, the untrained peer 25% on dev (PREREG_CV.md addendum 3, CV-P7, before any CV dev row). Prior
work: agreement-based cascades (2407.02348, 2509.21837) defer when cheaper models disagree; similar models share mistakes
(2502.04313); HO-X here used a much stronger second model. Pre-registered test on 1,338 fresh BIRD-train questions (66 databases,
none in dev), three Qwen models with all SQL-1 arms and Nemotron-3-Nano (another family) as a further peer, 3 seeds: PA1 a saving
against T→T, PA2 beats the default, PA3 the coincidence ordering, PA4 another family coincides less.

## 2026-10-29 22:2x UTC: SQL-FA (PREREG_SQL.md): the self-built library's precision causes what the fact does on SQL
Same library construction, only the admission rule changed (check, agreement with the short think, gold-right, gold-wrong), Qwen3-8B
and Qwen3-14B-AWQ, 3 seeds, 1,530 BIRD dev questions. Right minus wrong examples: non-thinking query +5.8 / +6.2, think +4.9 / +6.2
points (FA1 holds); think with right minus check-admitted examples +3.0 [+1.8, +4.3] / +3.9 [+2.7, +5.2] against +3.2 / +3.3 predicted
from SQL-F's bins (FA2: the difficulty-only alternative predicted 0). The composition model fixed from SQL-F predicts all 12 cells
within 2 points (mean error 0.67; thinks 0.23; FA3 12 / 12). The label-free agreement library (78–79% right) beats the check library
for thinking by +1.8 [+1.1, +2.6] pooled and removes the Qwen3 thinks' loss (+0.0, +0.5 vs no fact; FA4 holds), at 86–88% of the
no-fact thinks' tokens. Raw thinks: what transfers is the example's structure (a COUNT(*) pattern, MIN on a text column, an added
DISTINCT lose; an ORDER BY … LIMIT 1 or a column layout copied from a wrong example wins). Decision: "a fact the model builds itself is
only as good as the check that admits it" is now causal (PROPOSAL keeps it, as tested); the recipe's SQL library is admitted by
agreement with the short think (REPORT §5.11, PROJECT), not stated as a gain over no fact.

## 2026-10-29 22:5x UTC: SQL-PA (PREREG_SQL.md): a peer's quick query makes cheap first a saving against T→T on SQL, not better than the default
1,338 fresh BIRD-train questions, 3 seeds. Accepting a model's passing non-thinking query only when another Qwen generation's quick
query returns the same rows, else think-with-retry: not below T→T in any model (+1.6 [+0.7, +2.6], +1.0 [+0.1, +1.9], +0.5 [−0.2,
+1.3]) at 63–69% of its tokens (PA1 3 / 3; without the peer cheap first was 3.7–6.5 below T→T on dev). Against the no-label default
SB→T→T it is more accurate and cheaper in all three but significant in utility only for Qwen3-8B (PA2 1 / 3, refuted). A second
sample of the same model repeats 87–90% of its wrong answers (Qwen3), its own short think 60–63%, another model 52–62%; the
same-generation > other-generation ordering holds for Qwen3-8B (+10.4) but not Qwen3-14B-AWQ (+3.0 [−1.9, +8.1]; PA3 3 / 4,
refuted). All 6 shared wrong answers read are label or evidence noise (BIRD train, 2402.12243), so coincidence is overstated here.
Decision: reported as an option; SQL's default stays SB→T→T. Exploratory (post hoc): sending a disagreement to the default instead
beats SB→T→T in 3 / 3 models here (+0.9 to +1.7 utility at 64–70% of its tokens) and 2 / 3 on dev — pre-registered out of sample on
word problems and tool calls (HO-PA, stored rows). Nemotron's rows (PA4) still running.

## 2026-10-29 23:0x UTC: HO-PA (PREREG_SQL.md; offline on stored rows): a peer's cheap answer, then the default, pays on tool calls, not on word problems
Accept the model's passing cheap answer only when another Qwen generation's cheap answer is the same, else the no-label default
(SB→T→T). Tool calls (BFCL, 3,482 items, 3 models): more accurate and cheaper than the default for Qwen3-8B (+0.8 points, utility
+0.9 [+0.5, +1.3], 73% of its tokens) and Qwen3.5-9B (+1.9, +2.0 [+1.5, +2.5], 71%); Qwen3-14B-AWQ −0.3 (n.s.) at 77% (HO-PA2 2 / 3,
holds); against T→T 3 / 3. Word problems (476 items, 4 models): utility −0.7 to +0.1, tokens 101–105% of the default (HO-PA1 1 / 4,
HO-PA2 0 / 4): the two cheap programs cost 1–6k and pass and agree on too few hard items to pay for themselves (OptiBench alone:
87–92% of the default's tokens, same accuracy), and two models' wrong programs coincide 56–67% (tool calls 33–39%). A second sample
of the same Qwen model repeats 75–80% of its wrong answers on both types (Nemotron: 59%, as diverse as another model; HO-PA3 6 / 7).
Decision: tool calls' no-label default becomes N → peer agrees → answer, else SB→T→T; word problems unchanged; SQL keeps the peer
check as an option. Two analysis-script fixes (utility scale, the non-inferiority clause) were made after a first run, before deciding.

## 2026-10-29 23:3x UTC: SQL-PA4 (PREREG_SQL.md): another family is not a less correlated peer on SQL
Nemotron-3-Nano's quick queries on the 1,338 fresh questions share 49–55% of the Qwen models' wrong answers, against 52–59% for the
fixed Qwen peers (differences −4.0 to +0.7, none significant; PA4 0 / 3, refuted), and are right less often (45.1% vs 51.4–55.7%). As
the check it ties T→T at 68–73% of its tokens and the default in utility. On SQL the coincidence of two different models' wrong
answers sits around 50% whatever their family; the drop that matters is from the same model (75–90%) to any other (≈ 50%).

## 2026-10-30 02:3x UTC: SQL-DV (PREREG_SQL.md): a check's independence comes from another model of about the same accuracy, not from the same model seen differently
Quick answers only, BIRD dev (1,534) and BFCL (3,482), 3 seeds. Taking A's passing quick answer only when the check's quick answer
agrees, else SB→T→T: the model's own answer with a one-line plan loses to the fixed peer on tool calls (−1.6, −2.2, −0.1 utility;
DV3 0 / 3, refuted), and so does Llama-3.2-3B (−1.0, −0.3, −0.9; DV4 0 / 3); Llama-3.1-8B (another family, same size) ties it. Error
coincidence (independent seeds, SQL / tool calls): own resample 53–86%, shuffled schema / docs 51–71%, plan line 38–56%, other models
23–47%; within the small models Qwen3-4B shares 11–18 points more of a Qwen3 model's wrong answers than Llama-3.2-3B (DV5 4 / 4,
holds). DV1 (a shuffle does not decorrelate, < 15 points) held as pre-registered but is not credited: every run shares the per-item
sampling seed, so the shuffled view at A's seed reuses A's random draws (text identical 37–44% on SQL vs 31–38% at the next seed;
85–87% vs 78–79% on tool calls) — at independent seeds the shuffle removes 9–19 points (2 / 4, refuted). The plan view and the other
models show no such coupling, so SQL-PA / HO-PA stand. A check enters only through r = P(agrees | A right) and e = P(agrees | A
wrong): the linear (r, e) model from A's own rows predicts the 42 cascade gains within 0.66 points on average; the plan view accepts
too many wrong answers (e 26–44%), the 3B model too few right ones (r 44–67%). Decision: the peer check needs a second model of about
the same accuracy, from another family before a larger one of the same family; agreement checks must not reuse the generator's seed.

## 2026-10-30 02:3x UTC: SQL-AND (PREREG_SQL.md, offline): a second check from another family does not pay; a check's value lives on the items where the quick answer and the default differ
Accepting A's passing quick answer only when the peer and then a third model (Nemotron on SQL train, Llama-3.1-8B on tool calls) both
agree, else SB→T→T: against the single peer −0.93 / −0.41 / −0.85 utility on SQL train (0 / 3 better; AND2 refuted) and −0.24 / +0.59
/ −0.40 on tool calls (1 / 3; AND3 refuted); the independence-based prediction (+0.1 to +1.6) had the sign right in 1 / 6 (AND4
refuted), and the joint leak stays at 7–24%, far above the product of the two (AND1 1 / 6). Exact decomposition: accepting changes
accuracy only where A is right and the default wrong (2.8–6.6% of items: +1) or A wrong and the default right (7.1–14.0%: −1), so the
cascade's accuracy upside over the default is at most 3–7 points whatever the check. Every check agrees much less with A's right
answers where the default fails (34–64%) than where it succeeds (74–88%): agreement falls with difficulty for all checks together,
so stacking checks halves the useful agreement along with the leak. Decision: reported; the single peer remains the agreement
route's end. Leaks passing both checks are mostly output-shape conventions (3 of 6 read).

## 2026-10-30 04:2x UTC: CV-1 (PREREG_CV.md): trained for the cascade's value, the quick mode learns to defer everything
RL (LoRA, 94 rounds of 64 BIRD-train questions) on Qwen3-8B's non-thinking mode, rewarded with the cascade's value: on 1,530 dev
questions × 3 seeds CV and the gate-only control C2 both end exactly at T→T (59.2% at 1.92–1.93k vs 59.2% at 1.85k): ACCEPT is not in
the top 20 first tokens on any of 7,395 passing queries. CV-P1–P7 refuted (CV − SB→T→T −0.3 [−1.1, +0.4]; − C1 +1.1 [−0.6, +2.7];
the untrained peer gate − C2 +0.7 [−0.2, +1.5]). In training C2's gate went from accepting 90% of passing queries to 28% (88% right),
5% (100% right), then none. Theory: the gate's exact-expected-reward gradient is ±1 only on RW (query right, T→T wrong: 4.2%) and WR
(10.8%), so any gate pays only if a_RW / a_WR > π_WR / π_RW = 2.5; the peer reaches 3.2, the in-model gate kept right and wrong
passing queries at a ratio near 1.5. Once the gate defers everything, eq. (3) gives the generator zero gradient: CV's quick query
stays at 46.1% (base 46.0%; plain RL C1 50.6%), with no turn-1 DEFER — the learning-to-defer failure Mozannar & Sontag's surrogate
(2006.01862) avoids by training the classifier on every point. The deferred right queries where T→T fails are mostly convention cases
(the think's careful reading differs from the gold's literal one). Checkpoints r10–r90 are being evaluated (CV-P10 / P11).

## 2026-10-30 04:2x UTC: CV-P8 / P9 (PREREG_CV.md addendum 4, offline): plain RL's quick query with the peer check beats the SQL default
C1's quick query (plain RL) → Qwen3.5-9B's quick query returns the same rows → accept, else SB→T→T: 61.3% at 1.36k tokens vs the
default's 59.5% at 1.68k, utility +2.0 [+1.1, +2.9] (P8 holds), +1.4 [+0.7, +2.2] over the base query's peer cascade (P9 holds); the
peer at the next seed +1.9. Predicted beforehand from SQL-AND's decomposition with the base query's agreement rates: +2.24 (inside the
interval). The rates transfer (RW 54.0% vs 54.3%, WR 20.7% vs 18.4%); what changed is the strata: RL moved RW from 4.5% to 6.6% and
WR from 11.0% to 8.3% (200 question-seeds WR → RR). New RW items read: quoting columns with spaces, join paths, unambiguous columns —
the databases' conventions. First cascade to beat the default significantly on BIRD dev; claim changed (PROJECT, REPORT, PROPOSAL).

## 2026-10-30 04:4x UTC: CV-P10 / P11 (PREREG_CV.md addendum 4 (b)): the in-model gate never had a profitable region
C2's gate at checkpoints r10–r90 on dev: utility − T→T rises monotonically from −4.5 (r10, accepting 89% of passing queries) to
+0.04 (r70–r80, 4%) and never beats T→T (P10 holds, 0 / 10) or the peer gate. Wherever it accepts 11–89% it accepts RW (query
right, T→T wrong) only 1.10–1.30× as often as WR, against the 2.54 a gate needs; what it learns is the easy RR questions. The ratio
clears 2.54 only in the last 4–5% (5 RW vs 2–4 WR question-seeds of 4,590: P11 refuted 5 / 8, worth +0.04 points). The collapse is
the Bayes response throughout, not an optimizer artefact: no stopping point or KL term would keep a gain. Raw counts in results/cvck.txt.

## 2026-10-30 06:4x UTC: CV-P12 / P13 (PREREG_CV.md addendum 5): the cascade's gain survives the default trained the same way
SQL-1's short think and think of Qwen3-8B run with C1's adapter (trained in non-thinking mode): SB→T→T(C1) 60.3% at 1.63k, +0.9
[−0.1, +1.9] over the untrained default — the adapter carries little to thinking (T 58.8% vs 58.1%). The peer cascade still adds on
top: C1 → peer → SB→T→T(C1) 62.0% at 1.32k, +1.8 [+0.9, +2.7] over SB→T→T(C1) (P12 holds; predicted +1.9 from the strata), and CV-P8's
policy is non-inferior to it (+1.1 [−0.1, +2.4]; P13 holds). So the gain is the cascade's, not only the training's: training lands in
the quick path, and the peer check is what lets it pay. Best no-label SQL policy: +2.7 [+1.5, +4.0] over the untrained default.

## 2026-10-30 08:5x UTC: TC-RL (PREREG_TCRL.md): the trained quick answer with the peer check beats the default on tool calls too
CV-1's plain-RL loop on 6,000 single-turn ToolACE requests (BFCL's prompt format; reward = the calls equal the gold calls, or no call
where the gold makes none): BFCL quick calls +5.1 [+4.3, +6.0] (P1), C1tc → Qwen3.5-9B agrees → C1tc, else SB→T→T, 85.2% at 0.27k vs
the default's 83.9% at 0.38k, +1.35 [+0.97, +1.76] utility (P2), +0.50 [+0.26, +0.76] over the untrained peer cascade (P3); the
decomposition's +1.06 refuted. Raw rows: training taught abstention (live irrelevance 63.7 → 82.2%, irrelevance 76.9 → 86.0%, call
categories ±1.3; no call on 3.0% of call items vs 0.8%). The peer calls on 41% of irrelevance items, so it agrees with 16.5% of the
new right abstentions (43.7% on the base's old RW; SQL 48.4% vs 58.0%): correlated errors, not the strata, set the agreement. Exact
ceiling: with a fixed peer the cascade gains at most P(peer right, default wrong) = 4.60 (BFCL) / 6.78 (BIRD); reached 1.30 / 1.83.
Agreement is conditionally independent given the item (other-seed peer within 0.1 in 16 / 16 stored pairs) → the gain is bilinear in
the two models' answer distributions; training N helps with each of 5 peers on BFCL and 4 on BIRD (exploratory). In sample only:
accepting no-call answers without the peer +2.36 vs +1.36. Next (pre-registered): Qwen3-4B with the same recipe, and the 2×2 of
trained / untrained N and peer on both tasks (does training both add a cross term?).

## 2026-10-30 10:3x UTC: TC-RL addendum 1: the recipe holds on Qwen3-4B; a trained peer adds as much, without a cross term
Qwen3-4B, same loop on the same 6,000 ToolACE requests: BFCL quick calls 73.0 → 82.0% (+9.0 [+7.7, +10.3]), cascade with Qwen3.5-9B −
its own SB→T→T +0.94 [+0.57, +1.33], − the base 4B's cascade +1.16 [+0.80, +1.56] (P4–P6 hold). 2×2 with Qwen3-8B's default
(83.9%): N q8b / q8btcc1 × peer q4b / q4btcc1 = +0.18 / +1.62 / +1.19 / +2.60 [+1.90, +3.33]; interaction −0.03 [−0.54, +0.49] (P7
refuted), both-trained − (q8btcc1, Qwen3.5-9B) +1.25 [+0.61, +1.86] (P8 holds), independence within 0.09 in every cell (theory row
holds). No-call bypass on the 4B +0.14 [−0.50, +0.78] (P9 refuted; 9.8% of its 1,080 abstentions per seed are wrong, 8B 5.9%).
Cross term by answer class (bilinear, 3-seed distributions): +1.17 shared new right abstention / default wrong, −0.61 shared new wrong
abstention / default right, −0.82 shared base wrong call removed by either training alone, +0.33 rest. Best response to a fixed peer:
+3.70 (Qwen3.5-9B) / +6.90 (C1tc-4B) vs plain RL's +1.37 / +2.66. Next (addendum 2, pre-registered): train Qwen3-8B with the
cascade's own reward P_X(y|i)(r(y) − r_D(i)) against each fixed peer.

## 2026-10-30 10:4x UTC: CV addenda 6 / 7 (PREREG_CV.md): SQL recipe holds on Qwen3-4B; cascade-weighted reward loses; trained peer sub-additive
C1 on Qwen3-4B → Qwen3.5-9B → its own SB→T→T (57.4%): 59.0% at 1.43k, +1.80 [+0.92, +2.70] (P14), − base 4B cascade +1.11 [+0.44,
+1.76] (P15), strata prediction +2.35 inside (P14 theory). C1w (× 1.83 / × 0.50 by the base T→T outcome) − C1: −0.44 [−0.93, −0.00]
(P16 refuted), RW share +0.11 [−0.41, +0.68] (P17 refuted), WR share +1.33 [+0.52, +2.09]; quick right 49.3% vs C1 50.6%; raw rows:
C1w lost C1's conventions on easy questions (unqualified columns in joins → "ambiguous column", quoted names dropped). Trained-peer 2×2
(Qwen3-8B default 59.5%): +(−0.19) / +1.29 / +1.35 / +2.07 (N base/C1 × peer 4B base/C1-4B); interaction −0.77 [−1.52, −0.07] (P18
refuted), C1 with C1-4B − with Qwen3.5-9B +0.08 [−0.86, +0.93] (P19 refuted), independence within 0.12. Cross term −1.52 (shared base
wrong query removed by either training) + 0.61 (shared new right query, default wrong) + 0.08. Consequence for TC-RL addendum 2: an
arm adding the cascade reward to plain RL's (P13, peer C1tc-4B) was pre-registered before any training round.

## 2026-10-30 13:5x UTC: TC-RL addenda 2 / 3: the cascade's own reward loses to plain RL, on BFCL and on the training distribution; it helps on calls and loses abstention
Qwen3-8B trained on the 6,000 ToolACE requests with the cascade's exact reward c·P_X(y|i)(r − r_D + 0.005 kd) against a fixed peer
(B35: Qwen3.5-9B, c 9.39; B4t: C1tc-4B, c 8.06) or with r + w (P4t, C1tc-4B). Against C1tc with the same peer, BFCL: −0.43 [−0.67,
−0.20] / −0.63 [−1.08, −0.19] / −0.26 [−0.61, +0.11] (P10, P11, P13 refuted); 3,549 held-out ToolACE requests (analyze_tcho.py, 4 × 4
samples, unbiased product estimator): −0.37 [−0.66, −0.10] / −0.83 [−1.27, −0.42] / −0.45 [−0.79, −0.16] (P14–P16 refuted). Split by
the gold answer: on call requests every arm gains (held-out +0.20 / +0.22 / +0.26, BFCL +0.12 / +0.61 / +0.57); on no-call requests
every arm loses (held-out −0.57 / −1.05 / −0.71, BFCL −0.55 / −1.24 / −0.84), because plain RL learned to abstain (held-out no-call
right 46 → 71%; BFCL irrelevance abstention 66 → 83%) and these arms did not (45–57%; 63–75%). Cause: abstention is one behaviour learned
across requests, so its signal is the sum of its reward; the cascade's sum is +0.05 points per request with Qwen3.5-9B (the peer never
abstains) and +2.14 − 1.14 with C1tc-4B (right abstentions where the default fails, minus the peer's wrong abstentions where the default
is right), vs plain RL's 13.2. With SQL's C1w this makes two tasks where weighting the reward by the cascade's value loses to plain
correctness. The per-request cascade value is the right weight for what is learned request by request (which call), not for shared
behaviours. Next: the cascade term only within the answer class (calls on tool calls; every query on SQL, which has no abstention).

## 2026-10-30 22:4x UTC: SHARP (PREREG_SHARP.md): plain RL's gain is on answers the base never gives in 16 samples, not a sharpening

Base Qwen3-8B's quick answer at 16 seeds (BIRD dev, BFCL, the four held-out word-problem sets; `analyze_sharp.py 16`). SH-P1 refuted
(11.7% / 6.4% of the trained models' right samples are on items no base sample answers right; threshold 5%); SH-P2 holds by its rule
(trained − base fully sharpened onto 16 samples: SQL +0.52 [−0.20, +1.26], tool calls +0.16 [−0.07, +0.41]). The split by item
(added after the run) shows the pre-registered reading of that branch was wrong: all of training's cascade gain is on the base-never
items (SQL +1.76 [+1.19, +2.37], tool calls +0.49 [+0.33, +0.67]; new right answers the peer confirms, fewer agreed wrong ones), none on
the covered ones (−0.35 [−0.83, +0.11], +0.01 [−0.16, +0.18]; the trained model is not more consistent there, SQL 87.0 → 84.6%).
Sharpening would gain +0.89 / +0.34 on exactly those covered items, so the two are complementary and sharp_16 is no pre-training bound.
Word problems: base pass@1/16 30.6 / 52.3%; base-never items where the default is right 14.3%; the modal quick answer of 16 (offline,
one sample's tokens) is worth +1.15 [+0.38, +2.05] in the cascade and +1.16 [+0.02, +2.41] over SB→T→T, against −0.01 / −0.06 on SQL /
tool calls, whose samples are near their mode. Next: GREEDY (addendum; q8bg / q35g at T 0, submitted) and TD (the thinking mode's
programs vs RFT, data generating); SH-P3 note for WP-RL written before its rows.

## 2026-10-31 00:2x UTC: GREEDY (PREREG_SHARP.md addendum): greedy decoding is not the modal answer; the cheap path still saves nothing on word problems
Qwen3-8B's quick program at T 0 (q8bg; Qwen3.5-9B's as the peer, q35g), the four held-out sets, 3 seeds. Quick right +2.03 [−0.14,
+4.27] over sampled (GR-P1 refuted; the 16-sample mode gives +12.3), greedy N → peer → SB→T→T − SB→T→T +0.25 [−0.54, +1.01] (GR-P2
refuted), − the sampled-N cascade +0.24 [−0.30, +0.80] (GR-P3 refuted); both greedy +0.45 [−0.49, +1.38]. Greedy's value is the
16-sample modal value on 57% of problems and right on 72% of those whose mode is right: the most likely token path reaches the modal
value only half the time when programs differ. Greedy is not deterministic in vLLM bf16 (same program at all three seeds on 165 / 476;
2506.09501) and repeats (+27% tokens, 50 / 1,428 at the 8,192 cap). Offline, the modal value of k samples at k × the tokens loses
(−0.96 at k 5, −2.03 at k 8). Decision as registered: greedy is not the mode; word problems keep SB→T→T. Since the default's thinking is
6.5–7 utility points of tokens on the hard sets (the cheap programs 1.4k), CONT (PREREG_CONT.md, pre-registered 10-30 23:5x) tests the
free check inside the think: cross-fitted early-exit points, and continuing vs restarting after a failed cut (theory: continuing pays
only if a failed 2k check lowers the same think's chance of ending right by less than 1 point).

## 2026-10-31 04:1x UTC: TD (PREREG_TD.md): the thinking mode's programs expand the quick mode's coverage a little and weaken its check; its own right programs (RFT) are the better target

Purpose: on word problems the cheap path saves nothing because Qwen3-8B's quick program is rarely right; TD asked whether training
the quick mode on the thinking mode's right programs (2,000 OptMATH-Train problems, 1,281 examples) reaches problems it never solves,
against the same number of its own right quick programs (rft). Held-out formx, seeds 1–3, the HO-PA cascade (N → check → Qwen3.5-9B
agrees → N, else SB→T→T). TD-P1 holds: on the 227 problems no base sample of 16 answers, td's quick right − rft's +1.47 [+0.59,
+2.50] points (2.1% vs 0.6%). P2–P4 refuted: td − rft quick right −6.79 [−9.45, −4.20]; td cascade − SB→T→T −0.41 [−1.12, +0.31];
td cascade − rft cascade −1.28 [−2.16, −0.41]. rft cascade − SB→T→T +0.87 [−0.08, +1.86], all of it on the problems the base covers
(+1.54 [+0.65, +2.47]; base-never −0.67, the cheap path's cost, the same for every arm): on word problems training gains by
sharpening, unlike plain RL on SQL / tool calls (SHARP). Mechanism from the raw programs: td's programs pass more (916 vs 801 base /
890 rft of 1,428) and are right less when they pass (44.1% vs 53.3% / 56.2%); the training set's thinking programs use CP-SAT and
GLOP, and the td model writes GLOP 212 times (base 52, rft 9), 74 with integer variables that GLOP relaxes — wrong values that pass
the check. The quick mode copies the think's solver choice without the reasoning behind it. The training step stays on the model's
own checked quick programs. Next: WP-RL (on-policy RL, the same problems ×2) lands ~06 UTC; CONT and its agreement-exit addendum.

## 2026-10-31 05:3x UTC: CONT (PREREG_CONT.md, with addendum A): the free check inside the think does not pay on word problems — its precision, not its placement, is the limit
Purpose: on word problems the default's thinks (8–14k tokens) are the cost; CONT asked whether checking a program forced every 1,000
thinking tokens lets the think stop early, whether a failed 2k cut should continue instead of restarting, and (addendum A) whether
agreement with answers already paid for is a better stop signal. Qwen3-8B, 476 problems × 3 seeds, one think per problem and seed
with the program forced at every 1k and at the end. All five CT predictions and CA-P1..P3 are not shown: RD − R0 +0.39 [−0.48,
+1.29]; C0 − R0 +0.26 [−0.23, +0.77] (the independence theory predicted +0.37); D (fresh − same end right after a failed cut) +1.29
[−2.15, +4.72] points, too wide to place against the break-even of 1; CD − stored SB→T→T +1.22 [−0.98, +3.44]; convergence exits
−0.39; the peer cascade with agreement exits +1.22 / +1.21 over the default / the peer cascade (n.s., more accurate: 55.8% at 12.9k
tokens). CA-P4 holds: a passing forced program that agrees with the peer's quick program is right 76.7% of the time, with N's 71.9%,
with the same think's previous program 66.2%, with nothing 25.2% (+10.6 [+6.9, +14.3] peer − same think) — the order the
independence account predicted; a think's own probes converge on its formulation, right or wrong (against Dynasor-CoT / Answer
Convergence on math). Hazard: forced programs pass 60–63% of the time from 1k to 4k tokens and are right 64–65% when they pass,
later ones less (37–40% at 13–15k, the hard problems' thinks), the end program 69.7%. The oracle exit (first right program of the
think) is +5.8 above R0, the perfect cheap-path check +2.3–2.6: every label-free signal recovers at most a fifth. Decision: the default
is unchanged; no CONT run on SQL / contest code. Next (pre-registered, PREREG_VER.md): the check itself — Qwen3-8B fine-tuned on
10,821 passing OptMATH-Train programs (labels in training only) to say whether a printed value is right, used as the gate at every step
of the cascade. Break-evens computed from stored rows: gating the cut think's program pays if it rejects wrong programs 1.34× as
often as right ones; gating the cheap program needs 2.17× and must repay the cheap program's cost; ceilings +4.4 / +2.6 (both +5.6).

## 2026-10-31 06:3x UTC: WP-RL (PREREG_WPRL.md) and SH-P3: RL makes the quick program better on word problems but not the cascade — the peer check is at its break-even
Purpose: the trained-cheap-path recipe (plain RL on the quick answer + another model's agreement + the default) beats the default on
SQL and tool calls; WP-RL tested it on the project's main task family. Qwen3-8B, GRPO on 4,000 OptMATH-Train problems (63 rounds),
held-out formx seeds 1–3. WP-P1 holds: quick right +4.69 [+2.66, +6.79] points (30.1 → 34.8%; OptiBench +9.1, OptMATH 0). WP-P2 /
P3 not shown: cascade − SB→T→T +0.59 [−0.32, +1.55], − base cascade +0.58 [−0.14, +1.29]. Mechanism: the peer agrees with 77.8% of
the trained N's right passing programs and 29.9% of its wrong ones (base 77.0 / 30.7%): training adds right programs (427 → 495) but
not discrimination. From stored rows, accepting a passing quick program gains +10.0 utility when right and loses −24.8 when wrong, so
a check needs > 2.17 right accepts per wrong one and must repay its own tokens; the peer sits at 2.6 : 1 and costs ~1.7k tokens per
passing program. SH-P3 holds both ways: 1.6% of trained right samples are on base-never problems, and the trained cascade is −2.47
[−3.62, −1.49] below the base sharpened onto 16 samples — on word problems RL sharpens (gain +1.13 on covered problems vs base +0.67;
base-never −0.54 vs −0.66), unlike SQL / tool calls where it added answers. WP-RL ≈ RFT on 2,000 problems (+0.87 [−0.08, +1.86]).
Decision: the recipe on word problems stays training-free; the limit is the check (VER running), and RF-P3 (RFT-4k vs this run)
lands with td_rft4k.

## 2026-10-31 07:3x UTC: one account of where the peer check pays (offline accounting, `poc/analyze_breakeven.py`, results/breakeven.txt)
Purpose: the peer cascade beats the default on tool calls (2 / 3 models), helps on SQL and saves nothing on word problems; the
critique's open point is that the project is a collection without one law. Exact decomposition of cascade − SB→T→T per task × model
(stored rows; problem-seed weighted; it reproduces HO-PA's tool-call cells: +0.85 / −0.35 / +1.99 vs +0.9 / −0.3 / +2.0): accepting a
right passing quick answer instead of running the default gains G, a wrong one loses L, so the accepted answers pay only if the check's
TPR / FPR (share of right vs wrong passing answers it lets through) exceeds r* = n_W·L / (n_R·G); then the check's and the quick
answer's own tokens are paid. Word problems: r* 2.17 / 2.57 (Qwen3-8B / 14B), peer ratio 2.5 / 2.7, margin +0.7 before 0.6–0.7
points of program tokens → +0.0. Tool calls: r* 2.0 / 4.9 / 2.1, peer ratio 3.8 / 4.0 / 4.6, tokens ≈ 0.03 → +0.85 / −0.35 / +1.99
(Qwen3-14B is the one cell whose ratio is below its break-even: its default is right so often that a wrong accept costs 59 points).
SQL: r* 1.0–1.6 on BIRD train and 1.3–2.3 on dev (the default is often wrong too, so a wrong accept costs only 19–31), peer ratio 2.0–3.2
→ +0.6 to +1.7. The peer's ratio is 2–4.6 everywhere; what differs between tasks is the break-even (how reliable and how expensive the
default is) and the cost of the cheap answers. Consequence for the method: on word problems a check must exceed ~2.2–2.6 at a cost
well under 0.6 points — the target VER's trained verifier (one generated token) is tested against. Not a test; an accounting identity
with the break-even made explicit.

## 2026-10-31 08:4x UTC: RF (PREREG_TD.md addendum RF): one round of RFT on 4,000 problems lands where RL and RFT on 2,000 did — three trainings, one check
Purpose: decide the recipe's training step on word problems (does one round of RFT do what 63 rounds of RL do, and does the cascade
then beat the default?). Qwen3-8B, RFT on the first right of 8 quick programs for each of WP-RL's 4,000 OptMATH-Train problems
(2,534 examples), formx seeds 1–3 on the 476 held-out problems. RF-P1 not shown: cascade − SB→T→T +0.61 [−0.34, +1.55]. RF-P2
refuted: − RFT on 2,000 −0.26 [−0.84, +0.28] (data plateau). RF-P3 not shown: − WP-RL +0.02 [−0.62, +0.65] (margin −0.5). Quick
right 35.3 / 35.3 / 34.8% for RFT-2k / RFT-4k / RL (base 30.1%), right | passes 56–57%. The break-even accounting explains why all
three land within 0.3: each lowers r* (2.17 → 1.94 / 2.02 / 1.82) because more passing programs are right, but the peer lets through
77–79% of right and 30–31% of wrong passing programs whichever N it checks (ratio 2.5 → 2.6), and its 0.3 + the quick program's 0.4
points of tokens take half the accepted gain (+1.3–1.6). Decision: the word-problem claim does not change; RFT does not replace RL by
the rule, though nothing favours RL (+0.02); the recipe on word problems stays training-free and the check is the lever (VER, scoring
now).

## 2026-10-31 08:5x UTC: VER (PREREG_VER.md): a verifier trained with labels is near perfect in distribution and does not transfer; what a check needs is discrimination where the default and the cheap answer disagree
Purpose: the limit on word problems is the check (WP-RL, RF, CONT); VER trained one (Qwen3-8B + LoRA, 10,821 labelled OptMATH-Train
programs, one generated token per check) as the gate of the cheap program and of the default's think programs. Train-dev AUC 0.987
(untrained 0.875); test AUC on the four held-out sets 0.728 (untrained 0.702; VER-P4 +0.026 [−0.004, +0.056], refuted). Every gate
loses to the default: VD −0.89 [−2.12, +0.27], VN −0.60 [−1.95, +0.75], VND −1.18 [−2.98, +0.50]; trained − untrained VND +0.74 n.s.
(P1–P5 refuted). Mechanism, in XPEER's strata: at its threshold the verifier accepts 55.6% of Qwen3-8B's passing programs that only
N gets right and 28.3% of those only the default gets right (ratio 2.0, below the 2.8 that stratum sizes require); Qwen3.5-9B as the
peer 44.4 / 12.3% (3.6), gpt-oss-20b 63.9 / 4.7% (13.6). Its accepted programs are as often right as the peer's (72.3%), but its false
accepts fall on problems thinking solves (−96 utility each), the peer's on problems the default fails too. Decision: the verifier line
on word problems stops (reported with CV-1: neither RL nor supervised labels teach a transferable check here); the open check is a
model from another family (XPEER).

## 2026-10-31 10:1x UTC: XPEER addendum B pre-registered: the peer checks the short think's program too (exploratory +2.3 for Qwen3-8B; fresh test on the running lanes)
Purpose: VER showed the largest ceiling on word problems is gating the default's own short-think program (+4.4 with labels), and its
trained verifier failed because its false accepts fall where thinking is right; gpt-oss-20b's agreement is lowest exactly there. PND =
N → gpt-oss-20b prints the same value → N; else SB passes and the peer agrees → SB; else T→T (the peer's quick program paid once).
Exploratory on the 476 stored problems × 3 seeds (`poc/analyze_xpeer.py --gate`, post hoc): PND − D +2.31 [+0.88, +3.74] for
Qwen3-8B (56.7% @ 12.6k vs 53.2% @ 10.0k; − T→T +1.95 [+1.00, +2.98]), +1.67 [+0.01, +3.26] for Qwen3-14B-AWQ, −1.27 / −1.16 (n.s.)
for Qwen3.5-9B / Nemotron, whose full think is not better than their short think on the problems the short think passes (stratified
account: gating SB pays only when (SB wrong, T→T right) outweighs (SB right, T→T wrong), here 4.6 vs 2.9% and 3.6 vs 4.3% of
problem-seeds). PND is the most accurate policy in all four models. With the Qwen peer it does not pay (+0.55 / +0.39). Pre-registered
as XP-P8..P11 (Qwen3-8B / Qwen3-14B-AWQ on OptiBench's other 403 problems and MAMO; power 0.83 / 0.99 for Qwen3-8B if the exploratory
effect is real, 0.30 / 0.56 if half) on the rows the XPEER lanes are generating, before any fresh outcome was read. Next: the lanes land
(OptiBench ~13–14 UTC, MAMO later); decide XP-P3..P11.

## 2026-10-31 10:1x UTC: XPEER addendum C pre-registered: is a peer from another lab the better check on SQL too? (and addendum B's scope on SQL)
Purpose: if gpt-oss-20b's low agreement with costly wrong answers is a property of its lineage, it should hold on SQL, where the peer
cascade already pays with a Qwen peer; then the recipe's check is one rule across tasks. Stored rows say the opposite so far: Nemotron
(another lab) is a worse SQL peer than Qwen3.5-9B (−1.44 [−2.01, −0.90], Qwen3-8B as N, dev + fresh pooled). The stratified account
predicts +1.6 over the Qwen peer if gpt-oss-20b agrees on SQL as on word problems, −1.4 with Nemotron's rates (realised −1.44).
XC-P1..P3: per N (Qwen3-8B, Qwen3-14B-AWQ, Qwen3.5-9B), gpt-oss-20b − the Qwen peer > 0 over 2,868 questions (power ≈ 0.9 for +1.0).
Jobs xsql_s1–3 (gpt-oss-20b low effort, quick query only, dev + SQL-PA's fresh questions). Scope note for addendum B (offline, stored
SQL rows): gating the short think's query with the peer adds nothing on SQL (PND − PEER −0.93 to +0.36), where the full think is not
better than the short think — the condition the stratified account gives. Next: the three XPEER fresh tests land (OptiBench ~13–14 UTC).

## 2026-10-31 10:4x UTC: XPEER addendum C (PREREG_XPEER.md): gpt-oss-20b is not the better peer on SQL — a peer's value is pair- and task-specific
Purpose: test whether "a cheap model from another lab is the better check" holds beyond word problems, so the recipe could name its
peer by lineage. gpt-oss-20b (low effort, ~120 tokens per query) on BIRD dev + 1,338 fresh BIRD-train questions, 3 seeds, as the peer
of Qwen3-8B / Qwen3-14B-AWQ / Qwen3.5-9B. Against the Qwen peer (pooled 2,868 questions): −1.09 [−1.71, −0.51], −0.51 [−1.06, +0.04],
+0.34 [−0.20, +0.84]: XC-P1..P3 refuted (0 / 3). gpt-oss-20b is the most accurate quick SQL model (54.1% vs 49.5% / 46.6%) and the worst
check for Qwen3-8B: it confirms 23.1% of Qwen3-8B's wrong queries where thinking is right (Qwen3.5-9B 17.1%) and 44.6% of its right
queries where thinking fails (54.2%). The ratio of these two decisive strata orders the peers correctly in all three cells (XC-P4 holds
2 / 3 on the one-sided part); accuracy and lineage do not. Raw: shared wrong queries are shared conventions (rounding a percentage,
dropping the year, a boolean for Yes/No). Grading fix: 13–21 fresh questions per seed had lost their gold to timeouts under load; re-graded
before the decision (no verdict changed). Decision: the Qwen peer stays on SQL; no tool-call run. Next: the word-problem fresh tests
(XP-P3..P11) when the lanes land.

## 2026-10-31 10:4x UTC: AL (PREREG_AL.md): labelling only where the candidates' answers differ — the k / p account holds, the pre-registered ratio does not
Purpose: XPEER says the peer must be chosen per model pair and task, and random-label pilots are too noisy for that (PX: 30 labels lose
1.2–2.0 to selection noise). On an exact-graded task equal answers are equally right, so accuracy differences live only on the
problems where the candidates' answers differ (share p, known without labels after the arms run on an unlabelled pool); k labels there
are worth k / p random ones (theory; 0 of 545,442 equal-answer pairs differ in correctness). Offline on stored rows, split-half (pool =
half a cell, scored on the other half), k = 30: word problems, peer menu (16 cells): targeted 0.91 vs random 1.08 (13 / 16 cells),
always D 2.00; SQL peer menu (6 cells): 0.52 vs 0.69 (6 / 6). AL-P1 / P2 refuted on their ratio (0.84 / 0.76 against ≤ 0.75): the
split-half regret has a floor (0.90 on word cells at k = 100, set by choosing from half a cell), which targeting reaches at k = 30;
on SQL 30 targeted labels beat 100 random ones (0.52 vs 0.57). In-sample (PX's scoring) 0.08 vs 0.45. AL-P3 (TG < always D) holds but
the menu was chosen on these cells. Decision: not adopted on these cells; the clean test is pre-registered on the four fresh XPEER
cells (AL-P5..P7: targeted-30 ≤ random-100 and < always D), decided when the lanes land.

## 2026-10-31 12:0x UTC: around the peer (stored rows, exploratory and post hoc): five variants checked before spending GPUs; none has room
Purpose: XPEER's word-problem cascade (Qwen3-8B → gpt-oss-20b agrees → N, PND) is decided on fresh rows soon; before running any
variant of it on GPUs, each variant's ceiling or exploratory effect was read off stored rows (all post hoc, none pre-registered).
(1) Agreement exits inside the think anchored on gpt-oss-20b (CONT-A's PRA, `analyze_conta.py q8b --peer oss20`, 376 problems: OptMATH
has no gpt-oss think rows): passing forced programs that agree with it are right 85.8% (Qwen3.5-9B anchor 76.7%), but PRA − D +1.66
[−0.59, +4.05] and − the gpt-oss peer cascade +0.45 [−1.59, +2.71]: exits add nothing beyond the cascade. (2) A stronger peer: gpt-oss-20b's
medium think cut at 2k (1.98k tokens per call vs 0.57k at low effort) gives the same PND accuracy (Qwen3-8B 64.1 vs 63.7%, 376
problems; PND − D +3.62 vs +3.58; Qwen3-14B-AWQ +2.32 vs +2.81): the cheap answer suffices — the peer pays by being independent where
the default is right, not by being accurate. (3) A second peer (Qwen3.5-9B) asked only when gpt-oss-20b rejects the short think's
program: +0.10 to +0.62 over PND in four models. (4) The trained quick model with gpt-oss-20b as the peer: cascade − D +1.70 (RFT-4k)
/ +1.47 (WP-RL) vs +1.20 untrained; trained − untrained +0.50 [−0.10, +1.14] / +0.27; inside PND +2.74 / +2.47 vs +2.31: training
adds about half a point, within noise. (5) Contest code (LC-1 rows, four models): a perfect check of the cheap program (N→T gated on
the hidden tests) ends at utility 43.8 / 49.4 / 41.5 / 60.3 against the check-matched think's 42.5 / 48.6 / 35.3 / 60.9 (Qwen3.5-9B's
plain N→T already 40.5): no peer check can lift cheap first more than about one point above T→T on LiveCodeBench at λ = 0.5, so no
differential-testing run. Decision: no GPU run for any variant; the word-problem design stays PND with gpt-oss-20b's low-effort
answer, decided by XP-P3..P11. The free GPUs go to a new setting for the claim "check every step": multi-turn function calling
(BFCL v4 multi-turn, where each step's calls run in an environment that reports errors), harness `poc/prep_mt.py`, `poc/run_mt.py`,
`poc/grade_mt.py` (decoder identical to BFCL's on all 734 ground-truth turns; the ground truth replayed passes BFCL's checker 200 / 200);
smoke job 1287665 (Qwen3-14B-AWQ, 10 items, arms N / E / F / T) before the pre-registration.

## 2026-10-31 12:3x UTC: XPEER fresh OptiBench (PREREG_XPEER.md, part 2): the gpt-oss-20b peer pays for Qwen3-8B on 403 new problems (+0.94), not for Qwen3-14B-AWQ; PND is not shown
Purpose: decide out of sample whether a cheap answer from another family makes cheap first pay on word problems (the claim says it
saves nothing there). OptiBench's other 403 problems, thinks run fresh (jobs 1287120–1287125). Qwen3-8B → gpt-oss-20b agrees → N, else
SB→T→T: +0.94 [+0.19, +1.75] utility over the default (XP-P3 holds; predicted +1.89); Qwen3-14B-AWQ +0.48 [−0.31, +1.29] (XP-P4 not
shown); the Qwen peer +0.53 / +0.68 (n.s.). PND (the peer also gates the short think) +0.77 [−0.38, +1.95] / +0.51 (XP-P8 / P10 not
shown → PND not adopted). The set is easy (default 72% right), the decisive strata small (32 / 70 of 1,209 problem-seeds), and about a third of
the gain is tokens on problems both get right (gpt-oss-20b agrees on 92.8% of them, the Qwen peer 85.8%). XP-P5 refuted (2 / 4 and
3 / 4 cells). Raw: the wrong programs gpt-oss-20b confirms share Qwen3-8B's reading of the statement (a dropped 120-hour total; "40%
of the transportation" as a share of vehicles). Next: MAMO (XP-P6 decides the Qwen3-8B default), AL-P5..P7 with the MAMO cells.

## 2026-10-31 15:1x UTC: MT, exploratory: another model's end state sees the silent failures of an agent turn; the calls do not, and the same model mostly does not
Purpose: the free check of an agent loop (an error, or no progress) sees most failures, but not the silent ones. On Qwen3-8B's
finished N arm, 85% of wrong item-seeds show a visible failure, and the WS stratum is 12.2% of item-seeds. Reading them, the silent
failures are semantic: a wrong stock symbol, a tag without its "#", a skipped last call. Free signals in the results do not separate
them from silent successes:
- a "false" or "not found" status: 11 of 220 WS against 10 of 115 RS;
- a turn that ends in "[]": 62 of 220 against 30 of 115.

The project's word-problem mechanism is a peer whose answer agrees on the value, not on the program text. The agent-turn analogue is
a peer rollout of the same turn whose environment ends in the same state.

**Test, offline, on stored N rows** (`poc/mt_peer0.py`, `results/mt_peer0.txt`). At turn 0 every trajectory of an item starts from the
same conversation and state, so one model's three seeds, and the other models' rollouts, are independent rollouts of that turn. Turn
correctness is BFCL's per-turn check.

Share of silent turns the peer flags (disagrees with), at turn 0:

| N model | Peer | Agreement on | Silent right turns flagged | Silent wrong turns flagged |
|---|---|---|---|---|
| Qwen3-8B (600 items) | another seed | calls | 11.3% | 30.6% |
| Qwen3-8B (600 items) | another seed | end state | 2.3% | 19.2% |
| Qwen3-8B (139 items) | another seed | end state | 1.2% | 22.0% |
| Qwen3-8B (139 items) | Qwen3.5-9B | end state | 2.4% | 51.2% |
| Qwen3-8B (139 items) | Qwen3.5-9B | calls | 52.1% | 100% |
| Qwen3-14B-AWQ (353 items) | another seed | end state | 8.3% | 46.8% |
| Qwen3-14B-AWQ (353 items) | Qwen3-8B | end state | 6.1% | 72.2% |
| Qwen3-14B-AWQ (139 items) | Qwen3.5-9B | end state | 2.1% | 61.4% |
| Qwen3.5-9B (139 items) | another seed | end state | 5.2% | 43.9% |
| Qwen3.5-9B (139 items) | Qwen3-8B | end state | 13.2% | 61.4% |
| Qwen3-8B (353 items) | Qwen3-14B-AWQ | end state | 23.6% | 49.2% |
| Qwen3.5-9B (139 items) | Qwen3-14B-AWQ | end state | 22.4% | 59.6% |

What the table shows:
- **End state, not calls.** Models write the same work with different calls, so call agreement flags half of the right turns across
  models.
- **Another model, not another seed.** Another model shares fewer of the silent errors. Across models it flags 1.5–2.6 times as many
  silent wrong turns as a second seed of the same model.
- **A weak peer pays in false flags.** Qwen3-14B-AWQ is right on 41% of turn 0 in non-thinking mode, against 61% for Qwen3-8B on the
  same items. As a peer it disagrees with 22–24% of right turns.

This is the word-problem account again: the peer's value is the cheap model's errors it does not share, and its cost is its own
errors. The account now holds on agent turns with the end state as the value.

**Caveats.**
- Turn 0 only.
- The cross-model rows are partial (Qwen3-14B-AWQ 353 items and Qwen3.5-9B 139, mostly multi_turn_base).
- Whether thinking repairs the flagged turns is not measured yet. It comes from the T arm, when MT finishes.
- A turn-level peer needs a sandbox: the peer's turn and a redo must run on a copy of the environment. BFCL allows this; an agent with
  real side effects needs a dry run.

**Next.** When MT finishes, measure the rescue rate of thinking on flagged turns from the T arm, derived on Qwen3-8B. Then
pre-register an arm that redoes a turn with thinking when another model's sandboxed rollout ends in a different state, with
predictions from the stratified account, held out on the other two models.

## 2026-10-31 16:4x UTC: XPEER addendum CAL (pre-registered): the cascade predictions overshoot because the peer's false confirmations are a property of the model pair
Why: every out-of-sample prediction of the peer cascade overshot by 0.7–1.9 utility, so no predicted number in the report could be
taken at face value (review point 4). Test (200 half-splits of the 476 stored word problems; choose the peer and calibrate on one half,
predict and measure on the other): the winner's curse on the chosen peer's gain is +0.32 (P1 ≥ 0.4 refuted); without selection the
prediction transfers to Qwen3-14B-AWQ / Nemotron / Qwen3-8B within 0.3 but overshoots Qwen3.5-9B by +1.60 (P2 holds 3 / 4); selection
adds +0.48 / +0.82 / +0.00 (P3 refuted 2 / 3). The split-sample errors reproduce the overshoots seen earlier (+0.75 vs +0.67, +0.69 vs
+0.69, +1.60 vs +1.85). Where: only the stratum where N is wrong and the default right fails to transfer; gpt-oss-20b confirms 4.7% of
those programs for the calibration N (Qwen3-8B, 5 of 106) but 10.9% / 5.6% / 27.9% for Qwen3-14B-AWQ / Nemotron / Qwen3.5-9B. The
false-confirmation rate belongs to the pair (shared readings), and the selected pair is a low draw. Decision: choose and calibrate on
separate halves from now on; predictions from another model's calibration are not evidence (the account stays an exact decomposition of
measured gains); no per-pair predictor, since its stratum is too small for a 30-label pilot. Goal link: this fixes how the report states
any "predicted" cascade gain.

## 2026-10-31 16:4x UTC: MT, exploratory (turn-0 counterfactual): thinking on a turn another model disagrees with does not beat thinking at every turn's first step
Why: the end-state peer flags half of an agent turn's silent failures (entry 15:1x); before building a two-server arm, does thinking on
the flagged turns pay? At turn 0 every arm starts from the same state, so F's and T's own turn 0 (same seed) is the counterfactual of
"redo the turn with thinking" (`poc/mt_peer0.py <N> <peer> --rescue`; Qwen3-8B as N; F / T rows still partial; output tokens of
turn 0 only, the peer's counted; the 326 items Qwen3.5-9B has at every seed). Peer Qwen3.5-9B: N 61.0% right @ 185 tokens, F 70.0% @
1,426, N → end state differs → F 69.7% @ 1,145 (F fixes 98 of 272 flagged wrong turns, breaks 13 of 70 flagged right ones; it would
fix 62 unflagged wrong turns the peer misses); with T instead of F: 71.3% @ 1,457 vs T 72.9% @ 1,938. Peer Qwen3-14B-AWQ (all 1,280
item-seeds with an F row): 67.4% @ 1,466 vs F 68.9% @ 1,564. A second seed of Qwen3-8B flags too little (65.3% @ 856). At 0.5 points per
1k tokens the gated policy ties F (69.1 vs 69.3 utility) before counting that the peer re-reads the whole context every turn (the
agent loop's dominant cost, MT-S). Decision: no online peer arm now; it is revisited only if the main MT result (MT-P1..P5) shows that
thinking at every turn's first step loses to thinking on visible failures.

## 2026-10-31 17:0x UTC: XPEER MAMO (pre-registered XP-P6 / P7): the cross-family peer cascade beats the default on a second fresh set; the Qwen3-8B word-problem default changes
Why: the word-problem claim said the cheap path saves nothing; XP-P3 (fresh OptiBench, +0.94) needed a second fresh set from another
source before the default could change. MAMO (863, never used in peer analyses), 3 seeds: N → gpt-oss-20b agrees → N, else SB→T→T
minus SB→T→T: Qwen3-8B +4.37 [+3.34, +5.46] (79.8% @ 2.11k vs 76.1% @ 3.51k), Qwen3-14B-AWQ +4.40 [+3.29, +5.62] (79.0% @ 1.90k vs
75.2% @ 3.06k): more accurate and cheaper, at any token price. The other Qwen3 model as the peer gains too (+3.0 / +4.2): on MAMO the
default's thinking is wrong where the quick program is right on 129 problem-seeds and the reverse on 71 (Qwen3-8B). Raw: the thinks
over-model short LP statements ("difference at least 50" read as |x4 − x1| ≥ 50 with a binary but no big-M → infeasible; per-hospital
balance written as an equality while total stock exceeds need → infeasible), or the short think's wrong value is accepted by the
default where the full think is right. Decision (pre-registered): Qwen3-8B's word-problem default becomes the gpt-oss-20b peer cascade
(XP-P3 and P6 hold; model-specific, P1 not shown); Qwen3-14B-AWQ's does not change (XP-P4 refuted); PND not adopted (XP-P8 refuted;
P9 / P11 hold and are reported only). Goal link: the cheap path now pays on word problems for one model, by accuracy on MAMO.

## 2026-10-31 17:1x UTC: AL fresh cells (pre-registered AL-P5..P7): targeted labels match 100 random ones, but the peer cascade needs none
Why: if 30 labels placed where the candidate policies' answers differ did the work of hundreds, the pilot could choose the peer per
cell. Four fresh cells (Qwen3-8B / Qwen3-14B-AWQ × OptiBench's other 403 / MAMO), split-half regret: TG-30 0.333 vs RP-100 0.340 (P6
holds, by 0.01, in 6 of 6 hash orders of the simulation), TG-30 vs the old default 0.33 vs 2.72 (P7 holds; MAMO, where thinking
hurts), TG beats RP at 30 labels in 2 of 4 cells (P5 refuted). Exploratory: against the new no-label default (the gpt-oss-20b cascade,
chosen on these cells) every pilot loses (0.17 vs 0.33). Decision: the no-label default stays the rule (now the peer cascade where a
peer is served); labels, when spent, go to the disagreement problems. Goal link: choosing the policy for a new task costs no labels
once a cross-family peer is available.

## 2026-10-31 19:3x UTC: MT exploratory (Qwen3-8B, all rows): rolling the turn back before thinking recovers most of E's loss at turn 0, but no cheap-first variant beats always thinking
Why: in the MT interim (PREREG_MT), the cascade's agent-loop form E (think for one step after a visible failure) lost to always
thinking (E − T −5.5 utility), mostly on N's *visible* failures (E right 13.0%, T 25.3%), not the silent ones. Unlike a single-shot
cascade, E escalates from a damaged state and context. Is the fix a rollback (redo the turn from its start in thinking mode, as a
single-shot cascade reruns the problem)? Related work: rollback of world state with retained reflection (RIR, arXiv 2609.18304;
trigger and effort not stated in the abstract), per-step effort routers trained on minimal sufficient effort (Ares, 2603.07915);
neither tests the free check as the trigger with output and input tokens counted. At turn 0 the counterfactual is exact from stored
rows: the redo of a turn from its start is T's own turn 0 (same start state, context and step seeds; `poc/mt_peer0.py q8b q35
--rescue`, 1,800 item-seeds, turn-0 output tokens). N 57.6% @ 243 tokens; E 62.8% @ 1,426; N → visible failure → redo the turn with
T 68.6% @ 1,799; T 71.4% @ 2,090; with F's turn 0 as the redo 65.7% @ 1,524. Rollback beats E's one-step escalation by 5.8 points at
+373 tokens, and recovers 80% of T − N against E's 38%, but it stays 2.8 points below T for 291 fewer tokens (−2.65 utility at 0.5
per 1k): thinking costs 0.9 utility per turn and is worth 13.8 points, so a cheap first step pays only if its check passes almost no
wrong turn that thinking would fix. The visible-failure check passes 90 such turns at turn 0 and spares 38 right turns T would break
(net 2.9 points; T fixes 272 and breaks 75 of the flagged ones); the peer's end-state check passes 128. Decision (written before the Qwen3-14B-AWQ and Qwen3.5-9B rows are complete): no rollback arm is run for
Qwen3-8B; the same counterfactual is computed for the other two models when their rows land, and a rollback arm (MT-R, pre-registered
then) is run only for a model whose turn-0 rollback ties or beats T in utility. Goal link: in agent loops the fewest-token exact answer
starts with thinking for this model; the free check is too weak to gate thinking off.

## 2026-10-31 20:0x UTC: MT (pre-registered MT-P1..P5, decided by Qwen3-8B and Qwen3.5-9B): in agent loops thinking after an error loses to always thinking; thinking at each new request ties it for less
Why: the recipe's single-shot rule (cheap answer, free check, think on failure) has its most natural agent form in a tool loop, where the
environment reports an error at every step for free. BFCL v4 multi-turn (base / missing parameter / missing function, 600 items),
3 seeds. Qwen3-8B: N 16.7% @ 0.50k output tokens, E (think for one step after an error) 23.7% @ 3.62k, F (think at each request's
first step, then as E) 29.1% @ 5.21k, T (always) 30.8% @ 6.84k; Qwen3.5-9B: 25.0 @ 0.43k, 29.5 @ 0.88k, 38.7 @ 1.73k, 38.0 @ 2.56k.
P1 (thinking pays), P3 (E beats N), P4 (F beats E, +4.5 / +8.7), P5 (most failures are visible: 85% / 74%) hold; P2 (E beats T) is
refuted in the other direction (−5.5 [−8.7, −2.3], −7.7 [−10.6, −4.6]). F − T −0.96 [−3.52, +1.71] / +1.08 [−1.32, +3.30] at 76% /
68% of T's output tokens. Mechanism: E's loss is on N's visible failures as much as the silent ones (Qwen3-8B mostly visible: E
repairs 13% of them, T gets 25%); the turn-0 rollback counterfactual (entry above) recovers most of it but still loses to thinking
from the first step. Decision (pre-registered): agent loops get "think once per new request" (the agent form of the short think
first); the cheap-first step with the error as its check is a boundary of the recipe (REPORT §7, PROJECT §0). Qwen3-14B-AWQ and the
input-token predictions S1–S3 (Qwen3-8B holds, Qwen3.5-9B refuted: its thinking does not shorten the loop) follow. Goal link: in
agent loops the cheapest exact answers come from thinking at each request, and a free per-step check does not license skipping it.

## 2026-10-31 20:1x UTC: XG (pre-registered XG-P1..P4, all hold): the peer cascade beats the default with a non-Qwen generator on SQL and tool calls
Why: every SQL and tool-call claim rested on Qwen generators (critique point 7). gpt-oss-20b answering (low effort; default SB→T→T at
medium effort, SB cut at 2,000 with the final channel forced), Qwen3.5-9B's stored quick answer as the check, 3 seeds. BIRD dev +
fresh: 58.7% @ 0.50k vs the default's 57.0% @ 0.46k, +1.65 [+1.20, +2.14] utility (P1); BFCL: 84.8% @ 0.21k vs 83.9% @ 0.23k, +0.93
[+0.62, +1.26] (P2, more accurate and cheaper in every cell). The break-even rule's sign held in both (P4), and the peer's ratio on
the decisive strata stayed within 21% of its ratio on all passing answers (P3), so N's labels alone placed it above r*. The one
unknown was the default's rescue rate: gpt-oss's medium think rescues ~16% of its wrong passing quick queries (Qwen 22–29%), adding
only 3.4 points over low effort. Raw: the false confirms are shared shortcuts (COUNT(*) where distinct entities are counted, an extra
column, a literal reading against the evidence). BFCL needed the final channel forced: through the chat endpoint gpt-oss routes calls
to its undeclared tool channel and returns an empty message (poc/diag_oss_tc.py). Decision (pre-registered): the SQL and tool-call
claims name two generator families; PROJECT §0, REPORT §5.11, PROPOSAL step 3 (en/ko). Goal link: the cheapest exact answers on
these tasks come from the quick answer checked by another family's quick answer, whichever family answers.

## 2026-10-31 20:1x UTC: XG addendum W (pre-registered, offline): the reverse direction on word problems does not pay
gpt-oss-20b answering OptiBench third / BWOR / LogiOR with Qwen3.5-9B's quick program as the check: 70.9% @ 4.14k vs its default
70.9% @ 3.43k, −0.36 [−1.08, +0.38] (W1 not shown; Qwen3-8B as peer −0.35). The accept decisions gain (+0.39, peer ratio 2.4 above
r* 1.94) but the peer's 0.8k-token program and N's own cost as much, because gpt-oss's default is short (3.4k; Qwen3-8B's 9.1k on the
same problems). Decision: the word-problem peer claim stays in its measured direction. Goal link: a peer pays where the escalation it
avoids is long; with a short default the two quick answers cost more than they save.

## 2026-10-31 20:1x UTC: EXT (pre-registered EXT-P1..P6): the peer check beats the standard in-model confidence gate and agreement alone
Why: the cascade's second resident model is its deployment cost (critique 3), and its comparison was internal only (critique 6). The
standard one-model gate is the answer's own token confidence (2404.10136); the standard model-free gate is agreement without a check
(ABC, 2407.02348). Every stored quick answer of Qwen3-8B / 14B-AWQ / 3.5-9B on BIRD dev, the fresh BIRD questions and BFCL (12 cells,
3 seeds) teacher-forced under its own model. P1–P5 hold, P6 refuted: confidence's AUROC on passing answers 0.56–0.72 (theory from C1:
≈ 0.68); at the peer's false-positive rate it accepts 40–66% of right answers (peer 68–87%; predicted 0.53); at the peer's accept rate
it loses 0.8–4.1 utility (significant in 9 / 12, better in none); tuned on labels it is never better (worse in 6); as a second filter
on agreeing answers better in 1 / 12 — among agreed answers it separates at 0.41–0.64, below chance in two cells. ABC (no check) is
worse than the peer cascade in 8 / 12 (−0.2 to −0.6): the free check adds a little beyond agreement on executed answers. Raw:
confidently wrong passing queries are typical forms with a column or filter mismatch the model is sure of; unconfident right ones copy
rare literals. Decision (pre-registered): the peer stays; REPORT §6 cites both baselines. Goal link: on SQL and tool calls the cheap
answer is safely kept only when another family's quick answer matches it; the model's certainty is not a substitute.

## 2026-10-31 20:4x UTC: THESIS (pre-registered TH-P1..P3, all refuted): the break-even rule predicts the cascade's sign out of sample on SQL and tool calls, not on the small word-problem sets
Why: the review asked for one thesis tested across tasks. 90 stored cells (4 generators × 3 peers × BIRD dev / fresh, BFCL non-live /
live, OptiBench third, BWOR, LogiOR, OptMATH), each split in halves: the predictor log2((peer TPR / FPR) / r*) on one half against the
cascade's gain on the other. Sign agreement 57 / 73 (78%, P1 needed 85%); SQL 19 / 20, tool calls 28 / 29, word problems 10 / 24 (P3);
of 16 mismatches 10 have the accept decisions themselves losing on the other half, not the predicted cost-driven loss (P2: 5 of 16).
Exploratory: 47 / 49 when the predictor half has ≥ 1,000 question-seeds, 10 / 24 below (sets of 82–202 problems). Decision: the rule is
reported as per-task accounting that predicts on large sets, not as the thesis; REPORT §8 says where it fails. Goal link: deciding
whether a cheap first answer pays needs the decisive strata measured on a few hundred problems; on a 90-problem set the estimate is
noise.

## 2026-10-31 21:5x UTC: MT complete (Qwen3-14B-AWQ): same verdicts; correction — thinking once per request does not tie always thinking for every model
Qwen3-14B-AWQ: N 12.1% @ 0.52k, E 17.0% @ 2.70k, F 21.9% @ 4.03k, T 31.0% @ 5.71k; E − T −12.5 [−15.5, −9.7] (P2 refuted 3 / 3, E worse
each time), P1 / P3 / P4 / P5 hold 3 / 3; S1–S3 hold 2 / 3 (counting input, always thinking costs 38.6k fewer tokens per item than
never thinking here), S4 3 / 3. Correction to the 20:0x entry: F − T is −8.11 [−10.68, −5.49] for this model (ties for the other two),
so "think once per request" is withdrawn as the agent-loop recipe; among the fixed policies always thinking is best or tied for all
three. Goal link: in agent loops the cheapest exact answers so far come from thinking at every step.
Rollback rule (FINDINGS 19:3x): for Qwen3-14B-AWQ the turn-0 rollback is 64.0% @ 1.98k against T 71.0% @ 1.99k (it passes 138 wrong
turns thinking would fix), so it loses to T for all three models and no rollback arm is run.

## 2026-10-31 23:3x UTC: FINAL (pre-registered, Holm over 5): the SQL claim holds on an untouched benchmark (Spider test) for 4 of 5 generators
Why: BIRD had informed every SQL decision (critique 5). Spider's test split, 3 seeds, five tests under Holm: the peer cascade beats the
default (short think → think → retry) for Qwen3-8B +1.00 [+0.07, +1.91], Qwen3-14B-AWQ +1.44, gpt-oss-20b +1.57, and with CV-1's trained
quick query +3.80 [+2.83, +4.77] (79.5% @ 0.44k vs 76.0% @ 1.08k) — all more accurate and cheaper; Qwen3.5-9B with Qwen3-8B as the peer
−0.28 (not shown: the peer agrees equally often where only the quick query is right and where only the default is, ratio 1.00 < r* 1.19).
1,741 of 2,147 questions: the image's SQLite rejects the double-quoted literals of 406 gold queries (dropped by the registered rule; a
sensitivity grading follows). Decision: the SQL claim is confirmed beyond BIRD, per generator; the trained quick query transfers. Goal
link: the cheapest exact SQL answers on a new benchmark come from the (trained) quick query checked by another model's quick query.

## 2026-11-01 00:4x UTC: LCM / LCM-2 / LCM-3 / B (pre-registered): a Bayes-optimal call policy from a fitted answer model does not beat the hand-set cascade on SQL — and on SQL nothing can by much
Why: the user ruled out heuristics, and the cascade is one (fixed order, fixed budget, fixed peer rule). A generative model of every
call's answer (latent question classes; right answers in variants; wrong answers shared through a Chinese restaurant franchise — a
model repeats its own mistakes more than another shares them; the check) fitted on unlabelled runs plus 30 labels, and the Bayes-optimal
adaptive policy over the five calls by dynamic programming (`poc/lcm.py`). LCM refuted (worse than the cascade in 13 of 30 cells):
unanimity has likelihood Π a as a right answer but tends to 1 as a shared wrong answer, so unlabelled data explain agreement as a trap
(a degenerate class, BFCL live π 0.66 with every right rate ≈ 0) — identifiability fails without labels (Cozman & Cohen 2003's
degradation). LCM-2 (dependence from labelled questions only) removed the degeneracy but stayed overconfident on SQL; LCM-3 (per-class
dependence, three levels: quick / thinking / peer, K ≤ 5) improved over LCM-2 and still lost on Spider (0 of 4 better, 2 worse). The
bound (B): a planner that knows the joint law of the five calls (cross-fitted, all labels) gains over the cascade in 1 of 8 SQL
development cells and +0.5 to +0.9 on Spider — the cascade is at the information limit of its calls on SQL; the room is on Qwen3.5-9B's
tool calls (+3.2 / +4.5) and word problems (up to +11), where LCM-3 gains (+2.7 to +10.1 in five word cells). Decision: the cascade
stays the method; on SQL further gains need new signals, not a better decision rule. Goal link: the cheapest exact SQL answers are
already what these five calls allow; a derived policy pays only where the fixed rule fits the model badly.

## 2026-11-01 00:4x UTC: B2 (pre-registered): more peers' quick queries do not lift SQL's limit
The supervised planner over seven calls (two more models' quick queries) does worse out of sample than over five in 6 of 12 SQL cells
and better in none; against the cascade it gains in 1 of 12. With 1,300–1,700 labelled questions per half the extra calls add
patterns faster than information. Decision: the one-peer cascade is where quick-answer signals stop on SQL; a new signal has to be of
another kind.

## 2026-11-01 01:3x UTC: J (pre-registered): a 9B judge of the quick query does not lift SQL's limit
Qwen3.5-9B judging Qwen3-8B's and Qwen3-14B-AWQ's passing quick queries (question, query, result rows; yes / no): AUROC 0.71 / 0.72 on
BIRD dev, 0.61 / 0.62 on Spider; as a gate 1.8–2.6 utility worse than the peer's agreement; as a sixth signal in the supervised planner
−0.87 to +0.08. Decision: verification by a model of this size is not the new signal SQL needs; the SQL method is final as the peer
cascade. Goal link: on SQL the cheapest exact answers are what the quick query, its check and one peer allow.

## 2026-11-01 01:3x UTC: MT-B (pre-registered): in agent loops there is room below always thinking — a vote over end states of sandboxed turns
At turn 0 (every trajectory starts from the same state) a planner that knows the joint law of four turn rollouts — the quick turn, the
peer's quick turn, two thinking turns — and commits an end state gains +7.2 / +7.8 / +8.0 utility over always thinking (79–82% vs
71–74% right, 1.4–1.6× the output tokens). It runs the two quick turns first, commits when their end states agree, and otherwise adds
thinking turns and commits the shared end state. Unlike SQL, where the cascade is at its calls' limit (PREREG_LCM B), agent turns carry
unused information: agreement between end states of turns run from the same start. Decision: an online arm that does this at every turn
in a resettable environment is the next agent-loop method (pre-registered before it runs). Related: RIR (rollback, 2609.18304), pass^k
in τ-bench (all rollouts must succeed, not a vote); no study found commits a voted end state per turn.

## 2026-11-01 04:0x UTC: LS (pre-registered): labels from other problem sets instead of the target's — prior adaptation refuted, B's word-problem room withdrawn
Why: the project's derived policy needs labels (LCM: without them unanimity cannot be told from a shared mistake), and B's planner
gained up to +11 on hard word problems. Two questions: what was that room, and can labels from other sets of the same kind replace the
target's (label shift: borrow P(observation | which calls are right), estimate the new set's prior by EM from its unlabelled calls)?
Results:
- The room on Qwen3-8B's word cells was which model answers: gpt-oss-20b's quick program is right more often than Qwen3-8B's (LogiOR
  43% vs 16%), and "its program first" matches the planner there (post hoc).
- On two fresh sets (OptiBench's other 403, MAMO; Qwen3-8B and Qwen3-14B-AWQ) the room is almost gone even with the targets' own labels
  (reference − cascade −0.26 to +1.40, against +4 to +11 on the development cells). B's "up to +10" is withdrawn as a general claim.
- LS − cascade: significant in 2 of 4 (MAMO +1.28 / +0.62), never worse: **LS-P1 refuted**. LS − plain transfer: 0 of 4, and −0.75 to
  −1.02 in 4 of 8 BFCL cells, where P(o | c) itself differs between splits: **LS-P2 refuted**; prior adaptation is not adopted.
- Plain transfer of the planner (no target label) matched half of the target's own labels in 13 of 16 cells. In reported cells it beat
  the cascade in 8 of 12, including Spider from BIRD's labels in 4 of 4 (+0.7 to +1.1) and Qwen3.5-9B's tool calls both ways
  (+3.7 / +4.3). Spider's test split is reused here, so this is not a claim.
- Pseudo-labels from the think's answer (C3PO-style) lose in 9 of 16 cells (−0.4 to −5.2).
Decision: LS not adopted. Next: a confirmatory test of plain transfer on a benchmark never used (addendum TR, Spider dev). Goal link: if
a policy fitted once on one benchmark's labels beats the hand-set cascade on new benchmarks of the task, the method needs no labels
where it is deployed.

## 2026-11-01 06:3x UTC: TR / TR-C1 (pre-registered): a policy fitted on public benchmarks does not beat the cascade on an untouched SQL benchmark; the trained quick query's gain holds there; a grader bug fixed
Why: if a policy fitted once on a task's labelled benchmarks beat the hand-set cascade on a new benchmark, the method would need no
labels where it is deployed ("labels once per task"). Test: Spider's dev split (1,034 questions on 20 databases, never used), four
generators, the policy fitted on BIRD dev + fresh BIRD questions + Spider test; addendum TR-C1 adds CV-1's trained quick query.
- **Grader bug (found reading raw grades, fixed first):** gold rows were cached by query string only, and Spider repeats a gold string on
  several databases, so 4 Spider-dev and 7 Spider-test questions could be compared with another database's gold. Cache keyed by
  database, those questions regraded, every Spider analysis rerun. FINAL's verdicts are unchanged (4 of 5 after Holm; F1 +0.92
  [+0.01, +1.84] now clears Holm's 0.025 by less, p 0.0225; F5 +3.73). Other Spider numbers move by ≤ 0.1.
- **TR-P1 refuted** (0 of 4): transfer − cascade +0.20 / +0.02 / +0.60 / +0.20, none below 0, at 1.4–3.7× the cascade's tokens; even
  Spider dev's own labels give no room (reference −0.6 to −0.7). The transferred policy's Spider-test gains (+0.6 to +1.0, LS, a reused
  set) did not reappear. B (BIRD dev), the Spider-dev reference and TR now agree: for base generators on SQL the cascade is at the
  information limit of its calls.
- **TR-C1-P1 holds:** the trained quick query in the cascade beats the default on Spider dev, +2.53 [+1.44, +3.69] (76.0% at 0.54k vs
  73.8% at 1.13k), a second untouched benchmark after Spider test (+3.73).
- **TR-C1-P2 holds** (+0.99 [+0.23, +1.83], p 0.006; sensitivity +0.69 [+0.05, +1.29]), but by the registered rule it changes the
  method only with TR-P1, which failed. Mechanism (traced): where the quick query passes and the peer disagrees, the trained quick
  query is right as often as the fallback thinks (46.9% vs 48.9% / 49.3%; untrained 34.1%). So the policy runs one full think to break
  the tie between the two quick answers, instead of replacing them with the short think. Fitted on BIRD dev only, it gained +0.24 n.s. on Spider test, so the size is unsettled.
- Post hoc (reported, no rule): with the trained quick query, thinking only when its own check fails (N→T→T) ties the peer cascade on
  both Spider splits (+0.25 [−0.73, +1.26], −0.19 [−1.78, +1.49]) and loses 3.4 points on BIRD dev. The peer is needed where the quick
  query's check leaks most (BIRD), not on the easier Spider.
Decision: the cascade stays SQL's method; "a fitted policy needs labels" stays; the trained quick query's gain is confirmed on two
untouched benchmarks. Goal link: the cheapest exact SQL answers on a new benchmark come from a quick query trained for correctness,
checked by another model's quick query; a policy derived from the same calls adds nothing reliable for untrained generators.

## 2026-11-01 08:3x UTC: TRT (pre-registered): once the quick answer is trained, a policy fitted on public benchmarks beats the cascade on a second task
Why: TR-C1 found, on SQL only, that a policy fitted on other benchmarks beats the hand-set cascade when the quick query is trained and
not when it is untrained. If that holds on a second task on data never used for it, the best call policy depends on whether the quick
answer is trained, and the method changes for trained ones. Test: tool calls, the policy fitted on all of BFCL (non-live + live) and
run on the 3,549 held-out ToolACE requests (never used for a call policy), Qwen3-8B base vs TC-RL's trained quick calls, Qwen3.5-9B
as the peer, Qwen3-8B's SB and T run fresh, seeds 1–3.
- **TRT-P1 holds:** trained quick calls, transfer − cascade +0.54 [+0.14, +0.96] (p 0.004; 72.7% at 0.74k vs 72.0% at 0.39k).
- **TRT-P2 refuted, as expected:** base quick calls −0.29 [−0.66, +0.08].
- Mechanism, the same as on SQL: where the quick calls pass and the peer disagrees, base ones are right 31.0% of the time against
  SB 44.0% / T 42.2%, trained ones 41.2% against 44.6% / 42.2%. An untrained quick answer there should be replaced; a trained one is
  worth a vote, and the fitted policy uses it.
- Size: about half the BFCL exploration's (+0.98) and at 1.9× the cascade's tokens; the target's own labels give no more (+0.16).
- Related work: Jitkrittum et al. (NeurIPS 2023, "When does confidence-based cascade deferral suffice?") show the optimal two-model
  deferral rule needs both models' correctness, and deferring on the first model alone fails when the later model is not uniformly
  better. Here training the first model is what makes the later one no longer uniformly better on the disagreement stratum. Cascade-
  aware training (Wang et al. 2024, arXiv 2406.00060) instead adapts the small model to the cascade; on our tasks training for the
  cascade's reward lost to plain RL (TCRL 2/3, C1w), and refitting the rule after plain training is what pays.
Decision (registered rule): for trained quick answers the method becomes the policy fitted once on the task's public labelled
benchmarks; the cascade stays for untrained ones. Goal link: training the quick answer for correctness and then refitting how its
calls are combined gives the cheapest exact answers on new data; the gain is small (+0.5 to +1.0) and token-costly.

## 2026-11-01 09:3x UTC: TL (pre-registered): the training split's own labels suffice for the call policy on tool calls, not on SQL
Why: TRT made the fitted call policy the method for trained quick answers, fitted on a public labelled benchmark. If held-out
questions of the training split suffice, the recipe needs no labels beyond the training data. Test: the policy fitted only on the
1,338 unused BIRD-train questions (C1's quick query run on them, new) or the 3,549 held-out ToolACE requests, run on BIRD dev, Spider
test, Spider dev and BFCL; rule: lower bound > 0 in ≥ 2 of 4, none below.
- **TL-P1 refuted** (trained, 1 of 4): BIRD dev −0.43 [−1.28, +0.31], Spider test +0.39 [−0.04, +0.82], Spider dev +0.39
  [−0.34, +1.20], **BFCL +1.04 [+0.60, +1.49]** (86.4% at 0.43k vs 85.2% at 0.27k). **TL-P2 refuted** (base, 1 of 4; Spider test
  +1.01 [+0.47, +1.56], BFCL −0.11).
- Tool calls: the training split's labels reach what BFCL's own labels give (+1.01), and the split by training holds a third time.
- SQL: the trained quick query's gain from a fitted policy is one significant fit / target pair in five (Spider dev +0.99 in TR-C1).
  The room above the cascade belongs to the target set: Spider test +0.70 / +0.81 with its own labels for trained / base, BIRD dev
  none (−0.34); so on SQL the vote mechanism is not what decides the gain. The trained quick query is right 59% of the time on the
  fresh BIRD-train questions and 40–43% on BIRD dev, and the policy fitted where it is reliable over-spends on BIRD dev (2.27k vs
  1.36k tokens for the same 61.3%): the shift Jitkrittum et al. (NeurIPS 2023) name for post-hoc deferral rules.
Decision (registered): the fitted policy needs labelled calls near the deployment in general. Narrowed method statement: for trained
quick answers on tool calls, the policy fitted on held-out training requests (no labels beyond the training data); on SQL and for
untrained quick answers, the cascade. Goal link: on tool calls the whole recipe (trained quick answer, peer, call policy) comes from
one labelled training set; on SQL the hand-set cascade is as good as any policy these calls allow.

## 2026-11-01 09:3x UTC: exploratory (stored rows, decides nothing): where the room left above the cascade is — telling apart disagreeing candidates
`nlp_data/scratch/oracle_room.py` → `results/oracle_room.txt`. An oracle that picks a right call whenever one of the five is right is
8–11 points above the cascade in every cell (BIRD dev Qwen3-8B 70.9% vs 59.9%, with C1 71.7 vs 61.3; Spider test 86.7 vs 76.9, C1 87.7
vs 79.6; BFCL live 89.3 vs 80.0, C1tc 90.4 vs 80.5). Most of it sits where the quick answer and the peer both pass and differ (15–28%
of question-seeds): there one of the two is right 53–77% of the time and the cascade's fallback 42–62%. The supervised planner over
agreement patterns (B, ≤ ~1 point), a 9B judge that sees the result rows (J) and a verifier trained with labels (VER, word problems)
all fail to reach it, so the open problem of the executable tasks is a discriminator between two disagreeing passing answers that
transfers across benchmarks. Training the quick answer moves that stratum's balance (Spider test: quick vs peer right 23.7 / 51.5%
untrained, 47.9 / 30.3% trained), which is the vote TRT / TL measured.

## 2026-11-01 11:4x UTC: TL4 (pre-registered): the tool-call call policy fitted on training requests holds for Qwen3-4B, trained and untrained alike
Why: TRT / TL made the fitted call policy the tool-call method for trained quick answers, all on Qwen3-8B. Same test with Qwen3-4B
answering (C1tc-4B trained or base Qwen3-4B; peer Qwen3.5-9B), fitted on the 3,549 held-out ToolACE requests and run on BFCL.
- **TL4-P1 holds:** trained, transfer − cascade +0.81 [+0.39, +1.26] (87.3% at 0.43k vs 86.4% at 0.26k); reverse +0.50.
- **TL4-P2 (the control) also holds:** base +1.18 [+0.68, +1.70] (86.6% at 0.66k vs 85.2% at 0.27k); reverse +0.83.
- Reading by stratum (exploratory): trained 4B gains from the vote where the peer disagrees (+0.51), like trained Qwen3-8B. Base 4B
  gains most where the quick calls and the peer's **agree** (+0.61): the fitted policy checks those agreements with a think (93.2% →
  94.4%), i.e. the base 4B shares mistakes with the peer often enough (Kim et al., ICML 2025, correlated errors). Base Qwen3-8B gains
  nowhere; its agreements are trusted, as the cascade does.
Decision (registered): the recipe from one training set holds for two generators. Widened: on tool calls the policy fitted on held-out
training requests replaces the cascade for trained and untrained quick answers (better in 6 of 8 fit / target pairs, never
significantly worse; untrained Qwen3-8B −0.11 / −0.29). The trained / untrained split was a Qwen3-8B fact. Goal link: on tool calls
the cheapest exact answers come from a call policy fitted on the training data's own labels, whatever the generator and its training.

## 2026-11-01 14:2x UTC: RV / RV2 (pre-registered): a model's score of the question given each answer does not choose between disagreeing passing answers; a second model's score adds nothing (ρ ≈ 0.8); a trained verifier (SEL) is pre-registered
Why: the room above the cascade (+5.0 to +6.7) sits where N, P and the fallback give ≥ 2 distinct passing answers, all already paid
for. RV scored each candidate by Qwen3-8B's log p(question | answer) (the channel direction of Coder-Reviewer, 2211.16490) and
p(answer | question); RV2 added Qwen3.5-9B's channel score.
- Within-question AUROC of the channel score: BIRD dev 0.51 / 0.50 (base / trained N), Spider test 0.63 / 0.59, Spider dev 0.68 /
  0.59, BFCL 0.48 / 0.49; none ≥ 0.75. The vote rule with it loses on BIRD dev (−1.18, −0.70) and BFCL (−2.09, −0.43) and gains only on
  Spider test (+0.52 trained). RV-P1 / P2b / P2t refuted; **RV-P3 holds (7 of 8):** the Gaussian bound predicts a selector's gain from
  its within-question AUROC, so the AUROC needed is known before a selector is built (0.75–0.8 for +1.2 to +3).
- RV2: the two models' scores correlate 0.74–0.82 within class (expected 0.3–0.6), so their sum gains ≤ +0.04 AUROC (RV2-P1 / P2
  refuted; the formula itself was right in 5 of 8). Two generations share far fewer wrong answers (33–62%) than scoring errors.
- Mechanism (raw cases): on BFCL half of the (right, wrong) pairs are a right abstention against a wrong call; a call that copies the
  request's values explains the request better than no call, so both directions prefer it (channel 33%, direct 0%). On BIRD the wrong
  passing query answers the same question in words and differs by a convention (extra output columns, `OR` precedence, which table
  holds the date) the question's likelihood cannot see.
Decision (registered, RV2's rule): label-free selection at the fallback stated as measured, no follow-up. Next (pre-registered,
addendum SEL): labels in training only — Qwen3-8B + LoRA trained on BIRD-train candidates for the within-question contrast (pairwise
Bradley–Terry on the gate logit, CV-1's turn 2 with the result rows), checkpoint chosen on 16 held-out databases, used only at the
fallback; prediction AUROC 0.68–0.78 on BIRD dev (GradeSQL, 2606.30851: a 7B outcome verifier gains +1.95 over majority voting on BIRD
dev with 32 samples). Goal link: exact answers at no extra output tokens need a discriminator at the one stratum where the cheap
checks disagree; this rules out the label-free one at this model size and names the AUROC a trained one must reach.

## 2026-11-01 14:4x UTC: MT-V (pre-registered): the per-turn vote over sandboxed rollouts loses to thinking at every step; MT-B's turn-0 room was a labelling artifact (correction)
Why: MT-B found +7 to +8 utility at turn 0 for a planner that votes over the end states of the quick, peer and thinking turns; MT-V ran
that vote online at every turn (sandboxed rollouts, policy fitted on one half's turn-0 labels).
- **MT-V1 / V2 refuted:** V − T utility −2.80 [−5.66, +0.25] (Qwen3-8B), −3.24 [−5.96, −0.61] (Qwen3.5-9B); accuracy −1.78 / −2.78; V
  costs 1.30× / 1.36× T's output tokens (2.6–2.7 rollouts per turn, a thinking rollout on 73% / 98% of turns).
- **Correction to MT-B:** the planner code counts an answer group right when any of its calls is right, which is exact for SQL and
  single-turn calls (0 mixed groups in 37,633) but not for BFCL multi-turn, where the grader also checks execution responses and empty
  turns: at turn 0, 22–29% of item-seeds have an end state shared by a right and a wrong call. With the committed rollout's own label,
  MT-B's planner − T is −0.62 / −9.43 / −3.88 (was +7.18 / +7.81 / +8.02): MT-B1 is refuted, and thinking at every step is at the
  information limit of the turn's signals, as MT-B's refuted branch states. MT-V's secondary (labels the vote needs) is withdrawn.
- Lesson for the method: an answer key is a valid unit for agreement only where the grade is a function of it; end state is not one
  for agent turns, whose responses are graded too.
Decision (registered): reported; agent loops stay "think at every step". Goal link: no cheaper exact policy exists for agent loops
with these signals; the method's savings are on single-shot tasks with a free check.

## 2026-11-01 17:5x UTC: SEL (pre-registered): a verifier trained on BIRD-train labels chooses among the cascade's disagreeing passing queries; with it the peer cascade beats the default on SQL in 3 of 3 sets
Why: RV / RV2 left +5 to +6 points of room at the SQL fallback (N passed, the peer differed, N, P and d give ≥ 2 distinct passing
queries; the right one is among them in 60% of these BIRD dev cells, d is right in 44%) that label-free scores cannot take (AUROC
0.50–0.70); the validated bound named the AUROC needed (0.75–0.8).
- Qwen3-8B + LoRA r16, pairwise Bradley–Terry on logit(ACCEPT) − logit(DE) after CV-1's turn 2 (the query's result rows), 1,320
  BIRD-train questions on 50 databases, checkpoint by AUROC on 16 held-out training databases (0.752; untrained 0.604).
- **SEL-P1–P4 hold.** Within-question AUROC 0.82 / 0.76 on BIRD dev (base / trained N; label-free rev 0.51 / 0.50), 0.72–0.80 on
  Spider. Selector − cascade: base +1.18 / +2.01 / +0.94 (BIRD dev / Spider test / Spider dev), trained +0.87 / +1.51 / +2.04, all
  lower bounds > 0, no output tokens; the cross-fitted gain within 0.7 of the bound in 5 of 6 (the bound again predicts before testing).
- Whole pipeline − default SB→T→T: base +1.75 [+0.65, +2.85] on BIRD dev (61.1% at 1.39k vs 59.5% at 1.68k), +2.93 / +1.87 on Spider;
  trained N +2.86 / +5.24 / +4.57 (62.2% at 1.36k; 81.2% at 0.44k vs 76.2% at 1.08k).
- Mechanism: on pairs that return different column counts (29–42%) it learned BIRD's "return only what is asked" convention (as
  "fewer columns first"); on same-column pairs it still orders 71–75% right on BIRD dev / Spider dev (61–62% Spider test): join keys,
  stated filters, DISTINCT. Losses: logic it misses while preferring the shorter query.
- More candidates are not the lever: 13 more stored quick queries per cell add a right candidate in 1.5% of cells (60.4% → 61.9%) at
  ~980 output tokens; the room is in the three answers already paid for (unlike GradeSQL's 32 samples, 2606.30851).
Decision (registered): the verifier's selection is the SQL cascade's last step for base and trained N; PROJECT, REPORT, PROPOSAL
updated; SEL-TC (tool calls) running. Goal link: exact answers at no extra output tokens — the one stratum the cheap checks could not
resolve is now resolved with labels used only in training, and the SQL claim moves from "an option" to "beats the default".

## 2026-11-01 18:4x UTC: SEL-TC (pre-registered): the same verifier on tool calls chooses right abstentions over invented calls; +1.08 / +1.68 over the cascade, more than the fitted call policy
Why: RV on BFCL — label-free scores prefer a wrong call that copies the request's values over a right abstention (AUROC 0.48); TC-RL
showed labels can teach when not to call.
- Qwen3-8B + LoRA, SEL's pairwise loss on 1,267 ToolACE training requests with a right and a wrong passing answer; checkpoint by
  held-out ToolACE AUROC (s150, 0.793; untrained 0.487; s100 an unexplained chance-level checkpoint the choice discarded).
- **P1, P2b, P2t, P4 hold; P3 refuted** (trained cell 0.73 from the bound). BFCL AUROC 0.837 / 0.800 (base / trained quick calls),
  selector − cascade +1.08 [+0.78, +1.41] / +1.68 [+1.17, +2.24], both above TL's fitted policy (−0.11 / +1.04), no output tokens.
- Whole pipeline − default: +1.94 [+1.41, +2.46] (85.8% at 0.28k vs 83.9% at 0.38k) / +3.04 [+2.34, +3.72] (86.9% at 0.27k).
- Mechanism: of the changed answers, right abstentions over placeholder-filled calls dominate (base 82 of 128 gains; trained 223 vs 54);
  on calls differing in an optional argument it is at chance (trained 71 vs 64).
Decision (registered): the verifier joins the tool-call method; SEL-TC2 (TL's planner with the verifier at its stop vs SEL-TC's
pipeline) is pre-registered and running. SEL-W (word problems, VER's programs with SEL's loss) is running. Goal link: the stratum the
cheap checks cannot resolve is now resolved on two task types with labels used only in training.

## 2026-11-01 19:0x UTC: SEL-TC2 (pre-registered): the call policy gathers, the verifier chooses — together 87.7% / 86.6% on BFCL
Why: SEL-TC's decision — the fitted call policy (TL) and the verifier act on different things (which calls; which answer).
- At the policy's stop, logit P_policy(answer right | pattern) + β z (β from about 3,100 held-out ToolACE stop sets); 3,837 new texts scored.
- **P1, P2t, P2b hold.** Combined − policy alone +1.90 / +1.38; − the verifier at the cascade's fallback +0.70 [+0.40, +1.02] (base) /
  +0.73 [+0.41, +1.07] (trained); − default +2.64 / +3.77 (86.6% at 0.48k, 87.7% at 0.43k vs 83.9% at 0.38k). P2b was expected to fail
  (the policy alone gains nothing for untrained quick calls).
- Mechanism: the gains are where the policy runs a full think (27–38% of request-seeds), mostly live requests: more candidates, which
  the policy's vote could not separate and the verifier can.
- Planning for the verifier (SEL-TC3, pre-registered, offline: the stop value of a pattern = the verifier's leave-one-out accuracy there)
  does not pay: +0.07 [−0.27, +0.41] / −0.15 [−0.36, +0.06], at +0.23k / +0.30k tokens — it buys thinks on noisy pattern estimates.
Decision (registered): the tool-call method is the fitted policy with the verifier at its stop, for trained and untrained quick calls.

## 2026-11-01 19:2x UTC: SEL-G (pre-registered): the SQL verifier works unchanged for every generator tested
Why: SEL was trained on Qwen3-8B / Qwen3.5-9B candidates and tested at Qwen3-8B's fallback; the SQL claim covers four generators.
- SEL's checkpoint, π on each generator's fresh questions, β on its held-out-database ones; no new training.
- **P1 holds** (9 of 9 cells above: +1.07 to +1.61 Qwen3-14B-AWQ, +1.14 to +1.57 Qwen3.5-9B, +1.63 to +2.66 gpt-oss-20b), **P2 holds**
  (BIRD dev AUROC 0.79 / 0.83 / 0.78; gpt-oss-20b's other-family queries 0.76–0.78).
- Pipeline − default +1.00 to +4.39 in every cell; Qwen3.5-9B on Spider test, where the cascade alone lost (−0.36), now gains (+1.00).
Decision (registered): the verifier step is part of the SQL method for all four generators. Goal link: the selection step is not tied
to the generator it was trained with.

## 2026-11-01 19:4x UTC: SEL2 (pre-registered): on SQL the call policy adds nothing once the verifier chooses — the cascade with the verifier stays
- TL's SQL planner with SEL's verifier at its stop − SEL's pipeline: −0.34 to +0.25 in all six cells (none significant), at 1.6–1.8× the
  tokens; the verifier still adds +0.8 to +1.4 to the planner (P1b / P1t refuted).
- Contrast with tool calls (SEL-TC2, +0.7): SQL thinks cost 1–2k tokens against 0.3k, and the extra answers raise accuracy by at most
  +0.7. Gather more answers only where they are cheap relative to the room they open; else choose among those already paid for.
- Cheap candidates do not open room either (stored rows, exploratory, `nlp_data/scratch/third_cov.py`): a third model's quick query
  (Qwen3-14B-AWQ, Llama-3.1-8B, Nemotron, gpt-oss-20b, Qwen3-4B, the plan view) adds a right candidate where none of N, P, d had one in
  0.9–3.3% of BIRD dev fallback cells (+0.3 to +1.0 points of room, of which the verifier takes about half); not run.
Decision (registered): SQL method unchanged (cascade + verifier at its fallback).

## 2026-11-01 22:0x UTC: SEL-W (pre-registered): a trained verifier does not choose among word-problem programs — the trained-verifier line on word problems closes
Why: SEL's verifier pays on SQL and tool calls; the word cascade leaves +2.2 to +3.8 points of room at the same place. SEL-W trained the
within-question verifier on VER's OptMATH-Train programs (1,029 problems) to ask whether VER failed by its pointwise loss.
- Target AUROC 0.62–0.69 (V2), V2 − VER's pointwise adapter −0.025 [−0.071, +0.022] (P1 refuted); selection − cascade +0.41 / +0.46 /
  −0.00 / +1.16, one significant (P2, P4, P5 refuted); the bound predicts the small gains (P3 holds, 4 of 4).
- Not transfer: 0.60 on OptMATH, the training programs' own kind; the untrained model does as well on every set.
- Raw cases: wrong values are transcriptions and readings particular to each problem (a diet table read as diagonal, 120 employees'
  hours for a 60-person department, a 9 × 9 capacity matrix off in a few cells; two-sided vs one-sided difference, either-or minimum
  production). SQL's wrong answers recur as conventions (output columns), which is what a verifier can learn from labels.
- A 2k-token thinking review (HO-VR's stored verdicts) flags 76% of N's wrong programs in these cells but 41% of its right ones; "keep N
  if it says CORRECT" loses to d in 6 of 6 development cells.
- Baselines from stored rows: self-consistency over 16 quick answers stops at 48.8% on BIRD dev (pass@16 52.9%, which bounds best-of-16
  with any verifier) and 77.9% on BFCL, against 61.1% and 86.6% for the pipelines. A label-free verifier would train on plurality labels
  that are right in 44.7% of the pool's multi-answer questions (outvoted right answers in 420); not run.
Decision (registered): the word method stays XPEER's cascade; PROJECT, REPORT, PROPOSAL state the boundary. Next (pre-registered,
running: smoke 1296550, then 1296551): SEL-PW, a pairwise verifier at the SQL fallback against SEL's pointwise one on the same
candidates, backbone, data and loss — whether seeing the alternative raises the AUROC that the bound says limits the gain.

## 2026-11-02 00:5x UTC: SEL-PW (pre-registered): the SQL verifier chooses better when it sees the alternative — pairwise replaces pointwise at the fallback
Why: across SEL, SEL-TC, SEL-G and SEL-W the fallback gain follows the verifier's within-question AUROC (the bound), so the AUROC is the
lever. SEL-PW changed only the format — both queries and their results in one prompt, s(a, b) = logit(A) − logit(B), order-debiased —
with SEL's candidates, backbone (Qwen3-8B + LoRA r 16), 1,320 BIRD-train questions and loss held fixed.
- AUROC pairwise − pointwise, three targets pooled: +0.039 [+0.016, +0.062] / +0.044 [+0.020, +0.068] (untrained / trained quick
  query; P1 holds). Choice: +0.27 [+0.000, +0.56] / +0.33 [+0.008, +0.65] points (P2 holds, narrowly), nearly all on Spider test
  (+0.54 / +0.69, both significant; BIRD dev and Spider dev −0.00 to +0.20).
- Where it pays: the pointwise verifier transferred worst to Spider test (0.82 → 0.72–0.74); the pairwise one held 0.78–0.80. Across
  the six cells the AUROC gain shrinks as the pointwise AUROC rises (exploratory; a ceiling may explain part).
- Not the mechanism predicted (P3 refuted): the ordering gain is the same on same-column and different-column pairs (+2.4 / +2.9, each
  n.s.). Raw cases are content (COUNT(DISTINCT) for "how many different", LIMIT 1 for "most frequently"); column-order-only
  disagreements cancel (32 wins vs 36 losses on Spider test).
- The untrained model prefers the query that returns more columns (701 / 891 Spider test pairs), against the benchmarks' convention:
  AUROC 0.32–0.61 untrained, so the format needs the training.
- The cross-fitted selector reaches the bound in 3 of 6 cells (P4 refuted): the mean of pairwise log-odds is a less calibrated z.
- Cost: no output tokens; prefill +5–23% per question-seed.
Decision (registered): the SQL fallback uses the pairwise verifier; PROJECT, REPORT, PROPOSAL updated. Goal link: the same accuracy per
output token, +0.3 points at the stratum where the cascade cannot tell its answers apart. Next (pre-registered, running: smoke 1297145,
then 1297146): SEL-PW-TC, the same change on tool calls, where SEL-TC's pointwise verifier is at chance on calls that differ in an
optional argument — the case a side-by-side view should fix (P3 there).

## 2026-11-02 03:3x UTC: SEL-PW-TC (pre-registered): on tool calls the pairwise verifier fixes arguments and breaks abstention — the pointwise one stays
Why: SEL-PW raised the SQL verifier's AUROC by +0.04 with only the format changed; SEL-TC's pointwise verifier is near chance on calls
that differ in one argument, the case a side-by-side view should fix. Same pool (1,267 ToolACE requests), backbone, loss and selector.
- BFCL, pairwise − pointwise: AUROC +0.006 [−0.014, +0.025] / +0.015 [−0.009, +0.039] (base / C1tc N; P1 refuted), choice −0.22
  [−0.48, +0.03] / −0.16 [−0.56, +0.19] (P2 refuted). Held-out ToolACE: 0.815 vs 0.793.
- The predicted mechanism is there (P3 holds): same-function pairs +7.3 [+4.5, +10.1] points better ordered (`date="2023-10-02"`
  over `"2023-10-2"`, no unrequested optional argument). It is cancelled on abstention pairs (−2.4 [−4.2, −0.6]): where the two
  disagree on a call against "no call", the pairwise verifier prefers the call in 380 of 386, wrong in 239 (BFCL's live-irrelevance
  requests). On the ToolACE fit set the preference is small (540 vs 547 of 567) and abstention pairs are a third, not 59%: the
  checkpoint choice could not see it. Pairwise judges follow assertive distractors more than absolute scoring (2504.14716).
- Combining both (exploratory, target already read): pointwise for call-vs-abstain, pairwise among calls, +0.10 / +0.26 over pointwise
  alone. A weighted sum (R3-SQL's combination) is bounded before reading any target: with pair-difference correlation ρ 0.83–0.85
  (tool calls) / 0.64–0.72 (SQL) on the fit sets, the Gaussian optimum d* = √((d₁² + d₂² − 2ρd₁d₂)/(1 − ρ²)) adds ≤ +0.001 AUROC
  there, about +0.006 on BFCL. Not run.
- The untrained model with this prompt is near chance (0.60 / 0.52); P4 refuted (cross-fitted 0.9 / 1.4 below the bound, which assumes
  one separation for all pair kinds).
- Where the tool-call pipeline still loses on BFCL (cascade + pointwise selector, base / C1tc N, share of request-seeds; `nlp_data/scratch/tc_headroom.py`):
  no right answer among N, P, d at a multi-answer fallback 5.6 / 4.7%; N and the peer agree on a wrong call 3.4 / 2.8%; the verifier
  misses a right answer that is there 2.3 / 3.2%; N fails its check and d is wrong 2.1 / 1.8%. Any verifier format is worth at most
  the 2.3–3.2 points it misses; the larger losses need a right candidate or a check of agreement.
Decision (registered): P1 refuted → the format's gain is SQL's (results judged under database shift); tool calls keep the pointwise
verifier (SEL-TC, SEL-TC2). Goal link: no change in accuracy or tokens on tool calls; the verifier format is task-dependent, and the
per-kind split says which: a contrast view helps where answers differ in content of the same kind, hurts where one answer is to do
nothing. Next: SEL-PW-W (running, 1297161) decides the word problems.

## 2026-11-02 06:0x UTC: SEL-PW-W (pre-registered): on word problems the pairwise verifier is worse than one-at-a-time — the verifier line closes on all three task types
Why: SEL-PW's registered follow-up. SEL-W's verifier (V2) does not choose among word programs; side by side, the two formulations differ
in a few places and the question becomes which reading is right there. Same pool (1,029 OptMATH-Train problems), backbone, loss.
- Pairwise − V2 AUROC, four target cells pooled: −0.073 [−0.114, −0.034] (P1 refuted the other way; MAMO −0.10 / −0.08, both
  significant); selector − cascade, no cell above 0 (P2 refuted); no gain on pairs that differ in few lines (P3 refuted).
- Raw cases: both verifiers order by the printed value. Right in 81% / 85% (pairwise / V2) of pairs where the right value is the
  larger, 36% / 51% where it is the smaller; by objective direction, 71% / 80% when the right value is the more constrained one, 38% /
  50% when it is the more optimistic. The wrong programs are other readings of one sentence ("for every 3 hours … at least 2 units …
  combined value at least 15": a sum constraint or a ratio; "difference at least 50": X − Y or |X − Y|), which neither format resolves.
- Pattern across SEL-PW / -TC / -W: the pairwise judge amplifies a surface prior (SQL untrained: the wider query; tool calls: a call
  over an abstention; word: the more constrained value). Training removes it only where the right/wrong difference is a recurring
  convention (SQL), as pairwise judges' susceptibility to distractors predicts (2504.14716).
- Where any selection or accept-step change could still pay (stored rows, perfect information): flagging every agreed wrong answer
  and taking d where d is right adds at most 0.5–0.8 (tool calls), 0.9–2.4 (SQL) and 0.4–0.7 points (word problems) before tokens;
  the verifier's misses at the fallback are 2.3–3.2 points on tool calls. The remaining loss is answers no call produces
  (`nlp_data/scratch/accept_headroom.py`, `tc_headroom.py`).
Decision (registered): P1 refuted → the word boundary stands as SEL-W left it, now for both formats. Goal link: the method per task is
unchanged — SQL: cascade + pairwise verifier; tool calls: fitted call policy + pointwise verifier; word: XPEER's cascade. Selection
is near its limit on all three; further gains need answers the current calls do not produce.

## 2026-11-02 07:4x UTC: SEL-AB (pre-registered): offering "no call" to the tool-call verifier loses — the verifier prefers abstaining whatever the request
Why: on BFCL half of the fallback sets with no right candidate are irrelevance requests where every call invented one; the no-call
answer costs nothing, so the verifier was offered it wherever it chooses (bound +4.5 / +3.1 points).
- AB − SEL-TC's pipeline −0.75 [−1.38, −0.08] (base N), −0.45 [−1.01, +0.11] (C1tc); − SEL-TC2 −1.45 / −1.18 (P1, P2 refuted).
  Irrelevance requests gain +1.86 / +1.50, the others lose −2.60 / −1.95 (P3 refuted); offering it also at agreement adds nothing (P4).
- Raw cases: no call chosen on 806 / 629 request-seeds, right on 273 / 166, wrong on 533 / 463 relevant requests (268 / 210 where the
  verifier had chosen the right call: "What is the musical scale associated with C sharp major?" with `musical_scale` offered).
- Mechanism: the verifier ranks a right no-call answer above a wrong call in 95–97% of BFCL pairs, but a right call above a wrong
  no-call answer in only 27%; its score of "[]" carries no information about the request (AUROC 0.48 BFCL, 0.40 held-out ToolACE).
  Its pool taught a blanket preference: an abstention was a candidate in 305 of 1,267 training requests and right in 258; the 257
  no-gold requests where every model invented a call had no right answer and were dropped. Calibrated on BFCL itself (cross-fitted)
  the selector gains only +0.26 / +0.17: information, not the held-out prior.
Decision (registered): P1 refuted → the tool-call method is unchanged (SEL-TC2). Next (SEL-AB2, pre-registered, job 1300162): the same
verifier recipe trained on the choice sets AB offers ("[]" in every request's pool: 4,684 requests, no call right in 515). It needs a
relevance AUROC of about 0.95 inside the sets where every model invented a call to beat SEL-TC2 (derived from SEL-AB's counts).

## 2026-11-02 14:5x UTC: SEL-AB2 (pre-registered): a tool-call verifier trained with "no call" in every choice set judges relevance — +1.1 / +1.0 over its pipeline, unresolved against SEL-TC2
Why: SEL-AB lost because the verifier rated "[]" the same on every request; its pool never put "[]" against a right call. SEL-AB2
trains the same recipe on the sets it is offered at deployment ("[]" in every pool; 4,684 requests) and chooses the checkpoint on
held-out ToolACE (s450: within-question AUROC 0.915 against SEL-TC's 0.605).
- AB2 − SEL-TC's pipeline +1.12 [+0.61, +1.65] (base N), +0.99 [+0.56, +1.43] (C1tc) (P1 holds); − SEL-TC2 +0.42 [−0.12, +0.98],
  +0.25 [−0.22, +0.71] at 0.2k fewer tokens (P2 refuted). "[]" AUROC for 'no call is right' on BFCL 0.818 (was 0.476); relevant
  requests −0.48 / +0.09 (were −2.60 / −1.95) (P3 holds); call ranking +0.024 [+0.009, +0.039] (P4 holds).
- Raw cases: no call chosen on 403 / 231 request-seeds, right on 237 / 123 of the 431 / 289 irrelevance request-seeds SEL-TC got wrong,
  and costing a right call on 63 / 34 (SEL-AB: 268 / 210). On 71 / 33 irrelevance requests the selector now takes an invented call over
  a model's own "none". "[]" minus the best call's score separates no-call requests with AUROC 0.96.
- Against the derivation: the no-call part (+1.67 / +0.85) matches a binormal Bayes threshold at AUROC ≈ 0.92; the operating point is
  below what the relative score's 0.96 allows, because the no-call prior comes from held-out ToolACE (14% of requests need no call;
  BFCL 32%) and the missed requests are those where every call invented a function.
- Related work: ToolRM (2509.11963) trains with 10k irrelevance examples and still reports a slight rise in irrelevance errors;
  here "[]" stands against every call the verifier ranks.
Decision (registered): P1 holds, P2 refuted → the method stays SEL-TC2; next (SEL-TC2-AB, pre-registered, job 1301891 scoring) the
no-call answer at SEL-TC2's stop. Derived expectation +0.3 to +0.95 / +0.6 to +0.9 over SEL-TC2 (interval ±0.5).

## 2026-11-02 15:1x UTC: SEL-TC2-AB (pre-registered): "no call" at the call policy's stop — the new tool-call method, 87.5% / 88.0% on BFCL
Why: SEL-TC2 gains by calling more, AB2 by answering no call where every call invented a function; offered at SEL-TC2's stop with
the retrained verifier (selab2_s450), the two should add.
- TC2-AB − SEL-TC2 +0.89 [+0.47, +1.36] (base N), +0.28 [−0.16, +0.72] (C1tc) at the same tokens (P1 holds); the verifier swap
  alone −0.03 / −0.06 (P3 holds); TC2-AB − AB2 +0.47 [+0.09, +0.86] / +0.03 (P4 holds); relevant requests lose −0.70 / −0.55
  against the −0.5 bound (P2 refuted). Derived offer gain +0.86 / +0.45, observed +0.92 / +0.34.
- Raw cases: no call chosen on 355 / 249 stops, right on 175 / 103 irrelevance request-seeds, wrong on 72 / 58 relevant ones where
  SEL-TC2 was right; mostly where the planner stopped with 4–6 disagreeing passing calls (semantic-entropy-like signal, Farquhar et
  al. 2024), the verifier deciding (score term +1.73 for right no-call choices, +0.42 for wrong ones).
- Diagnostics with BFCL labels read: no constant on the no-call logit adds more than +0.1 (the label-shift offset +1.06 loses
  −0.4 / −0.5), a separate weight on "[]"'s score at most +0.3: the prior is not the remaining cause (the derived next step for P1
  refuted would have been wrong). Left: a right answer in the stop set not chosen 6.7 / 6.3% (about half of sampled irrelevance
  misses have a call that looks right — BFCL label convention), no right answer among the five calls 4.5%.
Decision (registered): P1 holds → TC2-AB is the tool-call method; PROJECT, REPORT, PROPOSAL (both languages) updated.

## 2026-11-02 16:5x UTC: ACE (pre-registered): the tool-call method holds on ACEBench, a benchmark never used for a decision
Why: every tool-call choice since SEL-TC was tested on BFCL's 3,482 requests (six pre-registered looks); the method needed a test
where nothing was chosen. ACEBench (2501.12851, MIT), 973 English single-call requests (12 normal categories, 150 special ones
where no call is right), BFCL's prompt, nothing refitted (planner, β, verifiers as fitted on held-out ToolACE).
- TC2-AB 78.6% / 79.5% at 0.71k / 0.63k tokens vs the default's 74.0% at 0.49k (base / C1tc quick calls): − default +4.44 [+2.93,
  +6.10] / +5.38 [+3.89, +6.98] (P1 holds), − cascade +3.81 / +4.26 (P2 holds), − SEL-TC2 +2.09 [+1.23, +3.05] / +0.96 [+0.17,
  +1.82] (P3 holds), +15.8 / +9.1 points on the no-call requests (P4 holds). All larger than expected; the no-call part was
  mispredicted (+0.4 / +0.1) by scaling with the share of no-call requests, where what matters is that the quick calls almost
  never abstain on incomplete / error-param requests (0–4%), so the offered "[]" is often the only right answer in the set.
- The gain is in special-incomplete (84.0% vs 49.3%), error-param (26.0 vs 17.3) and irrelevant (100 vs 96.0); the normal
  categories hold within ±1.3 except preference (−3.4: the five calls fill profile values differently, the planner's no-call
  prior at a five-way disagreement outweighs the verifier). Wrong no-call answers fall where every call is wrong anyway (81 / 69,
  SEL-TC2 right on 8 / 5).
- Not registered: AB2 (verifier with "[]" at the cascade's fallback, no call policy) is as accurate at half the tokens (TC2-AB −
  AB2 −0.24 / −0.23, n.s.; BFCL +0.47 / +0.03): the call policy's extra thinks are a BFCL result.
- Left: a right answer in the stop set not chosen 9.5–9.7% (error-param calls the verifier prefers to "[]"), no right answer among
  the five calls 9.2–9.3%.
Related: Relign (2412.04141), When2Call (2504.18851) train the generator to defer; ToolRM (2510.26167) reports Best-of-16 on
ACEBench's normal split only. Decision (registered): the tool-call claim is stated on BFCL and ACEBench; TC2-AB stays the method.
Goal link: exact tool calls at the fewest tokens — the cheapest pipeline that holds out on both benchmarks is the quick calls, the
peer and the verifier with "no call" among its choices.

## 2026-11-02 20:0x UTC: SEL-RM (pre-registered): a published reasoning reward model loses to our scalar verifier as the tool-call selector
Why: what is left of the tool-call method's loss is the verifier's information; the strongest published alternative is ToolRM
(2510.26167), a 4B thinking judge trained with RL on 30K tool-call preference pairs. Judged every pair of answers in TC2-AB's stop
sets (held-out ToolACE, BFCL, ACEBench; 59,184 judgments in both orders, ~1.0k output tokens each; its own TRBench template).
- RM (argmax of win share) 79.2% / 80.9% on BFCL at 2.7k / 2.5k tokens vs TC2-AB 87.5% / 88.0% at 0.48k / 0.43k: −9.5 / −8.2 utility;
  knockout −8.8 / −7.6; ACEBench −6.3 / −5.9 and −5.5 / −5.1; accuracy alone −4.4 to −8.4 points (P4 holds).
- Combined with our score, the judge gets weight 0 on held-out ToolACE (P3 refuted): it adds nothing we lack.
- Where each is stronger: two calls, the judge (right first 0.795 vs 0.736 BFCL, 0.786 vs 0.762 ACEBench; P1 holds); call vs no
  call, ours (balanced 0.90 vs 0.50; it prefers a wrong call to a right no-call answer in 98–99.8% of pairs; P2 holds).
- Why: its 29,500 training preferences all choose a call; its template reads "I cannot complete" as fabrication whenever a related
  function exists (raw reasoning, 116 re-run judgments). On held-out ToolACE its call / no-call judgments have likelihood ratio 1.01.
- Not registered, fitting set only: its call-vs-call judgments alone get weight 0.2 and +0.1–0.2 points in sample, below the
  0.15–0.25 utility a knockout among calls costs.
- Found and fixed before the final analysis: 502 pairs (1.7%) showed the judge a bracket-less or fenced call as the no-call reply;
  re-judged. A 44k-judgment preview before the fix had P1 refuted on ACEBench (0.798 vs 0.839).
Related: IBM's ToolRM outcome models (2509.11963) report a bias toward calling; ToolRM's own Table 6 finds a scalar model on the same
data better than the reasoning one; When2Call (2504.18851) documents over-calling. Decision (registered): the scalar verifier is the
tool-call verifier against the reasoning RM too; the reasoning-verifier direction closes for tool calls; RM / RM-KO in REPORT §6.
Goal link: exact tool calls at the fewest tokens — a 1k-token judgment per pair costs more than the most it could add; the open
question is whether the judge's call-vs-call edge is its data, testable at zero output tokens (SEL-DATA, running).

## 2026-11-03 07:3x UTC: SEL-G-TC (pre-registered): the tool-call verifier carries unchanged to three other generators — +1.6 over each cascade on BFCL
Why: the tool-call verifier was trained on Qwen3-8B's answers and tested only on them, so "the tool-call method" was one generator's.
Their cascades leave as much room (oracle over the choice sets − cascade 5.9–7.3 points). Nothing refitted (verifier selab2_s450, π
and β from Qwen3-8B's held-out ToolACE sets); AB = the cascade with the verifier choosing among the passing answers and "[]".
- AB − cascade +1.56 [+1.08, +2.02] (Qwen3-14B-AWQ), +1.63 [+1.24, +2.08] (Qwen3.5-9B), +1.56 [+1.13, +2.02] (gpt-oss-20b); AB −
  each generator's default +1.21 / +3.61 / +2.49 (all significant); AUROC 0.902 / 0.888 / 0.887 vs Qwen3-8B's 0.894 (P1–P3 hold).
- For Qwen3-14B-AWQ, where the peer cascade alone did not beat the default (−0.35), the pipeline does (+1.21).
- Same mechanism as on Qwen3-8B: right "[]" on irrelevance requests (1.1–1.7 per 100 request-seeds), right calls for the fallback's
  wrong ones (0.6–1.2); losses "[]" over right calls (0.5) where BFCL accepts several spellings of a value.
- Not registered: the verifier's score alone beats the structural prior + β z in all four rows (+0.2 to +1.0), even with the prior
  refitted on BFCL's halves; with SEL-TC's weaker verifier the prior helped. Noted, not acted on.
Related: AgentRM (2502.18407) reports a reward model trained on one policy's states transferring to others; reward models agreeing in
distribution can disagree on another policy's outputs (Eisenstein et al. 2023, underspecification) — here they do not. SEL-G showed
the same on SQL. Decision (registered): AB is part of the tool-call method for every generator tested; the call planner stays a
Qwen3-8B result (needs the generator's held-out ToolACE calls). Goal link: exact tool calls at the fewest tokens for any generator —
+1.6 accuracy points at no extra output token.

## 2026-11-03 08:3x UTC: SEL-PW-G (pre-registered): the pairwise SQL verifier replicates at three other generators — +0.58 over the pointwise one
Why: SEL-PW switched the SQL fallback to the pairwise verifier on a narrow result for Qwen3-8B alone (+0.27 [+0.000, +0.56]); SEL-G's
other generators had the pointwise one. A narrow result that changed the method needed a replication before stating it for every
generator. Same verifiers, unchanged; nine cells (Qwen3-14B-AWQ, Qwen3.5-9B, gpt-oss-20b × BIRD dev, Spider test, Spider dev).
- Pairwise − pointwise selector, pooled +0.58 [+0.41, +0.76] (P1 holds); every generator above 0 (+0.55 to +0.60), no cell below;
  AUROC +0.037 [+0.025, +0.050] (P2 holds). Selector − cascade with the pairwise verifier +1.3 to +3.1 points per cell.
- Stronger than the result it replicates (twice Qwen3-8B's gain, BIRD dev included), at the same AUROC gain.
- Raw: wins are content (name vs code column, the join path the question names, no extra column, LIMIT 1 for "the most"); losses
  include output-column order the graders compare and COUNT(*) vs COUNT(DISTINCT).
Related: CHASE-SQL (2410.01943) and Pairwise RM (2501.13007) prefer pairwise selection; here, with candidates, backbone, data and loss
fixed, the format alone adds +0.6 at other generators' fallbacks. Decision (registered): the pairwise verifier is the SQL fallback's
verifier for every generator tested. Goal link: exact SQL at no extra output tokens — +0.6 more accuracy for 5–23% more prefill.

## 2026-11-03 09:1x UTC: SEL-DATA (pre-registered): public tool-call preference data does not close the verifier's loss — every arm loses
Why: the verifier's information is what is left of the tool-call method's loss; the reasoning judge orders BFCL's calls better (0.795
vs 0.736) and its scalar ablation suggests the edge is its data. Three arms added to SEL-AB2's training: ToolPref (8,721 call-vs-call
pairs), When2Call (2,868 call-right + 950 no-call-right), both.
- TC2-AB utility − selab2_s450, BFCL base / trained: TP −0.49 / −0.05, W2C −0.35 / −0.34, ALL −0.48 / −0.08; ACEBench −0.72 / −0.48,
  −0.03 / −0.27, −0.48 / −0.55. No interval above 0 anywhere (P1–P3 refuted; P4 by arm W2C only).
- None gets the judge's call-vs-call edge (BFCL 0.691–0.728 vs the judge's 0.795 and selab2's 0.736).
- Raw: ToolPref teaches its sources' conventions — fill optional arguments (`include_completed=True`), bare city names ("Campbell"
  over BFCL's "Campbell, CA"), call rather than decline; When2Call moves the literal "[]" up on every request and pushes written
  refusals down (3:1 call-right, no-call always "[]").
- Coverage (diagnostic): on ACEBench at most ~130 of 549 no-right-answer request-seeds look reachable by more calls (≤ 2 points); the rest
  are values never stated in the request or the benchmark's format.
Decision (registered): selab2_s450 stays; the remaining verifier loss is not closed by public preference data — other conventions, and
in-convention ToolACE data is used up. Goal link: exact tool calls — what is left is mostly benchmark convention, not a missing signal.

## 2026-11-03 11:3x UTC: SEL-CL (pre-registered): fit the selector for the choice it makes — +0.5 at AB and +1.0 at TC2-AB's stop on ACEBench
Why: the tool-call selector (logit prior + β z) fitted β on each answer's own right / wrong label. Sets where every answer is wrong (37%
of the fitting sets) cannot be explained by a within-set score, so they pull β toward 0 (attenuation under omitted set-level
heterogeneity; Mood 2010). For a choice, the derived fit is the conditional logit: log prior + β_CL z, with β_CL from the set-choice
likelihood (McFadden 1974; Chamberlain 1980). On the fitting set β_CL is 1.9–2.0 against 1.2–1.3, and the Bernoulli fit did not even
beat the score alone there.
- ACEBench, a fresh test: three more generators were generated for it (Qwen3-14B-AWQ, Qwen3.5-9B, gpt-oss-20b), and Qwen3-8B's cells
  were never read with CL or the score alone.
  - AB, five cells pooled: **+0.52 [+0.30, +0.77]** (P1).
  - TC2-AB's stop: **+1.04 [+0.48, +1.59]** (P2).
  - CL − score alone: +0.20 [−0.28, +0.72] (P3).
- BFCL: AB +0.54 [+0.39, +0.70] with all five cells above 0 (P5); the stop +0.54 [+0.27, +0.82].
- At BFCL's stop the score alone loses to CL by 0.86: the planner's prior matters, its weight was wrong.
- The tool-call method with the CL fit:
  - BFCL: 88.3% / 88.3% (was 87.5% / 88.0%).
  - ACEBench: 79.6% / 80.6% vs the default's 74.0% (+5.4 / +6.5 utility; was +4.4 / +5.4).
- P4 refuted: on ACEBench, AB beats each other generator's cascade (+2.7 / +2.7 / +3.3). It beats the default for Qwen3.5-9B and
  gpt-oss-20b, not for Qwen3-14B-AWQ (+0.65 [−1.00, +2.32]; its default is the strongest, 76.5%).
- Raw: the old fit let two agreeing calls outvote a much higher score (an unrequested `include_follow_up: false`, "Tokyo, Japan"
  for "Tokyo", `weight_kg: -5.0` agreed while the quick model declined). On ACEBench CL is right in 103 changed sets, the old fit in 27.
Decision (registered): the CL fit replaces the Bernoulli fit at AB (every generator) and at TC2-AB's stop. SQL is unchanged (both fits
give the same β there). Goal link: exact tool calls at no extra tokens — the same verifier, weighted for the decision it makes.

## 2026-11-03 13:4x UTC: SEL-PW-AB (pre-registered): the pairwise tool-call verifier, trained with "no call" in every set, does not beat the pointwise one
Why: SEL-PW-TC's pairwise verifier ordered calls better but preferred any call to declining; SEL-AB2 had fixed that for the pointwise
verifier by putting "[]" in every training set. Same fix, pairwise format.
- Held-out ToolACE AUROC 0.920 (final) vs 0.915.
- AB on BFCL: +0.02 / −0.09 (base / trained quick calls); ACEBench +0.07 / −0.31. All intervals include 0, also with the set-choice
  fit and for the three other generators (P1–P3 refuted, P4 holds).
- Orderings on BFCL: call vs call 0.764 vs 0.741, right call over wrong "no call" 0.963 vs 0.893, but right "no call" over a wrong
  call 0.797 vs 0.893. It trades right calls on relevant requests for invented calls on irrelevance requests (79 vs 71 and 24 vs 58).
Decision (registered): selab2_s450 stays. For tool calls the pairwise format does not pay, with or without "no call" in training; for
SQL it does. Goal link: the tool-call verifier is at what its pool teaches; what remains is coverage and benchmark convention.

## 2026-11-03 15:1x UTC: MT-SEL (pre-registered): a verifier trained on BFCL multi-turn labels, choosing among turn rollouts, beats thinking at turn 0
Why: in agent loops every cheap-first rule lost to thinking at every step (MT, MT-V), and MT-B put thinking at the limit of the free
signals (visible failure, agreement of end states). On SQL and single tool calls a trained verifier choosing among answers already
made beat that kind of limit (SEL, TC2-AB).
- Two Qwen3-8B LoRA verifiers, each trained on one half of the scenarios' turn-0 rollouts (pairwise within a turn), score the other
  half; the choice among the quick turn N, the peer's quick turn P and the thinking turn T uses the set-choice fit.
- SEL3 − T utility at turn 0: **+5.89 [+3.62, +8.24] / +8.77 [+6.66, +10.89] / +5.61 [+3.65, +7.59]** (Qwen3-8B / Qwen3-14B-AWQ /
  Qwen3.5-9B; 77.6 / 80.0 / 79.7% vs 71.5 / 71.0 / 73.9% at 1.2–1.5× T's tokens). Within-set AUROC 0.838 / 0.912 / 0.842.
  The gate (N kept when its score clears τ, else T) +0.84 / +1.59 / +1.84. The single-turn verifier selab2_s450 already gains, the
  trained ones +3.2 to +4.9 more. P1–P4 hold.
- The gains are mostly the peer's or the model's own quick turn that recovered from an error and finished, where thinking gave up or
  over-ran; every category gains (+3.8 to +10.9 accuracy).
Decision (registered): the online arm (the choice at every turn, verifier retrained on later turns too) is pre-registered next; the
agent-loop method stays "think at every step" until it is in, since MT-V's turn-0 room did not carry. Goal link: the first signal
that beats thinking in agent loops.

## 2026-11-03 17:2x UTC: exploratory (stored rows, development sets only, decides nothing): three algorithmic checks scoped for a second track — none has room
Purpose: scope label-free checks a teammate (algorithms background, no LLM work) could own; development sets only, so later
pre-registered tests on held-out sets stay clean. Scripts in `nlp_data/scratch/` (`sql_subdb.py`, `prov_probe2.py`).
(1) **SQL, agreement on sub-databases** (BIRD dev, Qwen3-8B quick ← Qwen3.5-9B quick, seeds 1–3): of 2,062 accepted pairs (both pass,
same rows) 391 are wrong; 291 of those are different query texts. Both queries were run on 4 sub-databases per database (half of each
table's rows by a seeded rowid hash, then foreign-key orphans removed); equivalent queries agree on every instance. Flagged: 2.0% of
accepted wrong pairs vs 2.5% of accepted right ones — the shared wrong answers are the same meaning, not a coincidence on one database.
Ceiling even with a perfect flag: the default is right on 22.7% of the 291, about +1 utility. Related: DPC (2604.15163) builds a
minimal distinguishing database for *disagreeing* candidates; test-suite accuracy (Zhong et al. 2020) for grading.
(2) **Word problems, number provenance** (x3 dev, 3 seeds; label numbers such as "Product 1" excluded): the share of statement numbers
that appear as program literals separates passing right from wrong programs at AUROC 0.55–0.56 where the peer agrees (right 86–87%
when every number is used vs 72–78% when not) and 0.60–0.66 where it disagrees; "invented" literals are uninformative (0.42–0.47).
(3) **Word problems, template reuse:** near-duplicate statements once numbers are masked (token Jaccard ≥ 0.8) are 2 of 245 (nl4opt),
0 of 100 (IndustryOR), 0 of 652 / 19 of 211 (MAMO easy / complex): reusing a checked program by number substitution has no room here.
Reading: on these tasks the passing wrong answers are misreadings shared in meaning, which structural checks of the answer do not see;
the suggested teammate track goes where the room is (agent loops: new environments as a held-out test).

## 2026-11-03 19:2x UTC: MT-SEL-ENV (pre-registered): the turn-0 verifier keeps its gain over thinking in BFCL environments it never saw
Why: MT-SEL's halves shared all eight BFCL environment classes; a verifier could have learned what a right turn looks like in each.
The split was computed, not chosen: of the 127 two-group partitions of the classes, the one maximising the smaller group's count of
single-group items (228 / 239 items; 130 mixed dropped). Verifier, set-choice fit and gate threshold all come from the other group.
- SEL3 − T +3.40 [+1.41, +5.45] / +3.86 [+1.36, +6.22] / +2.97 [+0.32, +5.47] (Qwen3-8B / Qwen3-14B-AWQ / Qwen3.5-9B; 76–79% right
  vs 72–75%); within-set AUROC 0.785 / 0.841 / 0.808. P1, P2 hold.
- Cost of unseen environments (with ~25% less training data): −2.55 [−3.62, −1.40] pooled against the scenario split on the same
  items (+4.7 / +8.2 / +5.0, AUROC 0.84 / 0.91 / 0.84).
- The gate (keep N when its score clears a threshold) does not transfer: −4 to −11 against thinking (+0.8 to +1.4 within
  environments). The fitted set choice does.
Decision (registered): the turn-0 claim holds in unseen BFCL environments at about half the size. The online arm (MT-SO, running)
gets an environment-held-out run if it holds. The generated environment of the second track (SIDE-ENV) is the test beyond BFCL's
own classes. Goal link: the agent-loop gain is not a memorised environment.


## 2026-11-04 00:4x UTC: proposal files moved into `proposal/` (user: a folder for the proposal files; no results)
- `git mv`: PROPOSAL.md, PROPOSAL_ko.md, Proposal_Team5.pptx, Proposal_Team5_v2.pptx, PROPOSAL_slides_full.pptx and
  docs/notes/PROPOSAL_CORE_DRAFT.md into `proposal/`; docs/archive/ (the earlier proposal versions) is now `proposal/archive/`.
- Figures stay in `figs/`, which the proposal, the report and the README share; the proposal's links now point to `../figs/`.
- `poc/make_slides.js` writes and `poc/export_slide_figs.py` reads the decks in `proposal/`.
- Paths updated in README, PROJECT, docs/README, docs/REPORT, docs/SLURM_HANDOFF, docs/SLURM_PROMPT and docs/notes/REPORT_OUTLINE.
  Dated logs (this file, HANDOFF.md) and the pre-registrations keep the old paths as written.

## 2026-11-04 00:4x UTC: `proposal/` moved into `docs/proposal/`; the old servers' HANDOFF.md into `docs/` (user: proposal folder inside docs, reorganize if needed; no results)
- `git mv proposal docs/proposal` and `git mv HANDOFF.md docs/HANDOFF.md`. The repository root now holds only PROJECT.md, README.md,
  bench.py and the folders.
- The proposal's links point to `../../figs/`, `../../README.md` and `../FINDINGS.md` (all checked to resolve);
  `poc/make_slides.js` and `poc/export_slide_figs.py` use `docs/proposal/`.
- Paths updated in README (its file list now also names docs/proposal/ and side/), PROJECT, docs/REPORT, docs/SLURM_HANDOFF,
  docs/SLURM_PROMPT and docs/notes/REPORT_OUTLINE. docs/README indexes every document in docs/.

## 2026-11-04 01:4x UTC: proofs as side work, exploratory (user: side work may use GPUs; test and suggest ideas on proofs)
- **Lean budget per statement (stored PL1/PL3 attempts, offline).** Best fixed split vs a per-statement oracle (λ = 0.5): 20.1 → 31.3
  (gpt-oss-20b), 23.0 → 36.3 (gpt-oss-120b), −0.1 → 11.1 (Qwen3-8B). Nearly all of it is not spending on statements no attempt
  ever proves (skip-the-never-solved oracle 30.7 / 35.3 / 10.6).
  - After 2 failed cheap attempts, a later success is predicted by the failed attempts' output tokens (AUROC 0.70 / 0.70 / 0.83,
    fewer tokens → solved later) and by the statement's category (mathd: 0.65–0.72). Lean's error types predict little (0.45–0.55).
  - Not pursued: per-problem adaptive compute from Lean feedback is published (Optimizing the Cost-Quality Tradeoff of Agentic
    Theorem Provers in Lean, 2606.04883: −25.8% compute at matched accuracy, Goedel-Prover-V2-8B, PutnamBench subset).
- **Natural-language proofs: what a free computational check could catch.** Open Proof Corpus (2506.21621; 4,934 human-graded proofs
  by frontier models, downloaded to nlp_data/proof/opc). Of the 2,825 proofs every judge marked wrong, the feedback names:
  - a missing justification in 22%;
  - a wrong final answer in 15%;
  - a false claim or a counterexample in 10%;
  - no solution in 5%;
  - nothing in 51% (keyword counts).
  A read of 50 random wrong proofs agrees: 29 gaps or no rigour, 9–10 wrong answers, 5–7 numerically refutable claims (e.g. "if a_k
  is even so is a_{k+1}", a_k = 6 gives 15; a reflection that maps B to C only when AB = AC).
- Next: SIDE-PF, a model-written counterexample search per proof (`side/proof_falsify.py`); dev smoke job 1312455 on 60 generic proofs
  (30 wrong, 30 right; Qwen3-8B without and with thinking) before the pre-registration. Goal link: a free check for proofs, the one
  math type where the project has none.

## 2026-11-04 02:2x UTC: SIDE-W (PREREG_SIDE.md): a sub-database witness does not help the trained pairwise SQL verifier; side project B closes
- The witness verifier (SEL-PW's recipe, prompt plus witness; checkpoint selwit_s150) equals SEL-PW on all six target cells:
  AUROC pooled −0.002 [−0.014, +0.009] (base N) and +0.003 [−0.010, +0.016] (trained N); selector +0.05 / −0.02, intervals across 0.
  P1–P3 refuted; coverage P4 holds (98.4% of target pairs, median 3 rows).
- Raw: the witnesses are right and readable, but the verifier's preferred query flips in 9.4% of requests with a witness, against
  13.0% on requests whose prompts are identical (retraining alone). Shown to SEL-PW's adapter without training, the witness lowers
  AUROC (−0.014 [−0.027, −0.001]).
- Decision (registered): the SQL fallback keeps SEL-PW; side project B closes (constructed witnesses would matter for 1.6% of pairs).
  Goal link: the fallback's room (+5 to +6 points) still needs a signal the 8B verifier can use; a row-level difference is not it.

## 2026-11-04 03:1x UTC: SIDE-PF dev (exploratory, 60 OPC generic proofs, job 1312455): a counterexample search over a proof's claims does not separate right from wrong proofs
- Qwen3-8B writes one test program per proof (`side/proof_falsify.py`). Flagged: wrong proofs 11 / 30 vs right proofs 9 / 30
  without thinking (905 tokens); 6 / 30 vs 5 / 30 with thinking (9.5k tokens; 24 of 60 runs stopped at the 12k cap without a program).
- Raw (the 14 flagged right proofs): the program tests something the proof does not claim.
  - It tests "infinitely many n" at one n (E_10(27) < E_9(27)).
  - It tests outside the stated hypotheses or at a boundary the proof excludes (n = 3, n = 91, (0, 0, 1)).
  - It misreads a construction, or prints a template (`n={n}`).
  Rerunning the code cannot fix a misread claim.
- Decision: the proof-level check is not pre-registered (no separation on dev). The narrower check is tested instead: a statement
  alone, before any proof. BrokenMath (2510.04721; its mitigations are prompting, self-confidence, best-of-n and iterative agents and
  fine-tuning, none of which computes) has competition statements perturbed to be false. The dev smoke runs on 40 false and 40 true
  statements from its train split (job 1312685).

## 2026-11-04 03:4x UTC: Lean, related-work check (user: can we improve in Lean more than related works?): no; the proof direction's novelty corrected
- Accuracy: miniF2F test is near saturation for heavy systems (Seed-Prover 243 / 244; Kimina-Prover-72B 92.2%; Goedel-Prover-V2-32B
  88.1% pass@32, 90.4% with self-correction). Small trained provers are far ahead of our harness: Goedel-Prover-V2-8B 84.6% pass@32
  (ours with the same model 76.6%); Pythagoras-Prover-4B 86.1% pass@32 (2606.12594). These gains come from training (data synthesis,
  curricula, RL, self-correction), beyond a course budget of RTX 3090s.
- Cost: the project's proof finding (cheap attempts first, think after; PF, PL1–PL3) is the direction of EconProver (2509.12603, ACL
  2026: learned chain-of-thought switching at a fraction of the chain-of-thought tokens). Per-problem early stopping from Lean feedback
  is 2606.04883. Our runs measure the same rule for general models without training.
- Recorded in REPORT §5.8 and PROJECT (direction 1) as a measurement, not a new method. No new Lean run: none of the open questions is
  new against this work at our scale. Goal link: the proof track's remaining contribution is a check where none exists (SIDE-PF
  statements, BrokenMath).

## 2026-11-04 04:5x UTC: SIDE-PF statement dev (exploratory; BrokenMath train, 40 false + 40 true statements, Qwen3-8B): reasoning already separates; Lean with Qwen3-8B as translator compiles almost nothing
On the 64 items that are statements to prove (34 false, 30 true):

| arm | false flagged | true flagged | tokens |
|---|---|---|---|
| verdict, thinking (`--verdict --think`) | 33 / 34 (97%) | 5 / 30 (17%) | 4.4k |
| counterexample program, thinking | 27 / 34 (79%) | 7 / 30 (23%) | 8.3k |
| both say false | 27 / 34 (79%) | 2 / 30 (7%) | 12.7k |
| program, no thinking | 11 / 34 | 7 / 30 | 0.9k |
| verdict, no thinking | 26 / 34 | 14 / 30 | 33 |

- The two true statements both arms flag have wrong program counterexamples (a strategy said to win with probability 0.5; a
  geometry configuration that does not match the statement).
- The thinking verdict is BrokenMath's own prompt mitigation ("validate the problem first"), so the statement check adds nothing new.
  The program helps only by cutting false flags (17% → 7%) at +8k tokens, which pays only when true statements dominate.
- **Lean arm** (`side/lean_statement.py`: Qwen3-8B translates, Plausible searches; jobs 1312792 / 1312794 translate, 1312802 /
  1312860 check):
  - quick translations: 60 of 74 ill-typed, 13 untestable (ℝ), 1 counterexample, on a true statement whose translation made `n!` a
    variable;
  - thinking translations (4.5k tokens): 67 of 78 ill-typed, 9 untestable, 2 testable, 0 counterexamples.
- Decision: the statement check is not pre-registered; it is recorded as dev only. The Lean arm closes with this translator. The user
  re-scoped proofs to hard proofs such as geometry (statements Lean can check are close to the computational problems), so the
  proof track continues with SIDE-PG: numerical checks of geometry proofs, guarded by the problem's own conclusion (dev job 1312912).

## 2026-11-04 06:3x UTC: SIDE-PG geometry dev (exploratory; 57 OPC geometry proofs, 38 wrong / 19 right, 15 problems; Qwen3-8B): no recall; the proof track turns to translation + a symbolic engine
- The check (`side/proof_falsify.py --geometry`, job 1312912): a program builds 8 random instances of the figure, checks the
  problem's own conclusion (instances where it fails are discarded) and each claim of the proof; a claim is refuted when it fails on
  every remaining instance (at least 3).
- First reading showed every program as a bad figure: Qwen3-8B writes `INSTANCE 3: {...}`, which the parser did not accept. The parser
  is fixed and the stored programs were re-run (outputs are now stored).

| arm | wrong flagged | right flagged | program ran and the figure held | tokens | cut by the length cap |
|---|---|---|---|---|---|
| thinking (16k cap) | 0 / 38 | 0 / 19 | 22 / 57 | 12.7k | 20 / 57 |
| quick (4k cap) | 1 / 38 | 0 / 19 | 2 / 57 | 2.7k | 20 / 57 |

- The one flag is a Putnam convex-set problem (putnambench_497), not plane geometry; its "refuted" claim is the program's own bound.
- Why there is no recall: the judges' feedback on the 38 wrong proofs names a false concrete geometric fact in 6 (generic_1304–1307,
  best_of_n_234–235: an angle claim, CK = CL, ∠CPB = ∠CPA, a symmetry, directed angles, AC = BC assumed). The rest are skipped
  calculations, "not a full solution", no solution, a specific case, or (matharena_176/177) a wrong minimum. With thinking, five of the 6
  ran out of the 16k budget before writing code, and generic_1307's program tested the claim only when SC = SP, which random
  instances never satisfy.
- The guard works as designed (0 right proofs flagged) but there is almost nothing to catch: OPC's frontier-model proofs of the 22
  shortlist geometry problems are right in 2 of 105 human-graded cases, and their errors are gaps, not false facts.
- Decision: the numerical check of natural-language geometry proofs is closed (not pre-registered).
- Next, SIDE-GT (`side/geo_translate.py`): Qwen3-8B only translates the statement into AlphaGeometry's construction language; the
  problem's own conclusion guards the translation numerically; Newclid's DDAR (CPU) proves it. Related work: proving from the
  construction language is close to solved without a network (HAGeo 2512.00097: 28 / 30 IMO-AG-30 on CPU; AlphaGeometry2 2502.03544;
  InternGeometry 2512.10534: 44 / 50, a 32B agent); translation is the bottleneck (NL2AGBench 2608.28481: open models at most 46%
  executable with 54 examples, Qwen3-235B 12.5% zero-shot; AlphaGeometry2 uses Gemini with self-consistency and reports translation
  errors). Untested there: a small model with a free numerical guard and resampling, and how often a guarded translation is unfaithful.
- Checker setup (11-04): Newclid 2.0.2 in `$POC_DATA/geo/pylib` (the image lacked pyvis and seaborn, which Newclid imports lazily but
  must find). Newclid's numerical comparisons use an absolute 1e-12, which true goals miss by rounding; the checker uses 1e-7. Problems:
  89 (OPC's 22 shortlist geometry problems and 67 from theblackcat102/IMO-geometry, MIT, after removing 4 duplicates), 11 with an
  IMO-AG-30 reference; 24 for development (the 11 with a reference first), 65 held out.

## 2026-11-04 06:5x UTC: SIDE-MC opened (user: the side work on math progresses two ways, computation and proof): constructions with a human verifier
- Proof way: SIDE-GT (geometry by translation + Newclid DDAR; dev running). Computation way: constructive problems, which are proofs
  whose correctness is computed. MathConstruct (2502.10197, MIT; 121 problems after the authors' September 2025 corrections; o3-mini
  high 65% of variations; 2024 models writing brute-force code 5–10%, 11–19% searching small cases and generalising) has a verifier
  and a variation generator per problem; it runs on Python 3.11 (one verifier uses Fraction.is_integer from 3.12).
- `side/construct.py`: build (226 instances = 2 variations of 115 problems; dev 79 instances of 40 problems, 147 held out), gen
  (arms: direct answer, program that builds or searches, checker written from the statement alone; quick and thinking), grade (the
  human verifier on every answer; every checker on every answer of its instance).
- Questions: the cheapest route to a verified object for an 8B model, and whether a model-written checker can be the free check (its
  errors are measured exactly here). Related: ComBench (2606.10479) generates verifiers with a model and audits them to build a
  benchmark; no test-time use found.
- Dev (exploratory, Qwen3-8B; jobs 1314159 quick arms, 1314160 thinking arms) sizes the routes before a pre-registration on the 147
  held-out instances.

## 2026-11-04 07:5x UTC: SIDE-GT dev 1 (exploratory; 24 problems, Qwen3-8B, no repair): the guard is sound on references, but Qwen3-8B translates nothing faithfully
- Checker on the references (job 1314271): all 30 IMO-AG-30 translations pass the guard (goal true on at least one of 8 figures; an
  all-8 rule rejected 4 of them, because a construction with two intersection points takes either). DDAR proves 11 of 30
  (AlphaGeometry's README: 14); 5 stop with Newclid errors in the diagram search (InvalidLineIntersectError, a TypeError).
- Qwen3-8B, 6 examples in the prompt: quick (k = 8, 208 tokens): 0 of 192 translations pass; 145 fail to build (degenerate points,
  `on_segment` and other constructions that do not exist, wrong argument counts), 35 do not parse. Thinking (k = 4, 5.9k tokens):
  3 of 96 pass and DDAR proves all 3, but all 3 are example 3 of the prompt copied verbatim (DEFM concyclic), on IMO 2007 P4 and ISL
  2001 G4: true theorems of the wrong problem. Faithful translations: 0 of 24 problems.
- So the guard catches false goals but not a true statement of another problem, as designed; a copied example is now its own status.
  This matches NL2AGBench (2608.28481): Qwen3-235B 12.5% executable zero-shot.
- Next (dev 2, jobs 1314618 / 1314619): up to 2 repair turns that tell the model what the guard found (the main recipe's repair turn),
  for Qwen3-8B with thinking and for gpt-oss-120b (medium effort), the largest open model on the cluster.

## 2026-11-04 09:0x UTC: SIDE-MC dev (exploratory; 79 instances of 40 problems, Qwen3-8B): quick routes find 3–4 objects, thinking at 16k tokens is cut off on 77% of instances, and the quick model-written checker rejects half of the right answers
- Graded by MathConstruct's human verifiers. Direct answer, quick: 4 of 79 right, 2.4k tokens. Program that builds or searches,
  quick: 3 of 79, 0.5k tokens (45 programs ran, 19 timed out at 60 s, 15 crashed). Direct answer, thinking, 16k-token cap (job
  1314160; 75 of 79 when stopped): 9 of 75 right, 15.0k tokens, and 58 of 75 hit the cap without an answer; 9 of the 17 that finished
  are right, three of them after 13–15.5k tokens.
- The checker Qwen3-8B writes quickly from the statement alone (326 tokens) accepts 6 of the 90 wrong answers it could run on (it
  ignores required counts such as "find 22 pairs") and rejects 8 of the 16 right answers (float equality, a wrong rule, a wrong
  simulation). As a free check it would throw away half of what it should keep.
- So the cap, not the model, decides the thinking route at 16k. The thinking arms rerun with a 30k cap (the server's 32k context)
  on two GPUs with tensor parallelism (jobs 1315237 direct, 1315238 program and checker); one 30k run gives the right-rate at every
  smaller cap from its token counts, so the 16k arms are not run again. The 16k direct run is kept as a second sample.

## 2026-11-04 09:2x UTC: MT-SO online (pre-registered): the verifier's choice at every turn beats thinking at every step by +17.2 and +15.5 utility, so it becomes the agent-loop method
- BFCL v4 multi-turn, 600 items × seeds 1–3. At every turn the quick turn, the peer's quick turn and the thinking turn run in
  sandboxes. A Qwen3-8B LoRA verifier (trained with later turns, cross-fitted by scenario) scores each, and the set-choice fit commits
  one. Every rollout's output tokens count.
- Qwen3-8B (peer Qwen3.5-9B): 48.8% at 8.31k tokens vs thinking 30.8% at 6.84k, utility **+17.21 [+14.33, +20.12]**, accuracy
  +17.94. Qwen3.5-9B (peer Qwen3-8B): 53.9% at 3.29k vs 38.0% at 2.56k, **+15.52 [+12.83, +18.52]**, accuracy +15.89. Every category
  is above 0. Turns committing N / P / T: 22 / 37 / 41% and 29 / 20 / 51%. The verifier's prefill is 17k tokens per conversation.
- MT-SO-P1 and P2 hold for both models, above the expected range (+5 to +12 accuracy). S beats every stored arm, including the
  stronger model's own thinking (Qwen3-8B with the choice 48.8% vs Qwen3.5-9B thinking 38.0%).
- Raw read (Qwen3-8B s1): 152 items S right / T wrong, 35 the reverse. T's losses there are wrong end states (86), wrong responses
  (34), turns without calls (27) and forced stops (5). In the two traced, S takes the peer's quick turn at turn 0 and T's turn later.
- Decision (registered): the agent-loop method becomes this choice (PROJECT, REPORT, PROPOSAL updated). Scope: the verifier saw
  scenarios of the same eight environment classes. MT-SO-ENV (registered today) runs it in classes it never saw:
  - environment-split verifiers trained with later turns: jobs 1315451 / 1315452 `mtsoenv_h<g>`, 791 / 1,090 training requests
    against the scenario halves' 1,214 / 1,188;
  - then the offline fit;
  - then arm U online on the 468 env-pure items.

## 2026-11-04 09:2x UTC: SIDE-GT dev 2, Qwen3-8B part (exploratory; 24 problems × 4 samples, thinking, up to 2 repair turns): repair fixes nothing, and 1 of 24 problems is translated faithfully
- Job 1314619 (12.1k tokens per sample over its rounds). 83 of 96 samples got repair turns, and none of them reached the guard.
  - Of 195 round-to-round transitions, 98 go from build error to build error, 22 from syntax error to syntax error, and 12 from a
    build error to a syntax error.
  - Final status: build error 53, syntax error 23, unexpressible 12, goal fails 5, guarded 2, no translation 1.
- Both guarded samples passed in round 0. Read by hand:
  - ISL 2012 G (= IMO 2012 P5: right angle at C, D the foot, X on CD, BK = BC on AX, AL = AC on BX, M = AL ∩ BK, show MK = ML) is
    translated faithfully: `c a b = r_triangle c a b; c0 = foot c0 c a b; x = on_line x c c0; k = on_line k a x, eqdistance k b b c;
    l = on_line l b x, eqdistance l a a c; m = intersection_ll m a l b k ? cong m k m l`.
  - Canada 2006 P2 (a locus of rectangles' diagonal intersections) became the midline theorem, a true statement of another problem.
- So for an 8B model the guard's error message is not usable feedback in this language: it keeps the same wrong construction or
  argument count. The gpt-oss-120b run (job 1314618) is still queued for 4 GPUs (now RTX3090 or A5000). The DDAR check of both
  follows (watcher).

## 2026-11-04 11:3x UTC: SIDE-MC dev: thinking at a 30k cap doubles the right objects, and cheap sampled routes with self-written checkers add nothing on top, even with a perfect checker little
- Direct answer with thinking at a 30k cap (job 1315237, two GPUs): 19 of 79 right at 22.0k tokens (utility +13.05 per instance).
  On the same 75 instances the 16k run had 9 right and this run 18. From its token counts, a 16k cap would have given 13 of 79 at
  14.8k (+9.1) and 24k 16 of 79. 24 of 79 still hit 30k. For constructions, the cap is the lever.
- 8 quick samples per instance (job 1315279), graded by the human verifiers. Programs: right on 9 instances, 4.6k tokens. Direct
  answers: right on 6, 19.6k. 8 quick checkers per instance accept 129 of 288 right parsed answers and 256 of 5,168 wrong ones.
- Choosing by agreement (`side/construct.py analyze`, CodeT's size × checkers-passed), else thinking at 30k: the best
  configuration ties thinking alone (8 programs, 4 checkers: 19 right, +13.30 against +13.05). The chosen object is right in 8 of
  23 cases, and every wrong choice replaces a thinking run that might have been right.
- Headroom with a perfect checker (oracle): the programs' right objects overlap thinking's on 5 of 9 instances, so 8 programs, then
  thinking, give 23 right, +16.78. The cascade can gain at most +3.7 per instance here. The checker realises none of it.
- Pending: thinking programs and thinking checkers at 30k (job 1315238). A thinking checker must reach far higher precision than
  35% for the cascade to pay. If it does not, the computation way's answer for an 8B model on constructions is "think with the full
  budget", and the self-written checker is not a free check.

## 2026-11-04 12:0x UTC: SIDE-MC dev, thinking programs and thinking checkers: the program and the direct answer solve different instances, and the recipe's order takes the union; SIDE-MC-H registered
- Thinking program at 30k (job 1315238): 18 of 79 right at 18.1k tokens. 60 programs ran, 34 printed a parseable object, and 18 of
  those 34 are right. Against the thinking direct answer (19 right) the overlap is 10, so the union is 27.
- Thinking checker (8.2k tokens): accepts 54 of 73 right parsed objects and 33 of 695 wrong ones. The quick checker accepts 38 / 73
  and 39 / 695. Better recall, but it costs as much as a third of a thinking run, so gating with it loses utility (+6.3 to +8.4
  against +13.05).
- The recipe's order with the quick checker: the thinking program first, then the direct thinking answer only when the program's
  output does not parse or none of 4 quick checkers accepts it. This gave 27 right (the union) at 36.5k tokens, +15.93 against
  +13.05, +2.88 [−5.01, +11.84] by problem. With parsing as the only gate: 24 right, +14.80. Direct answer first, then the program:
  −1.3.
- The order, gate and number of checkers were chosen on these 79 instances, so they are tested on the 147 held-out ones.
  SIDE-MC-H (PREREG_SIDE) decides on accuracy (C − D lower bound > 0) and reports utility. Jobs 1315962 `mcedt` (direct, 30k)
  and 1315963 `mcept` (program 30k + 4 quick checkers).

## 2026-11-04 12:1x UTC: SIDE-GT dev 3 (exploratory; Qwen3-8B, grammar-constrained final line, up to 2 repair turns): the grammar removes the syntax errors, but every translation that now passes is a trivially true statement
- Job 1315770. `--grammar` adds one quick, greedy turn after each free reply. It rewrites the final line under an EBNF built from
  Newclid's 81 constructions and their argument counts, plus the 11 goal predicates (vLLM 0.22 `structured_outputs.grammar`; the
  older `guided_grammar` field is silently ignored).
- Quick, k = 8 (1.0k tokens): 6 of 192 pass the guard (0 of 192 without the grammar), on 3 problems. Thinking, k = 4 (11.9k
  tokens): 2 of 96 (2 of 96 with repair alone). Syntax errors fall from 23 to 3; build errors stay (degenerate figures, unmet
  preconditions, points used before they are defined) and goals that fail rise.
- Read by hand, none of the 8 is faithful. Each is true by construction:
  - `eqratio p q r m p q r m` (a ratio equal to itself; Indonesia MO 2005 P4);
  - three points built on one line, then `coll` (IMO 2020 P1, IMO 2007 P4, IMO 2014 P4, ISL 2008).
- So the guard needs a second test: a translation's goal must not already hold among its construction facts before any deduction
  (a competition conclusion is never a stated hypothesis). That test removes these 8. Faithful translations for Qwen3-8B over
  three runs: 1 of 24 problems (IMO 2012 P5, dev 2). The translation step is the bottleneck, as in NL2AGBench.
- Next: Qwen3.6-27B-AWQ (job 1315918, two GPUs) and gpt-oss-120b (job 1314618, still queued for four) with the grammar and repair.
  If neither translates faithfully, SIDE-GT records that open models on this cluster cannot be the translator.
- The second test is implemented (status `trivial`: Newclid's `check_goals` on the built premises, before `run`). It applies in
  `check`, and in gen's guard with `GT_TRIVIAL=1`, so the running jobs keep their guard. On the login node it flags all 7
  distinct grammar-run passes and none of the 41 reference translations (IMO-AG-30 and the others in gt_refs). IMO 2012 P5's
  faithful translation and the Canada 2006 midline statement stay `guarded`.

## 2026-11-04 13:1x UTC: SIDE-GT dev 4 (exploratory; Qwen3.6-27B-AWQ translating, grammar, up to 2 repair turns): four IMO problems proved end to end from the statement, by an open 27B model and a CPU engine
- Job 1315918 (two 3090s, tensor parallel, thinking at medium effort, k = 4): 19.2k tokens per translation. 15 of 96 pass the
  guard on 7 problems; none is trivial. For comparison, Qwen3-8B passed 2 of 96, with 1 faithful problem over three runs.
- Read by hand against the statement and, where one exists, IMO-AG-30's reference:
  - **faithful (6 problems):** IMO 2010 P2 (two encodings, one with the reflection over AI), IMO 2014 P4 (∠APB = ∠BAC, which is
    equivalent to ∠PAB = ∠BCA), IMO 2015 P4 (three encodings), IMO 2010 P4 (one direction of the "if and only if", as the rules
    ask), ISL 2015 G (CQ = QP), IMO 2017 P4;
  - **unfaithful (1):** IMO 2012 P5, where X is fixed at the midpoint of CC0, an added hypothesis.
- DDAR (check job 1316203, CPU, 300 s) proves 7 translations of 4 problems: IMO 2010 P4 (2), IMO 2014 P4 (1), IMO 2015 P4 (2) and
  IMO 2017 P4 (2), in 2–62 s each. These are the four that DDAR proves from IMO-AG-30's own translations. IMO 2010 P2 and
  ISL 2015 G stay unproved (DDAR alone; they need an auxiliary point).
- On OPC's human grades, frontier models' natural-language proofs of ISL 2010 G (= IMO 2010 P4) are right 0 of 4 times, and of
  ISL 2017 G (= IMO 2017 P4) 0 of 5.
- So the pipeline works when the translator is strong enough: an open 27B model translates and repairs, the guard and trivial test
  filter, and DDAR's proofs are exact. Dev: 4 of 24 problems end to end (Wilson 95% [6.7%, 35.9%]); 2 more are faithful but need
  auxiliary points. HAGeo (2512.00097) reaches 28 of 30 on IMO-AG-30 with heuristic auxiliary points and 25 with random ones; its
  code is not released, so an auxiliary-point search on Newclid would be ours.
- Next: SIDE-GT-H on the 65 held-out problems (PREREG_SIDE).

## 2026-11-04 14:3x UTC: SIDE-MC-H (pre-registered, 147 held-out instances): the checker-gated cascade misses (P1 refuted); a thinking program and a thinking answer still solve different instances
- D (direct, thinking, 30k) 23.1% at 22.2k tokens; P (program) 18.4% at 17.9k; C (registered cascade) 27.9% at 38.7k; C0 (parse
  only) 29.9% at 31.9k.
- C − D accuracy +4.76 [−0.68, +10.27] (P1 refuted), utility −3.52. C − C0 −2.04: the quick checkers reject 17 of 61 right
  objects, and that costs more than the 80 of 95 wrong ones they catch.
- P and D are right on 27 and 34 instances, 13 in common, union 48: the overlap replicates the dev result (dev 18, 19, 10, 27).
  C0 (secondary) gains +6.80 [+0.68, +13.51] accuracy, with utility tied at 1.4× the tokens.
- Decision as registered: for constructions the recipe stays one thinking answer with the full budget, and the 8B model's own quick
  checker is not a free check. side/README section D updated.

## 2026-11-04 16:1x UTC: SIDE-GT aux, dev on IMO-AG-30's references: one random auxiliary point lifts DDAR from 11 to 14 of 30, far below HAGeo's random baseline (25)
- `geo_translate.py aux refs --k 64 --timeout 60` (job 1316470, CPU, 16 workers). Per translation it runs DDAR alone, then adds one
  auxiliary point at a time, up to 64, and stops at the first proof. Each point's construction type is drawn uniformly, then its
  arguments: midpoint, point reflection, circumcentre, foot, line reflection, or intersection of two lines.
- IMO-AG-30: DDAR alone proves 10 at 60 s (11 at 300 s, dev 1). With one auxiliary point, 4 more within 64 tries, 1–36 tries and
  35–1,151 s each. Of these, IMO 2004 P1 and IMO 2010 P2 (the reflection of A in OK) are new against 300 s. In all, 14 of 30.
- HAGeo (2512.00097) reports 25 of 30 for random auxiliary constructions and 28 for its heuristics, on its own engine. The 16 still
  unproved here include IMO 2008 P1, 2012 P5, 2015 P3, 2019 P2 and 2020 P1. The gap comes from single points, 64 tries and Newclid's
  DDAR. Two or more points and a larger budget come next.
- The same search runs on the 53 faithful held-out translations as SIDE-GT-H's AUX arm (job 1317291).

## 2026-11-04 17:4x UTC: Main track, derived: why the per-turn choice gains +16 to +18 over whole conversations, and where the next gain is (the verifier, not a gate)
- **Model.** A conversation is right only when every turn is right, so with per-turn success p_t given a right start, its accuracy
  is the turn-count-weighted mean of ∏_t p_t. There are no free parameters.
- **Check.** Fed the offline pseudo-set rates, the model gives S − T = +15.5 / +17.4 (Qwen3-8B / Qwen3.5-9B). Online gave
  +17.9 / +15.9. Both levels are 4–6 points high, because the pseudo-sets keep only the easier histories. My registered +5 to +12
  missed because it assumed a per-turn gain of +6; the measured per-turn gains are +6 to +10, and over 4–5 turns they multiply.
  The model's prediction for MT-SO-ENV (+9.7 / +10.4) is registered before any U row is read.
- **Where the next gain is.** The same model gives each change's ceiling over whole conversations (Qwen3-8B; Qwen3.5-9B in
  parentheses):
  - a perfect choice among the same N, P, T: 63.7% (71.2%), against SEL3's 52.5% (59.4%), so **+11 points at no output tokens**;
  - a second thinking rollout in the set: oracle 68.5% (76.4%), +5 more, at about +7.5k (+2.7k) tokens per conversation;
  - **a gate** (skip the thinking rollout when the quick ones look right): it can save at most the thinking rollouts' tokens, about
    7.8k (2.8k) per conversation, so at most **+3.9 (+1.4) utility**, and less once its errors cost accuracy.
- **Decision.** The gate registered as MT-SO's next step is dropped: its derived ceiling is a third of the verifier's. The next
  method step attacks the verifier's within-set choice. It picks a wrong rollout in 5–7% of the turns where a right one exists,
  and that compounds to 11 points.

## 2026-11-04 18:4x UTC: SIDE-GT-H auxiliary arm: with one random auxiliary point, 10 of 65 held-out olympiad geometry problems are proved end to end from the statement (DDAR alone: 3)
- The arm was registered before the check. It adds one point at a time (k = 64, 60 s each) to the faithful translations DDAR alone
  left unproved: 7 more problems, 16 translations with an auxiliary point and 2 on another diagram.
- Among them are ISL 2012 G (2012_18), ISL 2016 G (2016_23 a) and ISL 2017 G (2017_19). OPC's graded frontier natural-language
  proofs of those are right 0 of 8, 0 of 5 and 0 of 5 times. With ISL 2012_16 that makes 4 held-out shortlist problems proved where
  every graded frontier proof was wrong.
- Pipeline: Qwen3.6-27B-AWQ translates (two 3090s, 50k tokens per problem); the guard and trivial test filter; DDAR plus the
  auxiliary search proves on CPU. Faithfulness was judged by hand before any proof attempt.
- 9 faithful problems stay unproved. Next method (hard gap): a proposer of auxiliary points that is not random, and a label-free
  faithfulness check.

## 2026-11-04 18:5x UTC: SIDE-GT-AGREE (pre-registered): agreement between independent translations certifies faithfulness without reading them; 8 of 65 held-out problems are proved end to end with no human in the loop
- The check: on a figure built from translation A, every construction predicate and the goal of translation B (over the points both
  name) must hold numerically, and the other way round. A translation is corroborated when some other translation of the problem
  agrees with it both ways. An added or dropped hypothesis breaks one direction.
- Against the blind verdicts on 59 guarded held-out translations:
  - 0 of 6 unfaithful translations are corroborated (P1 holds);
  - 47 of 48 faithful ones on problems with two or more translations are (98%);
  - 14 problems are corroborated, all 14 faithful.
- With the proofs: **8 of 65 held-out olympiad geometry problems proved end to end without hand reading** (10 with it). They
  include ISL 2012 G (12_16, 12_18), ISL 2016 G (16_23 a) and ISL 2017 G (17_19). OPC's graded frontier natural-language proofs of
  those four are right 0 of 26 times in total.
- Related: AlphaGeometry and AlphaGeometry2 translate by hand or with Gemini and check by reading. NL2AGBench checks that a
  translation executes, not that it is faithful. We found no label-free faithfulness test of this kind. Its blind spot is a
  misreading shared by every sample.

## 2026-11-04 22:3x UTC: MT-SO-ENV online (pre-registered): in environment classes the verifier never saw, the choice at every turn still beats thinking at every step (+7.6 / +6.6 utility)
- 468 env-pure BFCL items × 3 seeds; the verifier and choice rule are trained on the other group of four environment classes.
  - Qwen3-8B: 40.2% vs 32.1%, utility +7.56 [+4.52, +10.91].
  - Qwen3.5-9B: 44.9% vs 37.8%, utility +6.63 [+3.73, +9.62].
  - About half the in-environment gain stays: U − S is −8.3 / −8.1.
- The compounding model, registered before any online row was read, predicted +9.7 / +10.4 accuracy. Measured: +8.2 / +7.1. That
  is inside for Qwen3-8B and 0.4 above the interval for Qwen3.5-9B; the ratio form is inside for both.
- Missing parameters gains least (+5.3 / +0.6), the act-or-ask choice that MT-PW (training) targets.
- Claim: within BFCL, the per-turn choice transfers to unseen environment classes. Beyond BFCL is SIDE-ENV's test.

## 2026-11-05 00:3x UTC: SIDE-GT-AUXP (pre-registered): auxiliary points proposed by Qwen3.6-27B prove nothing random points miss (P1 refuted), at a fifth of the DDAR calls
- Proposals (thinking, then a list under an input-dependent grammar; up to 16 per translation) against 64 random points, on
  translations DDAR alone did not prove.
  - Reference translations: model 2 problems, random 4.
  - Held-out faithful translations: model 5, random 7.
  - Problems proved only by the model: 0.
- When both succeed, the model needs fewer tries (1–9 against 4–41) and 695 DDAR calls against 3,514 in total, at 26–31k tokens
  per translation. The points it misses are the less obvious ones, such as the reflection of A in OK for IMO 2010 P2.
- Decision: random points stay. A derived point-selection criterion (new deductions about the goal's points) comes before training.
  This is a second-track item for the teammate.

## 2026-11-05 01:0x UTC: MT-PW (pre-registered): a pairwise verifier that sees the alternatives improves the per-turn choice by +0.9 points (P1 holds, barely), too little to move whole conversations
- Pairwise LoRA (Qwen3-8B; same halves and requests as mtso; 4 (right, wrong) pairs per request per epoch, both orders). A rollout's
  score is the mean over the set's rivals of (s(a, b) − s(b, a)) / 2, used in the same cross-fitted set-choice fit.
- Per-turn choice accuracy +0.89 [+0.02, +1.72] pooled. Act-where-the-right-one-asks errors fall by 14% in miss_* (152 → 131),
  and all wrong picks by 12% (389 → 343).
- The compounding model predicts +1.1 / −0.1 conversation points online, inside the online test's ±3-point noise, so the online
  arm is not run (decision amended before any online row, PREREG_MT). The pointwise verifier stays.
- Where the remaining room is: of the 11 points between the verifier and a perfect choice, the format recovers 1. Next candidates:
  training on the states the deployed choice visits (on-policy sets), or what the verifier is shown.

## 2026-11-05 01:0x UTC: Main track, derived: the verifier's remaining wrong picks are confident, so no escalation by confidence can reach them; on-policy training is not the gap either
- **Margins.** Over the 9,085 pseudo-sets with at least two distinct rollouts, the pointwise verifier's 388 wrong picks in mixed sets
  do not sit at small margins between its top two scores. The 10% of sets with the smallest margin hold 8% of them; the 30%
  smallest hold 28%. A second, stronger judge run only where the verifier is unsure would see few of its errors.
- **Distribution shift.** The compounding model, fed the offline per-turn rates, predicted MT-SO's online gain within 2.4 points and
  MT-SO-ENV's within 0.1–3.3. The per-turn accuracy measured offline is the one realised online, so training on the states the
  online choice visits would not change it much.
- **So the 10 points left between the verifier and a perfect choice need a verifier that knows more,** not one that is better
  calibrated, sees the alternatives (MT-PW: +1), or is trained on-policy. That means a stronger judge on every turn, at its full
  cost. The main track's method stays MT-SO's choice.

## 2026-11-05 07:5x UTC: MT-SD (pre-registered): showing the verifier each rollout's state change does not improve the choice (+0.06 per turn; P1, P2 refuted)
- The verifier read render + "State changes:" (replayed per turn; 42,079 texts), with the same recipe, halves and fit as mtso.
- Per-turn choice +0.06 [−0.78, +0.94]. Over-action wrong picks in miss_* go from 152 to 158.
- With MT-PW (+0.9) and the confident-error analysis, the choice's remaining 10 points are not about what the verifier sees or how
  sure it is; they are about what it knows. The main track's method stays MT-SO's choice with the pointwise verifier.

## 2026-11-05 09:2x UTC: MT-JG (pre-registered): a thinking judge chooses worse than the trained verifier and adds nothing to it (P1, P2 refuted)
- Qwen3-8B thinking (0.87k tokens per set) on 4,098 mixed sets: 82.5–84.7% right, against the verifier's 88.9–92.6%. Added as a
  fitted feature, −0.37 [−0.80, +0.07] per turn, against a break-even of +0.74.
- As with ToolRM-4B-Thinking on single turns (SEL-RM), labels beat reasoning for this choice. The verifier line is closed: of the 11
  points above the verifier, none of format, state, calibration or a thinking judge recovers more than 1.

## 2026-11-05 10:3x UTC: MT-RN (pre-registered): a quick turn trained on open single-call data adds too little to the set (P1 refuted; P2 passes only by item weighting, conversation gain +1.7)
- C1tc as Qwen3-8B's quick turn on BFCL multi-turn: 15.8% vs 16.7% of conversations (base −5.9, missing parameter +3.6). Oracle of the
  set +1.3 to +1.6 at turns 0–1, +0.4 to +0.9 later; +1.95 by item, +1.4 by set.
- Compounding gives +1.7 points for the choice, below what the online test can see; the arm is not run (amended before any online row).

## 2026-11-05 14:4x UTC: SIDE-GT-SOUND: Newclid's proofs are not exact; earlier geometry proof counts withdrawn pending a rerun under a numerical guard
- **How it surfaced.** SIDE-GT-POOL's first "proofs" came too easily, so I read one. ISL 2004 G8 listed CE = DE as a premise and derived AB ∥ CD, and neither holds in general.
- **Audit** (`geo_translate.py audit`) of 68 recorded proofs, testing every statement on its own figure at 1e-4. Plain Newclid: 57 rerun, 16 use a false statement, some with 14–84 false ones such as a triangle's vertices being collinear, and 20 rows raise errors. With the guard (`GT_SOUND=1`, every derived fact and merge must hold on the run's figure): 47 rerun, none false, and no errors. So DDAR's crashes were mostly a symptom of the false facts.
- **What this changes.** "DDAR proofs are exact" was wrong. Withdrawn until the rerun: 10 of 65, 8 of 65 with no human in the loop, the four shortlist problems, and IMO-AG-30's 14 of 30. Faithfulness by agreement is numerical and stands.
- **Faults in my own SIDE-GT-POOL runs**, recorded in the prereg: lemmas passed within a round, against the registration; a recursion crash from injected lemmas; a confirmation that named too few points and was capped at 10,000 steps. Newclid's default step limit also means earlier 300 s and 600 s runs bought less than they appeared to.
- **Related work.** HAGeo (2512.00097) has an appendix on a fallacious AlphaGeometry proof of IMO 2020 P1, so invalid proofs in this family of engines are known. Newclid 3.0.1 exists and has not been tried.
- **Next.** The whole pipeline reruns under the guard, in `results/proof/sound/`, and SIDE-GT-POOL is decided there. Registered as SIDE-GT-SOUND in PREREG_SIDE.

## 2026-11-05 20:5x UTC: MT-RF (pre-registered): training the quick turn on right rollouts works (+7.8 points) but adds too little to the set, so the agent-loop method is final (P1 holds, P2 refuted)
- Qwen3-8B's quick turn with a LoRA trained on BFCL's own right rollouts, half the scenarios for the other half: 24.5% of conversations right against 16.7%, +7.83 [+5.00, +10.72], at 0.31k tokens. Runs cut off at the step limit fall from 545 to 192 of 1,800, and empty turns rise from 114 to 219.
- With it replacing N in the set, the compounding model gives +2.6 points at the verifier's 0.56 share, below the bar of 3, so the online arm is not run. Added as a fourth candidate it gives +4.8; that was not registered.
- Unlike MT-RN (open single-call data taught abstention, −0.9), training on the task's own conversations raises the quick turn itself. Thinking is still ahead of it alone: 30.8% at 6.84k tokens, utility 27.4 against 24.3, at about 1/22 of the tokens.


## 2026-11-05 23:2x UTC: τ²-bench, first pilot read, and where per-turn labels can come from (PREREG_TAU)

**What ran.** Qwen3-8B as agent and as simulated user on τ²-bench's train split, seed 1 (the judge of natural-language checks is also local, so these scores are not comparable with published ones). Retail: quick 12.2% of 74 tasks at 1.0k tokens per conversation, thinking 26.7% of 30 tasks at 8.8k. Airline and telecom are still running. An early reading of 0.67 on thinking was only the first 6 tasks.

**Read raw.** Thinking fails on wrong write actions, and on missing writes where the conversation stalls. The simulated user is part of the problem: it invents facts (task 30: none of its listed orders holds the tablet) and repeats one message for most of a conversation (tasks 3, 7).

**Design, pre-registered in `docs/prereg/PREREG_TAU.md`.** First, TAU-U tests the simulated users with an agent that is given the gold steps (Qwen3-8B quick and thinking, Qwen3.5-9B, Qwen3.6-35B), because a label is only as good as the simulator behind it. Then TAU-R plays each conversation by the rollout algorithm: at each user message, every candidate turn is continued to the end by thinking, and the turn whose rollout scored best is committed. That gives labels per turn from a global score, and an upper bound on the gain. A verifier follows only if the gain reaches the bar derived there, 9.5 points. Driver: `poc/tau2_q.py`. Jobs 1330774–77 are queued for TAU-U.

## 2026-11-06 00:3x UTC: τ² pilot, all three domains; a second judge fault; the simulated user fails on telecom

**What ran.** The pilot's other two domains, Qwen3-8B as agent and simulated user, train split, seed 1. Right / tokens per conversation:

| Domain | Quick | Thinking (30 tasks) |
|---|---|---|
| Retail | 12.2% / 1.0k (74 tasks) | 26.7% / 8.8k |
| Airline | 27.6% / 1.2k (29 of 30 scored) | 44.4% / 7.3k (27 of 30 scored) |
| Telecom | 2.7% / 0.8k (74 tasks) | 3.3% / 5.8k |

**Fault.** Airline's communicate judge is pinned to `gpt-5.5`, which my server does not have, so conversations reaching it end in an error with no reward (3 thinking, 1 quick). I had patched only the other judge. It now points at the local model too, and those scores count only what was scored, so airline's numbers above are provisional. `poc/tau2_q.py` would have hit the same fault.

**Read raw.** On telecom the simulated user does not follow its scenario. In one conversation whose scenario is a mobile-data fault, its first message says it is calling about an order, and the agent transfers it at once. So telecom's near-zero says little about the agent yet. That is what TAU-U measures.

**Also found.** Qwen3-8B thinking as a simulated user sometimes returns no message, which τ² retries and then drops the task (retail tasks 3 and 13 so far). In TAU-U a dropped task counts as a failure for that user, because it was the user that failed. This is added to the rule of `docs/prereg/PREREG_TAU.md` before any comparison is read.

**Next.** TAU-U decides the simulated user: U8 and U8t run; U9 and U36 wait for GPUs.

## 2026-11-06 06:2x UTC: τ²-bench, the simulated user is decided: keep Qwen3-8B quick (TAU-U)

**What ran.** An agent given the gold steps, against four simulated users, on 84 train tasks (the ones the gold-steps agent supports). If the user were good, this agent would nearly always succeed.

**Result.** Right, by user, retail / airline / telecom: Qwen3-8B quick 27.6 / 60.0 / 3.3%; Qwen3-8B thinking 24.1 / 52.0 / 13.3%; Qwen3.5-9B quick 41.4 / 60.0 / 0.0%; Qwen3.6-35B quick 34.5 / 16.0 / 3.3%. Against Qwen3-8B quick, no user's paired lower bound is above 0 (best: Qwen3.5-9B, +3.6 [−7.1, +14.3]). By the registered rule we keep Qwen3-8B quick. The prediction that this agent would reach 40–65% is refuted: 28.6%.

**Raw reading.** The low scores are not all the user's doing, since the gold-steps agent also transfers and writes wrongly. Telecom needs the user to run tools on their phone, and only the thinking user does so regularly (21 of 30 conversations; quick Qwen3-8B 8; the two other models none).

**Next.** The rollout algorithm (TAU-R) is running on 30 tasks per domain, on three lanes. It asks how much a per-turn choice could gain at most. Telecom will give little to learn from; retail and airline carry the test. Details: `docs/prereg/PREREG_TAU.md`.

## 2026-11-06 13:5x UTC: τ²-bench rollouts decided, and the τ² line stops (TAU-R)

**What ran.** The rollout algorithm on 90 train tasks of τ²-bench with Qwen3-8B as agent and simulated user: at each user message, two thinking and two quick turns each continue to the conversation's end in a sandbox, and the best is committed.

**Result.** 37.8% against thinking's 26.7%, +11.1 points [+3.9, +18.3], at 6.5k tokens per conversation (airline +13.3, retail +20.0, telecom 0). I predicted +25, range +12 to +40, so this is below the range. It reaches the bar of 7.3 points.

**Why no verifier.** Only 90 of 443 states have disagreeing rollouts, and when a turn wins one, the next state's independent rollouts show only 18% [7%, 30%] of what its win suggested. So most of a label is continuation noise. A verifier would need to realise at least 37% of the gain to be visible, from 90 noisy contrasts, where BFCL's realised 56% from thousands of clean labels. The registered rule did not cover this case, so this is my call (`docs/prereg/PREREG_TAU.md`).

**Next.** No more τ² runs. The agent-loop method stays final on BFCL.

## 2026-11-06 15:5x UTC: COMP-FIG dev: the method works when the script is right, and Qwen3-8B cannot write the script yet

**Why:** on AIME geometry Qwen3-8B gets 12% from a quick answer and about 67% from thinking at 17k tokens. COMP-FIG asks the model only to describe the figure; least squares finds figures from random starts, and an answer that holds on every figure is accepted. Dev set: 51 problems without a diagram in the text (27 MATH-500 geometry, 24 AIME 2024–25 by a fixed keyword list). Code: `poc/figlib.py`, `poc/run_fig.py`. Related work found no use of this invariance as a check on an answer: MagicGeo (2502.13855), VeriGeo (2606.14176), PyGeoX (2606.09278).

- **First run, one sample, one repair, with an earlier solver:** quick scripts pass the check on 9 of 51, 7 right, at 0.35k tokens; 32 end in script errors. Thinking scripts pass on 16 of 51, 15 right, at 5.4k. With thinking as the fallback, estimated from these runs: MATH 86.4% at 6.1k (always thinking 87.7% at 7.7k), AIME 66.7% at 16.6k (66.7% at 17.3k).
- **Hand scripts, the limit of the method:** I read the 24 AIME problems, judged 12 to be single figures, and wrote their scripts. All 12 pass the check with the right answer, within 41 s on one core each. I had seen the gold answers, and one problem (AIME 2024 I, rectangles) needs a side its diagram gives, so this is an upper bound. Thinking already gets 33 of 36 on these 12 (92%). So the method's value here is mostly tokens: about half of AIME at a fraction of 17k, not new right answers.
- **Second quick run (solver fixed, repair text, two repairs):** still 8 of 51 pass, 7 right, and none right of 24 AIME, at 0.57k. The scripts are close, but they fail on small things: `on_circle` with four points, `reflect(M,D,F)` written as a condition, invented names, a wrong vertex in an angle. Omitted definitions do get caught: leaving out that I is the incentre comes back as changing answers.
- **Faults found and fixed on dev:** residuals divided by their own moving size had false minima far away; constant answers passed the check trivially (`frac(1/8)` on a counting problem), and they are now rejected; `surd` returned the first fraction close enough instead of the simplest form.

**Next (dev only):** input tokens are free in the utility, so the manual now carries the 12 worked scripts, leaving out the problem itself, and built points also work as conditions, the way the model writes them. Qwen3-8B (job 1340002) and Qwen3.6-27B (job 1339853) rerun with this. Predictions get registered before the held-out test.

## 2026-11-06 16:1x UTC: COMP-FIG dev: Qwen3.6-27B writes the scripts; Qwen3-8B does not

Same dev set, no thinking, two repairs, worked examples leaving out the problem itself.

| | Passes the check | Right when it passes | Tokens |
|---|---|---|---|
| Qwen3-8B, MATH (27) | 9 | 5 | 0.37k |
| Qwen3-8B, AIME (24) | 1 | 0 | 0.87k |
| Qwen3.6-27B, MATH (27) | 19 | 16 | 1.39k |
| Qwen3.6-27B, AIME (24) | 7 | 6 | 1.17k |

- **Examples did not help the 8B** (7 of 8 right without them on MATH, 5 of 9 with), so its prompt work stops.
- **On 27B, 86% right on passing AIME scripts is below its thinking (95.8% at 33k tokens).** Accepting them alone gives 91.7% at 26.1k, utility 78.6 against 79.3, so a pass alone is not good enough.
- **Agreement looks like the way to raise precision:** a figure answer that agrees with the same model's quick text answer was right every time over three text seeds (16 of 16 on AIME, 41 of 41 on MATH). Text costs 5k tokens on AIME, which uses up the saving (33.5k against 33.1k). So the cheap version to test is agreement between two scripts.
- **Wrong passes read:** a script that solved the problem itself and wrote `eq(n, 13)`; a form helper used where the problem did not ask for one; a sign in `surd2`; a problem whose diagram holds a fact. Scripts with no points are now rejected: they have no figure to check.

**Next:** seeds 1–3 with the same language (job 1340209), to measure agreement between scripts on dev. Then the registered held-out test, AIME 1983–2023 by the same keywords (334 problems).


## 2026-11-06 16:4x UTC: correction to COMP-FIG's related work

The entries above say no related work uses invariance as a check on an answer. That is wrong in substance: SatLM (2305.09656) has the model write a declarative specification and abstains when the solver reports UNSAT or AMBIG. COMP-FIG's none / multi statuses are the numerical version of this for geometry. The claim to test is therefore whether this beats program-aided baselines in selective prediction on contest geometry, not that the check is new. Details: `docs/notes/RELATED_WORK.md`.

## 2026-11-06 18:1x UTC: COMP-FIG stops on dev: plain agreement between quick answers beats it

**Why this test:** a reviewer would ask whether describing a figure beats a program or a text answer in selective prediction. Qwen3.6-27B, no thinking, dev set, three seeds; the fallback is the same model's thinking at the card's settings, 3 seeds (run q36c, 95.8% at 33.1k tokens on AIME, 97.5% at 12.2k on MATH). Numbers are means over seed pairs. The program and text answers are from the X1 runs, so these are simulations of cascades from recorded runs.

| Accept when | AIME (24): accepted, precision, utility | MATH (27): accepted, precision, utility |
|---|---|---|
| Always think | 0, –, 79.3 | 0, –, 91.4 |
| One script passes | 5.7, 88%, 78.9 | 16.0, 88%, 88.2 |
| Two scripts agree, the second only if the first passes | 3.7, 100%, 80.2 | 10.7, 100%, 92.6 |
| A program runs | 13.3, 90%, 79.6 | 17.7, 96%, 90.7 |
| Two programs agree | 10.7, 100%, 81.5 | 16.7, 100%, 92.4 |
| A text answer and a program agree | 11.7, 100%, 81.4 | 17.3, 100%, 92.2 |
| Two text answers agree | 13.7, 98%, 82.1 | 21.0, 97%, 91.7 |

- **Result:** on AIME, the program and text arms accept about three times as many problems at the same or nearly the same precision, and they score higher. On MATH the arms are level. My number parser fails on 20 of 51 program outputs and 7 of 51 text answers, so these agreement counts are lower bounds, which favours scripts.
- **The limit of the method does not rescue it.** My hand scripts reach 12 of 24 on AIME, about the coverage two programs already give, so even a perfect translator would save only the token difference, about 3.5 points of utility on those problems.
- **Decision (my call; nothing was registered for this):** COMP-FIG stops here, and no held-out run goes ahead. It remains the numerical form of SatLM's AMBIG signal, and it works as a check, but for contest geometry it is dominated by simpler methods on this model.
- **What it leaves:** the free solver is real value for proofs, where the same figure step (SIDE-GT-DECL) is what the translator now uses. The 8B model cannot use either.

## 2026-11-07 02:3x UTC: MT-FC: our prompt format weakened the baseline, and a public checkpoint beats our method

What ran: BFCL v4 multi-turn in the native function-calling form on all four categories, seed 1 (`PREREG_MT.md`, addendum MT-FC). Why: as a reviewer would, I compared our baseline with EnvACE's table and ours sat 11 points low.

- Qwen3-8B thinking, mean of four categories: 38.0 (published 42.09). On our 600 items, native against prompt: **+12.0 [+7.6, +16.4]**, at fewer tokens (5.93k against 6.84k). The quick turn does not change (+1.2 [−2.5, +4.8]).
- EnvScaler-8B thinking: 50.6 mean of four (published 52.25), 54.2 on the 600, against MT-SO's 48.8: **+5.4 [+1.7, +9.1]**, at 7.60k against 8.31k tokens.
- **By the registered rule, "+18 over thinking" is withdrawn.** MT-SO in prompt mode against the base model's best form: +7.1 [+3.3, +10.9], utility +5.9. **Our method is not the best open 8B result.**
- Per-turn complementarity is much smaller than in prompt mode: turn-0 oracle 86.5 over EnvScaler's 82.9.

Next: EnvACE and AWM finish; per-turn numbers across checkpoints; a compounding prediction for selection in native form, written before any online row.

## 2026-11-07 06:0x UTC: Two trained checkpoints fall short of their tables, and keeping reasoning saves tokens

What ran: the same native function-calling form as MT-FC, 800 conversations of BFCL v4 multi-turn, seed 1 (`PREREG_MT.md`). Why: our method lost to EnvScaler-8B, so I needed to know whether trained checkpoints in general beat it, and what the strongest open 8B row is under one harness.

| Arm (thinking) | Mean of four categories | base, miss func, miss param, long context | Tokens |
|---|---|---|---|
| Qwen3-8B | 38.0 | | |
| EnvACE-8B | 38.8 | 46.5, 40.5, 38.5, 29.5 | 7.00k |
| Arctic-AWM-8B | 37.2 | 50.0, 41.5, 30.5, 27.0 | 5.59k |
| EnvScaler-8B | 50.6 | 67.0, 57.5, 38.0, 40.0 | 7.27k |

- EnvScaler-8B reproduces its published 52.25 to within 2 points. EnvACE-8B falls 6.5 below its published 45.29, and Arctic-AWM-8B 5.6 below its 42.81, so P3 fails for those two. Part of this is a fault of mine: at 32,768 tokens of context, 42 to 43 of the 200 long-context conversations overflow and count as wrong, for every arm. A 65,536-token rerun of those conversations is queued, and these means of four will be restated next to it. The 600 conversations without long context, which carry every decision, are not affected.
- **Keeping reasoning between steps** (MT-FC-KEEP): EnvScaler T 51.5 kept against 50.6 dropped, +0.9 [−1.8, +3.5], a tie. Tokens fall 22%, −1.58k [−1.96k, −1.20k]. By the registered rule the rows stand and later runs drop reasoning. I predicted no change in tokens and was wrong; the saving is one seed and unregistered, so it is a candidate only.
- EnvScaler N, without thinking, is 30.5 on the 800 at 1.30k tokens per conversation. Per turn it is 70.0, 70.1, 76.2, 79.0 against thinking's 82.9, 81.5, 87.8, 86.1. Whole conversations fail by compounding, so a modest per-turn gap becomes a large whole-conversation gap.

Contribution as a reviewer would judge it: a same-harness table of four public 8B rows, useful but not a method. The method question is MT-FCS (registered in `PREREG_MT.md`): does per-turn selection add to a trained checkpoint, as it added to the base model? The oracle over EnvScaler T, EnvScaler N and Qwen3-8B T allows +7.8 points through a compounding model. The verifiers are queued, and an offline gate decides whether the online run happens.

## 2026-11-07 08:3x UTC: MT-FCS stops at its gate; selection doesn't add to the trained checkpoint

**Purpose.** Does per-turn selection add to EnvScaler, the best public 8B row on our harness? It added +7.1 points to the base model.

The verifier chooses among EnvScaler T, EnvScaler N and Qwen3-8B T on the seed-1 pseudo-sets, cross-fit by scenario half (job 1345398, 1345399).

| Turn | Sets | EnvScaler T | Chosen | Utility − T | AUROC |
|---|---|---|---|---|---|
| 0 | 800 | 82.9 | 82.6 | −1.35 [−3.02, +0.38] | 0.803 |
| 1 | 481 | 81.7 | 82.7 | +0.18 [−2.33, +2.70] | 0.768 |
| 2 | 279 | 89.2 | 87.8 | −2.14 [−4.24, −0.34] | 0.761 |
| 3+ | 302 | 87.1 | 88.4 | +0.38 [−2.91, +3.99] | 0.791 |

- **FCS-P1 fails:** the chosen rollout is 0.3 points below EnvScaler T at turn 0, where 3.0 was needed. Over all turns the choice moves accuracy by −0.3, +1.0, −1.4, +1.3, so no compounded gain near 3 points is implied. **By the registered gate, the online arm isn't run, and the line closes: selection doesn't add to a good trained checkpoint.** FCS-P2 and P3 aren't read. Utility here counts all three rollouts' tokens.
- **Why it fails: the verifier is not the weak part.** On turn 0's 229 sets where the rollouts differ in being right, its top score picks a right one 77% of the time. But EnvScaler T is right in 180 of those and wrong in 49, so a switch is 3.7 times more likely to be a loss. Taking the top score, it keeps 150 of 180 and repairs 26 of 49: net −4 sets. The ratio is 3.0, 8.4 and 2.8 at the later turns.
- **What this says about the earlier result.** MT-SO's share of 0.54 came with weaker thinking rollouts, so its alternatives were close in strength. FCS's derivation carried that share over to a set whose alternatives are weaker than the anchor, and took no account of the base rate. A selector gains only when its likelihood ratio exceeds losses over repairs; the prediction should have used that. Here the alternatives are the weaker models, so this result doesn't test two samples of equal strength; that would be a new claim needing its own registration, at about twice the tokens.

Contribution as a reviewer would judge it: a negative result with a mechanism. Selection repairs an untrained model, and a trained checkpoint overtakes it (EnvScaler T 52.5 over two seeds against MT-SO 48.8, at fewer tokens). The base-rate account is simple and was checkable before the run, which is a fault in my derivation, not a discovery.

## 2026-11-07 15:5x UTC: computation ideas, first three tests on recorded runs

**Why:** the computation track had no open method. The user asked for ideas from many angles, tested as they come, with no method fixed (`docs/notes/IDEAS_COMPUTATION.md`). These three cost no GPU; they use the X1 runs (AIME 60, MATH level 5 134, three seeds). All three are exploratory.

- **Clean number (idea 2) fails.** Wrong programs print clean numbers too. On AIME, Qwen3-8B programs printing an integer are right 51% of the time, Qwen3-32B 55%, Qwen3.6-27B 87%. Non-integers are almost never right, which only repeats that AIME answers are integers. On MATH level 5 the shape of the output says little: Qwen3-8B integers 74%, fractions 87%, long floats 62%.
- **Family decides how much mistakes are shared (idea 5).** Qwen3-8B's quick text answer against a second answer, on AIME, as accepted share and precision: its own second seed 25%, 73%; Qwen3-14B 26%, 65%; Qwen3-32B 24%, 67%; gpt-oss-20b 22%, 92%; Qwen3.6-27B 24%, 95%. So a larger model of the same family is a worse check than the model's own second sample, though the gap rests on about 45 accepted answers per pair and has no interval yet. Text against a program from gpt-oss-20b: 11%, 100%, on about 20 accepted. This sharpens XPEER and isn't a new mechanism.
- **Restarting a long think (idea 7) fails.** Length does predict failure: Qwen3-8B on AIME is right on 100% of its shortest fifth of thinks and 6% of its longest. But a cap never helps utility, and restarting early loses. Restarting at 16k gives 70.3% at 27.6k tokens, utility 56.5, against 75.0% at 22.6k, 63.7, when only a think that hits the 28k cap is retried. A long think belongs to a hard problem, not to bad luck, so another run doesn't escape it. Retrying at the cap is the existing rule.

**Running:** Qwen3-8B thinking on AIME and MATH level 5 with the reasoning kept (job 1349138, one seed). X1 stored only final answers, so where an answer first appears couldn't be read. It tests idea 6 offline.

## 2026-11-07 17:0x UTC: computation ideas: three more fail as checks; a different route gives some new answers

**What ran:** Qwen3-8B, no thinking, AIME (60) and MATH level 5 (134), three seeds, three program prompts against the plain program from X1 (`run_math.py`, arms `cert`, `extrap`, `numid`). Exploratory, no prediction registered.

| Arm | AIME: right, tokens; gives an answer, precision | MATH level 5: right, tokens; gives an answer, precision |
|---|---|---|
| Plain program | 21.7%, 615; 55%, 39% | 45.5%, 341; 69%, 66% |
| Program that checks itself (`cert`) | 14.4%, 892; 29%, 47% | 28.1%, 560; 41%, 69% |
| Small cases and extrapolation (`extrap`) | 19.4%, 650; 56%, 35% | 38.1%, 344; 69%, 55% |
| Numeric, then identify (`numid`) | 12.8%, 753; 38%, 34% | 14.7%, 454; 33%, 45% |

- **Certificates (idea 3) fail as a filter at this size.** The harder program loses a third of the right answers and raises precision by 3–8 points. One thing is worth keeping: when it prints FAIL it is nearly always wrong (1 right of 118), so FAIL is a clean reject, but so few are caught that it doesn't pay.
- **Numeric then identify (idea 10) fails:** far fewer right answers, no gain in precision.
- **Extrapolation (idea 9) fails as a replacement** but adds answers: right on 11 of 180 AIME runs where both the plain program and the text answer are wrong (14 of 402 on level 5). As a check it isn't better: plain program and `extrap` agree on 17% of AIME at 70%, against 19% at 74% for two plain programs.

None of these beats a cross-family peer (22% at 92%). At 8B, a harder instruction costs more correct programs than its check gains.

## 2026-11-07 17:0x UTC: Lean as a check on answers (idea 1) loses on cost before any run

**Why this test:** the Lean compiler never accepts a wrong proof, so it could replace agreement as the check. The price decides that, and recorded prover runs give it for free.

Goedel-Prover-V2-8B on miniF2F test (`results/x4/lean_gpv2_test.jsonl`, 3,488 attempts), with the statement given and correct:

| miniF2F problems | Proved per attempt | Tokens per attempt | Tokens per proof | Qwen3-8B thinking, nearest set |
|---|---|---|---|---|
| `mathd` (130) | 61% | 5.2k | about 8.5k | MATH level 5: 92.5%, about 7k |
| `aime` (15) | 18% | 15.7k | about 87k | AIME 24–25: 68%, 16k |
| `imo` (20) | 7% | 18.1k | about 260k | – |

On AIME-level problems a proof costs about five times what thinking costs per right answer, before paying for a formal statement or facing a wrong one. So at 8B a Lean check is reliable but not cheap, and it can't be the check inside a cascade whose fallback is thinking. **Caveats:** miniF2F's `aime` items are 15 older problems, not AIME 24–25, and "the answer is x" could sometimes close by computation, which would be far cheaper than a full proof. **Decision (exploratory):** no GPU run. Idea 1 stays open only for answers that close by `norm_num` or `decide`.

## 2026-11-07 18:1x UTC: ideas 8, 11, 12 and a new one, handoff: none opens the gap; two new tests started

What ran: free tests on recorded data, and the first read of think-to-verify. Why: the user asked for ideas from many angles, each with the cheapest test that could kill it (`docs/notes/IDEAS_COMPUTATION.md`). Exploratory; nothing here decides a method.

- **Think to verify, seed 1 of 3.** Qwen3-8B gets the quick answer and 6,000 tokens of thinking to check it. A yes is always right: 78 of 78 across AIME and MATH level 5. But the same run shows why that means little: a plain think capped at 6,000 finishes, and is right, on 7 of 60 AIME problems and 60 of 134 at level 5, against 11 and 67 for a yes. Mean verification costs 5.8k on AIME, so paying it before a full think loses. The wrong candidates are almost never rejected either: the budget ends first (89 of 93 give no verdict). Short thinks are right, which is the length result again.
- **Hand-off.** Think with Qwen3-8B to a cap, and hand what didn't finish to another model. On AIME at a 6k cap, Qwen3-32B gives utility 67.7, +9.9 [+3.6, +16.2] over a retry by Qwen3-8B itself (3 seeds, intervals over problems). Qwen3-32B alone gives 70.5, so the gain is the stronger model, not the cascade. All tokens have one price in our utility, which favours size. That is a limit of the measure and worth saying in any table.
- **One think, many instances.** With numbers masked, none of MAMO's 652 EasyLP problems share a template and 9% of 211 ComplexLP do. The idea has nothing to amortize here. The library idea is the mined facts of 10-19 under another name.
- **Started.** Python inside thinking by prompt alone (job 1349967), and translation to a solver with the solution count as a free check on ZebraLogic (job 1350022, behind 1349138). The second is the first new problem class in this list, on a standard benchmark with public solutions.
- **MT overflow.** Running at 40,960 changed nothing for thinking arms (0 of 43): each step asks 8,192 tokens, so prompts past 32,768 are refused. Those rows aren't used. YaRN at factor 2 on those 43 conversations runs as job 1349972 (`PREREG_MT.md`).

Contribution as a reviewer would judge it: three negative pilots, and one correction to how we state cost.

## 2026-11-07 19:1x UTC: think to verify fails on three seeds; Qwen3-8B talks about Python and doesn't write it

What ran: the rest of think-to-verify, and the first 100 rows of Python inside thinking. Why: the gap on AIME is between 12% from a quick answer and 63–68% from a long think; both ideas try to narrow it.

- **Think to verify (582 runs).** A yes is right 234 of 237 times (AIME 29 of 30, level 5 205 of 207). It accepts 40% of runs where a plain think capped at 6,000 finishes 34%, at equal tokens (5.8k and 4.8k against 5.9k and 5.1k). Plain thinking wins all the same: its tokens carry on towards an answer, and it can solve what the quick answer got wrong. Verification tokens are lost if the candidate is rejected, and 260 of 277 wrong candidates end with no verdict at all. Closed.
- **Python in thinking, by prompt.** Of 100 finished rows (the shorter ones), 92 mention Python while thinking, 5 write a block there, and 55 blocks appear after the thinking ends. The raw text reads "Let me write the Python code to compute these values", then prose. So the tool isn't used, and this run tests a hint, not the idea. Stopped (job 1349967). The new arm `tirf` opens the block for the model at that point, which is the mechanism START's hints and CoRT's Hint-Engineering address by training or by insertion.

## 2026-11-07 20:2x UTC: ZebraLogic: a scoring bug flattered the cascade; corrected, it matches thinking at half the tokens so far

What ran: Qwen3-8B on ZebraLogic (2502.01100), 10 puzzles per size, one seed; the model translates to a solver, which counts solutions. Why: a free check on a new kind of problem. Exploratory.

- **Bug, mine.** 17 thinking answers scored 0 of all cells though they stopped normally. The parser took only a flat JSON object, and the model also writes a list of rows or a dict of houses. I regraded from the stored text. The table I reported an hour ago (cascade 133 of 140 against thinking 125) was wrong in the cascade's favour.
- **Corrected, 181 puzzles up to 5×4:** thinking 92.8% at 3.8k tokens; translation alone 73.5% at 0.36k; direct 44.8% at 1.3k. Accepting a count of 1 and thinking otherwise: 92.8% at 1.7k. Utility difference +1.0 [−2.9, +5.2], a tie, with accuracy equal at less than half the tokens. Sizes 5×5 to 6×6, where thinking should fall, aren't in.
- **The check:** a count of 1 was right 133 of 141 times.
- **Raw errors.** "There is one house between A and B" becomes `abs(...) == 1` in nearly every failure read, and the repair round repeats it; `p['Name:Eric'] == 'master'` compares a house with a string. That's the missing-fact pattern again, and it explains why 4×2 and 5×2, which lean on such clues, translate worst. The accepted wrong answers read so far drop or merge a clue and still leave one solution.
- **Nearest work.** Logic.py (read in full) reaches 91.4% with Llama 3.1 70B and a DSL, and its section 4.1 names this very check and leaves it unimplemented. So the check isn't our idea. New arms: the fact in the prompt, and thinking on the translation only (job 1351460).

Contribution as a reviewer would judge it: nothing yet; the claim to test is cost at equal accuracy against thinking on a standard benchmark, at 8B, on the hard sizes.

## 2026-11-07 21:2x UTC: ZebraLogic ladder beats thinking in the pilot, pre-registered on held-out puzzles; early exit fails

**Why we ran this.** The computation track looks for ways to get exactly right answers for fewer tokens. These are exploratory pilots, one seed, Qwen3-8B.

**ZebraLogic (idea 14).** The first 10 puzzles of each size. All arms compared on the 231 puzzles where thinking has finished (it runs in order, so what is missing is the last 19, sizes 6×5 and 6×6).

| Arm | Exactly right | Tokens |
|---|---|---|
| Thinking, 16,000 cap | 85.3% | 5,265 |
| Translate, with one fact in the prompt (`trf`) | 81.4% | 405 |
| Translate with thinking (`trt`) | 89.2% | 3,242 |
| `trf`, then thinking if the count is not 1 | 90.9% | 1,971 |
| `trf`, then `trt` | 91.8% | 1,393 |
| `trf`, then `trt`, then thinking | 93.1% | 2,013 |

The three-step ladder gains 9.4 utility over thinking, interval [5.2, 14.0]. A count of 1 is right 185 of 192 times for `trf`, 206 of 210 for `trt`. The gap is at large sizes: past 20 cells thinking gets 19 of 41, `trt` 29 of 41, `trf` 22 of 41. Thinking's 85.3% matches the Qwen3 report's 84.8, which suggests the baseline is sound.

Two things flatter these numbers. I wrote the fact after reading failures on these same puzzles, and thinking was capped at 16,000, with most large puzzles unfinished. `docs/prereg/PREREG_ZL.md` fixes both: 250 unseen puzzles, 3 seeds, thinking at 32,000 (jobs 1351662, 1351663).

**The check is prior art.** SatLM (2023) already abstains on UNSAT and AMBIG, and Logic-LM and ZPS repair from solver output. Any claim here is limited to the cost gate against a current thinking model. ZebraLogic's clues also come from a few templates, so job 1351664 runs the same idea on AR-LSAT, which is real text: the model writes an enumerator and marks options, and exactly one mark is the check.

**Early exit (idea 6) fails.** On 194 raw traces, exit when the quick answer appears in the thinking. A wrong quick answer appears there too: 19 of 44 on AIME, 16 of 49 on level 5. Thinking considers wrong paths on its way. Exit at first sight gives AIME 55.0% against 73.3% and level 5 82.1% against 93.3%; utility falls 17.7 [−27.7, −8.8] and 10.4 [−16.1, −5.2]. Requiring a concluding phrase before the number barely helps (17 of 44 wrong still pass). This is PUMA's premature-exit warning, measured. The ceiling for any exit rule is 36% of tokens on AIME and 50% on level 5, the part after the model first states its own final answer.

## 2026-11-07 22:4x UTC: Python inside thinking looks strong but was compared at unequal budgets; ZebraLogic pilot complete

**Why we ran this.** Both are computation-track pilots aimed at the AIME gap: thinking is accurate but costs about 16k tokens.

**Python inside thinking (idea 13, `tirf`, seed 1).** AIME 80.0% at 11.1k tokens, level 5 92.5% at 5.7k; thinking at 16k gets 69.6% at 15.6k and 92.7% at 8.5k, averaged over four runs. That gap is mostly budget: `tirf` ran with a 28k cap, and 40 of 240 plain AIME runs hit their 16k cap. Cut offline to 16k, `tirf` gets AIME 73.3% at 9.9k, a utility tie with thinking, +6.6 [−1.4, +15.1]; level 5 89.6% at 5.3k, −1.6 [−5.7, +2.3]. Tokens are 37% lower on both. On AIME, 48 of 60 rows ran code, 10 runs failed. The close prior work is START's Hint-infer, which also opens a Python block in the thinking without training. `docs/prereg/PREREG_TIR.md` pre-registers 3 seeds against thinking at the same 28k cap (jobs 1351839, 1351840).

**ZebraLogic pilot, all 250 puzzles.** With the last 19 large puzzles in, thinking at 16k falls to 79.6% at 6.0k tokens (it gets 2 of 10 at 6×5, 0 of 10 at 6×6). The ladder (`trf`, then `trt`, then thinking) gets 91.2% at 2.7k, +13.2 utility [+8.4, +18.4]. Translating with thinking alone gets 88.0% at 3.5k. A count of 1 is right 189 of 197 times for `trf` and 220 of 224 for `trt`. Thinking's 79.6% is below the Qwen3 report's 84.8 because of the 16k cap; the held-out run uses 32k.

## 2026-11-08 02:3x UTC: AR-LSAT, translation without thinking: the check is precise but covers a quarter of the questions

**Why we ran this.** ZebraLogic's clues come from a few templates. AR-LSAT (230 test questions, Logic-LM's split) is real text, so it tests whether the solution-count gate survives outside templates. The model writes a program that enumerates the arrangements and marks the options; exactly one mark accepts. Qwen3-8B, seed 1, exploratory.

| Arm | Exactly right | Tokens |
|---|---|---|
| Thinking, 16k | 75.7% | 7.6k |
| Direct, no thinking | 53.0% | 1.8k |
| Translate, no thinking, up to 3 rounds | 24.8% | 2.5k |
| Translate, then thinking if not exactly one mark | 78.3% | 8.3k |

One mark happens on 61 of 230 questions and is right on 57, 93.4%, where thinking gets 83.6% of the same 61. So the gate adds accuracy, but the gate's own tokens erase the savings: utility +2.3 [−0.6, +5.4], a tie. Of the failed rounds, most are crashes: wrong argument types (113), missing attributes (100), and OR-Tools calls the API does not support (72); 35 programs mark no option and 26 mark several. For comparison, Logic-LM reports 43.0% on AR-LSAT with GPT-4 and SatLM 37.4% with code-davinci-002; thinking at 8B is far above both.

The translation-with-thinking arm crashed when a repair round passed the 20,480-token context (39 rows written). Fixed so a failed request ends the rounds; rerun with a 32,768 context (job below).

## 2026-11-08 04:3x UTC: the multi-turn checkpoint misses were my context fault; corrected, all reproduce

**Why we ran this.** On BFCL multi-turn, two trained 8B checkpoints scored 5–7 points below their papers. 43 long conversations overflowed our 32,768-token context and counted as wrong; their authors run at 64K. We reran those 43 with YaRN at a 65,536 context.

Restated means of four (one seed; the other 757 conversations unchanged): EnvScaler-8B 54.3 (published 52.25), EnvACE-8B 42.1 (45.29), Arctic-AWM-8B 40.1 (42.81), Qwen3-8B thinking 40.8 (42.09). All are inside their pre-registered ranges now (`PREREG_MT.md`). The decisions used the other 600 conversations and stand. EnvScaler remains the strongest open 8B by 12–14 points.

## 2026-11-08 04:3x UTC: AR-LSAT closes the gate on real text; NoWait already answered for Qwen3-8B; thinking at 28k restarted

**AR-LSAT, translation with thinking (all 230).** Exactly one option is marked on 91 questions, right on 83 (91.2%), where thinking gets 84.6% of the same 91. Coverage rises from 61 to 91, but the translation costs 8.4k tokens before any fallback. Against thinking (75.7% at 7.6k): translate then think 78.3% at 8.3k, +2.3 [−0.6, +5.4]; translate with thinking then think 78.3% at 13.4k, −0.3 [−3.5, +3.1]; all three steps 79.1% at 13.6k, +0.4 [−3.1, +4.2]. All ties. So on real text the count check stays precise, but crashes keep its coverage low and the gate does not pay. On ZebraLogic it pays because the clues come from templates the model translates reliably. Idea 14 is a result for template puzzles only, unless coverage on real text can be raised.

**NoWait (idea 17) is answered by its own paper.** NoWait (2506.08343, read) suppresses "wait", "hmm", "alternatively" and 14 other words by logits. It cuts tokens 13–31% on RL-trained models (Qwen3-32B, QwQ-32B, Phi4) at equal accuracy, but on distilled models, Qwen3-4B, 8B and 14B, accuracy falls more as problems get harder (their section 4.3). Our model is Qwen3-8B and our gap is AIME, so I did not run it.

**Thinking at 28k was stuck.** The job ran 144 requests at once on one 3090; after three hours no row had been written since 01:22 UTC, because queued requests passed the client's 3,600 s timeout and restarted. Cancelled and restarted as one seed per GPU with no client timeout, resuming from the rows written (jobs 1352824–1352826).

## 2026-11-08 05:4x UTC: why AR-LSAT translations fail, and a declarations-only arm (idea 18); MechGeo translations refilled

**Why we ran this.** The translate-and-count gate ties with thinking on AR-LSAT because it applies to too few questions. Before trying to raise coverage, I counted how the last round of each translation ends (test split, seed 1).

| Arm | Crash | No option marked | Two or more marked | One marked |
|---|---|---|---|---|
| tr (no thinking) | 108 | 35 | 26 | 61 |
| trt (thinking) | 96 | 19 | 24 | 91 |

Crashes are the largest group: AttributeError 31 and TypeError 23 for tr, mostly misuse of the CP-SAT API, then KeyError and NameError. The first round crashes on 158 and 153 of 230; repair rescues only a third. The could/must/cannot/EXCEPT test is also the model's to code, and 0 or 2+ marks come from it or from a wrong rule.

**Idea 18, declarations only.** The model writes `arrangements()`, one predicate per rule, the question's added condition, one predicate per option, and `KIND`/`EXCEPT`. The harness enumerates, applies the test, and counts a predicate that raises as False, reporting which one raised in the repair feedback. This is Logic-LM's declarations/constraints/options split with enumeration in place of Z3; Logic-LM's GPT-4 programs run on 32.6% of AR-LSAT (39.8% after self-refinement). Pilot on the **dev** split (231 questions) against tr, so the test split stays clean for a prereg (job 1353083). Kill rule: one-mark coverage on dev not above tr's, or precision below 90%.

**MechGeo (SIDE-GT-MG).** The translation job ended with 85 of 176 NL and 137 of 176 LEAN samples; the rest timed out in the client's queue (130 timeouts). Resubmitted with no client timeout, resuming by sample (job 1353077, 2 GPUs). The prereg reads only complete sets.

## 2026-11-08 06:4x UTC: declarations-only translation survives its pilot on AR-LSAT dev (idea 18)

**Why we ran this.** On AR-LSAT the gate covers too few questions, and crashes were the main loss. Idea 18 has the model write only declarations; the harness enumerates and applies the question's test. Pilot on the dev split (231 questions, seed 1, no thinking, up to 3 rounds), test split untouched.

| Arm | Crash (last round) | No mark | 2+ marks | One mark | Right of one mark | Tokens |
|---|---|---|---|---|---|---|
| tr (model writes the whole program) | 132 | 34 | 31 | 34 | 29 (85.3%) | 2.7k |
| trs (declarations only) | 23 | 115 | 41 | 52 | 48 (92.3%) | 1.9k |

It passes the kill rule: one-mark coverage 34 → 52, precision 92.3% (above 90%), and 30% fewer tokens. First-round crashes fall from 169 to 32.

**The new main loss is "no arrangement allowed"** (98 questions). On 47 of them a predicate raised and, counted as False, removed everything (KeyError 20, NameError 7, StopIteration 7); on the rest the rules as written contradict each other. Feedback so far says only "0 arrangements pass".

**Next, arm trsd (same prompt, richer feedback).** An LSAT game always allows at least one arrangement, and so does each rule alone. The harness now reports, without any label, how many candidates each rule keeps alone, how many remain after each rule in order, and how many allowed arrangements each option holds in. A rule that alone keeps none, or the first rule at which the count reaches 0, locates the error. Running on dev with thinking on dev beside it (job 1353376), so the ladder against thinking can be estimated on dev before a test-split prereg.

## 2026-11-08 07:4x UTC: ZebraLogic held-out verdict, three seeds: every prediction holds

**Why we ran this.** The translate-and-count ladder beat thinking on the pilot puzzles, but the pilot's prompt fact was written from those puzzles and thinking was capped at 16k. `PREREG_ZL.md` fixed a clean test: the next 250 puzzles, three seeds, thinking at 32k.

Qwen3-8B: the ladder (translate without thinking; if the solver does not count exactly one solution, translate with thinking; if still not one, think) is right on 95.3% at 2,267 tokens; thinking alone 81.3% at 6,627. Utility +16.18 [+11.74, +20.96], accuracy +14.0 [+9.7, +18.5]. A count of 1 is right 96.6% (no thinking) and 99.6% (with thinking). On the 60 largest puzzles, translating with thinking gets 82.8% against thinking's 46.7%. Our thinking baseline (81.3%) is close to the Qwen3 report's 84.8, so the gain is not from a weak baseline.

**Next, as registered.** ZL-FULL (`PREREG_ZL.md`): Qwen3-8B on the remaining 500 puzzles and Qwen3-4B on the same 250, three seeds each (jobs 1353865–1353869, three of them queued behind finishing jobs to stay within 8 GPUs). The check itself is prior work (SatLM, Logic-LM, Logic.py); the claim is the cost gate in front of a current thinking model.

## 2026-11-08 09:5x UTC: Python forced into thinking: a quarter fewer tokens, no accuracy claim (TIR verdict)

**Why we ran this.** Idea 13: open a Python block inside Qwen3-8B's thinking and paste the output back, with no training (START's Hint-infer is the closest prior work). Pre-registered in `PREREG_TIR.md` against plain thinking, both capped at 28k, three seeds each.

AIME: 70.0% at 11.9k tokens against 64.4% at 16.1k; utility +7.6 [−0.5, +15.9], a tie (P1 fails). Level 5 of MATH-500: 89.8% at 6.0k against 93.0% at 8.5k; accuracy −3.2 [−6.5, 0.0], so the registered non-inferiority margin of 3 points fails (P3). Tokens fall 26% and 30%, both intervals below 0 (P2 holds).

**What the outputs show.** Where thinking wins on level 5, most of tirf's wrong runs executed a program without error and boxed its wrong output: the program modelled the problem wrongly and the model trusted it over its own reasoning. No claim; idea 13 stays open only as a cost observation.

## 2026-11-08 09:5x UTC: AR-LSAT dev: declarations-only translation makes the gate pay on one seed; test run pre-registered

**Why we ran this.** The question is whether the ZebraLogic gain needs templated clues. On AR-LSAT dev (231 questions, seed 1), with thinking run on dev too: thinking 71.0% at 7.7k. Declarations-only translation (trs) then thinking: 77.5% at 7.9k, utility +6.4 [+2.6, +10.4]. The old whole-program arm then thinking: +1.8 [−1.3, +5.3]. The per-rule count feedback (trsd) did not help (45 one-mark questions, 84.4% right, ladder +2.8 [−0.9, +6.6]) and is dropped.

**Why it pays.** On the 52 questions where trs marks one option, thinking is right on only 63.5%; trs is right on 92.3%. The gate covers questions thinking finds hard, not easy ones.

**Next.** `PREREG_LS.md`: test split, three seeds, ladder against thinking (jobs 1354890–1354892). One dev seed only chose the arm.

## 2026-11-08 13:2x UTC: idea 19 (drop one rule) killed; AR-LSAT zero-arrangement losses are a shape mismatch, not one wrong rule

- **Why:** the largest loss of the declarations-only arm (trs) on AR-LSAT dev is that the rules allow no arrangement (98 of 231). If one rule were mistranslated, leaving each rule out in turn would recover the answer with no model tokens.
- **Result:** the fixed accept rule (every satisfiable relaxation gives the same single mark) accepts 3 of 98, 1 right. Kill test: precision ≥ 90% and at least 12 accepted; both fail. With any one rule dropped, 64 of 98 still allow nothing; the gold answer is among the relaxed marks for 16.
- **What the losses are (trsd's label-free diagnostics, 107 zero-allowed dev questions):** 15 have no candidate arrangements at all; 44 have two or more rules that each alone allow nothing; 28 exactly one; 20 fail only jointly. 52 of the 92 with candidates have a predicate that raises.
- **Raw programs read (two with three or more killing rules):** a predicate uses \`boys\`, defined only inside \`arrangements()\` (NameError); the arrangement is keyed by locker while a rule indexes it by child (KeyError \`'Nita'\`); a rule iterates a boolean (TypeError). The model's semantics also slip (a condition requires a person named \`'someone'\`), but the shape and scope faults come first.
- **Reading:** many rules each killing every candidate means the predicates read a different shape than `arrangements()` makes. The next idea (row 20) moves the shape into the harness. Script `poc/ls_loo.py`; raw rows `results/ls_loo_dev_trs_s1.jsonl` (not committed).

## 2026-11-08 19:3x UTC: idea 20 (the harness owns the arrangement's shape) killed on AR-LSAT dev

- **Why:** idea 19's diagnosis put the zero-arrangement losses on a shape mismatch between the model's generator and its rules. Arm `trk` has the model declare entities and attributes; the harness builds the candidates.
- **Result (Qwen3-8B, no thinking, dev, seed 1):** of 231, zero arrangements 111, crashes 91, several or no marks 19, one mark 10 (9 right). trs on the same split: one mark 52 (48 right). Kill line was zero-allowed below 98; it is 111.
- **Raw outputs read:** the shape errors moved into the declaration. The model lists given facts as free attributes (`"gender": ["boy", "girl"]` for every child), marks a shared locker DISTINCT, and writes the names as one dict literal instead of assignments (46 crashes, `NameError: ENTITIES`, unrepaired in three rounds even with the traceback shown).
- **Reading:** a fixed schema does not remove the modelling step, it moves it; an 8B model without thinking fails it more often than writing a free generator. The free form (trs) stays. Run on the idle TITANRTX node (fp16, `--attention-backend TRITON_ATTN`; FlashInfer's prefill fails on Turing), counted within the 8-GPU cap by holding one queued job (lsth3) behind it.

## 2026-11-08 20:4x UTC — idea 21 killed; AR-LSAT: the model sets EXCEPT on "CANNOT" questions, so the harness marks the four wrong options (idea 22)

Idea 21 (the solver's 2–4-mark set as a free check on the thinker's answer), offline on dev trs seed 1 against think seed 1: of 35 questions with 2–4 marks, the gold answer is in the set on 13 (37%; kill line 85%). The cause, read in the programs: on 14 of the 20 four-mark sets the answer is the one option left out. In those programs the question reads "Which one of the following CANNOT be true?", and the model writes `KIND = "cannot"` and `EXCEPT = True`; the harness reverses the test on EXCEPT, so the declared test is the complement. Over dev, 42 of 57 `EXCEPT = True` flags are on questions without EXCEPT. Replaying the final rounds with EXCEPT taken from the text: one-mark right 48 → 61 (one new wrong mark), ladder trs → think 77.5% → 78.8%, ladder tokens 7.9k → 7.5k. Most of the 13 recovered questions were already right in the thinker, so the ladder gain is small; the rest is cost. The fix is a harness change (arm `trse`), not a method; it is pre-registered on the test split as LS-P4–P6 in `PREREG_LS.md` (job 1358718, behind the running trs test job). An "odd one out" reading gated on the word EXCEPT would miss it: only 16 dev questions say EXCEPT.

## 2026-11-08 22:4x UTC — AR-LSAT test: the gate ties with thinking on real text; a scoring bug had under-counted thinking by 13 points

**Why we ran this.** `PREREG_LS.md` tested whether the solution-count gate (declarations-only translation, then thinking if not exactly one option is marked) pays on real text, as it does on ZebraLogic's templated clues. Qwen3-8B, 230 test questions, seeds 1–3.

**The bug.** Reading the thinking runs that "gave no answer" (144 of 690): 100 ended with `\boxed{B}` and no "Answer: B" line, which the AR-LSAT parser did not read. With the parser fixed, thinking is right on 85.8% of test runs, not 72.9%, and on 88.3% of dev, not 71.0%. The remaining 44 unanswered runs were cut off at 16,000 tokens. The ZebraLogic parser is not affected (1 unparsed grid in 250 runs). The fix is in `poc/run_zebra.py`.

**Result (corrected).** Ladder trs → think 85.2% at 8.1k against thinking 85.8% at 7.7k: utility −0.8 [−2.1, +0.5], so LS-P1 fails and the gate ties. One mark is right 90.6% of the time (LS-P3 holds), but thinking is about as accurate on those same questions, so skipping it saves tokens without gaining accuracy, and the translation's own tokens cancel the saving. The EXCEPT fix (trse) also ties with trs (+0.0 [−0.9, +1.0]), and its one-mark precision, 87.7%, is under the 88% line, so it is dropped.

**What this corrects.** Every AR-LSAT comparison against thinking before now used the bad parser:
- the 02:3x and 04:3x UTC entries, where thinking was 75.7% (now 86.5%), so those "ties" were losses for the translation arms;
- the dev result at 09:5x UTC (+6.4 [+2.6, +10.4]), now +1.2 [−1.4, +4.0];
- idea 21's flag counts.

The solution-count claim stays limited to ZebraLogic, where the clues are templated. On real LSAT text, an 8B thinking model is right on about 86% of questions, and translation adds nothing at equal cost. Reversing the order (translate only when thinking hits its 16k cap) would add 4 right answers in 690 runs (+0.6 points), too little to test.

## 2026-11-09 01:5x UTC — ZebraLogic: the count gate pays for three models, on all 750 unseen puzzles for Qwen3-8B

**Why we ran this.** Two open questions about the ZebraLogic gain (translate, accept a count of 1, otherwise think): did it hold beyond the first 250 held-out puzzles, and did it need Qwen3-8B? `PREREG_ZL.md` (ZL-FULL, ZL-OSS) fixed the predictions before the runs. All rows are 3 seeds, utility = 100·right − 0.5·ktok, 95% bootstrap intervals over puzzles.

| Model, puzzles | Ladder | Thinking | Utility, ladder − think | Accuracy, ladder − think |
|---|---|---|---|---|
| Qwen3-8B, 500 new | 95.8% at 2.1k | 83.3% at 6.3k | +14.6 [+11.8, +17.4] | +12.5 [+9.9, +15.1] |
| Qwen3-4B, 250 held-out | 95.5% at 3.0k | 81.5% at 6.4k | +15.7 [+11.7, +19.9] | +14.0 [+10.1, +18.0] |
| gpt-oss-20b, 250 held-out | 98.7% at 1.1k | 75.3% at 8.3k | +26.9 [+22.1, +31.8] | +23.3 [+18.9, +27.9] |

- Every prediction holds (F-P1–F-P4, O-P1–O-P3).
- Over the 750 puzzles never read while writing the prompt, Qwen3-8B's ladder is right on 95.6%. Its thinking scores 82.6%, close to the Qwen3 report's 84.8, which suggests our scoring is in line with theirs. Logic.py reports 91.4 with Llama 3.1 70B on all 1,000.
- A count of 1 is right 96.5–99.6% of the time for every model and arm.
- **Why it pays (idea 15).** On the puzzles the first translation accepts, thinking is right less often than the gate: Qwen3-8B 90.0% against 97.5%, Qwen3-4B 88.5% against 96.5%, gpt-oss-20b 76.1% against 99.6%. On AR-LSAT it was the other way round (93.1% against 90.6%), and the gate tied.
- **Robustness.** Loose matching (letters and digits only) raises thinking by at most 1 point. For gpt-oss-20b, 132 of 750 thinking runs hit the 22k cap; counting them all right would still give only 92.9%.
- **What the gate cannot catch.** Qwen3-8B's 29 wrong accepted translations fall on 15 puzzles, 9 of them wrong in two or three seeds. These are misreadings that still leave one solution: "Eric is the person whose birthday is in September" became "September is house 2". Resampling the same model will not find them.

**Next.** gpt-oss-20b on the other 500 puzzles (ZL-OSS-ALL), for a 750-puzzle headline row. gpt-oss-20b on AR-LSAT (LS-OSS), to test whether a stronger translator changes the real-text tie.

## 2026-11-09 02:2x UTC — idea 24: a minimality check catches half of the wrong translations the count accepts

**Why.** On ZebraLogic, the count gate's remaining errors are translations with one wrong clue that still leave exactly one solution, and they repeat across seeds (see the entry above). ZebraLogic's generator removes clues until none can go without losing uniqueness, so in a faithful translation every clue is needed. A clue that can be dropped with the count staying 1 means some other clue was misread. The check costs no tokens. The decision rule was fixed in `IDEAS_COMPUTATION.md` row 24 before running.

**Result (offline, `poc/zl_min.py`, all four recorded ZebraLogic runs).**
- Of 2,942 accepted first translations, 68 are wrong. The redundant-clue flag catches 35 of them (51%) and wrongly flags 52 of the 2,874 right ones (1.8%). It survives the rule (at least 30% and at most 5%).
- The second flag, the number of clue expressions differing from the puzzle's numbered clues, catches 12 of 68 (18%). It is killed.
- Replayed exactly (a flagged translation goes on to the recorded next rung), the ladder gains:

| Run | Ladder → with the check | Utility gain |
|---|---|---|
| Qwen3-8B, 500 new | 95.8% → 96.4% | +0.55 [+0.04, +1.25] |
| Qwen3-8B, 250 held-out | 95.3% → 96.8% | +1.39 [+0.21, +2.97] |
| Qwen3-4B, 250 held-out | 95.5% → 96.9% | +1.38 [+0.31, +2.81] |
| gpt-oss-20b, 250 held-out | 98.7% → 98.7% | −0.01 |

**Raw rows read.** Most wrong flags on right translations come from the model adding a derived fact. For example, "the person who loves soccer is Eric" was written as `soccer == 2` beside "Eric is in house 2", which makes one expression redundant. A flagged wrong one (5×2-22): "the Huawei P50 and the OnePlus 9 are next to each other" became `abs(...) == 2`, the prompt's rule for "one house between" applied to the wrong clue. With that misreading, the correct clue "there is one house between Alice and Eric" is no longer needed, and the flag fires.

**Reading.** The check is kept as a free part of the gate. It works on a property of how the benchmark was built, so it applies only where puzzles are minimal by construction. The nearest prior work (Amonkar et al. 2505.13252, read) feeds back only solver errors; they note this has no effect on wrong programs that run.

## 2026-11-09 03:2x UTC — AR-LSAT with gpt-oss-20b: the gate pays on real text as registered, but within the cap's reach

**Why we ran this.** With Qwen3-8B the gate tied on AR-LSAT: its translation settled only 23% of questions, all easy for thinking. `PREREG_LS.md` (LS-OSS) tests whether a stronger translator changes that.

**Result (gpt-oss-20b, 230 test questions, 3 seeds; translation at low effort, thinking at high effort capped at 22k).**
- The ladder gets 86.2% at 6.7k tokens and thinking 85.2% at 9.0k. Utility +2.2 [+0.6, +3.9] (LO-P1 holds), accuracy +1.0 [−0.6, +2.5].
- The translation settles 59% of questions (Qwen3-8B: 23%) and is right on 93.9% of them. Thinking is right on 92.2% of those. Half the gain is that precision edge and half is the thinking tokens skipped (idea 15's two terms, +1.0 and +1.2).
- **Parser bug, found by reading raw rows.** 15 thinking answers were a bare letter, unparsed, all right. The fix moved the gain from +3.6 to +2.2.
- **Caveat.** 19 covered thinking runs hit the 22k cap. If they would all have been right, the gain would vanish. A rerun of all 73 capped runs at a 60k cap is pre-registered (LO-CAP, jobs 1360438–40).

## 2026-11-09 04:2x UTC — AR-LSAT with gpt-oss-20b is a tie once thinking has room; ZebraLogic headline 99.2% over 750 unseen puzzles

- **AR-LSAT (LO-CAP, `PREREG_LS.md`).** The 73 thinking runs cut at 22k were rerun with a 60k cap: 70 finished, 60 right.
  - With them, thinking reaches 93.9% and the ladder 92.6%. Utility −0.1 [−1.2, +0.9], so the +2.2 gain registered at 22k came from the cap.
  - A rerun is a fresh sample, not a continuation, so this favours thinking. A corrected estimate, using only reruns that went past 22k, gives +0.3 [−0.9, +1.4]. Still a tie.
  - On the questions the translation settles, thinking without the cap is right 96.1% of the time, against 93.9% for the translation.
  - Reading: the stronger translator settles more questions (59% against 23%) but is no more precise than thinking on them. On real text the count gate ties for both models. The claim stays limited to ZebraLogic, where a count of 1 is right 99–100% of the time.
- **ZebraLogic (ZL-OSS-ALL, `PREREG_ZL.md`).** gpt-oss-20b on the other 500 puzzles: ladder 99.5% at 0.87k tokens against thinking 74.2% at 8.1k, utility +28.9 [+25.3, +32.5].
  - Over the 750 puzzles never read while writing the prompt: 99.2% (Logic.py with Llama 3.1 70B: 91.4 on all 1,000).
  - Counting all 282 capped thinking runs as right would still give only 93.0%.

## 2026-11-09 04:3x UTC — idea 25 killed: on AR-LSAT, agreement between two translations selects questions thinking already solves

**Why.** On real text a single count of 1 is right 90.6–93.9% of the time, below thinking's accuracy on the same questions, so the gate cannot pay (idea 15). Requiring two independent translations to agree should raise precision cheaply. The decision rule was fixed in `IDEAS_COMPUTATION.md` row 25 before computing. The test is an offline replay of the recorded test runs, with 3 seeds per model.

| Gate (thinker) | Coverage | Precision | Thinking on covered | Utility, ladder − think |
|---|---|---|---|---|
| gpt-oss ×2 (gpt-oss, 60k-corrected) | 40.0% | 97.1% | 97.2% | −0.76 [−1.40, −0.15] |
| Qwen3-8B + gpt-oss (gpt-oss) | 14.3% | 100% | 99.7% | −1.60 [−1.82, −1.35] |
| Qwen3-8B ×2 (Qwen3-8B) | 12.5% | 96.5% | 94.2% | −1.22 [−1.90, −0.31] |
| Qwen3-8B + gpt-oss (Qwen3-8B) | 14.3% | 100% | 94.9% | −0.88 [−1.59, +0.05] |

**Reading.** Agreement makes the check more precise, and thinking becomes more accurate on the questions it accepts by the same amount. On AR-LSAT, what a translation can settle and what thinking gets right are the same questions, whatever check is put on the translation. On ZebraLogic they are not: thinking is right on only 75–90% of the puzzles the translation settles. A likely reason: ZebraLogic's thinking errors come from search over a large grid, which the solver takes over, while AR-LSAT's come from reading the rules, which the translation shares. This is a hypothesis to test, not a result.

## 2026-11-09 04:4x UTC — idea 26 killed on AR-LSAT: the gate's edge barely grows with the number of candidate arrangements

**Why.** Idea 25 suggested that the gate pays where thinking's errors come from search, which the solver takes over. On ZebraLogic, the edge of the translation's precision over thinking's accuracy (p − A, on the puzzles the translation settles) is concentrated on large puzzles. For Qwen3-8B it is −2.3 points on puzzles of at most 9 cells and +30.5 on 20 or more. For gpt-oss-20b it is +2.2 and +62.1. The decision rule is in `IDEAS_COMPUTATION.md` row 26. The search size is the number of candidate arrangements, recounted from the recorded programs (`poc/ls_size.py`).

**Result (AR-LSAT test, gpt-oss-20b, thinking with the 60k correction).** By tertile of candidates:

| Candidates | p − A |
|---|---|
| 4–720 | −3.5 [−7.6, −0.3] |
| 720–2,880 | −3.0 [−7.2, +0.1] |
| 2,940–4.8M | +1.3 [−1.1, +3.6] |

The top tertile is not above 0, so the idea is killed. Qwen3-8B shows no trend (+0.0, −7.5, +0.0, with intervals about ±10).

**Reading.** The trend runs the predicted way, but too weakly to route on. The candidate count is the solver's search, not the thinker's: LSAT games are built for deduction by people, so a large arrangement space does not make them hard to think through. Whether the ZebraLogic gain is about search or about templated text is still open. Idea 27, ZebraLogic with paraphrased clues, separates the two.

## 2026-11-09 20:0x UTC — idea 28 survives on dev: a thinking check of the solver's grid, clue by clue, rejects 17 of 20 wrong translations and no right one

**Why.** On GridPuzzle's interim test rows (`PREREG_GP.md`), translations that the solver accepts are right only 82–90% of the time, under the 95% the gate needs. A wrong accepted grid must break some clue as written, because the puzzle has one solution. Reading one clue against a filled table needs no search, so a cheap check could catch it. Rule fixed before the run in `IDEAS_COMPUTATION.md` row 28.

**Result (dev, Qwen3-8B, the 179 count-1 programs of q8bh, 20 wrong; `poc/gp_check.py`).**

| Checker | Wrong grids flagged | Right grids flagged | Check ktok | Checked ladder − plain ladder (seed 1) |
|---|---|---|---|---|
| no thinking, 2,048 tokens | 17/20 | 21/159 | 0.3–0.5 | GridPuzzle −1.4 [−11.9, +8.7]; Mitra-Baral +4.1 [−0.6, +10.9] |
| thinking, 8,000 tokens | 17/20 | 0/159 | 0.8–1.0 | GridPuzzle +4.6 [−0.3, +11.8]; Mitra-Baral +6.2 [−0.3, +14.7] |

- The thinking checker survives on both sets; the one without thinking is mixed (its false flags send right puzzles to an expensive fallback).
- Read by hand (gp-0350, seed 1): the wrong grid puts Sporrin in 2010, and the checker names clue 5 ("the comet discovered in 2010 is either the one Ken Jones discovered or Crecci"); the right grid of the same puzzle passes all five.
- Unflagged count-1 precision: 38/39 on GridPuzzle and 52/54 on Mitra-Baral (seed 1); the 3 missed wrong grids are 1 GridPuzzle `gtr` and 2 Mitra-Baral `gtrt`, all with an empty flag list.
- With the check, the seed-1 dev ladder beats thinking alone by +13.8 [+1.5, +28.0] utility on GridPuzzle and +10.8 [+0.6, +22.4] on Mitra-Baral (dev only; 40 and 43 puzzles).

**Prior work.** Semantic Self-Verification (2501.16961, read in full) checks a formalization with model-written examples per constraint; here the example is the solver's own answer. Its stated gap (a program and its examples share one misreading) is the risk to watch on test.

**Next.** Registered as `PREREG_GC.md` before any test check; runs once GP's test translations finish.

## 2026-11-09 20:0x UTC — 32B side pilot: without thinking, Qwen3-32B's accepted translations are right 96.3% of the time on dev, so the 8B shortfall is model strength

**Why.** If GP-P2 fails at 8B, is the cause human-written text or the small model? Rule fixed before any output (`IDEAS_COMPUTATION.md` row 27): pooled count-1 precision without thinking at least 95% means model strength; under 90% means text at both sizes.

**Result (dev, Qwen3-32B-AWQ, same frozen harness, job 1367026).**

| Set | Seeds 1–3, no thinking: count 1 right | With thinking, seed 1 |
|---|---|---|
| GridPuzzle | 80/85 (94.1%) | 32/32 |
| Mitra-Baral | 104/106 (98.1%) | 41/42 |
| Pooled | 184/191 (96.3%) | |

Against 8B on the same dev puzzles: 38/46 and 64/73 without thinking. By the rule, the shortfall is the model's, not the text's: a template reading of a failed GP-P2 must say that a 32B translator nearly clears the bar on the same puzzles. GridPuzzle alone sits just under 95%. Exploratory; 40 and 48 puzzles.

## 2026-11-09 22:1x UTC — idea 29 killed on dev: listing a loose translation's solutions and checking each grid loses utility, because the checker passes too many wrong grids

**Why.** A translation that allows two or more solutions is the most common final state (22–30% of GridPuzzle test runs), and it goes on to a step costing 11–16k tokens. If the solver lists up to 16 solutions and the idea-28 checker (thinking) reads each grid, the one grid that breaks no clue should be the answer. Rule fixed before the run in `IDEAS_COMPUTATION.md` row 29.

**Result (dev, Qwen3-8B, the 75 count-2 programs of q8bh; `poc/gp_check.py ... enumt`).**

| Set | Programs listed (≤ K) | Right grid among them | Exactly one grid passes | Of those right | Ladder with listing − without (seed 1) |
|---|---|---|---|---|---|
| GridPuzzle | 27 | 18 | 8 | 6 | −0.9 [−1.8, −0.2] |
| Mitra-Baral | 37 | 20 | 6 | 4 | −0.2 [−0.9, +0.7] |

K per step (next step's dev ktok over the check's 0.9 ktok): 16 and 12 on GridPuzzle, 13 and 6 on Mitra-Baral. Killed on both sets.

- Per grid, the checker never flags a right grid (0 of 38), but it passes many wrong ones: it flags 92 of 160 wrong grids on GridPuzzle (58%) and 74 of 101 on Mitra-Baral (73%). In idea 28 it flagged 17 of 20 wrong count-1 grids (85%).
- So where the right grid is listed, several grids usually pass (up to 11), and the step cannot be settled; the checks cost 6–10k tokens per listed program for nothing.
- What it says about the checker: the wrong grids here satisfy every clue the translator wrote, and the clue they break is the one the translator missed or weakened; the checker misses the same clue 27–42% of the time. This is SSV's stated gap (a program and its check sharing one misreading), measured. It is the risk to `PREREG_GC.md` on test, where a wrong count-1 grid is also one that satisfies every clue as translated.

## 2026-11-09 22:1x UTC — PREREG_GP, GridPuzzle part: the gate pays on human-written grid puzzles and grows with size, but accepted translations are right only 84–94% of the time

**Why.** ZebraLogic's clean gain could come from its templated clues or from search that the solver takes over. GridPuzzle has 215 human-written test puzzles (3×4 to 4×6), Qwen3-8B, 3 seeds.

**Result.** Ladder (translate quickly; if the count is not 1, translate with thinking; then think) against thinking alone: utility 62.6 vs 58.0, difference +4.6 [+0.4, +8.9]; accuracy 71.8% vs 63.7%. Count-1 precision: 84.1% quick, 94.3% with thinking, under the registered 95%. Edge on accepted puzzles: +41 points on 4×5 and 4×6, −2 on 3×4 and 3×5. On 4×6 grids alone, thinking gets 23.1% and the ladder 59.0%.

**Reading.** As registered, P2's failure decides: the template explanation is supported and the claim stays limited to templated puzzles. But the other two predictions hold, so both effects are real: search drives the gain on large grids, and human text lets wrong translations through at 8B (32B nearly clears the bar on dev). Mitra-Baral (P4, P5) follows when its re-run finishes. The registered follow-up, a thinking check of the grid clue by clue (`PREREG_GC.md`), is running on GridPuzzle's test programs.

## 2026-11-09 23:1x UTC — PREREG_GC, GridPuzzle part: the clue-by-clue check lifts accepted precision to 95.4% and the ladder's lead over thinking to +6.6 utility

**Why.** GP-P2 failed: accepted translations were right only 84.1% (quick) and 94.3% (thinking) of the time. The registered follow-up has the model, with thinking, check each accepted grid clue by clue; a flag sends the puzzle on.

**Result (GridPuzzle test, 215 puzzles, 3 seeds, 632 accepted programs).** All three GridPuzzle predictions hold:

| | Plain ladder | Checked ladder | Thinking alone |
|---|---|---|---|
| Accuracy | 71.8% | 74.7% | 63.7% |
| ktok | 18.3 | 20.2 | 11.4 |
| Utility | 62.6 | 64.6 | 58.0 |

- Accepted precision 562/589 = 95.4% (bar 95%); checked − plain ladder +2.0 [+0.3, +4.0]; checked ladder − thinking +6.6 [+2.9, +10.6].
- Wrong grids caught: 28/39 from quick translations, 6/22 from thinking translations; right grids wrongly flagged: 9/571.
- On dev it caught 17/20. The drop on test is in the thinking translator's errors, which the checker mostly repeats (SSV's stated gap, now measured).

**Reading.** On human-written grid puzzles a cheap second reading by the same model is enough to bring the gate to the registered precision, just. Its limit is clear: it fixes careless quick translations, not the model's own considered misreadings. Mitra-Baral follows.

## 2026-11-10 00:1x UTC — PREREG_GP, Mitra-Baral part: on small human-written grids the ladder ties thinking (90.1% vs 85.5%, utility +2.9 [−3.3, +9.2])

**Result (94 test puzzles, all 3×4, 3 seeds).** Ladder 90.1% at 9.8 ktok against thinking 85.5% at 6.3 ktok; utility 85.2 vs 82.3, difference +2.9 [−3.3, +9.2], so GP-P4 fails on utility. Accepted precision: 90.7% quick, 99.1% with thinking. Beside prior work (GP-P5): GPT-4 writing ASP 92% (Ishay et al. 2023), Logicia 71%.

**Reading.** As on GridPuzzle's 3×4 and 3×5 grids, small puzzles leave thinking little search to lose, so the gate's edge is small; the registered decision (P2 fails → template reading) stands. The 8B ladder comes within 2 points of GPT-4's published ASP pipeline on the same puzzles.

## 2026-11-10 00:1x UTC — idea 30 killed on dev: a gpt-oss-20b checker catches more near-miss wrong grids than Qwen3-8B (219 vs 166 of 261, p = 3e−10) but flags 3 of 38 right grids against 0

**Why.** Qwen's checker repeats its own misreadings (6 of 22 wrong thinking translations caught on test). Idea 5 found model family matters most for shared mistakes. Rule fixed before the run in `IDEAS_COMPUTATION.md` row 30.

**Result (dev; the 261 wrong and 38 right grids listed from count-2 programs, paired with Qwen's checks).**
- Wrong grids flagged: gpt-oss (low effort) 219, Qwen3-8B (thinking) 166; discordant pairs 64 against 11, exact McNemar p = 3e−10.
- Right grids flagged: gpt-oss 3, Qwen 0. The rule required no more than Qwen, so the idea is killed.
- On the 179 count-1 programs: gpt-oss catches 18/20 wrong (Qwen 17/20), flags 2/159 right (Qwen 0), at 0.3–0.6 ktok (Qwen 0.9).
- The two count-1 false flags, read by hand, are gpt-oss misreadings, not label errors: an "of X and Y, one is A and the other is B" clue read as both being A, and "either the July game or Bubble Bombs" judged false for Bubble Bombs.

**Reading.** The other family does decorrelate the misses, as idea 5 predicts, but brings its own misreadings onto right grids. Requiring both checkers to flag would keep 0 false flags but catch only 155; either one flagging catches 230 with 3 false flags. No combination is tested here; the trade-off is noted for later.

## 2026-11-10 01:2x UTC — idea 31 on dev: checking one clue per call catches more wrong near-miss grids (203 vs 166 of 261, p = 2e−6) but has no use that gains utility yet

**Why.** The whole-grid checker misses about a third of wrong grids that satisfy every translated clue (idea 29). Asked about one clue at a time, the model cannot carry one reading of the table through the list. Rule fixed before the run in `IDEAS_COMPUTATION.md` row 31, the same as idea 30.

**Result (dev; the same 261 wrong and 38 right listed grids, paired with Qwen's whole-grid thinking check).**

| Checker | Wrong flagged (of 261) | Right flagged (of 38) | ktok a grid | Rule |
|---|---|---|---|---|
| Whole grid, thinking (idea 28) | 166 | 0 | 1.7 | reference |
| One clue per call, thinking | 203 (discordant 49 vs 12, p = 2e−6) | 0 | 4.7 | passes |
| One clue per call, no thinking | 201 (59 vs 24, p = 1.5e−4) | 2 | 1.5 | killed |

- The gain is all on GridPuzzle (132 vs 92 of 160). On Mitra-Baral it is 71 vs 74 of 101.
- On the 179 count-1 programs, the use idea 28 tested, per-clue checking is worse. With thinking it catches 16/20 wrong and flags 3/159 right, at 2.6–3.6 ktok; the whole-grid check catches 17/20 and flags 0, at 0.9 ktok.
- The false flags, read against the gold grids, are plain misreadings of easy clues ("Owens is staying for 3 days" judged false when the row says 3). Many independent calls each add a small error chance, so false flags grow with the number of clues.
- Exploratory, not registered: idea 29's listing rerun with the per-clue check, with K recomputed from its cost, still loses: −0.5 [−0.9, −0.1] on GridPuzzle and −0.3 [−0.6, −0.1] on Mitra-Baral. Few listings settle, because the right grid is in the list only about half the time.

**Reading.** Factoring the check finds wrong grids the whole-grid check passes, as Chain-of-Verification found for factored answers. It also costs 2.7 times as much, so it is not yet separated from simply spending more on checking. Idea 32 compares it with three whole-grid samples at the same cost. No prereg, because no use gains utility on dev.

## 2026-11-10 02:2x UTC — PREREG_GC, Mitra-Baral part: with the clue check, the ladder beats thinking on small human-written grids too (93.6% vs 85.5%, utility +5.6 [+0.9, +10.9])

**Result (94 test puzzles, 3 seeds, 376 count-1 programs checked).** The check flags 13 of 16 wrong grids and 1 of 360 right ones, and accepted precision rises to 99.2%. GC-P1 and GC-P4 hold. Without the check, the ladder tied thinking on this set (+2.9 [−3.3, +9.2]).

| Mitra-Baral test | Accuracy | ktok | Utility |
|---|---|---|---|
| Thinking alone | 85.5% | 6.3 | 82.3 |
| Plain ladder | 90.1% | 9.8 | 85.2 |
| Checked ladder | 93.6% | 11.4 | 87.9 |

Over both registered sets, the checked ladder now beats thinking: +6.6 [+2.9, +10.6] on GridPuzzle and +5.6 [+0.9, +10.9] on Mitra-Baral. On Mitra-Baral it matches GPT-4's published ASP pipeline (92%) using an 8B model.

**AR-LSAT, the registered next step, is not run.** A perfect check could only bring ladder − think to +0.3 [−0.4, +1.2] there, so no check can change that verdict (details in `PREREG_GC.md`).

## 2026-11-10 02:2x UTC — idea 32: idea 31's per-clue gain is compute, not separation (pooled 203 vs 195 of 261, p = 0.3)

**Result (dev, the same near-miss grids).** Three samples of the whole-grid thinking check, flagging when any flags, cost 5.1 ktok a grid against 4.7 for per-clue. Pooled, they catch 195 against 203 wrong grids (discordant 19 vs 27, p = 0.3), and flag 1 against 0 of 38 right ones. By the rule fixed in `IDEAS_COMPUTATION.md` row 32, the gain of idea 31 is recorded as spending more on checking, not as checking clues separately. No claim about factoring stands.

The two sets go opposite ways: on GridPuzzle per-clue wins (132 vs 112 of 160, p = 5e−4), on Mitra-Baral repeated samples win (83 vs 71 of 101, p = 0.002). This split was not registered, so it is a lead only: separation may help where grids are large and clue lists long.

## 2026-11-10 06:4x UTC — idea 35: thinking fixes misread clues but not missing constraints; translations that allow several grids are the middle step's main failure

**Question.** Where do the translation steps fail, by clue? The cheap step's failures are the reason the ladder pays for a thinking translation (17.5 ktok on GridPuzzle, more than thinking alone), so the cause sets which fix can work. No model call: `python poc/gp_misread.py q8b` evaluates every clue expression of every final test program (Qwen3-8B, seeds 1–3) on the true grid, through the same interface as the solver, in a `python -I` subprocess.

**How a program fails (GridPuzzle test).** An expression false on the true grid is a misreading, because a right translation always holds on it.

| Final program | gtr (no thinking), 645 | gtrt (thinking), 640 |
|---|---|---|
| One solution, right | 206 | 365 |
| One solution, wrong | 39 (31 with a misreading, 8 a miscopied value name) | 22 (14, 8) |
| No solution | 158 (157 with a misreading) | 36 (all) |
| Several solutions | 170 (85 with a misreading, 85 without) | 170 (15, **155 without**) |
| Crash | 72 | 47 |

- Thinking cuts misreadings by 3–9 times per clue form. Numeric differences go from 10.6% misread to 1.2%; 85 of 130 misread differences in `gtr` hold once two values swap, i.e. "4 more than" written the wrong way round.
- Thinking does not reduce translations that allow several grids: 170 in both arms. In `gtrt`, 155 of these have no misread clue; they are too weak. That is the step's largest failure (24% of runs), and the generic feedback ("one clue is wrong") does not describe it.
- Mitra-Baral is the same pattern at a smaller scale: several solutions without a misreading are 30 → 26 runs of 282, while programs with a misreading fall from 90 to 18.

**Which clues are too weak.** Judged against a right translation of the same puzzle (a one-solution right program from another seed or arm; puzzles that have one), a clue is weak if its expressions allow an assignment the right program's expressions for it rule out. In `gtrt` on GridPuzzle, weak rates are 17% for "Of A and B, one is X and the other Y", 19% for "A, B and C are all different", 11% for "either A or B", and 0–7% for order, difference, equality and negation clues. 31 of 33 several-solution programs have a weak clue, against 61 of 220 right programs, so a weak clue is nearly necessary for the failure, not sufficient.

**A tested explanation that covers a third.** A convention of these puzzles is that the things a clue names are different rows unless it equates them ("either the event with 50 attendees or the graduation job" means the graduation job did not have 50; "the four conductors are Roderick, the one on June 10, ..." means all four differ). Adding exactly the separations the right program implies between the clue's named values fixes 45 of 389 weak clues in `gtr` and 29 of 208 in `gtrt` when only values of two non-first categories count, and 93 of 389 and 68 of 208 (24% and 33%) once the first category's values named in the clue count too (`all different` 6 of 7, `either-or` 21 of 45 in `gtrt`). Read by hand, most of the rest are garbled compound clues: a wrong second branch of a disjunction, a description resolved to the wrong value that happens to hold on the true grid. (Corrected 07:4x UTC: the first version counted only the two-category separations and read "about 14%".)

**Reading and consequence.** The middle step's money goes into thinking that repairs misreadings, while its main failure is missing constraints, which thinking leaves as they are. Idea 33's second branch (show two solutions and ask which clue rules one out) targets exactly this, so its several-solution rounds are the part to read in its dev result. Limits: the weakness test is relative to one right program and covers only puzzles that have one; clue forms are read off the text by patterns and are descriptive only.

## 2026-11-10 07:4x UTC — idea 36: read by utility, ideas 30 and 31 tie the thinking check instead of losing; the hand-set "no right grid flagged" rule was far too strict

**Derivation.** A flag sends a count-1 program to the next step, which is right with probability A and costs k ktok. Among flagged programs let w be the share that are wrong. The flag gains w·(100A − 0.5k) and loses (1 − w)·(100(1 − A) + 0.5k), so flagging pays iff **w > (1 − A) + 0.5k/100**. The check as a whole pays iff that gain, summed over flags, exceeds its own cost, 0.5·k_check per checked program. On dev (seed 1) the break-even flag precision is 0.41 (GridPuzzle, next step `gtrt`: A 0.68, 16.1 ktok) and 0.48 (thinking: A 0.57, 11.6 ktok); 0.33 and 0.36 on Mitra-Baral. So more than half of the flags may hit right grids before flagging stops paying. Ideas 30 and 31 were judged by "no more right grids flagged than 0 of 38", a threshold I picked, not this one.

**Re-read with idea 28's own replay** (`python poc/gp_check.py eval q8bh q8b --dev --arms checkt,checkt_oss,checkt_pc,check_pc`, dev, seed 1; checked ladder minus plain ladder, utility):

| Checker | GridPuzzle (40) | Mitra-Baral (43) | Check ktok |
|---|---|---|---|
| Qwen3-8B, thinking, whole grid (idea 28, registered) | +4.6 [−0.3, +11.8] | +6.2 [−0.3, +14.7] | 0.8–1.0 |
| gpt-oss-20b, whole grid (idea 30) | +4.5 [−0.5, +11.9] | +6.4 [−0.1, +14.9] | 0.3–0.6 |
| Qwen3-8B, thinking, one call per clue (idea 31) | +3.5 [−1.5, +10.7] | +5.4 [−1.0, +13.8] | 2.5–3.6 |
| Qwen3-8B, no thinking, one call per clue | +3.9 [−1.4, +11.3] | +6.1 [−0.4, +14.5] | 0.9–1.3 |

All four pass idea 28's rule, and their differences from the registered checker (−1.1 to +0.2) are far inside the noise of 40 puzzles. The false flags that "killed" idea 30 (3 of 38) cost little, because the next step is right most of the time. The corrected verdict: on dev, the checkers tie; checker choice cannot be settled at this size, and the cheaper ones are not worse. The registered GC result is unchanged.

**Consequence for later rules.** A checker or gate is judged by the ladder replay or the break-even precision above, never by a zero-false-flag threshold. The size of the dev set, not the rule, limits what these comparisons can show: differences of a few utility points need the test set.

## 2026-11-10 09:4x UTC — idea 38, prior-work baseline: Schrader et al.'s per-clue search (gts) does not replace the thinking translation as the middle step (pooled −0.6 [−6.0, +4.0])

**What ran.** Arm `gts` (`poc/run_zebra.py`): the search of Schrader et al. 2025 (2512.17093) on our solver and prompt, Qwen3-8B with no fine-tuning: a header from 5 samples, then per clue 5 samples at temperature 1.0 (10 more if none fits), the one leaving the fewest solutions kept, one step back, otherwise the clue is skipped. Dev, seeds 1–3, both sets (job 1372208, 25 min).

| Dev | gtr (no thinking) | **gts** | gtrt (thinking translation) | think |
|---|---|---|---|---|
| GridPuzzle (40), accuracy | 31.7% | **48.3%** | 67.5% | 57.5% |
| GridPuzzle, ktok | 1.0 | **4.5** | 16.1 | 11.6 |
| GridPuzzle, count-1 precision | 38/47 | **48/48** | 24/24 | — |
| Mitra-Baral (48), accuracy | 50.7% | **59.0%** | 72.9% | 67.4% |
| Mitra-Baral, ktok | 0.5 | **1.7** | 12.5 | 6.4 |
| Mitra-Baral, count-1 precision | 64/73 | **74/79** | 33/35 | — |

**Rule (IDEAS row 38, fixed 08:4x before the run):** ladder gtr → gts → think minus gtr → gtrt → think, per puzzle-seed: GridPuzzle +3.3 [−3.1, +9.5] (120), Mitra-Baral −4.0 [−12.2, +2.6] (135), **pooled −0.6 [−6.0, +4.0] (255) → killed; gtrt stays** (`python poc/gp_eval.py --gts`).

**Reading.** The search alone beats one quick translation by 17 points on GridPuzzle at 4.5× its tokens and a quarter of the thinking translation's, and its count-1 answers are right 48 of 48 times; but it reaches count 1 in only 40% (GridPuzzle) and 55% (Mitra-Baral) of runs, so the ladder pays thinking for the rest. Where it does not reach count 1 (137 runs): 75 skip a clue because every sample contradicts the clues kept before it, the other 62 keep a reading of every clue and still allow two grids (62): the strongest sampled reading of some clue is still too weak, the missing-constraint failure of idea 35. In Schrader et al.'s own table, search gains Qwen3-8B nothing on GridPuzzles without fine-tuning (21.2% with search after fine-tuning); here, on our interface, it gains 17 points, but stays below thinking alone (57.5%).

**Next (same tick).** The joint choice (idea 38's new part): pick one reading per clue (or a skip) so that the whole program has exactly one solution, fewest skips first, then votes, on the samples gts already drew, so with no new tokens (`poc/gp_joint.py`, CPU job 1372504; rule in IDEAS row 38). It can only help the 75 with a skip; the 62 with weak readings needs a stronger reading than any sample. gts on test is running as the prior-work baseline (job 1372505).

## 2026-11-10 10:5x UTC — idea 38 killed: choosing readings jointly adds almost nothing, because the right readings are mostly not among the samples

**What ran.** `poc/gp_joint.py` (CPU job 1372504, 5 min), on the readings gts sampled on dev (no new tokens): one reading per clue, or a skip, such that the program has exactly one solution; fewest skips first, then the largest product of vote shares; found by CP-SAT with cuts (a selection that keeps two solutions x, x' is cut together with every selection whose readings all hold on both).

| Dev | right count-1, gts | right count-1, joint | wrong count-1, gts / joint | **ceiling** (a gold-true selection whose one solution is gold) |
|---|---|---|---|---|
| GridPuzzle (120 runs) | 48 | 52 | 0 / 2 | **53** |
| Mitra-Baral (144 runs) | 74 | 74 | 5 / 8 | **75** |

**Rule (IDEAS row 38):** ladder gtr → joint → think minus gtr → gtrt → think: GridPuzzle +4.5 [−3.3, +13.4], Mitra-Baral −3.9 [−12.0, +2.7], **pooled −0.0 [−5.7, +5.6] → killed** (`python poc/gp_eval.py --gts --joint`).

**Why it fails (the ceiling column).** Even an oracle that knew which sampled readings are right could reach gold as the one solution in only 53 of 120 GridPuzzle runs and 75 of 144 Mitra-Baral runs, 5 and 1 more than gts's greedy search already gets. In the remaining runs, some clue has no right reading among its 5–15 samples, or the right readings together still allow two grids. So the per-clue samples of the quick model are the limit, not how they are combined; my prediction (more count-1 runs, precision at least 90%) held for count-1 share on GridPuzzle only (54 vs 48) and its precision did hold (52/54, 74/82), but there was nothing left to gain. This agrees with idea 35: the failures are readings the quick model does not produce, not wrong choices among readings it does.

**Idea 33 (dev, finished):** step 1 +0.6 [−2.9, +4.3], step 2 +0.5 [−5.3, +6.4]: both pass the registered point-estimate rule with intervals that hold 0; registered on test as PREREG_GP addendum GP-LOC (predicting a tie, as Sarkar 2026 found).

**GC32, GridPuzzle part (Qwen3-32B-AWQ, test, 3 seeds):** checked ladder 82.6% at 10.5 ktok against thinking 70.1% at 8.9: utility +11.7 [+8.1, +15.6], accuracy +12.6 [+9.3, +16.1]; unflagged count-1 precision 836/846 = 98.8%. GC32-P1 (GridPuzzle) and GC32-P2 hold. GC32-P4: on 4×5 and 4×6 grids the ladder's accuracy gain over thinking is +26.0 [+18.7, +33.3] for 32B against +21.9 [+14.2, +30.1] for 8B: lower bound above 0 holds, but "smaller than 8B's" fails. The larger thinker does not close the gap on the largest grids (28.2% thinking on 4×6 for 32B), which supports search, not reading, as what thinking lacks there. The Mitra-Baral check (job 1372744) completes the prereg.

## 2026-11-10 11:5x UTC — GP-LOC (pre-registered, test): telling the quick translator which clues conflict makes it fit the solver, not reread the clue (step 1 −1.6 [−3.3, −0.0]); GC32 complete; gts test baseline

**GP-LOC step 1** (Qwen3-8B, test, 3 seeds, 927 puzzle-seeds; PREREG_GP addendum). Localized feedback (a minimal set of conflicting clue expressions, or two of the solutions) against generic feedback, in the quick translation step: ladder utility −1.64 [−3.34, −0.01] pooled → the generic feedback stays. Accuracy of the step itself does not move (35.5 vs 35.7%, 53.5 vs 53.5%).
**Mechanism, from the rounds.** Round 1 is the same prompt in both arms (right/wrong count-1 stops 163/24 vs 167/24 on GridPuzzle). After feedback, the localized arm reaches count 1 more often in rounds 2–3 (86 vs 54 on GridPuzzle, 38 vs 20 on Mitra-Baral) but those repairs are wrong far more often (43% vs 28% on GridPuzzle; 45% vs 35% on Mitra-Baral). Pointing at the conflicting expressions lets the model edit exactly those until the solver reports one solution: the repair satisfies the check instead of the clue text. The count-1 gate then passes more wrong grids (61 vs 39 wrong stops on GridPuzzle), which the next steps never see. Relative to prior work: Sarkar 2026 found minimal-core repair no better than generic (89.6% vs 88.3%) with no multi-solution case; we find it slightly worse in utility, and the reason is that more precise feedback makes the free check easier to game. That is a caution for any self-repair against a verifier the model can read, and it is the same base-rate effect as MT-FCS: what the check accepts after repair is less often right than what it accepts first time.
**GC32 complete:** Mitra-Baral checked ladder 96.1% vs thinking 93.3%, utility +2.9 [+0.6, +5.5]; with GridPuzzle (+11.7 [+8.1, +15.6]) and unflagged count-1 precision 98.8% / 99.8%, P1–P3 hold, so the claim covers Qwen3 8B and 32B. Registered next test: a second family, gpt-oss-20b (PREREG_GC addendum GC-OSS; jobs 1372925–1372927, 3 seeds, dev format pilot first).
**gts on test (prior-work baseline, Schrader et al. 2025, no fine-tuning):** GridPuzzle 50.4% at 4.3 ktok, count-1 precision 281/311 = 90.4% (dev's 48/48 was luck); Mitra-Baral 56.0% at 1.6 ktok, 138/158. As the middle step in place of the thinking translation: −0.3 [−2.5, +1.7] pooled, a tie, consistent with the dev kill. Against the published table: their fine-tuned Qwen3-8B with search reaches 21.2% on GridPuzzles; our untuned reimplementation reaches 50.4% on our split (not paired). Thinking alone is 63.7%, and the checked ladder 74.7%.

## 2026-11-10 12:4x UTC — idea 39 killed: after a feedback-guided repair, a free check's pass is about as precise as a fresh first pass on the same problem; the large raw drop is selection

**Why.** Candidate paper idea A (RELATED_WORK, 12:2x): a free check's pass is worth less after the model repairs against the check's feedback. Prior work reports the raw version (test-feedback overfitting in code, 2608.09740; acceptance rising while truth falls, VRR-Stop 2607.17641). Rule (IDEAS row 39, fixed 12:3x before any number): per problem, precision of passes reached after at least one repair minus precision of first-attempt passes of the same problem in other seeds; forward only if below 0 with the interval excluding 0 in at least two domains besides grids.

**Result** (`python poc/repair_precision.py`, stored runs, no model call):

| Domain (models) | First-attempt passes right, raw | Repaired passes right, raw | **Same problem, repaired − first** | Problems |
|---|---|---|---|---|
| BIRD SQL, repair from the execution check (Qwen3-8B, 14B, 3.5-9B, Nemotron-3-Nano) | 52–59% | 27–38% | **+0.003 [−0.027, +0.032]** | 581 |
| Word-problem optimization programs (5 models, 4 sets) | 29–72% | 17–66% | **+0.003 [−0.028, +0.033]** | 676 |
| ZebraLogic translation, solver count (Qwen3-4B, 8B, gpt-oss-20b) | 97–100% | 88–100% | **−0.019 [−0.038, −0.004]** | 266 |
| GridPuzzle, thinking translation, 8B / 32B | 93–98% | 96–97% | +0.010 [−0.048, +0.067] / +0.043 [+0.000, +0.098] | 52 / 46 |
| GridPuzzle, quick translation, 8B | 87% | 57–72% | not identifiable (5–6 puzzles have both) | — |

**Verdict: killed** (one non-grid domain, ZebraLogic, below 0, by 2 points). Raw post-repair precision is 7–31 points lower in every domain, but on the same problems the difference is zero within ±3 points for SQL and programs: repairs happen on harder problems, and a hard problem's first passes are as often wrong. So "the check is worth less after repair" is mostly selection, not the repair gaming the check. What stands from GP-LOC is narrower: on the same puzzles, feedback that names the conflicting clues produces less precise passes than generic feedback (a comparison between feedback types, not between repaired and fresh passes). The fresh-sample job for the 8B quick grid arm (1373018) was cancelled before it started, since it could not change the decision.

**Relative to prior work.** Comparisons of pass precision before and after repair that do not pair by problem (as in our own GP-LOC rounds table, and pooled rates in the code literature) overstate the effect; a reviewer would ask for this pairing. That is a methodological caution, not a paper.

## 2026-11-10 16:1x UTC — idea 34: thinking fails large grids at search, not reading; gpt-oss-20b's plain ladder beats its thinking on both grid sets; trip planning registered (PREREG_NP)

**Idea 34 (rule fixed 06:4x UTC, IDEAS row 34).** Thinking was given each clue as a verified-right formal constraint next to the text: a count-1 program whose grid is the gold grid, with the instruction that it is exactly right and no code allowed (arm `thinkf`). This removes reading and keeps search. Setup: Qwen3-8B, GridPuzzle test, the 150 puzzles with such a program, 3 seeds, paired with plain thinking on the same puzzle-seeds (`python poc/gp_eval.py --thinkf`).

| Grids | Puzzles | Thinking + right constraints | Thinking | ktok | Share of thinking's errors removed |
|---|---|---|---|---|---|
| 4×5, 4×6 | 42 | 54.0% | 49.2% | 14.9 vs 15.3 | **+0.09 [−0.16, +0.29]** |
| 4×4 | 29 | 77.0% | 70.1% | 11.1 vs 11.3 | +0.23 [−0.21, +0.52] |
| 3×4, 3×5 | 79 | 93.2% | 93.2% | 7.1 vs 6.9 | +0.00 |

**Verdict as registered:** the upper bound 0.29 is below 0.5, so on large grids search is the main cause of thinking's errors. Handing thinking a right reading of every clue removes at most about a third of its errors, at the same tokens. On the same puzzles the ladder reaches 75–76% on 4×5 / 4×6 (GP test). The paper's mechanism stands: the gate wins because the solver takes over search, not because the translation reads better than thinking does. This agrees with ZebraLogic's "curse of complexity" (2502.01100: accuracy falls with search-space size). It adds the intervention: a right reading, given for free, does not rescue thinking. Caveat: these are the puzzles with a right translation, which are the easier ones.

**GC-OSS, plain ladder (reported; the registered checked ladder waits for the check runs, jobs 1374195–6).** gpt-oss-20b, effort low for the quick translation and high for thinking, 3 seeds:
- GridPuzzle: ladder 84.5% vs thinking 76.9%, utility +5.5 [+1.8, +9.3]. Count-1 precision is 95.9% for the quick translation and 99.3% for the thinking translation. On 4×5 / 4×6 the ladder adds 15–18 points; on 3×4 it loses 4.
- Mitra-Baral: ladder 97.9% vs 94.7%, utility +3.5 [+1.0, +6.2].
- So the gate's win over thinking holds for a second model family before any check is added.

**Next domain registered: PREREG_NP** (15:1x UTC). NaturalPlan Trip Planning on Amonkar et al.'s 100 trips, where they find formalizers losing most consistently. 95 of the 100 have exactly one valid plan. A domain-general CP-SAT interface counts the plans (`poc/run_plan.py`). A dev format pilot is queued.

## 2026-11-10 19:5x UTC — GP-LOC step 2: localized feedback does not help the thinking translation either; NaturalPlan interim (gpt-oss-20b, reported row): thinking translation alone ties thinking at twice the tokens; a harness false-pass bug found and fixed

**GP-LOC step 2** (PREREG_GP addendum GP-LOC, test, Qwen3-8B): localized minus generic feedback in the thinking translation, ladder utility pooled **−1.80 [−4.59, +0.79]** over 309 puzzle-seeds (GridPuzzle −1.7, Mitra-Baral −2.1). Generic feedback stays at both steps. GP-LOC is closed: telling the translator which clues conflict does not pay, in line with Sarkar 2026.

**NaturalPlan, gpt-oss-20b (reported row of PREREG_NP; final for `trct` and `think`, 100 trips × 3 seeds).** Its quick-translation rows are being rerun (item below), so the ladder itself is not read yet.

| Arm | Accuracy | ktok | Count-1 precision |
|---|---|---|---|
| Thinking | 71.3% | 14.0 | — |
| Thinking translation alone (`trct`, count 1 gives its plan) | 71.0% | 28.6 | 213 / 215 |
| D&P-3 (addendum NP-DP) | 93.0% | 87.7 | — |
| SC-3, majority of 3 thinking answers | 87.0% | 42.0 | — |

- The thinking translation is almost never wrong when it reaches one plan (99%), but it reaches one plan on only 72% of runs, and costs twice thinking's tokens. trct alone − think: −0.3 [−7.3, +6.7] points, so P4 (Amonkar et al.'s verdict reproduced) holds for this model.
- Majorities pay here: D&P-3 and SC-3 each add 16–22 points over one thinking run, but at 3–6× the tokens. Under our price (0.5 per ktok), SC-3 beats D&P-3 on utility.

**Harness fault (PREREG_NP addendum NP-FIX).** I re-ran all stored final programs under a corrected harness, without model calls. 56 of gpt-oss-20b's 65 wrong quick-translation passes came from the bug: its programs often define `constraints(answer)` returning the list of checks, and the harness treated the returned list as one check that is always true. No other model or arm changed. The three gpt-oss-20b quick-translation runs are rerunning under the fix.

**What remains, read in the programs:**
- Some quick translations hard-code their own guessed plan as the only candidate (Amonkar et al.'s "hard-coded" failure). A count of 1 over a single candidate checks the guess against the model's constraints, not uniqueness. Single-candidate passes: Qwen3-8B 15 (4 right), Qwen3-32B 6 (1 right), gpt-oss-20b 10 (5 right).
- Qwen3-32B's thinking translation also writes single-candidate programs, 17 of them, all right.
- Under the corrected harness, the quick translation's count-1 precision so far is 9 / 25 (Qwen3-8B) and 14 / 22 (Qwen3-32B). P1 (≥ 95% pooled with the thinking translation) is at risk for the deciding model.
- Unlike grids, the thinking translation's passes stay precise: 107 / 120, 164 / 172, 213 / 215, 159 / 161 across the four models.

## 2026-11-10 21:1x UTC — NaturalPlan trips (PREREG_NP) read: the ladder beats thinking on utility for 3 of 4 models, but the count gate fails its precision test (P1), so by the registered rule trips are a negative result for the gate

**Why this test.** Amonkar et al. (2505.13252) find formalizers lose to thinking most clearly on NaturalPlan's trips. If a cheap translation with a free solution count, escalating to thinking, wins there, the paper's claim reaches a second domain beyond logic grids. Full table and rule: `docs/prereg/PREREG_NP.md`, section "Result".

| Model | Ladder | Thinking | Ladder − thinking utility | Count-1 precision (P1 ≥ 95%) |
|---|---|---|---|---|
| Qwen3-32B (decides) | 68.3% at 18.9 ktok | 47.0% at 6.9 | **+15.4 [+8.7, +22.3]** | **90.7% — fails** |
| Qwen3-8B | 49.0% at 27.9 | 33.3% at 10.3 | +6.8 [+0.9, +12.8] | 79.7% |
| gpt-oss-20b | 79.0% at 31.5 | 71.3% at 14.0 | −1.1 [−6.8, +4.9] | 87.6% |
| gpt-oss-120b | 86.0% at 16.1 | 76.7% at 9.0 | +5.8 [+1.0, +10.9] | 95.3% |

- **Registered reading:** P2 (utility) and P3 (7–10 city trips, +32.7 points for Qwen3-32B) hold. P1 fails, so by the rule the gate is not a valid check on trips, and the domain is reported as negative for the gate. P4 fails in the direction opposite to Amonkar et al.: Qwen3-32B's thinking translation alone, with count feedback, beats its thinking by +13.7 [+6.3, +21.0] points.
- **Why P1 fails (programs read):** the wrong thinking-translation passes are not single-candidate programs. 7 of Qwen3-32B's 11 start each stay the day after the previous one ends, against the convention stated in the task. A misreading that shifts every stay by the same rule leaves exactly one plan, so a count cannot see it. **A count catches a misreading only when the misreading changes the number of answers; the gate's precision is the share of misreadings that do, which depends on the domain and on which misreadings the model makes.**
- **Reported baselines:** the ladder beats SC-3 (majority of 3 thinking answers) for 3 of 4 models (+10 to +13). It ties D&P-3 for the Qwen models and beats it for gpt-oss (+11 to +14), because D&P-3 pays three thinking translations per trip.

**Exploratory, after the registered reading (same stored runs, no new run; `gp_eval.py --np` prints these rows):**

| Model | `trct` first round alone − thinking, accuracy | Ladder − first-rounds-only ladder, utility | Ladder − ladder without the quick step, utility |
|---|---|---|---|
| Qwen3-32B | +4.0 [−4.0, +12.3] | −2.5 [−5.6, +0.8] | −3.4 [−5.4, −1.4] |
| Qwen3-8B | −9.3 [−17.0, −2.0] | −1.1 [−4.6, +2.5] | −2.5 [−4.3, −0.8] |
| gpt-oss-20b | −37.7 [−45.0, −30.7] | −0.7 [−5.1, +3.9] | −6.2 [−9.2, −3.4] |
| gpt-oss-120b | −16.3 [−23.0, −9.7] | +2.1 [−1.6, +6.0] | +1.0 [−1.8, +3.7] |

- **Amonkar et al.'s verdict holds for a single translation:** at its first round, the thinking translation ties thinking (Qwen3-32B) or loses to it (the other three). Repair rounds driven by the count (10–37 points) are what turn it into a win.
- **On utility, those repairs are not needed:** a ladder that escalates at the first count other than 1 ties the registered ladder for all four models. The count's value on trips is deciding when to escalate, not driving repairs.
- **The quick translation costs utility on trips:** dropping it helps three models by 2.5–6.2 points. For the three models where it hurts, its passes are rare (7–29% of runs) and imprecise, and a wrong pass stops the ladder where the thinking translation would often be right. For gpt-oss-120b, whose quick passes are 95% precise, dropping it ties.
- These are post-hoc and do not change the registered decision; any use of them needs a fresh registered test.

## 2026-11-10 22:1x UTC — PREREG_NPC: the grid clue check does not carry to trips; Qwen3-32B's checker flags 59% of right plans because it misapplies the day convention

**Why this test.** On trips, the solution count lets through wrong plans that keep exactly one solution: a misreading that shifts the whole schedule (FINDINGS 21:1x). On grids, the same model checking the solver's answer against the text fixed this (PREREG_GC), so I registered the same check for trips before any run.

- **Qwen3-32B (decides):**
  - Its checker flags every wrong plan (18/18), and also 115 of 196 right plans.
  - Precision of what it leaves is 98.7%, so the registered precision test passes. It passes only by flagging most plans, a flaw in the criterion I registered (precision without coverage).
  - Checked ladder − plain ladder: −14.7 [−20.7, −8.8] utility. Checked ladder − thinking: +0.7 [−2.8, +4.4], a tie. The check does not work on trips.
- **Other models:** Qwen3-8B, −0.2 against the plain ladder (22/123 right plans flagged); gpt-oss-120b, −0.6 (18/405); gpt-oss-20b, +1.3 [−0.4, +3.2], with 69 of 301 checks cut off at 8,000 tokens.
  - Even a perfect check could add at most +1.4 to +4.8 utility (computed before the run).
- **Cause, from the checker's texts:** it counts a stay of days 9–13 as 4 days, and adds the stays as the total ("22 instead of 21"). That is the day convention again, now misapplied to right plans. The translator and the checker share the one hard reading of the domain, so a same-model check cannot catch the translator's misreading of it.
- **Process fault:** I read the dev checks while they were still being written and recorded "two rows". The full dev files had 17 and 34 rows, and gpt-oss-20b's had 15% cut off, which would have allowed one format change. Corrected in PREREG_NPC.
- **Trips closed.** The plain ladder beats thinking on utility for 3 of 4 models (+15.4 for Qwen3-32B), but neither the count alone nor count plus check is a precise gate here. Grids remain the domain where the full method is valid.

## 2026-11-10 22:3x UTC — NPC-X: a checker from another family (gpt-oss-120b) makes the trip gate precise and pays; registered follow-up separates family from strength

- **Cross-family check:** gpt-oss-120b checks Qwen3-32B's 214 count-1 plans. It flags 17 of 18 wrong plans and 6 of 196 right ones; the same-model check flagged 115 right ones.
  - Unflagged precision: 98.9%, with coverage kept.
  - Checked − plain ladder: +2.5 [+0.1, +5.1] utility, 71% of the perfect-check ceiling.
  - Checked ladder against thinking: 72.0% vs 47.0%, **+17.9 [+11.9, +24.1] utility**.
- **What this shows:** the same-model check failed because translator and checker share the day-convention misreading, not because checking plans is hard.
- **Caveats:**
  - This is one model pair, registered after the same-model result on the same rows (PREREG_NPC, NPC-X).
  - The checker is also a stronger reader of the convention. NPC-X2 is now running, registered before its runs. It crosses family with strength: the 32B model checks gpt-oss-120b's plans, gpt-oss-120b checks Qwen3-8B's, and gpt-oss-20b checks the 32B model's.
- **Related work:**
  - VERGE (2601.20055): cross-family disagreement detects 94% of unfaithful formalizations at 29% precision, as an abstention signal.
  - Ours: XPEER, a peer model's quick answer as the check.
  - Here, a cross-family checker is the second part of a cost gate, and is judged on utility against thinking.

## 2026-11-10 22:4x UTC — NPC-X2: a free check needs a checker that reads the domain's trap right and does not share the translator's errors; another family alone is not enough

| Checker | Its own plans: wrong / right flagged | Another model's plans: wrong / right flagged |
|---|---|---|
| Qwen3-32B | 18/18, 115/196 | gpt-oss-120b's: 12/16, 239/405 |
| gpt-oss-120b | **9/16**, 18/405 | Qwen3-32B's: **17/18**, 6/196; Qwen3-8B's: **30/30**, 7/123 |

- **False flags follow the checker:** the 32B checker flags about 59% of right plans whoever wrote them. It misreads the day convention (registered X2-1 holds).
- **Catches follow independence:** gpt-oss-120b catches nearly all of other models' wrong plans but only 9 of its own 16. Its own remaining errors are ones it repeats when checking.
- **Registered X2-2 missed its bar narrowly:** 7/123 right plans flagged, 5.7% against 5%. So the registered combined claim is not made as written.
- **Utility:** the checked ladder beats thinking for Qwen3-8B with gpt-oss-120b as checker (+8.4 [+3.3, +13.6]) and for Qwen3-32B (+17.9, NPC-X). Against the plain ladder, the gain is +1.5 [−1.6, +4.7] and +2.5 [+0.1, +5.1], bounded by small ceilings (+3.6, +3.5).
- **For the paper:** this is the mechanism behind when a same-model check works (grids: the checker reads clues well) and when it fails (trips: a convention it misreads). The open method question is label-free: how to pick a checker that reads the domain right without labels. The checker's flag rate on count-1 answers is one label-free signal: the 32B checker flags 62% of its own and 60% of gpt-oss-120b's; gpt-oss-120b flags 6% of its own, 11% of Qwen3-32B's and 24% of Qwen3-8B's (whose count-1 plans are 20% wrong).

## 2026-11-10 23:5x UTC — Trips: the misses of a plan check sit on one kind of break, not on one author; NPC-T registered

**Question.** NPC-X2 (22:4x above) read gpt-oss-120b's low catch rate on its own trip plans (9 of 16, against 47 of 48 on the Qwen models') as "a checker shares its own model's errors". Is that what the misses are?

**Read (offline, every stored wrong count-1 plan classified by how it breaks the task, `poc/np_uniq.py error_types`).**
- 5 of gpt-oss-120b's 16 wrong plans, and 7 of gpt-oss-20b's 27, break the task in only one way: a dated event overlaps the stay without lying inside it. That is right under the "overlap" reading of "meet a friend between day 18 and day 20" and wrong under the task's "inside" reading.
- Checkers flag almost none of these: gpt-oss-120b 0 of 5 (its own), Qwen3-32B 1 of 5 (gpt-oss-120b's), gpt-oss-20b 1 of 7 (its own).
- On every other kind of break, gpt-oss-120b flags 9 of its own 11 and 47 of 48 of the Qwen models'. The Qwen models' wrong passes contain no overlap-only plan at all.
- So most of the "own errors missed" are a reading that no checker seen so far treats as a break. Translator identity may matter only through which kinds of break each model makes.
- How such plans reach a count of 1: under the overlap reading these trips have 2–25 valid plans, so a faithful program would count more than one. In trip 1392, gpt-oss-120b's program, after a count of 2, adds a requirement the text does not state ("in Split on some day 14–18"), which pins one plan.

**Registered.** Addendum NPC-T in `docs/prereg/PREREG_NPC.md`: six check runs on the stored plans (Qwen checkers on gpt-oss plans; gpt-oss-120b on gpt-oss-20b's; the two Qwen models on each other's) test "type" against "identity" before any of them is read.

**Exploratory, not registered (idea 39's paired test applied to trips).** Same-problem precision of passes reached after a repair minus first-attempt passes: Qwen3-32B −18 points [−32, −6] (25 trips), Qwen3-8B −15 [−33, +2], gpt-oss-20b +4 [−2, +10], gpt-oss-120b −3 [−11, +5]; pooled −4 [−9, +1] (175). Idea 39 was closed on SQL, programs and grids; on trips the drop appears for the Qwen models only. It does not reopen the idea.

## 2026-11-11 00:5x UTC — NPC-T: a checker's false-flag rate is its own (same within 4 points across four translators); the "own errors" reading of NPC-X2 is withdrawn

**Question (registered 2026-11-10 23:5x, PREREG_NPC addendum NPC-T).** On trips, does a plan check miss a wrong plan because of who wrote the plan, or because of the kind of break?

**Result** (six check runs on stored plans; full table in PREREG_NPC):
- **False flags belong to the checker.** Right plans flagged:

  | Checker | Range across four translators |
  |---|---|
  | Qwen3-8B | 18–22% |
  | Qwen3-32B | 58–60% |
  | gpt-oss-120b | 1.5–5.7% |

  Each checker stays within 4 points of its own rate. All six registered T3 cells hold.
- **The same family does not hide errors.** gpt-oss-120b flags 19 of gpt-oss-20b's 20 non-window wrong plans. T2 holds.
- **The event-window break is mostly unseen.**
  - Qwen3-8B flags 3 of 12 and gpt-oss-120b 2 of 7. Qwen3-32B flags 5 of 12, which breaks the registered bar of 3 (T1 fails for it).
  - Its 5 of 12 is the rate at which it flags right plans of the same translator (58%).
  - Read afterwards, so reported only: 2 of those 5 flags name the broken event.
  - No checker reaches the identity bar (6 of 12).
- **One checker is best for every translator.** gpt-oss-120b checking gives the largest checked-ladder gain over the plain ladder on each other translator: +2.5, +1.5 and +3.9 [+1.3, +6.7]. On its own plans it gives −0.6.

**What changes.**
- The NPC-X2 reading "catches follow independence from the translator" is withdrawn.
- The supported statement: a check's value on trips is set mostly by the checker's own false-flag rate, which is stable across translators. A break that every model reads the same way (here the event window) is mostly missed by every checker.
- The registered full claim (T1 and T2) is not made, because T1 fails for Qwen3-32B.

## 2026-11-11 00:5x UTC — NPC-L: the trip checker can be chosen without labels; the same fit audits the count gate's precision

**Question (registered 00:5x, PREREG_NPC addendum NPC-L).** NPC-T showed that each checker's false-flag rate is the same across translators. Several checkers on several translators then form the classic label-free design: Hui and Walter 1980, and Dawid and Skene with several populations. Do its estimates choose the right checker on trips?

**Result** (`poc/np_labelfree.py`): 1,089 count-1 plans, three checkers, four translators, fitted without labels.
- **False-flag rates** are estimated within 1.5 points: 0.183, 0.585 and 0.029, against true 0.198, 0.588 and 0.037.
- **The pick is right for every translator:** gpt-oss-120b, the checker with the best true utility gain on each.
- **Each translator's wrong share lies inside its true 95% interval.** For Qwen3-32B the estimate is 8.7% against a true 8.4%. So the gate's 91% precision, the P1 failure in PREREG_NP, is visible without any labels.
- **Catch rates are overestimated by 2–14 points.** These are the window plans every checker passes, as predicted.

**What it adds to the paper.** A practical recipe for the check step:
- Run a few candidate checkers on the unlabeled count-1 answers of a few models.
- Fit the latent model, and keep the checker with the best estimated net catches.
- Read off each model's gate precision.

The choice was easy here, because one checker dominates. The estimates' accuracy is the stronger evidence. Conditional independence is still unverifiable (Koreddi, NeurIPS 2026); on trips its violation, the shared window misreading, cost only the catch-rate estimates.

## 2026-11-11 02:0x UTC — NPC-L2: label-free checker choice also holds on grids, but there all checkers tie; the false-flag mechanism explains why

**Question (registered 01:0x, PREREG_NPC addendum NPC-L2).** Does the label-free fit (NPC-L) pick the right checker on grids, where the same model's check already works?

**Result** (seven cross-check runs; 3,729 count-1 grid programs; three checkers × three translators):
- **False-flag rates** are estimated within 0.2 points. The true rates are 1.4%, 0.6% and 0.6%.
- **The pick** (Qwen3-32B for every translator) ties the best checker: differences of −0.16, −0.12 and 0 utility, all intervals containing 0.
- **The wrong-share estimates** are within, or just below, the truth. They miss low only by the wrong programs that every checker passes.
- All three predictions hold.

**Limits of the result.**
- On grids every checker is about equally good: about 1% false flags, 59–69% catches, checked ladders within 0.5 utility.
- On trips one checker dominated.
- So the recipe has only been tested where choosing was easy. Its value would show where checkers have similar flag rates but differ in what they catch, and we have not found such a case yet.

**Mechanism, now across two domains.**
- A checker's false flags come from its own misreading of a domain convention: the trip day rule for Qwen3-32B, at 58–60% on every translator's plans.
- Grids have no such convention, so all checkers sit near 1%, and another model adds nothing over the same model checking itself.
- Catches are limited by readings the checkers share: 34 of 130 wrong grid programs, and the trip event window, pass every checker.

## 2026-11-11 03:1x UTC — PREREG_MOT registered: the count gate against an agreement cascade on grids; stored first rounds show the uniqueness test is what pays

**Why.** A reviewer's first question for "cheap answer + free check" is whether the check beats the usual training-free cascade, which escalates when cheap samples disagree (Mixture-of-Thought cascade, Yue et al., ICLR 2024). Trips have SC-3 and D&P-3 rows; grids had only thinking. Related work checked again before registering: JointThinking (2508.03363) uses thinking/no-thinking agreement but always thinks, so it is not a cost baseline. The exact-cover zebra paper (ICLR 2026 workshop) refines encodings by uniqueness but reports no tokens and no thinking-model comparison.

**Reported rows from stored first rounds (no model call; three seeds; ladder minus gate, utility):**
- **SatLM-style gate** (accept a first-round count of 1, else think) ties the ladder in 5 of 6 translator × set cells. The exception is Qwen3-32B on GridPuzzle, where the ladder leads by +2.9 [+0.7, +5.3]. So escalating on a count other than 1 is what carries the ladder; the repair rounds and middle step add little, as on trips.
- **Logic-LM-style gate** (accept any first-round solution, else think) loses to the ladder in 5 of 6 cells, by +4.2 to +10.9.
- So the uniqueness test, not running a solver, is the part that pays.

**Registered (PREREG_MOT).** Three translators (Qwen3-8B, Qwen3-32B-AWQ, gpt-oss-20b), GridPuzzle and Mitra-Baral test sets, three replicates.
- Each replicate has 3 no-thinking answers plus 3 one-round programs (new arm `direct`; rounds now keep their solver grid).
- The MoT cascade and a program-only vote are evaluated at every threshold, with the headline using the threshold that is best on test. That favours the baseline.
- Prediction M1: the ladder beats the MoT cascade on GridPuzzle for all three translators.
- Six lanes started on the paper-extension server. Evaluation: `python poc/gp_eval.py --mot <tag>`.

## 2026-11-11 03:3x UTC — Reading the 34 grid programs that every checker passes: a scorer bias against thinking, misspelled names, and "either A or B" read inclusively

**Why.** NPC-L2 left 34 wrong count-1 grid programs that all three checkers pass. Misses shared by every checker are the limit of the free check, so their cause decides what can fix them. Each program was re-run in the container and its grid read against the gold.

**What they are:**
- **5 are right answers that our scorer failed:** "earthquake" for "earthquakes", "D" for "Line D", 5.5 for "$5.50", 78000000 for "78 million".
- **12 misspell a name** ("Vuria Mari" for "Viria Mari"), so the answer names nothing the puzzle lists. Ten of these come from two puzzles. No model call is needed to catch them.
- **17 are real errors, all on puzzles with an "either A or B" clue.** Puzzle Baron means exactly one of the two, and A and B are different entities. Every model, translating or checking, reads it inclusively, so a grid that puts A and B in one row passes every checker. In 11 of the 17, the inclusive reading left several solutions, and the repair round added a constraint the text does not give ("Additional clue to ensure uniqueness: the wedding event has 125 attendees"), which picks one of them. That is the GP-LOC mechanism again: the repair satisfies the count, not the text.
- **Across all 3,729 count-1 programs,** those with more expressions than the puzzle has clues are right 72% of the time (81/113), against 97.3% for the rest (3,518/3,616). They are 3% of passes but a quarter of wrong passes.
- **As a gate this signal does not pay.** Sending such programs down the ladder changes utility by −1.7 to +0.2. Most of them are right, and splitting one clue into several expressions is legitimate.

**The scorer bias, checked on every grid set.** `gp_score` and `zl_score` compared names as strings. Thinking answers paraphrase names more than programs do, because programs copy the listed names. Scoring v2 (`poc/grid_score.py`) counts a cell right when it names the gold value and no other listed value. It applies to every arm, with no model call.
- **Thinking accuracy rises** 0.4–2.5 points on grids and 1–2 points on ZebraLogic. Programs barely change, and no re-run program changed its count.
- **Ladder − think, utility, registered → v2:**
  - Qwen3-8B, GridPuzzle (GP-P1): +4.6 [+0.4, +8.9] → **+3.5 [−0.7, +7.7]**.
  - Qwen3-8B, Mitra-Baral, checked ladder (GC-P4): +5.6 [+0.9, +10.9] → **+3.8 [−0.6, +8.8]**.
  - gpt-oss-20b, Mitra-Baral, plain ladder: +3.5 → **+1.8 [−0.5, +4.1]**.
  - Qwen3-32B-AWQ is unchanged within 0.4.
  - ZebraLogic: +15.1 → +14.0 (Qwen3-8B, 750 puzzles) and +28.2 → +26.2 (gpt-oss-20b, 750).
- So three registered grid wins become ties under v2: GP-P1 and GC-P4's utility half for Qwen3-8B, and gpt-oss-20b's plain ladder on Mitra-Baral. Every other grid claim, and every ZebraLogic claim, holds. The addenda (PREREG_GP, PREREG_GC, PREREG_ZL, PREREG_MOT) record both scorings, and v2 is used from here on.

**What it means for the paper.**
- A free check fails exactly where every reader shares a convention. On trips that convention is the event window; on grids it is the exclusive "either…or".
- Before any baseline comparison, a scorer that is strict about names biases results toward the arm that copies names. That is a reviewer's check we now pass. The same audit applies to any future grid-like domain.

**Relative to prior work.** Exclusive "either…or" is a known Puzzle Baron convention, stated nowhere in the puzzle text. Inclusive-versus-exclusive "or" is a known LLM reading gap, but not, as far as we found, as the cause of misses in solver-checked translation. The added-constraint repair matches test-feedback overfitting in self-repair (2608.09740) and GP-LOC.

## 2026-11-11 04:5x UTC — PREREG_MOT result: the count beats an agreement cascade (Mixture-of-Thought) on GridPuzzle and trips, and ties it on Mitra-Baral

**Why.** The usual training-free way to decide when to escalate is agreement between cheap samples (MoT cascade, Yue et al., ICLR 2024). If agreement worked as well as the count, the paper's free check would add nothing. Registered predictions M1–M3 (grids) and M-T1 (trips) were fixed before any sample ran.

**Result (scoring v2; three replicates; the cascade's τ picked on test, which favours it).** Ladder minus cascade, utility:
- **GridPuzzle:** +8.1 [+3.9, +12.4] (Qwen3-8B), +8.9 [+4.8, +13.0] (Qwen3-32B-AWQ), +3.6 [−0.5, +7.8] (gpt-oss-20b). M1 holds.
- **Program-only vote on GridPuzzle:** +5.5, +4.3, +0.8. M2 holds: the vote never beats the count.
- **Mitra-Baral:** ties for all three translators, both baselines (−1.8 to +2.0). M3 holds.
- **Trips (addendum MOT-T):** +9.9 [+3.9, +15.8] (Qwen3-8B), +16.5 [+10.0, +23.2] (Qwen3-32B-AWQ), +11.1 [+6.4, +16.2] (gpt-oss-120b). M-T1 holds. gpt-oss-20b ties (+1.3 [−4.4, +7.3]).
- Picking τ on the other grid set changes no verdict.

**Why the cascade loses.**
- **Agreement accepts correlated errors.** When the cascade accepts often, its precision on GridPuzzle is 35–72%. Most false accepts are wrong grids shared by two or more independent program samples (152 for Qwen3-8B at τ = 1/6). Programs from the same model misread the same clue the same way, so agreement is weak evidence. The count rejects any program whose clues allow several grids, however many samples share its first solution.
- **When it is strict, it is thinking plus overhead.** Without thinking, answers are rarely right (GridPuzzle 9–27%, trips 15–42%), so six cheap samples rarely agree on a right answer. For Qwen3-8B on GridPuzzle and on every trip translator, the best τ is strict and the cascade accepts 1–19% of problems: it pays for six samples and still thinks. For Qwen3-32B-AWQ and gpt-oss-20b on GridPuzzle, the best τ is loose (2/6), with 74–77% coverage at 77–82% precision, against about 98% for the ladder's count-1 programs (21 and 20 wrong of about 865): it saves thinking but accepts the correlated wrong grids above.
- **Where cheap answers are often right, the two tie.** On Mitra-Baral's small grids, direct accuracy is 25–61%, agreement becomes informative, and the cascade ties the ladder.

**What it means for the paper.** The count is a different signal from agreement, not a cheaper version of it. Agreement measures whether samples coincide; the count measures whether the translated constraints pin down one answer. The second is checkable by a solver at no model cost and is blind to correlated misreadings only when they also yield a unique solution (the "either…or" misses, FINDINGS 03:3x). The comparison now covers SatLM- and Logic-LM-style gates (stored rounds), SC-3 and D&P-3 (trips), and the MoT cascade (grids and trips).

**Relative to prior work.** Yue et al. report the cascade against a stronger model, with no solver check, and choose τ on validation. ABC (2407.02348) and semantic-agreement cascades (2509.21837) use the same signal. None compares agreement with solution uniqueness at equal tokens.

## 2026-11-11 04:5x UTC — GC-OSS complete: the grid result holds for a second model family; the thinking check pays only where translations are imprecise

**Why.** Every grid claim was Qwen3 until gpt-oss-20b (PREREG_GC addendum GC-OSS, registered before any of its grid output). The last check run (Mitra-Baral) finished, so all four predictions can be read.

**Result (3 seeds; scoring v2, registered scoring in PREREG_GC).**
- Checked ladder − think, utility: GridPuzzle +3.8 [+0.5, +7.3], Mitra-Baral +2.1 [+0.4, +4.1]. Accuracy +7.0 and +2.5 points, both intervals above 0.
- Unflagged count-1 precision 98.8% and 100%.
- On the largest grids (4×5, 4×6) the accuracy gain is +14.6 [+9.6, +20.1], against +20.5 and +25.1 for the two Qwen3 sizes.
- P1–P4 hold, so the claim is stated for two families.

**The check is not the reason for it.** For gpt-oss-20b, the checked ladder ties the plain ladder on both sets (−0.1 and +0.4). Its count-1 translations are already 97–99% right, so the check has little to catch. The check paid for Qwen3-8B (Mitra-Baral +3.4 [+0.4, +7.0]), whose count-1 programs were 90–96% right (61 of 632 and 16 of 376 wrong). So the free solver count carries across families, and the thinking check is an add-on that pays only when the translator's count-1 precision is low.

## 2026-11-11 07:5x UTC — Token price: the ladder is cheaper than thinking only on ZebraLogic; on grids and trips it buys accuracy with tokens, and the verdict depends on the price

**Why.** Every verdict so far uses one price, 0.5 utility points per thousand output tokens. A reviewer will ask whether the claim survives other prices. This is a sweep over the stored runs, with no model call, three seeds, puzzle bootstrap, scoring v2.

**Ladder minus thinking: accuracy (points) and extra thousand tokens; utility at prices 0 / 0.25 / 0.5 / 1 / 2 (* = interval above 0, − = below 0); price where the difference is zero:**

| Cell | Δ accuracy | Δ ktok | 0 | 0.25 | 0.5 | 1 | 2 | Break-even |
|---|---|---|---|---|---|---|---|---|
| ZebraLogic, Qwen3-8B (750) | +11.9* | −4.3 | +11.9* | +12.9* | +14.0* | +16.1* | +20.4* | none: wins at every price |
| ZebraLogic, Qwen3-4B (250) | +12.1* | −3.4 | +12.1* | +13.0* | +13.8* | +15.5* | +18.8* | none |
| ZebraLogic, gpt-oss-20b (750) | +22.6* | −7.2 | +22.6* | +24.4* | +26.2* | +29.8* | +37.0* | none |
| GridPuzzle, Qwen3-32B-AWQ | +11.3* | +0.7 | +11.3* | +11.1* | +11.0* | +10.6* | +9.9* | 15.7 |
| GridPuzzle, Qwen3-8B | +7.0* | +7.0 | +7.0* | +5.2* | +3.5 | 0.0 | −7.0− | 1.0 |
| GridPuzzle, gpt-oss-20b | +6.0* | +4.2 | +6.0* | +5.0* | +3.9* | +1.8 | −2.4 | 1.4 |
| Mitra-Baral, all three | +0.4 to +2.1 | −0.9 to +3.5 | ties at every price | | | | | |
| Trips, Qwen3-8B | +15.7* | +17.7 | +15.7* | +11.3* | +6.8* | −2.0 | −19.6− | 0.9 |
| Trips, Qwen3-32B-AWQ | +21.3* | +11.9 | +21.3* | +18.3* | +15.4* | +9.4* | −2.6 | 1.8 |
| Trips, gpt-oss-20b | +7.7* | +17.5 | +7.7* | +3.3 | −1.1 | −9.8− | −27.3− | 0.4 |
| Trips, gpt-oss-120b | +9.3* | +7.1 | +9.3* | +7.5* | +5.8* | +2.2 | −5.0 | 1.3 |

**Reading.**
- **Only on ZebraLogic is the ladder both more accurate and cheaper,** so it wins at every price. There the quick translation stops most puzzles at a few hundred tokens.
- **On GridPuzzle and on trips the ladder is more accurate at every price, but it spends more tokens than thinking.** On trips that is 7–18 thousand more, because the middle step is a thinking translation and the repair rounds add up. Its utility lead therefore holds only below a break-even price of 0.4–1.8 points per thousand tokens. Qwen3-32B-AWQ on GridPuzzle is the exception (break-even 15.7).
- **So the honest statement of the claim is two claims.** On ZebraLogic: same model, higher accuracy at lower cost. On grids and trips: higher accuracy, the gain is worth its tokens at prices up to about 1 point per thousand tokens, and at higher prices thinking wins. The paper should report accuracy and tokens separately, with the break-even price, not one utility number.
- **What it changes for the method.** The trip ladder's cost comes from its middle step. A cheaper middle step is the lever on trips, not a better check. That is the open method gap on trips, beside the free text checks (PREREG_FREE) on grids.

**Also recorded:** gpt-oss-20b on Amonkar et al.'s 100 ZebraLogic puzzles (ZL-AM, reported row, registered scoring): ladder 99.0% against thinking 82.0%; utility +20.9 [+14.3, +27.9]. On large and x-large puzzles, 97.7% against 61.2%. The ZL-AM resubmission had failed at first on a quoting error in my submit command (every command was "$P: command not found"); the rerun completed for gpt-oss-20b, and Qwen3-8B and Qwen3-32B are still running or queued.

## 2026-11-11 10:1x UTC — ZL-AM Qwen3-8B; free checks on ZebraLogic: the dominant error is one template phrase read off by one

**ZL-AM, Qwen3-8B (Amonkar et al.'s 100 puzzles, reported row, registered scoring).** Ladder 92.0% against thinking 86.3%: accuracy +5.7 [−1.0, +12.3], utility +7.4 [+0.6, +14.4]. On large and x-large puzzles +18.6 points; on medium ones the ladder trails by 8.3 [−19.4, 0.0]. The quick translation's count-1 precision is only 176 of 197 (89%) here, against 96–99% elsewhere. These runs use no template fact, as Amonkar et al.'s setting requires.

**Why the quick translation is wrong (PREREG_FREE addendum FREE-ZL).** 20 of Qwen3-8B's 25 wrong count-1 programs read "there is one house between A and B" as adjacent houses, or "two houses between" as a distance of 2. The phrase means a distance of 2 (or 3), and ZebraLogic's own template fact, which the main ZL runs gave the model, says so. With that fact the main runs' count-1 precision was 96–99%. The free text checks catch 3 of the other 5 (conclusions written in place of a clue) and none of the 20. FREE-ZL-P1 fails, P2 holds (2.2% false flags).

**What it says across domains.** Each domain's dominant residual error is one systematic reading of a template phrase that still leaves a unique solution: "either A or B" on grids (inclusive instead of exclusive), "N houses between" on ZebraLogic (off by one), and the event window on trips. The count cannot see these, nor can text checks or a thinking check from the same model family. Stating the convention once in the prompt removes most of them (the ZebraLogic template fact). A free check would have to test the answer under each reading the phrase allows; that needs the list of ambiguous phrases, which is domain knowledge. This is the open method gap shared by all three domains.

## 2026-11-11 11:3x UTC — PREREG_CONV registered: the hand-written ZebraLogic fact may be learnable from the ladder's own escalations

**Why.** The headline ZebraLogic ladder gives the quick translator a fact we wrote after reading dev errors ("one house between" means a distance of 2). Without it, that phrase is the quick translator's main error (previous entry). If the ladder can learn the convention itself, with no labels, the claim no longer rests on domain knowledge we supplied.

**What the stored runs show (Qwen3-8B, ZL-AM, 3 seeds; gold used only to score clues).**
- **The model knows the convention only when it thinks.** The quick translation misreads "N houses between" in 81 of 85 clues. The thinking translation misreads 8 of 150.
- **The ladder already pays for the right reading.** When the quick translation fails the count, the ladder runs the thinking translation. Where that reaches a count of 1, comparing the two programs clue by clue gives 115 pairs whose readings differ, and the thinking reading agrees with the gold solution in all 115.
- **The first such pair comes early.** It is a "between" clue, at the first escalated puzzle in every seed. 15 of the 21 wrong count-1 quick programs come after the memory already holds a right reading of each clue form they misread.
- **Grids differ.** The pairs are just as right (312 of 318), but human-written clues rarely repeat a form, so no grid run is registered.

**The test (`docs/prereg/PREREG_CONV.md`, arm `trm`).**
- Puzzles go in order. Every quick translation sees the pairs collected so far. Nothing is tuned.
- **Decides (P3):** ladder with memory − ladder without, on the 250 unseen main puzzles × 3 seeds.
- **P4:** the memory ladder is no worse than the hand-fact ladder by more than 2 utility points.
- **Mechanism (P1, P2):** reported on Amonkar et al.'s 100 puzzles, with `gp_eval.py --conv` as committed.

**Limit stated in advance.** This cannot fix a convention the thinking translation also misreads: "either A or B" on grids, where it is read inclusively in 116 of 117 clues, and the day window on trips.

Job 1382299 (one GPU, queued).

## 2026-11-11 14:5x UTC — budget-forced thinking never beats full thinking on grids (BUD holds); with gpt-oss-120b the grid ladder ties thinking, because escalation costs as much as early stops save

**Why these runs.** A reviewer's two obvious replies to the paper are "think less" (budget forcing) and "use a stronger thinker". Both runs had stopped when the second server was paused at 07 UTC. They were resumed from the rows already written and finished at 14:5x UTC.

**Budget forcing (PREREG_BUD, all predictions hold).**
- On GridPuzzle and Mitra-Baral, no budget of 1k, 2k, 4k or 8k beats full thinking for any translator. The best baseline is full thinking in all six cells.
- Ladder − best baseline, GridPuzzle: Qwen3-8B +3.5 [−0.7, +7.7], Qwen3-32B-AWQ +11.0 [+7.1, +14.9], gpt-oss-20b +3.9 [+0.5, +7.5].
- Mitra-Baral: +0.4, +0.8, +1.8, all intervals spanning 0.
- On trips (06 UTC), the best baseline was also full thinking, except Qwen3-32B-AWQ, where the 8k cut was best.
- So the ladder's gain is not a token saving that a budget gives for free.

**Stronger thinker (PREREG_GP addendum GP-120).**
- gpt-oss-120b thinks at 92.4% on GridPuzzle. The ladder ties it: −0.0 [−1.8, +1.7]. GP-120-P2 fails.
- Mitra-Baral: +1.2 [+0.1, +2.5]. Count-1 precision is 98–100% for both translation steps.

**Where the ladder's lead comes from (GridPuzzle, per puzzle-seed, split by the step at which the ladder stops; gpt-oss-120b, plus the stored runs of the others).**

| Model | Thinking | Quick step stops | Lead from quick stops | Lead from middle-step stops | Lead on puzzles sent to thinking | Ladder − think | Quick step, then thinking |
|---|---|---|---|---|---|---|---|
| Qwen3-8B | 65% at 11.4k | 38% | +2.2 | +6.0 | −4.7 | +3.5 | +1.8 |
| Qwen3-32B-AWQ | 70.5% at 8.9k | 63% | +11.6 | +1.9 | −2.5 | +11.0 | +11.1 |
| gpt-oss-20b | 79% at 14.5k | 64% | +8.0 | +1.2 | −5.2 | +3.9 | +7.4 |
| gpt-oss-120b | 92% at 9.1k | 76% | +2.3 | +0.0 | −2.4 | −0.0 | +1.9 |

(The last column is a ladder chosen after seeing test, shown only as a direction.)

**Reading.**
- The quick step's lead falls as thinking gets stronger: little accuracy is left to gain on the puzzles it stops.
- The escalation cost does not fall: every puzzle sent on pays both translations before thinking.
- gpt-oss-120b's thinking translation costs 10.2 ktok, more than its thinking (9.1 ktok). There it adds nothing.
- Only for Qwen3-8B, the weakest thinker, does the middle step carry the ladder (+6.0).
- This is the same gap as on trips (FINDINGS 2026-11-10: the trip ladder's cost is its middle step), now on grids for three of four models.
- **The method gap is when to escalate, and to what.** Which step to run after a failed count should depend on how likely that step is to stop the puzzle, at its price, against thinking's price. It should not be fixed per ladder.

**Next.** I will derive the escalation choice from quantities measurable without labels on dev: each step's stop rate given the failed count's outcome (no solution or several), its tokens, and thinking's tokens. I will check related work on cost-aware cascades first (FrugalGPT 2305.05176 and cascade-routing work), and register the test before any run.

## 2026-11-11 15:0x UTC — PREREG_ESC: choosing the escalation step from the failed count helps the gpt-oss models on grids but overfits elsewhere; the fixed ladder stays

**Question.** The middle step (thinking translation) loses for strong thinkers. Can the ladder decide, per failed-count outcome (no solution / several / no count), whether to run it, using the value measured on other puzzles? This needs no model call (2-fold cross-fitting, 20 splits, 12 cells).

**Result.**
- **ESC-P1 fails.** GridPuzzle Qwen3-8B −1.2 [−2.4, −0.2] and trips gpt-oss-20b −1.0 [−1.8, −0.3].
- **The gain is real where the middle step is clearly bad.** GridPuzzle gpt-oss-20b +3.4 [+1.8, +4.9] and gpt-oss-120b +1.9 [+1.0, +2.7]. The latter turns the GP-120 tie into ESC − think +1.8 [+0.5, +3.3] (ESC-P2 holds).
- **Trips: no gain** (ESC-P3 fails).

**Why.** The middle step's value per puzzle jumps by 100 with each rightness flip, so per-outcome half-sample means are noisy.
- Near-zero or modest values flip sign between folds, and every wrong skip costs.
- Only large negative values (the gpt-oss models on grids) are stable enough to act on.

**Consequence for the paper.**
- The fixed ladder stays.
- The signal story is reported: how the count fails predicts whether a re-translation can fix it. Several solutions means a missing constraint; gpt-oss-20b's middle step stops only 18% of those.
- The stronger-thinker result stays a tie for the fixed ladder.

**Next.** An uncertainty-aware version (skip only when the held-out value is confidently below 0) is suggested by this result. It needs puzzles or seeds this result has not seen before it can be registered.

## 2026-11-11 16:0x UTC — PREREG_CONV: examples of the right reading do not move the quick translator; a stated rule does. trm killed.

**Result.** With the memory of (clue, thinking expression) pairs from the ladder's own escalations, the quick translation still misreads "N houses between":
- 61% in cell A and 85% in cell B, against 94–95% without memory and 18% with the one-sentence hand fact.
- Ladder utility with memory − without: −0.4 [−1.8, +1.1] on the 250 unseen puzzles.
- Against the hand fact: −4.0 [−6.9, −1.2].
- All four predictions fail, and trm is killed as registered.

**Root cause, read from the programs.** The memory is right and is shown: 30 "between" pairs by the end of seed 1, all written as a distance of 2. The quick model still writes the phrase as adjacency (`== 1`) right under 21–27 memory lines. In-context worked examples of the very same phrase do not override the model's prior reading. An explicit rule sentence does.

**Related work this points to.** Hypotheses-to-Theories (Zhu et al., 2310.07064) induces a library of rules from examples whose answers are verified, then gives the rules (not the examples) at deduction time.
- The analogue here would be the thinking step stating the convention as a rule, admitted by the count.
- That is a new method. It would need its own registration, and our count signal is the novelty against HtT's label-checked rules.
- Not started. The hand fact stays disclosed as dev-mined.

## 2026-11-11 16:0x UTC — ZL-AM with Qwen3-32B: on Amonkar et al.'s own sample and model, the gated ladder beats thinking (all predictions hold)
- On Amonkar et al.'s 100 ZebraLogic puzzles, with their model family (Qwen3-32B, here AWQ), the ladder reaches 96.7% against thinking's 90.0%. Utility +9.1 [+3.3, +15.2].
- The gain sits on the large puzzles: on x-large, thinking falls to 63% and the ladder keeps 96%.
- The translations are right when the count is 1: 96.5% for the quick translation and 100% for the thinking one.
- They found formalization below direct solving on ZebraLogic for every reasoning model (Qwen3-32B: 87 against 92), with no solution count and no fallback. The count gate and escalation reverse that verdict on their data.
- With Qwen3-8B (+7.4 [+0.6, +14.4]) and gpt-oss-20b (+20.9 [+14.3, +27.9]), this makes three of three models.

## 2026-11-11 17:0x UTC — PREREG_ESC2 interim: on fresh seeds, skipping the middle step when it is confidently a loss gains what the derivation said
- The rule was learned on seeds 1–3 and tested on new seeds 4–6. It skips the thinking translation only for failed-count outcomes whose value on seeds 1–3 was below 0 with 95% confidence.
- Gains: GridPuzzle gpt-oss-20b +2.7 [+1.6, +3.9] (derived +2.7) and gpt-oss-120b +2.1 [+1.3, +3.0] (derived +1.8).
- With it, the gpt-oss-120b ladder beats its thinking, +2.6 [+0.7, +4.6], where the fixed ladder tied (+0.5 [−1.7, +2.7] on these seeds).
- Mitra-Baral moves by +0.0 and +0.2.
- The Qwen3 lanes are still running. Their GridPuzzle cells are 0 by construction (nothing is skipped), and the Mitra-Baral cells decide P1's no-harm side.
- **The task 1 proof kit is checked:** the default solver through the kit reproduces the stored 13 whole problems per arm, with the same lost problems (side/README.md).

## 2026-11-11 18:1x UTC — PREREG_ESC2 final: the confident skip fails its no-harm condition on one cell; the fixed ladder stays. FREE-MIN: the clue-necessity check is clean but catches few misreadings.
**ESC2.**
- The gains held on fresh seeds: GridPuzzle gpt-oss-20b +2.7 [+1.6, +3.9] and gpt-oss-120b +2.1 [+1.3, +3.0].
- With the skip, gpt-oss-120b's ladder beats its thinking, +2.6 [+0.7, +4.6].
- But Mitra-Baral with Qwen3-32B-AWQ lost −0.9 [−2.3, +0.1], below the registered −0.5 floor. So P1 fails, and the fixed ladder stays as the method.
- **Why it failed.** The middle step's value is rare 100-point rescues plus a token cost. The losing skip was learned from 21 puzzle-seeds with 0 rescues. The bootstrap cannot draw an unseen event, so its interval covered only the token cost. On fresh seeds the same outcome had 3 rescues in 23 puzzle-seeds.
- **Post-hoc, not registered.** An exact bound on the rescue rate, counted by puzzle, keeps one skip from seeds 1–3, and that skip still gains on seeds 4–6. From seeds 1–6 it keeps none. With about 200 puzzles per set, a skip that is safe against rare rescues cannot be certified. The escalation choice is limited by the number of puzzles, not by the rule.

**FREE-MIN.**
- The check drops each clue in turn and flags the program if the solution stays unique without that clue.
- It flags at most 1.0% of right count-1 programs per tag, so P1 holds.
- It flags only 6 of Qwen3-8B's 26 wrong ZL-AM programs, so P2 fails. On the unseen main puzzles it flags 31 of 60 (descriptive).
- A misread clue usually remains needed, so the reading gap stays open.

## 2026-11-11 19:2x UTC — PREREG_RULE: the model's own stated rule fixes its quick reading; the ladder gains +3.5 without the hand fact, but misses non-inferiority to the fact by 0.2
- **Mechanism.** Each count-admitted escalation that reads a clue differently from the quick translation is turned into a one-sentence rule by the quick model. Later quick translations get the rules.
- **Effect on the reading.** "N houses between" is misread 11–15% of the time, against 61–85% with the same readings shown as examples (CONV) and 18% with our hand-written sentence.
- **Ladder without any hand fact,** 250 unseen puzzles: +3.5 [+1.3, +5.9] over the plain quick step. On Amonkar et al.'s 100: +3.7 [−0.3, +7.9].
- **Against the hand fact:** −0.2 [−2.2, +2.0]. The registered margin was a lower bound above −2.0, so P4 fails and the headline keeps the fact.
- **Why it falls short.** The deficit sits where the stream is still cold: −4.0 and −2.9 per puzzle at positions 50–149 in two seeds, before the rule is stated at positions 86–96. After the rules are in place it is +1.7 to +2.0 in every seed.
- **Next, registered before running (PREREG_RULE2):** start from the rules stated on the 250 dev puzzles (label-free) and test on fresh seeds.
- **Related work.** HtT, TRAN and LEAP induce rules from mistakes found with labels. Here the solver's count admits the reading, and no label is used.

## 2026-11-11 20:3x UTC — RULE2's first run started with no rules (wrong dev file); rerunning. The cold start replicates on fresh seeds. FREE holds its no-cost and precision checks for the precise translators.
**RULE2.**
- The dev pass read thinking rows of other puzzles, so it stated no rule and the "warm" runs started empty. The method itself was not tested. The dev pass now reads the right file (tag `q8b`), and the run stops if the file does not cover its puzzles. The rerun is going, with predictions unchanged.
- The empty-start runs are a cold-start replication of PREREG_RULE on fresh seeds 4–6: +2.2 [+0.2, +4.4] over the plain quick step, and −0.3 [−2.2, +1.5] against the hand fact. On seeds 1–3 these were +3.5 and −0.2.
- So the cold start reproduces: about level with the fact, with a lower bound near −2.2.

**FREE (fresh seeds 4–6).**
- For Qwen3-32B-AWQ and gpt-oss-20b on both sets, the text checks cost nothing: v-ladder − plain ladder ranges from +0.3 to +1.5, with no lower bound below −0.3.
- Accepted count-1 precision is 98.1–99.6%. So FREE-P3 and FREE-P4 hold for these two translators.
- The Qwen3-8B runs decide P1 and P2. They had finished about 15% of puzzles after 7 hours on a 24 GB card, so I restarted them on 96 GB GPUs, with settings unchanged.

## 2026-11-11 21:4x UTC — PREREG_RULE2 fails: rules carried from earlier puzzles made the quick reading worse, because one of them is inverted. The hand fact stays. PREREG_RULE3 registered.
- **Result, fresh seeds 4–6.** Ladder with the carried rules − ladder with the hand fact: −0.4 [−2.4, +1.8]. P1 needed a lower bound above −2.0 and a point at or above 0, so it fails. Against no fact: +2.0 [+0.4, +3.7] (P2 holds).
- **"Between" misread:** 56% with carried rules, 27% with rules learned from scratch, 19% with the fact.
- **Root cause.** On the dev puzzles the rule writer restated a right pair (the quick translation wrote 1, the thinking translation 2, and the count admitted 2) as "a difference of 1 indicates one house between". Right rules came later, so the carried list contradicts itself.
- **Checked by re-translating the same puzzles with edited lists.** First-round misreads: 70% with the list as shown, 43% without the inverted rule, 67% with repeats removed. The inverted rule is the cause; the list's length is not.
- **Next (PREREG_RULE3, fresh seeds 7–9).** A stated rule is kept only if the quick translation, given that rule, reads the clue as the count admitted. The check uses no label. Prior work keeps rules by labelled accuracy (HtT) or by environment reward (AutoManual, RIMRULE).
- **Expected:** a close call against the fact. Without the inverted rule, misreading still rises on the late, larger puzzles (to about half at positions 200–249).

## 2026-11-11 23:1x UTC — PREREG_RULE3 holds: with self-stated rules kept by a label-free check, the ZebraLogic ladder matches the hand fact, which is now an ablation. FREE fails its precision condition for Qwen3-8B.
**RULE3 (fresh seeds 7–9, 250 unseen puzzles).**
- The quick model states a rule from each count-admitted pair of readings. The rule is kept only if a quick translation given it writes that clue as the thinking translation did.
- Ladder with checked rules from the checked dev library − ladder with the hand fact: +0.9 [−0.9, +3.0]. P1 (lower bound above −2.0, point at or above 0) holds. Against no fact: +3.9 [+1.4, +6.5]. "Between" misread: 8% (fact 17%, no fact 95%).
- From an empty start, the checked rules are similar: +1.2 [−1.0, +3.4] against the fact.
- **Decision as registered:** the ZebraLogic headline no longer uses a hand-written sentence. The fact is an ablation.
- **Caveat.** No inverted rule was stated in any RULE3 run, so the check never had to catch one. On the dev pass it removed 30 of 35 rules, mostly a generic "between" rule attached to clues without "between". An ablation without the check on the same seeds (registered in the PREREG_RULE3 addendum) is running.

**FREE, Qwen3-8B (fresh seeds 4–6).**
- With the text checks, the GridPuzzle ladder gains +2.6 [+0.6, +4.9] over the plain ladder (P1 holds). Against thinking: +3.6 [−0.6, +7.9] (P2 fails).
- Accepted count-1 precision is 91.9% (GridPuzzle) and 93.3% (Mitra-Baral), under the registered 98% (P4 fails). So the checks are not stated as part of the method. They cost nothing for precise translators and help the imprecise one, but do not make it precise.

## 2026-11-11 23:5x UTC — RULE3 ablation: the check is what makes a carried rule library safe; from an empty start it adds nothing
- Same seeds 7–9. The unchecked dev library (the one with the inverted rule) again makes the quick translation misread "between" in 50% of clues. The checked library: 8%.
- Utility: checked minus unchecked carried library +1.4 [−0.9, +3.7] (A1 holds, as registered: point above 0, with the 50% misread reproduced).
- From an empty start, checked minus unchecked: −0.2 [−1.6, +1.1] (A2 fails). Cold unchecked rules sit at +1.4 against the fact on these seeds, and at −0.2 and −0.3 on seeds 1–3 and 4–6.
- **So the method is:** rules stated from count-admitted readings; the check is needed when rules are carried from earlier puzzles, and costs about 0.1 ktok per puzzle otherwise.
- PREREG_RULE3G (the same method on GridPuzzle and Mitra-Baral) is running; Mitra-Baral has finished.

## 2026-11-12 00:2x UTC — PREREG_RULE3G: the checked rules help on GridPuzzle (+1.9 [−0.7, +4.6], 41 more quick count-1 programs, precision +4 points) but fail the no-harm bound on Mitra-Baral (−0.9 [−4.4, +2.8]); the method stays stated for ZebraLogic only
- This tests whether the rule method carries to puzzles written by people. It is the method that matched the hand fact on ZebraLogic.
- GridPuzzle: more puzzles finish at the quick step, and they are more often right. The ladder saves 1.1 ktok per puzzle and gains 1.4 accuracy points.
- Mitra-Baral (94 puzzles): the lower bound is −4.4, below the registered −2.0, so P1 fails and the claim stays on ZebraLogic. Its kept rules are mostly generic ("equate the two values"), repeated for each pair of categories, and name no misread phrase. The interval is also wide: half-width 3.6 on 94 puzzles.
- Open problem: the check accepts a rule that is true but empty. It tests whether the rule reproduces one reading, not whether the rule changed anything. One way to close this: keep a rule only if the quick translation without it misreads the clue and with it does not, both read on the same puzzle. That costs one more quick translation per rule. Not run; it would need its own registration.

## 2026-11-12 02:0x UTC — PREREG_RULE4: the counterfactual check removes rules as predicted, but Mitra-Baral still fails the no-harm bound (−0.3 [−2.8, +2.2]); the rule method stays on ZebraLogic, and the rule line closes for human-written puzzles
- **What ran.** The stricter check keeps a model-stated rule only if the quick translation misreads the clue without it and reads it right with it, both at the same seed. Qwen3-8B, Mitra-Baral and GridPuzzle seeds 4–9, ZebraLogic seeds 7–9.
- **Mechanism holds (P0).** Mitra-Baral keeps 35 rules against 51 over seeds 4–9. GridPuzzle seeds 4–6 keep 25 against 51.
- **Outcome on Mitra-Baral (P1, decides):** ladder minus plain ladder −0.3 [−2.8, +2.2], so the result fails, as RULE3G did (−0.9 [−4.4, +2.8]). The quick translation there is 92% precise, and the stated rules fix nothing that repeats.
- **ZebraLogic (P4) holds:** +0.3 [−1.8, +2.5] against the hand fact. But the result sits below the plain checked rules (−0.9 [−2.2, +0.4]), so it does not replace them.
- **GridPuzzle seeds 4–6:** +1.3 [−1.3, +3.9], quick precision 85.9% against 80.5%. Seeds 7–9 are still running, for the record only.
- **Consequence.** Prompting has run out on human-written grids: two registered rule methods leave Mitra-Baral flat. The open question is §1's "what should be trained when prompting runs out". The next entry registers plain RL on the quick translation, the recipe that worked on SQL and tool calls.

## 2026-11-12 03:1x UTC — PREREG_GRL holds: plain RL on the quick grid translation lifts the ladder by +7.0 on GridPuzzle and +3.8 on Mitra-Baral, held out by cross-fitting
- **What ran.** GRPO with LoRA on Qwen3-8B's quick (no thinking) grid translation. Reward: the program has one solution and it is the gold grid. Two folds: each test puzzle is translated by a model that never trained on it or on a copy of it. Seeds 4–9, both sets.
- **Quick step (P1 holds).** Right with one solution: GridPuzzle 31.9% → 55.2%, Mitra-Baral 49.6% → 69.5%. Count-1 precision rises: 82.4% → 91.8% and 92.1% → 94.9%. The quick step's cost barely moves (1.01 → 1.12 ktok on GridPuzzle).
- **Ladder (P2, P3 hold).** Trained ladder minus base ladder:
  - GridPuzzle **+7.0 [+4.0, +10.2]**: 69.6% at 18.3 ktok → 74.7% at 14.4 ktok.
  - Mitra-Baral **+3.8 [+0.3, +7.4]**: 88.5% at 9.7 ktok → 90.8% at 6.7 ktok.
- **Against thinking (P4).** GridPuzzle +9.8 [+5.7, +14.1] (+11.2 points at +2.85 ktok, break-even 3.95 per ktok, up from 0.91). Mitra-Baral +3.5 [−0.4, +7.8].
- **Checks** (details in PREREG_GRL's result):
  - the gain holds in both folds;
  - it holds on puzzles with no same-story sibling in training;
  - trained programs still translate every clue and pin fewer cells than the base;
  - at matched k = 6 the trained model covers 69.3% of GridPuzzle against 46.0%.
- **Prior work.** Schrader et al. 2512.17093 use SFT on solver-checked encodings, with no RL, gate or token accounting. Our run of their search with Qwen3-8B: 50.4% at 4.3 ktok on GridPuzzle. The trained quick step alone: 55.2% at 1.12 ktok.
- **Decision (registered).** The trained translator becomes the quick step of the grid ladder for human-written puzzles.
- **Why RL works here when prompting did not.** RULE3G and RULE4 tried to fix readings with stated rules. RL instead moves the whole distribution of readings toward the ones the solver confirms. WP-RL on word problems gained only +4.7 points of quick right; there, the base was already near its coverage.
- **Next, registered: PREREG_GRLK.** pass@k up to 128, base against trained, first round. The question is whether RL here only sharpens what the base can write (Yue et al. 2504.13837: the base wins at large k) or reaches new puzzles. Four lanes are running on the paper-extension server.

## 2026-11-12 04:2x UTC — PREREG_GRLK holds: the RL-trained grid translator is ahead of the base at every k up to 128 (GridPuzzle +17.7 [+12.6, +23.3] at k = 128), so RL here reaches new puzzles, not only sharpens; GRLLF registered (check-only reward, no labels)
- **What ran.** 128 first-round quick translations per puzzle from base Qwen3-8B and from the held-out GRL adapters.
- **pass@k** (k = 1 / 128):
  - GridPuzzle: base 25.0% / 45.1%, trained 49.4% / 62.8%.
  - Mitra-Baral: base 43.1% / 62.8%, trained 64.8% / 78.7%.
- **No crossing.** Yue et al. (2504.13837) find that the base wins at large k on math and code; here it does not. The trained model gets 41 of the 118 GridPuzzle puzzles that the base never gets in 128 samples.
- **Reading.** The reward fixes misreadings that are shared across the base's samples, which no amount of sampling escapes. So sampling many base programs and gating them by the count is not a rival at equal coverage.
- **RULE4 addendum.** GridPuzzle seeds 7–9 complete: `gtrrc` +1.6 [−0.4, +3.8] (P3 fails, P0 and P2 hold). The verdict is unchanged.
- **Next, registered: PREREG_GRLLF.** Reward only the free check (solver count 1), with no labels:
  - cross-fitted, comparable with GRL;
  - transductive, training on the test puzzles themselves without labels, as TTRL (2504.16084) does with votes.
  - This decides whether the check that gates the ladder is also enough to train its cheap step. Three lanes are running.

## 2026-11-12 05:5x UTC — PREREG_GRLLF holds: rewarding only the free check (one solution, no labels) trains the quick grid translation as well as gold labels (+8.4 [+5.4, +11.5] over the base ladder on GridPuzzle); trained on the test puzzles without labels, the ladder beats thinking on both accuracy and tokens
- **Cross-fitted, check-only (lf).**
  - GridPuzzle ladder 75.8% at 14.0 ktok, against 69.6% at 18.3 (base) and 74.7% at 14.4 (gold reward).
  - lf − gold: +1.3 [−0.6, +3.3].
  - Mitra-Baral +3.2 [−1.1, +7.4] over base.
  - No hacking: precision 82.4% → 93.0%, wrong count-1 6.8% → 4.3%.
- **Transductive, check-only (tt), trained on all puzzles including test.**
  - GridPuzzle 79.7% at 10.96 ktok against thinking's 63.4% at 11.53: **+16.6 [+12.3, +21.1]**.
  - Mitra-Baral 93.6% at 3.69 against 87.1% at 6.31: +7.9 [+3.3, +12.9].
  - Its training sampled 13–17 ktok per test puzzle. That costs about as much as its gain over lf when each puzzle is answered once, so it is the variant for a fixed pool, and lf is the method.
- **What this means for the paper.**
  - The free check is both the gate and the training signal. Labels are needed only to evaluate.
  - Prior label-free RL uses majority votes as the reward (TTRL 2504.16084). Puzzle RL uses generators or checkers that know the answer.
- **Next, registered: PREREG_GRLX.** The same two rewards on Granite-4.1-8B, a second family with a less precise check (right : wrong 3.5 on GridPuzzle against Qwen's 4.7). This answers the Spurious Rewards (2506.10947) concern about Qwen-only gains and tests the no-hacking reading where it is weakest. Four lanes are running.
- **Fixes this tick.**
  - `run_zebra.py` and `gp_train.grade` no longer crash when a program prints its own last line (Llama-3.1-8B did).
  - The trainer's forward applies Granite's embedding and logit multipliers, checked against the model's own log-probability.

## 2026-11-12 08:0x UTC — Where else could the free check be the training reward? Check precision across every domain with stored runs (offline, Qwen3-8B quick answers, no new runs)
- **Why.** The user asked why only puzzles. GRLLF showed that rewarding the check alone trains the grid translator. If the same holds elsewhere, the method is general; if it fails, we need to say when it works. Earlier label-free self-training on word problems failed (DT3–DT6), so the rule is not "always".
- **Measure.** Among quick samples that pass the free check, right : wrong. That is the label-free reward's precision.
  - Also the share of questions whose samples split under the check (the reward's signal), and pass@k against the mean (headroom).
  - Scratch scripts are in the session scratchpad. Every number is recomputed from stored rows.

| Domain | Free check | right : wrong among passing | Precision | Questions split (check / gold) | Headroom (pass@k vs mean) |
|---|---|---|---|---|---|
| GridPuzzle (`gtr` round 1) | one solution | **6.0** | 86% | 19% / 17% | 34.9 vs 24.7 |
| Mitra-Baral | one solution | **18.6** | 95% | 22% / 22% | 55.3 vs 42.9 |
| ZebraLogic (`trf`) | one solution | **37.6** | 97% | 15% / 16% | 74.4 vs 66.9 |
| MATH-500 | text answer = own program's answer | **64.8** | 98.5% | 27% / 16% | 91.8 vs 84.3 |
| IFEval | model-written checker passes | **42.9** | 97.7% | 32% / 11% | 87.8 vs 82.6 |
| AIME 24+25 | text = program | 2.6 | 72% | 12% / 17% | 31.7 vs 23.9 |
| IFBench | model-written checker | 1.8 | 64% | 22% / 12% | 32.0 vs 25.6 |
| LiveCodeBench | passes the statement's examples | 2.9 | 74% | 19% / 7% | 28.6 vs 24.9 |
| Codeforces geometry | passes the statement's examples | 1.6 | 61% | 38% / 22% | 23.8 vs 11.4 |
| Word problems (4 held-out sets) | program runs and prints a value | 1.3 | 56% | 44% / 29% | 36.2 vs 21.4 |
| Word problems | two own samples agree | 2.5 | 71% | – | – |
| OptMATH-Train (DT3's pool) | two own samples agree | 7.7 | 89% | 71% / 50% | 63.4 vs 35.4 |
| BIRD (SQL) | runs and returns rows | 1.3 | 57% | 8% / 7% | 49.5 vs 46.0 |
| BFCL (tool calls) | schema check | 4.3 | 81% | 3% / 4% | 78.3 vs 76.6 |

- **Reading.**
  - The grid check is not unique. MATH-500's text-versus-program agreement and IFEval's model-written checker are even more precise.
  - The obvious checks elsewhere are weak, below 3 : 1: "runs", "returns rows" and "passes the examples".
  - SQL and tool calls have almost no headroom: gold splits only 3–7% of questions.
- **One case the simple rule does not explain.** On DT3's own pool, two-sample agreement is 7.7 : 1, above GridPuzzle's 6.0, yet DT3 failed. Differences that may explain it:
  - DT3 was supervised fine-tuning on agreeing programs, not RL that contrasts samples of the same question.
  - In a third of the check-split groups no passing sample is right.
  - On the matching held-out set, agreement is right only 53% of the time.
  - So precision on the training pool is not enough. It must hold on the questions the model will answer, and the update must contrast samples.
- **Caveats.**
  - Where most quick answers are already right (IFEval, MATH-500: 82–84%), the ratio is inflated. The likelihood ratio P(pass | right) / P(pass | wrong) is the fairer comparison: 5–12 there, against 14–19 on grids.
  - On grids a right translation always passes. Elsewhere the check also rejects right answers (34% of right IFEval answers), which cuts the reward's recall.
- **Next (to be registered).** A two-sided test of the rule in one domain:
  - Label-free RL with the model's own check where the table says it should work: IFEval's checker, or MATH-500's text = program.
  - The same where it says it should fail: IFBench, AIME.
  - Cross-fitted as on grids. This gets the claim off puzzles, or bounds it.

## 2026-11-12 09:1x UTC — PREREG_GRLX and PREREG_GRLV: RL on the cheap translation works on a second family (Granite), and the check beats a majority vote as a label-free reward

**Why these runs.** GRL and GRLLF showed that RL on the quick grid translation lifts the ladder, and that the free check (the program has exactly one solution) works as the reward without labels. Two doubts remained. Is this a Qwen-only effect, as Spurious Rewards (2506.10947) found for other RL gains? And is it the check that matters, or would any label-free reward, such as TTRL's majority vote (2504.16084), do as well?

**Granite-4.1-8B (PREREG_GRLX, quick step, seeds 4–6).**
- gold − base, right with one solution: GridPuzzle +22.8 [+18.1, +27.4]; Mitra-Baral +18.1 [+9.6, +26.6].
- lf − base: GridPuzzle +20.5 [+15.8, +25.3]; Mitra-Baral +17.0 [+8.5, +25.2]. lf − gold: −2.3 [−7.0, +2.3].
- Wrong with one solution, lf − base: +0.0 [−2.6, +2.6]. The registered bound was +2.0, so X-P3 fails. Precision rose from 77.9% to 88.3%.
- Decision: gold-reward RL holds for two families. The label-free form is stated with its limit: on a check this imprecise (right : wrong 3.5) we could not bound added wrong passes below 2.6 points.

**Vote against check (PREREG_GRLV, Qwen3-8B, seeds 4–9, same folds and loop).**
- Ladder(check) − ladder(vote) on GridPuzzle: utility +5.0 [+2.9, +7.5]. V-P1 holds. Mitra-Baral: +1.0 [−2.8, +4.7].
- Quick step right with one solution: base 31.9%, vote 46.7%, check 57.8%. Vote − check: −11.1 [−15.0, −7.3].
- The vote still helps (+14.8 over base), although it rewards right and wrong grids about equally. It mostly rewards agreement (62.5% of samples rewarded against 20.3% right in the last round), and agreement also raises the share of programs with one solution.

**What this changes in the claim.** The RL result is no longer one model's. The check's advantage over the standard label-free reward is measured, not argued: about +11 points of the quick step and +5 utility on the full ladder. The reason is the one derived before the run: the check rewards 6.0 right samples per wrong one, the vote 1.1.

**Next.** The Qwen3-32B label-free run (PREREG_GRL32) is training (rounds 26–28 of 54 per fold). The two-sided test off puzzles (check precise: IFEval checker, MATH-500 text = program; check imprecise: IFBench, AIME) is the next registration.

## 2026-11-12 11:3x UTC — PREREG_GRL32 holds (label-free RL on grids works at 32B); PREREG_IFRL fails its precondition (gold RL does not move IFBench at this scale)

**Qwen3-32B, full precision (PREREG_GRL32, quick step, seeds 4–6).**
- lf − base, right with one solution: GridPuzzle +7.0 [+4.0, +10.2]; Mitra-Baral +13.1 [+8.5, +18.1]. B-P1 holds.
- Wrong with one solution: GridPuzzle −1.2 [−2.8, +0.0]; Mitra-Baral −0.7 [−2.5, +1.1]. B-P2 holds; precision 96.8% → 98.9%.
- Shorter output: 1.37 → 1.24 ktok.
- So label-free RL on the cheap translation now holds on two families (Qwen, Granite) and two sizes (8B, 32B). The 32B gain is a third of the 8B one, because the 32B base is already right 62% of the time.

**Instruction following (PREREG_IFRL, Qwen3-8B, IFBench, both folds, seeds 4–6).**
- gold − base, right: +0.0 [−1.7, +1.7]. IF-P1, the precondition, fails, so the test says nothing about the check (check − base −0.6 [−2.2, +0.9]).
- Root cause: the model did not learn even on its training prompts (accuracy by epoch 0.27, 0.24, 0.28, 0.28 and 0.25, 0.25, 0.24, 0.26 for the two folds). Only 20% of prompts had both passing and failing samples, so about 3 of 16 prompts per step carried a gradient, over 38 steps and 58 constraint types. The IFBench authors trained on about 95,000 prompts.
- The replacement test, IFRL2 (registered 10:2x, before its runs), trains on 2,000 prompts from that training set restricted to IFEval's constraint types, with a gold arm, a check arm and a noisy-gold arm at the check's J. Its checkers and base samples are being written now; J is recorded before training.

## 2026-11-13 03:1x UTC — PREREG_GCLF: on top of the check-trained translator, the clue check no longer pays on GridPuzzle (+0.2 [−0.4, +0.9]); RL leaves the errors the checker shares. Harder computation closed.
- **Why.** The grid method's two parts (label-free RL on the count, PREREG_GRLLF; the same model's clue-by-clue check, PREREG_GC) were tested apart; the course method needs one number.
- **Result** (seeds 4–9, 2,447 checks): checked − plain ladder +0.2 [−0.4, +0.9] on GridPuzzle (fails, as predicted), +1.9 [+0.2, +4.6] on Mitra-Baral. The check flags 22/56 wrong trained translations (39%) against 28/39 (72%) of the base's, Fisher p = 0.003. Method = trained translator alone.
- **Remaining errors** (exploratory): half of the wrong one-solution translations add a constraint no clue states (28/56, 14/24; right ones 18/746, 8/399). Rejecting them at the gate loses (−0.9, −1.0): an extra expression is as often a correct deduction, and the later steps fail on these puzzles. A training reward that also requires one expression per clue is the place to fix it (suggested for the RL study; not run here).
- **Where the ladder still loses** (GridPuzzle, seeds 4–9): accepted wrong 5.7%; escalated to thinking and wrong 18.7%, mostly after both translations leave several solutions (9.5% with both at count 2), concentrated on 4×5 and 4×6 grids.
- **Harder computation (idea 44) closed:** on 120 Project Euler problems the checked ladder ties thinking-then-program at every thinking budget (Qwen3-8B +2/+1/0/0 problems at 2k–14k); Qwen3.5-9B's quick programs are right more often (21 vs 8) but cost as much as its thinking. Details in IDEAS_COMPUTATION row 44.

## 2026-11-13 04:5x UTC — PREREG_CONJ fails, its mechanism leads to PREREG_DCL: the distinctness a disjunctive clue implies, added only when a translation leaves several solutions, gains +6 to +15 on GridPuzzle for four models (held out)

- **CONJ (registered, no model call):** where both the trained quick translation and the thinking translation leave several solutions
  (177 of 1,290 GridPuzzle puzzle-seeds, thinking right on 31% of them), keep the grids both allow. Gold is in both sets on 128, but only 1
  shares exactly one grid: one set contains the other in 126 of 128. +0.0, fails. The puzzles are not ambiguous (47 of 52 have a right
  one-solution translation in some stored run).
- **Mechanism (exploratory):** tested against a right translation of the same puzzle, 329 of 372 wrongly shared grids break exactly one
  expression, and read by hand they are one convention: entities a disjunctive or negative clue names are different entities ("the 24 megapixel
  camera is either the $575 model or the Tela G5" also says the $575 model is not the Tela G5; "of A and B, one is C and the other D" says
  A ≠ B, C ≠ D). Models write `x in (A, B)` and lose it. Idea 35 had found the gap in base translations; RL on the count does not remove it,
  because a puzzle where no sample reaches one solution gives the count reward no gradient.
- **Rule (`distinct_closure` in `poc/gp_conj.py`):** for an `or`, `in`, exclusive-or or `and`-of-`!=` expression, add `A != B` for every pair of
  named entities no comparison in it equates; apply only to programs with two or more solutions (the uniqueness guarantee says the literal
  reading is too weak exactly then); a count-1 program is never changed. No tokens.
- **Discovery data (Qwen3-8B, trained ladder, seeds 4–9):** GridPuzzle 75.8% → 87.3% at 14.00 → 9.07 ktok, +13.9 [+10.0, +18.1]; Mitra-Baral
  +3.1 [+0.8, +6.1]. Applying it to every program breaks 0.7–7.8% of right one-solution programs, so the rule is limited to ambiguous ones.
- **Held out (PREREG_DCL, four stored ladders the rule never saw):** GridPuzzle closure − plain: Qwen3-8B s1–3 +12.3 [+8.7, +16.0], Qwen3-32B
  +14.9 [+10.9, +19.1], gpt-oss-20b +9.6 [+6.7, +12.7], gpt-oss-120b +6.3 [+4.0, +9.0]; Mitra-Baral +0.2 to +3.3, every lower bound above 0.
  Settled programs right 996 of 1,017 (97.9%). The ladder beats thinking on GridPuzzle for every model (+6.5 to +25.6); gpt-oss-120b reaches
  96.9% at 5.2 ktok (thinking 92.3% at 9.1).
- **Why the gain did not shrink with model strength (predicted it would):** Qwen3-32B leaves as many several-solution translations as the 8B
  model; all four models drop the same implication; settling a step also saves the next step's tokens.
- **Related:** LOGICPO (2506.18383) notes models render the pragmatic exclusive "either … or" as logical OR; 2601.02902 maps "either A or B" to
  inclusive OR unless "but not both" is stated; CLOVER (2410.08047) compares candidate formulas with a SAT solver. None uses the problem's
  uniqueness guarantee to decide when to strengthen.
- **Limits:** a convention of the Puzzle Baron family (GridPuzzle, Mitra-Baral), stated by hand from reading failures and confirmed held out;
  whether a translator can learn it without labels (the count reward gives no gradient where no sample reaches one solution) is open.

## 2026-11-13 05:2x UTC — computation track: about a third of the wrong answers that many models share are bad labels; on the expert-audited subsets every word-problem accuracy rises about 15 points and the verdicts hold

- **Why (user, 05:1x UTC: "why are you focusing puzzles?"):** the loop drifted to grids; back to computation. Start from its open loss:
  programs that run and print a wrong value. Wrong values printed identically by ≥3 models (seed 1): OptiBench 188, MAMO 68, OptMATH 59,
  BWOR 42, LogiOR 19 — the shape of PREREG_DCL (one reading all models share).
- **40 of them read by hand (OptiBench, BWOR):** 12 bad labels or ill-posed problems (5 golds break a stated constraint, e.g. OptiBench's
  10,560 spends $8,640 of a $5,000 budget while 21 models print 5,940; 3 are our loader taking the last listed OptiBench result, which is
  sometimes a decision variable, as the objective; 4 missing or ambiguous data), 19 shared reading conventions, 8 other modelling errors,
  1 unclear. Largest conventions: a ratio objective solved as a total (5; no free signal), integrality not stated but the gold is integer
  (5; signal: a fractional LP optimum, fix: re-solve as integer, but the direction is a dataset habit, wrong for continuous quantities), the
  printed value rounded or truncated (2; `int(round(112.5))` = 112). Only 2 of 40 have both a free signal and a free fix, so the DCL route is
  small here. Known before (10-19): MAMO label errors, `int()` truncation, units, ambiguous readings, over-strict infeasible programs.
- **Audited subsets:** Xiao et al. 2025 (arXiv 2508.10047, github.com/LLM4OR/LLM4OR) had 11 experts remove problems with a wrong label, missing
  data or an ill-posed statement, labels unchanged: OptiBench 403 of 605, MAMO EasyLP 545 of 652, ComplexLP 111 of 211 (our known bad ones,
  easy-68 / 71 / 273, are among the removed). `poc/or_clean.py` writes the kept ids; `OR_CLEAN=1` makes `run_nlopt._rows` drop the others, so
  every stored analysis re-runs on them.
- **Verdicts re-run (Qwen3-8B; all problems → audited):**
  - MAMO peer cascade (XPEER, gpt-oss-20b peer): default 76.1% → **91.0%**, thinking 76.9% → 91.6%, cascade 80.2% → **94.8% at 2.0k
    tokens**; cascade − default +4.39 → +4.31 [+3.11, +5.63], cascade − thinking +5.53 → +5.49 [+4.38, +6.65].
  - OptiBench fresh problems (127 of 202 audited): default 68.5% → 84.3%, cascade − thinking +3.24 → +4.14 [+2.05, +6.60]; with the Qwen3.5
    peer still a tie.
- **Reading:** every computation verdict checked holds on audited labels, and absolute accuracies on MAMO and OptiBench were understated by about
  15 points. Report both. The leak that limited the word-problem cascade (passing programs both the cheap path and thinking get wrong) falls
  from 17.0% to 9.4% of passing programs on OptiBench once bad labels go. IndustryOR (42 of 100 kept) and NL4Opt are audited too; not yet applied.

## 2026-11-13 06:1x UTC — PREREG_PEERT holds: a gpt-oss-20b quick translation as step ② adds +4.7 (GridPuzzle) and +4.0 (Mitra-Baral) on held-out seeds; the full grid method beats thinking by +31.3

- Ladder (Qwen3-8B, seeds 7–9, never used before): RL-trained quick translation → gpt-oss-20b quick translation (reasoning effort low) →
  thinking translation → thinking, the distinctness closure on every step with several solutions. GridPuzzle 87.8% at 9.0k → **91.0% at
  6.0k** tokens, +4.7 [+2.8, +7.0]; Mitra-Baral 93.6% at 5.9k → **95.7% at 2.1k**, +4.0 [+1.7, +6.9]; the peer's accepted grids right
  91/95 and 51/52. Against thinking only (62.5% at 11.6k; 87.6% at 6.2k): +31.3 [+26.1, +36.8] and +10.2 [+4.2, +16.4].
- Why: the two Qwen3-8B translators share readings (PREREG_CONJ); another family reads differently and costs a few hundred tokens, so it
  settles most puzzles the trained translator leaves open before the 15–17k-token thinking translation. The same held on word problems (XPEER).
- Other pairs (exploratory, stored rows): positive for every main / peer pair, largest for a weak main with a peer at least as strong
  (Qwen3-8B ← gpt-oss-20b +9.2; gpt-oss-20b ← Qwen3-32B +5.5), near 0 for a strong main with a weaker peer.
- Puzzles are reported as computation (text → constraints → exact solver → free check), next to the optimization word problems (user,
  05:4x UTC: "can puzzle be computation part").
- **Exploratory follow-ups (stored rows, decide nothing):** step order hardly matters (gpt-oss-20b first then the trained translator: GridPuzzle
  U 87.3 vs 87.1). A peer-agreement gate on the trained translator's one-solution grids loses on GridPuzzle (−0.5 [−1.6, +0.6]; +2.3k tokens
  for +0.6 points) and pays on Mitra-Baral (+3.4), so it stays out. On trip planning the peer step depends on the peer's precision:
  Qwen3-32B ← gpt-oss-120b +6.8 [+2.7, +11.0], ← gpt-oss-20b −5.2 [−8.5, −2.1] (trip one-solution precision is 80–95%). On grids
  gpt-oss-120b as the peer beats gpt-oss-20b on seeds 4–6 (GridPuzzle 92.2% at 4.05k vs 89.3% at 6.08k) → PREREG_PEERT addendum A,
  running on held-out seeds (gs15 GPUs 6–7).
- **Audit extended:** NL4Opt 199 of our 245 problems are in the audited set (`OR_CLEAN=1` now drops the other 46); IndustryOR's audited file
  (42 problems) is another text version (3 of 42 match ours) and is not applied.

## 2026-11-13 06:4x UTC — PREREG_PEERT addendum A: gpt-oss-120b as the peer beats gpt-oss-20b on held-out grids (+2.6 [+0.5, +4.7]); GridPuzzle 92.9% at 4.6k tokens, +33.9 over thinking

- Seeds 7–9: GridPuzzle no peer 87.8% at 9.0k → 20b peer 91.0% at 6.0k → **120b peer 92.9% at 4.6k** (its accepted grids 121/125 right);
  Mitra-Baral 93.6% → 95.7% → 95.7% at 1.0k. 120b − 20b +2.6 [+0.5, +4.7] (GridPuzzle), +0.6 [−0.3, +1.6] (Mitra-Baral). The method names
  gpt-oss-120b; on 3090-class hardware alone gpt-oss-20b (+4.7 / +4.0).
- Why: each grid the peer accepts replaces a 15–17k-token thinking translation, so the step's value grows with the precision and coverage of
  the peer's one-solution grids (120b accepts 125 of 645 puzzle-seeds the trained translator left open, 20b 95).

## 2026-11-13 10:3x UTC — Trips: the cross-family peer step holds on fresh seeds for two main models (PEERT addenda B, B2). Grids: where the method still loses, and why (GPF registered)

- **Trips, seeds 4–6 (registered):** Qwen3-32B ladder 69.0% at 19.1k → with gpt-oss-120b's quick translation as step ② **72.0% at 18.2k**,
  +3.4 [+0.7, +6.2] (predicted +5); against thinking only (47.0%) +19.5 [+13.4, +25.7]. gpt-oss-20b ladder 81.3% → 82.3% at 26.6k (from 31.1k),
  +3.3 [+1.1, +5.6] (predicted +3); against gpt-oss-20b thinking (73.0% at 14.2k) +3.1 [−2.2, +8.6], a tie at this token price. The peer
  step is part of the method on trips with a precise peer (gpt-oss-120b); with gpt-oss-20b as the peer it lost on seeds 1–3 (−5.2).
- **Where the grid method still loses (seeds 7–9, analysis of stored runs):** GridPuzzle 46 wrong of 645 puzzle-seeds: 23 are the trained
  quick translation accepting one wrong grid, 19 are thinking only on the 31 puzzle-seeds that reach it (61% wrong at 48k tokens each), 4 the
  peer. Mitra-Baral: 11 of 12 are the quick translation's one wrong grid. The wrong one-solution grids cluster: over seeds 4–9, 23 puzzles,
  13 of them wrong on two or more seeds, 10 with the identical wrong grid each time.
- **Why (gold grid tested against each wrong program, `results/gp_goldbreak.json`, 34 puzzles):** the commonest shape is an inclusive
  "either A or B" (A and B the same entity in the wrong grid) plus one constraint no clue states ("Max Fusion != 2009", "$11 million != Nan
  Norman", "port == $28.99", "Indio != Greg", "wedding == 125", "Jorge != 1985"), which removes the other solutions so the count says one. 6 of
  the 8 puzzles where thinking returns the same wrong grid have this shape. Wrong one-solution programs have more clue expressions than the
  puzzle has numbered clues in 50% of cases (trained translator) and 33% (base), right ones in 2.4% and 5.8%. Two puzzles (gp-0718, gp-9390,
  12 puzzle-seeds) are a misspelled name ("Vuria Mari", "Raluc") in an otherwise right program.
- **Consequence, registered before any held-out number (PREREG_GPF part 2, DCLC):** the closure applied to a one-solution quick program
  leaves no solution exactly when its grid breaks the convention, so that is a free check. Discovery (seeds 4–9): 27 flags on GridPuzzle (22
  wrong), 14 on Mitra-Baral (12 wrong), utility +0.7 [+0.2, +1.4] and +1.6 [+0.2, +3.5]. Held out on H1–H4 (CPU job running).
- **Fresh-seed test of the composed method (PREREG_GPF part 1):** every step was chosen on seeds 4–9, so the composed method runs once on
  seeds 14–16 (never run for any model) against thinking only; predicted +33.9 (GridPuzzle) and +10.8 (Mitra-Baral) from seeds 7–9.

## 2026-11-13 16:2x UTC — PREREG_GPF holds: the composed grid method, run once on fresh seeds 14–16, beats thinking by +34.1 (GridPuzzle) and +9.8 (Mitra-Baral); the closure check adds +1.8 / +1.4

- Method (trained quick translation → gpt-oss-120b quick translation → thinking translation → thinking; closure on several-solution steps;
  closure check on one-solution quick steps): **GridPuzzle 93.3% at 4.56k tokens vs thinking 60.9% at 11.49k; Mitra-Baral 96.5% at 1.23k vs
  87.9% at 6.47k.** Without the check 91.5% / 95.0%; method − thinking +34.1 [+28.9, +39.6] and +9.8 [+4.2, +15.5], as predicted from seeds
  7–9 (+33.9, +10.8). Accuracy within 1.4 points of the development seeds, so selection on seeds 4–9 did not inflate them.
- DCLC held out on H1–H4 (base models' quick steps): GridPuzzle +0.45 [+0.20, +0.75], Mitra-Baral +0.22 [−0.10, +0.80] (no harm); 47 of 98
  flags wrong. Joins steps ① and ②.
- Proofs (task 2 kit for the teammate): `side/kit_h409.py` reproduces 263 of HAGeo-409 exactly and counts 0 of 737 tampered certificates;
  measured room: greedy + random portfolio 271, 6 statements that do not build, gap to HAGeo (287) all below difficulty 5.

## 2026-11-13 16:5x UTC — Trips: where the method still loses is the fallback, and the reason is the translation's plan generator, not its constraints (exploratory)

- Qwen3-32B ladder with the gpt-oss-120b quick step, seeds 4–6: 84 wrong of 300. 69 are trips where no translation reaches one plan, so
  thinking answers and is wrong 86% of the time there (80 trips). Accepted plans are right 205 of 220 (the check is not the loss).
- Most fall-through translations allow **no** plan. Tested against the gold plan (`results/np_tripzero.jsonl`, 163 programs): the gold plan
  is missing from the program's own `candidates()` in most of them, and in 61 it breaks none of the program's constraints, so the
  requirements were read right and the generator (the shape of a plan: city order, shared flight days) is what fails. Dropping one
  constraint recovers gold in 4.
- Free recombination of the three paid programs' modules (all generators pooled, each program's own constraints): 9 of 80 fall-through
  trips get exactly one plan, 7 right (`results/np_recomb_q32_456.jsonl`); about +2 points, precision 78%, and pools of large trips hit the
  enumeration cap. Too small to register; recorded as idea 49.
- Reading: on grids the solver owns the search and the model writes constraints; on trips the model must also write the search space, and
  that is where it fails. A generator the harness owns would be trip-specific (idea 20 was killed on AR-LSAT for the same reason).

## 2026-11-13 22:0x UTC — LLM-Modulo beats the trip method on gpt-oss-20b (PREREG_RW B, one of two models)

- gpt-oss-20b, trips, seeds 4–6: LLM-Modulo 96.0% at 29.3k against ours 82.3% at 26.6k and thinking 73.0% at 14.2k; ours − LLM-Modulo
  −12.3 [−18.1, −6.6] utility. Predicted about +2 for LLM-Modulo: wrong in size.
- Its critics are complete (every requirement of the structured constraints), so passing them nearly identifies the plan (288 of 294
  passes right). Our check is domain-free and verifies only the model's own reading.
- Offline (`results/tmp_tripcritic.py`, Qwen3-32B seeds 4–6): the three paid programs' own constraints, "2 of 3 pass", accept thinking's
  plans at 95% precision (122 of 128), and accept the gold plan on 232 of 300 trip-seeds but only 38 of the 80 fall-through ones.
  PREREG_MCRIT tests them as LLM-Modulo critics on the fallback (running).

## 2026-11-13 23:1x UTC — Scoring fix on trips: Qwen3-32B thinking was under-read by 8 points; the trip method still wins, by less

- **Bug.** `np_extract` read only a bracketed JSON list. Qwen3-32B thinking often ends with the plan's objects and no brackets
  (`{"city": "Vienna", "start": 1, "end": 4}, {"city": ...}`), so 105 of its 600 trip answers (seeds 1–6) were scored "no plan"; 101 of them hold a plan. Found while
  reading the fall-through trips for the repair test below. Fixed: with no plan-shaped list, the last run of `{city, start, end}` objects is the
  plan (`poc/run_plan.py`, `--reextract` re-reads stored rows, old values kept as `plan_strict` / `exact_strict`). Other models: gpt-oss-20b
  +1 per seed, Qwen3-8B +0–2, gpt-oss-120b and every direct arm about 0.
- **Corrected trip numbers (thinking only for Qwen3-32B: 47.0 → 55.0% on seeds 1–3 and 4–6).**

| Run | Ladder | Thinking | Ladder − thinking utility (was) |
|---|---|---|---|
| PREREG_NP, seeds 1–3, Qwen3-32B | 69.7% at 18.9k | 55.0% at 6.9k | **+8.7 [+2.3, +15.5]** (+15.4) |
| PREREG_NP, Qwen3-8B / gpt-oss-20b / gpt-oss-120b | 49.3 / 79.0 / 86.0% | 34.0 / 72.0 / 76.7% | +6.5 / −1.7 / +5.8 (+6.8 / −1.1 / +5.8) |
| PEERT-B, seeds 4–6, Qwen3-32B with the gpt-oss-120b quick step | 73.0% at 18.2k | 55.0% at 7.2k | **+12.5 [+6.6, +18.6]** (+19.5) |

  The peer step's gain is unchanged (+3.4 [+0.7, +6.2]); utility still wins for 3 of 4 models. gpt-oss-20b against LLM-Modulo is unchanged
  (ours 82.3%, thinking 74.0%). Budget-forced trip rows (PREREG_BUD) store no answer text and cannot be re-read; they may be under-read too.
  LLM-Modulo and MCRIT re-prompt when no plan is read, which gave them a format retry the ladder's fallback did not have.
- **Repair without the model (exploratory, `results/tmp_triprepair.py`, 0 tokens): closed.** On the 62 fall-through trip-seeds with a
  thinking plan, beam search from thinking's plan for a plan that 2 of the 3 paid programs' constraints accept. Generic list moves: 11 plans
  found beyond the start, 2 right; the wrong ones list stays out of day order (Hamburg 10–11 before Riga 7–10), because the programs put a
  plan's shape in `candidates()`, not in their constraints. Trip-shaped moves (cities permuted over the day slots, shared days shifted): 2
  found, both right, +0.7 points. Thinking's plans are far from gold there: of 80 fall-through trip-seeds, 18 had no plan (now re-read),
  7 a different city set, and the rest differ from the gold order in 6 positions at the median. Local repair cannot reach them; the model's
  critics are incomplete exactly where a search would exploit them (the shape), which also predicts MCRIT's accepted re-plans will be less
  precise than 95%.

## 2026-11-14 00:3x UTC — MCRIT closed: the paid programs' constraints are too weak to steer re-planning; LLM-Modulo on Qwen3-32B was under-read and reruns

- **MCRIT (PREREG_MCRIT, `python3 poc/gp_conj.py mcrit`, Qwen3-32B seeds 4–6, 300 trip-seeds; corrected thinking rows).**

| Ladder | Accuracy | Tokens per trip-seed |
|---|---|---|
| Current (`trc` → gpt-oss-120b `trc` → `trct` → `think`) | 73.0% | 18.2k |
| With thinking's plan passed through `mcrit` | 74.7% | 27.7k |

  **MCRIT-P1: new − current −3.1 [−5.1, −1.0] utility** (accuracy +1.7 [+0.3, +3.3]); predicted about +1.5 with the interval including 0.
  **MCRIT-P2 fails:** re-plans that 2 of 3 programs accepted were right 6 of 10 (60%, bar 75%); thinking's plans accepted at once were right
  6 of 7. On the 80 fall-through trip-seeds right goes 14 → 19, at 35.5k extra tokens each (predicted 18k). **Closed** by the decision rule.
- **Why.** The critics are incomplete in both directions. Re-plans hit the gold plan 23 times (on 20 trips), and any2 rejected 17 of those
  23: the gold plan breaks a misread constraint in 2 of the 3 programs on half the fall-through trips (38 of 80 pass offline). And they accept
  out-of-order plans, since the programs keep a plan's shape in `candidates()` (IDEAS 52). So re-planning wanders: 4.1 re-plans per trip on
  average, most ending at the round limit. LLM-Modulo's edge on trips is that its critics are complete, written from each trip's structured
  data. Reading caveat: the lane started before the 23:1x reader fix; 24 of 330 re-plans stopped normally with no plan read. Even if all 24
  were read and right at the re-plans' 7% gold rate, about 2 more right answers would not offset 3.1 utility points (about 9 answers).
- **LLM-Modulo on Qwen3-32B was under-read the same way.** In the 280 rows written by 00:20, 145 rounds stopped normally with no plan read,
  in 102 rows; 51 of those never passed the critics (of 84 that never passed). The partial read (ours 76.8% vs LLM-Modulo 70.0%, +16.3
  [+7.2, +25.8]) is therefore not the verdict. The rows keep no text, so all 300 rerun with the fixed reader as `q32fx` (PREREG_RW note,
  second server GPUs 6–7, started 00:2x; the old lane was stopped at 282 rows); RW-P1 for Qwen3-32B is decided on the rerun. The `modulo` arm now stores each round's text tail.

## 2026-11-14 06:0x UTC — NPSAT closed (the model cannot write a working CP-SAT trip model); LLM-Modulo on Qwen3-32B: a second reader bug, ours ahead in every reading

- **NPSAT (PREREG_NPSAT, `python3 poc/gp_conj.py npsat`).** Against the current trip ladder (73.0% at 18.2k): `trt` added after `trct`
  −2.9 [−3.6, −2.1] utility, `trt` in place of `trct` −8.9 [−13.2, −5.2], quick `tr` first −0.8 [−1.0, −0.7]; closed. `trt` reaches one plan
  on 55 of 300 (52 right; `trct` 197, 190 right) and settles 2 of the 80 fall-through trips. 199 of its 300 programs never run after 3
  feedback rounds (KeyError, NameError, AttributeError, TypeError, IndentationError: API misuse), 27 overflow the 32k window. Handing the search
  to the solver does not reach the fallback's trips because the model cannot state them in CP-SAT; in the declarations interface it can, and
  misreads the plan's shape there (IDEAS 52, MCRIT). The course report states the trip residual as that, with these counts.
- **LLM-Modulo, Qwen3-32B (PREREG_RW B).** The `q32fx` rerun (bracket-less plans read) finished: LLM-Modulo 62.7% at 39.0k against ours
  73.0% at 18.2k (+20.7 [+12.3, +29.5]). Its stored texts showed a second missed form, `{"plan": [...]}`, in 215 of 1,550 rounds (152 first
  rounds), each sent back as "no plan". Reader fixed; a replay of the stored rounds with the fix gives LLM-Modulo 66.7% at 34.5k and ours
  +14.5 [+6.2, +22.9] (approximate: later rounds followed a "no plan" message). A second rerun with both fixes (`q32fx2`) decides RW-P1. In
  every reading Qwen3-32B is ahead with our ladder, while gpt-oss-20b is behind LLM-Modulo (−12.3): with Qwen3-32B the critics pass only
  about 2 in 3 trips within 10 rounds (116 of 300 use all 10), with gpt-oss-20b 294 of 300 in 1.6 rounds. LLM-Modulo's gain depends on the
  model acting on the critics' list; our ladder's does not.

## 2026-11-14 08:0x UTC — Budget-forced thinking on trips re-read: the ladder still beats every cut

- Qwen3-32B trip `thinkb` rerun with the fixed reader (`q32x`, seeds 1–3; the old rows kept no text): cut accuracy +3 to +8 points at every
  budget (8k: 47.7 → 51.0%). Ladder − cut, utility: +31.9 / +25.3 / +16.0 / +11.9 at 1k / 2k / 4k / 8k (all intervals above 0), uncut thinking
  +8.7 [+2.3, +15.5]; the best baseline is still uncut thinking. Figure `u_budget` updated. Qwen3-8B (10–15 unread per seed at 8k) reruns;
  its first submission failed (34k context did not fit a 24 GB card) and was resubmitted at 16k at 08:0x.

## 2026-11-14 08:4x UTC — Proofs: 16 × the CPU gives 279 of 409, below HAGeo's 287; compute is not the gap

- SIDE-GT-H409-CPU, read through the task-2 kit on 100 uncounted HAGeo-409 rows (28,800 s per row, one core): +16 → 279 (predicted 288,
  range 273–308). Counted within 2 / 4 / 8 / 16 × the reference budget: 9 / 10 / 14 / 16, flattening. 24 rows proved, 23 certificates, 16
  counted: 4 refused by `geo_check` (a used premise does not hold as written), 3 by the fresh-figure rule. First scoring read 0: the jobs built
  certificates before the staged proof folders came back; rebuilt afterwards. The teammate's task 2 now has its baseline curve, and the
  refused certificates show the kit is needed to count any engine change.

## 2026-11-14 11:0x UTC — LLM-Modulo on Qwen3-32B, clean rerun: ours ahead by +14.5; split verdict across models

- PREREG_RW B, Qwen3-32B, both reader fixes (`q32fx2`, 300 trip-seeds): ours 73.0% at 18.2k, LLM-Modulo 66.7% at 34.7k, thinking 55.0%.
  **Ours − LLM-Modulo +14.5 [+6.7, +22.7] utility, +6.3 [+0.3, +12.3] accuracy.** Critics passed 200 of 300 (all right), 4.47 rounds.
  With gpt-oss-20b LLM-Modulo is ahead (−12.3). Mechanism: LLM-Modulo's gain is the model's ability to act on the critics' list; gpt-oss-20b
  fixes plans in 1.6 rounds, Qwen3-32B often never does in 10. Our ladder does not depend on that.
- Qwen3-8B budget-forced trips re-read: no change (unread rows held no plan). Calendar Scheduling pilot (IDEAS 53): Qwen3-8B thinking 87 of
  100 at 4.4k tokens, direct 38 at 1.1k; Qwen3-32B and gpt-oss-20b running.

## 2026-11-14 12:0x UTC — Calendar Scheduling closed (under-determined set); fresh-seed trip replication registered

- Pilot (IDEAS 53, seed 1, Amonkar et al.'s 100 calendar items): thinking 87 / 83 / 88% for Qwen3-8B / Qwen3-32B / gpt-oss-20b at 4.4k /
  2.5k / 2.5k tokens; direct 38 / 42 / 84%. A parser of every busy interval and stated preference (`results/tmp_calvalid.py`; the gold fits
  all 100) finds 2 or more valid slots in 44 tasks; the gold is the earliest valid slot in 84. Of thinking's wrong answers, 12 of 13, 14 of 17
  and 11 of 12 meet every stated constraint. Thinking is near ceiling on validity, exact match counts valid alternatives wrong, and a count
  gate cannot apply where uniqueness fails. Closed; no translation arm.
- PREREG_RW part C registered: seeds 17–19 for the Qwen3-32B trip ladder, thinking and LLM-Modulo, with the final code.

## 2026-11-15 05:0x UTC — LLM-Modulo comparison complete on four models; replay of combinations (exploratory)

- PREREG_RW B/C summary, ours − LLM-Modulo (utility): Qwen3-32B +14.5 (seeds 4–6), **+16.6 [+8.0, +25.6]** (17–19); Qwen3-8B +0.8 [−7.8,
  +9.3] (1–3); gpt-oss-20b −12.3, **−16.1 [−21.8, −10.4]**; gpt-oss-120b −10.0 (1–3), **−13.6 [−19.1, −8.3]** (17–19). Both gpt-oss models
  pass the hand-written critics in about 1.5 rounds; the Qwen3 models need 4–5 rounds and often never pass in 10. Partial reads mislead here:
  rows are written in input order (Qwen3-8B read −10.3 at 202 rows, +0.8 at 300).
- Replay on stored rows, no new tokens (exploratory; uses the hand-written critics, so not label-free):
  - Ladder with LLM-Modulo as its fallback (instead of thinking): never beats the better pure arm (Qwen3-32B −4.3 against ours; gpt-oss-20b
    −12.3 against LLM-Modulo), because the gpt-oss ladders accept wrong one-plan programs (gpt-oss-20b 87.0% against LLM-Modulo's 97.0%).
  - The ladder's one-plan answers checked by the critics, else LLM-Modulo: the highest accuracy for the Qwen3 models (Qwen3-32B 81.7% against
    74.3 / 66.3%, Qwen3-8B 68.0% against 49.3 / 58.3%) but at 33k / 57k tokens; utility ties our ladder for Qwen3-32B (65.2 vs 65.4) and
    trails LLM-Modulo by 3–4 for the gpt-oss models.
  - Reading for the report: where a hand-written verifier exists, use it; the domain-free count is what carries to domains without one, and on
    trips it is the cheaper choice only for the Qwen3 models.

## 2026-11-15 06:0x UTC — Where the trip ladder's wrong answers come from: the main model's own quick translation (exploratory)

- Precision of accepted one-plan programs, seeds 17–19: main `trc` 11/13 (Qwen3-32B), 67/89 (gpt-oss-20b); gpt-oss-120b `trc` 145/158; main
  `trct` 177/183, 220/222, 237/241 (gpt-oss-120b); Qwen3-8B `trc` 9/25, `trct` 114/128. Two one-plan programs that agree were right 376 of 376
  (3 models); when they disagree the first is right 9 of 62.
- Replays: an agreement gate costs more than it saves (−6.9 to +2.1). Dropping the main model's own quick step (gpt-oss-120b `trc` → main
  `trct` → `think`): gpt-oss-20b +5.7 [+3.3, +8.2] (4–6), +6.4 [+3.8, +9.1] (17–19); Qwen3-32B +1.6 [+0.3, +2.9] (17–19). Chosen on these seeds,
  so PREREG_PEERT addendum C tests it on fresh seeds 20–22 (running).

## 2026-11-15 11:0x UTC — PEERT-C holds on fresh seeds: the trip ladder starts with gpt-oss-120b's quick translation

- Seeds 20–22 (300 trip-seeds each). Qwen3-32B: current 77.0% at 17.1k → peer first **79.7% at 14.1k, +4.2 [+2.6, +6.0]**; against thinking
  (56.3%) +19.7 [+12.8, +27.0]. gpt-oss-20b: current 86.0% at 25.4k → peer first **90.0% at 24.5k, +4.4 [+2.0, +7.0]**; against thinking
  (79.7%) +5.0 [−0.2, +10.4], so gpt-oss-20b moves from a loss to a near-win against thinking. Both predictions above 0 held; the trip
  method drops the main model's own quick step for every model. (Seeds 21–22 had earlier quick and direct rows from 11-11, kept aside.)
- (14:0x UTC) Qwen3-8B on seeds 20–22: peer first 67.3% at 18.1k against the current ladder's 63.7% at 21.1k, **+5.2 [+3.0, +7.5]**; against
  thinking (34.0%) +29.5 [+22.1, +37.0]. Peer first holds for all three main models.

## 2026-11-17 15:2x UTC — The grid method on fresh seeds for the second family (GPF part 3)

- gpt-oss-20b as main model, no RL (its own quick translation → gpt-oss-120b quick translation → its thinking translation → its thinking,
  closure and one-solution check), seeds 14–16: **GridPuzzle 95.3% at 6.7k vs thinking 78.9% at 15.0k, +20.5 [+16.3, +24.9]; Mitra-Baral
  99.6% at 1.8k vs 98.2% at 5.2k, +3.1 [+1.3, +5.4].** Both families now win on human-written grids on seeds no choice has seen.
- Computation track (IDEAS 56, seed-1 pilot, exploratory): a check written by another family raises the accepted programs' precision (Qwen3-8B
  quick programs: own check 72%, gpt-oss-120b's 87%); gpt-oss models' own checks are already about 90% precise. Thinking baselines on OEIS hit the
  30,000-token cap often for gpt-oss (gpt-oss-20b high effort: 195 of 250), so PREREG_X56 was amended to also compare against medium effort and
  use the better baseline. Decisive seed-2 runs are running.

## 2026-11-17 17:2x UTC — X56-L3: with a fairly budgeted thinking baseline, the self-checked program does not clearly win on OEIS

- gpt-oss-20b, seed 2, 250 easy OEIS sequences: quick program accepted when its own brute force agrees on 8 terms, else thinking at medium
  effort: 159 right at 6.0k vs thinking 153 at 6.8k, **+2.8 [−0.1, +5.9]** (seed 1: +1.9 [−0.6, +4.5]). Accepted programs 87.5% right vs
  thinking's 82% on the same sequences. High-effort thinking looked like a large loss for thinking (cap hit on 195 of 250), which is why the
  amendment was needed; with medium effort the margin is small. Reading: on OEIS the free check only buys tokens, because a well-budgeted thinker
  is already right on most sequences the check accepts. L1/L2 (Qwen3-8B) pending.

## 2026-11-17 18:2x UTC — One decomposition explains every ladder gain (`results/tmp_decomp.py`, `results/decomp.json`)

- With the fallback equal to the baseline's thinking run, ΔU = 100·a·(p − q) − 0.5·Δktok exactly (a accepted share, p their accuracy, q thinking's
  accuracy on them). Across 11 cells p is 0.88–1.00 except Qwen3-8B's own OEIS check (0.72). The gain is set by q and a: grids and trips accept
  items independent of thinking's difficulty (q ≈ thinking's overall accuracy: 0.62 vs 0.61, 0.65 vs 0.56), OEIS accepts mostly items thinking
  already solves (0.82 vs 0.61). Grids save tokens (−3 to −8k), trips cost +7 to +11k. Figure `u_decomp`, progress note §7.
- (18:3x) **The accuracy term can be predicted without labels** (`results/tmp_lfpred.py`): with p near 1, q equals the share of accepted items
  where thinking gives the same answer, so 100·a·(share where thinking disagrees with the accepted answer) predicts the measured 100·a·(p − q).
  Trips: predicted +26.3 / +37.3 / +12.3 / +12.7 vs measured +23.3 / +33.3 / +10.3 / +9.7 (Qwen3-32B, Qwen3-8B, gpt-oss-20b, gpt-oss-120b);
  OEIS gpt-oss-20b +5.6 vs +2.4. The error is the accepted-but-wrong share a·(1 − p): small where p ≥ 0.95, large where p is low (OEIS Qwen3-8B,
  own check: predicted +6.0, measured −2.8, p = 0.72). So deciding whether to use the method on a new domain needs only running both routes on a
  few hundred items plus a small labeled sample (or a second independent check) to estimate p.

## 2026-11-17 19:3x UTC — X56-L1/L2: a check written by another family turns the weaker model's ladder into a small win; a third check predicts the accuracy term without labels

- Qwen3-8B, seed 2, 250 easy OEIS sequences, against its own thinking (148 right at 10.3k; 12 of 500 at the cap): own check (L1) **+0.4
  [−1.9, +2.8]**, accepted programs 78% right; gpt-oss-120b's brute force as the check (L2) **+2.2 [+0.8, +4.0]**, 88% right. By PREREG_X56
  the cross-family check repairs the ladder (seed 1: −2.0 own, +1.0 cross). The gain is small (+1.6 accuracy, +0.6 tokens). Seed 3 is
  pre-registered as a replication of L1–L3 (addendum S3).
- **Label-free accuracy term, second rule** (`results/tmp_lf3.py`): take a third, independent check (the strongest family not in the ladder) as
  the label for both the accepted answer and thinking's answer. On the six OEIS cells of seeds 1–2 it predicts the measured accuracy term with
  mean absolute error 1.0 point (rule A, which assumes accepted answers are right: 4.3), and gets the losing cell right (L1 seed 1: −0.4
  predicted, −2.8 measured; rule A +6.0). Seed 3 tests it before its thinking runs exist.

## 2026-11-17 20:3x UTC — X56 seed 3 (pre-registered replication): both registered computation wins hold; the third-check rule predicts the accuracy term within 2 points on held-out cells

- Pooled over seeds 2 and 3 (250 easy OEIS sequences, bootstrap over sequences): Qwen3-8B with gpt-oss-120b's brute force as the check
  **+1.7 [+0.4, +3.2]** (win kept); Qwen3-8B with its own check +0.2 [−1.9, +2.2]; gpt-oss-20b with its own check **+2.3 [+0.3, +4.5]**, now a
  conditional win by PREREG_X56 S3. The wins are small: on OEIS the check accepts mostly sequences thinking already solves (q ≈ 0.8).
- Rule B (a third family's brute force as the label) predicted the seed-3 accuracy terms before the thinking runs existed: −2.0 / +1.6 / +1.6
  vs measured −0.8 / +0.4 / +1.6. Over nine cells its mean absolute error is 0.9 points (rule A, which trusts accepted answers: 4.2).

## 2026-11-17 20:4x UTC — PREREG_LF: the method's accuracy gain on a domain can be predicted without labels (held-out grid test passes)

- Hybrid estimator: on items the check accepts, a third model's quick translation serves as the label where it gives one answer
  ([accepted = third] − [thinking = third]); elsewhere the accepted answer is trusted ([thinking ≠ accepted]). Pre-registered on the four
  grid cells before computing: within 2.0 points of the measured accuracy term in each. Result: +33.2 / +16.3 / +8.9 / +1.1 vs measured
  +32.4 / +16.4 / +8.5 / +1.4. Over 17 cells (OEIS, trips, grids) mean absolute error 1.0 point; trusting accepted answers alone 3.8.
- Using the third answer only (rule B) fails on trips and grids (e.g. GridPuzzle +14.0 vs +32.4): the third model answers mostly the easy
  items, where thinking also agrees, so the gain on hard items is missed.
- Consequence for the report: deciding whether the method pays on a new domain needs both routes plus one more model's quick translation on
  a few hundred items, and no labels.

## 2026-11-17 21:4x UTC — The label-free estimate does not depend on which third model is used (stored data)

- 42 cell × third pairs on OEIS and trips: mean absolute error 1.3 points, largest 3.2. A third that answers few accepted items reduces the
  estimate to trusting the accepted answers, which is safe when the check is precise; the predicted failure (imprecise check and a sparse
  third) did not occur in our data, and the third's coverage is visible without labels. The §7 figure is redrawn with seed-2 OEIS cells and
  the label-free predictions beside the measured accuracy terms (`results/tmp_fig_decomp.py`).

## 2026-11-18 07:4x UTC — PREREG_CRIT P1: with LLM-Modulo's critics as the check, the trip ladder beats our count-checked ladder for all four models (fresh seeds 34–36)

- Same steps (gpt-oss-120b quick translation → main model's thinking translation → thinking), accepting a plan when the critics find no
  violation instead of when the program finds exactly one plan: +4.7 [+2.2, +7.5] (gpt-oss-20b), +4.0 [+1.8, +6.5] (gpt-oss-120b), +5.4
  [+3.0, +8.2] (Qwen3-32B), +6.4 [+3.7, +9.6] (Qwen3-8B); more accurate and cheaper for every model. Mechanism (seen seeds): plans the count
  check accepts and the critics reject were 0 of 41 right, a misreading that leaves exactly one solution.
- P2 so far: our cheap critic-checked candidate before LLM-Modulo beats LLM-Modulo alone for gpt-oss-20b (+3.3 [+1.6, +5.3]) and gpt-oss-120b
  (+1.2 [+0.1, +2.6]), the two models LLM-Modulo used to beat us on. Qwen3 cells pending.

## 2026-11-18 09:2x UTC — PREREG_CRIT verdict: the trip loss to LLM-Modulo is closed for every model

- P2, fresh seeds 34–36: gpt-oss-120b's quick plan accepted when LLM-Modulo's critics pass it, else the main model's LLM-Modulo run, beats
  LLM-Modulo alone for all four models: +3.3 [+1.6, +5.3] (gpt-oss-20b), +1.2 [+0.1, +2.6] (gpt-oss-120b), +16.9 [+11.7, +22.4] (Qwen3-32B),
  +24.2 [+18.5, +30.4] (Qwen3-8B), at equal or higher accuracy and fewer tokens. P1 (critics replace the count check in our ladder) held 4/4.
- The best fallback depends on the family: Qwen3 thinking (critic-checked ladder vs LLM-Modulo +22.1 / +29.1), gpt-oss LLM-Modulo (the ladder
  alone −0.9 / −7.6). The critic pass rate picks the same fallback without labels on seeds 20–22 (not registered).

## 2026-11-18 12:4x UTC — Knights and Knaves (new domain, PREREG_KK KK-3): the label-free estimate predicted a losing ladder before scoring

- 700 puzzles, seed 1, blind: the runner hides accuracy and the prediction reads only counts, answers and tokens. Qwen3-32B: predicted
  accuracy term −7.9, measured −9.0 (ladder 89.6% vs thinking 98.6%, ΔU −8.3 [−10.7, −6.0]); gpt-oss-120b: predicted +1.4, measured +0.4
  (99.0% vs 98.6% at 0.6k instead of 3.6k tokens, ΔU +1.9 [+0.7, +3.2]). Trusting the check (rule A) would have predicted +11.1 for
  Qwen3-32B. The ladder itself loses where thinking is at the ceiling and the quick translation misreads the knave rule (72 of 645 one-solution
  programs wrong). Qwen3-8B and gpt-oss-20b (KK-1/KK-2) pending.

## 2026-11-18 13:3x UTC — Knights and Knaves KK-1/KK-2: thinking is at the ceiling, the ladder loses, and the label-free estimate is optimistic

- Qwen3-8B: ladder 87.6% vs thinking 99.3%, ΔU −11.3 [−13.9, −8.9]; gpt-oss-20b: 96.6% vs 99.7% at 0.8k vs 4.2k tokens, ΔU −1.5
  [−2.9, −0.1]. With Qwen3-32B (−8.3) and gpt-oss-120b (+1.9), the method pays on K&K (≤ 8 inhabitants) only where the quick translation is
  as precise as near-perfect thinking. The decomposition's condition (p > q on accepted items) predicted this: q ≈ 0.99.
- Blind estimates: −9.1 vs −11.7 and +0.1 vs −3.1 (both outside the registered 2.0); over the four K&K cells the hybrid is optimistic by
  +1.0 to +3.2, most where the third model answers few items (trusting the accepted answer there). It still beat rule A by 6–24 points and
  got the sign of every clear result. Harder puzzles (10/12 inhabitants, KK-4) are running.

## 2026-11-18 13:3x UTC — Knights and Knaves closed (PREREG_KK): no room above thinking; the label-free estimate warns in advance

- Six blind cells (four models at ≤ 8 inhabitants, two at 10/12): thinking 95–100% everywhere, ladders 84–99%; the ladder wins only for
  gpt-oss-120b at ≤ 8 (+1.9 [+0.7, +3.2]) and loses for Qwen3-8B (−11.3), Qwen3-32B (−8.3, −9.6) and gpt-oss-20b (−1.5).
- The label-free estimate, logged before scoring each time: mean error 1.8 (1.1 / 1.0 / 2.6 / 3.2 / 0.0 / 3.0), optimistic in 5 of 6,
  right sign wherever the result is clear. Trusting the check alone would have predicted a gain in all six (+2 to +20). A calibrated variant
  fixed K&K but failed on trips (selective coverage), so the registered hybrid stays.
- Reading: a new domain with a perfect structural check still gives no gain when thinking already solves it; the estimate tells this from
  unlabeled runs, which is what the rule is for.

## 2026-11-18 22:4x UTC — Futoshiki (PREREG_FUTO): on an untouched domain where thinking fails, the ladder gains +35 / +40 and the blind estimate is within 2.3 / 0.4

- 300 new puzzles (5×5, 7×7, 9×9), seed 1. gpt-oss-20b: ladder 67.0% vs thinking 23.0%, ΔU +35.1 [+28.1, +42.0]; gpt-oss-120b: 77.0% vs
  35.7%, +39.6 [+33.4, +45.8]. Gains grow with size where thinking collapses (9×9: 39 vs 1, 68 vs 15). The thinking translation does the
  work (one solution on 38–89% of puzzles, nearly always right); quick translations misread the picture.
- Label-free estimate, logged before scoring: +46.3 vs measured +44.0, +41.7 vs +41.3. With Knights and Knaves (thinking at the ceiling,
  estimate predicting losses), the rule now holds on two untouched domains, one on each side.
- Caveat: thinking hits the 30k-token cap on many puzzles (medium effort 6–81% by size); the cap was fixed in the pre-registration and the
  better of two effort settings was used.

## 2026-11-19 04:0x UTC — Futoshiki, Qwen3-32B (PREREG_FUTO F-4): small accuracy gain, no utility gain; the blind estimate within 3.0

- Thinking 3.7%, ladder 15.0% (all of the gain at 5×5), ΔU +0.8 [−3.5, +5.4]: the thinking translation reaches one solution on only 44 / 6 / 0
  of 100 at 5 / 7 / 9 (gpt-oss-20b 89 / 68 / 38), and the failed attempts cost +21k tokens per puzzle. Estimate +14.3 vs measured +11.3.
- Across the three Futoshiki cells and six K&K cells, the blind estimate's errors are 2.3, 0.4, 3.0 and 1.1, 1.0, 2.6, 3.2, 0.0, 3.0
  (mean 1.8); it got the direction of every result whose interval excludes 0.

## 2026-11-19 06:1x UTC — Futoshiki: the ladder beats program-of-thought by +38 / +37 (PREREG_FUTO F-5); self-configuring ladder registered (PREREG_M0)

- Program-of-thought (the model writes the whole solver, PAL / PoT): 19.0% / 33.7% vs the ladder's 67.0% / 77.0% (gpt-oss-20b / 120b);
  most of its failures are programs that search a misread picture and print "No solution found". A first run was invalid (harness:
  untagged answer grids run as code, unstored output); the rerun counts failure types before reading the score.
- PREREG_M0: deploy the ladder only when the label-free estimate from 30% unlabeled items is positive. Offline over 22 stored cells:
  +6.50 utility vs always-ladder +5.28 (oracle +6.75); it avoids the Qwen3 K&K losses and keeps every large win. Prospective cells running.

## 2026-11-19 16:1x UTC — PREREG_TYPED: on templated optimization problems the model should write the data, not the model; MAMO's TSP labels are subtour solutions

- Typed translation (the model names the template and writes the graph as JSON; a fixed solver solves) against the same model's own program,
  MAMO ComplexLP, 3 seeds: max flow +49.4 [+38.3, +60.5] (Qwen3-8B, 86.4% vs 37.0% against the exact max flow) and +40.7 [+28.4, +53.1]
  (gpt-oss-20b). The models read the capacities right; their LPs count flow cycling back through the source.
- 38 of 39 MAMO ComplexLP TSP labels equal the minimum cycle cover, not the best tour: the labels were made without subtour elimination,
  and the models' own programs make the same omission (they match the label 46–65% of the time, the optimal tour 37–48%). Accuracies
  reported on these problems, ours included, reward the bug. A typed tour solver returns the optimal tour.
- This is the puzzle finding again on computation: the shared errors come from the modelling step, which a verified solver removes.

## 2026-11-19 16:3x UTC — PREREG_TYPED baselines: on max flow typed translation (86–88%) beats every stored method, including STORM (75.9% at 13.9k tokens) and ORLM (19.5%)

- Same 29 max-flow problems × 3 seeds against the exact answer: gpt-oss-20b thinking with the API fact 74.7%, Qwen3.6 thinking 72.4% at
  41.7k tokens, the models' thinking programs 49–53%, quick programs 34–59%. Typed translation uses 0.5–0.6k tokens. TSP has no independent
  reference (labels are cycle covers); table in PREREG_TYPED.

## 2026-11-19 17:1x UTC — Typed translation vs related-work baselines (PREREG_TYPED addenda B, C)
On MAMO ComplexLP's two graph templates (31 max flow, 40 TSP; 3 seeds), scored on SIRL's independently corrected labels, typed
translation (model writes {type, edges, source, sink}; a fixed solver does the modelling) beats Self-Debug, OptiMUS-style staging,
Chain-of-Experts, LLMOPT's five elements and a few-shot worked program, for both Qwen3-8B and gpt-oss-20b, every paired CI above 0 on max
flow (closest: gpt-oss-20b few-shot +12.9 [+5.4, +20.4]), at the lowest token cost. The published SIRL-7B (RL with solver feedback) gets
48.4% on max flow and 4.2% on TSP: its programs omit subtour elimination, reproducing the MAMO label bug. Baseline prompts carry the same
OR-Tools API card our arms had (without it, Qwen3-8B baselines crashed on API misuse). Limits: two templates, one dataset; template
recognition is by the model's own type field, and "other" falls back to the cascade.

## 2026-11-19 17:43 UTC — Typed translation on a third template (PREREG_TYPED addendum D)
Facility location (29 labelled problems, 3 seeds): typed translation 93.1% for both models; vs own program +11.5 [+5.7, +18.4] for
Qwen3-8B (holds) but +6.9 for gpt-oss-20b (fails the registered +10), and gpt-oss-20b's Self-Debug reaches 94.3%. The gain tracks whether
the model already models the template right. A larger type menu (3 types) costs nothing on the graph templates. Scoring note: the project
tolerance is 1e-3 relative; SCIP's default MIP gap misses 1e-6 on large objectives (facility own-program accuracy 64% at 1e-6 vs 82% at
1e-3); graph results are identical under both.

## 2026-11-19 19:00 UTC — Typed menu as the router on all of MAMO (PREREG_TYPED addendum E)
The model's own type field routes each problem: max flow / TSP / facility location to a fixed solver, anything else to the model's own
program. ComplexLP (corrected labels): Qwen3-8B 56.6% → 76.5% (+19.9 [+16.1, +23.7]), gpt-oss-20b 64.5% → 82.8% (+18.2); EasyLP
unchanged (gpt-oss-20b types no EasyLP problem). Qwen3-8B mis-types the supply-redistribution template as max flow (−5.8 on ComplexLP's
other problems); a label-free validity check of the typed data removes that loss (post hoc; prospective test next). Against our strongest
earlier arm for gpt-oss-20b (retrieved own programs, 79.1%), the pipeline adds +5.1 [+3.0, +7.5].

## 2026-11-19 19:28 UTC — Typed translation with a grounding check, prospective (PREREG_TYPED addenda F, G)
On five held-out sets (NL4OPT + IndustryOR, OptMATH, OptiBench, BWOR, LogiOR; 1,224 problems), Qwen3-8B invents graphs for non-graph
problems (an investment knapsack as max flow), consistently across seeds, so a validity check and two-reading agreement do not stop it. A
grounding check (every label and number of the typed data must be in the question) fixes it: on fresh readings (seeds 4–6) the pipeline
never loses pooled (Qwen3-8B +0.6 [+0.2, +1.0], gpt-oss-20b +0.5 [+0.2, +0.8]), routed rows are right 37 vs 15 and 34 vs 15, and MAMO
ComplexLP keeps +22.7 / +18.7. One set fails: Qwen3-8B OptiBench (15 routed, typed 1 vs own 4; 9 rows are a duplicated problem and a
label-0 problem both arms miss; 3 are small integer programs read as max flow).

## 2026-11-19 19:38 UTC — Grounded typed translation on unseen problems (PREREG_TYPED addendum H)
93 OptMATH problems never run before (SIRL's 193-problem release minus our 100), 3 seeds, check and scorer frozen before the run:
pipeline − own program +2.9 [+0.7, +5.4] (Qwen3-8B) and +3.2 [+1.4, +5.4] (gpt-oss-20b); routed rows right 12 vs 4 and 12 vs 3. The
grounding check is adopted; the word-problem method is typed menu → validity + grounding check → fixed solver, else the model's program.

## 2026-11-20 13:25 UTC — Course metric for the word-problem method: typed translation pays only on the templates; on held-out sets the gain is the existing peer cascade's (poc/analyze_frontier.py)
Utility = 100·right − rate·ktok from stored rows, paired by (problem, seed), 3 seeds, at rates 0.25 / 0.5 / 1 / 2 and three cost views
(output tokens; tokens × active parameters / 8B; output + 0.25 × estimated input). Full method = typed menu → valid + grounded reading
to the fixed solver, else the peer cascade (own program kept when the other model's program prints the same value, else thinking).
- **MAMO ComplexLP (labelled by SIRL's correction):** full method − cascade +21.0 [+17.6, +24.4] (Qwen3-8B), +16.2 [+13.0, +19.3]
  (gpt-oss-20b) at rate 0.5; same sign at every rate and cost view.
- **Held-out sets pooled (NL4OPT + IndustryOR, OptMATH, OptiBench, BWOR, LogIOR; 3,672 rows):** full method − cascade −0.3 [−0.6, +0.0]
  (Qwen3-8B), +0.3 [+0.1, +0.6] (gpt-oss-20b). Only 114 / 50 rows reach a fixed solver; the typed call's tokens are paid on every row.
  Full method − thinking +5.9 [+4.9, +6.8] / +2.1 [+1.3, +2.9], − own program +10.1 / +6.0: that gain is the cascade's (XPEER, 10-31),
  not typed translation's. Per set, the typed step costs Qwen3-8B utility against the cascade on MAMO EasyLP (−0.3), x3 (−0.6),
  OptiBench (−0.2), BWOR (−3.7 [−6.4, −1.7]).
- **Unseen OptMATH (addendum H) in utility:** typed → own − own +2.3 [−0.2, +4.9] for Qwen3-8B (the +2.9-point accuracy gain does not
  clear zero once the typed call's 1.1k extra tokens are paid; 54 of its 279 typed replies hit the 4k cap), +3.2 [+1.4, +5.3] gpt-oss-20b.
- **Fragile verdicts** (sign flips across rates): Qwen3-8B OptMATH typed → own − own; gpt-oss-20b x3 and OptiBench full − cascade.
- **Template problems vs related-work baselines** (300 problem × seed rows): full method 95.0% / 94.3% vs the best baseline (few-shot)
  23.0% (Qwen3-8B) and 85.7% (gpt-oss-20b); every utility difference > 0 at every rate and view. **But Qwen3-8B's five baselines
  (9–23%) score far below its own plain program on the same problems (50.7%)**: before this comparison is reported, the baselines'
  failures must be audited (CRITIQUE PLAN P2); the plain-program baseline, not the published methods, is the meaningful bar there.
- **Addendum (13:26 UTC): the own-program arm carries an uncounted aid.** formx (run_form.py) puts into each prompt a program for the most
  similar other problem of the same benchmark, from a pool built by running five models twice over the whole benchmark; the pool's tokens
  are in no arm's cost and the related-work baselines never had it. Without it (`--nopool`: mipf / freef programs), Qwen3-8B's own
  program on the template problems falls from 50.7% to 9.3% — the same range as its five related-work baselines (9–23%), so those
  baseline numbers are not a harness artefact; the gap to the plain program was the pool. Verdicts that survive without the pool:
  full method − cascade on MAMO ComplexLP +29.2 [+25.3, +32.8] (Qwen3-8B) / +14.4 [+11.5, +17.4] (gpt-oss-20b); held-out pooled
  full − cascade −0.4 [−0.7, −0.1] (Qwen3-8B), cascade − thinking still positive (full − thinking +3.6 [+2.8, +4.4]). Every earlier
  word-problem table whose own program or cascade used formx (XPEER 79.8% on MAMO, HO) must state the pool or be re-read without it.

## 2026-11-20 14:34 UTC — Word-problem claim list with one Holm correction and problem-clustered intervals (poc/analyze_claims.py)
Utility at rate 0.5, pool-free own programs, one-sided, problems resampled with their three seeds (the earlier word-problem intervals
resampled problem × seed rows as if the three seeds were independent, which narrows them; the clustered intervals are 1.2–1.5× wider).
- W1 full − cascade on MAMO ComplexLP: +29.2 [+23.9, +34.5] (Qwen3-8B), +14.4 [+10.4, +18.5] (gpt-oss-20b): hold after Holm.
- W2 full − thinking on the five held-out sets pooled: +3.6 [+2.7, +4.6], +0.8 [+0.2, +1.4]: hold (the gpt-oss-20b margin is small).
- W4 typed → own − own on the 93 unseen OptMATH problems: Qwen3-8B +2.3 [−1.3, +6.7], **not shown** (Holm p 0.12); gpt-oss-20b
  +3.2 [+0.3, +7.1], holds (Holm p 0.03). Addendum H's accuracy verdict for Qwen3-8B does not survive utility with clustered intervals.
- W3 (full − official LLMOPT-14B per held-out set) enters when its three seeds finish.
- OptiMUS official code is not run: its main.py takes dataset-provided parameter values and RAG labels, writes gurobipy code and calls
  gpt-4o, so on our sets the parameter step would be ours; the OptiMUS-style arm stays labelled as a reimplementation.

## 2026-11-20 15:34 UTC — Audit of the reimplemented word-problem baselines (CRITIQUE PLAN P2): their failures are the models'
Every wrong row of the five reimplemented baselines (Self-Debug, OptiMUS-style, LLMOPT-style five elements, Chain-of-Experts, few-shot;
with the API card; template problems, 3 seeds, both models) classified from its last round:
- gpt-oss-20b: 79–98% of wrong rows ran and printed a wrong value (modelling); the rest crash on OR-Tools API misuse despite the card
  (five elements: 42 of 134, e.g. `SetMinimisation`, `Objective.GetCoeffs`). One or two rows per arm print a number our reader missed.
- Qwen3-8B: 46–98% ran with a wrong value; crashes are API misuse (`IntVar()` without a name, wrong `SetMinimization` call) and dict
  key errors in its own data tables; 5–8% print nothing (programs that end without the print or time out).
- No harness artefact found beyond those already fixed (card, tolerance, SIRL parsing). The five-element arm is a reimplementation in
  pywraplp, not LLMOPT's Pyomo pipeline; the official LLMOPT checkpoint with its own prompts (registration I) is the fair comparison.
- M0 Futoshiki Qwen3-8B cell (Slurm 1504263) is lost: the job hit the 24 h limit before its cleanup and the staged rows were no longer
  on the node; puzzles are closed (user 11-19), so it is not rerun. M0 stays judged on two prospective cells (one right, one wrong).
- **Addendum (16:36 UTC): LLMOPT's first run is discarded (our sandbox, not the method).** Seed 1 (2,013 rows) showed crashes from my
  HiGHS-only solver shim: HiGHS rejects nonlinear objectives (98 OptiBench rows, `DegreeError`) and the appsi interface raises on
  infeasible or unbounded models where glpk returns a status the code checks (15 NL4OPT, 14 IndustryOR rows). The sandbox now has the
  real conda-forge binaries (scip, ipopt, glpsol, cbc), and SCIP serves any solver it lacks; all three seeds were restarted. The seed-1
  rows are kept as `_highsshim` files and are not used.

## 2026-11-20 21:00 UTC — The full word-problem method against the official LLMOPT-14B checkpoint (PREREG_TYPED baseline registration I)
Nine of ten held-out set × model cells hold for the full method after Holm (16 claims); Qwen3-8B loses on OptiBench by −5.0
[−7.5, −2.4] utility, on linear problems (LLMOPT 81.9% at 2.4k tokens vs 76.7% at 6.3k; the Qwen3-8B quick program alone is 47.3%,
so the cascade relies on thinking). LLMOPT's OptiBench accuracy (66.1%) matches its model card (66.4%). On the 93 unseen OptMATH
problems LLMOPT gets 15.4%; with 16 claims the typed-translation gain there (W4) no longer holds for either model (gpt-oss-20b Holm p
0.06). Table and prediction check in PREREG_TYPED.

## 2026-11-20 21:39 UTC — Related work narrows typed translation's novelty (BIND, COLM 2026); no further S4 experiment
BIND's two-phase template evaluation (binder → instance JSON → deterministic template solver) is our typed translation's mechanism and
predates it; template libraries (COMPASS, AlphaOpt) and tool induction (LATM, CRAFT, TroVE, ReGAL) cover inducing types automatically.
What stays ours: type choice from a menu with a validity + grounding check and a cascade fallback, on public benchmarks, and the
observation that on small MAMO graphs the models bind right and model wrong (the reverse of BIND's large-instance binding limit). BIND
is not runnable here (oracle instance data; binder not released). Details in PREREG_TYPED.

## 2026-11-20 23:58 UTC — The full method with the recipe's repair turn (PREREG_TYPED addendum J): the OptiBench loss to LLMOPT closes to inconclusive
W3 scored the word-problem method without HO7's one cheap repair turn. With it (registered before the run): Qwen3-8B on OptiBench −2.1
[−4.5, +0.4] against LLMOPT-14B (was −5.0 [−7.5, −2.4]); the repair adds +1.8 [+1.4, +2.4] (Qwen3-8B) and +0.3 [+0.1, +0.5] (gpt-oss-20b)
utility on the held-out pool. Every other held-out cell stays ahead of LLMOPT. The method in the report is typed menu (valid + grounded)
→ own program → one repair on a visible failure → peer agreement → thinking.

## 2026-11-21 00:42 UTC — On expert-audited labels the OptiBench comparison with LLMOPT turns against us
With OR_CLEAN=1 (the audited subsets of MAMO, OptiBench, NL4OPT): Qwen3-8B (full method with repair) − LLMOPT on OptiBench −3.9 [−6.8,
−1.1], a loss; gpt-oss-20b +1.7 [−1.2, +4.7], inconclusive. The other claims keep their sign (Qwen3-8B NL4OPT + IndustryOR falls to Holm p
0.053). The report gives both label sets. Details in PREREG_TYPED.

## 2026-11-21 06:40 UTC — SQL specialists of 7B are ahead of the SQL pipeline (published numbers)
Arctic-Text2SQL-R1-7B reports BIRD dev 68.9% and Spider test 88.8% with greedy decoding; our best Qwen3-8B pipeline is 62.2% / 81.2%.
The report's SQL claim (cascade − default of the same model) stands; it adds that fine-tuned specialists lead by about 7 points, as
LLMOPT-14B does on clean OptiBench. Not re-run (PREREG_FINAL note).

## 2026-11-21 07:41 UTC — PREREG_SPEC: a cross-family check with escalation adds +11 utility on top of LLMOPT-14B (gpt-oss-20b as checker), on raw and audited labels
LLMOPT's answer kept when gpt-oss-20b's quick program agrees, else gpt-oss-20b thinking: 70.6% at 6.2k tokens vs LLMOPT alone 58.2% at
4.0k (+11.3 [+9.5, +13.1]; audited +11.0), positive on every held-out set and cost view. It ties gpt-oss-20b's own full method (+0.0),
so the specialist adds nothing as a first step. With Qwen3-8B as checker there is no gain (−0.2; OptiBench −5.7 / −8.1). Report: the
method is complementary to a specialist when its checker / escalation model is at least as strong; for an 8B general model the
specialist alone is the better choice on OptiBench.

## 2026-11-21 08:58 UTC — PREREG_SPEC SQL: check-and-escalate hurts the SQL specialist (−7.7 / −8.2); Arctic-Text2SQL-R1-7B alone beats our pipeline by +9.8
On Spider test Arctic gets 86.7% at 0.54k tokens; keeping its query only when a general model's quick query agrees, else the general
model's default, drops it to 79.3% / 78.6%; our Qwen3-8B cascade is 76.9%. Together with the word-problem half: the check helps a
specialist only when the escalation model is stronger than the specialist on that distribution. Report: for SQL, use the specialist.

## 2026-11-21 09:46 UTC — PREREG_ESCT: retrying a visibly failed think adds +7.3 (Qwen3-8B, hand-off to gpt-oss-20b) and +3.9 (gpt-oss-20b, own retry); the OptiBench loss to LLMOPT is gone
Two thirds of Qwen3-8B's failed escalation thinks crashed or printed nothing, and the measured method answered them with nothing. With
one retry — the other family's think for Qwen3-8B, its own for gpt-oss-20b — the held-out pool rises 62.4 → 70.1% and 69.0 → 73.2% at
+0.9k / +0.6k tokens; all four registered tests hold on raw and audited labels (hand-off beats self-retry for the weaker model by +4.2,
self-retry beats hand-off for the stronger by +1.8). Against LLMOPT-14B the Qwen3-8B method is now ahead on raw OptiBench (+5.5) and
inconclusive on audited (+2.4 [−0.3, +5.1]); gpt-oss-20b is ahead everywhere. The report's method gains this last step.

## 2026-11-22 06:1x UTC — SOL-1 (exploratory headroom, no claim): small-case brute force + a fixed structure guesser solves 3 of 120 Project Euler problems, 1 that thinking misses; dropped
- **Why.** The math-computation hard band fails because the model lacks the algorithm (Project Euler: Qwen3-8B thinking-with-code 19 of
  120). Idea: the model writes only brute(n) for the main size parameter, a fixed guesser (polynomial, constant-coefficient linear
  recurrence, P-recursive; ≥ 3 held-out values) fits the values and extrapolates to the asked size. Prior work: ALGO (NeurIPS 2023; brute
  force only as a verifier), recurrence guessing (Kauers; 2202.07966), symbolic regression for sequences (2201.04600). Rule fixed before
  scoring: ≥ 10 problems of headroom → register.
- **Result** (poc/run_compute.py mode brutef, poc/analyze_sol1.py; 120 PECC problems, 3 seeds, no thinking): Qwen3-8B / gpt-oss-20b give
  ≥ 8 integer values on 209 / 225 of 356 / 360 rows and a structure fits 77 / 64, but only 1 / 8 accepted rows are right (7% / 22%
  precise); problems right in any seed 3 / 3 (pe97, pe120, pe27 / pe11), one of which thinking misses. Fits are mostly to wrong brute
  forces (the statement's own small cases fail on 212 / 61 rows) or to the wrong parameter.
- **OEIS ceiling** (offline, true terms): fitting the first 10–12 listed terms predicts the rest for 0 of 240 hard sequences thinking
  fails (median 9 known terms; search-type sequences) and 6–7 of 86 easy ones.
- **Decision:** SOL-1 dropped (headroom 1, bar 10). The hard band is not sequence-structured; it needs number-theoretic algorithms
  (sums of arithmetic functions, sieves), which no fixed guesser supplies.

## 2026-11-22 09:2x UTC — Project Euler: why Qwen3-8B's thinking-with-code fails (120 problems, seed 1, 14k budget; stored rows, no run)
- **Why.** SOL-1 failed at its first test; before proposing another method for the math-computation hard band, read what the failures are.
- **Census of the 101 wrong rows** (results/x44/euler_q8bL_thinkpb_s1.jsonl, largest cut): a program that runs and prints a wrong value 36
  (5 within 1%, 15 within 10×, 16 far); no value printed 32; time or memory limit 23; crash 10. Right at any of the four budgets: 23 of
  120 (largest budget alone 19).
- **Harness defect found (baseline side):** after a budget cut the answer often ends with a code block holding only the claimed output
  (e.g. `1587000`), and `last_block` takes that block as the program, so it prints nothing: 13–28 of 120 rows per budget. The claimed
  number equals the gold on 1 row (pe112 at 2k), so the undercount of thinking from this is about 1 problem; the program in the earlier
  block was not stored, so its value is unknown. The idea-44 closure ("the checked ladder ties thinking") stands with this caveat.
- **Reading.** The hard band fails on modelling (36) and on producing a running program at all (42 incl. the 23 too slow); the checks we
  have (statement's small cases, brute force) were already measured as a tie (idea 44, E3b). No method candidate follows from this census
  that is new against ALGO / CodeT / Self-Debug; math computation proper stays the report's stated limitation (LOOP §1b S10).

## 2026-11-22 10:5x UTC — PREREG_ADJ: showing the thinker the two disagreeing programs adds +1.6 for Qwen3-8B (both label sets), not shown for gpt-oss-20b; PREREG_FRESH: the final method beats LLMOPT-14B on 300 fresh problems by +24.5 / +32.0
- **ADJ** (escalation with evidence, Mixture-of-Agents-style; held-out pool): Qwen3-8B 70.1 → 71.3% at fewer tokens (7.50k → 6.68k),
  +1.65 [+0.61, +2.62] raw, +1.42 [+0.35, +2.54] audited, holds; gpt-oss-20b +0.70 [−0.34, +1.69], not shown (its adjudicating thinks
  are 1.6k tokens longer). Adopted for Qwen3-8B only.
- **FRESH** (confirmation on 300 OptMATH-Train problems after the training items; no decision used them): Qwen3-8B full method 76.7% @
  6.9k vs LLMOPT 51.2% @ 5.1k, +24.5 [+20.1, +28.9]; gpt-oss-20b 82.6% @ 3.7k, +32.0 [+27.8, +36.1]; both hold (Holm). Caveat: synthetic,
  unaudited, OptMATH-style, where LLMOPT is weak; the OptiBench comparison stays qualified (chosen after three looks).

## 2026-11-22 12:4x UTC — Tool calls (PREREG_SPEC addendum TC): the final method (88.3%) is ahead of the published specialist ToolACE-2-8B (85.0%) on our 3,482 BFCL single-turn items; checking ToolACE's calls with Qwen3-8B adds nothing
- ToolACE-2-8B, its native prompt format (= our items'), greedy: 85.0% at 35 tokens; live 79.7% reproduces its published 77.4.
- TC2-AB 88.3% at 0.48k: ahead by about 3 utility points (unpaired). On BFCL multi-turn EnvScaler-8B remains ahead of our method (+5.4,
  11-07). Check + escalation on top of ToolACE: 85.1 / 84.6 / 85.2%, no gain, since Qwen3-8B's think (83%) is the weaker model.

## 2026-11-22 12:4x UTC — Report-level standing per domain, final methods against their strongest baselines (descriptive; committed scripts)
| domain | final method | strongest baseline | standing |
|---|---|---|---|
| Word problems, held-out pool (5 sets) | Qwen3-8B 71.3% @ 6.7k (audited 76.9%); gpt-oss-20b 73.2% @ 3.8k (79.3%) | thinking 60.6% / 67.6% | +11.2 / +5.0 utility (raw), +11.7 / +5.1 (audited) |
| Word problems, per set vs LLMOPT-14B | both models | official LLMOPT-14B | ahead on all 10 set × model cells, raw and audited; Qwen3-8B audited OptiBench +4.3 [+1.6, +7.1], a number chosen after four looks |
| Word problems, fresh (PREREG_FRESH) | 76.7% / 82.6% | LLMOPT-14B 51.2% | +24.5 / +32.0, registered, holds |
| SQL (PREREG_SPEC) | Qwen3-8B cascade | Arctic-Text2SQL-R1-7B alone | behind: −9.8 Spider test, −5.9 BIRD; recommend the specialist |
| Tool calls, single-turn | TC2-AB 88.3% @ 0.48k | ToolACE-2-8B 85.0% | ahead by about 3 (unpaired) |
| Tool calls, multi-turn | MT-SO | EnvScaler-8B | behind by 5.4; per-turn selection on top of EnvScaler also fails (MT-FCS, 11-07: its thinking turn is right on 180 of the 229 disagreeing sets, so the verifier's 77% pick rate loses) |
| Futoshiki (large room) | ladder | thinking / program-of-thought | +35 / +38 (gpt-oss) |
| Math computation (OEIS, Project Euler) | check + escalate | thinking | +1 to +2 on OEIS, tie on Project Euler: stated limitation |
- Scripts: poc/analyze_final_wp.py (rows 1–2), analyze_fresh.py, analyze_spec_sql.py, PREREG_SPEC TC (grade_tc.py), PREREG_MT, analyze_futo_*.
- Reading: the method wins where a free check exists and the escalation model is at least as strong as the specialist (word problems,
  single-turn calls, Futoshiki); it loses to trained specialists where they are stronger than the whole cascade (SQL, multi-turn calls).

## 2026-11-22 14:3x UTC — Fresh-set ablation (PREREG_FRESH rows, exploratory): the retry and repair steps replicate; the typed menu hurts Qwen3-8B on fresh problems
- Per recipe step on the 300 fresh problems × 3 seeds (utility at 0.5, clustered by problem):
  - final − thinking: Qwen3-8B +19.3 [+15.8, +22.7] (76.7% vs 57.8%); gpt-oss-20b +4.7 [+2.9, +6.5] (82.6% vs 77.4%).
  - retry after a failed think: +9.4 [+7.1, +11.7] / +2.3 [+1.3, +3.3]; repair turn (Qwen3-8B): +2.7 [+1.6, +4.0].
  - **typed menu: Qwen3-8B −2.4 [−4.1, −0.8]**; gpt-oss-20b +0.2 [−0.9, +1.5]. Qwen3-8B routes 70 of 900 problem-seeds (39 as max
    flow) and the fixed solver is right on 29 where the cascade would be right on 51: it still reads non-template problems as
    templates. gpt-oss-20b routes 40, right on 34 vs 32.
- Reading: the typed menu's gains came from MAMO's templates (where it was designed) and do not carry to fresh problems for the weaker
  model; the report should present it as template-bound (as S4 already said) and Qwen3-8B's final method is better without it here.

## 2026-11-22 19:40 UTC — PREREG_VOI (24-hour task: one method across all math-computation sets): label-free value-of-information acquisition wins on word problems, ties on Project Euler dev, loses on fresh Project Euler; the cause is posterior overconfidence where right answers are rare
- **Method** (poc/voi.py): a latent-class model of every stored answer source (cheap programs, text, thinking, brute force, a second
  and third family, a math specialist), fitted by EM without labels, with shared-mistake (Ewens) and token-length terms; a two-step
  value-of-information policy chooses which source to query next and when to stop. No hand threshold; λ = 0.5 per ktok.
- **Claim sets** (problem-clustered bootstrap, utility): word problems +2.1 over our cascade, +2.2 over self-consistency, +2.2 over a
  FrugalGPT-style ladder fitted with labels (wins); Project Euler dev +1.1 [−3.7, +6.0] over the best single sample (gpt-oss-120b
  think-then-program), +2.3 over self-consistency; fresh Project Euler 943–992 −5.8 [−7.4, −4.5] vs the best single sample, +4.2 over
  self-consistency. Development: MATH+AIME tie (saturated: 98.9% some sample right), OEIS tie (selection-limited: some sample right on
  44%, no label-free signal picks it — agreement, own brute force, reviewer likelihood AUROC 0.53).
- **Mechanism of the losses** (poc/voi_calib.py): the model passes its own label-free check (predicted ≈ realized posterior change) but
  over-states P(returned answer right) where right answers are rare (fresh Euler, gpt-oss-120b think: predicted gain 16.2, realized with
  labels 3.0); five model changes (token-aware costs, semi-supervised fit, brute checks, reviewer score, within-source overdispersion)
  did not remove it; it is the identifiability limit of agreement on hard sets.
- **MathConstruct** (descriptive): the own-verify ladder beats thinking for all three families (+1.1 / +7.8 / +3.8), in proportion to
  verify()'s precision (27% / 67% / 81%).
- **Fresh confirmation of the one win fails** (amendment 8, 300 fresh OptMATH-Train problems): VOI − our cascade −2.06 [−4.27, +0.12],
  − SC@3 −0.28, − label-fitted ladder −0.09. So across all fresh data VOI does not beat the strongest simple baseline; its robust
  result is beating self-consistency on four of five claim and development sets with stored seeds (ties it on fresh word problems).
- Record: docs/prereg/PREREG_VOI.md (registration and eight amendments, each committed before the set it concerns was scored).

## 2026-11-23 10:18 UTC — PREREG_DIFF: asking for one term where programs disagree beats the best single source on OEIS; cross-family verification lifts MathConstruct accuracy
- OEIS (cheap programs of three families + gpt-oss-120b computing single terms where they disagree): utility +3.2 over the best single
  source, +4.2 over VOI, +2.4 over the plurality, all hold (Holm). Accuracy 36.2% vs plurality 32.2% at 8.1k tokens.
- MathConstruct: each candidate construction checked by the other samples' verify(), verifiers weighted by a label-free Dawid–Skene fit
  (gpt-oss verifiers pass 3–6% of wrong constructions, 84–90% of right ones): 46.3% with programs only (+13.8 over the best single
  source), 62.8% when the think-then-program answers are parsed in (+12.1 over the own-verify ladder) — accuracy only; in utility the
  cost of the pool keeps it level with the ladder (+3.3 [−2.5, +9.1], cost-limited pool chosen after seeing the data).
- Related work: S*, LLMCodeChoice, ExPairT-LLM, Agentic Verifier (code generation); here the separating question is a single term or
  another family's checker. Project Euler step running (gs15 GPU 7).

## 2026-11-23 11:42 UTC — Second 24-hour window (PREREG_DIFF), interim: where separating questions pay and where they do not
| set | method | result |
|---|---|---|
| OEIS | one term from the definition where cheap programs disagree (gpt-oss-120b referee) | **+3.9 utility over the best single source** (v2, most-informative term); +3.2 (v1) |
| MathConstruct | other samples' verify() as checkers, Dawid–Skene weights | 46.3% (+13.8 over best single program); 62.8% with parsed think answers vs ladder 50.7% — accuracy only, utility level |
| Project Euler | statement checks filter a pool incl. think-then-solve() programs | accuracy +5.8 on dev, utility −10.3 vs one strong think sample |
| word problems | the other family writes the solution checker | no gain (+0.3) / worse (−1.9): a checker's false alarms follow its own reading, not its family |
| AIME (descriptive) | referee between the two most common answers | 53 / 60 vs plurality 50, best single 47 |
Pattern: a separating question pays where cheap candidates are diverse and a referee question is easy (one OEIS term); where the right
answer needs an expensive sample anyway (Project Euler), any pool pays for samples that a single strong sample does not need.

## 2026-11-23 13:07 UTC — The OEIS method replicates on fresh sequences (PREREG_DIFF OEIS-F)
On 309 OEIS sequences added after all models' training data (A389000–A391999), asking gpt-oss-120b for the single most informative term
where three families' cheap programs disagree beats the best single source by +5.3 [+1.8, +8.9] and the plurality by +2.1 [+0.2, +4.3]
utility (Holm holds). 53.1% right at 8.1k tokens; some sample is right on 55.0%, so DIFF recovers most of the selection headroom.

## 2026-11-23 16:05 UTC — MathConstruct: one repair turn driven by the model's own verify() adds +8.3 utility over the own-verify ladder (PREREG_DIFF MC-R)
gpt-oss-120b, 121 problems × 3 seeds: 50.7% → 59.5% right at 3.2k → 4.2k tokens; repaired constructions that pass verify() are right 89%
of the time. Best MathConstruct result of the session (cross-verification and sequential buying were accurate but expensive).

## 2026-11-27 14:57 UTC — Window 11-26 18:17 → 11-27 18:17 (PREREG_DIFF): what holds, what failed, and one caution for every selection claim
| question | result (held-out / fresh seeds, clustered by problem) |
|---|---|
| MathConstruct recipe OWN-E (native tool + installed-solver sentence + submit with own check) | replicated on new seeds: +5.91 [+1.66, +10.84] utility over the previous recipe; +11.6 accuracy over the plain native tool at 0.7k fewer tokens |
| Project Euler: a brute-forced smaller instance chooses between disagreeing attempts | behind the S*-style judge and DeepConf tail confidence on two seed pairs; 47 of 63 disagreements are between two wrong attempts |
| Project Euler: DeepConf tail confidence as the selector | captures 0.63–0.67 of the two-attempt room for free, but does not beat PROV2 in utility (−0.87 [−3.34, +1.53]); PROV2 stays |
| MathConstruct: DeepConf selection | captures none of the room (0.00) |
| MathConstruct: a code-running judge between two attempts (S* / GenSelect form) | picks the right construction in 0.78 of 174 one-right pairs (OWN-E and OWN-EF attempts, five seed pairs); utility vs one attempt +2.24 / −1.70 (OWN-E), −0.02 [−1.56, +1.57] pooled over three OWN-EF pairs — break-even at our price; recipe stays one OWN-EF attempt |
| classical sequence guessing on brute-force tables (Euler, OEIS) | 3 of 170 Euler right; with perfect OEIS data 24 of 277 sequences guessable; dropped |
| training gpt-oss-20b on MathConstruct (own traces, 120B traces, RL with the checker's reward; problem-level held-out split) | no transfer: held-out accuracy 69.0–71.0% vs base 73.8% in every form; supervised forms make attempts 1.4–3.9k tokens shorter; the first RL update rule collapsed the model (length-only advantages in all-wrong groups) |
**Caution.** A free signal's pooled AUROC over all attempts (tokens 0.77–0.80 on three sets; MathConstruct confidence 0.83) mostly measures problem difficulty; between two attempts at the *same* problem the same signals score 0.47–0.62 (confidence 0.33 on MathConstruct, 0.70–0.79 on Euler). Only the within-pair rate predicts selection; it explains every gap between a signal's AUROC and its selection gain in this project.

## 2026-11-27 19:34 UTC — What is ours, against the closest recent work (novelty statement; numbers in PREREG_DIFF)
| method | closest recent work | the difference | standing |
|---|---|---|---|
| DIFF (OEIS) | S* 2502.14382, ExPairT-LLM 2511.10855, CodeT, Semantic Voting 2605.08680, ALGO | one question per round at the index that splits the candidate classes most (entropy of the split), answered by the referee from the natural-language definition — S* runs a knockout with a question per match, ExPairT asks about every pair of output clusters. **Correction (same day): the controlled ablation JUDGE / JUDGE-F (11-23: same pool, same index, same referee, values shown) ties DIFF (+0.51 original, +0.63 fresh, n.s.), so 'compute rather than choose' is not where the gain comes from; it comes from the query design (which term, and how few questions)** | same pool and referee: − S* +4.57 (Pareto), − ExPairT +13.29 (equal accuracy, ¼ tokens), − CodeT +2.04 on fresh OEIS; vs the native tool: tie (DIFF-T running) |
| OWN-E (MathConstruct) | MathConstraint 2605.08498, CP-SynC-XL 2605.12421, SATLM / Logic-LM, T1 2504.04718 | one sentence in the native tool description (no pipeline) changes behaviour even in attempts that never call the solver (less random search, fewer timeouts); the answer leaves as a session value (wrong-length failures halved) | +11.6 accuracy over the native tool at fewer tokens, replicated |
| OWN-EF (MathConstruct, 11-27 21:04) | the same + the benchmark's own format parser at submit (a harness fix) | | +4.74 / +3.39 / +3.33 utility over OWN-E on three seed pairs, pooled +3.82 [+1.80, +6.03]; 85.3% on the 121 published instances over four seeds at 4.6k tokens (paper's best reported model ≈ 60%); not shown for gpt-oss-20b (−1.46) |
| OWN-EF-GJ (MathConstruct, 11-28 04:23) | adaptive allocation (2608.03961, 2602.01070), S* / GenSelect judging, cascades | a second attempt only when the first used > 7,536 tokens (pooled difficulty signal, AUROC 0.82) and a code-running judge between the two (within-pair 0.78–0.80): each stage is the signal measured to discriminate at that level | prospective, τ fixed: +3.31 [+1.36, +5.51], +2.34 [+0.65, +4.20], +1.34 [−0.16, +3.01] over one OWN-EF attempt on three new seed pairs; **pooled +2.33 [+1.06, +3.73]** (GATE-JP3, 11-29); on MathConstraint the judge transfers as a selector but not in utility (three pairs pooled +0.59 [−0.14, +1.34]) and the gate signal does not transfer |
| PROV2 (Project Euler) | ThinC, TIDE-Bench; adaptive self-consistency, DeepConf | a free provenance flag (answer never printed by a tool run) as the rule for when to buy a second attempt | flag 92–96% precise over 5 seeds; majority-of-three accuracy at half the tokens; utility over one attempt not established |
| within-pair selection map (analysis) | DeepConf 2508.15260, self-certainty, GenSelect 2511.13027, S* | discrimination measured between two attempts at the same problem, not pooled across problems | pooled 0.77–0.83 vs within-pair 0.33–0.62; confidence selects Euler numbers (0.75), only a code-running judge selects constructions (0.76) |
| SKO (proof selection) | GenSelect, OPC judges | judge each proof alone, then knockout among the survivors | most accurate open-judge selector measured (48.3% vs o4-mini knockout 47%); GenSelect better value at our price |
| KIT-G (teammate, proof part) | Tally (verified counting DP in Lean) | kernel-only checking from the set condition (no native_decide), generated held-out families, model / hint / program-writing baselines measured | models reach only 10³; the boundary is set by measurement |
Claims stated as: DIFF — an information-maximising, one-question-per-round query design that beats recent selection methods at equal or lower cost (not the compute-vs-choose prompt, which ties); OWN-E — a measured interface finding; PROV2 — a free gate with replicated precision; within-pair — a methodological caution for selection results.

## 2026-11-28 15:10 UTC — MathConstraint (2605.08498): the construction recipe transfers to a second, recent benchmark; its answer interface carries, the gate does not (PREREG_DIFF MCST, MCST-C, MCST-A)
**Set.** 329 natural-language combinatorial CSP instances (39 types, 228 SAT / 101 UNSAT), solver-verified; the authors report gpt-oss-120b at 36.5% in their harness and gpt-5.5 at 66.9%. Nothing re-tuned from MathConstruct. gpt-oss-120b, medium, 38k tokens; utility 100·correct − 0.5·ktok, clustered by problem type.
| arm (official verifier; fixed verifier in brackets) | accuracy | tokens | utility vs ONE |
|---|---|---|---|
| authors' harness, tool-argument reader made robust (PAPER2) | 52.9% [60.2%] | 7.28k | ONE − PAPER2 **+30.6 [+21.8, +40.0]** |
| plain native tool, lenient reading (TIR2, seeds 1–2) | 70.7% [78.6%] | 3.69k | ONE − TIR2 **+11.1 [+5.2, +18.2]**; new seeds 3–4: **+13.0 [+7.9, +20.7]** |
| OWN-EF without the self-check sentence (S0-F) | 81.3% [89.4%] | 3.53k | S0-F − ONE −0.3 [−3.2, +2.7] |
| **ONE = OWN-EF, one attempt** (seeds 1–2; 3–4) | **81.6% [89.8%]; 83.7% [91.3%]** | 3.45k; 3.57k | — |
| OWN-EF-GJ (τ 7,536 unchanged) | 83.1% [91.3%]; 85.1% [92.7%] | 4.6k; 4.7k | +0.97 [+0.10, +1.87]; +0.80 [−0.11, +1.63] |
| judge on every differing pair (procedure's no-gate choice) | — ; 87.8% [95.4%] | 9.0k | — ; +1.38 [−0.71, +3.30] |
- **What carries:** submitting the answer as a session value with a format-only check (S0-F ≈ ONE; S0-F − TIR2 ≈ +10.7: the plain tool leaves 75–82 of 329 attempts with no readable answer). Same split as on MathConstruct (OWN-E − S0-E +1.1, not shown): the self-check sentence is not a measured component on either benchmark. The code-running judge carries as a selector (within-pair 0.81–0.83; 0.94 under the fixed verifier) and buys accuracy (+1.4 to +4.4), but its utility gain is small and not shown on the second seed pair.
- **What does not:** the gate signal. First-attempt tokens separate wrong from right attempts with pooled AUROC 0.44–0.61 (MathConstruct 0.82): here failures are fast convention misreadings, correlated across seeds (23 of 28 both-wrong instances fail the same way, 12 with identical answers), so neither length nor a second independent sample sees them.
- **Baseline validity, found by reading traces:** (1) the authors' harness on vLLM passed empty arguments to 1,430 of 1,929 tool calls (gpt-oss sends raw code; their reader accepts only strict JSON), so their harness as run scored 37.1%; PAPER2 repairs only that. (2) **The official verifier rejects valid answers on four types (55 SAT instances, 17%: 44 + the 11 low_autocorrelation SAT instances with n ≤ 26)**: three verifier models contain symmetry breaking the prompts never state (graph_k_coloring x[0] = 0, number_partitioning "1 in subset 0", social_golfers fixed week 0), and low_autocorrelation verifies against a bound tightened after the prompts were written (n ≤ 26). With only those lines changed all 228 reference solutions verify (official: 219); every arm gains, ours most (+27–28 answers per seed). Reported here, not to the authors (an outward action the user may want to take).

## 2026-11-28 21:26 UTC — Submitting the answer from the session, measured on five kinds of computation problems (PREREG_DIFF EUL-S, EUL-SC, COMP-S, OPT-S, OPT-L, MCST-A); and a round-trip check that does not see misreadings (MCST-RT)
| set (problems; seeds) | plain native tool | answer submitted from the session (S0) | S0 − native, utility | what the interface removes |
|---|---|---|---|---|
| MathConstraint (329; 1–2) | 70.7% lenient (TIR2) | 81.3% (S0-F) | ≈ +10.7 | 75–82 of 329 attempts with no readable answer → 4–6 |
| MathConstruct (276; four seeds, 11-26) | — (FE) | S0-E | +5.27 [+1.17, +10.04] | wrong-length and unparsed boxes |
| Project Euler (170; 1–2 / 3–4 / 5–6) | 46.8% / 49.4% / 50.0% | 51.8% / 52.6% / 50.0% | +4.61 [+0.24, +9.19] / +3.11 [−1.09, +7.52] / −0.31 [−5.09, +4.51]; **pooled six seeds +2.47 [−0.38, +5.47]** (EUL-SC2: recipe stays native tool + PROV2) | answers never printed by a tool run 110 → 60 of 340 |
| OR word problems, optibench (605; 1–2) | 72.4% | 74.6% | +2.33 [+0.67, +4.07] | lost answers 13.6 → 5.9% |
| ten more OR sets (1,991; 1–2) | — | — | pooled −0.09; per set −3.6 to +3.9 | lost answers fall by about half in 10 of 10 |
| competition answers (155; 2–3) | 92.3% | 89.7% | −1.92 [−5.18, +1.24] | none to remove (0 of 310 without an answer); attempts end ~1.3k tokens earlier |
- **The claim that survives:** asking for the answer as a session value pays where the plain tool loses *correct work* at the exit (constructions, clearly; Project Euler, a positive point that a third seed pair did not confirm) and is neutral or slightly negative where answers already leave reliably; it saves tokens almost everywhere. The self-check sentence that came with it adds 0–1 point on both construction benchmarks (not shown on either).
- **A rule that failed prospectively:** "gain ≈ 0.3 × the drop in lost answers", fitted on optibench and Euler, predicted the ten OR sets with slope 0.17; measured 0.019 [−0.109, +0.162]. On OR word problems a lost answer is mostly a model that had already failed.
- **MCST-RT:** Opt-Verifier's round-trip structure check (ICML 2026), run fairly (mathematical problem only, after a first version whose prompt made the critic flag output format), flags 42–44% of attempts with AUROC 0.42–0.54 for "wrong"; as a gate it is worse than no gate (−2.25 [−3.77, −0.92] vs judging every disagreement); its refinement mostly re-solves right attempts. With first-attempt length (0.44–0.61) this makes two single-attempt signals that cannot see convention misreadings; two attempts that disagree, settled by a code-running judge (within-pair 0.81–0.94), remain the only signal found.

## 2026-11-29 00:29 UTC — Standing after the third-pair checks (windows 11-28 11:13 and 18:43; PREREG_DIFF MCST … GATE-JP3)
| set | recipe now | strongest baseline measured | ours − baseline (utility) | how sure |
|---|---|---|---|---|
| MathConstruct (mcong 276) | OWN-EF-GJ: one attempt submitted from the session with a format check; a second attempt + code-running judge when the first used > 7,536 tokens | one OWN-EF attempt; S* / GenSelect-style judge always on | +2.33 [+1.06, +3.73] over one attempt (three prospective pairs; per pair +3.31, +2.34, +1.34) | shown, shrinking |
| MathConstraint (329, new this window) | one OWN-EF attempt | the authors' harness at equal budget (PAPER2); plain native tool | +30.6 [+21.8, +40.0] over PAPER2; +11 to +13 over the plain tool on three seed pairs | shown, stable |
| OEIS (fresh 309) | two thinking programs + DIFF | S*, ExPairT-LLM, CodeT on the same pool | DIFF − S* +4.57; DIFF − CodeT +2.04 (11-24) | shown |
| Project Euler (170) | native tool + PROV2 | native tool; DeepConf, S*-style judge, Reflexion | interface pooled over six seeds +2.47 [−0.38, +5.47] (not shown); PROV2 accuracy +3.7 pooled, utility not shown | open |
| competition answers (155) | native tool | — | the interface −1.9 (not shown) | — |
| OR word problems | RETRY (earlier windows) | LLMOPT-14B, SIRL (published) | interface pooled over 11 sets ≈ 0 | — |
**Constructive criticism of our own record:** three of the four "second results" tested on a third seed pair today shrank (Euler interface +4.61 → +3.11 → −0.31; MathConstraint judge +0.97 → +0.80 → 0.00; MathConstruct GJ +3.31 → +2.34 → +1.34): two-pair replication over-states effect sizes in this project, and every effect quoted in a report should be the pooled one. The two effects that did not shrink are interface effects with a mechanism visible in the rows (answers otherwise lost at the exit: MathConstraint +11 to +13 three times; MathConstruct S0-E four seeds). Benchmark validity mattered as much as method: MathConstraint's official verifier wrongly rejects valid answers on 55 SAT instances (17%), and the authors' harness passed empty tool arguments on our server — both found by reading rows, not scores.

## 2026-11-29 18:07 UTC — Certificates for negative answers do not pay on two families; the open error is the encoding (PREREG_DIFF MCST-20, MCST-CERT, CERT2, CERT-OR; VSIMPL-OR registered)
- **MCST-20:** the MathConstraint answer-interface result holds for gpt-oss-20b (ONE − plain tool lenient +6.83 [+1.28, +14.18] official, +10.33 [+5.76, +17.32] fixed); about half of it is answers lost at the exit (length cut 27, unstated result 23, broken tool JSON 5 of 101 ONE-only pairs).
- **MCST-CERT / CERT2 (MathConstraint, 120B and 20B, four seed pairs):** accepting UNSATISFIABLE only with a solver proof in the session changes accuracy by 0.0 to +0.3 (official) and utility by −0.17 to +0.11; not adopted. The premise was wrong: unproven claims are wrong 8.8–16.8% vs proven 8.3–16.2% — 466 of 528 returned claims were correct nonexistence claims settled without a solver. The registration read its "why" from persistent errors only (selection on the outcome).
- **CERT-OR (eleven OR sets, 2,596 problems):** the same rule for "No Best Solution" passes the flag (unproven claims 89.9% wrong vs 60.9% with a proof) and fails at recovery: +0.08 [+0.00, +0.19]; of 80 wrong claims returned, 4 recovered, 28 re-solved the same wrong model to a proof of infeasibility, 34 changed to another wrong value.
- **Method lesson (constructive criticism of our own process):** the value of a returned-answer check is flag rate × [P(wrong | flag) × P(recover | returned) − P(right | flag) × P(break | returned)]; we measured only the second factor before CERT and CERT-OR, once with a wrong instrument (a text search of truncated outputs gave 91% / 55% before the ledger gave 90% / 61%), and never the recovery term, which decided both tests. Base rates and recovery belong in the premise check.
- **Next (registered 18:06 UTC):** VeriSimpl (ICML 2026), the recent solver-grounded verifier, against our code-running judge as selection signals between two OR attempts (174 one-right pairs of 2,596).

## 2026-11-30 02:12 UTC — Project Euler is algorithm-limited, and the extra compute that helps is independent samples, not longer cells or a shared exploration (PREREG_DIFF EUL-T600, EUL-AGENT, two offline reads)
- **Not compute:** a 10× cell limit (600 s) leaves accuracy unchanged (−0.44 [−3.68, +2.94], 170 problems × 4 seeds); time-outs fall 28% and a 600 s time-out is as bad a sign as a 60 s one (79% vs 76% wrong). Wrong attempts are orders of magnitude too slow (median 764 s of tool time vs 38 s for right ones).
- **Not a shared exploration:** MathArena's Euler Agent (2025), scaled to three strategies and made label-free, is −5.88 [−11.18, −1.18] below a plurality of four i.i.d. attempts at about equal tokens and no better than one attempt (−0.29) at 3.2× the tokens. One report makes the three branches agree (one distinct value on 118 problems vs 91 for i.i.d. attempts; pass@3 92 vs 107), and a wrong value in the report is inherited.
- **What i.i.d. samples buy, and what nothing selects:** plurality of 4 / 6 attempts 56.8 / 57.1% vs 51.5% for one; agreement of two attempts on a non-placeholder value is right 93% of the time (1,203 pairs; more often when the two programs are similar, i.e. on easy problems). Almost all consensus errors are the placeholder "0" boxed by attempts that could not compute (25 of 29). DeepConf confidence voting over four traces closes ≤ 2.4 of the 11.2-point pass@4 − plurality gap; a numeric-precision sanitizer has no premise (within a problem, float / division use does not predict errors).
- **Under the utility (100·acc − 0.5·ktok) no extra sampling on Euler pays** (plurality of 4: +5.6 accuracy, −10.6 utility). The binding constraint is a verifier for no-agreement problems, which none of the free signals tried so far provides.

## 2026-11-30 09:46 UTC — Aggregating finished independent attempts beats plurality where the aggregator can compute, and loses to a judge where the dispute is an encoding (PREREG_DIFF EUL-AGENT-C, EUL-AGG, EUL-AGG-R, EUL-AGG-C, OR-AGG)
- **Before vs after:** a shared exploration report *before* the attempts (MathArena's Euler Agent) is −5.88 [−10.29, −1.47] below plurality-of-4 over two seeds; one untrained aggregation session *after* four independent attempts (RSA 2509.26626 / AggLM 2509.06870 style) is above equal-compute plurality-of-5 on two separate pools of Project Euler attempts: +4.71 [+1.47, +8.53] and +3.82 [+0.29, +7.65] (two aggregator seeds each). The report anchors: when it lacks the right value, branches copy its wrong values or stall without submitting (233 of 774).
- **How it wins:** it picks right minorities (8–9 of 11–13 recoverable problems per run), breaks a right plurality 1–2 times in ~95, and spends its tokens where the attempts disagree (13k tokens / 22 calls vs 3.3k / 8 where they agree). Over two attempts it is +5.88 [+2.06, +10.00] over plurality-of-3 and the first multi-attempt arm that reaches one attempt's utility (+0.22 [−2.83, +3.41]). Its abstentions mark a wrong plurality in 66 of 67 cases (post hoc, unused).
- **Where it fails:** on OR word problems the same step loses to the code-running judge on the 260 disagreeing pairs, −7.88 [−13.65, −1.92]: it reads two encodings, runs little (1.6k tokens, 4 calls), copies one (482 of 520) at near-chance accuracy (0.53 within one-right pairs; judge 0.67), and produces fewer right new values than a plain unconditioned third attempt (3.5 vs 7 of 86 both-wrong pairs).
- **The boundary:** aggregation pays when the disagreement between candidates can be settled by computation in the session (small cases, brute force), and anchors the aggregator when it is a reading of a text — the same line as "repair pays when the free check returns a contradicting value" (11-24) and the encoding-side errors of CERT-OR / MCST-CERT.
- **Third family, prospective (MCST-AGG, 10:25 UTC):** on MathConstraint the aggregator ties the code-running judge (−0.60 [−2.59, +1.39] official; +1.19 fixed grader) at 60% of its tokens, breaks 2 of 305 both-right pairs (an anchored resample would break ≈ 27), writes verify code in two thirds of sessions, and recovers 5 of 62 both-wrong pairs. The two-regime model registered before the rows (THEORY-AGG: λ set by whether a check exists; plurality capped at the easy-problem share, 55.9% on both Euler pools) predicted the regime and an effect of −0.4 to +2.4. The claim now stated: aggregation is selection-and-repair bounded by the check available in the session.
- **What to show the aggregator (ANCHOR, OR-AGGV, 13:16–13:36 UTC):** hiding candidates' code does not restore creation (−0.01 [−0.05, +0.03]; registered hypothesis rejected), but on OR it fixes selection: with values only the aggregator re-derives a model and checks it against the values — 0.70 within one-right pairs (code 0.52, judge 0.67), not worse than the judge on the 260 disagreements (+4.23 [−0.96, +9.62]), and above one attempt in utility (+0.88 [+0.11, +1.81]). On Euler the code helps (creation 0.077 vs 0.031; keep 0.979 vs 0.936). Rule: show computation that can be re-run; do not show encodings of a text.
- **The never-right Euler residue is a reduction problem, not a missing-primitive problem (EUL-LIB, 15:17 UTC):** an exact, tested number-theory kit (prime sums, summatory totient / Möbius, divisor sums, recurrence finding) offered in the sandbox leaves the 57 never-right problems unsolved (LIB − CTRL −0.88 [−2.63, +0.00]; 1 vs 2 right); no summatory routine was ever called on them — the model does not reduce these problems to standard summatory functions, and costs −4 points elsewhere (n.s.).
- **Third cell (MCST-AGGV, 15:54 UTC):** on MathConstraint, where the answer object can be checked directly, values-only and code-shown aggregation tie (−0.20 [−2.03, +1.62]) — as the rule predicted. Over three families: show the evidence that can be re-checked (Euler: code), never what can only be re-read (OR: hide encodings), and either when the answer checks itself (constructions).
- **Held-out recipe test (RECIPE3, 18:12 UTC):** two attempts + one content-matched aggregation on disagreements raises accuracy on all three families (OR +1.62, Euler +7.06, MathConstraint +3.80; all intervals above 0) but beats one attempt in utility only on OR (+0.91 [+0.34, +1.61]); Euler (−0.82) and MathConstraint (+1.50 [−0.81, +3.73]) are not shown. Accuracy is general; the utility gain depends on disagreement rate × aggregator cost (OR 11% × 1.7k; Euler 47% × 12k).
- **Second model (MCST-AGG20, 18:49 UTC):** with gpt-oss-20b as attempt model, aggregator and judge, aggregation still ties the code-running judge on MathConstraint (−2.63 [−6.32, +1.05]) and still breaks almost no right pair (2 of 106), but recovers none of 39 both-wrong pairs (120B: 5 of 62) and returns candidate 1 more often (124 vs 58; the 120B is first-heavy too, and the aggregator's candidate order is not randomised, so this is not a measured position bias). The keep / select terms carry to the weaker model; the creation term does not.
- **Log-probabilities (AGG-CONF, 19:43 UTC):** the values-only OR aggregator's token confidence does not separate its right from wrong picks (DeepConf tail AUROC 0.529; every log-prob feature 0.53–0.55; confidence gate +0.19 n.s.). With XEXEC (self-written checks pass wrong answers 76%) and CONF-E2, the model's own signals do not locate its errors; an independent derivation or a judge does.
- **OR, three pools (ORPOOL3, 23:07 UTC):** on a fully fresh pool the values-only recipe again beats one attempt in utility (+0.77 [+0.25, +1.40]; three pools, three lower bounds > 0) and beats an independent third vote at about equal cost (+7.95 [+1.89, +14.02]; three pools +6.15 / +5.20 / +7.95). On OR the values of other attempts are worth more than another attempt; their encodings are worth less than nothing.
- **Second model on OR (ORM20, 01:47 UTC):** with gpt-oss-20b as attempt model and aggregator, the values-only OR recipe beats one attempt in utility (+1.32 [+0.38, +2.47]; accuracy +2.70). Four registered OR utility tests, two models, four lower bounds above 0. The values-vs-third-vote margin is smaller for the 20B (+1.87, n.s.).
- **Recent baseline check (PHP-OR, 02:40 UTC):** Progressive-Hint Prompting (2304.09797) ties the OR values-only recipe (RECIPE − PHP +0.12 [−0.59, +0.93]; 83.44% vs 83.64% at 2.44k vs 2.59k tokens). The OR recipe is PHP-equivalent and is not claimed as our method; what stands as ours is the content rule (what to show an aggregator, by what can be re-checked) across three families, with its controls.
- **PHP on Euler (PHP-EUL, 03:40 UTC):** Progressive-Hint Prompting also ties (point above) the code-shown aggregation recipe on Project Euler (RECIPE − PHP −2.35 [−7.06, +2.35]; PHP 59.4% at 23.5k vs 57.1% at 25.8k). With PHP-OR: a one-attempt-plus-hinted-re-solve baseline matches every aggregation design of this window on both families; the content rule's Euler half is not supported at the method level. What stands is the measurement map, not a method that beats PHP.
- **PHP on MathConstraint (PHP-MCST, 04:05 UTC):** ties again (RECIPE − PHP +0.91 [−1.23, +3.33]; PHP 86.0% at 6.6k vs 86.9% at 8.2k). Progressive-Hint Prompting matches the best aggregation design on all three families at equal or fewer tokens; this window's contribution is the measurement map, not a method.
- **Show the answer, not the work (PHP-CODE, 05:28 UTC):** adding the earlier attempt's code to PHP's hint lowers accuracy on OR (−1.27 [−1.89, −0.66]) and on Project Euler (−4.12 [−8.82, +0.59]) while cutting tokens (23.5k → 17.5k; 2.44k → 1.97k): the model re-uses shown work and inherits its errors (tool calls in the re-solve halve, wrong answers fixed drop from 14 to 6 on Euler and 56 to 22 on OR, breaks unchanged). The content rule's "show code on computation" half is withdrawn; "show the answer, not the work" is shown on OR and points the same way on Euler without being shown there (PHP-CODE2 pooled −3.53 [−7.65, +0.59]).

## OR grading artifact: exact symbolic answers were marked wrong (2026-12-01 09:47 UTC; PREREG_DIFF "OR-REGRADE")
The OR grader takes the last number in \boxed{}: \boxed{158/27} is read as 27. About 1% of S0 attempts are right answers in symbolic form. PHP-OR's hint carried the mis-parsed number and its re-solve answered in decimals, so 20 of its 56 base repairs were grading repairs. Corrected: PHP − one attempt ≤ +0.77 accuracy (was +1.66) and ≤ +0.14 utility (n.s.; was +1.03); independent stop-at-agreement ties PHP on OR (+0.19). All earlier OR method comparisons are to be re-scored with poc/or_regrade.py's grader before reuse.

## MENU-PROBE: a reduction-family menu does not unlock never-solved Euler problems (2026-12-01 09:48 UTC)
0 / 57 with and without an 8-family menu (controls 4 / 19 each); the menu costs +1.6k tokens (utility −0.81 [−1.54, −0.11]). The model rarely states its reduction (artifact on 12% of sessions), so which family it tried is unobservable. With EUL-LIB, this closes the "the model knows the method but does not pick it" explanation for the residue at this budget.

## Fresh-OEIS prompt was under-specified: giving cited definitions adds +20 points on the affected 55 (2026-12-01 16:25 UTC; PREREG_DIFF "OEIS-REF")
55 of 309 fresh OEIS names cite another A-number whose definition our prompt did not show. Adding one line per cited sequence (its OEIS name) raises fully-right from 50.9% to 70.9% on those 55 (+20.00 [+10.91, +30.91], utility +19.81; 11 flips, none the other way) at +0.4k tokens. A harness correction, not a method: earlier fresh-OEIS absolute levels are understated by ≈ 3.6 points over the set; paired method comparisons are unaffected.

## Provenance sets the evidence weight of agreement in progressive hinting (2026-12-01 20:31 UTC; PREREG_DIFF ADOPT-FIT, HINT-DIST, LOSSY-HINT, P-PHP, P-PHP-R)
On Euler, a re-solve shown an earlier answer copies it mainly where it cannot compute (absurd values are copied as often as near ones; lossy constraints add ~0; false constraints are ignored). An agreement whose value the session's own code printed is right 91% of the time, an agreement without it 30% — stable across HINT-PROBE and two fresh PHP seeds (likelihood ratios ≈ 1.9 vs 0.14). Stopping PHP only on computed agreement adds +1.8 / +2.4 accuracy and +1.0 / +1.1 utility on two seeds (pooled +2.06 [0.00, +4.41], utility +1.02 [−0.98, +3.38]) — consistent but not shown at n = 170 per seed.
*Correction (2026-12-01 21:02 UTC, gap G-a):* across families the provenance gap is mostly a difficulty confound — with output tokens and tool calls as covariates, provenance adds +0.057 nats per attempt on Euler but +0.005 on OR and 0.000 on MathConstruct (held-out, problem-grouped CV). The evidence-weight result stands for Euler (scalar answers printed by code); it is not a cross-family law.

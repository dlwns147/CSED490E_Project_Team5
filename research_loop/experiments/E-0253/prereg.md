# E-0253 · Keep the specialist's accuracy at fewer tokens: STORM-Qwen3-4B self-cascade and early stop, per task (D-068)

**In plain words**: STORM-Qwen3-4B (SFT + RL OR specialist) is the strongest small model in our harness (E-0235: OptiBench
76.2%, MAMO 94.0%, BWOR 52.8%, LogiOR 50.4%, optc 58.6%) but spends 7.5-14.6k output and 18-45k input+output tokens per
problem (multi-turn tool-integrated reasoning re-sends its context). Qwen3-8B THINK is far below it on the hard tasks
(BWOR 37.8%). Idea-1 policies spend the long path only where needed. Question: can STORM keep its accuracy (non-inferior
by 1 pt) at <= 60% of its tokens? No training.

- Id: E-0253
- Type: (A) descriptive; (B) discriminative (non-inferiority with a token requirement)
- Model: tangzhy/STORM-Qwen3-4B, its official tool-integrated inference (E-0235 harness, same caps, sampling, seeds formula).
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem; seeds 1..3 averaged.

## (A) Where the tokens go (CPU, stored E-0235 STORM rows; also E-0240's three models when their rows are complete)
Per task: output tokens split into reasoning (inside think), code, prose; number of tool turns; input tokens re-sent per
turn; tokens after the first turn whose execution printed a parseable number ("after first answer"); share of rows whose
final answer equals the first printed answer; finish reasons; tokens on right vs wrong rows. Report per task; no pooling.

## (B) Policies (new generation only where needed; all input + output tokens charged)
- FULL: STORM's stored E-0235 rows (reference).
- NT: STORM with thinking disabled (Qwen3 chat template enable_thinking=False), one program in our CHEAP frame (E-0239 prompt;
  STORM's system prompt kept), run in the sandbox, strict reader.
- NT>F: NT; on a visible failure (no parseable answer, crash, or "No Best Solution") -> FULL (the stored FULL row of the same
  seed; its tokens charged in full).
- NT+R>F: NT; on a visible failure one repair in no-think mode with FRESH+FB input (E-0246 prompt + E-0247 v2 facts); still a
  visible failure -> FULL.
- FULL-ES (early stop, offline on stored FULL rows): FULL truncated at the first tool turn whose execution printed a
  parseable number; answer = that number; tokens counted to that point (input re-sends included).
- Primary (per task, 4 policies x 5 tasks = 20 tests): non-inferiority vs FULL: paired difference policy - FULL, bootstrap
  over problems (2,000 draws, seed 0), studentized simultaneous max-t over the 20 tests; a test PASSES iff simultaneous lcb
  > -0.01 AND the policy's mean in+out tokens / FULL's <= 0.60 (ratio's simultaneous ucb). FAILS iff simultaneous ucb of the
  difference < -0.01 or the ratio's lcb > 0.60.
- Rows: tasks_passed = tasks with >= 1 passing policy. WIN iff >= 3 of 5; KILL iff every test FAILS; else HOLD.
- Secondary (reported): each policy vs the cost hull of {FULL, NT, FULL-ES} (+ null, mixtures); FULL maj@3 (its card) at 3x
  tokens; NT accuracy and failure categories (E-0231); trigger rates; tokens per correct.
- Hypothesis: most STORM tokens are spent after the answer is already fixed (verification turns, re-sent context), and
  its no-think program is right on most MAMO / OptiBench problems, so NT>F and FULL-ES keep accuracy at a fraction of tokens.
- Rival: STORM's accuracy comes from the long reasoning itself (NT far weaker, many silent wrong answers accepted) and its
  later turns change the answer often; then policies fail non-inferiority on the hard tasks.
- Sanity: (0) stored FULL rows reproduce E-0235's per-task accuracy and tokens exactly; (1) NT prompt renders with thinking
  disabled (no <think> content in 20 rows); (2) smoke 2 tasks x 5 problems through the production scorer.
- Budget: ~3 GPU-h (NT and one repair only; FULL reused); executor $12. Where: gpu-server + gs11 (D-064/066), queue lines first.
- Actions: win -> slides show STORM + policy at its token ratio; hold -> named tasks; kill -> STORM's tokens are needed.

```predictions
- {role: win, metric: tasks_passed, group: policy, direction: above, threshold: 2.5, p: 0.35}
- {role: kill, metric: tests_not_failed, group: policy, direction: below, threshold: 0.5, p: 0.2}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; override the lines above where they differ):
- FULL-ES replay (issue 1): before any FULL-ES number, the executor verifies the stored STORM rows hold ordered tool outputs
  and per-turn input / output token counts. Frozen rule: stop at the first tool output whose LAST non-empty line the
  production reader parses as a number (multiple numbers on that line -> not a trigger); no trigger -> FULL's own answer and
  tokens. Replay forward from the prefix only. If the fields are absent, instrumented FULL traces are regenerated first
  (counted in the budget) and FULL-ES is scored on them.
- All-tie cells (issue 2): a cell whose paired differences are all 0 passes the accuracy half only if the multiplicity-
  adjusted (Bonferroni over 20) exact one-sided upper bound on the share of problems with any seed loss is < 1%; otherwise
  unresolved. Cost and inferiority-fail rules unchanged.
- KILL scope (issue 3): KILL rejects these four policies at the registered target only; no claim that STORM's tokens are
  needed in general.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).
- Revision 2: 2026-12-07 21:5x KST, before any full-run data (D-069; smoke 1 showed STORM ignores the empty think block and
  writes 13-17k characters of reasoning in NT). Added standard token-saving BASELINES on STORM, generated with the same
  instrumented FULL harness, and added to the comparison:
  - BUDGET-B (B = 1,024 / 2,048 / 4,096 reasoning tokens): budget forcing (Muennighoff et al. 2025 s1; Qwen3 thinking
    budget): when the reasoning reaches B tokens, append "\n\nConsidering the limited time, I have to give the solution
    based on the thinking directly now.\n</think>\n\n" and let STORM continue its tool loop to the answer.
  - NOTHINK-P: NoThinking prefill (Ma et al. 2025): the assistant turn is prefilled with "Okay, I think I have finished
    thinking.\n</think>\n\n", then the tool loop; NOTHINK-P-SC3: 3 such samples, majority of parseable answers.
  - MAJ@3: STORM FULL maj@3 (its card), from the three stored seeds.
  - Our cascades use NOTHINK-P as the cheap first call: NP>F (NOTHINK-P; visible failure incl. NBS -> FULL) and NP+R>F
    (one FRESH+FB repair in NOTHINK-P mode before FULL), in addition to the registered NT>F, NT+R>F, FULL-ES.
  - Primary decision changed: a tested policy (NT>F, NT+R>F, NP>F, NP+R>F, FULL-ES; 5 x 5 tasks = 25 tests) PASSES iff
    (i) non-inferior to FULL as registered (lcb > -0.01, token ratio ucb <= 0.60) AND (ii) its gain over the cost hull of the
    baselines {FULL, BUDGET-1k/2k/4k, NOTHINK-P, NOTHINK-P-SC3, MAJ@3} (+ null, mixtures) at its tokens has simultaneous
    lcb > 0 (studentized max-t over the 25 tests). tasks_passed and the WIN / KILL rows as registered (WIN >= 3 of 5 tasks).
  - Re-reviewed (review_2) because the rival set and verdict rule changed.

Review 2 (Codex, 3 blocking, all accepted as proposed; override Revision 2 where they differ):
- NT in the hull (issue 1): standalone NT (first-call answers and tokens of the NT cascades) is in the primary baseline hull
  on every task; likewise NOTHINK-P for the NP cascades (already there).
- Accuracy bounds (issue 2): non-inferiority uses simultaneous finite-sample bounds for the mean paired accuracy difference,
  obtained by inverting a multinomial test over the seven possible three-seed problem differences (-3..+3)/3, Bonferroni
  over the 25 tests; both limits compared with -0.01 (pass if lower > -0.01; fail if upper < -0.01). This replaces the
  studentized bootstrap and the all-tie rule for the accuracy half.
- FAIL (issue 3): a test also FAILS if the simultaneous upper bound of its gain over the baseline hull is <= 0. KILL rejects
  the five tested policies at the revised target only.
- Locked after review 2 (fixes as the reviewer proposed).

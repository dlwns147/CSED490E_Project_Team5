I've read everything I need. Writing the stage D output now.

# Stage D — thread T08 (C-0024: the answer reader is part of the policy)

## Summary
I designed one experiment that runs on CPU only. It replays the stop-at-agreement baseline ASC-2 (stop when attempts 1 and 2 give the same answer, otherwise take a third attempt) and plurality voting under two answer readers. The panel is fresh gpt-oss-120b MathConstruct attempts that thread T05's E-0101 (RESTART confirmation on fresh MathConstruct seeds 21–25) already registered. The two readers are:
- **R_T**, the current exact-text reader.
- **R_C**, the benchmark's own answer parser. It turns the boxed answer into a typed object and never runs the validity checker.

The experiment separates four explanations:
- C-0133: the reader splits identical answers.
- C-0134: valid constructions really differ, so agreement is rare but precise.
- C-0135: any gain from a better reader is an artifact.
- C-0136: wrong answers pile onto degenerate objects and attract the plurality.

Two code findings changed the design:
1. **The current reader cannot parse deeply nested answers.** The text reader's `\boxed{}` regex allows only one level of nested braces. The benchmark extracts the last boxed answer with balanced braces at any depth. So R_T can return an earlier boxed answer, or nothing, where the grader saw a valid answer.
2. **Merged answers cannot disagree on correctness.** R_C is exactly the parse step the offline grader runs before its checker. Two attempts merged under R_C therefore get the same grader verdict, except for checker timeouts. That leaves the change in which attempt the fallback picks as the only live artifact channel for C-0135, so the design splits the accuracy change into an agreement part and a fallback part.

Confidence: the design rests on the code reading. All effect sizes are reasoning only.

## Analysis

### What the code shows
- ASC-2 on MathConstruct reads answers as whitespace-stripped `RC.boxed(final)` and compares them as text [OBS:poc/restart_confirm_mc.py:29,45], [OBS:poc/gate_nc.py:137-142].
- `RC.boxed` uses the regex `\\boxed\{((?:[^{}]|\{[^{}]*\})*)\}`, which matches at most one inner brace level [OBS:poc/run_compute.py:228-230]. An answer such as `\boxed{\{\frac{1}{2},1\}}` has two levels, so R_T falls back to an earlier boxed answer or to "empty". [INFER]
- The offline grader calls the problem's `parse_and_check` on the full output [OBS:poc/tir_native.py:158-163]. That function runs `self.parse` first: brace-balanced last-boxed extraction, `parse_answer` with the problem's primitive type, then list-depth matching. Only after that does it call `check` [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:244-257,320-361].
- **R_C = `cls.parse` alone.** It follows the format stated in the prompt and never evaluates a constraint, so under CHARTER §3e it is not a check. The implementation must never call `check` or `check_with_timeout`, and the run asserts this. A format-compliance signal is still a source of accuracy, which is exactly C-0135's fallback channel. [INFER]
- Stored rows keep only the last 3,000 characters of `final`, while the grader saw the full output [OBS:poc/tir_submit_fmt.py:87]. Both readers see the same truncated string. A grader-correct row whose R_C read is empty therefore measures censoring, and it is reported.

### Model (branch form, from the iteration-61 gate)
- For a reader R, write A_R for the agreement event and L_R for the index of the last parsable attempt among 3, 2, 1.
- Accuracy: a_R = E[1_{A_R}·Y₂ + 1_{¬A_R}·Y_{L_R}].
- Cost: K_R = E[K₁ + K₂ + 1_{¬A_R}·K₃].
- Moving from R_T to R_C:
  - Cost: ΔK = −E[(1_{A_C} − 1_{A_T})·K₃].
  - Accuracy: Δa = E[(1_{A_C} − 1_{A_T})·(Y₂ − Y_L)] (the agreement channel) plus E[1_{¬A}·(Y_{L_C} − Y_{L_T})] (the fallback channel).
  - Mixed policies H1 (agreement by R_C, fallback by R_T) and H2 (agreement by R_T, fallback by R_C) identify each channel. Averaging the two orders (a Shapley split) assigns the interaction. [INFER]
- **Size of the stake.** Suppose Δstop = 0.10 and K₃ ≈ 5.3k tokens. Then ASC-2 saves about 0.53k tokens per problem, about +0.27 U. That is small on the utility scale. It is still enough to flip T05's registered "token upper limit < 0" comparison against ASC-2, which is why the experiment matters even though its effect on U is small. [INFER]
- **Composition confound for C-0134.** Agreement happens more often on easy problems. Raw agreement precision therefore beats pooled one-attempt accuracy almost automatically. The informative quantity is the **within-problem lift** Λ = mean over agreement events of (Y₂ − p̂ᵢ⁽⁻⁾), where p̂ᵢ⁽⁻⁾ is the problem's accuracy over the attempts outside the pair. The ledger's raw comparison is still reported, but the decision uses Λ. [INFER]

### Power (rule 11)
- Primary endpoint: d_i = stop rate under R_C minus stop rate under R_T, averaged over the 5 cyclic rotations of problem i. The bootstrap resamples source-problem clusters. The cluster count comes from the instance ids; I could not compute it in this session.
- Illustration only: if 15% of instances move by 0.6 on average, s_D ≈ 0.21 and MDE ≈ 2.80·0.21/√276 ≈ 0.036, or about 0.05 with a design effect of 2. That is below the predicted 0.10. [INFER]
- The registered power gate does not rely on this illustration. It computes the MDE with the frozen code on **stored seeds 1–5** of the same prompt and model, for planning only; those numbers never enter a claim. If the MDE is above 0.08, the run stops as underpowered and goes back to P.

### Data availability
- E-0101 has no results directory [OBS:host/rloop/experiments/E-0101/], and the seed files live on gpu-server under `results/x44`, not on this host. Whether seeds 21–25 are complete is unknown. The cheapest check is a manifest step on gpu-server.
- If seeds are missing, the missing rows are generated with E-0101's frozen script and lanes: at most about 6 GPU-hours, roughly 7.3M tokens.

## Open questions
- **Are E-0101's seeds 21–25 complete?** Not known. Step 0 checks this on gpu-server at zero cost.
- **How many source-problem clusters are there?** The shell command that would count them was blocked in this session. Step 0 prints the count.
- **Should order-insensitive reading count as equivalence?** That depends on each problem's specification. R_C keeps order and multiplicity. A secondary sorted-multiset reader R_S is reported for description only, and every pair it alone merges goes to the audit, because R_S is where real false merges can happen.

## Ranked shortlist
1. **The prereg below: C-0133 against C-0134, with C-0135 as a gate.** It costs 0 GPU-hours if the panel exists, needs one CPU pass, and decides which reader ASC-2 should use in every T05 comparison.
2. **C-0136 on the same panel**, at no extra cost. It serves T06's majority-vote reward.
3. **C-0137 (OR)** stays parked.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0138","kind":"observation","title":"Text reader drops doubly nested boxed answers","statement":"The exact-text reader used by the MathConstruct ASC-2 baseline (RC.boxed in poc/run_compute.py) extracts boxed answers with a regex that allows only one level of nested braces, whereas the benchmark's own parser extracts the last boxed answer with balanced braces at any depth, so answers such as sets of fractions are read as an earlier boxed expression or as empty by the baseline while the offline grader parses them.","status":"observed","evidence":[{"type":"log","ref":"poc/run_compute.py:228-230 (one-level brace regex)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-361 (brace-balanced last-boxed extraction in the benchmark parser)"}],"parents":["C-0024"],"predictions":["On the fresh gpt-oss-120b MathConstruct panel, some rows judged correct by the offline grader have an empty or different exact-text read, and their count is reported by the reader-replay experiment."],"falsified_by":"A unit test shows RC.boxed extracting a two-level nested boxed answer such as \\boxed{\\{\\frac{1}{2},1\\}} correctly.","source":"A"}
{"op":"update","id":"C-0134","status":"hypothesized","notes":"Iteration 65 D (thread T08): raw agreement precision versus pooled one-attempt accuracy is confounded by difficulty, because agreement occurs more often on easy problems. The registered informativeness endpoint is the within-problem lift: the mean, over agreement events, of attempt-2 correctness minus the accuracy of the same problem's attempts outside the pair. A lift whose upper 95% limit is at or below 0 counts as the falsifying 'agreement not more precise than one attempt'. The raw comparison is reported descriptively."}
{"op":"update","id":"C-0135","status":"hypothesized","notes":"Iteration 65 D (thread T08): the canonical reader is fixed as the benchmark's own parse step (problem.parse, never check). The offline grader runs that same parse and then a deterministic checker, so pairs merged by this reader receive identical grader verdicts except for checker timeouts. The verdict-discordance channel of C-0135 is ruled out by construction for this reader and is kept as an instrument check. The live channels are (a) changes in the last-parsable fallback index, measured by a mixed-policy decomposition, and (b) specification-level inequivalence among pairs merged only by the secondary order-insensitive reader, audited by Claude."}
{"op":"update","id":"C-0136","status":"hypothesized","notes":"Iteration 65 D (thread T08): a declared non-existence usually does not parse under the benchmark parser, so it becomes an empty read and is excluded from plurality. For parsed objects, 'degenerate' is frozen as: an empty object, a scalar 0, a flattened object whose elements are all equal, or a flattened length below half that of the problem's reference solution (used offline for labelling only). Non-existence strings under the text reader are reported descriptively."}
```

```concept
flowchart LR
  P[MathConstruct problem] --> G[gpt-oss-120b, 5 fresh seeds]
  G --> F["stored final text (last 3000 chars)"]
  F --> RT[reader R_T: exact boxed text]
  F --> RC["reader R_C: benchmark parse, no check (changed)"]
  RT --> ASC[ASC-2 stop / fallback]
  RC --> ASC
  RC --> MAJ[plurality of 4]
  ASC --> M["stop rate, accuracy, tokens"]
  MAJ --> C["S(MAJ)/S(GOLD)"]
  O[offline grader] -.labels only.-> M
  O -.labels only.-> C
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): Reader replay of ASC-2 and plurality on fresh MathConstruct (T08)

- Type: discriminative (pilot tier; Part A baseline validation; standard no-check setting (iii))
- Target claims: C-0133, C-0134, C-0135, C-0136 (also reports C-0138)
- Question (one sentence): On fresh gpt-oss-120b MathConstruct attempts, does replacing the exact-text reader with the benchmark's own validity-blind parser change how often the stop-at-agreement baseline ASC-2 stops, and is any accuracy change due to real agreement or to a different choice of fallback attempt?
- Depends on: none. Rows come from E-0101's registered generation (seeds 21–25). Missing rows are generated by E-0101's frozen script.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0133: text reader splits identical answers | Δstop = stop(R_C) − stop(R_T) ≥ 0.10 with 95% lower limit > 0; ASC-2 tokens lower under R_C; ASC-2 accuracy difference inside ±1 point | Δstop upper 95% limit < 0.05 |
| C-0134: valid constructions really differ (rare but precise agreement) | stop(R_C) < 0.35 (upper limit); within-problem lift Λ > 0 (lower limit); in ≥ 50% of problems with ≥ 3 valid of 4 attempts (seeds 21–24) there are ≥ 3 distinct valid R_C objects | stop(R_C) lower limit > 0.5, or Λ upper limit ≤ 0 |
| C-0135: reader gains are artifacts | fallback-channel share of \|Δa\| ≥ 30%, or ≥ 10% of audited newly merged pairs inequivalent under the specification | fallback share < 10% and < 2% of audited merges inequivalent (upper limit < 5%) |
| C-0136: degenerate wrong answers attract plurality | degenerate plurality classes on ≥ 5% of problems; mean within-problem Cov(plurality membership, Y) < 0 on them; S(MAJ)/S(GOLD) < 0.5 | degenerate pluralities on < 5% of problems, or S(MAJ)/S(GOLD) point estimate ≥ 0.8 |
| Trivial explanation: truncation censoring of `final` | grader-correct rows with empty R_C read are ≥ 5% of rows, so reader contrasts are contaminated | under 5% of rows |

```predictions
setting: no_check
model_scope: gpt-oss-120b
family: MathConstruct (276 instances, mcong)
primary_metric: delta_asc2_stop_rate_RC_minus_RT
planning_MDE_gate: 0.08
power_stop: "Stop before reading fresh rows if the MDE of the primary endpoint, computed with the frozen code on stored seeds 1-5 by a problem-clustered paired bootstrap, exceeds 0.08."
C-0133:
  delta_stop_gte: 0.10
  delta_stop_lower_gt: 0
  asc2_accuracy_diff_interval_inside_points: [-1.0, 1.0]
  asc2_token_diff_upper_lt: 0
  falsified_if_delta_stop_upper_lt: 0.05
C-0134:
  stop_RC_upper_lt: 0.35
  within_problem_lift_lower_gt: 0
  share_problems_3plus_distinct_valid_gte: 0.5
  falsified_if_stop_RC_lower_gt: 0.5
  falsified_if_lift_upper_lte: 0
C-0135:
  supported_if_fallback_share_gte: 0.30
  supported_if_inequivalent_merge_share_gte: 0.10
  falsified_if_fallback_share_lt: 0.10
  falsified_if_inequivalent_merge_upper_lt: 0.05
  instrument_RC_merged_verdict_discordance_excluding_timeouts: 0
C-0136:
  degenerate_plurality_share_gte: 0.05
  degenerate_cov_mean_lt: 0
  S_MAJ_over_S_GOLD_lt: 0.5
  falsified_if_degenerate_share_lt: 0.05
  falsified_if_ratio_point_gte: 0.8
censoring_flag_share_gte: 0.05
claim_promotion: false
```

## Design
- **Manipulated variable:** the answer reader.
  - **R_T (current):** `re.sub(r"\s+","",RC.boxed(final))`, exactly as in poc/restart_confirm_mc.py:29.
  - **R_C (canonical):** `cls.parse(final)` of the instance's MathConstruct problem class, which does brace-balanced last-boxed extraction, primitive-type parsing and list-depth matching. Any exception or None gives empty. It runs with a 10 s timeout per call and never calls `check` (asserted by monkeypatching `check` and `check_with_timeout` to raise).
    - Object equality is recursive: order and multiplicity are kept, ints and Fractions compare exactly, and floats compare within 1e-9·max(1, |x|).
    - A canonical key `repr(normalise(obj))` is used for plurality.
  - **R_S (secondary, descriptive):** R_C with every list level sorted by `repr`. It is used only to locate candidate false merges for the audit.
  - **Mixed policies for the decomposition:** H1 (agreement by R_C, fallback by R_T) and H2 (agreement by R_T, fallback by R_C).
- **Controlled variables:** the same rows, problems, seeds, rotations, token charges (generated `out_tokens`, all attempts charged) and offline labels (`correct` from the grader on the full output) in every arm. Generation does not depend on the reader, so the replay is exact on the realised pool (conditional replay lemma, C-0024 notes).
- **Strongest simple baselines (all on the same rows, reported side by side):**
  - ONE (one attempt);
  - ASC-2 under R_T, which must reproduce E-0101's ASC-2 exactly;
  - ASC-2 under R_C;
  - plurality of 4 under R_T and under R_C (seeds 21–24, empties excluded, ties to the earliest attempt);
  - ALWAYS-SHORTER (two attempts, keep the shorter).

  Each arm reports accuracy, mean tokens, active-parameter tokens (5.1B × tokens) and U = 100·acc − 0.5·ktok, with paired differences against ONE and against ASC-2 under R_T, plus a Pareto view.
- **Model / data:** gpt-oss-120b, OWN-EF prompt, files `tirsubf_OWN_mcong_medium_s{21..25}.jsonl` (276 instances, clustered by source problem `id.split("__")[0]`).
  - Step 0 manifest: exactly one row per instance × seed, with non-missing `final`, `correct`, `out_tokens` and `finish`.
  - If rows are missing, generate only those rows with E-0101's frozen generation script and lanes before any analysis. The cap is 6 GPU-hours. A shortfall after the cap is recorded as INFEASIBLE, not as a partial result.
- **Seeds:** 5 independent fresh generation seeds (21–25; not continuations), 5 cyclic rotations as in E-0101; bootstrap B = 20,000, seed 20261207.
- **Known-answer / sanity tests (all must pass before fresh rows are read):**
  1. **Replay identity:** ASC-2 under R_T reproduces poc/restart_confirm_mc.py's ASC-2 accuracy and tokens on the same rows to within 1e-12.
  2. **Planted reformatting:** for 30 real problem classes, render the reference solution twice: once as plain `[1,2]` and once with `\left[ 1 , 2 \right]` and spaces. R_C must merge 30/30 and R_T must split at least 25/30.
  3. **Planted order:** reference solutions with permuted top-level lists. R_C must merge 0, and R_S must merge all.
  4. **Planted nesting:** `\boxed{\{\frac{1}{2},1\}}`-style answers. R_T must fail to extract them (this confirms C-0138) and R_C must extract them.
  5. **Planted covariance:** a synthetic 4-attempt population with known Cov(plurality, Y) and S(GOLD). The ratio is recovered exactly.
  6. **No-check assertion:** zero calls to `check` during the reader pass.

## Metrics
- **Primary (C-0133):** Δstop, the full-panel ASC-2 agreement-stop rate under R_C minus that under R_T. Per-problem means over rotations, paired, problem-clustered 95% interval.
- **Secondary:**
  - ASC-2 accuracy and token differences between readers;
  - the decomposition of Δa into the agreement channel (H1 − R_T) and the fallback channel (H2 − R_T), Shapley-averaged, with the fallback share = |fallback| / (|agreement| + |fallback|);
  - stop(R_C) and the within-problem lift Λ (C-0134), with raw agreement precision against pooled one-attempt accuracy reported descriptively;
  - the count of distinct valid R_C objects among seeds 21–24;
  - C-0136: share of problems with a degenerate plurality class, mean within-problem covariance on them, and S(MAJ)/S(GOLD) over problems with at least one valid and one invalid attempt among seeds 21–24.
- **Instrument checks:**
  - verdict discordance of R_C-merged pairs (expected 0 apart from timeouts);
  - censoring share (grader-correct rows with an empty R_C read);
  - R_T-empty but R_C-nonempty counts (C-0138);
  - parse timeouts.
- **Traces:** per-arm finish reasons, cap hits, unparsable shares under each reader, and K₃ on switched events.
- **Offline audit (Claude):**
  - every pair whose equivalence differs between R_T and R_C, and every pair merged only by R_S;
  - if there are more than 200 such pairs, a random sample of 200 (seed 20261207), stratified by reader contrast;
  - each pair is labelled equivalent or inequivalent under the problem's statement, with the reason recorded;
  - Codex audits the labels and does not produce labels itself.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change (proposed; applied at the A gate) | Next stage |
|---|---|---|---|
| Planning MDE > 0.08 | underpowered | none (imprecise by design) | P: redesign |
| Any known-answer test fails | instrument defect | none (infeasible as designed) | fix the code, re-run the KA tests |
| Censoring share ≥ 5% | reader contrast contaminated by truncation | none; report as imprecise | P: regenerate with the full final stored |
| Δstop ≥ 0.10, lower limit > 0, fallback share < 10%, audit < 2% inequivalent | the reader handicaps ASC-2 | C-0133 → supported; C-0135 → refuted | hand R_C to T05 as ASC-2's reader; P (collision-aware stopping as a candidate solution) |
| Δstop lower limit > 0 but fallback share ≥ 30% or audit ≥ 10% inequivalent | reader gains are artifacts | C-0135 → supported; C-0133 stays hypothesized | T05 reports both readers; A notes the artifact |
| Δstop upper limit < 0.05 | the reader is not the bottleneck | C-0133 → refuted | T05 keeps R_T |
| stop(R_C) upper < 0.35, Λ lower > 0, ≥ 50% of problems with ≥ 3 distinct valid objects | agreement is rare but precise | C-0134 → supported | P: agreement baselines are weak through scarcity; tell T05 and T06 |
| stop(R_C) lower > 0.5, or Λ upper ≤ 0 | multiplicity is not the limit, or agreement is uninformative | C-0134 → refuted | P |
| Degenerate share ≥ 5%, negative covariance, ratio < 0.5 | plurality reward misaligned on MathConstruct | C-0136 → supported | notify T06 (TTRL arm, C-0076) |
| Degenerate share < 5% or ratio ≥ 0.8 | no degenerate attractor | C-0136 → refuted | notify T06 |
| Any interval spanning both thresholds | imprecise | no change | A records imprecise |

## Budget
- Max GPU-hours: 0 if seeds 21–25 are complete; at most 6 for missing rows only.
- CPU: under 1 CPU-hour (about 1,380 parses + 3 bootstraps). Claude audit: at most 200 pairs.
- Max wall-clock: 6 h (12 h if generation is needed).

## Pseudocode
```
# step 0: manifest (gpu-server)
rows = load(tirsubf_OWN_mcong_medium_s{21..25}); assert unique (id, seed); report missing/clusters
if missing: generate_missing_with_E0101_script(cap_gpu_h=6); if still missing: STOP INFEASIBLE
# step 1: known-answer tests KA1..KA6 (synthetic + replay identity); any fail -> STOP
# step 2: planning power on stored seeds 1..5 (frozen code); MDE = 2.80*sd(d)/sqrt(n) via clustered bootstrap; if MDE > 0.08: STOP UNDERPOWERED
# step 3: reads
for each row: rT = re.sub(r"\s+","",RC.boxed(final)); rC = timeout(10s, cls.parse(final)) or EMPTY; rS = sort_lists(rC)
for each instance i, rotation s (a,b,c = seeds s, s+1, s+2 cyclic over 21..25):
    for (agreeR, fallR) in [(T,T),(C,C),(C,T),(T,C)]:            # H1=(C,T), H2=(T,C)
        A = nonempty(a.agreeR) and eq(a.agreeR, b.agreeR)
        y = b.y if A else first_nonempty((c,b,a), fallR).y or a.y
        k = a.tok + b.tok + (0 if A else c.tok)
    ONE, ALWAYS-SHORTER as in E-0101
plurality over seeds 21..24 under T and C (empties excluded, ties -> earliest); flag degenerate classes (frozen rule)
# step 4: endpoints with problem-clustered paired bootstrap (B=20000, seed 20261207)
delta_stop, delta_acc, delta_tok, channel split (Shapley over H1/H2), stop_RC, lift Λ, distinct-valid share,
S(MAJ)/S(GOLD), degenerate share and covariance, censoring share, C-0138 counts, verdict discordance of RC merges
# step 5: export changed-equivalence pairs (RT vs RC, and RS-only) -> Claude audit (≤200, seeded) -> inequivalent share + Clopper-Pearson
# step 6: write results.md (all arms side by side: accuracy, tokens, active-param tokens, U, Pareto), jobs.jsonl, cleanup gpu-server temp
```
~~~

~~~brief
**What changed.** The reader question now has a runnable design, and reading the code found a concrete defect: the current reader cannot extract answers with braces nested two levels deep, which the benchmark's own parser handles.
**Question.** On MathConstruct, is the stop-when-two-attempts-agree baseline (ASC-2) held back by how it compares answers, by valid constructions that really differ, or would a better reader only look better through artifacts?
**Result.** One experiment, CPU only. It replays ASC-2 and plurality voting on fresh gpt-oss-120b attempts (5 seeds, 276 problems, already registered by the Part A thread) under two readers: the exact-text reader and the benchmark's own answer parser, which never runs the validity checker. It measures how often ASC-2 stops, with what accuracy and tokens, and splits any accuracy change into "real agreement" and "a different fallback attempt was chosen". It also tests whether wrong answers pile onto trivial objects, which matters for Part B's majority-vote reward.
**Why we think so.** Reasoning plus a code reading. No new measurement yet.
**What would prove it wrong.** A stop-rate rise whose upper limit is below 5 points kills the reader explanation (C-0133). A large fallback share, or an audit showing wrong merges, would mark any gain as an artifact (C-0135).
**Disagreements.** None yet. The other model reviews this at the design gate.
**Next.** Check on gpu-server whether seeds 21–25 are complete. If they are, the run costs 0 GPU-hours; otherwise at most 6 GPU-hours to fill the missing rows. Then a CPU replay of under 1 hour and an audit of at most 200 answer pairs.
~~~

## Vote
The design is complete and executable, with known-answer tests and a computed power gate. The thread's only open question is now waiting on this run, so the next stage is A once results arrive. While this thread's ticket waits, the engine pauses its idea work, so voting P would only add ideas nobody can test yet. Priority stays normal: the result fixes T05's ASC-2 reader and informs T06, but the expected effect on utility is small, about 0.3 U.

```vote
next: A
focus: [C-0133, C-0134, C-0135, C-0136]
reason: "Analyze the CPU replay of the stop-at-agreement baseline on fresh MathConstruct attempts under the exact-text and benchmark-parser readers, which decides whether the baseline's reader handicaps it (C-0133), whether valid constructions make agreement rare but precise (C-0134), whether any gain is a fallback or false-merge artifact (C-0135), and whether wrong answers attract the majority (C-0136)."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: false
escalate_reason: ""
```
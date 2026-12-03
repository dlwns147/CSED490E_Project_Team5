# Stage D, final: thread T08 (C-0024: the answer reader is part of the policy)

## Summary
I designed one experiment: a CPU replay of the stop-at-agreement baseline ASC-2 on fresh MathConstruct attempts. The only GPU use is generating the panel, about 6.5 GPU-hours. ASC-2 stops when attempts 1 and 2 give the same answer and otherwise takes a third attempt. I rewrote the draft after the review. Of the ten review issues I accepted seven, accepted one in a modified form, and rebutted two in part (the details are in the response block at the end).

- **Readers.** There are three: the current shallow reader, a balanced-brace extraction reader, and a typed-object reader. This separates extraction from canonicalization.
- **Panel.** It is a fresh, fully logged generation. It does not depend on E-0101 (the fresh MathConstruct RESTART run in thread T05), whose stored answers are cut to their last 3,000 characters.
- **Order of steps.** Known-answer tests, then a dry run, then a power gate, and only then the full generation.
- **Status.** It is a pilot. No claim status changes; a successful pilot only nominates a confirmation.

Confidence: the design follows from the code reading and the review. No measurement was made in this stage, and all effect sizes are reasoning only. I did not run the readers myself, so no executable dry run exists yet. It is a hard gate in the prereg.

## Analysis

### What the code shows
- **Current reader and one-level regex.** The ASC-2 baseline reads answers as `re.sub(r"\s+","",RC.boxed(final))` and compares them as text [OBS:poc/restart_confirm_mc.py:29], [OBS:poc/gate_nc.py:137-142]. `RC.boxed` uses the regex `\\boxed\{((?:[^{}]|\{[^{}]*\})*)\}`, which allows one level of nested braces inside `\boxed{}` [OBS:poc/run_compute.py:228-230]. For `\boxed{\{\frac{1}{2},1\}}`, the group opened after `\` must contain no braces before it closes, but `\frac{` opens another, so the pattern cannot match that box. The reader then returns an earlier box or nothing. This is from reading the regex, not from a run. [INFER]
- **Benchmark parser.** The offline grader calls the problem's `parse_and_check` on the whole output [OBS:poc/tir_native.py:158-163]. That function first extracts the last boxed answer with balanced braces at any depth, then parses it into the problem's primitive type, then checks list depth. Only after that does it call `check` [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:244-257,320-361]. A reader that calls only the parse step never evaluates a constraint, so it is not a check under CHARTER §3e. [INFER]
- **Censoring and lost costs.** The generator grades the full output and then keeps only `final[-3000:]`. On an exception it writes `out_tokens: 0` [OBS:poc/tir_submit_fmt.py:82-90]. So stored rows cannot give exact replay, and stored costs may miss work that was actually done.

### Three readers, so each mechanism has its own contrast
All readers run on the same complete outputs. An answer's read is either a parsed value or the sentinel `FAIL`, which is distinct from valid empty or zero objects.

| Reader | Extraction | Equality | Role |
|---|---|---|---|
| R_T | the existing one-level regex | whitespace-stripped text | the baseline as implemented |
| R_B | balanced last-boxed extraction | the same text equality | isolates the extraction defect |
| R_C | balanced extraction plus the problem's `parse` (no `check`) | equality of one deterministic exact key | the canonical reader |

- **R_C key.** It is a type-tagged tuple. Ints are exact, Fractions are reduced, and floats use `float.hex`. Order and multiplicity are kept, and NaN counts as `FAIL`. One key defines stopping, plurality and the distinct-object counts. There is no tolerance in the primary analysis, because tolerance equality is not transitive and would not match the plurality key (accepted from the review).
- **R_S (descriptive only).** It is R_C with every list level sorted. It only locates candidate false merges for the audit.
- **Contrasts.** T→B is extraction. B→C is canonicalization and parseability. T→C is the registered primary.

### Model and the exact decomposition
- **Agreement event and fallback.** For a reader pair (agreement reader a, fallback reader g), let A_a be agreement between attempts 1 and 2 under reader a. The fallback attempt is chosen from reader outputs alone: the last attempt among 3, 2, 1 whose read is not `FAIL` under g, and attempt 1 if none parses. The offline label Y is fetched only after the index is chosen (this fixes the pseudocode bug the review found).
- **Value and cost.** V_ag is mean accuracy, V_ag = E[1_{A_a}·Y₂ + 1_{¬A_a}·Y_{L_g}], and K_a = E[K₁ + K₂ + 1_{¬A_a}·K₃] is mean tokens. Cost depends only on the agreement reader. [INFER]
- **Decomposition.** With T and C as the two readers, the accuracy change from R_T to R_C splits exactly (average of both orders, the reviewer's form) as Δa = φ_A + φ_F, where φ_A = ½[(V_CT−V_TT)+(V_CC−V_TC)] and φ_F = ½[(V_TC−V_TT)+(V_CC−V_CT)]. Both are reported as signed values. No ratio is defined when the denominator is zero. The same 2×2 is computed for T→B and B→C. [INFER]
- **Fallback gains are not artifacts by definition.** A better parser can legitimately change which attempt is last parsable. I separate three outcomes:
  - sound-equivalence stopping;
  - parseability-mediated selection;
  - invalid merging or grading.

  Only the last is called an artifact (accepted from the review).
- **Instrument check.** With exact keys and the full output, two R_C-merged attempts share one parse and so the same grader verdict, except for checker timeouts. The stored-string argument no longer applies. This is an instrument check. It does not establish equivalence under the specification, which is what the audit is for.
- **Size of the stake.** If Δstop = 0.10 and K₃ ≈ 5.3k tokens, ASC-2 saves about 0.53k tokens per problem, about +0.27 U. That is small. It still decides whether T05's registered "token upper limit < 0" comparison against ASC-2 is fair. [INFER]

### C-0134: estimands kept apart
The ledger registered a pooled comparison, namely agreement precision at least 5 points above one-attempt accuracy. Agreement is more common on easy problems, so that comparison is confounded by difficulty. I keep it descriptively and add a separately named endpoint, the **within-problem lift Λ**.
- **Definition.** For problem i and each agreement event e, take Y of the agreed answer minus the accuracy of the 3 attempts outside the pair. Average over events within a problem, then average over eligible problems with equal weight.
- **Eligibility.** A problem is eligible if it has at least one agreement event. Zero eligible problems makes Λ unestimable.
- **Distinct-object count.** Among problems with at least 3 valid attempts in the 4 plurality attempts, the share with at least 3 distinct valid R_C keys. This is reported as the selected population it is, and licenses no population claim.
- **Three findings that can coexist.** Scarcity of agreement, informativeness of agreement and construction diversity are separate findings. The experiment does not claim diversity causes scarcity.

### Power (rule 11), computed before generation
- **Primary endpoint.** d_i is the stop-rate difference between R_C and R_T for problem i, averaged over its 5 rotations. The bootstrap resamples source-problem clusters (`id.split("__")[0]`) with B = 20,000 and seed 20261207. MDE ≈ 2.80·s_D/√n.
- **Planning source.** The planning MDE comes from frozen code run on stored OWN-EF seeds 1–5, in the same prompt and with the same model. These are historical suffix rows. They are used only to plan, and no number from them enters a claim. The cluster count is read from the instance ids at that step. I could not count it in this session.
- **Illustration only.** If 15% of instances move by 0.6 on average, s_D ≈ 0.21, and with 276 instances the MDE is ≈ 0.036, or about 0.05 with a design effect of 2. That is below the predicted 0.10. This is an illustration, not the gate.
- **Gate.** If the planning MDE exceeds 0.08, the run stops as underpowered and no fresh generation is started.
- **Accuracy sub-endpoint.** The same planning step computes the half-width of the accuracy-difference interval (the registered equivalence is ±1 point). If it exceeds 1.0 point, the equivalence part is declared imprecise by design and cannot enter a nomination, and the report says so.

## Open questions
- **Source-problem cluster count and the planning MDE.** Not known yet. The planning step on stored seeds 1–5 prints both before any fresh row is generated.
- **Whether order-insensitive reading is correct for any problem.** That depends on each problem's statement. R_C keeps order and multiplicity, and R_S-only merges are audited separately, so this is measured and not assumed.
- **Whether the typed parser times out on any problem.** The step-1 tests and the dry run measure the timeout count, and a nonzero count is reported.

## Ranked shortlist
1. **The prereg below** (C-0133 against C-0134, with the C-0135 channel split). It costs about 6.5 GPU-hours and under 1 CPU-hour. It decides which reader ASC-2 should use in every T05 comparison.
2. **C-0136 on the same panel**, as a descriptive screen at no extra cost. It informs T06 only as a reason to run its own screen on Qwen3.
3. **C-0137 (OR reader feedback)** stays parked.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0148","kind":"observation","title":"Text reader cannot extract doubly nested boxed answers","statement":"The exact-text reader used by the MathConstruct ASC-2 baseline (RC.boxed in poc/run_compute.py) extracts a boxed answer with a regular expression that allows only one level of nested braces, whereas the benchmark's own parser extracts the last boxed answer with balanced braces at any depth, so by source reading an answer such as a set of fractions written as \\boxed{\\{\\frac{1}{2},1\\}} is read by the baseline as an earlier boxed expression or as empty while the offline grader parses it.","status":"observed","evidence":[{"type":"log","ref":"poc/run_compute.py:228-230 (one-level brace regex)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-361 (balanced last-boxed extraction in the benchmark parser)"}],"parents":["C-0024"],"predictions":["On a fresh fully logged gpt-oss-120b MathConstruct panel, some rows judged correct by the offline grader have an empty or different read under the existing text reader but a non-empty read under balanced extraction, and the reader-replay experiment reports their count."],"falsified_by":"A unit test shows the existing RC.boxed extracting a two-level nested boxed answer such as \\boxed{\\{\\frac{1}{2},1\\}} correctly, or the fresh panel contains no row whose existing-reader read differs from the balanced-extraction read.","source":"A"}
{"op":"update","id":"C-0133","notes":"Iteration 65 D (thread T08): the reader contrast is split into three readers on identical full outputs (existing shallow-brace text reader, balanced-extraction text reader, typed-object reader with one exact deterministic key) so extraction and canonicalization are separate contrasts. Pilot tier: no status change; a successful pilot only nominates a confirmation that must carry the full conjunction (stop-rate rise lower limit above 0 and point at least 0.10, accuracy difference inside plus or minus 1 point, token difference upper limit below 0, audit of newly merged pairs)."}
{"op":"update","id":"C-0134","notes":"Iteration 65 D (thread T08): the registered pooled comparison (agreement precision against pooled one-attempt accuracy, at least 5 points) is kept as a descriptive endpoint. Because agreement is more common on easy problems, a separately named within-problem lift is added: for each agreement event, the correctness of the agreed answer minus the accuracy of the problem's attempts outside the pair, averaged within problem and then over eligible problems with equal weights; undefined (unestimable) when no problem has an agreement event. The distinct-valid-object share is reported only for its selected population of problems with at least 3 valid attempts of 4."}
{"op":"update","id":"C-0135","notes":"Iteration 65 D (thread T08): 'artifact' is reserved for invalid merging or grading. A changed fallback attempt caused by better parsing is reported as parseability-mediated selection, not an artifact. The accuracy change is decomposed exactly into an agreement part and a fallback part by averaging both orders of the four mixed policies. Newly merged pairs, sorted-reader-only merges and changed selections are audited as separate strata with declared sampling probabilities and problem-clustered uncertainty. Pairs merged by the typed reader share one parse of the full output and hence one grader verdict except for checker timeouts, which is an instrument check and not specification-level equivalence."}
{"op":"update","id":"C-0136","notes":"Iteration 65 D (thread T08): descriptive screen only. Plurality is over the 4 attempts of seeds 41-44 under the typed reader with parse failures excluded and ties broken by the earliest attempt among tied classes; problems with all attempts unparsable are excluded; within-problem covariance uses 1/n normalisation; S(MAJ) is the mean over problems of Cov(plurality membership, validity) and S(GOLD) the mean of Var(validity); the ratio is unestimable when its denominator is zero. A screen on gpt-oss-120b attempts does not establish reward alignment for any other model or for an actual reinforcement-learning update, so Part B needs its own screen on the trained model before using it."}
```

```concept
flowchart LR
  P[MathConstruct problem] --> G["gpt-oss-120b, 5 fresh seeds, full output logged (changed)"]
  G --> F[full final text + usage]
  F --> RT[reader T: shallow regex, text equality]
  F --> RB["reader B: balanced extraction, text equality (changed)"]
  F --> RC["reader C: benchmark parse, exact key, no check (changed)"]
  RT --> ASC[ASC-2 stop / fallback]
  RB --> ASC
  RC --> ASC
  RC --> MAJ[plurality of 4, descriptive]
  ASC --> M["stop rate, accuracy, tokens, 2x2 decomposition"]
  O[offline grader] -.labels after selection.-> M
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): Reader replay of ASC-2 and plurality on a fresh fully logged MathConstruct panel (T08)

- Type: discriminative (pilot tier; Part A baseline validation; standard no-check setting (iii)). Pilot: no claim status changes (CHARTER §3c).
- Target claims: C-0133, C-0134, C-0135, C-0136 (also reports C-0148)
- Question (one sentence): On fresh fully logged gpt-oss-120b MathConstruct attempts, does reading answers with the benchmark's own validity-blind parser instead of the existing text reader change how often ASC-2 stops, and is any accuracy change due to sound agreement, to a different fallback attempt, or to invalid merges?
- Depends on: none. The panel is generated by this experiment's own entry point (seeds 41–45); E-0101 is neither required nor reused for claims.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0133: the text reader splits identical answers | Δstop_TC ≥ 0.10 with 95% lower limit > 0; ASC-2 accuracy difference interval inside ±1 point; ASC-2 token difference upper limit < 0; audit of newly merged pairs ≥ 98% equivalent | Δstop_TC 95% upper limit < 0.05 |
| C-0134: valid constructions really differ (rare but precise agreement) | stop rate under R_C with upper limit < 0.35; within-problem lift Λ lower limit > 0; pooled precision advantage ≥ 5 points (descriptive); among problems with ≥ 3 valid of 4 attempts, ≥ 50% have ≥ 3 distinct valid R_C keys (selected population) | stop rate under R_C with lower limit > 0.5, or Λ upper limit ≤ 0 |
| C-0135: gains come from invalid merging or grading | audit: ≥ 10% of newly merged pairs inequivalent under the problem statement, or instrument discordance among R_C merges (timeouts excluded) above 0 | audit upper limit < 5% inequivalent and zero non-timeout discordance |
| C-0136: wrong answers pile onto degenerate objects (descriptive screen) | degenerate plurality classes on ≥ 5% of problems with negative mean within-problem covariance, and S(MAJ)/S(GOLD) < 0.5 | degenerate share < 5%, or the ratio point estimate ≥ 0.8 |
| Trivial explanation: grading or parsing infrastructure | R_C parse timeouts > 1% of rows, or any known-answer test fails | none of these |

```predictions
setting: no_check
model_scope: gpt-oss-120b
family: MathConstruct (276 instances, mcong)
tier: pilot
claim_promotion: false
primary_metric: delta_asc2_stop_rate_RC_minus_RT
secondary_contrasts: [delta_stop_RB_minus_RT, delta_stop_RC_minus_RB]
planning_MDE_gate: 0.08
power_stop: "Stop before generating fresh rows if the planning MDE of the primary endpoint (problem-clustered paired bootstrap on stored seeds 1-5, frozen code) exceeds 0.08."
accuracy_equivalence_margin_points: 1.0
accuracy_equivalence_declared_imprecise_if_planned_halfwidth_gt_points: 1.0
C-0133:
  delta_stop_gte: 0.10
  delta_stop_lower_gt: 0
  asc2_accuracy_diff_interval_inside_points: [-1.0, 1.0]
  asc2_token_diff_upper_lt: 0
  audit_newly_merged_equivalent_gte: 0.98
  falsified_if_delta_stop_upper_lt: 0.05
C-0134:
  stop_RC_upper_lt: 0.35
  within_problem_lift_lower_gt: 0
  pooled_precision_advantage_points_gte: 5
  share_problems_3plus_distinct_valid_gte: 0.5
  falsified_if_stop_RC_lower_gt: 0.5
  falsified_if_lift_upper_lte: 0
C-0135:
  supported_if_inequivalent_merge_share_gte: 0.10
  falsified_if_inequivalent_merge_upper_lt: 0.05
  instrument_RC_merged_verdict_discordance_excluding_timeouts: 0
C-0136:
  degenerate_plurality_share_gte: 0.05
  degenerate_cov_mean_lt: 0
  S_MAJ_over_S_GOLD_lt: 0.5
  falsified_if_degenerate_share_lt: 0.05
  falsified_if_ratio_point_gte: 0.8
```

## Design
- **Manipulated variable:** the answer reader, at three levels on identical full outputs.
  - **R_T:** the existing reader, `re.sub(r"\s+","",RC.boxed(final))`, with the shallow regex, exactly as in poc/restart_confirm_mc.py:29.
  - **R_B:** balanced-brace last-boxed extraction at any depth, followed by whitespace-stripped text equality.
  - **R_C:** `cls.parse(final)` of the instance's MathConstruct class (balanced extraction, primitive type, list depth).
    - `check` and `check_with_timeout` are monkeypatched to raise, so any call fails the run.
    - Each call has a 10 s timeout. An exception, a timeout or NaN gives the sentinel `FAIL` (distinct from valid empty or zero objects), and timeouts are counted.
    - The key is a type-tagged tuple. Ints are exact, Fractions are reduced, floats use `float.hex`, order and multiplicity are kept. One key defines stopping, plurality and distinct-object counts. There is no tolerance in the primary analysis.
  - **R_S (descriptive):** R_C with every list level sorted by key. It only finds candidate false merges.
  - **Policy cells:** every (agreement reader, fallback reader) in {T,B,C}². The fallback attempt index is chosen from reader outputs only (last non-`FAIL` among attempts 3, 2, 1; attempt 1 if none). The offline label is read after the index is fixed.
- **Controlled variables:** the same rows, problems, seeds, rotations, token charges (generated output tokens, all attempts charged) and offline labels in every cell. The labels are grader verdicts on the full output. Generation does not depend on the reader, so the replay is exact on the realised pool (conditional replay lemma, C-0024 notes).
- **Strongest simple baselines (same rows, side by side):**
  - ONE (one attempt);
  - ASC-2 under R_T, which must reproduce the original implementation's ASC-2 on the same rows;
  - ALWAYS-SHORTER (two attempts, keep the shorter);
  - plurality of 4 under R_T and R_C.

  Each arm reports accuracy, mean output tokens, input tokens, active-parameter tokens (5.1B × output tokens) and U = 100·acc − 0.5·ktok. The report gives paired differences against ONE and against ASC-2 under R_T, plus a Pareto view.
- **Panel generation (this experiment's own entry point):**
  - A new wrapper around the frozen generation code stores the **full** `final` (no truncation) and per-request usage: input tokens, output tokens, retries, errors and finish reason.
  - Retries and failed requests keep their incurred tokens. Collection expense is reported separately from each replayed policy's consumed-attempt cost.
  - Instances: 276, clustered by source problem `id.split("__")[0]`. OWN-EF prompt, same decoding settings as E-0101.
  - Seeds 41–45 form the evaluation panel. Seeds 51–53 on 10 instances form the dry run, and those rows are not reused.
  - **Failure rule:** if more than 1% of instance×seed rows still fail after 2 retries, the run is INFEASIBLE. At or below 1%, the affected instances are excluded and a sensitivity analysis is reported.
- **Seeds:** 5 independent fresh generation seeds, 5 cyclic rotations per instance (a, b, c = seeds s, s+1, s+2 cyclic over 41–45). The rotations are overlapping views of one panel, not replications. The cluster bootstrap carries the uncertainty. Bootstrap B = 20,000, seed 20261207.
- **Known-answer / sanity tests (every one must pass before fresh rows are read):**
  1. **Replay identity:** ASC-2 under R_T reproduces the original ASC-2 (poc/restart_confirm_mc.py) accuracy and tokens on identical rows to 1e-12. It is run on stored seeds 1–5, with that comparison labelled historical.
  2. **Planted reformatting:** for each real problem class that exposes a reference solution, render it as plain text and with `\left[ 1 , 2 \right]`-style spacing. The test reports per class whether the rendering changed the text read, and passes only on classes where it did (the changed set is stated). R_C must merge all of those and R_T must split at least 25 of 30.
  3. **Planted order:** use only reference solutions where a permutation changes the object. R_C must merge 0 and R_S must merge all of them.
  4. **Planted nesting:** `\boxed{\{\frac{1}{2},1\}}`-style answers at depth 1, 2 and 3. R_T must fail to extract depth ≥ 2 (this tests C-0148), and R_B and R_C must extract all depths.
  5. **Planted covariance:** a synthetic 4-attempt population with known Cov(plurality, Y) and S(GOLD). The ratio is recovered exactly.
  6. **No-check assertion:** zero calls to `check` in the reader pass.
  7. **Sentinel:** a parsed empty list or scalar 0 is not treated as `FAIL`.
  8. **Selection blind to labels:** a test permutes the labels and confirms the chosen indices are unchanged.

## Metrics
- **Primary (C-0133):** Δstop_TC, the full-panel ASC-2 agreement-stop rate under R_C minus that under R_T. It is a per-problem mean over rotations, paired, with a problem-clustered 95% interval.
- **Mechanism contrasts:** Δstop_TB (extraction) and Δstop_BC (canonicalization and parseability), holding the fallback reader fixed.
- **Secondary:**
  - ASC-2 accuracy and token differences between readers, with problem-clustered intervals.
  - The exact 2×2 decomposition of Δa for T→C, T→B and B→C into φ_A (agreement part) and φ_F (fallback part), both signed. No ratio is defined when the denominator is zero.
  - Stop rate under R_C, and the C-0134 endpoints: the pooled precision against pooled one-attempt accuracy (descriptive), the within-problem lift Λ, and the distinct-valid-key share for its selected population.
  - C-0136 (descriptive): over the 4 plurality attempts of seeds 41–44 under R_C, with `FAIL` excluded and ties to the earliest attempt, report these in order:
    - the share of problems with a degenerate plurality class (frozen: an empty object, scalar 0, a flattened object whose elements are all equal, or flattened length below half that of the reference solution, the last used offline for labelling only);
    - problems with all attempts `FAIL`, which are excluded and counted;
    - S(MAJ) as the mean over problems of Cov(plurality membership, validity) with 1/n normalisation, S(GOLD) as the mean of Var(validity), and their ratio over problems with at least one valid and one invalid attempt (unestimable if the denominator is 0);
    - non-existence strings under R_T, reported descriptively.
- **Instrument checks:**
  - verdict discordance of R_C-merged pairs (expected 0 apart from timeouts);
  - the count of grader-correct rows with `FAIL` under R_C, and of rows whose R_T read differs from the R_B read;
  - parse timeouts;
  - rows per cell.
- **Traces:** finish reasons, cap hits, per-attempt output tokens, parse-failure shares under each reader, and K₃ on switched events.
- **Offline audit (Claude labels; Codex audits the labels and produces none):**
  - **Strata:** the audit has four strata:
    - S1a: pairs merged by R_B but not R_T;
    - S1b: pairs merged by R_C but not R_B;
    - S2: pairs merged only by R_S;
    - S3: attempts whose fallback selection changes between R_T and R_C.
  - **Sampling:** a stratum is a census if it has at most 100 items, and otherwise a simple random sample of 100 (seed 20261207) with the sampling probability recorded.
  - **Labels:** pairs are labelled equivalent or inequivalent under the problem statement, with the reason recorded. S3 items are labelled by whether the old read was a misextraction of the attempt's final answer.
  - **Estimation:** estimates use stratum weights N_h/n_h and a problem-clustered bootstrap with the sampling probabilities held fixed, and each stratum is reported separately.

## Decision rule (outcome → next action)
No row changes a claim's status; each outcome only records what the pilot shows and what to nominate.

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Planning MDE > 0.08, or planned accuracy half-width > 1 point makes the equivalence part imprecise by design | underpowered (the second case limits the nomination) | none; imprecise by design, so redesign or narrow the nomination | P: redesign |
| Any known-answer test fails, the dry run fails, or > 1% of rows fail after retries | infeasible as designed | none | fix the code or logging, re-run the tests |
| Δstop_TC ≥ 0.10 with lower limit > 0, accuracy inside ±1, token upper limit < 0, audit ≥ 98% equivalent | the reader handicaps ASC-2 | none (pilot) | nominate a confirmation of C-0133; hand R_C to T05 as ASC-2's reader beside R_T |
| Δstop_TC lower limit > 0 but audit ≥ 10% inequivalent in S1 | invalid merging inflates the gain | none | T05 reports both readers; A analyses the merges |
| Δstop_TC lower limit > 0 and the fallback part φ_F carries more than half of the signed accuracy change | parseability-mediated selection (not an invalid merge) | none | report as parseability-mediated; T05 reports both readers |
| Δstop_TC upper limit < 0.05 | the reader is not the bottleneck | none | T05 keeps R_T |
| Stop rate under R_C upper < 0.35, Λ lower > 0, ≥ 50% of the selected problems with ≥ 3 distinct valid keys | agreement is rare but informative | none | nominate a confirmation of C-0134; tell T05 and T06 |
| Stop rate under R_C lower > 0.5, or Λ upper ≤ 0 | agreement is common, or uninformative | none | P |
| Degenerate share ≥ 5%, negative covariance, ratio < 0.5 | plurality reward misaligned on this model | none | tell T06 to run its own screen on the trained model |
| Degenerate share < 5% or ratio ≥ 0.8 | no degenerate attractor on this model | none | tell T06 (its own screen is still required) |
| Any interval spans both thresholds | imprecise (ran, but cannot decide) | none | A records it as imprecise |

## Budget
- Max GPU-hours: ≈ 6.5 (5 seeds × 276 instances ≈ 7.3M tokens, plus the 10-row dry run). The per-experiment cap is 16 GPU-hours.
- CPU: under 1 CPU-hour (about 1,380 parses per reader and 4 bootstraps). Claude audit: at most 400 items.
- Max wall-clock: 12 h, including generation on the gpu-server lanes.

## Pseudocode
```
# step 0 (CPU, stored rows): known-answer tests KA1..KA8; any fail -> STOP INFEASIBLE
# step 1 (GPU, tiny): dry run = 10 instances x seeds 51-53 through the new logging wrapper;
#   check full final stored, usage/retry/error fields present, reader pass runs, no check() call; fail -> STOP INFEASIBLE
# step 2 (CPU): planning power on stored OWN-EF seeds 1-5 (historical suffix, planning only, never in a claim):
#   MDE(delta_stop_TC), halfwidth(acc diff), halfwidth(token diff), cluster count;
#   if MDE > 0.08: STOP UNDERPOWERED (no fresh generation)
# step 3 (GPU): generate seeds 41-45 for 276 instances with the logging wrapper; failures retried twice, usage kept;
#   if >1% rows fail: STOP INFEASIBLE; else exclude and report
# step 4 (CPU): reads, per row, from full final
rT = ws_strip(RC.boxed_shallow(final)); rB = ws_strip(boxed_balanced(final)); rC = timeout(10s, cls.parse(final)) -> key or FAIL
for each instance i, rotation s (a,b,c = seeds s, s+1, s+2 cyclic over 41..45):
  for (agreeR, fallR) in {T,B,C} x {T,B,C}:
    A = readable(a, agreeR) and key(a, agreeR) == key(b, agreeR)
    idx = 2 if A else last_index_in(3,2,1; readable(., fallR)) or 1      # reader outputs only
    y = label[idx]; k = tok[1] + tok[2] + (0 if A else tok[3])            # label read after idx is fixed
  ONE, ALWAYS-SHORTER as in E-0101
plurality over seeds 41..44 under R_T and R_C (FAIL excluded, ties -> earliest attempt among tied classes)
# step 5 (CPU): endpoints with problem-clustered paired bootstrap (B=20000, seed 20261207)
delta_stop (TC, TB, BC), delta_acc, delta_tok, 2x2 decomposition (phi_A, phi_F), stop_RC, lift Lambda,
pooled precision vs accuracy, distinct-valid share, S(MAJ)/S(GOLD), degenerate share, censoring/FAIL shares, timeouts, discordance
# step 6: export audit strata S1a,S1b,S2,S3 -> Claude labels (census <=100 else seeded sample) -> weighted estimates + clustered interval
# step 7: write results.md (all arms side by side: accuracy, tokens, input tokens, active-param tokens, U, Pareto), jobs.jsonl; clean gpu-server temp files
```
~~~

~~~brief
**What changed.** The reader question now has a runnable design, and reading the code showed that the current answer reader probably cannot extract answers whose braces are nested two levels deep, which the benchmark's own parser handles.
**Question.** On MathConstruct, is the stop-when-two-attempts-agree baseline (ASC-2) held back by how it compares answers, by valid constructions that really differ, or would a better reader only look better through artifacts?
**Result.** One pilot experiment, about 6.5 GPU-hours to generate fresh, fully logged attempts (5 seeds, 276 problems) and under 1 CPU-hour to analyse them. It replays ASC-2 and plurality voting under three readers: the current one, one that only fixes brace nesting, and one that uses the benchmark's own parser without running its validity checker. That separates "wrong extraction" from "wrong equality". It splits any accuracy change into real agreement and a different fallback attempt. It also audits the newly merged answer pairs by hand and checks whether wrong answers pile onto trivial objects (descriptive only).
**Why we think so.** Reasoning plus reading the code. No measurement has been made yet.
**What would prove it wrong.** A rise in stop rate whose upper limit is below 5 points kills the reader explanation. An audit finding that 10% or more of newly merged pairs are really different answers would mark any gain as an artifact.
**Disagreements.** The reviewing model rejected the first draft on ten points. We accepted seven, accepted one in modified form, and argued two in part: where the full-output logging and the dry run belong, and why a changed fallback is not automatically an artifact.
**Next.** Run the code tests and a 10-problem dry run, then the planning power check (the run stops if the detectable stop-rate change exceeds 8 points), then generate the panel. A pilot changes no claim status.
~~~

## Response to the review

```response
- issue: "Extraction and canonicalization are changed together, and tolerance-based float equality is not a reliable canonical partition."
  decision: accept
  reason: "I add the balanced-extraction text reader between the existing and typed readers, so T→B isolates extraction and B→C isolates canonicalization. All stopping, plurality and distinct-object counts now use one exact deterministic type-tagged key with no tolerance in the primary analysis."
- issue: "Stored answers are truncated to the last 3,000 characters after grading, so the censoring screen cannot establish replay validity."
  decision: accept
  reason: "I could not recover full outputs for E-0101's rows, so the primary panel is a fresh generation (seeds 41–45) through a wrapper that stores the full final and per-request usage. Suffix-only stored rows are used only for planning power and the replay-identity test, labelled historical, and no experiment depends on E-0101."
- issue: "The fallback pseudocode can branch on correctness, and parse failure is not distinguished from parsed zero or empty objects."
  decision: accept
  reason: "The fallback index is now chosen from reader outputs alone (last non-FAIL of attempts 3, 2, 1, else attempt 1) and the label is read only afterwards; a dedicated FAIL sentinel is distinct from valid empty or zero objects. Known-answer tests 7 and 8 check the sentinel and the label-blind selection."
- issue: "The C-0134 within-problem lift changes the registered estimand and lacks weighting and empty-denominator conventions."
  decision: accept
  reason: "I keep the registered pooled comparison as a descriptive endpoint and register the lift separately, frozen as equal weight per eligible problem with the 3 attempts outside the pair as reference, unestimable when no problem has an agreement event. The distinct-key share is reported for its selected population only."
- issue: "Parser agreement does not rule out specification errors, fallback gains are not inherently artifacts, and the audit mixes distinct populations."
  decision: accept
  reason: "The outcomes are now separated into sound-equivalence stopping, parseability-mediated selection and invalid merging, and only the last is called an artifact. I use the reviewer's exact four-policy decomposition (φ_A, φ_F, signed). The audit has four strata (extraction merges, canonicalization merges, sorted-reader-only merges, changed selections) with declared sampling probabilities and problem-clustered uncertainty."
- issue: "Executable dry-run evidence and computed endpoint-specific power are absent, and generation precedes the power gate."
  decision: alternative
  reason: "This stage may not write code or run the experiment, so no dry run can be supplied now; the reviewer's own premise that Claude supplies the executable is met by making it a hard gate. I reordered the steps to known-answer tests, a 10-row dry run through the new logging wrapper, planning power on stored seeds 1–5, and only then the full generation, with the planned accuracy and token half-widths computed too. I rewrote tests 2 and 3 so they use only classes where the manipulation changes the text or the object. A disjoint fresh calibration of full size would cost about as much as the evaluation itself, so the dry run uses distinct seeds and rows that are not reused."
- issue: "The generator can erase incurred token costs on exceptions, so recorded output tokens alone do not support fully charged comparisons."
  decision: accept
  reason: "The wrapper records input and output usage, retries, errors and finish reasons per request and keeps the tokens of failed requests. Collection expense is reported separately from each replayed policy's consumed-attempt cost, and a failure rate above 1% of rows makes the run infeasible."
- issue: "Pilot claim promotion contradicts the declared tier, the decision table drops required conditions, and C-0138 is already allocated."
  decision: accept
  reason: "Every outcome row now says that no claim status changes, and positive outcomes only nominate a confirmation that must carry the full conjunction of conditions. The ledger index already lists claims through C-0147 even though Run info gives C-0143 as the next free id, so the new observation is C-0148 and the engine should confirm that id is free. The prereg is self-contained, with its own generation entry point and budget."
- issue: "The plurality covariance screen lacks complete conventions and cannot establish training benefit for another model."
  decision: accept
  reason: "Plurality membership, the all-FAIL case, ties, covariance normalisation (1/n) and the zero-denominator case are frozen, and the screen is explicitly descriptive. The notes tell T06 that its own screen on the model it trains is still required before the screen justifies any training."
- issue: "Merged answers sharing a grader verdict does not hold for the proposed implementation, because of tolerance equality and the truncated stored string."
  decision: rebut
  reason: "With exact keys and the full output, two attempts merged by the typed reader share one parse and therefore one verdict, except for checker timeouts, so the claim holds for the revised design. I demote it to an instrument check that is expected to be zero, and specification-level equivalence is left to the audit."
```

## Vote
The design is complete and gated by computed power and known-answer tests. This thread has nothing more to design while its ticket runs, so the next stage is A once results arrive. The result fixes which reader T05 should use for ASC-2 and informs T06, but the expected effect on U is small, about 0.3.

```vote
next: A
focus: [C-0133, C-0134, C-0135, C-0136]
reason: "Analyze the fresh, fully logged MathConstruct replay of the stop-at-agreement baseline under the existing text reader, a balanced-extraction reader and the benchmark's own parser, which decides whether the baseline's reader handicaps it (C-0133), whether valid constructions make agreement rare but informative (C-0134), whether a gain comes from invalid merges or only from a different fallback attempt (C-0135), and whether wrong answers attract the plurality (C-0136)."
est_cost_gpu_h: 6.5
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
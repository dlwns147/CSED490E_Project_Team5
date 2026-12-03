# Stage P, thread T08: is the agreement baseline's answer reader fair? (C-0024)

## Summary
I re-proposed the experiment for the four live hypotheses about how the stop-at-agreement baseline ASC-2 reads MathConstruct answers. ASC-2 takes two attempts, stops if their answers agree, and otherwise buys a third. The design was rebuilt around what I found by reading the generator code. In the OWN-EF generator, which produces the fresh MathConstruct attempts used by thread T05, every submitted final answer is `\boxed{<string built by the session's own code>}`. The submission has already been put through the benchmark's format parser, and that parser was fed back to the model [OBS:poc/tir_submit_fmt.py:16-21,59-65]. This has three consequences:
- A plain "the text reader is already nearly canonical" explanation (new boring hypothesis C-0149) becomes the most likely prior. [INFER]
- Storing only the last 3,000 characters loses an answer only when the answer is longer than about 2,990 characters, and those rows can be identified exactly. So the replay can run on E-0101's existing fresh rows at 0 GPU-hours instead of a 6.5 GPU-hour new panel. [INFER]
- The reference-dependent schema issue that the reviewer raised applies to the generator itself, not only to the reader (new observation C-0150). [OBS]

All six blocking or claim-level issues from the iteration-65 review are addressed below, except one structural one: P cannot produce executable dry-run artifacts. I escalate that one. Confidence: the code reading is direct, and every effect size is reasoning only.

## Analysis

### What the code shows (new this iteration)
- **Submitted answers are code strings in a fixed format.** In `tir_submit_fmt.solve`, a submission becomes `cand = "\\boxed{" + s + "}"`, where `s` is the string the session's own Python passed to `submit`. It is accepted only if `prob.parse(cand)` succeeds; otherwise the parser's error message goes back to the model, at most `FMT_TRIES = 2` times [OBS:poc/tir_submit_fmt.py:16-21,57-65]. Two attempts that compute the same object through similar Python code are therefore likely to print the same text. That makes it unlikely that text equality splits many truly identical objects, which is what C-0133 needs. [INFER]
- **Reference-derived format feedback reaches the model at answer time.** `Problem.parse` derives the primitive type and the list depth from `config.original_solution`. Its error message ("Could not match the list depth of expected answer …") can expose the expected depth [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-336]. That message is returned to the model [OBS:poc/tir_submit_fmt.py:64-65]. It reveals format, not validity, so it is not a check under CHARTER §3e, but it is information beyond "problem plus traces". It applies to every OWN-EF arm: ONE, ASC-2, RESTART and E-0101. [INFER] Recorded as C-0150, and T05 should know about it.
- **Truncation can be identified exactly.** Stored `final` is `final[-3000:]` [OBS:poc/tir_submit_fmt.py:87]. A row is possibly censored only if `len(final) == 3000`. Every shorter row holds the complete final answer. Recorded as C-0151.
- **The shallow regex (C-0148) is reasoning only.** `RC.boxed` allows one level of nested braces and returns the last match [OBS:poc/run_compute.py:228-230]. Code-printed Python strings such as `[[1, 2], [3, 4]]` or `{1, 2}` sit at depth ≤ 1 inside `\boxed{}`, so the defect should matter only for LaTeX submissions or deeper Python sets. [INFER] I did not run the unit test, because the sandbox command was not approved. The unit test is known-answer test 4 of the prereg.

### The competing hypotheses (targets plus one new boring one)
| ID | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0149 (new, boring) | Code-built, parser-checked submissions make text equality nearly canonical | split rate (pairs equal under the reference-free reader R_G but split by text R_T) < 0.05, and Δstop_TG upper limit < 0.05 | **high**: follows from the code above [INFER] |
| C-0133 | Text equality splits identical objects | Δstop_TG ≥ 0.10 with lower limit > 0; tokens fall | low–moderate [INFER] |
| C-0134 | Valid constructions genuinely differ, so agreement is rare but precise | stop rate under R_G < 0.35, pooled precision ≥ one-attempt accuracy + 5 points; many distinct valid keys | moderate (MathConstruct verifies constructions, not a fixed answer [FACT:arXiv:2502.10197]) |
| C-0135 | Any reader gain comes from invalid merges | ≥ 10% of newly merged pairs inequivalent | low under exact keys [INFER] |
| C-0136 | Wrong answers pile onto degenerate objects | degenerate plurality on ≥ 5% of instances, S(MAJ)/S(GOLD) < 0.5 | unknown [SPEC] |

C-0149 and C-0134 are compatible: agreement can be rare and the reader can still be harmless. C-0149 and C-0133 are mutually exclusive on Δstop.

### Discrimination table
| | Δstop_TG | split rate | stop rate under R_G | pooled precision − accuracy | audit inequivalent share | degenerate share |
|---|---|---|---|---|---|---|
| C-0149 | < 0.05 | < 0.05 | any | any | any | any |
| C-0133 | ≥ 0.10 | high | higher | any | < 5% | any |
| C-0134 | any | any | < 0.35 | ≥ +5 points | any | any |
| C-0135 | > 0 | any | any | any | ≥ 10% | any |
| C-0136 | any | any | any | any | any | ≥ 5% |

**The most discriminating measurement per GPU-hour** is the split rate plus Δstop_TG on existing E-0101 rows. It costs 0 GPU-hours and separates C-0149 from C-0133 directly. The other columns come from the same CPU pass.

### How each review issue is addressed
1. **Executable evidence absent.** Partly addressed. The design needs no generation now (0 GPU-hours), and the power gate is analytic, computed below from a label-free count. The frozen command, the known-answer test outputs and the dry run still cannot exist at stage P. I make them queue step 0 with hard stops, and I escalate (see the vote).
2. **Failed requests became exclusions.** Every planned instance is retained. An attempt whose request failed (`finish` starts with `error`) is an observed attempt with read `FAIL` under every reader and the offline label it got. Its recorded `out_tokens = 0` is treated as unknown cost, not zero. If any consumed attempt has unknown cost, token contrasts are reported as lower bounds and no fully charged token claim is made.
3. **C-0134 weighting.**
   - Unit and weights: the unit is the instance (276). Events are averaged within an instance, and instances get equal weight.
   - Bootstrap: it resamples source-problem clusters (`id.split("__")[0]`) and recomputes the same estimator.
   - Falsifier: the registered pooled-precision falsifier stays as the claim's falsifier.
   - Lift: the within-instance lift is reported separately, with no status mapping.
4. **Audit population.**
   - Primary population: rotation pairs merged by R_G and not merged by R_T, partitioned by the intermediate reader R_B.
   - Lost agreements (merged by R_T but not by R_G): a separate census.
5. **Audit uncertainty.** Census if the population has ≤ 200 unique text pairs. Otherwise a simple random sample of 200, with the exact finite-population (hypergeometric) one-sided 95% upper bound on the inequivalent count. That bound is positive even when 0 errors are observed. A bound that cannot meet a threshold is reported as unresolved.
6. **Reference-dependent schema.** The runtime reader R_G uses only the attempt text: balanced last-box extraction, a frozen LaTeX normalisation, and exact parsing into a type-tagged nested key. The benchmark parser (R_P, which needs `original_solution`) runs only offline and is reported descriptively.
7. **C-0136 conventions.**
   - Parse failures (`FAIL`) are excluded.
   - Parsed empty objects are included and count as degenerate. The ledger statement is updated to match.
   - The overall ratio S(MAJ)/S(GOLD) over mixed instances is the registered endpoint. Covariance on degenerate-plurality instances is reported separately.

### Power (rule 11), computed without reading any outcome
- **Stop-rate endpoint.** Let d_i be instance i's stop-rate difference (R_G minus R_T, averaged over rotations).
  - If the reader only adds merges, d_i ∈ [0,1], so Var(d) ≤ Δ(1−Δ), which is 0.09 at the predicted Δ = 0.10 (s_D ≤ 0.30).
  - Worst case, with perfect correlation within source problems, the effective n equals the number of clusters G. Then MDE = 2.80·0.30/√G, which is ≤ 0.10 if and only if G ≥ 71.
  - Lost agreements add 2λ to E|d|, where λ is the share of lost agreements, and they are counted.
  - Gate: a cluster count below 71 makes the run underpowered, and it stops. The count comes from instance ids, with no labels or reads involved. MathConstruct has 121–126 base problems [FACT:arXiv:2502.10197], so the gate likely passes. [INFER]
- **Accuracy endpoint.** Accuracy changes only on the fraction π of instances whose ASC-2 decision changes. At π = 0.1 and G = 100, the worst-case 95% half-width is about 6 points. **So the ±1-point accuracy-equivalence clause of C-0133 cannot be decided at this size.** It is removed from the pilot's criteria and reported with its interval.
- **Derived accuracy prediction.** Under sound merges, Δacc = E[1{new stop}·(Y₂ − Y_L)], where Y₂ is the correctness of the agreed (second) attempt and Y_L the correctness of the fallback attempt it replaces. Tokens fall by Δstop·E[K₃], where K₃ is the token count of the third attempt, so the token clause follows from the stop clause.

### Size of the stake
On MathConstruct, one attempt costs about 5.3k tokens (stored ONE, directive of 12-02). A 0.10 rise in stop rate saves about 0.53k tokens per problem, about +0.27 U. This thread cannot produce a headline method. Its value is fixing the reader for T05's ASC-2 comparisons. After this replay the thread should close. [INFER]

## Open questions
- **Are E-0101's rows (`tirsubf_OWN_mcong_medium_s21..25.jsonl`) on gpu-server?** They are not under this host's `results/x44`. The cheapest check is `ls`/`wc -l` on gpu-server (step 0). If they are missing, the run is infeasible as designed and goes to D.
- **What is the source-problem cluster count?** It is read from ids in step 0.
- **Does C-0150's format feedback differ between arms of T05?** Every OWN-EF arm shares it, so within-generator comparisons stay fair. Comparisons with non-OWN-EF baselines such as PHP would not be fair. T05 should state this.

## Ranked shortlist
1. **Prereg below:** a 0-GPU reader replay on E-0101 rows. It separates C-0149 from C-0133, measures C-0134, audits for C-0135 and screens C-0136.
2. **C-0150 to T05:** a disclosure, at no cost.
3. **After the result:** close T08. C-0137 (the reader in the OR word-problem PHP loop) stays parked.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0149","kind":"hypothesis","title":"Code-built submissions make text equality canonical","statement":"On MathConstruct OWN-EF attempts by gpt-oss-120b in the no-check setting, the submitted answer is the boxed string printed by the session's own code and accepted only after the benchmark format parser reads it, so equal construction objects are almost always written as identical text and a reference-free canonical-object reader raises the ASC-2 agreement-stop rate by less than 0.05 over whitespace-stripped text equality.","status":"hypothesized","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:57-65 (final = boxed code-submitted string after parser acceptance)"}],"parents":["C-0024"],"predictions":["On E-0101's fresh OWN-EF rows (seeds 21-25, 276 instances), the share of rotation pairs equal under the reference-free reader but unequal under whitespace-stripped text is below 0.05, and the source-clustered 95% upper limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is below 0.05."],"falsified_by":"The source-clustered 95% lower limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is at least 0.05, or the lower limit of the text-split share among reference-free-equal pairs is at least 0.10.","source":"A"}
{"op":"add","id":"C-0150","kind":"observation","title":"OWN-EF feeds reference-derived format errors to model","statement":"The OWN-EF MathConstruct generator (poc/tir_submit_fmt.py) runs the benchmark parser on each submission at answer time and returns its error message to the model up to two times, and that parser derives the expected primitive type and list depth from the problem's reference solution, so every OWN-EF arm (one attempt, ASC-2, RESTART, E-0101) receives reference-derived format information beyond the problem and its own traces, though never a validity verdict.","status":"observed","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:16-21,59-65"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-336"}],"parents":["C-0024"],"predictions":["A code search of the OWN-EF entry points shows prob.parse called on submissions before the final answer is fixed, and the returned message can contain the expected list depth."],"falsified_by":"The OWN-EF runs used for E-0101 were produced with FMT_TRIES=0 or with a parser that does not read the reference solution.","source":"A"}
{"op":"add","id":"C-0151","kind":"observation","title":"Stored OWN-EF finals are censored only when long","statement":"The OWN-EF generator stores the last 3,000 characters of a final answer that, when submitted, is exactly the boxed code-submitted string, so a stored MathConstruct row is possibly censored only if its stored final is exactly 3,000 characters long, and every shorter stored final is complete.","status":"observed","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:59-62,69-73,87"}],"parents":["C-0024"],"predictions":["In E-0101's rows, rows with a stored final of exactly 3,000 characters are rare, and the reader replay reports their count and a sensitivity analysis treating them as unreadable."],"falsified_by":"A row shorter than 3,000 characters whose stored final differs from the generator's in-memory final, shown by regenerating one seed's rows with full logging.","source":"A"}
{"op":"update","id":"C-0133","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, the stop-at-agreement baseline ASC-2 decides agreement by exact equality of whitespace-stripped boxed text, which splits one construction written in different forms, so a frozen reference-free canonical-object reader (balanced last-box extraction, frozen LaTeX normalisation and exact parsing into a type-tagged nested key, using only the attempt text) raises the full-panel agreement-stop rate by at least 0.10 and lowers ASC-2 tokens, provided the newly merged pairs are true equivalences.","notes":"Iteration 70 P (thread T08): the runtime reader no longer uses the benchmark parser, which reads the reference solution; that parser is offline and descriptive only. The one-point accuracy-equivalence clause is removed because its worst-case pilot half-width is about 6 points; under sound merges the accuracy change equals the mean over new stops of the agreed-answer correctness minus the fallback correctness and is reported with its interval. C-0149 is the competing boring explanation."}
{"op":"update","id":"C-0134","notes":"Iteration 70 P (thread T08): the unit is the MathConstruct instance; agreement events are averaged within an instance and instances get equal weight, with source problems resampled in the bootstrap. The registered falsifier (stop-rate lower limit above 0.5, or pooled agreement precision not above pooled one-attempt accuracy) is kept; the within-instance lift is a separate descriptive endpoint with no status mapping."}
{"op":"update","id":"C-0135","notes":"Iteration 70 P (thread T08): the audit population is exactly the rotation pairs merged by the reference-free reader and not by the text reader, partitioned by the balanced-extraction text reader; lost agreements are censused separately. A census is used up to 200 unique text pairs, otherwise a 200-pair simple random sample with an exact hypergeometric one-sided 95% upper bound that stays positive when no error is observed; an offline grader verdict that differs between merged attempts counts as inequivalent."}
{"op":"update","id":"C-0136","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (parsed empty objects, scalar zero, all-equal elements, or declared non-existence), so with four attempts read by a reference-free canonical reader, unparsable reads excluded, parsed empty objects included and ties broken by earliest attempt, degenerate plurality classes occur on at least 5% of instances, plurality membership covaries negatively with offline validity on those instances, and the replicator-covariance ratio S(MAJ)/S(GOLD) over instances with mixed validity is below 0.5.","notes":"Iteration 70 P (thread T08): the overall ratio is the registered endpoint; covariance on degenerate-plurality instances is reported separately; the reference-length criterion for degeneracy is dropped. Descriptive screen on gpt-oss-120b only; T06 must screen its own trained model."}
```

```refs-jsonl
{"id":"arXiv:2305.11860","title":"Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
```

```matrix-csv
arXiv:2305.11860,"Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs","self-consistency sampling with adaptive stopping on reasoning and code datasets","answers comparable by an equality function; majority stability signals correctness","stop sampling once the vote distribution is stable","empirical, 17 datasets, 3 LLMs","answer equality ill-defined when valid outputs are many distinct objects","closest prior form of ASC-2; our question is how the equality function itself changes stopping on construction problems"
```

```concept
flowchart LR
  R["E-0101 fresh OWN-EF rows, seeds 21-25"] --> F[stored final, censoring flag]
  F --> T[R_T: shallow regex + text]
  F --> B["R_B: balanced extraction + text (changed)"]
  F --> G["R_G: reference-free exact key (changed)"]
  T --> A[ASC-2 stop / fallback 3x3 cells]
  B --> A
  G --> A
  G --> M[plurality of 4, descriptive]
  A --> E["stop rate, split rate, tokens, decomposition"]
  O[offline grader + Claude audit] -.after selection.-> E
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): reference-free reader replay of ASC-2 on E-0101's fresh MathConstruct rows (T08)

- Type: discriminative, pilot tier, Part A baseline validation, standard no-check setting (iii). No claim status changes; a positive outcome only nominates a confirmation.
- Target claims: C-0149, C-0133, C-0134, C-0135, C-0136 (also reports C-0148, C-0151).
- Question: On E-0101's fresh OWN-EF gpt-oss-120b MathConstruct attempts, does a reference-free canonical reader make ASC-2 stop more often than the existing text reader, and are any new merges true equivalences?
- Depends on: none (uses existing E-0101 rows; if they are absent, the run is INFEASIBLE and goes to D).

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0149 text already canonical | split rate < 0.05 and Δstop_TG upper limit < 0.05 | Δstop_TG lower ≥ 0.05 or split-rate lower ≥ 0.10 |
| C-0133 text splits identical objects | Δstop_TG ≥ 0.10 with lower > 0; token difference upper < 0; audit upper bound on inequivalent share < 5% | Δstop_TG upper < 0.05 |
| C-0134 rare but precise agreement | stop rate under R_G upper < 0.35; pooled precision − pooled one-attempt accuracy ≥ 5 points | stop rate lower > 0.5, or pooled precision not above accuracy |
| C-0135 invalid merges | inequivalent share among primary-audit pairs ≥ 10% | exact upper bound < 5% |
| C-0136 degenerate plurality (descriptive) | degenerate share ≥ 5% and ratio < 0.5 | share < 5% or ratio point ≥ 0.8 |
| Infrastructure artifact | any known-answer test fails, or > 1% of rows censored | none |

```predictions
setting: no_check
model_scope: gpt-oss-120b
family: MathConstruct (276 instances, mcong; E-0101 OWN-EF seeds 21-25)
tier: pilot
claim_promotion: false
gpu_hours: 0
primary_metric: delta_asc2_stop_rate_RG_minus_RT
power_gate: "Stop as UNDERPOWERED if the number of source-problem clusters is below 71 (worst-case MDE 2.80*0.30/sqrt(G) > 0.10)."
C-0149: {split_rate_lt: 0.05, delta_stop_upper_lt: 0.05, falsified_if_delta_stop_lower_gte: 0.05, falsified_if_split_rate_lower_gte: 0.10}
C-0133: {delta_stop_gte: 0.10, delta_stop_lower_gt: 0, token_diff_upper_lt: 0, audit_inequivalent_upper_lt: 0.05, falsified_if_delta_stop_upper_lt: 0.05}
C-0134: {stop_RG_upper_lt: 0.35, pooled_precision_minus_accuracy_points_gte: 5, falsified_if_stop_RG_lower_gt: 0.5, falsified_if_pooled_precision_not_gt_accuracy: true}
C-0135: {supported_if_inequivalent_share_gte: 0.10, falsified_if_exact_upper_lt: 0.05}
C-0136: {degenerate_share_gte: 0.05, ratio_lt: 0.5, falsified_if_share_lt: 0.05, falsified_if_ratio_point_gte: 0.8}
```

## Design
- **Data.** E-0101 rows `tirsubf_OWN_mcong_medium_s{21..25}.jsonl` (gpu-server `results/x44`), 276 instances × 5 seeds, every instance retained. Clusters are source problems, `id.split("__")[0]`. These rows are fresh generation that the directive of 12-03 explicitly lists as usable.
- **Manipulated variable: the agreement and fallback reader.**
  - R_T: `re.sub(r"\s+","",RC.boxed(final))`, the existing reader.
  - R_B: balanced last-box extraction plus whitespace-stripped text.
  - R_G: balanced last-box extraction, then a frozen normalisation (drop `\left`, `\right`, `\,`, `\!` and spaces; `\dfrac`/`\tfrac`→`\frac`; `\frac{a}{b}`→`a/b`; `\{ \}`→set brackets). It then parses exactly into a type-tagged nested key: integers exact; fractions and decimals as reduced `Fraction`; `(`/`[` as sequence, `{` as set with order kept; anything else gives `FAIL`. It uses the attempt text only and no reference.
  - R_S: R_G with every level sorted, descriptive only, used to find candidate false merges.
  - R_P: the benchmark `parse` (reference-dependent), offline and descriptive only.
- **Policy cells.** Every (agreement reader, fallback reader) in {T,B,G}². ASC-2 with a,b,c = seeds s, s+1, s+2 cyclic over 21–25, giving 5 rotations. Agreement means a and b are both non-`FAIL` with equal keys. Otherwise the answer is the last non-`FAIL` attempt among c, b, a (attempt a if none). The label is read only after that index is fixed.
- **Failed and censored rows.**
  - A row with `finish` starting with `error` is a `FAIL` attempt with its recorded label, and its cost is unknown. Any consumed unknown-cost attempt turns token contrasts into lower bounds.
  - A row with `len(final) == 3000` is flagged as censored. The primary analysis reads it as is; the sensitivity analysis sets it to `FAIL` under all readers. More than 1% censored rows makes the run INFEASIBLE.
- **Baselines (same rows, side by side).** ONE, ASC-2 under R_T (must reproduce `poc/restart_confirm_mc.py`'s ASC-2 exactly), ALWAYS-SHORTER, plurality-of-4 (seeds 21–24) under R_T and R_G. Each reports accuracy, mean output tokens, active-parameter tokens (5.1B × output tokens) and U, with paired differences against ONE and against ASC-2 under R_T, plus a Pareto view. Input tokens are not stored in these rows, which is stated as a limitation shared with T05.
- **Seeds and statistics.** 5 fresh generation seeds, with rotations as overlapping views, not replications. The instance is the unit, with equal weight. Paired source-cluster bootstrap, B = 20,000, seed 20261207.
- **Known-answer tests (step 0, all must pass before any label is read):**
  1. Replay identity with E-0101's own ASC-2 (to 1e-12).
  2. Formatting: for 30 synthetic objects printed as Python repr and as spaced LaTeX, R_G merges all and R_T splits all the LaTeX variants.
  3. Order: permuted sequences are not merged by R_G and are merged by R_S.
  4. Nesting: `\boxed{\{\frac{1}{2},1\}}` at depths 1–3. R_T fails at depth ≥ 2 (this is C-0148's falsifier); R_B and R_G extract all depths.
  5. Planted covariance: S(MAJ)/S(GOLD) recovered exactly.
  6. R_G imports nothing from the problem object (static assertion).
  7. Parsed empty objects and 0 are not `FAIL`.
  8. Permuting labels leaves the chosen indices unchanged.

## Metrics
- **Primary:** Δstop_TG.
- **Mechanism contrasts:** Δstop_TB and Δstop_BG. Split rate: the share of R_G-equal (a,b) pairs that R_T splits.
- **Secondary:**
  - ASC-2 accuracy and token differences.
  - The exact four-policy decomposition into φ_A (agreement part) and φ_F (fallback part), averaged over both orders, signed.
  - The stop rate under R_G, pooled precision against pooled one-attempt accuracy, and the within-instance lift (descriptive).
  - Among instances with ≥ 3 valid of 4 attempts, the share with ≥ 3 distinct valid R_G keys (a selected population, descriptive).
- **C-0136:**
  - degenerate-plurality share;
  - all-`FAIL` instances, excluded and counted;
  - S(MAJ)/S(GOLD) over mixed instances with 1/n covariance, unestimable if the denominator is 0;
  - covariance on degenerate-plurality instances, reported separately.
- **Traces and counts:**
  - finish reasons;
  - parse-failure share per reader;
  - rows where R_T ≠ R_B (C-0148);
  - censored rows;
  - unknown-cost rows;
  - R_P versus R_G disagreements;
  - K₃ (third-attempt tokens) on switched events.
- **Audit (Claude labels; Codex audits the labels):**
  - Primary population: (a,b) pairs merged by R_G and not by R_T, deduplicated to unique unordered text pairs and partitioned by R_B.
  - Separate censuses: lost agreements, and R_S-only merges.
  - Labels: equivalent or inequivalent under the problem statement. A differing offline grader verdict means inequivalent.
  - Sampling: census if ≤ 200 unique pairs, else 200 sampled (seed 20261207) with an exact hypergeometric one-sided 95% upper bound.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| Rows missing, a known-answer test fails, or > 1% censored | infeasible | none | D |
| Clusters < 71 | underpowered | none | D (fresh panel) |
| Δstop_TG upper < 0.05 and split rate < 0.05 | text reader already canonical (C-0149) | none (pilot) | T05 keeps R_T; close T08 |
| Δstop_TG ≥ 0.10, lower > 0, token upper < 0, audit upper < 5% | reader handicaps ASC-2 | none | nominate C-0133 confirmation; T05 reports ASC-2 under R_G beside R_T |
| Δstop lower > 0 and audit share ≥ 10% | invalid merges | none | T05 keeps R_T; A analyses the merges |
| Δstop lower > 0 and φ_F > half of the signed accuracy change | parseability-mediated selection | none | report both readers |
| Stop under R_G upper < 0.35 and precision ≥ accuracy + 5 | rare but precise agreement | none | nominate C-0134; tell T05 and T06 |
| Degenerate share ≥ 5% and ratio < 0.5 | plurality misaligned on gpt-oss-120b | none | tell T06 (own screen still required) |
| Interval spans both thresholds | imprecise | none | A records it as imprecise |

## Budget
0 GPU-hours. Under 1 CPU-hour. Claude audit of at most 400 items. Wall-clock under 4 hours.

## Pseudocode
```
step0: assert files s21..25 exist, 276 rows each; G = #clusters; if G < 71: STOP UNDERPOWERED
       run KA1..KA8; any fail -> STOP INFEASIBLE; censored = len(final)==3000; if share > 1%: STOP INFEASIBLE
step1: for row: rT, rB, rG(FAIL|key), rS, (offline) rP
step2: for inst, rotation s, (ag, fb) in {T,B,G}^2:
         A = ok(a,ag) and key(a,ag)==key(b,ag)
         idx = b if A else last non-FAIL of (c,b,a) under fb, else a
         y = label[idx]; k = tok[a]+tok[b]+(0 if A else tok[c]); unknown |= cost_unknown(consumed)
step3: ONE, ALWAYS-SHORTER, plurality(21..24) under T and G
step4: cluster bootstrap (B=20000, seed 20261207): delta_stop TG/TB/BG, split rate, acc/tok diffs,
       phi_A/phi_F, stop_RG, pooled precision, lift, distinct-valid share, S(MAJ)/S(GOLD), degenerate share
step5: sensitivity with censored rows set to FAIL
step6: export audit populations -> Claude labels -> exact hypergeometric bounds
step7: results.md with all arms side by side (accuracy, tokens, active-param tokens, U, Pareto); jobs.jsonl; cleanup
```
~~~

~~~brief
**What changed.** Reading the generator code makes the simplest explanation the most likely one: the current answer reader is probably already fair, because every MathConstruct answer is a string printed by the model's own code and checked for format before it is accepted. The test now needs no new GPU generation.
**Question.** Does the stop-when-two-answers-agree baseline (ASC-2) stop too rarely on MathConstruct because its text comparison splits identical answers, or are valid constructions genuinely different, or would a better reader only look better through false merges?
**Result.** One pilot that replays ASC-2 under three readers on the existing fresh attempts of E-0101 (the fresh MathConstruct restart run: 276 problems, 5 seeds). It costs 0 GPU-hours and under 1 CPU-hour. The improved reader uses only the answer text, never the reference solution. A new rival hypothesis, C-0149 (the text reader is already canonical), predicts a stop-rate change below 5 points.
**Why we think so.** Code reading only, no measurement. While reading I also found that the generator feeds the benchmark parser's format errors back to the model, and that parser uses the reference solution's type and nesting depth. All the generator's arms share this, so their comparisons with each other stay fair, but comparisons with other generators do not.
**What would prove it wrong.** A stop-rate rise whose lower limit is at least 5 points kills C-0149. If 10% or more of newly merged pairs are really different answers, any gain is an artifact.
**Disagreements.** One review demand cannot be met at this stage: proposals can only write text, so they cannot supply runnable code and dry-run outputs. Escalated.
**Next.** Queue the replay. If the reader turns out to be fair, close this thread.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, fully charged tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
## What is established
- **C-0042 (stored hindsight opportunity).** The audited E-0035 shows sizeable hindsight headroom over fixed baselines on Euler, word problems and MathConstruct. It is an opportunity, not a policy.
- **C-0054 (shorter attempt tends to be correct).** In the audited E-0040 on MathConstruct, the shorter of two disagreeing gpt-oss-120b attempts was correct 66.1% of the time, against 50% chance.
- **C-0058 (token-gated keep-the-shorter selection).** It met its efficiency criterion on MathConstruct (audited E-0047). It falls back to one attempt on Euler and word problems.
- **C-0031.** On corrected word-problem evaluation, hint prompting showed no utility advantage over agreement sampling (audited E-0026).
- **C-0002.** The stored Lean baseline solved 17 of 120 G1 statements and 0 of 116 G2 statements.
- **Verified papers:**
  - shorter thinking chains are preferred for final-answer math (arXiv:2505.17813);
  - adaptive stopping of self-consistency sampling (arXiv:2305.11860) is the closest prior form of the stop-at-agreement baseline;
  - MathConstruct verifies constructions rather than fixed answers (arXiv:2502.10197).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** The unaudited fresh run E-0100 recorded the existing restart rule at 53.3% accuracy for 14.28 thousand tokens, one attempt at 50.7% for 10.53 thousand, and ASC-2 (stop when two answers agree, otherwise buy a third) at 54.1% for 27.09 thousand. All of this is unaudited. Live hypotheses (reasoning only):
- C-0144: late answers are less precise than restarts;
- C-0145: failures are mostly early stops;
- C-0113 and C-0114: declining versus constant submission hazard;
- C-0117 and C-0118: mixture or accounting artifacts.

The method candidate is C-0146, a cross-fitted cutoff restart.

**Thread T08 (C-0024: the answer reader is part of the policy).** Whether ASC-2 is handicapped on MathConstruct by its text-equality reader is under test, all reasoning only:
- C-0149 (new): the reader is already canonical, because answers are code-printed strings;
- C-0133: text equality splits identical objects;
- C-0134: valid constructions genuinely differ;
- C-0135: false merges;
- C-0136: degenerate plurality.

A zero-GPU replay on E-0101's fresh rows decides between them. Code reading found two further points:
- C-0150: the MathConstruct generator feeds reference-derived format errors back to the model, shared by all its arms, so comparisons with other generators need care.
- C-0151: stored answers are censored only when exactly 3,000 characters long.

**Part B (thread T06, C-0101: label-free training of Qwen3-4B).** The untrained screen E-0102 is running. Hypotheses C-0124 to C-0129 are reasoning only.

**Part P (thread T07, C-0102: no-check proof generation).** The lead candidate is C-0138 (restart at a cutoff). The rivals are C-0140 (lower reasoning effort) and C-0141 (a smaller-model-first cascade). No proof from our own generator has been graded yet.
## Tried and dropped
The graveyard holds:
- Euler reduction menus and longer runtimes;
- operator or witness interventions and constraint compilation on MathConstruct;
- unidentifiable zero-inflated failure models;
- hint-adoption mixtures and provenance-gated hints;
- proof-refutation gates, donor-lemma recombination, single-hole repair and numerical-root hints;
- the infeasible Lean resource ladder.

Stored-row diagnostics in threads T01, T02 and T04 were stopped for missing metadata. C-0137 (the reader inside the word-problem hint loop) is parked.
## Open questions and next step
- **Is the ASC-2 reader fair on MathConstruct?** The cheapest answer is the queued zero-GPU replay. If the reader is fair, thread T08 closes.
- **Part A.** We don't know yet whether failed Euler attempts stop early or run long, or whether replay matches direct runs. The next step is a fresh, fully logged bank of about 10–14 GPU-hours.
- **Design gate.** Design gates currently ask for runnable code that proposal stages cannot write. This is escalated to the PI.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0149
    key_solution: null
    why: "Whether MathConstruct answers, printed by the model's own code, are already compared fairly by the text reader decides if any Part A comparison against the agreement baseline needs a new reader; a zero-GPU replay settles it."
```

## Vote
This answer queues one CPU-only replay for this thread, so A is the next stage once results arrive. The design answers every point of the iteration-65 review except one. The reviewer wants runnable code and dry-run outputs, which a proposal stage cannot produce, and thread T07 hit the same wall. I escalate this without blocking, so that Claude may implement the known-answer tests and a step-0 dry run before the gate review. The expected effect on U is at most about 0.3, so the thread should close after this result.

```vote
next: A
focus: [C-0149, C-0133, C-0134, C-0135, C-0136]
reason: "Analyze the zero-GPU replay of the stop-at-agreement baseline on existing fresh MathConstruct attempts, which decides whether its text reader is already fair because answers are code-printed (C-0149) or splits identical answers (C-0133), and whether agreement is rare but precise (C-0134)."
est_cost_gpu_h: 0
unresolved_fatal: ["Design gates require executable code and dry-run artifacts that the propose stage cannot produce"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "Design reviews reject preregistrations because no runnable code or dry run exists, but propose and design stages can only write text (also hit by thread T07). Please allow Claude to implement and run the known-answer tests and a step-0 dry run (CPU only, minutes) before the gate review. Also note C-0150: the MathConstruct generator feeds reference-derived format errors back to the model in every one of its arms."
```

---

**Note on how I worked:**
- **Rejection reasons.** I read the iteration-65 review's rejection reasons from `host/rloop/iterations/0065-T08-D/review_final.md` in the project directory to address them directly.
- **Unchecked data.** I could not confirm that E-0101's data files exist: they are not under this host's `results/x44` and are probably on gpu-server. The prereg's step 0 checks for them.
- **Untested regex.** I did not run the regex unit test because the command was not approved, so the nested-brace finding (C-0148) still rests on code reading.

Sources:
- [Let's Sample Step by Step: Adaptive-Consistency (arXiv:2305.11860)](https://doi.org/10.48550/arXiv.2305.11860)
- [MathConstruct: Challenging LLM Reasoning with Constructive Proofs (arXiv:2502.10197)](https://arxiv.org/abs/2502.10197v1)
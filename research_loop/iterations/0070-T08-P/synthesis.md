# Stage P, thread T08: is the agreement baseline's answer reader fair? (C-0024), final version after the gate review

## Summary
The review found that the draft's main premise was wrong. The draft said every OWN-EF submission is a parser-accepted string printed by the model's own code. I re-read `poc/tir_submit_fmt.py` and the reviewer is right. A submission is also accepted when the parser still errors after `FMT_TRIES = 2` format-error retries (`err is None or len(fmt_log) > FMT_TRIES`). Two fallback paths also exist: the last submission, or the final-channel text. [OBS:poc/tir_submit_fmt.py:57-65,76-80]

So the "text equality is already nearly canonical" hypothesis (C-0149) can only be a claim about one specified reader contrast. A null result there does not show that text equality identifies equivalent constructions. I changed the design as follows:
- It reports how often submissions were accepted despite a parser error. The stored `fmt` field makes this countable.
- It adds a bounded audit of pairs that the text reader and the reference-free reader both fail to merge, to look for equivalences the new reader misses.
- It replaces the power gate and the token identity with exact versions that include lost agreements, meaning pairs that agree under the text reader but not under the new reader.
- It fixes the audit units, the precision estimator and the attribution rule.
- It labels every result as conditional on the generator's reference-derived format feedback.

I accept all eight review issues. On four of them I changed the reviewer's counter-proposal to something cheaper or more precise (details below). The replay still costs 0 GPU-hours. How sure I am: the code reading is direct. Every effect size is reasoning only, and no measurement has been run.

## Responses to the review

```response
- issue: "C-0149's source premise is inaccurate: parser-invalid submissions are accepted after retries are exhausted, and fallback output paths exist; a null reader contrast would not establish canonical text equality."
  decision: accept
  reason: "I re-read the generator: acceptance is `err is None or len(fmt_log) > FMT_TRIES`, and fallbacks use final-channel text or the last submission. C-0149 is rescoped to the R_G-versus-R_T contrast, the prereg reports the share of accepted-with-error rows from the stored fmt field, and it adds a bounded audit of pairs that R_G also separates or cannot parse so a null result is not read as reader adequacy."
- issue: "The power gate assumes no lost agreements and treats the raw source-family count as the effective sample size for an equally instance-weighted estimator; the token prediction also ignores gained and lost stopping events."
  decision: accept
  reason: "Var(Z)=Δ+2λ−Δ² is right, and the exact token difference is K_G−K_T=(A_T−A_G)K3. The gate is recomputed with λ=0.05 and with the effective cluster count (Σw)²/Σw² of the actual instance weights. Because the stop-rate endpoint is label-free, the gate is also checked against the label-free cluster-bootstrap standard error before any label is read."
- issue: "C-0134's pooled precision estimator is ambiguous and its nomination rule omits the distinct-valid-object prediction."
  decision: accept
  reason: "I freeze P_agree as the ratio of instance-averaged agreement-correct events to instance-averaged agreement events, recomputed as a whole ratio in each source-family bootstrap, compared with equally weighted one-attempt accuracy. Nominating C-0134 now also requires the registered distinct-valid-key endpoint."
- issue: "C-0135's audit deduplicates by text across problems, ignores event weights, treats a differing grader verdict as inequivalence, and its mandatory censuses exceed the audit cap."
  decision: accept
  reason: "Audit units become (instance, unordered pair of complete outputs) with rotation multiplicity kept. Unique-pair and event-weighted bounds are reported separately, grader disagreements go to specification-based adjudication with a separate grading-failure label, and one fixed 400-item allocation covers every stratum."
- issue: "The signed fallback-attribution rule can misclassify accuracy losses, claim updates leave contradictory prediction fields, and C-0136's rule omits negative covariance."
  decision: accept
  reason: "Signed agreement and fallback contributions are reported directly, and a fraction-of-gain reading is used only for a resolved positive total gain. All changed claim fields are rewritten below, and negative covariance on degenerate-plurality instances is a necessary condition for the C-0136 interpretation."
- issue: "Reference-free replay readers do not remove reference-derived format assistance from the generator, so existing attempts do not establish the problem-and-traces-only setting."
  decision: alternative
  reason: "I accept that all results are labelled conditional on format assistance (C-0150) and that T05 is told. I do not require this reader experiment to use a new generator: its question is the reader contrast inside a given generator, and the assistance reveals format, never validity. Whether T05's headline panel runs with FMT_TRIES=0 is T05's decision, because it changes the generator and costs a new panel."
- issue: "Unknown costs do not give one-sided bounds on paired token contrasts, input tokens are missing so U is not fully charged, and the censoring sensitivity is not an identification bound."
  decision: accept
  reason: "Shared unknown costs cancel algebraically in the exact identity, and the remaining terms are bounded by the per-call token cap or the contrast is marked unidentified. All token and U figures are labelled output-only, never used to certify the fully charged frontier. The 3,000-character case is called possible storage censoring, a sensitivity scenario rather than a bound, and more than 1% of such rows makes the run infeasible."
- issue: "Queue readiness is unsupported by executable validation or provenance, and stored-row reuse ignores the 12-03 'fresh generation only, no more stored-row diagnostics' directive."
  decision: alternative
  reason: "The same-day directive lists the E-0100/E-0101 fresh gpt-oss-120b seeds as usable data, and this is a reader analysis of fresh fully generated attempts, not recovery of old data, so I keep E-0101. I accept the dry-run dependency: the frozen command, source and configuration manifest (including FMT_TRIES and the code commit that produced E-0101), the passing synthetic tests and an end-to-end dry run on 10 rows become admission dependencies that Claude supplies before the queue starts the run. The same script is then applied to T05's next fully logged panel at no extra cost. P cannot write executable artifacts, so I escalate that point."
```

## Analysis

### What the generator code establishes (corrected)
- **Submission path.** A submission becomes `cand = "\\boxed{" + s + "}"`, where `s` is the string the session's own Python passed to `submit`. The benchmark parser then checks it. If it errors, the message goes back to the model, at most `FMT_TRIES = 2` times, and the third submission is accepted even when the parser still errors. [OBS:poc/tir_submit_fmt.py:16-21,57-65]
- **Fallback paths.** If no submission finishes, `final` is the final-channel text. If that has no `\boxed`, it is the last submission. [OBS:poc/tir_submit_fmt.py:76-80]
- **Record of format errors.** Each row stores `fmt`, a log of every submission's first 300 characters and its parser error. The share of rows accepted despite an error is therefore countable without any label. [OBS:poc/tir_submit_fmt.py:59-61,95]
- **Parseable does not mean unique text.** Many different strings parse to the same object, so a code-printed form is likely, but not guaranteed, to be canonical. [INFER]
- **Reference-derived feedback.** `Problem.parse` derives the primitive type and list depth from `config.original_solution`, and its error text can expose the expected depth. That text goes back to the model, so every OWN-EF arm has information beyond the problem and its own traces. It is not a validity verdict, so it is not a check under CHARTER §3e. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-336] [OBS:poc/tir_submit_fmt.py:64-65]
- **Truncation.** Stored `final` is `final[-3000:]`. A row can be censored only if its stored length is exactly 3,000 characters. Shorter rows hold the full string that was in memory. [OBS:poc/tir_submit_fmt.py:87]
- **Shallow regex (C-0148).** `RC.boxed` allows one level of nested braces. This is still reasoning only, and known-answer test 4 will check it. [OBS:poc/run_compute.py:228-230]

### Competing hypotheses
| ID | Mechanism | Unique prediction | Prior |
|---|---|---|---|
| C-0149 (boring, rescoped) | For this generator, the reference-free reader R_G and the text reader R_T almost always agree on whether a pair merges | R_G-merged pairs that R_T splits are below 0.05 of R_G-merged pairs, and the upper limit of Δstop_TG is below 0.05 | moderate to high [INFER] |
| C-0133 | Text equality splits identical objects, so ASC-2 stops too rarely | Δstop_TG ≥ 0.10 with lower limit > 0, and mean tokens fall | low to moderate [INFER] |
| C-0134 | Valid constructions genuinely differ, so agreement is rare but precise | stop rate under R_G upper limit < 0.35, pooled precision ≥ accuracy + 5 points, and many distinct valid keys | moderate (MathConstruct verifies constructions, not one fixed answer) [FACT:arXiv:2502.10197] |
| C-0135 | Any reader gain comes from false merges or changed parseability | at least 10% of newly merged pairs are inequivalent | low under exact keys [INFER] |
| C-0136 | Wrong answers collide on degenerate objects and attract plurality | degenerate plurality on at least 5% of instances, negative covariance there, overall ratio S(MAJ)/S(GOLD) < 0.5 | unknown [SPEC] |

A null result for C-0149 would mean this implementation changes little. It would not by itself show that text equality identifies equivalent constructions, because R_G may miss real equivalences. The new audit stratum addresses this directly.

### Discrimination table
| | Δstop_TG | split rate | stop rate under R_G | pooled precision − accuracy | inequivalent share among new merges | missed-equivalence share | degenerate share and covariance |
|---|---|---|---|---|---|---|---|
| C-0149 | < 0.05 | < 0.05 | any | any | any | any | any |
| C-0133 | ≥ 0.10 | high | higher | any | < 5% | any | any |
| C-0134 | any | any | < 0.35 | ≥ +5 points | any | any | any |
| C-0135 | > 0 | any | any | any | ≥ 10% | any | any |
| C-0136 | any | any | any | any | any | any | ≥ 5% and covariance < 0 |

The most discriminating measurement per GPU-hour is Δstop_TG with the split rate, plus the audit of pairs that R_G also separates. It costs 0 GPU-hours and separates C-0149, C-0133 and the reader-adequacy worry.

### Power (rule 11), recomputed for the actual weighted estimator
Let A_G and A_T indicate agreement under the two readers, Z = A_G − A_T, Δ = E[Z], and λ = P(Z = −1).
- **Variance.** Var(Z) = Δ + 2λ − Δ². At Δ = 0.10 and a planning value λ = 0.05, Var(Z) ≤ 0.19, so s_D ≤ 0.436. At λ = 0 it is 0.09 (s_D = 0.30).
- **Effective sample size.** With equal weight per instance and unequal source-family sizes, the effective cluster count is G_eff = (Σ_g n_g)² / Σ_g n_g², where n_g is the number of instances in family g. It is computed from instance ids only, with no labels or reads.
- **Worst case.** With perfect within-family correlation, n_eff = G_eff. MDE = 2.80 · 0.436 / √G_eff, which is ≤ 0.10 only if G_eff ≥ 149. That exceeds the family count (121–126 base problems [FACT:arXiv:2502.10197]), so the strict worst-case gate fails. [INFER]
- **Realistic case.** With about 2.2 instances per family, n_eff ≥ 276/2.2 ≈ 126 even at perfect correlation, giving MDE ≈ 0.109. That is marginally above the 0.10 plausible effect.
- **Consequence.** The pilot decides "lower limit > 0" for Δstop_TG (about 2.6 standard errors at a true 0.10, power about 0.8), not "point estimate ≥ 0.10 with a tight interval". Under C-0149, Δ ≈ 0 and λ ≈ 0, so the variance is near 0 and the "upper limit < 0.05" criterion is decidable.
- **Gate.** The label-free cluster-bootstrap standard error of Δstop_TG is computed before any label is read. If 2.80 · SE > 0.12, the run is UNDERPOWERED, stops, and goes to D with a larger fresh panel.
- **Accuracy endpoint.** At π = 0.1 changed decisions and about 100 effective clusters, the worst-case half-width is about 6 points. So no accuracy-equivalence claim is made. Accuracy is reported with its interval only.

### Exact token identity
Policy cost is tok(a) + tok(b) + (1 − A)·K₃. So the paired difference is exactly K_G − K_T = (A_T − A_G)·K₃, with both gained stops (A_G = 1, A_T = 0) and lost stops (A_G = 0, A_T = 1) counted. More stops do not guarantee fewer tokens when lost agreements fall on expensive third attempts. The earlier utility stake estimate (0.53k tokens, about +0.27 U at Δstop = 0.10) is only an illustration that assumes sound merges and a mean K₃ of 5.3k tokens. [INFER]

## Open questions
- **Do E-0101's rows exist?** `tirsubf_OWN_mcong_medium_s21..25.jsonl` are not under this host's `results/x44`. The cheapest check is `ls` and `wc -l` on gpu-server (step 0). If they are missing, the run is infeasible as designed and goes to D.
- **Does the configuration manifest match the inspected source?** Claude must record `FMT_TRIES`, `SF_EXTRA`, the commit hash and the model server flags used for E-0101.
- **Does C-0150 matter for T05's headline?** T05 decides whether to run its next panel with `FMT_TRIES=0` so that the formatting information comes only from the problem text.

## Ranked shortlist
1. **The prereg below:** a 0-GPU reader replay on E-0101's fresh rows, with admission dependencies (dry run, manifest, tests). It separates C-0149 from C-0133, measures C-0134, audits C-0135 and screens C-0136.
2. **A disclosure to T05 (C-0150):** all existing OWN-EF results are conditional on reference-derived format feedback, and the same replay script will be applied to T05's next fully logged panel.
3. **After the result:** close T08. C-0137 (the reader in the OR word-problem PHP loop) stays parked.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0149","kind":"hypothesis","title":"Reader contrast R_G vs text is negligible","statement":"On MathConstruct OWN-EF attempts by gpt-oss-120b in the no-check setting, submitted answers are boxed strings printed by the session's own code, mostly after a benchmark format-parser check (with acceptance also after two failed format retries and with fallback to final-channel text or the last submission), so a reference-free canonical-object reader raises the ASC-2 agreement-stop rate by less than 0.05 over whitespace-stripped text equality; this is a claim about that reader contrast only and does not assert that text equality identifies equivalent constructions.","status":"hypothesized","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:57-65,76-80 (final is the code-submitted boxed string; accepted after parser success or after FMT_TRIES retries)"}],"parents":["C-0024"],"predictions":["On E-0101's fresh OWN-EF rows (seeds 21-25, 276 instances), the share of rotation pairs equal under the reference-free reader but unequal under whitespace-stripped text is below 0.05, and the source-clustered 95% upper limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is below 0.05; a bounded audit of text-unequal pairs that the reference-free reader also separates finds that fewer than 10% are true equivalences."],"falsified_by":"The source-clustered 95% lower limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is at least 0.05, or the lower limit of the text-split share among reference-free-equal pairs is at least 0.10.","source":"A"}
{"op":"add","id":"C-0150","kind":"observation","title":"OWN-EF feeds reference-derived format errors to model","statement":"The OWN-EF MathConstruct generator (poc/tir_submit_fmt.py) runs the benchmark parser on each submission at answer time and returns its error message to the model up to two times, and that parser derives the expected primitive type and list depth from the problem's reference solution, so every OWN-EF arm (one attempt, ASC-2, RESTART, E-0101) receives reference-derived format information beyond the problem and its own traces, though never a validity verdict, and results from these arms are conditional on that assistance.","status":"observed","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:16-21,59-65"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-336"}],"parents":["C-0024"],"predictions":["A code search of the OWN-EF entry points shows prob.parse called on submissions before the final answer is fixed, and the returned message can contain the expected list depth."],"falsified_by":"The OWN-EF runs used for E-0101 were produced with FMT_TRIES=0 or with a parser that does not read the reference solution.","source":"A"}
{"op":"add","id":"C-0151","kind":"observation","title":"Stored OWN-EF finals possibly censored when long","statement":"The OWN-EF generator stores the last 3,000 characters of its final answer, which is the boxed code-submitted string, the final-channel text, or the last submission when no submission finished, so a stored MathConstruct row is possibly censored only if its stored final is exactly 3,000 characters long and every shorter stored final is complete.","status":"observed","evidence":[{"type":"log","ref":"poc/tir_submit_fmt.py:59-62,76-80,87"}],"parents":["C-0024"],"predictions":["In E-0101's rows, rows with a stored final of exactly 3,000 characters are rare, below 1% of rows, and the replay reports their count."],"falsified_by":"A row shorter than 3,000 characters whose stored final differs from the generator's in-memory final, shown by regenerating one seed's rows with full logging.","source":"A"}
{"op":"update","id":"C-0133","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, the stop-at-agreement baseline ASC-2 decides agreement by exact equality of whitespace-stripped boxed text, which splits one construction written in different forms, so a frozen reference-free canonical-object reader (balanced last-box extraction, frozen LaTeX normalisation and exact parsing into a type-tagged nested key, using only the attempt text) raises the full-panel agreement-stop rate by at least 0.10 and lowers ASC-2 tokens, provided the newly merged pairs are true equivalences.","predictions":["On E-0101's fresh OWN-EF rows the source-clustered 95% lower limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is above 0, with a point estimate of at least 0.10.","The exact paired token difference E[(A_T - A_G)K3], counting both gained and lost agreements, has a 95% upper limit below 0 output tokens.","The exact one-sided 95% upper bound on the inequivalent share of newly merged pairs is below 5%."],"falsified_by":"The source-clustered 95% upper limit of the ASC-2 stop-rate rise from the text reader to the reference-free reader is below 0.05.","notes":"Iteration 70 P (thread T08), after the gate review: the runtime reader no longer uses the benchmark parser; the accuracy-equivalence clause is removed from statement and predictions because its worst-case pilot half-width is about 6 points; the token prediction uses the exact identity (A_T - A_G)K3; results are conditional on the generator's format feedback (C-0150). C-0149 is the competing boring explanation."}
{"op":"update","id":"C-0134","predictions":["On E-0101's fresh rows the ASC-2 stop rate under the reference-free reader has a source-clustered 95% upper limit below 0.35.","The pooled agreement precision, defined as the sum over instances of rotation-averaged agreement-and-correct events divided by the sum over instances of rotation-averaged agreement events, exceeds equally instance-weighted one-attempt accuracy by at least 5 points, with the whole ratio recomputed in each source-family bootstrap.","Among instances with at least 3 valid of 4 attempts, a registered share have at least 3 distinct valid reference-free keys, reported before any multiplicity interpretation."],"notes":"Iteration 70 P (thread T08), after the gate review: pooled precision is the ratio estimator above; within-instance lift is a separate descriptive endpoint with no status mapping; nomination of this claim requires the distinct-valid-key endpoint; the falsifier (stop-rate lower limit above 0.5, or pooled precision not above pooled one-attempt accuracy) is kept."}
{"op":"update","id":"C-0135","predictions":["Among rotation pairs merged by the reference-free reader and not by the text reader, at least 10% are semantically inequivalent under the problem statement, judged on audit units (instance, unordered pair of complete outputs) with rotation multiplicity retained."],"falsified_by":"The exact hypergeometric one-sided 95% upper bound on the inequivalent share of newly merged unit pairs is below 5%.","notes":"Iteration 70 P (thread T08), after the gate review: audit units are (instance, unordered output pair) with multiplicities kept, so unique-pair and event-weighted shares are reported separately; a differing offline grader verdict is routed to specification-based adjudication with labels equivalent, inequivalent, grading failure and unresolved, and only inequivalent counts; one fixed 400-item allocation covers new merges, lost agreements, sorted-reader-only merges and text-unequal pairs that the reference-free reader also separates."}
{"op":"update","id":"C-0136","statement":"On MathConstruct with gpt-oss-120b in the no-check setting, wrong attempts collide on degenerate answers (parsed empty objects, scalar zero, all-equal elements, or declared non-existence), so with four attempts read by a reference-free canonical reader, unparsable reads excluded, parsed empty objects included and ties broken by earliest attempt, degenerate plurality classes occur on at least 5% of instances, plurality membership covaries negatively with offline validity on those instances, and the replicator-covariance ratio S(MAJ)/S(GOLD) over instances with mixed validity is below 0.5.","predictions":["Degenerate plurality classes occur on at least 5% of the 276 instances.","On degenerate-plurality instances, plurality membership has negative covariance with offline validity.","The ratio S(MAJ)/S(GOLD) over instances with mixed validity is below 0.5."],"falsified_by":"The degenerate share is below 5%, or the ratio S(MAJ)/S(GOLD) has a point estimate of at least 0.8.","notes":"Iteration 70 P (thread T08), after the gate review: negative covariance on degenerate-plurality instances is a necessary condition for the interpretation, otherwise only the degeneracy frequency and the overall ratio are reported; the overall ratio is the registered endpoint; the reference-length criterion for degeneracy is dropped; this is a descriptive screen on gpt-oss-120b only, it cannot establish reinforcement-learning benefit, and T06 must screen its own trained model."}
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
  R["E-0101 fresh OWN-EF rows, seeds 21-25"] --> F[stored final, censoring flag, fmt log]
  F --> T[R_T: shallow regex + text]
  F --> B["R_B: balanced extraction + text (changed)"]
  F --> G["R_G: reference-free exact key (changed)"]
  T --> A[ASC-2 stop / fallback 3x3 cells]
  B --> A
  G --> A
  G --> M[plurality of 4, descriptive]
  A --> E["stop rate, split rate, exact token identity, decomposition"]
  O[offline grader + Claude audit] -.after selection.-> E
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): reference-free reader replay of ASC-2 on E-0101's fresh MathConstruct rows (T08)

- Type: discriminative, pilot tier, Part A baseline validation, standard no-check setting. No claim status changes; a positive outcome only nominates a confirmation.
- Target claims: C-0149, C-0133, C-0134, C-0135, C-0136 (also reports C-0148, C-0150, C-0151).
- Question: On E-0101's fresh OWN-EF gpt-oss-120b MathConstruct attempts, does a reference-free canonical reader make ASC-2 stop more often than the existing text reader, are any new merges true equivalences, and does the reader miss real equivalences?
- Depends on: none in the queue. Admission dependencies, which Claude supplies before the run starts (a missing one blocks the run): the frozen command, a source and configuration manifest (code commit, FMT_TRIES, SF_EXTRA and server flags used to generate E-0101), the passing known-answer tests below, and a dry run on 10 rows. If E-0101's rows are absent the run is INFEASIBLE and goes to D.
- Scope label: every result is conditional on the generator's reference-derived format feedback (C-0150); all token and U figures are output-only (input tokens are not stored) and are not fully charged.

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0149 reader contrast negligible | split rate < 0.05, Δstop_TG upper limit < 0.05, and fewer than 10% of audited text-unequal pairs that R_G also separates are true equivalences | Δstop_TG lower ≥ 0.05 or split-rate lower ≥ 0.10 |
| C-0133 text splits identical objects | Δstop_TG point ≥ 0.10 with lower > 0; exact token difference upper limit < 0; audit upper bound on inequivalent share < 5% | Δstop_TG upper < 0.05 |
| C-0134 rare but precise agreement | stop rate under R_G upper < 0.35; pooled precision − accuracy ≥ 5 points; distinct-valid-key endpoint reported | stop rate lower > 0.5, or pooled precision not above accuracy |
| C-0135 invalid merges | inequivalent share among new-merge audit units ≥ 10% | exact upper bound < 5% |
| C-0136 degenerate plurality (descriptive) | degenerate share ≥ 5%, negative covariance on those instances, overall ratio < 0.5 | share < 5% or ratio point ≥ 0.8 |
| Infrastructure artifact | any known-answer test fails, > 1% rows possibly censored, or any admission dependency missing | none |

```predictions
setting: no_check
model_scope: gpt-oss-120b
family: MathConstruct (276 instances, mcong; E-0101 OWN-EF seeds 21-25)
tier: pilot
claim_promotion: false
gpu_hours: 0
primary_metric: delta_asc2_stop_rate_RG_minus_RT
power_gate: "Compute G_eff=(sum n_g)^2/sum n_g^2 from instance ids and the label-free cluster-bootstrap SE of delta_stop_TG before reading any label; planning Var(Z)=Delta+2*lambda-Delta^2 with lambda=0.05. Stop as UNDERPOWERED if 2.80*SE > 0.12."
C-0149: {split_rate_lt: 0.05, delta_stop_upper_lt: 0.05, audited_missed_equivalence_share_lt: 0.10, falsified_if_delta_stop_lower_gte: 0.05, falsified_if_split_rate_lower_gte: 0.10}
C-0133: {delta_stop_gte: 0.10, delta_stop_lower_gt: 0, token_diff_exact_upper_lt: 0, audit_inequivalent_upper_lt: 0.05, falsified_if_delta_stop_upper_lt: 0.05}
C-0134: {stop_RG_upper_lt: 0.35, pooled_precision_minus_accuracy_points_gte: 5, distinct_valid_key_endpoint_required: true, falsified_if_stop_RG_lower_gt: 0.5, falsified_if_pooled_precision_not_gt_accuracy: true}
C-0135: {supported_if_inequivalent_share_gte: 0.10, falsified_if_exact_upper_lt: 0.05}
C-0136: {degenerate_share_gte: 0.05, covariance_on_degenerate_lt: 0, ratio_lt: 0.5, falsified_if_share_lt: 0.05, falsified_if_ratio_point_gte: 0.8}
```

## Design
- **Data.** E-0101 rows `tirsubf_OWN_mcong_medium_s{21..25}.jsonl` (gpu-server `results/x44`), 276 instances × 5 seeds, every instance retained. Clusters are source problems, `id.split("__")[0]`. The 12-03 directive lists these fresh generation seeds as usable data.
- **Readers (manipulated variable).**
  - R_T: `re.sub(r"\s+","",RC.boxed(final))`, the existing reader.
  - R_B: balanced last-box extraction plus whitespace-stripped text.
  - R_G: balanced last-box extraction, then a frozen normalisation (drop `\left`, `\right`, `\,`, `\!` and spaces; `\dfrac`/`\tfrac`→`\frac`; `\frac{a}{b}`→`a/b`; `\{ \}`→set brackets). It then parses exactly into a type-tagged nested key: integers exact; fractions and decimals as reduced `Fraction`; `(`/`[` as sequence; `{` as set with order kept; anything else gives `FAIL`. It uses the attempt text only.
  - R_S: R_G with every level sorted, descriptive only.
  - R_P: the benchmark `parse` (reference-dependent), offline and descriptive only.
- **Policy cells.** Every (agreement reader, fallback reader) in {T,B,G}². ASC-2 uses a,b,c = seeds s, s+1, s+2 cyclic over 21–25, giving 5 overlapping rotations (views, not replications). Agreement means a and b are both non-`FAIL` with equal keys. Otherwise the answer is the last non-`FAIL` attempt among c, b, a (attempt a if none). The label is read only after the index is fixed.
- **Estimation unit.** The instance, equally weighted. Rotations are averaged within an instance. Paired source-cluster bootstrap, B = 20,000, seed 20261207, recomputing the whole estimator, including ratios, in every resample.
- **Failed, censored and format-assisted rows.**
  - A row whose `finish` starts with `error` is an observed `FAIL` attempt with unknown cost.
  - A row with `len(final) == 3000` is flagged as possibly censored. The primary analysis reads it as is. A sensitivity scenario sets it to `FAIL` (a scenario, not an identification bound). More than 1% flagged rows makes the run INFEASIBLE.
  - Rows accepted despite a parser error, and rows using a fallback path, are counted from `fmt` and `finish`, reported per reader, and used as a stratum in the stop-rate contrast.
- **Cost accounting.**
  - The exact identity is K_G − K_T = (A_T − A_G)·K₃, which counts gained and lost agreements.
  - Unknown costs that are shared by both readers cancel algebraically. Any remaining unknown term is bounded by the per-call token cap, or the contrast is marked unidentified.
  - Output tokens only, plus active-parameter tokens (5.1B × output tokens); labelled output-only.
- **Baselines (same rows).** ONE, ASC-2 under R_T (must reproduce `poc/restart_confirm_mc.py`'s ASC-2 exactly), ALWAYS-SHORTER, plurality-of-4 (seeds 21–24) under R_T and R_G. Each reports accuracy, output tokens, active-parameter tokens and output-only U, with paired differences against ONE and against ASC-2 under R_T.
- **Known-answer tests (all must pass before any label is read):**
  1. Replay identity with E-0101's own ASC-2 (to 1e-12).
  2. 30 synthetic objects printed as Python repr and as spaced LaTeX: R_G merges all, R_T splits all LaTeX variants.
  3. Permuted sequences are not merged by R_G and are merged by R_S.
  4. `\boxed{\{\frac{1}{2},1\}}` at depths 1–3: R_T fails at depth ≥ 2 (C-0148's falsifier); R_B and R_G extract all depths.
  5. Planted covariance: S(MAJ)/S(GOLD) recovered exactly.
  6. R_G imports nothing from the problem object (static assertion).
  7. Parsed empty objects and 0 are not `FAIL`.
  8. Permuting labels leaves chosen indices unchanged.
  9. Variance identity: on synthetic Z, Var(Z) = Δ + 2λ − Δ², and the token identity (A_T − A_G)·K₃ is reproduced.

## Metrics
- **Primary:** Δstop_TG (R_G minus R_T agreement-stop rate), with split rate, Δstop_TB and Δstop_BG as mechanism contrasts.
- **Secondary:**
  - Exact token difference E[(A_T − A_G)·K₃] and accuracy differences.
  - Signed agreement and fallback contributions φ_A and φ_F, averaged over both orders. A fraction-of-gain reading is given only if the total accuracy gain is positive with a 95% lower limit above 0. Otherwise attribution is reported as unresolved.
  - Stop rate under R_G and pooled precision P_agree = Σ_i mean_r(A·Y₂) / Σ_i mean_r(A), compared with equally weighted one-attempt accuracy. P_agree is unestimable if there are no agreements. The within-instance lift is descriptive.
  - Among instances with ≥ 3 valid of 4 attempts, the share with ≥ 3 distinct valid R_G keys (a selected population, descriptive).
- **C-0136:** degenerate-plurality share; all-`FAIL` instances (excluded, counted); S(MAJ)/S(GOLD) over mixed instances; covariance on degenerate-plurality instances, which must be negative for the interpretation.
- **Traces:** finish reasons; parse-failure share per reader; rows where R_T ≠ R_B; accepted-with-parser-error share; fallback-path share; censored rows; unknown-cost rows; R_P versus R_G disagreements; K₃ on gained and lost events.
- **Audit (Claude labels, Codex audits the labels).** Units are (instance, unordered pair of complete outputs), with rotation multiplicity retained. Total budget 400 items:

| Stratum | Items | Question |
|---|---|---|
| (a,b) pairs merged by R_G and not by R_T, partitioned by R_B | 200 (census if fewer) | are new merges true equivalences? |
| pairs merged by R_T and not by R_G (lost agreements) | 80 (census if fewer) | why does R_G split them? |
| pairs merged only by R_S | 60 (census if fewer) | candidate false merges |
| pairs split by both R_T and R_G (including unparseable by R_G) | 60 (sampled, seed 20261207) | does R_G miss real equivalences? |

  - Labels: equivalent, inequivalent, grading failure, unresolved. An offline grader disagreement goes to specification-based adjudication and counts as inequivalent only if the adjudicated answer is inequivalent.
  - Each stratum reports a unique-pair bound and an event-weighted share separately, with exact one-sided 95% hypergeometric bounds for samples.

## Decision rule
| Outcome | Interpretation | Claim status | Next |
|---|---|---|---|
| Rows missing, a known-answer test or admission dependency fails, or > 1% censored | infeasible | none | D |
| 2.80·SE > 0.12 | underpowered | none | D (larger fresh panel) |
| Δstop_TG upper < 0.05, split rate < 0.05, missed-equivalence share < 10% | R_G and R_T contrast negligible and R_G not missing equivalences | none (pilot) | T05 keeps R_T; close T08 |
| Δstop_TG upper < 0.05, split rate < 0.05, missed-equivalence share ≥ 10% | the reader contrast is negligible but R_G is incomplete | none | report as imprecise for reader adequacy; A decides on a richer reader |
| Δstop_TG point ≥ 0.10, lower > 0, exact token upper < 0, audit upper < 5% | reader handicaps ASC-2 | none | nominate C-0133 confirmation; T05 reports ASC-2 under R_G beside R_T |
| Δstop lower > 0 and new-merge inequivalent share ≥ 10% | invalid merges | none | T05 keeps R_T; A analyses the merges |
| Total accuracy gain positive and resolved, and φ_F > half of it | parseability-mediated selection | none | report both readers |
| Total accuracy change unresolved or negative | attribution unresolved | none | report φ_A and φ_F signed |
| Stop under R_G upper < 0.35, precision ≥ accuracy + 5, distinct-valid-key endpoint reported | rare but precise agreement | none | nominate C-0134; tell T05 and T06 |
| Degenerate share ≥ 5%, negative covariance, ratio < 0.5 | plurality misaligned on gpt-oss-120b | none | tell T06 (own screen still required) |
| Interval spans both thresholds | imprecise | none | A records it as imprecise |

## Budget
0 GPU-hours. Under 1 CPU-hour. Claude audit of 400 items. Wall-clock under 4 hours.

## Pseudocode
```
step0: assert files s21..25 exist, 276 rows each; manifest (commit, FMT_TRIES, SF_EXTRA, flags); G_eff from ids;
       label-free bootstrap SE of delta_stop_TG; if 2.80*SE > 0.12: STOP UNDERPOWERED
       run KA1..KA9 and a 10-row dry run; any fail -> STOP INFEASIBLE; censored = len(final)==3000; share > 1% -> STOP INFEASIBLE
step1: per row: rT, rB, rG(FAIL|key), rS, (offline) rP; accepted-with-error and fallback flags from fmt/finish
step2: per instance, rotation s, (ag, fb) in {T,B,G}^2:
         A = ok(a,ag) and key(a,ag)==key(b,ag)
         idx = b if A else last non-FAIL of (c,b,a) under fb, else a
         y = label[idx]; k = tok[a]+tok[b]+(1-A)*tok[c]; track unknown-cost terms and cancel shared ones
step3: ONE, ALWAYS-SHORTER, plurality(21..24) under T and G
step4: cluster bootstrap (B=20000, seed 20261207): delta_stop TG/TB/BG, split rate, exact token difference, acc diffs,
       phi_A/phi_F (signed), stop_RG, P_agree ratio, lift, distinct-valid share, S(MAJ)/S(GOLD), degenerate share and covariance
step5: censored-row sensitivity (scenario, not bound)
step6: export 4 audit strata (units + multiplicity) -> Claude labels -> Codex audits labels -> exact bounds
step7: results.md with all arms side by side (output-only labels), jobs.jsonl, manifest; cleanup
```
~~~

~~~brief
**What changed.** The review showed that the earlier belief "the answer reader is probably already fair" rested on a wrong reading of the generator code, so that belief is now only a hypothesis about one reader comparison, and the design was tightened.
**Question.** Does the stop-when-two-answers-agree baseline (ASC-2) stop too rarely on MathConstruct because its text comparison splits identical answers, or are valid constructions genuinely different, or would a better reader only look better through false merges?
**Result.** One zero-GPU pilot that replays ASC-2 under three readers on the existing fresh attempts of E-0101 (the fresh MathConstruct restart run: 276 problems, 5 seeds). The better reader uses only the answer text, never the reference solution. The pilot now also counts answers accepted despite a format error, audits pairs that both readers keep apart for missed equivalences, and uses a token formula that counts both gained and lost stops.
**Why we think so.** Reasoning from reading code only; nothing has been measured. The generator also feeds format hints derived from the reference solution back to the model in every arm, so all results are labelled as conditional on that.
**What would prove it wrong.** A rise in stop rate whose lower limit is at least 5 points, or 10% or more of newly merged pairs being really different answers.
**Disagreements.** Both models agree the reader question matters. One point stays open: the reviewer wants runnable code and a dry run before admission, and this stage can only write text, so Claude must supply them first. Escalated.
**Next.** Claude supplies the dry run and manifest, then the replay runs (under 1 CPU-hour, 0 GPU-hours). If the reader turns out to be fair, close this thread.
~~~

~~~research-md
# Efficient mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise accuracy on mathematical computation and proofs while reducing cost. There are three parts: Part A (inference-time answering), Part B (reinforcement-learning training) and Part P (hard natural-language proofs). In the standard setting nothing checks an answer at answer time: no external verifier, no self-built test and no model judging. Accuracy is measured offline. Results are reported as accuracy, tokens, active-parameter tokens and the secondary utility U = 100·accuracy − 0.5·thousands of tokens, always next to measured baselines.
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
- C-0149 (rescoped): a reference-free reader changes the stop rate by under 5 points compared with text equality for this generator, which does not by itself show that text equality identifies equivalent constructions;
- C-0133: text equality splits identical objects;
- C-0134: valid constructions genuinely differ;
- C-0135: false merges;
- C-0136: degenerate plurality.

A zero-GPU replay on E-0101's fresh rows decides between them once Claude supplies a dry run and a configuration manifest. Code reading also found:
- C-0150: the MathConstruct generator feeds reference-derived format errors back to the model in every arm, so all its results are conditional on that help;
- C-0151: stored answers are possibly censored only when exactly 3,000 characters long.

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
- **Is the ASC-2 reader fair on MathConstruct?** The cheapest answer is the zero-GPU replay once its dry run exists. If the reader is fair, thread T08 closes.
- **Do E-0101's rows exist, and do they match the inspected generator version?** Step 0 of the replay checks both.
- **Part A.** We don't know yet whether failed Euler attempts stop early or run long, or whether replay matches direct runs. The next step is a fresh, fully logged bank of about 10–14 GPU-hours.
- **Design gate.** Design gates ask for runnable code and dry-run output that proposal stages cannot write. This is escalated to the PI.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0149
    key_solution: null
    why: "Whether the reference-free reader changes the agreement baseline's stopping on MathConstruct at all decides if any Part A comparison against it needs a new reader; a zero-GPU replay of fresh attempts settles it."
```

## Vote
The design now needs one admission step that this stage cannot perform: Claude must supply the frozen command, manifest, passing known-answer tests and a 10-row dry run. After that, the replay is queued at 0 GPU-hours and A analyzes it. If the E-0101 rows are absent or a test fails, the run is infeasible and goes to D. Expected effect on U is at most about 0.3, so the thread should close after this result.

```vote
next: A
focus: [C-0149, C-0133, C-0134, C-0135, C-0136]
reason: "Analyze the zero-GPU replay of the stop-at-agreement baseline on existing fresh MathConstruct attempts, after Claude supplies the dry run and manifest, to decide whether the reference-free reader changes stopping at all (C-0149 versus C-0133), whether agreement is rare but precise (C-0134), and whether new merges are valid (C-0135)."
est_cost_gpu_h: 0
unresolved_fatal: ["No frozen command, source and configuration manifest, passing known-answer tests or dry run exist yet; Claude must supply them before the replay is admitted"]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "Design reviews reject preregistrations because no runnable code or dry run exists, but propose and design stages can only write text (also hit by thread T07). Please allow Claude to implement and run the known-answer tests and a 10-row dry run (CPU only, minutes) before the gate review. Also note C-0150: the MathConstruct generator feeds reference-derived format errors back to the model in every one of its arms, and the same-day directive on stored rows is ambiguous for E-0101's fresh rows."
```
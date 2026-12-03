## Summary
I re-read the iteration-70 gate review, which rejected the design for the third time. It raised seven major issues. Three were the most serious: the replay used stored rows that are truncated suffixes of the graded answers, the generator gave reference-derived format feedback, and there was no runnable dry run. Fixing all of them inside the old design (a standalone replay of E-0101's stored gpt-oss-120b rows) would take a new generation panel that thread T05 has not scheduled. So I am dropping that design and parking C-0149, the hypothesis that was tied to it.

While looking for a fully logged panel to attach the reader question to, I found a more consequential instance of the same problem (C-0024: the answer reader is part of the policy). E-0102 is the running Part B screen: fresh Qwen3-4B on MathConstruct, 64 instances × 8 rollouts, no tools, full text logged. It computes its "label-free" rewards with the benchmark parser `Problem.parse`. Those rewards are finish-only F, termination-controlled shortness R = F·S, and majority-vote membership. The parser reads the **reference solution's** primitive type and list depth and coerces answers to that shape. [OBS:poc/e0102_grade.py:40,68-73] [OBS:poc/e0102_analysis.py:100-104] [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337] [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40] So thread T06's rewards may carry reference information. Whether that is material is unknown.

I propose four competing hypotheses, one of them boring. Each has an exact covariance identity and a label-free bound. One 0-GPU discriminating experiment answers them on E-0102's own rows. Those rows are fresh, uncensored, without format feedback, and inside the standard setting. The experiment depends on E-0102 and starts when it finishes.

How sure I am: the code facts come from reading the source directly, and the identities are algebra. Every effect size is reasoning only. One reading of E-0102's 80 calibration rows (unaudited) suggests the boring hypothesis is a priori most likely.

## Analysis

### What I checked this session (code and existing files, read-only)
- **E-0102 parse path.** `grade()` calls `o.parse(...)` on the text after `</think>`. `parsed` is "the benchmark parser returned an answer". `canonical = json.dumps(answer, sort_keys=True, default=str)`. F = 1 requires finish `stop`, closed thinking and `parsed`. Majority classes are `Counter(canonical)` over parsed rows. [OBS:poc/e0102_grade.py:34-73] [OBS:poc/e0102_analysis.py:100-104]
- **Reference dependence of `parse`.** `primitive_type, depth = cls.get_primitive_type(), get_depth(cls.config.original_solution)`. The answer is then parsed with that type and passed to `match_list_depth(res, depth, primitive_type)`. That function wraps scalars into lists, unwraps singletons, joins items into strings at depth 0 for string types, or raises an error ("Failed to match correct depth"). [OBS:problem.py:328-337] [OBS:parsing.py:15-40] Two consequences follow. A parse failure caused by the reference shape sets F = 0. Answers of different shapes can be coerced into one majority class. [INFER]
- **Set handling.** `normalize_string` turns `\{ \}` into `( )`, so sets become ordered lists. Two orderings of one set are therefore different classes under every reader built on this parser. [OBS:parsing.py:47-48]
- **The answer text is complete.** E-0102's `graded.jsonl` stores the full `answer_text` (everything after `</think>`), and the full generations are kept. A reader replay is exact, with no censoring of the kind C-0151 describes. [OBS:poc/e0102_grade.py:65-66] [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]
- **Calibration rows** (80 rows: 10 instances × 8 seeds; Qwen3-4B, 16,384-token cap; not audited; part of a running experiment). [OBS:host/rloop/experiments/E-0102/results/graded.jsonl]
  - 46 of 80 rows hit the cap. 8 rows did not parse. 26 parsed.
  - All 8 parse failures are on one instance (jbmo-shortlist-2018-p3__g5), and the cause is a literal `\ldots`. A reference-free reader would also reject `\ldots`.
  - No depth-match error appears.
  - Parsed attempts agreed strongly: 8/8 on konhauser-2015-2__g5 (all correct); 7 of 8 on __g6 (the odd one wrong); 5 of 6 on swiss-2018-8 (the odd one wrong).
  - One instance (swiss-2024-11-selection__g4) had 3 identical **wrong** parsed answers. That is a small example of wrong answers colliding.
  - This is weak evidence for the boring hypothesis (C-0153 below) and against frequent distinct valid constructions (C-0134), on 10 instances only. [INFER]

### Mathematical model
For instance i with K = 8 rollouts, correctness Y (offline grader), and a reward r computed through reader ρ, the replicator first-order accuracy change of one reweighting step is S(r) = mean_i Cov_i(r, Y), using empirical moments with denominator K as in E-0102 (C-0081). Compare the reference parser ρ_ref with a reference-free reader ρ_0. ρ_0 is the same balanced last-box extraction plus `parse_answer(s, primitive_type=None)`, with no `match_list_depth`. It never touches `config`.
- **Finish-only reward identity.** Let D⁺ = {F_0 = 1, F_ref = 0} and D⁻ = {F_ref = 1, F_0 = 0}. The grader needs a reference parse, so Y = 0 on all of D⁺. Then exactly
  Cov_i(F_ref − F_0, Y) = P_i(D⁻, Y = 1) − (P_i(D⁻) − P_i(D⁺))·p_i. [INFER]
  The D⁺ term, +P_i(D⁺)·p_i, is pure leakage: the reference parser removes reward from shape-wrong answers that are always graded wrong.
- **Label-free bound for any reward of the form F·g with g ∈ [0,1].** This includes E-0102's R = F·S. With ΔR = R_ref − R_0, |Cov_i(ΔR, Y)| = |E_i[ΔR(Y − p_i)]| ≤ P_i(ΔR ≠ 0) ≤ P_i(D⁺ ∪ D⁻). So |ΔC_R| ≤ δ, where δ is the panel share of rows whose parse status differs. [INFER] The bound needs no labels. If δ ≤ 2/512 ≈ 0.0039, the reader shift in the shortness reward's total covariance is below 0.005, half of E-0102's registered meaningful effect (0.010). This holds exactly on the panel.
- **Within-state covariance W.** E-0102's primary statistic is the within-state covariance W, and its states Z include submission status, so the reader can also move rows between states. ΔW is computed exactly. The bound above applies to the total covariance C only.
- **Majority reward.** When ρ_ref's canonical object is a deterministic function f of ρ_0's object, the ρ_ref partition is a coarsening of the ρ_0 partition on rows both readers parse. It can merge classes but never split them. Any pair that ρ_ref splits but ρ_0 merges therefore falsifies the function assumption. It shows the reference type changes parsing itself, for example int versus Fraction. [INFER]

### Competing hypotheses
| ID | Mechanism | Unique prediction | Falsified by | Prior |
|---|---|---|---|---|
| **C-0153** (boring: no material leakage) | Qwen3-4B answers rarely differ from the reference shape, so the reference-derived steps almost never change parse status or classes | δ ≤ 2/512 rows; ΔW and ΔC_R below 0.005 in magnitude; majority partitions identical on ≥ 95% of eligible instances | δ ≥ 3/512 with ΔW or ΔC_R magnitude ≥ 0.005 | moderate to high. The calibration rows show no depth errors, and the only parse failures are `\ldots`, which every reader rejects [OBS:graded.jsonl] |
| **C-0154** (reward leakage) | The reference parser rejects shape-wrong answers. These are always wrong, so F and R under ρ_ref carry gold information | D⁺ is not empty (≥ 3 rows); ΔS_F > 0 with the D⁺ term dominating; ΔC_R or ΔW ≥ 0.005 | D⁺ empty, or ΔC_R and ΔW below 0.005 in magnitude | low to moderate [INFER] |
| **C-0155** (reference-shaped merging) | `match_list_depth` and the reference primitive type coerce different-shape answers into one majority class | the ρ_ref partition differs from ρ_0 on ≥ 5% of instances with ≥ 2 parsed attempts, by merges only; refinement violations = 0 | partitions identical on all eligible instances, or a refinement violation, which falsifies the coarsening mechanism and points to type-dependent parsing | low to moderate [INFER] |
| **C-0134** (distinct valid constructions; updated to this panel) | Valid Qwen3-4B constructions differ at the specification level, so agreement is rare but precise | on instances with ≥ 3 correct attempts, at least half have ≥ 3 distinct valid ρ_0 keys, and Claude's audit confirms specification-level differences | most eligible instances have ≤ 1 distinct valid key | low, given the calibration agreement [OBS:graded.jsonl] |
| **C-0136** (degenerate plurality; parsed objects only) | Wrong answers collide on degenerate objects and win the plurality vote | degenerate plurality on ≥ 5% of instances, negative covariance there, S(MAJ)/S(GOLD) < 0.5 | share < 5% or ratio ≥ 0.8 | unknown [SPEC] |

A fifth outcome is a feasibility failure rather than a hypothesis: the 16k cap censors so many rows that fewer than 15 instances have ≥ 2 parsed attempts. In the calibration rows, 5 of 10 instances had none. In that case C-0155, C-0134 and C-0136 are **infeasible on this panel**. C-0153 and C-0154 stay decidable because δ and D⁺ are counted over all 512 rows.

### Discrimination table
| | δ (label-free) | D⁺ count | ΔC_R, ΔW | refinement violations | partition change share | audit inequivalent share |
|---|---|---|---|---|---|---|
| C-0153 | ≤ 2/512 | ≤ 2 | < 0.005 | 0 | < 5% | n/a |
| C-0154 | > 2/512 | ≥ 3 | ≥ 0.005 | any | any | n/a |
| C-0155 | any | any | any | 0 | ≥ 5% | reported |
| C-0134 | any | any | any | any | any | distinct valid keys confirmed |
| C-0136 | any | any | any | any | any | degeneracy and covariance |

The most discriminating measurement per GPU-hour is δ with the D⁺ count. It costs 0 GPU-hours, needs no labels, and its bound alone decides C-0153 against C-0154 on the panel.

### Power (rule 11)
- **Primary endpoint.** The primary decision is a panel-level exact quantity with a deterministic bound (|ΔC_R| ≤ δ), not a sampling test. Its variance under the boring hypothesis is identically 0. Generalising to the population would be underpowered. With δ = 0.02 concentrated in 2 of 64 instances, s_D ≈ 0.11 and MDE ≈ 2.80·0.11/√64 ≈ 0.039, which is above the 0.005–0.02 effects that matter. [INFER] So every claim is scoped to E-0102's panel of T06 development instances, and no population claim is made (rule 16).
- **Cluster-bootstrap intervals.** These are reported as achieved precision only. As the review asked, no reporting depends on them.
- **C-0134 and C-0136.** Few instances are expected to be eligible. Fewer than 10 eligible instances makes the endpoint infeasible. Otherwise intervals are reported and marked imprecise if they span both thresholds.

### Responses to the iteration-70 review
- The issues about power-gate inconsistency, stored suffixes, the directive conflict and format feedback are resolved by moving to E-0102's panel: fresh, full text, no feedback, and no stored-row recovery.
- The issue about using the same panel's SE as a power gate is resolved by an exact panel-level bound, with SEs reported only as achieved precision.
- C-0134's multiplicity threshold of at least half of eligible instances is restored, with a specification-level audit.
- In C-0135, unresolved audit items count as inequivalent for certification, and the recall over-claim is removed. Its statement is narrowed to invalid merges.
- C-0136 is restricted to parsed objects, and non-existence strings are reported separately.
- **Dry-run artifacts.** The experiment's Stage 0 runs the known-answer tests on E-0102's 80 existing calibration rows (minutes of CPU) before the main panel is read. I still cannot produce those artifacts from a text-only stage, so this goes to the PI again.

### Prior work and the precise delta
- **TTRL (arXiv:2504.16084).** Trains with majority-vote pseudo-labels as reward on unlabeled data. [FACT:arXiv:2504.16084] Its label-free status assumes that the answer extractor uses no reference information. Our delta is narrow: for construction answers the reader has to parse structure, and the benchmark parser takes that structure from the reference. [INFER]
- **arXiv:2505.22203.** Shows that rule-based verifiers create false negatives across answer formats, and that model-based verifiers can be gamed, in reinforcement learning with verifiable (gold) rewards. [FACT:arXiv:2505.22203] Our question is the opposite channel: reference information leaking *into* a reward that is meant to have no gold. [INFER]
- **Other prior work.** MathConstruct verifies constructions rather than fixed answers [FACT:arXiv:2502.10197]. Adaptive-Consistency is the closest prior form of the ASC-2 baseline [FACT:arXiv:2305.11860].

## Open questions
- **Does E-0102 finish with all 64 instances graded?** The experiment is running. If it fails, this design is infeasible as designed and goes to D.
- **Will T06's training reward code reuse `e0102_grade.py`?** Unknown. The cheapest check is reading the training code when T06 writes it. Either way the result tells T06 which reader to freeze.
- **C-0133 on gpt-oss-120b** (the text reader inside ASC-2) still needs a fully logged gpt-oss panel generated with `FMT_TRIES=0`. That is thread T05's decision. This experiment reports the text-versus-ρ_0 split rate on Qwen3-4B as a descriptive mechanism contrast only.
- **Static panel only.** A static panel cannot show how leakage grows during training, when the policy moves toward shapes the reference parser accepts. The panel bounds only the initial reward misalignment.

## Ranked shortlist
1. **The prereg below:** a reader replay on E-0102 (0 GPU-hours). It decides C-0153 versus C-0154 exactly on the panel, and screens C-0155, C-0134 and C-0136.
2. **A disclosure to T06 (C-0152):** its F, R and majority rewards depend on the reference parser, and its label-free arms must either freeze ρ_0 or report both readers.
3. **Park C-0149.** Its population (OWN-EF rows with format feedback and stored suffixes) is not the standard setting. It can be revived when T05 runs a fully logged `FMT_TRIES=0` gpt-oss panel.

## Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0152","kind":"observation","title":"E-0102 label-free rewards use reference-shaped parser","statement":"The running Part B screen E-0102 (fresh Qwen3-4B MathConstruct rollouts, 64 instances by 8 seeds) computes parse status, the finish-only reward F, the termination-controlled shortness reward R = F times the rank shortness score, and majority-vote answer classes with the benchmark parser Problem.parse, which reads the reference solution's primitive type and list depth and coerces or rejects answers to match that shape, so these nominally label-free rewards receive reference-derived structural information at reward time.","status":"observed","evidence":[{"type":"log","ref":"poc/e0102_grade.py:34-73 (o.parse on answer text; parsed, canonical and F derive from it)"},{"type":"log","ref":"poc/e0102_analysis.py:100-104 (majority classes from canonical)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337 (type and depth from config.original_solution)"},{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40 (match_list_depth coercion)"}],"parents":["C-0024","C-0150"],"predictions":["A replay of E-0102's answer texts through a reader that skips the reference type and depth steps changes parse status or majority classes on at least one row, or proves that it changes none."],"falsified_by":"E-0102's grading code is shown to call a parser that does not read config.original_solution, or the reward definitions do not use the parsed field.","source":"A"}
{"op":"add","id":"C-0153","kind":"hypothesis","title":"Reference parser steps immaterial on Qwen3-4B panel","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, the reference-derived type and depth steps of the benchmark parser change the parse status of at most 2 of the 512 rows, so the shift they cause in the shortness reward's correctness covariance, which is bounded in magnitude by the share of rows whose parse status differs, is below 0.005 (half of E-0102's registered meaningful effect), and majority partitions are identical on at least 95% of instances with two or more parsed attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"host/rloop/experiments/E-0102/results/graded.jsonl (80 calibration rows, unaudited: no depth-match parse errors; all 8 parse failures are a literal \\ldots that any reader rejects)"}],"parents":["C-0024","C-0152"],"predictions":["The number of E-0102 rows whose parse status differs between the benchmark parser and the reference-free reader is at most 2 of 512; the exact panel values of the total-covariance and within-state-covariance shifts of the shortness reward are below 0.005 in magnitude; majority partitions are identical on at least 95% of eligible instances."],"falsified_by":"At least 3 of 512 rows differ in parse status and the shortness reward's total-covariance shift or within-state-covariance shift between the two readers is at least 0.005 in magnitude, or majority partitions differ on at least 5% of eligible instances.","source":"A"}
{"op":"add","id":"C-0154","kind":"hypothesis","title":"Reference parser leaks gold into label-free rewards","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, the benchmark parser rejects answers whose shape differs from the reference solution, and such answers are always graded wrong, so the finish-only and shortness rewards computed through that parser carry gold information: by the identity Cov(F_ref - F_0, Y) = P(D-, Y=1) - (P(D-) - P(D+))p, where D+ is the set of rows that only the reference-free reader parses, the reference parser raises the rewards' correctness covariance by at least 0.005 relative to a reference-free reader.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:328-337"}],"parents":["C-0024","C-0152"],"predictions":["At least 3 of E-0102's 512 rows are parsed by the reference-free reader and rejected by the benchmark parser; the panel finish-only covariance shift is positive with the leakage term P(D+)p dominating; the shortness reward's total-covariance shift or within-state-covariance shift is at least 0.005."],"falsified_by":"No E-0102 row is parsed by the reference-free reader and rejected by the benchmark parser, or both shortness-reward covariance shifts are below 0.005 in magnitude.","source":"A"}
{"op":"add","id":"C-0155","kind":"hypothesis","title":"Reference shape merges majority-vote classes","statement":"On E-0102's fresh Qwen3-4B MathConstruct panel, the benchmark parser's reference primitive type and list-depth coercion merge answers that a reference-free reader keeps apart, so its majority-vote partition is a coarsening of the reference-free partition and differs from it on at least 5% of instances with two or more parsed attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40"}],"parents":["C-0024","C-0152"],"predictions":["The two partitions differ on at least 5% of eligible instances, only through merges, with no pair split by the benchmark parser and merged by the reference-free reader."],"falsified_by":"The partitions are identical on every eligible instance, or at least one pair is split by the benchmark parser but merged by the reference-free reader, which refutes the coarsening mechanism.","source":"A"}
{"op":"update","id":"C-0024","notes":"Iteration 75 P (thread T08): the standalone replay of E-0101's stored gpt-oss-120b OWN-EF rows is dropped after three gate rejections (stored suffixes, reference-derived format feedback, the fresh-generation directive). The reader question moves to E-0102's fully logged fresh Qwen3-4B panel, where the benchmark parser that defines Part B's label-free rewards reads the reference solution's shape (C-0152). Competing explanations: C-0153 (immaterial), C-0154 (reward leakage), C-0155 (reference-shaped merging), plus C-0134 and C-0136 rescoped to that panel. C-0149 is parked."}
{"op":"update","id":"C-0133","notes":"Iteration 75 P (thread T08): no test inside T08 for now. The gpt-oss-120b ASC-2 question needs a fully logged gpt-oss MathConstruct panel generated with FMT_TRIES=0 (thread T05's decision). E-0102's replay reports the text-versus-reference-free split rate on Qwen3-4B tool-free outputs as a descriptive mechanism contrast only, with no status change for this claim."}
{"op":"update","id":"C-0134","statement":"On fresh tool-free Qwen3-4B MathConstruct rollouts (E-0102, 8 per instance) in the no-check setting, correct attempts usually produce specification-level different construction objects, so on instances with at least 3 correct attempts at least half have at least 3 distinct valid reference-free keys that Claude's specification audit confirms as different constructions, and agreement between attempts is rare but more precise than a single attempt.","predictions":["Among E-0102 instances with at least 3 correct of 8 attempts (at least 10 such instances required), at least half have at least 3 distinct valid reference-free keys, and the audit confirms that the audited distinct-key pairs are specification-level different objects, with unresolved audit items counted against the hypothesis.","Pooled precision of pairwise agreement is reported separately from within-instance lift, each with explicit weights and empty-denominator rules."],"falsified_by":"Fewer than half of the eligible instances have at least 3 distinct valid keys, or the audit finds that most distinct-key pairs are equivalent; fewer than 10 eligible instances makes the endpoint infeasible on this panel.","notes":"Iteration 75 P (thread T08): moved from E-0101's stored gpt-oss rows to E-0102's fresh Qwen3-4B panel; the at-least-half multiplicity threshold and its eligible denominator are restored. E-0102's unaudited calibration rows show strong agreement among parsed attempts (8 of 8, 7 of 8, 5 of 6), which weighs against this claim."}
{"op":"update","id":"C-0135","statement":"On MathConstruct, part of any change in agreement-based stopping or majority classes when a stricter-equality reader is replaced by a more permissive reader comes from merging outputs that are not equivalent under the problem statement, such as hidden order, multiplicity or mis-parsed types.","predictions":["Among E-0102 attempt pairs merged by the more permissive reader and not by the stricter one (reference-free versus text, and benchmark parser versus reference-free), at least 10% are inequivalent under the problem statement, with unresolved items counted as inequivalent for certification."],"falsified_by":"The exact one-sided 95% upper bound on the inequivalent share of newly merged pairs, counting unresolved items as inequivalent, is below 5% on a census or on a uniform sample within each declared stratum.","notes":"Iteration 75 P (thread T08): statement narrowed to invalid merges (the parseability-mediated part is removed); the audit uses a census or uniform sampling without replacement within finite strata; unique-pair and event-weighted shares are reported separately, the latter with inclusion probabilities; no reader-recall conclusion is drawn from jointly split pairs."}
{"op":"update","id":"C-0136","statement":"On fresh tool-free Qwen3-4B MathConstruct rollouts (E-0102, 8 per instance) in the no-check setting, wrong attempts collide on degenerate parsed objects (empty object, scalar zero, all-equal elements), so the plurality class under the reference-free reader is degenerate on at least 5% of instances with two or more parsed attempts, plurality membership covaries negatively with correctness on those instances, and S(MAJ)/S(GOLD) over instances with mixed correctness is below 0.5.","predictions":["Degenerate plurality on at least 5% of eligible instances; negative covariance there; S(MAJ)/S(GOLD) below 0.5, with S(r) the mean over mixed instances of the denominator-8 empirical covariance and S(GOLD) the mean of p(1-p)."],"falsified_by":"The degenerate share is below 5%, or the ratio S(MAJ)/S(GOLD) has a point estimate of at least 0.8; fewer than 10 mixed instances makes the ratio infeasible on this panel.","notes":"Iteration 75 P (thread T08): restricted to parsed objects; non-existence strings are counted separately; instances without mixed correctness are excluded and counted; ties are broken by lexicographic canonical order as in E-0102. E-0102 calibration contains one instance with 3 identical wrong parsed answers (unaudited)."}
{"op":"update","id":"C-0149","status":"parked","notes":"Iteration 75 P (thread T08): parked. Its population (E-0101's stored gpt-oss-120b OWN-EF rows with reference-derived format feedback and stored suffixes) is outside the standard setting, and the 12-03 directive asks for fresh generation. Revive if thread T05 produces a fully logged gpt-oss-120b MathConstruct panel with FMT_TRIES=0."}
```

```refs-jsonl
{"id":"arXiv:2504.16084","title":"TTRL: Test-Time Reinforcement Learning"}
{"id":"arXiv:2505.22203","title":"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning"}
{"id":"arXiv:2502.10197","title":"MathConstruct: Challenging LLM Reasoning with Constructive Proofs"}
{"id":"arXiv:2305.11860","title":"Let's Sample Step by Step: Adaptive-Consistency for Efficient Reasoning and Coding with LLMs"}
```

```matrix-csv
arXiv:2504.16084,"TTRL: Test-Time Reinforcement Learning","RL on unlabeled test data, math benchmarks","majority answer over N samples is a usable pseudo-label; answers comparable by rule-based extraction","majority-vote reward drives self-improvement without labels","empirical, Qwen-family models, AIME/AMC/MATH","answer equality ill-defined for structured construction answers; extractor may use reference information","Part B baseline; our delta: the construction-answer reader used for its majority classes reads the reference shape"
arXiv:2505.22203,"From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers in Mathematical Reasoning","verifiers for RL with verifiable rewards in math","gold answers available; verifier compares response to gold","rule-based verifiers give format false negatives; model-based verifiers are hackable","empirical static and RL training studies","verifier precision/recall vary with format and policy strength","closest work on reader errors in RL rewards; our delta is reference leakage into nominally label-free rewards, not gold-verifier recall"
```

```concept
flowchart LR
  G["E-0102 fresh Qwen3-4B rollouts (64 x 8, full text)"] --> X[answer text after think]
  X --> P["benchmark parser: reference type + depth (status quo)"]
  X --> Z["reference-free reader rho_0 (changed)"]
  X --> T[text reader, descriptive]
  P --> R1[F, R=F*S, majority classes]
  Z --> R2["F, R, majority classes (changed)"]
  R1 --> D["delta: parse-status share, D+ count, dC_R, dW, partitions"]
  R2 --> D
  Y[offline grader] -.after readers fixed.-> D
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): reference-free reader replay of E-0102's rewards (T08)

- Type: discriminative (exact panel-level diagnostic; evaluation validity for Part B, standard no-check setting)
- Target claims: C-0153, C-0154, C-0155 (primary); C-0134, C-0135, C-0136 (secondary); reports C-0152.
- Question (one sentence): On E-0102's fresh, fully logged Qwen3-4B MathConstruct rollouts, does replacing the benchmark parser, which reads the reference solution's shape, with a reference-free reader materially change Part B's label-free rewards (finish-only F, shortness R = F·S, majority-vote membership)?
- Depends on: E-0102 (running). Stage 0 uses only E-0102's 80 existing calibration rows. The main panel is read after E-0102 completes and its own grading has been written.
- Scope: Qwen3-4B, E-0102's 64 development instances × 8 seeds, 16,384-token cap. Panel-level statements only; no population or training-dynamics claim.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0153 immaterial | δ ≤ 2/512; ΔC_R and ΔW below 0.005 in magnitude; partitions identical on ≥ 95% of eligible instances | δ ≥ 3/512 with ΔC_R or ΔW at least 0.005 in magnitude, or partitions differ on ≥ 5% |
| C-0154 leakage | D⁺ ≥ 3 rows; ΔS_F > 0 with the P(D⁺)·p term dominating; ΔC_R or ΔW ≥ 0.005 | D⁺ = 0, or ΔC_R and ΔW below 0.005 in magnitude |
| C-0155 reference-shaped merging | partitions differ on ≥ 5% of eligible instances, by merges only; refinement violations = 0 | identical partitions, or any refinement violation |
| C-0134 distinct valid constructions | ≥ 10 eligible instances; at least half have ≥ 3 distinct valid ρ_0 keys, confirmed by audit | fewer than half; < 10 eligible means infeasible |
| C-0135 invalid merges | ≥ 10% of newly merged pairs inequivalent (unresolved counted as inequivalent) | exact upper bound < 5% |
| C-0136 degenerate plurality | degenerate share ≥ 5%, negative covariance there, S(MAJ)/S(GOLD) < 0.5 | share < 5% or ratio ≥ 0.8; < 10 mixed instances means infeasible |
| Infrastructure artifact | a known-answer test fails, or ρ_ref does not reproduce E-0102's stored `parsed`/`canonical` exactly | none |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 development panel, 64 instances x 8 seeds)
tier: diagnostic
claim_promotion: panel_scope_only_after_audit
gpu_hours: 0
primary_metric: parse_status_disagreement_share_delta
bound: "|dC_R| <= delta (exact, label-free); materiality threshold 0.005 = half of E-0102's registered W effect 0.010"
C-0153: {delta_rows_lte: 2, abs_dC_R_lt: 0.005, abs_dW_lt: 0.005, partition_identical_share_gte: 0.95}
C-0154: {Dplus_rows_gte: 3, dS_F_gt: 0, dC_R_or_dW_gte: 0.005, falsified_if_Dplus_rows: 0}
C-0155: {partition_change_share_gte: 0.05, refinement_violations: 0, falsified_if_partition_change_share: 0}
C-0134: {eligible_min: 10, share_with_3plus_distinct_valid_gte: 0.5, audit_confirms: true}
C-0135: {inequivalent_share_gte: 0.10, falsified_if_exact_upper_lt: 0.05, unresolved_counted_as_inequivalent: true}
C-0136: {degenerate_share_gte: 0.05, covariance_on_degenerate_lt: 0, ratio_lt: 0.5, falsified_if_share_lt: 0.05, falsified_if_ratio_point_gte: 0.8, mixed_min: 10}
```

## Design
- **Manipulated variable: the reader.**
  - ρ_ref: E-0102's `o.parse` (status quo). It must reproduce the stored `parsed` and `canonical` exactly.
  - ρ_0: `extract_last_boxed_content` + `parse_answer(s, primitive_type=None)`, with no `match_list_depth`, and canonical = `json.dumps(obj, sort_keys=True, default=str)`. It must not access `config`.
  - ρ_T: whitespace-stripped last balanced box text (descriptive).
  - ρ_S: ρ_0 with list levels sorted (descriptive; flags set-order splits).
- **Controlled variables.** Identical rows and answer texts, finish reasons, think-closure, the token lengths L, the shortness score S, the states Z built with each reader's own submission status, and the offline grader Y (unchanged, read after every reader output is fixed).
- **Strongest simple baseline.** The status quo ρ_ref rewards exactly as E-0102 computes them. The comparison is paired on identical rows.
- **Model and data.** E-0102's rows: `graded.jsonl` and the full generations. Seeds: 8 generation seeds per instance (fresh, independent), and bootstrap seed 20261207 (B = 20,000, clustered by source family, reported as achieved precision only).
- **Known-answer and sanity tests (Stage 0, on the 80 calibration rows, before the main panel is read):**
  1. ρ_ref reproduces the stored `parsed` and `canonical` on all 80 rows.
  2. Planted shape mismatch: for a calibration problem with reference depth 2, a flat list is rejected or coerced by ρ_ref and parsed by ρ_0.
  3. Synthetic panels (10⁴ random draws): the identity Cov(F_ref − F_0, Y) = P(D⁻, Y = 1) − (P(D⁻) − P(D⁺))p holds to 1e-12, and |ΔC_R| ≤ δ holds on every panel.
  4. ρ_0 runs with `config` replaced by an object that raises on any attribute access.
  5. Permuting Y leaves δ, D⁺ ∪ D⁻ membership and all partitions unchanged (these outputs are label-free).
  6. Set-order test: `\{1,2\}` and `\{2,1\}` are split by ρ_ref and ρ_0 and merged by ρ_S.
  7. End-to-end dry run on the 80 rows with jobs.jsonl and a manifest (code commit, parser repository revision).

  Any failure stops the run as INFEASIBLE.

## Metrics
- **Primary.** δ (share of 512 rows whose parse status differs), D⁺ and D⁻ counts, and their exact panel values. All are label-free and computed first.
- **Secondary.**
  - ΔS_F, with the identity's terms; ΔC_R and ΔW (E-0102's own estimator, recomputed under each reader's states Z).
  - Majority partitions: change share on eligible instances (≥ 2 parsed under either reader), merge versus split counts, refinement violations, and ΔS(MAJ).
  - Text-versus-ρ_0 split rate among pairs that ρ_0 merges (descriptive for C-0133's mechanism).
  - C-0134: distinct valid keys on instances with ≥ 3 correct attempts; pooled precision and within-instance lift with explicit weights and empty-denominator rules.
  - C-0136: degenerate share, covariance, and S(MAJ)/S(GOLD) over mixed instances with denominator-8 moments; exclusions are counted; non-existence strings are reported separately.
- **Traces.** Finish reasons, cap share, think-closure, parse error messages by reader, and the eligible-instance counts.
- **Audit (Claude labels, Codex audits the labels).** Strata:
  - (a) pairs merged by ρ_ref and not ρ_0;
  - (b) pairs merged by ρ_0 and not ρ_T;
  - (c) distinct-valid-key pairs for C-0134;
  - (d) D⁺ and D⁻ rows: is the rejected answer a correct construction in another shape?

  Each stratum is a census if it has ≤ 60 items, otherwise a uniform sample of 60 without replacement (seed 20261207). The total is at most 240 items. Labels are equivalent, inequivalent, grading failure and unresolved; unresolved counts as inequivalent for certification. Event-weighted shares use inclusion probabilities.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 test fails, or E-0102 incomplete | infeasible | none | D |
| δ ≤ 2/512, ΔC_R and ΔW below 0.005 in magnitude, partitions ≥ 95% identical | reference steps immaterial on this panel | C-0153 supported (panel scope, after audit); C-0154 and C-0155 refuted on panel | tell T06 its rewards are reference-free in effect on this panel; recommend freezing ρ_0 anyway; close T08 |
| D⁺ ≥ 3 and ΔC_R or ΔW ≥ 0.005 | reward leakage | C-0154 supported (panel scope); C-0153 refuted | T06 must freeze ρ_0 for its label-free arms and report both readers; P for a reference-free reader that keeps the legitimate equivalences |
| Partitions differ on ≥ 5%, merges only, audit inequivalent share < 5% | reference-shaped but valid merges | C-0155 supported | T06's majority arm reports both readers |
| Partitions differ, with audit inequivalent share ≥ 10% | reference-shaped false merges | C-0155 and C-0135 supported | T06's majority arm uses ρ_0 |
| Refinement violation | type-dependent parsing, not coarsening | C-0155 refuted | A analyses the violating pairs |
| C-0134 or C-0136 eligible count < 10 | infeasible on this panel | none | report; no further work in T08 |
| Thresholds straddled | imprecise | none | A records imprecise |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: under 1 CPU-hour for the replay, plus the audit (≤ 240 items), within 4 hours of E-0102's completion.

## Pseudocode
```
stage0: load 80 calibration rows; KA1..KA7; any fail -> STOP INFEASIBLE
step1: assert E-0102 graded.jsonl has 512 rows and the full generations exist; manifest
step2: per row: rho_ref(stored, re-derived), rho_0, rho_T, rho_S -> parsed flag, canonical key
step3: label-free: delta, D+, D-, partitions per instance, refinement violations, eligible counts
step4: read Y: dS_F with identity terms, dC_R, dW (E-0102 estimator, reader-specific Z), dS(MAJ),
       C-0134 and C-0136 endpoints; cluster bootstrap as achieved precision
step5: audit strata (a)-(d) -> Claude labels -> Codex audits -> exact bounds
step6: results.md (readers side by side), jobs.jsonl, manifest; cleanup
```
~~~

~~~brief
**What changed.** The reader question moved from old stored rows to the running Part B screen, where we found that the "label-free" rewards are computed with a parser that reads the reference solution's answer shape.
**Question.** Does the benchmark parser, which takes the expected answer type and list depth from the reference solution, materially change Part B's label-free rewards: finish-only, shortness, and majority vote?
**Result.** One zero-GPU replay of E-0102 (fresh Qwen3-4B MathConstruct rollouts, 64 problems × 8, full text logged) under a reference-free reader. A simple bound settles it without labels: the change in the shortness reward's correlation with correctness cannot exceed the share of rows whose parse status differs. If at most 2 of 512 rows differ, the effect is below half of what E-0102 counts as meaningful. The old design on E-0101 is dropped, and its hypothesis C-0149 is parked.
**Why we think so.** Code reading plus algebra only. The 80 unaudited calibration rows show no shape-related parse failures, so "no material leak" is the most likely outcome.
**What would prove it wrong.** Three or more rows that only the reference-free reader accepts, with a reward-correlation shift of at least 0.005.
**Disagreements.** None yet; the other model reviews this at the gate. The dry-run-before-review rule is again raised with the PI.
**Next.** Run the replay when E-0102 finishes: 0 GPU-hours, under 1 CPU-hour plus a 240-item audit.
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
  - adaptive stopping of self-consistency (arXiv:2305.11860);
  - MathConstruct verifies constructions rather than fixed answers (arXiv:2502.10197);
  - majority-vote test-time reinforcement learning, TTRL (arXiv:2504.16084);
  - rule-based verifiers give format-dependent false negatives in reinforcement learning (arXiv:2505.22203).
## Current hypotheses
**Part A (thread T05, C-0100: restart policies on the inference-time frontier).** The unaudited fresh run E-0100 recorded the existing restart rule at 53.3% accuracy for 14.28 thousand tokens, one attempt at 50.7% for 10.53 thousand, and ASC-2 (stop when two answers agree, otherwise buy a third) at 54.1% for 27.09 thousand. Live hypotheses (reasoning only):
- C-0144: late answers are less precise than restarts;
- C-0145: failures are mostly early stops;
- C-0113 and C-0114: declining versus constant submission hazard.

The method candidate is C-0146, a cross-fitted cutoff restart.

**Thread T08 (C-0024: the answer reader is part of the policy or reward).**
- **New finding from code reading, C-0152.** The Part B screen E-0102 computes its finish-only, shortness and majority-vote rewards with the benchmark parser, which reads the reference solution's answer type and list depth. Those rewards may therefore not be fully label-free.
- **Competing explanations (all reasoning only):**
  - C-0153: the reference steps change almost nothing on Qwen3-4B outputs;
  - C-0154: they leak gold information, because shape-rejected answers are always wrong;
  - C-0155: they merge majority-vote classes by reference shape;
  - C-0134 (distinct valid constructions) and C-0136 (wrong answers colliding on degenerate objects), rescoped to the same panel.
- **Test.** A zero-GPU replay on E-0102's own rows will decide them once E-0102 finishes. A label-free bound makes the main decision exact on that panel.
- **Earlier code observations.** The gpt-oss MathConstruct generator feeds reference-derived format errors back to the model (C-0150), and its stored answers may be truncated at 3,000 characters (C-0151).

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

Stored-row diagnostics in threads T01, T02 and T04 were stopped for missing metadata. C-0137 (the reader inside the word-problem hint loop) is parked. C-0149 (a negligible reader contrast on stored gpt-oss rows) is parked: those rows carry format feedback and truncation, and it returns only with a fully logged gpt-oss panel generated without format feedback.
## Open questions and next step
- **Are Part B's label-free rewards really label-free on MathConstruct?** The zero-GPU replay on E-0102 answers this for that panel. If they leak, T06 must freeze a reference-free reader before training.
- **Does ASC-2's text reader handicap it on gpt-oss-120b?** We don't know yet. The cheapest test is the same replay on T05's next fully logged panel, if T05 generates it without format feedback.
- **Design gate.** Design gates ask for runnable code and dry-run output that proposal stages cannot write. This is raised with the PI again.

Infeasible, falsified and imprecise outcomes are kept apart throughout.
~~~

```threads
threads:
  - problem: C-0024
    key_hypothesis: C-0154
    key_solution: null
    why: "If the benchmark parser leaks reference-solution shape into Part B's label-free rewards, every label-free training arm must change its reader before training; a zero-GPU replay of E-0102 settles it on that panel."
```

## Vote
The old E-0101 design cannot satisfy the review without a new gpt-oss panel. E-0102's fully logged, feedback-free panel answers a sharper question that changes Part B: whether its label-free rewards use reference information. The prereg depends on E-0102, which is already running. Stage 0 runs on rows that already exist, and the main decision rests on an exact label-free bound rather than a sampling test. The next stage is analysis once the replay is queued. Priority is high because the result can change T06's reward implementation before any training is spent. I park C-0149 and escalate the dry-run admission problem again: it has blocked this thread three times.

```vote
next: A
focus: [C-0154, C-0153, C-0155, C-0134, C-0136]
reason: "Analyze the zero-GPU replay of E-0102's fresh Qwen3-4B MathConstruct rollouts under a reference-free reader, to decide whether Part B's label-free rewards (finish-only, shortness, majority vote) leak the reference solution's answer shape (C-0154) or not (C-0153), and whether majority classes are merged by reference shape (C-0155)."
est_cost_gpu_h: 0
unresolved_fatal: ["Stage 0 known-answer tests and the 80-row dry run on E-0102's calibration rows must be run by Claude before admission; a text-only stage cannot supply them"]
kill: []
park: [C-0149]
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: true
escalate_reason: "Thread T08's design has been rejected three times because no dry run exists, and propose and design stages cannot run code. Please allow Claude to run the Stage 0 known-answer tests on E-0102's existing 80 calibration rows (CPU, minutes) before the gate. Also note C-0152: E-0102's label-free rewards use a parser that reads the reference solution's answer shape, which matters for every label-free arm in thread T06."
```

Sources:
- [TTRL: Test-Time Reinforcement Learning (arXiv:2504.16084)](https://arxiv.org/abs/2504.16084)
- [From Accuracy to Robustness / Pitfalls of Rule- and Model-based Verifiers (arXiv:2505.22203)](https://arxiv.org/abs/2505.22203v2)
- [MathConstruct (arXiv:2502.10197)](https://arxiv.org/abs/2502.10197v1)
- [Let's Sample Step by Step (arXiv:2305.11860)](https://arxiv.org/pdf/2305.11860)
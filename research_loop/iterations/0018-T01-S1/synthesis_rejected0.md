# Phase C synthesis: iteration 18, S1 (diagnose), thread T01 (Part B, label-free RL in the standard no-check setting)

## Summary

Both candidates put the same thing first: a diagnostic on stored attempts that uses no GPU time. Its main target is C-0073, the hypothesis that the 0.66 shorter-attempt correctness rate on MathConstruct (from E-0040) comes only from termination state. Candidate A builds a broad "covariance census" of rewards from the replicator identity dE[Y]/dt = Cov(R, Y). Candidate B builds one validated test of the shorter-attempt rate on termination-matched pairs. Both reviewers found B's design sound. Both found real flaws in parts of A: the majority-reward cells are ill-defined on MathConstruct, the reward identities are wrong, the label-audit "bound" is invalid, and A wrongly said the E-0040 loader could be reused "as written". The reviewers split on which candidate is better overall (R1 prefers B, R2 prefers A as a base with B's safeguards). The shortlist therefore registers B's matched endpoint, with A's corrected reward covariances on Euler kept as descriptive secondary output. I am moderately confident in this merge. No measurement exists yet, so every prediction below is reasoning only.

## 1. Convergent (both candidates)

- **Diagnose before training.** The next step should be a 0-GPU diagnostic on stored rows, not a training run. Neither candidate claims that RL training clearance exists [INFER].
- **C-0073 is the primary target.** C-0073 is the hypothesis that length carries no correctness information once problem and termination state are fixed. The test is the tie-adjusted shorter-attempt correctness rate within discordant pairs matched on finish state and truncation. The rate equals 0.5 if C-0073 holds and lies above 0.5 if residual information exists, which is the information premise of C-0071 (correctness-aligned reward transfer) [INFER].
- **Data.** The panel is MathConstruct OWN-EF: 276 instances × 12 stored inference seeds in `tirsubf_OWN_mcong_medium_s{1..12}.jsonl`, problem-clustered as in `poc/discord.py` [OBS:poc/discord.py]. These are inference samples from one recipe. They are not independent training runs, and they license no population claim beyond the panel (rule 16) [INFER].
- **Baseline evidence.** E-0040 (stored-attempt trace discrimination) measured a problem-weighted, tie-adjusted shorter-attempt rate of 0.661. Its simultaneous interval was [0.545, 0.770], over about 110 MathConstruct instances with observed discordance, using recorded labels [OBS:knowledge/claims.jsonl C-0054].
- **Grader audit first (rule 14).** Labels must be audited before any number is read as a property of the reward. MathConstruct has known statement–checker mismatches (E-0004) [OBS:knowledge/claims.jsonl].
- **Outcome taxonomy.** Infeasible, falsified and imprecise outcomes are kept apart. If too few matched pairs exist, the result is called imprecise or infeasible, not a negative result [INFER].
- **Known-answer test.** Both use synthetic panels of the same shape, with a termination-only population (pooled signal positive, matched rate 0.5) and a residual-information population [INFER].

## 2. Divergent (one candidate only, survived review)

**From A:**
- **A1. Replicator reward screen.** Under replicator dynamics, the first-order accuracy change for a frozen reward R is Cov_q(R, Y). The population score S(R) = mean over problems of Cov_i(R, Y), and the ratio S(R)/S(GOLD), puts every candidate reward on one scale, including the gold-answer (RLVR) and TTRL-style majority rewards [INFER]. Both reviewers note that the identity is textbook replicator dynamics. It describes reward-weighted reweighting only. It is not the parameter-space update η·g_Yᵀ P g_R, so it cannot supply training effect sizes or power gates. That use is dropped (see §4), and the screen survives only as a descriptive statistic of the reward.
- **A2. Wrong-mode closed form (corrected).** For a frozen modal target m with mass q_m and correctness y_m, Cov(1[A=m], Y) = q_m(y_m − p). A wrong mode gives −p·q_m < 0, matching the C-0072 prediction. A correct mode gives q_m(1 − p), which equals p(1 − p) only when all correct mass sits in that one answer class [INFER; correction from R1].
- **A3. Reward–token covariance.** Cov(R, out_tokens) is a first-order predictor of how much a reward would change output length. It is useful for rules 10 and 13, but only as a model-conditional diagnostic, not as an observed gain in utility [INFER].
- **A4. Malformed-answer reward mass (C-0076).** This is the share of majority-reward mass that goes to empty, None or unparsable answers, reported with and without a rule that excludes malformed answers. It is meaningful only on Euler (numeric answers) [INFER].
- **A5. Difficulty mass (C-0077).** This is the distribution of p̂_i(1 − p̂_i) and the share of S(GOLD) that comes from problems with p̂ in (0.1, 0.9) [INFER].
- **A6. Which model made the stored rows is unknown.** The OWN-EF rows may come from gpt-oss-120b while training would use gpt-oss-20b. The cheapest check is to read the recipe metadata of those rows [INFER].
- **A7. Deferred GPU follow-ups.** (a) Measure gradient alignment in gpt-oss-20b to tell the replicator model apart from C-0071's [p(1−p)]² logit model, about 6 GPU-h, with feasibility unknown. (b) Measure variance between independent training runs for C-0078, about 14 GPU-h, with throughput unmeasured. Both are kept as deferred, with the review repairs listed in §4.

**From B:**
- **B1. Loader defects are preconditions.** R2 checked `poc/discord.py` lines 93–103 and confirmed three defects. Duplicate instance–seed rows silently overwrite earlier ones. A missing MathConstruct `out_tokens` value becomes 0. `finish` is collapsed to a submitted / not-submitted Boolean [OBS:poc/discord.py]. Any stored-row prereg in this thread needs a new loader that keeps the exact finish category and an explicit truncation flag. It must also stop on conflicting duplicates and must never treat a missing token count as zero.
- **B2. Frozen manifest.** Before any outcome is read, freeze file hashes, the checkpoint and recipe identifiers, instance IDs, seed and session lineage, and field definitions [INFER].
- **B3. Label corrections can create discordance as well as remove it.** Validation must therefore cover pairs that are currently concordant as well as discordant ones [INFER].
- **B4. Problem-weighted ratio estimator.** r_matched is the mean of per-instance rates r_i. Pair eligibility is recomputed inside each bootstrap replicate over source problems, and replicates with no eligible pair are handled by a preregistered rule [INFER].
- **B5. Same-population comparison.** Report the unmatched estimate on the same eligible instances, so that excluding instances is not mistaken for attenuation caused by matching [INFER].
- **B6. Known-answer test with planted defects.** The synthetic test also plants conflicting duplicates, missing fields, length ties and label corrections that create discordance, so it tests the implementation and not only the estimator [INFER].
- **B7. Token accounting.** Generated length (the preference signal) is kept separate from fully charged tokens. Utility is marked unavailable when costs cannot be recovered, rather than filled with zeros [INFER].
- **B8. Scoped conclusions.** A rate above 0.5 supports only C-0071's information premise. Optimizer alignment and training transfer stay untested [INFER]. R1 adds that an interval spanning 0.5 means "directional discrimination not resolved", not "no residual information". Concluding equivalence would need a separately registered margin.

## 3. Conflicts (not resolved by argument)

| # | Conflict | Cheapest resolving action | Cost |
|---|---|---|---|
| K1 | **Scope.** A registers a census over five claims; B registers only the C-0073 endpoint and defers C-0072, C-0076 and C-0077. R1 prefers B; R2 prefers A's census with B's safeguards. | Count the finish-concordant discordant MathConstruct instances and check whether Euler stores answers in parseable form. If the matched count is too small, the C-0073 endpoint is imprecise and the census of rewards on Euler becomes the only informative output. | < 1 CPU-h on gpu-server |
| K2 | **Feasibility of power.** A estimates an MDE of about 0.16 from E-0040's interval. R2 says this overstates the standard error, because the interval is simultaneous. B gives no number. | Compute the endpoint-specific cluster standard error on the matched panel using correctness labels only, without the shorter-attempt outcome: the variance of r_i under a label-permuted null. | < 1 CPU-h |
| K3 | **Validation scope.** B wants every attempt that could enter a pair validated (up to 3,312 attempts). R2 calls this unbounded and asks for a cap plus a sensitivity bound. | Time the validation of 20 attempts with the stored checker, then fix a cap. | about 1 CPU-h plus Claude's audit time |

## 4. Dropped

- **A's use of S(R) or its dispersion as the effect size or MDE for gradient and training experiments.** Dropped as a fatal flaw (R1). Covariance under replicator dynamics, parameter-space gradient alignment and trained accuracy have different units and different variance components.
- **A's SHORT identity p(1−p)(2r−1) for a normalized rank reward.** Dropped as a fatal flaw (R1). For a reward defined as the probability of beating an independent peer, Cov = p(1−p)(r − ½). Any rank reward must state its scaling.
- **A's majority-reward cells (C-0072, C-0076) on MathConstruct.** Dropped as a fatal flaw (R2). Construction problems have many valid answers, and the stored normalization only strips whitespace, so the mode reflects string identity, not answer equivalence. These cells are kept only on Euler.
- **A's claim that the diagnostic can be executed "as written" through the E-0040 loader.** Dropped as false (both reviews; see B1).
- **A's bound on the C-0075 correction from a 30-problem audit chosen by largest |Ĉov(MAJ) − Ĉov(GOLD)|.** Dropped as invalid (both reviews). A selected sample can find faults but cannot bound a population correction (rule 16), and the relevant quantity is Cov(R, e), not 100·ΔE[e].
- **A's MDE ≈ 0.16 carried into a prereg.** Dropped (R2): the interval it came from is simultaneous.
- **A's gradient sanity check** (at least 90% of problems with positive per-problem alignment under the gold reward). Dropped as invalid (R1). Cross-problem interference and gradient noise can make a correct pipeline fail it.
- **A's "diagonal positive" cell for C-0074 (shared-parameter interference, parked).** Dropped as mis-specified (R1, R2). The discriminating quantity is an off-diagonal sum built from each problem's own reward gradient.
- **A's TTRL citation (arXiv:2504.16084).** Kept out of the refs block. A marked it as an unverified recollection, and no one verified it this session.

## 5. Ranked shortlist (experiments)

1. **E-0049: validated, termination-matched shorter-attempt test on MathConstruct (B's endpoint, with A's power-count precheck and R2's bounded validation). 0 GPU-h.** It is the only cheap endpoint that both reviews accept, and it tests the empirical premise behind every length-based reward in Part B.
2. **Euler reward census (A1–A5, corrected, descriptive only). 0 GPU-h.** It contrasts the gold, majority and shorter-attempt rewards for the TTRL-style baseline, which the thread title requires. It runs as secondary output of the same job but cannot change any claim's status.
3. **Gradient alignment in gpt-oss-20b (A7a, repaired). About 6 GPU-h.** Deferred until rank 1 resolves and a single-problem smoke job shows that LoRA backward fits on one GPU.
4. **Variance between independent training runs (A7b). About 14 GPU-h.** Deferred. It needs a measured throughput, a specified optimizer and reward, and more than two runs per arm.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0080","kind":"question","title":"Stored-row loader fidelity for Part B","statement":"Before any Part B stored-row diagnostic, it must be established whether the MathConstruct OWN-EF rows (276 instances, seeds 1-12) carry an exact finish category, an explicit truncation flag, non-missing out_tokens, unique instance-seed rows and the generating model identity, because the E-0040 loader in poc/discord.py overwrites duplicate instance-seed rows, converts missing out_tokens to zero and collapses finish to a submitted Boolean.","status":"open","evidence":[{"type":"log","ref":"poc/discord.py"}],"parents":["C-0070","C-0073"],"predictions":["A field census on gpu-server reports the count of rows with missing out_tokens, conflicting duplicates, each finish category and the model identifier."],"falsified_by":"Not applicable (question); answered by the field census.","source":"both"}
{"op":"update","id":"C-0073","notes":"Iteration 18 S1 selects E-0049, a validated termination-matched shorter-attempt test on MathConstruct, as the discriminating experiment; a matched interval wholly above 0.5 falsifies C-0073 for the eligible restricted population, an interval spanning 0.5 is imprecise, and missing fields make it infeasible."}
{"op":"update","id":"C-0072","notes":"Under a frozen modal target with mass q_m and correctness y_m, Cov(1[A=m],Y)=q_m*(y_m-p), so a wrong mode gives -p*q_m; majority-reward diagnostics are defined only on Euler-style single-answer problems, not on MathConstruct constructions with whitespace-only normalization. A descriptive Euler census is secondary output of E-0049."}
{"op":"update","id":"C-0071","notes":"Replicator covariance Cov(R,Y) is a reward-reweighting quantity, not the parameter update eta*g_Y^T*P*g_R, so stored-row covariances cannot set training effect sizes or power; a normalized pairwise-win rank reward gives Cov=p(1-p)(r-1/2), not p(1-p)(2r-1), unless rescaled."}
```

```refs-jsonl
```

~~~prereg
# Preregistration — E-0049: Validated termination-matched shorter-attempt test (MathConstruct, stored rows)

- Type: discriminative
- Target claims: C-0073 (termination explains shortness), C-0071 (information premise only), C-0075 (label and accounting artifacts), C-0080 (loader fidelity)
- Setting: Part B, standard no-check setting (iii). Gold or validated labels are used only to evaluate the signal, never to build the preference. 0 GPU.
- Question: Among MathConstruct OWN-EF attempt pairs that share a problem, exact finish category and truncation status and have exactly one validated-correct attempt, is the correct attempt shorter more often than chance?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0073 (Y independent of length given problem and termination) | r_matched = 0.5; the 95% cluster-bootstrap CI contains 0.5 while the unmatched rate on the same instances is > 0.5 | CI wholly above (or below) 0.5 |
| C-0071 information premise | CI wholly above 0.5 | CI contains or lies below 0.5 |
| C-0075 (recorded-label artifact) | r_matched under validated labels differs from r_matched under recorded labels by more than the CI half-width, or eligibility changes for ≥ 10% of instances | Validated and recorded estimates agree within the CI half-width |

Model: Y ⊥ L | (i, Z) with exchangeable matched attempts gives E[W] = ½, where W = 1 if the correct attempt is shorter, 0 if it is longer, ½ on a tie. Residual information gives E[W] > ½.

## Design
- Manipulated variable: none (observational). Contrast is matched vs unmatched pairs on the same eligible instances.
- Controlled variables: problem; exact `finish` category; explicit truncation flag; `calls` within ±1 (secondary stratum); generating model and recipe from metadata.
- Strongest simple baseline: the unmatched E-0040 statistic recomputed with the new loader on the same instances.
- Model / data: stored `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` (276 instances × 12 seeds), via `python -m rloop job` on gpu-server. New loader: keeps exact finish and truncation, stops the affected instance on conflicting duplicates, treats missing `out_tokens` as missing (pair ineligible), never as 0.
- Seeds: 12 stored inference seeds (not independent training runs; panel-scoped conclusion only).
- Step 0 (manifest + feasibility, before reading W): freeze file sha256, model/recipe id, instance ids, field definitions; report counts of missing tokens, duplicates, finish categories; count instances with ≥ 1 matched discordant pair under recorded labels (n_I). Compute the label-only null standard error of r_matched by within-instance permutation of lengths (B = 2,000). MDE = 2.80·SE. Gate: if n_I < 40 or MDE > 0.10 (design alternative r = 0.60, a planning target, not a measured effect), stop and declare the endpoint IMPRECISE-BY-DESIGN; do not compute W.
- Validation: Claude validates the checker verdict for every attempt that belongs to an instance with ≥ 1 matched pair whose finish/truncation stratum has at least one correct and one incorrect attempt under either recorded or plausible-corrected labels. Cap: 600 attempts. If more are needed, validate in random instance order up to the cap and report a sensitivity bound treating unvalidated attempts' labels as adversarially flipped (worst and best case).
- Known-answer test (run first on synthetic panels of shape 276 × 12, 200 replicates each): (a) termination-only population: pooled shorter rate 0.66, matched rate 0.5; (b) residual population: matched rate 0.60; plus planted conflicting duplicates (2%), missing tokens (3%), length ties (5%), label corrections that create discordance (5%). Pass: CI covers the planted matched rate in ≥ 184/200 replicates for (a) and (b); (b) is detected (CI > 0.5) in ≥ 80% of replicates; duplicates and missing tokens are excluded, never zero-filled, in 100%.

## Metrics
- Primary: r_matched (problem-weighted mean of per-instance tie-adjusted rates) under validated labels, with 95% percentile CI from a bootstrap over source problems (B = 20,000), eligibility recomputed per replicate; replicates with no eligible instance are counted and reported, and the CI is computed over defined replicates only if ≥ 95% are defined, else the endpoint is IMPRECISE.
- Secondary (descriptive, no status changes): unmatched rate on the same instances; recorded-label r_matched; calls-matched rate; validated single-attempt accuracy, mean fully charged tokens and U = 100·acc − 0.5·ktok (marked unavailable if any charged cost is missing); Euler census (S0 seeds 1–6, 170 problems) of S(R)/S(GOLD) for GOLD, MAJ (leave-one-out mode, numeric normalization frozen before reading), and pairwise-win SHORT using Cov = p(1−p)(r−½) scaling; wrong-mode share; malformed-answer MAJ mass; share of S(GOLD) from p̂ ∈ (0.1, 0.9); Cov(R, out_tokens) per reward.
- Traces: finish category, truncation, calls, tokens, failure kind per eligible pair are reported.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Validated CI wholly > 0.5 | Residual length information within the restricted matched population | C-0073 → refuted (scoped to eligible matched panel); C-0071 note: information premise observed, transfer untested | S2 |
| Validated CI wholly < 0.5 | Longer attempts more often correct once termination is matched | C-0073 → refuted (scoped); C-0071 note: shorter-is-better premise contradicted | S2 |
| Validated and recorded estimates differ beyond CI half-width | Label artifact drives the signal | C-0075 → observation added (no supported status without audit) | S2 |
| CI spans 0.5 | Imprecise; directional discrimination not resolved | none (C-0073 stays hypothesized) | S1 only with a feasible precision gain |
| Step-0 gate or fields fail | Infeasible / imprecise-by-design | C-0080 answered; no status change on C-0073 | S1 (record recovery) or S2 with Euler census |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 6 h CPU on gpu-server, plus Claude validation of up to 600 attempts

## Pseudocode
```
rows = load_strict(manifest)            # exact finish, trunc flag; dup-conflict -> drop instance; missing tok -> NA
report_field_census(rows)
pairs = matched_discordant(rows, keys=(finish, trunc), labels=recorded)
if n_instances(pairs) < 40 or 2.80*perm_null_se(pairs) > 0.10: stop("IMPRECISE-BY-DESIGN")
assert known_answer_tests_pass()
labels_v = validate(attempts_in_candidate_strata(rows), cap=600)
for lab in (labels_v, recorded):
    W_i = per_instance_tie_adjusted_rate(matched_discordant(rows, keys, lab))
    r = mean(W_i); ci = cluster_bootstrap(rows, by=source_problem, B=20000, recompute_eligibility=True)
report(r, ci, unmatched_same_instances, acc, tokens, U, euler_census())
```
~~~

~~~brief
**What changed.** Nothing has been measured yet, but the next diagnostic is now fixed: a single test, run on stored rows, of whether the "shorter attempt is correct" signal survives once termination is matched. The broader reward census was corrected and demoted to descriptive output.
**Question.** On MathConstruct, the shorter of two attempts is the correct one 66% of the time (E-0040, recorded labels, about 110 problems where attempts disagree). Is that because short attempts are simply the ones that finished normally, or does length carry real correctness information that a label-free RL reward could use?
**Result.** E-0049 (validated termination-matched shorter-attempt test) compares attempts that share a problem, finish reason and truncation status and disagree on correctness. Its labels are re-validated by hand, capped at 600 attempts. It uses no GPU time. A first step counts the eligible problems and computes the smallest detectable effect. The run stops early if fewer than 40 problems qualify or if it cannot detect a 10-point effect.
**Why we think so.** This rests on reasoning only. Both models and both reviews agree this is the cheapest test of the premise behind length-based rewards. A code check confirmed that the old loader zero-fills missing token counts, overwrites duplicate rows and merges finish reasons into one flag, so a new loader is required.
**What would prove it wrong.** A matched rate whose interval lies wholly above 50% rules out "termination only". An interval that spans 50% is undecided, not a refutation.
**Disagreements.** One review wants the majority-vote reward analysis now, and the other wants it deferred. It runs as descriptive output on Euler only, because construction problems have no single answer to vote on.
**Next.** E-0049: 0 GPU-hours, about 6 CPU-hours plus label checking.
~~~
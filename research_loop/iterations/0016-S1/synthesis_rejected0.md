# Synthesis — Iteration 16, Stage S1 (Diagnose), main thread

## Summary

Both candidates propose the same next step: a zero-GPU repair of E-0048, the Project Euler failure-partition diagnostic. E-0048 stopped during synthetic calibration and never analysed real data. Candidate A supplies the sounder accounting and scoping: population-weighted cell contributions, an oracle ceiling kept separate from any deployable gate, and conservative label uncertainty. It also derives why the old rescue-interval rule fails more often as bootstrap replicates increase. Candidate B adds the stored-calibration fact that a planted 3.0-utility-unit ceiling is detected in only 6.8% of panels when 5% of first attempts fail. It also adds a cheap, outcome-blind inventory of Euler failures to run before any endpoint is computed. B's count-only stopping rule, its unweighted ceiling formula and its information-timing proposal (as written) did not survive review. The reviewers split on which candidate is better (R1 preferred A, R2 preferred B), so the merged design takes A as the backbone and adds B's feasibility step, rebuilt as a fixed planning-scenario power screen. Confidence: fairly high that this is the right next measurement. There is no confidence yet in any effect size, because the Euler failure frequency has not been counted.

---

## 1. Convergent (both candidates)

- **What E-0048's stop means.** E-0048 stopped during synthetic calibration, so it is evidence neither for nor against the Euler acquisition hypotheses. [OBS:experiment/audit_codex.md] [OBS:experiment/results/ka.json] The hypotheses are:
  - C-0059: on Euler, wrong first attempts that end in an observable process failure (timeout, truncation, code error, no parsable answer) are rescued by a fresh second attempt at least 10 points more often than wrong submitted answers.
  - C-0057: an open question on how large the hindsight and partition ceilings are.
  - C-0047: information that predicts whether a second attempt pays arrives mostly after the purchase decision.
  - C-0048: grading or cost distortion inflates the apparent headroom.
- **The proximate cause of the stop.** The problem-clustered percentile bootstrap for the rescue contrast R was unresolved whenever a bootstrap replicate lacked a required group. At a 5% failure rate this happened in about 41–43% of synthetic panels. [OBS:experiment/audit_codex.md] [OBS:experiment/exec_stdout.md] R is the rescue rate after a failed wrong first attempt minus the rescue rate after a normally submitted wrong first attempt.
- **The repair must run under a new registration.** E-0048 keeps its stopped status. The audit's safeguards are prerequisites to any endpoint computation [OBS:experiment/audit_codex.md]:
  - enforce input and lineage hashes;
  - charge the full cost of failed work;
  - check the production payoff code against independent expected outputs;
  - ingest audit corrections;
  - keep the true exit status;
  - report matched baselines.
- **Population and costs.** The design uses the registered 170 Euler problems and stored seeds 1–6 with cyclic ordered pairs. Results are averaged within problems, and inference resamples whole problems. The six rotations are not independent replications. The audit cap stays at 40 ordered pairs. Cost is 0 GPU-hours, at most 4 CPU-hours and about 4 person-hours of audit. [OBS:experiment/prereg.md]
- **Ceilings are not policies.** The partition ceiling A_Z and the hindsight ceiling H_D are oracle bounds, not deployable points on the accuracy–tokens frontier. Results must be shown next to ONE, ASC-2 and stored Progressive-Hint Prompting (PHP) rows. ONE keeps the first attempt. ASC-2 is the stored agreement-based two-attempt baseline. PHP re-prompts with the previous answer as a hint. [INFER]
- **Ledger updates.** No claim status changes this iteration. Infeasible, falsified and imprecise outcomes stay distinct. [INFER]

## 2. Divergent (one candidate, survived review)

**From A:**
- **Omission formula (both reviewers keep it).** With k failure-group clusters among n, one bootstrap sample omits all of them with probability (1−k/n)^n. Over B replicates, P(at least one omission) = 1 − [1 − (1−k/n)^n]^B. So the old "any replicate unresolved" rule becomes *stricter* as B grows. [INFER] R2's arithmetic check gives about 0.29 at n = 170, k ≈ 8.5 and B = 2,000. Panel-to-panel variation in k makes the observed 0.41–0.43 plausible. That check is reasoning only; it was not simulated.
- **Full-range rescue repair.** When any replicate has an empty rescue group, R is reported as the full range [−1, 1]. Such an interval counts toward coverage, never toward detection. [INFER] Both reviewers add that a defined interval need not be informative: this rule still depends on B. It therefore needs an explicit decision rule for persistently uninformative intervals.
- **Population-weighted cells.** The cell contribution is m_z = E[1{Z=z}·D], so A_Z = Σ_z max(m_z, 0). This equals Σ_z P(z)·max(E[D|z], 0), which matches the ledger's C-0057 definition. [OBS:knowledge/claims.jsonl]
- **Reporting rules.** Generated tokens and fully charged tokens are reported separately. Missing logits stay missing. Seed-5 baselines are kept apart from rotation-averaged baselines. [INFER]

**From B:**
- **The ceiling endpoint is already known to be underpowered when failures are rare.** In `ka.json` configuration KA4 cfg3, the failure probability is q = 0.05 and the ceiling is planted at 3.0 U. A lower bound above 2.0 U was detected in only 6.8% of 500 panels, against 96.6% at q = 0.5. [OBS:experiment/results/ka.json] Repairing the rescue interval does not fix this. R2 checked the number. R1 notes that the overall `ka.json` run also recorded a calibration failure, so "already calibrated" overstates it. R1 also notes that the split rescue figures (41–43% unresolved, 95–96% coverage among resolved panels) come from the audit's account of the rerun log, not from the packaged `ka.json`.
- **Outcome-blind inventory first.** Before any correctness label is read, count from the stored traces:
  - first attempts with a process failure;
  - the distinct problems that contain one;
  - the per-problem failure frequency;
  - the share of attempts whose failure metadata is unknown.
  
  Z (failure versus normal) is observable before the second attempt is bought, so counting it cannot bias the endpoint. [INFER] Both reviewers keep this step. R1 says it can only *describe* feasibility, not settle C-0059.
- **Three separate calibration numbers.** Calibration reports coverage among defined intervals, the undefined rate, and detection power as three separate numbers. [INFER]
- **Graveyard check.** G-0002 (more runtime for timed-out Euler sessions, 0 hits in 84 replays) is a different intervention from a fresh second attempt, so this design does not revive it. [INFER]
- **Repaired version of B's information-timing test for C-0047 on MathConstruct.** This is ranked second, conditional on its repair. Use one fixed payoff (the shorter-attempt selector D) under both information sets:
  - F1 is first-attempt token tercile × finished-normally.
  - F2 is F1 plus whether attempt 2 is shorter.
  
  Report any oracle-versus-selector contrast separately. Under one payoff, refining the partition guarantees A_early ≤ A_term ≤ H. [INFER] The test needs an endpoint-specific power computation. Borrowing s_D from GATE-NC (E-0047, the token-gate plus shorter-attempt method) is not enough.
- **Distortion audit for C-0048.** Audit 20 hindsight-selected Euler pairs against 20 unselected pairs, blinded, with 5 planted grader defects. This is ranked third. It is underpowered (only about 30-point enrichment is detectable [INFER]), and it needs inclusion weights and clustering before a corrected ceiling can be inferred.

## 3. Conflicts (not resolved here)

| Conflict | Position A | Position B | Cheapest resolving action and cost |
|---|---|---|---|
| Rescue-interval repair | Keep the problem-clustered bootstrap. Report [−1, 1] whenever any replicate has an empty group. | Use a cluster-adjusted Newcombe/Wilson score interval, with the effective n set to contributing problems divided by a design effect. Report "not estimable" only when an arm has zero problems. | Run both procedures on the same synthetic panels (q ∈ {0.05, 0.5}, rescue difference r ∈ {0, 0.2}, 500 panels, 170 clusters). Compare coverage among defined intervals, the undefined or full-range rate, and detection. About 1 CPU-hour, built into the prereg below as a blind instrument choice. R1 requires B's design-effect formula to be stated exactly first. |
| Does the failure rate gate the hypothesis? | No numerical MDE (minimum detectable effect) yet. Compute endpoint-specific power before any confirmatory run. | Stop and record C-0059 as "infeasible at n = 170" when planted-3 U detection at the observed q is below 50%. | Both reviewers: power also depends on the cell means, noise and number of wrong first attempts per group. Resolve by fixing the planning scenario now (done in the prereg) and recording a stop as "not run: underpowered under planning scenario". Cost: minutes of CPU. |
| Which candidate leads | R1: A. B has three fatal flaws. | R2: B. Neither has a fatal flaw in its top proposal. | Not resolved by argument. The merged prereg keeps A's estimand and scoping and B's inventory and power awareness. The first measurement (Step 0) shows which concern binds. |

## 4. Dropped

- **B's count-only disposition of C-0059.** "q below threshold ⇒ C-0059 infeasible" drew a fatal flaw from R1: failure counts and a fixed synthetic scenario cannot certify Euler power or close the hypothesis. It is replaced by a scenario-scoped power screen whose stop changes no claim status.
- **B's unweighted ceiling formula.** B summed conditional cell means without P(z) weights, which changes the estimand and inflates rare groups (R1 fatal). The weighted form replaces it.
- **B's Proposal 2 as written.** It used oracle payoff V for A_early but the shorter-attempt selector for A_term, which breaks the claimed ordering. Both reviewers flagged it, and R1 called it fatal. Only the same-payoff repair survives (Section 2).
- **B's prediction "C-0059 true ⇒ q clearly above 5%".** The ledger does not predict this (R1). Rare failures do not by themselves make the ceiling unidentifiable.
- **B's wording that terminal information on MathConstruct is "a given".** C-0054 concerns recorded labels under registered null assumptions only (R1). It is restated in that scope.
- **Reusing checks KA1–KA4 as "passing".** The audit found that they compare duplicated formulas, not production outputs (R1). They are replaced by production-function checks.

## 5. Ranked shortlist (S1 experiments)

1. **E-0049: repaired, power-screened Euler failure-partition diagnostic.** Zero GPU. It answers the question E-0048 could not, starts with an outcome-blind count that can end the line cheaply and honestly, and keeps the estimand fixed.
2. **Same-payoff information-timing test for C-0047 on MathConstruct (276 instances, 12 seeds).** Highest scientific value if powered, but its power is not yet computed and the repair is still unwritten.
3. **Blinded distortion audit of hindsight-selected Euler pairs (C-0048).** It protects the validity of all the headroom numbers, but at 20 pairs per stratum only a null-is-imprecise result is reachable.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0071","kind":"question","title":"Are Euler process failures too rare to test?","statement":"On the stored Euler first attempts (170 problems, seeds 1-6, no-check setting), are observable process failures (timeout, truncation, code error, no parsable final answer) frequent enough, and spread over enough distinct problems, that the population-weighted failure-partition ceiling and the failure-versus-normal rescue contrast could be detected under a fixed planning scenario with 170 problem clusters?","status":"open","evidence":[{"type":"log","ref":"experiment/results/ka.json"},{"type":"log","ref":"experiment/audit_codex.md"}],"parents":["C-0059","C-0057"],"predictions":["If the outcome-blind failure rate q on Euler first attempts is near 0.05, the registered simulation harness with the fixed planning scenario (failure-cell contribution 3.0 utility units, normal-cell mean -6 utility units, registered noise) detects a ceiling lower bound above 2.0 utility units in fewer than 50% of 500 panels, as it did (6.8%) in the stored q=0.05 calibration."],"falsified_by":"The planning-scenario simulation at the observed Euler failure rate and failure-problem count detects a planted 3.0-utility-unit partition ceiling in at least 50% of 500 panels and the rescue contrast has at least 30 wrong first attempts in each failure group.","source":"B"}
{"op":"update","id":"C-0059","status":"hypothesized","notes":"Iteration 16: E-0048 stopped in calibration and gave no evidence. The successor E-0049 first runs an outcome-blind failure inventory and a fixed planning-scenario power screen; a stop there is recorded as not run because underpowered, not as infeasible execution and not as falsification."}
{"op":"update","id":"C-0047","status":"hypothesized","notes":"Iteration 16: any information-timing test must use one payoff (the same selector) under both information sets; comparing an oracle-payoff early ceiling with a shorter-attempt terminal ceiling does not identify timing."}
```

---

~~~prereg
# Preregistration — E-0049: Euler failure-partition diagnostic, repaired and power-screened

- Type: diagnostic
- Target claims: C-0059, C-0057 (Euler cell), C-0071; C-0047 and C-0048 as limitations
- Setting: Part A, standard no-check setting (iii). Correctness labels are used only for offline evaluation, never as acquisition features. Claude implements, labels and measures; Codex reviews code and retained evidence. E-0048 keeps its stopped status.
- Question (one sentence): On stored Euler attempt pairs, does the observable first-attempt partition {process failure, normal submission} with the fixed shorter-attempt selector carry a population-weighted acquisition ceiling above 2.0 utility units over keeping the first attempt, and is the failure-versus-normal rescue contrast at least 10 points, given that the design is first shown to be able to detect these?

## Definitions
For each ordered pair (attempt a → attempt b) under cyclic seed rotations 1→2, …, 6→1:
- Y1, Y2 are specification-valid correctness.
- S = 1 if attempt 2 has strictly fewer generated tokens; ties keep attempt 1.
- K2 is the fully charged cost of attempt 2, in thousands of tokens, including failed work.
- Z ∈ {failure, normal}, with failure taking precedence.
- D = 100·S·(Y2−Y1) − 0.5·K2
- m_z = E[1{Z=z}·D]
- A_Z = Σ_z max(m_z, 0)
- H_D = E[max(D, 0)]
- R = P(Y2=1 | Y1=0, failure) − P(Y2=1 | Y1=0, normal)

Identity checked on every run: max(0, E[D]) ≤ A_Z ≤ H_D. A_Z is an oracle ceiling within the fixed partition, not a policy. U = 100·acc − 0.5·ktok.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0071 rare failures limit identifiability | Step 0 screen: planning-scenario detection < 50%, or fewer than 30 wrong first attempts in the failure group | Detection ≥ 50% and ≥ 30 wrong failed first attempts |
| C-0059 failure-partition opportunity | A_Z simultaneous lower bound > 2.0 U and R lower bound ≥ 0.10 | A_Z upper bound < 2.0 U, or R interval inside [−0.05, 0.05] |
| C-0047 restricted to this partition | H_D > 2.0 U (descriptive, interval reported) while the A_Z upper bound is < 2.0 U | A_Z lower bound > 2.0 U |
| C-0048 distortion | Audit corrections move A_Z across 2.0 U | Conservative correction bounds keep the A_Z class |

## Design
- Manipulated variable: none (stored-row diagnostic). The partition Z and the selector S are fixed.
- Controlled variables: the population (170 registered Euler problems, inputs `tirsub3_S0_{euler,eulert}_medium_s{1..6}.jsonl`, hashes frozen before Step 0); no replacement of missing seeds; equal-weight per-problem averaging over six rotations.
- Strongest simple baseline: ONE (keep the first attempt; registered reproduction 51.5% accuracy at 10.50k tokens). Also reported: ASC-2 and matched stored PHP rows, each as an (accuracy, mean charged tokens) point with paired differences. Seed-5 comparisons are kept separate from rotation averages.
- Model / data: stored rows only. No generation.
- Seeds: six stored seeds (cyclic rotations, not independent replications). Inference uses a problem-clustered bootstrap, B = 2,000, with a fixed random stream.

### Step 0 — outcome-blind inventory and power screen (run before any Y2 is read)
Count:
- n_F, the failure first attempts;
- the distinct problems containing a failure;
- per-problem failure frequency;
- the unknown-metadata share.

Then read Y1 only, to count wrong first attempts per Z group. Reading Y1 does not reveal R or D.

Run the registered simulation harness at the observed q and per-problem failure pattern with this planning scenario, fixed now:
- failure-cell contribution m_failure = 3.0 U, i.e. μ_failure = 3.0/q;
- μ_normal = −6 U;
- registered noise;
- 500 panels of 170 clusters.

Gate:
- If ceiling detection (lower bound > 2.0) is < 50%: stop the ceiling endpoint.
- If either Z group has fewer than 30 wrong first attempts: stop the rescue endpoint.
- If both stop: E-0049 ends and records "not run: underpowered under the planning scenario". The C-0071 prediction is met. C-0059 stays hypothesized.

Also report the linear MDE ≈ 2.80·SE_boot for E[D] as descriptive. It is not the ceiling's power.

### Step 1 — instrument choice (synthetic only, before real endpoints)
Calibrate two rescue intervals on identical synthetic panels (q ∈ {0.05, 0.5}, r ∈ {0, 0.2}, 500 panels, 170 clusters):
- (a) the bootstrap percentile interval with [−1, 1] substituted when any replicate has an empty group;
- (b) a Newcombe hybrid score interval with Wilson limits per arm. The effective n per arm is the number of contributing problems divided by a design effect equal to 1 + (m̄−1)·ICC, where m̄ is the mean contributions per problem and ICC is the one-way ANOVA intraclass correlation of the rescue indicator within problems, truncated at 0.

Selection rule, fixed now:
- Use the procedure with coverage ≥ 90% among defined intervals in all configurations that has the lower full-range/undefined rate.
- Ties go to (a).
- If neither passes, the rescue endpoint is infeasible.

A full-range or undefined interval counts toward coverage when the parameter exists, and never toward detection.

### Step 2 — prerequisites (stop on failure → infeasible)
- Lineage and input hashes enforced.
- Full cost charging of failed work.
- Production payoff functions checked against independently written expected outputs, including tie handling and the ceiling ordering.
- A deliberately broken ONE reproduction must stop the pipeline.
- Exit status and unfiltered logs retained under results/ via `python -m rloop job`.

### Step 3 — endpoints and audit
- Compute m_z, A_Z, H_D and R (if not stopped) with simultaneous intervals over the components and the rescue contrast.
- Blinded audit of ≤ 40 ordered pairs, stratified by Z × recorded discordance, with no redistribution from undersized strata. Check both answers, the gold answer and the specification.
- Corrections propagate to every pair sharing an attempt. Unaudited labels carry conservative bounds.
- If even all-favourable resolution of unaudited labels could not decide the 2.0 U threshold, record the result as validation-limited.
- Traces reported per cell: finish reasons, truncation, error kinds, generated versus charged tokens, logprob availability.

- Known-answer / sanity test:
  - Rerun the four registered synthetic ceiling configurations, requiring ≥ 90% component and propagated-ceiling coverage.
  - A deterministic empty-group fixture must return the full range or "not estimable" and an unidentified point estimate.
  - ONE must reproduce at 51.5% / 10.50k tokens.

## Metrics
- Primary:
  - Step 0 detection rates and wrong-first-attempt counts per Z group;
  - A_Z with its simultaneous interval relative to 2.0 U;
  - R with its interval relative to 0.10 and ±0.05.
- Secondary:
  - m_failure and m_normal;
  - H_D, descriptive, with a bootstrap interval;
  - E[D] with its MDE;
  - per-cell trace breakdown;
  - accuracy and tokens of ONE, ASC-2 and PHP with paired differences.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Step 0 stops both endpoints | Not run because underpowered under the fixed scenario | C-0071 note "prediction met"; C-0059 unchanged | S1: lead becomes the same-payoff MathConstruct timing test |
| Step 1 or 2 fails | Infeasible | None | S1 instrument repair |
| Audit uncertainty can flip the threshold | Validation-limited | None | S1 targeted validation design |
| Intervals cross the thresholds | Imprecise | None | S1 precision redesign |
| Both C-0059 predictions met, validated | Scoped support candidate | Submit for audit (supported only after audit) | S2 gap review; no method claim |
| A registered falsifier met, validated | Scoped negative | Submit for audit (refuted only after audit) | S2; no generalisation beyond this partition and selector |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 8 h (≤ 4 CPU-h analysis, ≤ 4 person-hours audit)

## Pseudocode
```
freeze_hashes(inputs); assert population == 170
inv = count_failures(first_attempts)                 # no labels
wrong = count_Y1_zero_by_Z(first_attempts)           # Y1 only
pow_ceiling = simulate(q=inv.q, pattern=inv.per_problem, m_fail=3.0, mu_norm=-6, panels=500)
ceiling_on = pow_ceiling >= 0.50
rescue_on  = min(wrong.failure, wrong.normal) >= 30
if not (ceiling_on or rescue_on): record("not run: underpowered"); exit
interval = choose_rescue_interval(calibrate([bootstrap_fullrange, newcombe_deff]))
run_prereq_checks()  # lineage, full cost, production KA, broken-ONE must stop
pairs = cyclic_pairs(seeds 1..6); D = 100*S*(Y2-Y1) - 0.5*K2
est = problem_cluster_bootstrap(m_z, A_Z, H_D, R, B=2000, simultaneous=True)
apply_audit(<=40 pairs, blinded, propagate); bounds_for_unaudited()
report(est, traces, baselines=[ONE, ASC2, PHP]); classify(decision_rule)
```
~~~

~~~brief
**What changed.** Nothing new was measured. Both models agree on one zero-GPU diagnostic to replace the stopped Euler experiment, and it now begins with an outcome-blind count that can show cheaply whether the question can be answered at all.
**Question.** On stored Project Euler attempt pairs (170 problems, 6 seeds) in the standard no-check setting, do first attempts that end in an observable process failure (timeout, truncation, code error, no answer) mark where buying a second attempt pays more than 2.0 utility units? Utility is 100 × accuracy − 0.5 × thousands of tokens.
**Result.** A new registration, E-0049, has three steps. First, it counts Euler process failures without reading outcomes and checks, under a fixed planning scenario, whether the design could detect a 3-unit ceiling. Second, if it can, it picks a rescue-rate interval that stays defined for rare groups, by comparing two interval methods on synthetic data. Third, it measures the population-weighted ceiling and the rescue difference, next to the one-attempt baseline (51.5% accuracy at 10.5 thousand tokens), the agreement baseline and Progressive-Hint Prompting.
**Why we think so.** This is reasoning only, plus a stored calibration run. When 5% of first attempts fail, a planted 3-unit ceiling was detected in only 6.8% of 500 synthetic panels, and the old interval could not be formed in about 42% of them.
**What would prove it wrong.** The ceiling's upper bound falls below 2.0 units, or the rescue difference is confined within ±5 points.
**Disagreements.** The two models disagree on how to repair the rescue interval: substitute the full range, or use a score interval with a design-effect correction. The synthetic comparison settles this. One reviewer preferred each candidate.
**Next.** Run E-0049. It needs 0 GPU-hours, at most 4 CPU-hours and 4 hours of auditing.
~~~
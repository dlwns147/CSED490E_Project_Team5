# Synthesis — Iteration 16, Stage S1 (Diagnose), main thread

## Summary

Both candidates studied E-0048, the stopped Project Euler failure-partition diagnostic. It stopped during synthetic calibration and never read real data, so it gives no evidence for or against any Euler hypothesis. Both propose a zero-GPU repair under a new registration. Candidate A keeps the original estimand and its safeguards, and shows why the old "unresolved" rule gets stricter as more bootstrap replicates are drawn. Candidate B adds two things: an outcome-blind inventory of failure metadata, and the point, already visible in the stored calibration, that the ceiling endpoint is weak when failures are rare (6.8% detection of a planted 3.0-unit ceiling at a 5% failure rate).

The merged top proposal is E-0049 (proposed, not yet run). It is a fully specified repair:
- a label-free inventory step;
- planning simulations that only decide whether the endpoints are worth computing and never change a claim;
- a calibrated choice between two rescue-interval procedures;
- the restored executable details of the E-0048 registration.

How informative Euler actually is remains unknown. We are confident about the instrument problems and have no estimate of the scientific effect sizes.

This revision addresses every issue in the checker feedback. The rest of the document describes the result as it now stands.

---

## 1. Convergent (both candidates)

- **E-0048 stopped validly and gives no scientific evidence.** The rescue-rate interval could not be formed in many synthetic panels at a 5% failure rate. The stop therefore says nothing for or against C-0059 (observable process failures predict rescue by a fresh second attempt), C-0057 (restricted acquisition ceilings), C-0047 (decision-relevant information arrives after the acquisition decision) or C-0048 (grading or cost distortion inflates apparent headroom). [OBS:experiment/audit_codex.md] [OBS:experiment/exec_stdout.md]
- **Repair rather than replace.** Both keep the same population (170 Euler problems, stored seeds 1–6, cyclic ordered pairs 1→2 … 6→1, averaged within each problem), the same keep-the-shorter-attempt selector and the same 2.0-utility-unit threshold. Utility is U = 100·accuracy − 0.5·thousands of tokens. Both resample whole problems and both say rotations are not independent replications. [OBS:experiment/prereg.md]
- **Safeguards from the audit are prerequisites.** Before any endpoint is computed, the work must: propagate exit status; enforce lineage and input hashes; charge full costs, including failed work; ingest audit corrections; test production payoff code rather than duplicated formulas; and report matched baselines (ONE = keep the first attempt; ASC-2 = stored agreement-based continuation; PHP = Progressive-Hint Prompting). [OBS:experiment/audit_codex.md]
- **Cost.** Both proposals use 0 GPU-hours, at most 4 CPU-hours, and an audit capped at 40 ordered pairs. [OBS:experiment/prereg.md]
- **Scope.** Neither proposes a method. Part B (reinforcement learning) stays with thread T01. [OBS:STATE.yaml]

## 2. Divergent (survived review)

- **(A) Omission-probability derivation.** Suppose a synthetic panel has k failure-group clusters among n clusters, and group membership is fixed within each cluster. One bootstrap sample then misses the failure group with probability (1−k/n)^n. Across B replicates, at least one misses it with probability 1−[1−(1−k/n)^n]^B. The old "unresolved if any replicate lacks a group" rule therefore gets stricter as B grows. Review R2 checked this by hand: n = 170, k ≈ 8.5 and B = 2,000 give about 0.29, and panel-to-panel variation in k makes the observed 0.41–0.43 plausible. That check is reasoning only; nobody simulated it. [INFER]
- **(A) Correct ceiling weighting.** The cell contribution is m_z = E[1{Z=z}·D], so A = Σ_z max(m_z, 0) is equivalent to Σ_z P(z)·max(E[D|z], 0). [INFER]
- **(A) Oracle, not policy.** The partition ceiling is an oracle bound inside a fixed partition. It is not the value of a deployable gate. [INFER]
- **(B) Ceiling power is already known to be low in the rare-failure scenario.** In the stored calibration, the configuration with failure probability 0.05 and a planted ceiling of 3.0 units found a lower bound above 2.0 in 6.8% of 500 panels. At failure probability 0.5 it found one in 96.6%. Repairing the rescue interval does not fix this. These are synthetic numbers and do not measure Euler's detection probability. [OBS:experiment/results/ka.json]
- **(B) Outcome-blind inventory.** The failure flag Z is observable before attempt 2 is bought. Counting failures, the problems that contain them, failures per problem and unknown metadata therefore reads no correctness label and cannot bias any endpoint. Both reviews kept this idea, but only as preparation. [INFER]
- **(B) Separate reporting.** Report the not-estimable rate, coverage and detection separately. [INFER]
- **(B) Graveyard check.** G-0002 tested more runtime for timed-out Euler sessions and found 0 hits in 84 replays. A fresh second attempt is a different intervention, so this proposal does not revive G-0002. [INFER]
- **(B, ranked lower) Information-timing test on MathConstruct, corrected.** This test targets C-0047 and uses stored OWN-EF attempts (276 instances, 12 seeds). It compares a pre-purchase partition F1 (the first attempt's token tercile crossed with normal versus failed finish) with a terminal partition F2 (F1 plus whether attempt 2 is shorter). Both partitions must use the **same payoff D**: buy attempt 2 and keep the shorter attempt. Any comparison with oracle selection is reported as a separate contrast. Its precision is unknown until the minimum detectable effect is computed from stored per-problem payoffs. [INFER]
- **(B, ranked lowest) Distortion-enrichment audit for C-0048.** Claude audits 20 ordered Euler pairs that the hindsight oracle selects and 20 it does not, blind to stratum, and compares defect rates. **Its precision is unknown.** Review R1 found that B's figure of "about 30-point enrichment detectable" had no variance or clustering model. Before this audit is ranked or run, it needs inclusion probabilities, handling of dependence within problems, and a power calculation. [INFER]

## 3. Conflicts (not resolved by argument)

| Conflict | Position 1 | Position 2 | Cheapest resolving action and cost |
|---|---|---|---|
| Which candidate should anchor the synthesis | Review R1: A, because its accounting is coherent and B's count gate cannot settle power. | Review R2: B, because it alone uses the stored 6.8% detection figure. | Nothing to measure. The merged design takes A's estimand and safeguards, uses B's inventory and power concern only as preparation, and does not use B's count-only stopping rule. |
| Severity of B's Proposal 1 and Proposal 2 problems | R1: fatal (count-only gate, unweighted ceiling, payoff changes between information sets). | R2: fixable. | For the payoff problem, recompute the C-0047 timing quantities on stored MathConstruct rows with one fixed payoff, once a power calculation passes (≈1 CPU-hour). For the other two, the fixes below make the disagreement moot. |
| Rescue interval: full range [−1, 1] (A) or a cluster-adjusted Newcombe score interval (B) | A's version is always defined but can stay uninformative. | B's version needs a design-effect formula and handling of problems that appear in both groups. | Calibrate both on the same synthetic panels, including heterogeneous rotations and shared problems. A rule fixed in advance picks one (E-0049 Step 2, ≈1 CPU-hour). |

## 4. Dropped

- **B's count-only stopping rule** ("planted-3 detection below 50% at the observed failure rate means C-0059 is infeasible"). Review R1 found it fatal: power also depends on payoff sizes, variance, dependence and the number of wrong first attempts. In its place is a fully specified planning simulation whose result is **preparation only** and never changes a claim's status.
- **B's unweighted ceiling definition.** Review R1 found it fatal: it changes the estimand. It is replaced by A's weighted m_z.
- **B's Proposal 2 as written**, with oracle payoff early and shorter-selector payoff late. Review R1 found it fatal because the assumed ordering A_early ≤ A_term does not hold. Only the corrected version in section 2 is kept.
- **The statements "C-0059 true implies q clearly above 5%" and "the MathConstruct terminal signal is a given."** Review R1 found these unsupported by the ledger. C-0054 concerns recorded labels under registered null assumptions.
- **The 30-wrong-attempts threshold and the precision claims about Proposal 3** from the rejected synthesis. The checker found them unsupported, so they are removed.

## 5. Ranked shortlist

1. **E-0049: repaired, endpoint-gated Euler failure-partition diagnostic** (0 GPU-hours). It addresses the stop that both reviews named, keeps the estimand, and stops each endpoint separately when planning shows it cannot be informative.
2. **C-0047 timing test on MathConstruct with one fixed payoff** (0 GPU-hours). It has higher scientific value if it is powered, but its minimum detectable effect has not been computed. It is also relevant to T01.
3. **C-0048 enrichment audit** (about 4 person-hours). It protects the validity of the hindsight numbers, but its precision is unknown and must be calculated before it is run.

**Why the top proposal beats the others.** E-0048 has not answered its question yet. The repair removes a demonstrated obstacle at zero GPU cost. The new planning steps also stop Claude from spending audit effort on an endpoint that the planning scenario already shows to be hopeless.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0079","kind":"observation","title":"Rare-failure ceiling detection weak in E-0048 calibration","statement":"In the E-0048 synthetic calibration (500 panels of 170 independent problem clusters, six identical contributions per cluster), the Bonferroni-propagated failure-partition ceiling interval detected a lower bound above 2.0 utility units for a planted 3.0-unit ceiling in 6.8% of panels when the failure probability was 0.05 and the failure-cell mean gain was 60 units, versus 96.6% when the failure probability was 0.5.","status":"observed","evidence":[{"type":"log","ref":"experiment/results/ka.json"}],"parents":["C-0059","C-0057"],"predictions":[],"falsified_by":"","source":"B"}
{"op":"update","id":"C-0059","status":"hypothesized","notes":"E-0048 stopped in synthetic calibration without reading real Euler data, so it gives no evidence on this claim; E-0049 is proposed as the repaired diagnostic, and planning-stage stops record the endpoint as not run, without changing status."}
```

No new papers were cited, so no refs, matrix or graveyard blocks are needed.

~~~prereg
# Preregistration — E-0049: Repaired, endpoint-gated Euler failure-partition diagnostic

- Type: diagnostic.
- Part and setting: Part A, inference-time answering; standard no-check setting. Correctness labels are used only for offline evaluation and never as acquisition features.
- Target claims: C-0059 (observable process failures predict rescue by a fresh second attempt), C-0057 (restricted acquisition ceilings), C-0047 (decision-relevant information arrives after the acquisition decision, restricted to this partition), with C-0048 (grading/cost distortion) as a validity limitation.
- Question: Under validated labels and complete costs, does the binary process-failure partition of Euler first attempts, combined with the fixed keep-the-shorter-attempt selector, give an oracle partition ceiling above 2.0 utility units over keeping the first attempt, and is the rescue rate after a failure at least 10 percentage points higher than after a wrong submitted answer?
- Relation to E-0048: E-0048 keeps its stopped, infeasible status. This is a new registration.
- Execution owner: Claude. Codex reviews code and artifacts only, without labelling or measuring.

## Definitions
- Y1 and Y2: specification-valid correctness of attempts 1 and 2 in an ordered pair.
- S = 1 when attempt 2 has strictly fewer generated tokens; ties keep attempt 1.
- K2: the fully charged cost of attempt 2 in thousands of tokens, including every incurred stage and failed work.
- Z ∈ {failure, normal}. Failure means at least one documented timeout, generation truncation, code error, or absent parsable final answer. Failure takes precedence when an answer was also submitted.
- D = 100·S·(Y2 − Y1) − 0.5·K2: the utility change from buying attempt 2 and keeping the shorter attempt, relative to ONE (keep attempt 1).
- m_z = E[1{Z=z}·D]. Partition ceiling A = max(m_failure, 0) + max(m_normal, 0): the best gain available to an oracle that knows which of the two cells has a positive average payoff. Hindsight ceiling H = E[max(D, 0)]. Identity: max(0, E[D]) ≤ A ≤ H.
- Rescue-rate difference R = P(Y2=1 | Y1=0, failure) − P(Y2=1 | Y1=0, normal): among wrong first attempts, how much more often a second attempt is correct after a process failure than after a wrong submitted answer.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0059 | Validated lower limit of A > 2.0 and lower limit of R ≥ 0.10 | Upper limit of A < 2.0, or an R interval wholly inside [−0.05, 0.05] |
| C-0047 (restricted to this partition) | Upper limit of A < 2.0 while H > 2.0 (H is descriptive only; no interval is claimed) | Lower limit of A > 2.0, which contradicts only this restricted prediction |
| C-0048 | Corrected or uncertainty-bounded labels and costs change the threshold classification of A | This bounded audit cannot refute population-wide distortion |

## Design
- Manipulated variable: none. This is retrospective accounting on frozen attempt pairs.
- Controlled variables: population, seed ordering, selector, partition, token convention, baseline matching, random streams, audit cap.
- Model/data: stored gpt-oss attempts from E-0047 on the registered 170 Project Euler problems.
- Seeds: 1–6, cyclic ordered pairs 1→2, …, 6→1. Average the six contributions within each problem before aggregating. Resample whole problems. Rotations are not replications.
- Strongest simple baseline: ONE, 51.5% accuracy at 10.50 thousand tokens (historical convention). Also report matched ASC-2 and PHP (registered seed-5 base, `php_eul_s73` records). Report seed-5 comparisons separately from rotation-averaged ones. Any unavailable baseline is reported as unavailable.

### Fixed input resolution and execution (restored from E-0048)
- Project root: `~/SJ/POSTECH/nlp`.
- Resolve only the Euler entries of `poc/stratledger.py::files()`: `tirsub3_S0_{set}_medium_s{seed}.jsonl`, with set ∈ {euler, eulert} and seed 1–6.
- Population: `run_compute.problems` for those sets. Keep set-qualified row identifiers and the problem-cluster mapping.
- Missing or duplicate required rows make the original-panel endpoints infeasible. Seeds are never substituted.
- Before any endpoint is computed, freeze resolved absolute paths, SHA-256 hashes of the inputs, population identifiers, parser/dependency hashes, execution lineage and the script hash. Later stages must find identical hashes.
- Implementation: `poc/euler_failure_diagnostic.py`, revised. Claude submits the revision for review; this registration does not assert that it exists in final form.
- Run through `python -m rloop job` or the approved wrapper `gpu-server_job.sh`. Each `jobs.jsonl` row keeps the command, timestamp, actual return code, elapsed seconds and the unfiltered log. Outputs are versioned. No other session's files are edited.
- Missing metadata: unknown Z or finish metadata stays unknown. A missing flag is not evidence of normal completion unless the logging schema establishes it. Any first attempt with unknown required Z, provenance or cost makes the original-panel endpoints infeasible.

### Bounded evaluation audit (restored)
- At most 40 ordered pairs: 10 from each cross-stratum of first-attempt failure status × recorded correctness discordance.
- Sorting and sampling: sort pair keys, then sample uniformly without replacement with PCG64 seed 20261213. A stratum with fewer than 10 pairs is audited in full, and unused places are not redistributed.
- Claude audits both answers, the gold answer and the specification, blind to selector decisions and payoffs. Keep stratum sizes, inclusion probabilities and unresolved judgments. Apply corrections wherever an attempt reappears.
- Unaudited or unresolved labels stay uncertain. Each linear contribution is bounded over the possible binary values, and H is recomputed after corrections. If this uncertainty can change the threshold classification, the result is validation-limited and no claim changes.

## Steps and endpoint-specific gates

**Step 0: label-free inventory (preparation only).** From first-attempt traces only, with no Y1, Y2 or D read:
- n_F, the number of failed first attempts out of 1,020 ordered pairs;
- the number of distinct problems with at least one failure;
- the per-problem failure counts (0–6);
- the unknown-metadata count;
- finish reasons and truncation counts.

Let q̂ = n_F/1020. This step changes no claim. If n_F = 0, the failure cell is empty. A and R are then recorded as **not estimable on this population**, a separate outcome from "not detected", and the run ends after the baselines are reported.

**Step 1: planning simulations (preparation only, no scientific disposition).** All panels keep the observed matrix of Z_ij (problem i, rotation j) from Step 0, so within-problem heterogeneity of failure status is preserved. Each configuration uses 500 panels and 2,000 bootstrap replicates. A planning result can only stop an endpoint from being computed ("not run: planning scenario underpowered"). It never changes a claim's status and never says what Euler's true power is.

- *Ceiling scenario.* D_ij = μ_{Z_ij} + u_i + e_ij, with u_i ~ N(0, τ²) and e_ij ~ N(0, σ²), independent, and no clipping. Set μ_normal = −6 and μ_failure = 3/q̂, so the planted A = 3.0. Planning values are σ_total = 30 units with an intraclass correlation (ICC) of 0.3, plus sensitivity runs at σ_total ∈ {20, 40}. These values are assumptions, not estimates. If 3/q̂ > 100, which exceeds the largest possible per-pair gain, the planted ceiling is impossible: the ceiling endpoint is recorded as "not estimable at this failure prevalence" and is not computed.
- *Rescue scenarios.* These use a label-free planning law in which no observed label is read:
  - Y1_ij ~ Bernoulli(π_i), with π_i ~ Beta (mean 0.515, ICC 0.5);
  - Y2_ij ~ Bernoulli(clip(p_i + r·1{Z_ij = failure}, 0, 1)), with p_i ~ Beta (mean 0.30, ICC 0.5) and r ∈ {0, 0.20}.
- *Gates.* Ceiling: detection (lower limit > 2.0) of at least 0.80 at σ_total = 30. Rescue prediction: detection (lower limit > 0) of at least 0.80 at r = 0.20. Equivalence falsifier: P(interval ⊂ [−0.05, 0.05]) of at least 0.80 at r = 0. Each gate applies only to its own endpoint, and an endpoint whose gate fails is not computed on real data.

**Step 2: interval calibration and selection.** Every interval is built at per-interval level 1 − 0.05/6 (Bonferroni over m_failure, m_normal and R). Two rescue procedures are compared:
- **BOOT-FR**: the problem-clustered percentile bootstrap of the ratio estimator R̂ = Σ_i a_iF/Σ_i n_iF − Σ_i a_iN/Σ_i n_iN. Here n_ig counts wrong first attempts of problem i in group g, and a_ig counts those whose second attempt is correct. A problem that contributes to both groups is resampled jointly, which keeps that dependence. If any replicate has a zero denominator, the output is the explicit set [−1, 1].
- **NEWC-CL**: Newcombe hybrid score interval. Arm proportions are p̂_g = Σa_ig/Σn_ig, with Wilson limits at level 1 − 0.05/6 computed on effective size N_g/deff_g. The design effect is deff_g = 1 + (m̄_g − 1)·ρ̂_g, where m̄_g is the mean cluster size among contributing problems and ρ̂_g is the one-way ANOVA ICC truncated to [0, 1]. If ρ̂_g is undefined (fewer than two contributing problems, or zero denominator), set ρ̂_g = 1. Newcombe's construction assumes independent arms; shared-problem dependence is tested through calibration, not assumed away.

The two procedures are calibrated on:
- the original fixed configurations: q ∈ {0.05, 0.5}, r ∈ {0, 0.20}, six identical contributions per cluster;
- the Step 1 heterogeneous-rotation, shared-problem scenarios.

Outputs fall into three classes: "not estimable" (an observed zero denominator, which is not a confidence set), "full-range [−1, 1]" (a valid but uninformative set), and an informative interval. Report:
- the not-estimable rate;
- the full-range rate;
- unconditional coverage, where not-estimable panels count as non-covering and full-range panels as covering;
- coverage among informative intervals;
- detection, where full-range panels never count.

*Selection rule.* Choose the procedure with unconditional **joint** coverage of all three intervals in the same panel ≥ 0.93 in every configuration. That is the 0.95 family target minus Monte Carlo slack 2·√(0.95·0.05/500) ≈ 0.02. If both pass, choose the one with higher mean detection at r = 0.20, and BOOT-FR on a tie. If neither passes, the rescue endpoint is infeasible and only the ceiling may continue. The ceiling intervals for m_failure and m_normal also need joint coverage ≥ 0.93, and propagated-ceiling coverage ≥ 0.93, in every configuration. Otherwise the ceiling endpoint is infeasible. There is no retuning within this registration.

**Step 3: instrument checks.**
- Enumerate binary correctness pairs through the production payoff functions and compare against independently specified expected outputs (algebra, tie retention, full acquisition charging).
- max(0, E[D]) ≤ A ≤ H to a tolerance of 10⁻⁹.
- A deterministic empty-group fixture must return "not estimable" with no point estimate.
- Reproduce ONE at 51.5% and 10.50 thousand tokens at the published rounding precision. A deliberately broken reproduction fixture must stop the run.
- Failure of any of these makes everything infeasible.

**Step 4: endpoints on real data** (only those still active): labels, audit, recorded and corrected or uncertainty-bounded contributions, intervals, and the precision reports below.

## Metrics
- Primary: A (via the m_z intervals, propagated as [max(L_F,0)+max(L_N,0), max(U_F,0)+max(U_N,0)]) and R, in recorded-label and corrected/uncertainty-bounded versions.
- Secondary: H (descriptive), per-cell finish reasons, truncation, error kinds, generated versus charged tokens, logprob availability (missing stays missing), leave-pair-out correctness frequency next to each rescue group, and accuracy, mean charged tokens and U for ONE, ASC-2 and PHP with paired differences.
- Precision report: the problem-level s_D and bootstrap SE for each linear contribution, with MDE ≈ 2.80·s_D/√170 = 2.80·SE_boot (the SE is not divided by √n again). This is not the MDE of the nonlinear ceiling or of any learned gate.

## Inference and random streams
- 2,000 problem-clustered bootstrap replicates, PCG64 seed 20261213, keeping every rotation of each sampled problem; tail probability 0.05/6 per side.
- Synthetic streams: `numpy.random.SeedSequence(20261213).spawn` indexed by (step, configuration, panel), drawn separately from the bootstrap stream.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| n_F = 0, or the planted ceiling is impossible | Not estimable on this population | None; note on C-0059 | S2 review; the corrected MathConstruct timing test becomes the lead |
| A Step 1 planning gate fails for an endpoint | That endpoint is not run (planning scenario underpowered) | None | S1 precision redesign for that endpoint |
| Calibration, provenance, cost or instrument check fails | Infeasible | None | S1 instrument repair |
| Audit uncertainty can change the classification | Validation-limited | None | S1 targeted validation design |
| Intervals cross the thresholds | Imprecise | None | S1 redesign |
| Validated intervals meet both C-0059 predictions | Scoped candidate evidence (oracle ceiling, not a method) | Only after the audit of E-0049 | S2, then S3 if justified |
| Validated intervals meet a C-0059 falsifier | Scoped negative evidence | Only after the audit | S2 |

## Budget
- Max GPU-hours: 0. Max CPU: 4 CPU-hours. Max audit: 4 person-hours. Max wall-clock: 8 hours.
- At any cap, keep the artifacts and report incomplete work. Do not shrink calibration repetitions, expand the audit or generate attempts.

## Pseudocode
```
freeze inputs, hashes, lineage; stop if required rows/metadata/costs missing
step0: label-free inventory -> q_hat, Z matrix
active = {ceiling, rescue_pos, rescue_equiv}
if n_F == 0: mark A,R not_estimable; active = {}
if 3/q_hat > 100: mark ceiling not_estimable; active -= {ceiling}
step1: for e in active: simulate planning gate; if power < 0.80: mark e not_run_underpowered; active -= {e}
step2: calibrate ceiling intervals and BOOT-FR / NEWC-CL
       if ceiling joint coverage < 0.93: mark ceiling infeasible; active -= {ceiling}
       proc = select(BOOT-FR, NEWC-CL) or None
       if proc is None: mark rescue infeasible; active -= {rescue_pos, rescue_equiv}
step3: production/algebra/fixture/reproduction checks; stop all if any fail
report baselines (always)
if active: audit sample (PCG64 20261213); corrected + bounded contributions
for e in active: compute e with its own selected procedure only
report every endpoint's disposition; no automatic claim promotion
```
~~~

~~~brief
**What changed.** Nothing new about Euler. The stopped failure-partition diagnostic, E-0048, is now matched by a fully specified repair, E-0049 (proposed, not yet run), which checks separately whether each measurement can be informative before computing it.
**Question.** Can we test whether Euler first attempts that end in a process failure (timeout, truncation, code error, no parsable answer) are worth a fresh second attempt?
**Result.** E-0049 computes two quantities:
- the "partition ceiling", the best gain over keeping the first attempt available to an oracle that knows whether to retry after failures and after normal answers;
- the "rescue-rate difference", how much more often a retry is correct after a failure than after a wrong answer that was submitted normally.

A count of failures that reads no correctness labels, plus planning simulations, decides only whether each quantity is worth computing. They never change a claim. Whether real Euler data is informative remains unknown.
**Why we think so.** Reasoning only, plus synthetic calibration: in E-0048's simulations a real 3-unit ceiling was detected only 6.8% of the time when 5% of attempts fail.
**What would prove it wrong.** A ceiling upper limit below 2 utility units, or a rescue difference confined to ±5 percentage points.
**Disagreements.** One model preferred keeping the original design; the other wanted an early feasibility check. Both are kept, the check as preparation only.
**Next.** Run E-0049: 0 GPU-hours, at most 4 CPU-hours and 4 hours of auditing.
~~~
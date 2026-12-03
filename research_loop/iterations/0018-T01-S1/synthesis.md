I've read everything and am writing the merged synthesis now. Every one of the checker's 10 issues is addressed below.

# Synthesis — Iteration 18, Stage S1 (diagnose), Thread T01 (Part B: label-free reinforcement learning for math computation)

## Summary

I merged two independent S1 proposals (Candidates A and B) and their two blind reviews (R1 and R2). The aim was to find the first diagnostic for thread T01. T01 asks whether reinforcement learning (RL) with a reward that needs no gold labels can improve math computation on the accuracy–tokens trade-off.

Both candidates make the same top choice. It is a 0-GPU-hour test on stored attempts of whether the MathConstruct "shorter attempt is more often correct" signal survives once two attempts are matched on how they terminated. That signal is C-0054 (rate 0.661 against chance 0.5, from E-0040, the stored-attempt trace-discrimination experiment).

The candidates differ on breadth:
- **A** adds a reward–correctness covariance census and two GPU follow-ups.
- **B** registers only the matched test, with stricter loader, validation and lineage safeguards.

The reviews split. R1 prefers B and finds three fatal flaws in A's census. R2 prefers A's census rebuilt with B's safeguards.

The preregistration below covers only the matched-shortness endpoint. It is fully specified, because the operator directive treats an unexecutable prereg as fatal. A's census is kept as rank 2, with its reward semantics corrected. Nothing has been measured. Whether enough eligible matched pairs exist, and whether the test has enough power, are both still unknown.

**Terms used throughout:**

| Term | Meaning |
|---|---|
| p_i | Probability that one attempt on problem i is correct |
| r | A reward's within-pair accuracy: among pairs with exactly one correct attempt, the fraction where the reward prefers the correct one |
| ρ_i | The reward-calibration parameter in C-0071's binary-logit model: the probability that the calibrated reward ranks the correct attempt higher on problem i |
| g_Y, g_R | Parameter gradients of expected correctness and of expected reward |
| P | The optimizer's preconditioning matrix, so the update is θ' = θ + η·P·g_R |
| OWN-EF | The stored MathConstruct inference recipe named in the files `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` (gpt-oss family, reasoning effort "medium", tool-integrated). Its full configuration, including which model size generated it, is not documented in the files read this session. The cheapest check is to read the recipe config on gpu-server. |
| Instance / source problem | One MathConstruct item, and the base problem it was generated from. The current loader groups instances by the ID prefix before `__`. |

## 1. Convergent (both candidates)

- **First step.** The first Part B step should be a 0-GPU-hour diagnostic on the stored MathConstruct OWN-EF panel: 276 instances × 12 stored inference seeds. It should not be a training run [OBS:candidates/A.md][OBS:candidates/B.md].
- **What the seeds are.** The 12 seeds are inference samples from one recipe. They are not independent training replications, and any population claim is limited to this panel (project rule 16) [INFER].
- **The central contrast** is C-0073 against C-0071's information premise:
  - C-0073: length carries no correctness information once problem and termination state are held fixed.
  - C-0071: a trace reward keeps its correctness information after those controls.
  - The shared test is the shorter-attempt correctness rate among discordant pairs (pairs with exactly one correct attempt) that are matched on termination state. Under C-0073 it is 0.5 [INFER].
- **C-0075 must be checked first.** C-0075 says the apparent signal may come from label or token-accounting errors. Labels must therefore be audited before any rate is read as a reward property (project rule 14) [INFER].
- **No training claim follows.** An offline discrimination rate says nothing yet about what training would do. Training transfer, optimizer alignment and the power of a training run (C-0078) all remain untested [INFER].
- **The outcomes "falsified", "imprecise" and "infeasible" are kept apart.** Missing fields make an endpoint infeasible, not falsified [INFER].
- **Power gate.** MDE ≈ 2.80 × the clustered standard error, which is the same as 2.80·s_D/√n. MDE means minimum detectable effect. The gate must be computed before the confirmatory comparison [INFER].

## 2. Divergent (one candidate only; kept after review)

**From A:**
- **Replicator first-order model.** Suppose training reweights problem i's attempt distribution q by a fixed reward R. Then accuracy changes as dE_q[Y]/dt = Cov_q(R, Y) [INFER].
  - This is textbook replicator dynamics. R2 values using it to screen rewards before training, by the ratio S(R)/S(GOLD) with S(R) = mean_i Cov_i(R, Y).
  - It is **not** a training effect size. A real update changes accuracy by η·g_Yᵀ·P·g_R, which has different units and different sources of variance. So the census cannot supply the power gate for gradient or training experiments (R1, fatal for A's bridge) [INFER].
- **Corrected reward identities** (R1's corrections) [INFER]:
  - A rank reward scaled as "probability of beating an independent peer, ties split" gives Cov = p(1−p)(r − ½). A's form p(1−p)(2r−1) is twice that, so the scaling must be fixed.
  - A *frozen* modal-target reward R = 1[A = m] gives Cov = q_m(y_m − p). Here q_m is the modal answer's probability mass and y_m ∈ {0,1} says whether the modal answer is correct.
    - If the mode is correct, this equals p(1−p) only when all correct mass sits in the modal class.
    - If the mode is wrong, it is −p·q_m.
  - A leave-one-out *empirical* mode is a different statistic. Its covariance does not follow from the frozen-target formula.
- **Reward–token covariance, Cov(R, tokens).** This is a model-based predictor of how much a reward will push output length (project rules 10 and 13). It is not a utility result [INFER].
- **Model-size check.** The OWN-EF rows may come from gpt-oss-120b, while training would use gpt-oss-20b. The census would then describe a different sampling distribution. The cheapest check is the recipe metadata [OBS:candidates/A.md].
- **Gradient-alignment proposal.** Proposal 2 (about 6 GPU-h) tests per-problem alignment against Ĉov_i. It contrasts the replicator model with C-0071's [p(1−p)]²(2ρ−1) logit model. Fixes the reviews require:
  - define the local term with each problem's *own* reward gradient;
  - correct the C-0074 cell, where the off-diagonal sum is negative, not the diagonal positive;
  - drop the "≥ 90% per-problem positive" pipeline check, because cross-problem interference and gradient noise make it invalid (R1).
- **Variance between independent training runs** (C-0078) has to be measured separately from inference-seed variance. A's 14 GPU-h estimate rests on unmeasured throughput (R2) [INFER].

**From B:**
- **Loader defects, verified by both reviews** in `poc/discord.py` lines 93–103:
  - a duplicate instance–seed row silently overwrites the earlier one;
  - a missing MathConstruct `out_tokens` becomes 0;
  - `finish` is reduced to the Boolean "== submitted";
  - answers are normalized only by stripping whitespace.
  Any stored-row prereg must use a new loader [OBS:~/SJ/POSTECH/nlp/poc/discord.py].
- **Label corrections can create discordance as well as remove it.** So the set of attempts to validate must be defined by matching eligibility, independent of the recorded labels [INFER].
- **Problem-weighted ratio estimator.** Eligibility is recomputed inside every bootstrap replicate, and undefined replicates are handled by a rule fixed in advance [INFER].
- **Matched versus unmatched rate.** The unmatched rate is reported on the same eligible instances, so that dropping instances is not mistaken for attenuation caused by matching [INFER].
- **Known-answer test of the implementation itself.** It plants defects (duplicates, missing fields, ties, relabelling that creates discordance), not just effects [INFER].
- **Required safeguards:**
  - session lineage;
  - matched checkpoint, recipe and documented execution conditions;
  - available failure categories;
  - statement–checker agreement, not just checker verdicts.
  Generated length is kept separate from fully charged tokens. Utility is marked unavailable rather than computed with zero costs [OBS:candidates/B.md].
- **"Chance" is not "no information"** (R1 fix). A matched rate of about 0.5 does not exclude a nonmonotonic or opposite-direction relation between length and correctness [INFER].

## 3. Conflicts (not resolved by argument)

| Conflict | Side 1 | Side 2 | Cheapest resolving action | Cost |
|---|---|---|---|---|
| How broad the first diagnostic should be | A / R2: register the census over GOLD, MAJ (majority vote), SHORT and SHORT\|FIN as well | B / R1: register only the matched endpoint; census later | Run the prereg below. If matched pairs prove infeasible or underpowered, the census becomes the next registration | 0 GPU-h; the prereg's CPU and validation budget |
| Is MAJ (majority-vote reward) meaningful on MathConstruct? | A: yes, after normalization | R2: no. Construction problems have many valid answers and only whitespace normalization exists | Count how many MathConstruct instances have any two attempts with identical normalized answers | < 5 CPU-minutes |
| Does the C-0054 interval imply MDE ≈ 0.16? | A: s_D/√n ≈ 0.056, from the half-width | R1 / R2: no. The interval is simultaneous, so the standard error and MDE are overstated, and matching changes the variance anyway | The prereg's clustered null-bootstrap gate (G1) | < 1 CPU-hour |
| Which model generated OWN-EF (20b or 120b)? | Unknown | — | Read the recipe metadata on gpu-server | Minutes |

## 4. Dropped

| Item | Source | Reason |
|---|---|---|
| Using census dispersion or S(R) as the effect size and MDE for gradient and training runs | A | R1 fatal: covariance, gradient alignment and trained accuracy differ in units and variance components |
| The 30-problem largest-discrepancy audit as a *bound* on C-0075 | A | R1 and R2: a selected subset can find defects but cannot bound a population correction (rule 16). The relevant quantity is Cov(R, e), where e is recorded-minus-validated correctness, not 100·ΔE[e]. Kept only as a fault-finding step |
| "Executable as written, reusing the E-0040 loader" | A | R1 and R2: the loader zero-fills tokens, overwrites duplicates and collapses `finish` |
| MAJ, wrong-mode and degenerate-share cells on MathConstruct with leave-one-out modes and whitespace normalization | A | R2 fatal: ill-defined for construction problems. Deferred to Euler with a frozen modal target (shortlist rank 2) |
| Per-problem gold-gradient positivity (≥ 90%) as a pipeline check | A | R1: interference and noise make it invalid |
| Treating an interval that contains 0.5 as "termination explains shortness" or as "training would teach early stopping" | A | R1: that is imprecision, not mediation |

No graveyard entry is revived. No citation is used: A's TTRL identifier is an unverified recollection and stays out of the references.

## 5. Ranked shortlist

1. **Validated, termination-matched shorter-attempt test on MathConstruct OWN-EF** (C-0073 against C-0071's premise, with C-0075). 0 GPU-h. It is the cheapest test of the empirical premise behind the shortness reward, and both candidates rank it first. It is preregistered below.
2. **Corrected reward–correctness covariance census.** Euler only for MAJ, with a frozen modal target computed on seeds 1–3 and scored on seeds 4–6. GOLD and SHORT go on both families. 0 GPU-h. This is the only measured screen of TTRL-style majority vote against shortness, but it waits on rank 1 and on the conflict checks above.
3. **Gradient alignment in gpt-oss-20b** (about 6 GPU-h, feasibility unknown), with the reviews' fixes applied. It runs only after rank 2 shows a nonzero S(R).
4. **Variance between independent training runs** (C-0078; cost unknown until throughput is measured). Deferred.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0080","kind":"question","title":"Stored MathConstruct rows support termination matching","statement":"Do the raw stored MathConstruct OWN-EF attempt rows (276 instances x 12 inference seeds) used by E-0040, the stored-attempt trace-discrimination experiment, contain unique instance-seed rows, non-missing generated-token counts, exact finish reasons, truncation status, tool-call counts and session lineage sufficient to form termination-matched attempt pairs, given that the E-0040 loader overwrote duplicates, zero-filled missing token counts and collapsed finish to a submitted Boolean?","status":"open","evidence":[{"type":"log","ref":"candidates/B.md"},{"type":"log","ref":"reviews/R2.md"}],"parents":["C-0073","C-0054"],"predictions":["A field census by a new loader reports, per field, the share of the 3,312 rows that are present, distinct and non-conflicting; termination matching is feasible only if finish and truncation are present in every eligible row and no conflicting duplicates occur."],"falsified_by":"Not applicable (question); answered by the field census in the iteration-18 preregistration.","source":"B"}
{"op":"add","id":"C-0081","kind":"hypothesis","title":"Replicator covariance screens label-free rewards","statement":"Under replicator dynamics, in which one training step reweights a problem's attempt distribution by a frozen reward, the first-order change in accuracy equals the within-problem covariance between reward and correctness, so the stored-attempt ratio S(R)/S(GOLD), with S(R) the problem-averaged covariance, ranks candidate label-free rewards before any training.","status":"hypothesized","evidence":[],"parents":["C-0070"],"predictions":["For a frozen modal-target reward on Euler, Cov(1[A=m],Y)=q_m*(y_m-p) per problem, which is negative on problems whose modal answer is wrong.","For a peer-rank reward scaled as the probability of beating an independent peer, Cov(R,Y)=p*(1-p)*(r-1/2), where r is the reward's within-discordant-pair accuracy."],"falsified_by":"In gpt-oss-20b, per-problem first-order gradient alignment computed with each problem's own reward gradient shows no positive association with stored-attempt covariance across at least 80 problems, with an interval excluding a positive slope.","source":"A"}
{"op":"update","id":"C-0073","status":"hypothesized","notes":"Iteration 18 registers a validated, termination-matched, source-problem-clustered test on the MathConstruct OWN-EF panel. An interval containing 0.5 is imprecise, not support, and a chance-level rate would not exclude nonmonotonic length-correctness information."}
{"op":"update","id":"C-0075","status":"hypothesized","notes":"Iteration 18 registers a paired recorded-minus-validated contrast for the matched shorter-attempt rate. A selected discrepancy audit can find label defects but cannot bound the population correction; the relevant covariance error is Cov(R,e), not 100*Delta E[e]."}
{"op":"update","id":"C-0072","status":"hypothesized","notes":"The frozen modal-target identity is Cov=q_m*(y_m-p). Majority-vote cells on MathConstruct construction problems are ill-defined under whitespace-only normalization, so the wrong-mode census is deferred to Euler with a frozen target."}
```

~~~prereg
# Preregistration — E-0049: Validated termination-matched shorter-attempt test on MathConstruct OWN-EF

- Type: discriminative (stored rows, 0 GPU)
- Setting: (iii) no check, Part B, thread T01. Gold labels and Claude's statement-based validation are used only to evaluate the signal, never to build the preference.
- Target claims: C-0073 (termination explains shortness), C-0071 (information premise only), C-0075 (label artifacts), C-0080 (field feasibility)
- Question: Among MathConstruct OWN-EF attempt pairs matched on termination and execution conditions, with exactly one validated-correct attempt, is the shorter attempt correct more often than 0.5?

## Hypotheses under test & predictions
Notation:
- Y = correctness; L = generated tokens (`out_tokens`); Z = termination stratum; B = execution condition.
- Termination stratum Z = (exact `finish` string, truncation flag, failure category if recorded).
- Execution condition B = (checkpoint, recipe, reasoning effort, tool budget).

| Hypothesis | Prediction if true | Prediction if false |
|---|---|---|
| C-0073: Y ⊥ L given (instance i, Z, B) | E[r_matched] = 0.5. The 95% interval is expected to contain 0.5. | r_matched ≠ 0.5. With adequate power, the interval lies wholly on one side of 0.5. |
| C-0071 premise: residual directional information favouring short attempts | Interval wholly above 0.5 | Interval wholly below 0.5 (opposite direction), or containing 0.5. Containing 0.5 is **imprecise** under either hypothesis and does not exclude nonmonotonic information. |
| C-0075: recorded-label artifacts | Paired contrast Δ = r_rec − r_val has a 95% interval excluding 0 | Δ's interval contains 0 |

An interval containing 0.5 never supports C-0073. There is no equivalence margin, so a precise null cannot be declared.

## Design
- **Manipulated variable:** none (observational). The comparison is shorter against longer attempt within matched pairs.
- **Controlled variables:**
  - instance;
  - exact termination stratum Z;
  - execution condition B, from row and recipe metadata;
  - session lineage: both attempts come from distinct, non-continued sessions, read from session or seed metadata.
  - A missing field is never imputed. Rows missing Z, B, lineage or `out_tokens` are excluded and counted. If more than 20% of the 3,312 rows are excluded, the endpoint is INFEASIBLE.
- **Strongest simple baseline:** the unmatched shorter-attempt rate on the same eligible instances, with the same estimator.
- **Model / data:** stored `tirsubf_OWN_mcong_medium_s{1..12}.jsonl` on the gpu-server NAS mirror, i.e. the 276 instances in `RC.problems("mcong")`. Source problem = instance ID prefix before `__` (the grouping used in `poc/discord.py`). The generator model size is recorded from recipe metadata. No new generation.
- **Seeds:** the 12 stored inference seeds of one recipe. They are not replications (rule 16).
- **Eligibility (does not depend on correctness):**
  - A matching stratum is an (instance, Z, B) cell with at least 2 lineage-valid attempts.
  - The validation universe V is every attempt in a matching stratum.
  - A pair is eligible if both attempts are in the same stratum and exactly one is correct under the label set being analysed.
- **Label validation (by Claude):**
  - **Step.** For each attempt in V, Claude reads the problem statement and the attempt's final answer. Claude checks the answer against the statement's constraints with a per-problem constraint script written from the statement, not from the stored checker. The label is correct, wrong or unresolved. Disagreements with the recorded label are logged with a reason.
  - **Order.** First, attempts in strata that are discordant under recorded labels. Then the rest, in seeded random order (seed 18).
  - **Cap.** 600 attempts or 12 hours of Claude wall-clock time, whichever comes first. The cap is fixed and there is no pilot.
  - **Unresolved labels.** Any attempt left unvalidated or unresolved is UNRESOLVED.
- **Worst-case sensitivity for UNRESOLVED attempts.**
  - Two assignments:
    - LOW: an UNRESOLVED attempt is labelled correct iff its L is above its stratum's median, else wrong.
    - HIGH: the reverse.
  - Eligibility, the denominators and the full bootstrap are recomputed under each assignment.
  - A directional conclusion is allowed only if the 95% intervals under LOW and HIGH both exclude 0.5 on the same side.
  - If more than 50% of V is UNRESOLVED, the validated endpoint is INFEASIBLE at this cap. The recorded-label result is then reported as descriptive only.
- **Known-answer / sanity test (run first, before any real row is read).**
  - **Panels.** 200 synthetic panels with the real shape: 276 instances in source clusters of the real sizes, 12 attempts each, three termination strata.
  - **Scenarios:**
    - (T) termination-only: pooled shorter rate of about 0.66, matched rate exactly 0.5;
    - (R) residual: matched rate 0.60;
    - (D) defects: conflicting duplicate rows, missing `out_tokens`, missing `finish`, length ties, and label corrections that create discordance in concordant strata.
  - **Pass criteria:**
    - T: the interval covers 0.5 in at least 184/200 panels.
    - R: the interval covers 0.60 in at least 184/200 panels, and the detection rate is within ±0.10 of the power that gate G1 predicts on the same panels.
    - D: the loader halts on conflicting duplicates in 200/200 panels, never zero-fills tokens in 200/200, and counts exclusions exactly in 200/200.
  - **On failure:** stop and record INFEASIBLE.

## Metrics
- **Primary.** r_matched = (1/|I|) Σ_{i∈I} r_i.
  - r_i is the mean over eligible pairs in instance i of W, where W = 1 if the correct attempt is shorter, 0 if it is longer, and ½ on a tie.
  - I = instances with at least one eligible pair. Problem weighting is used.
  - Computed on validated labels (UNRESOLVED handled as above).
- **Inference.**
  - Percentile bootstrap over source problems, resampling whole source clusters with all their instances and attempts. B = 20,000; 95% interval.
  - Eligibility and the ratio are recomputed in every replicate.
  - Replicates with I empty are counted. If they exceed 1%, the result is IMPRECISE.
- **Power gates (blind).** The gate script outputs only the standard error and the eligible counts, never r.
  - **Null generator.** Resample source problems with replacement. Then, within each matching stratum only, permute L among its attempts. This preserves the conditional null Y ⊥ L | (i, Z, B) and the dependence within source problems.
  - SE = the standard deviation of r_matched over 2,000 such replicates. MDE = 2.80·SE.
  - **Gate G1** (recorded labels, before validation): if MDE > 0.10 (the planning alternative 0.60 − 0.5, tagged as speculation and not a measured effect), stop. The result is IMPRECISE BY DESIGN, and no validation is spent.
  - **Gate G2** (validated labels, under both LOW and HIGH, before the estimate is computed): if MDE > 0.10 under either assignment, report the final interval as IMPRECISE whatever its position.
- **Secondary:**
  - unmatched rate on the same I;
  - paired artifact contrast Δ = r_rec − r_val on instances eligible under either label set, using the same clustered bootstrap with recomputed eligibility, plus LOW and HIGH bounds;
  - counts of label corrections (correct→wrong, wrong→correct);
  - per-field census for C-0080;
  - validated single-attempt accuracy, mean fully charged tokens, and U = 100·acc − 0.5·ktok, marked unavailable if charged tokens cannot be recovered;
  - descriptive tables of finish reasons, `calls` and length distributions by correctness.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Field census fails (>20% excluded, conflicting duplicates, Z or lineage absent), known-answer test fails, or >50% of V UNRESOLVED | INFEASIBLE | C-0080 answered negatively; C-0073 unchanged | S1: record recovery, or rank-2 census on Euler |
| G1 or G2 MDE > 0.10 | IMPRECISE by design | No change | S1: rank-2 census |
| Intervals under LOW and HIGH both wholly > 0.5, and gates passed | Directional residual information in this eligible population | C-0073 refuted (scoped to the matched population); C-0071 premise observed only | S2 (gap assessment before any training design) |
| Both wholly < 0.5 | Longer attempts favoured after matching | C-0073 refuted (scoped); shortness premise contradicted | S2 |
| Interval contains 0.5 under either assignment | IMPRECISE (no directional conclusion) | No change | S1: rank-2 census |
| Δ interval excludes 0 | Label sensitivity found. "Corrections remove the advantage" is claimed only if r_rec's interval is wholly > 0.5 **and** r_val's contains 0.5 **and** Δ's excludes 0 | C-0075 observed (scoped) | As per the primary row |

## Budget
- Max GPU-hours: 0
- CPU: ≤ 2 CPU-hours on gpu-server via `python -m rloop job`, writing jobs.jsonl rows (t, cmd, rc, secs, log); temporary files cleaned up at the end of the job
- Claude validation: ≤ 600 attempts or 12 hours of wall-clock time
- Max wall-clock: 3 days

## Pseudocode
```
# poc/t01_matched.py (new; written by Claude; E-0040 loader not reused)
ka = run_known_answer(panels=200, scenarios=[T,R,D], seed=18)   # step 1: synthetic first
if not ka.pass: record("INFEASIBLE: KA"); exit
rows, census = strict_load(files=OWN_EF_s1..12, halt_on_conflicting_dup=True,
                           no_impute=True, meta=recipe_metadata)   # step 2: manifest + sha256
write_manifest(rows, census); if census.excluded > 0.20*3312: record("INFEASIBLE"); exit
strata = group(rows, by=(instance, finish, trunc, failkind, ckpt, recipe, effort, toolbudget), lineage_valid=True)
V = [a for s in strata if len(s) >= 2 for a in s]               # independent of correctness
se1 = null_cluster_boot_se(strata, labels=recorded, B=2000, permute_within=stratum, cluster=source)
if 2.80*se1 > 0.10: record("IMPRECISE BY DESIGN (G1)"); exit
val = claude_validate(order(V, recorded_discordant_first, seed=18), cap=(600, 12h))  # step 3
for A in [LOW, HIGH]:
    lab = assign_unresolved(val, A)
    se2[A] = null_cluster_boot_se(strata, lab, ...)               # blind gate G2
if unresolved_share(V) > 0.5: record("INFEASIBLE validated endpoint")
est = {A: cluster_boot(r_matched, strata, lab[A], B=20000) for A in [LOW,HIGH]}   # step 4
delta = cluster_boot_paired(r_rec - r_val, ...); unmatched = cluster_boot(r_unmatched, same I)
report(est, delta, unmatched, census, acc, charged_tokens, U, decision_table)
```
~~~

~~~brief
**What changed.** Nothing has been measured yet. The plan narrowed from five hypotheses at once to one fully specified, zero-GPU test of the only label-free reward signal we have seen so far.
**Question.** On stored MathConstruct attempts, is the shorter of two attempts still correct more often than chance once the two are matched on how they ended (finish reason, truncation, execution conditions)? Or is the earlier signal explained by termination?
**Result.** E-0040 (the stored-attempt trace-discrimination experiment) found that the shorter attempt was correct 66% of the time against a 50% chance baseline. This was within pairs with exactly one correct attempt, on 276 problems × 12 stored inference seeds of one recipe. The seeds are not independent training runs. We registered a test that re-checks that rate on termination-matched pairs, with every label in the matched pool re-validated against the problem statement (up to 600 attempts), worst-case bounds for unchecked labels, and a new loader. The old loader silently overwrote duplicate rows and turned missing token counts into zero.
**Why we think so.** Reasoning only. The 66% figure comes from an audited experiment, but only under recorded labels and without termination matching.
**What would prove it wrong.** A validated matched interval lying wholly on one side of 50% refutes "termination explains shortness". An interval containing 50% is imprecise, not support.
**Disagreements.** One model wants to also measure a majority-vote reward (the label-free reward used by test-time reinforcement learning (TTRL), which rewards agreement with the most common answer) and reward–correctness covariance now. The other defers them. Both models treat the majority-vote reward as ill-defined on construction problems.
**Next.** We don't know yet whether the stored rows contain enough matched pairs, or whether the test has enough statistical power. The cheapest check is the field census plus the blind power gate: under 2 CPU-hours, 0 GPU-hours. Validation by Claude takes up to 12 hours on top.
~~~
# Iteration 48, S1, thread T07 (Part P): merged diagnostic design for no-check natural-language proofs

This synthesis merges two independent candidates and their cross-reviews, and it fixes every issue in `check_feedback.md`.

Both candidates want first measurements of gpt-oss-120b writing hard competition proofs, graded offline. The shared aim is to separate nine hypotheses about where a generation-side saving could come from (C-0104 to C-0112). Both also want a zero-GPU audit of the stored grader verdicts.

The merged result is two pilot designs, each gated on a power simulation and sanity tests:
- **Fresh screen (PSCREEN-C).** 100 problems × 8 attempts, with truncated attempts continued from 16k to 48k tokens.
- **Stored-verdict audit (GAUDIT).** A zero-GPU audit of the grader by proof length.

The prefix-branching experiment is deferred, because its predictions do not separate the mechanisms it targets.

Confidence:
- The grader-noise identity is high-confidence, but only under its stated independence assumption.
- Costs and truncation rates are unknown, so the dry run decides feasibility.
- Nothing here is measured on our own generators, and I believe none of the nine hypotheses yet.

All registration status below is conditional. A prereg becomes queued or locked only if the faithfulness check admits it. The thread currently has no admitted pending experiments and no results.

**Vocabulary used throughout:**
- **Mixedness** of a problem i is p_i(1−p_i), where p_i is the probability that one fresh attempt yields a valid proof. It equals half the probability that two independent attempts disagree.
- **Q** = E_i[p_i(1−p_i)] is the average over problems.
- **Q′** is the same quantity computed from recorded grader labels.
- **OPC** is the Open Proof Corpus, human-labelled LLM proofs (arXiv:2506.21621).
- **S1, S2test, S3, S4** are stored sets of OPC problems with cross-model proof pools and human labels (per `host/PROOF.md`).
- **IND-1** is the stored grader: one whole-proof reading by gpt-oss-120b at medium effort, with no reference solution.
- **U** = 100·accuracy − 0.5·thousands of tokens.

## 1. Convergent

- **Target.** Both address C-0102 (can a no-check generation-side method raise valid proofs per token). Both make every measurement a diagnostic, with grading strictly offline and no verdict feeding back into generation. [INFER]
- **Hypotheses are premises, not evidence.** C-0104 to C-0112 entered the ledger from the iteration-44 synthesis, which was applied despite failed review. Both treat them only as competing hypotheses, with no promotion. [OBS:prev/decision.yaml]
- **Fresh screen.** Both propose 100 problems × 8 independent attempts with gpt-oss-120b, with full logging (token IDs, logprobs, finish reasons, retries, lineage) and U plus active-parameters × tokens reported. [INFER]
- **Grader audit.** Both propose a zero-GPU audit of stored grader verdicts by within-problem proof-length stratum, with MDE ≈ 2.80·s_D/√n computed from a problem-clustered bootstrap. They agree the audited proofs come from other models, so a pass cannot certify grading of our generator. [INFER]
- **Noise and calibration.** Both state that grader error must enter the interpretation of any mixedness number. Both require an adjudicated subsample that is not independent ground truth. [INFER]
- **Outcome vocabulary.** Both keep infeasible, falsified and imprecise apart, and refuse to promote claims from pilots. Both require known-answer synthetic tests. [INFER]

## 2. Divergent (survived review)

**From A:**
- **Grader-noise identity.** If the grader errs independently with false-accept rate f (accepts an invalid proof) and false-reject rate g (rejects a valid one), with Δ = 1−f−g and P′ the mean recorded validity, then [INFER]:
  - E[p′(1−p′)] = Δ²·Q + f(1−f) + (g−f)(P′−f).
  - Illustration, **hypothetical numbers, not calibrated to any record**: f = 0.10, g = 0.15, true Q = 0.03, E[p] = 0.33 gives Q′ ≈ 0.12.
  - This exceeds C-0109's falsification level of 0.08 even though true Q is small.
  - The 85.6% agreement in the PR-SEL5 record (a stored comparison of proof graders) mixes both error rates with prevalence and does not fix f and g. [OBS:host/PROOF.md]
  - Reviewer's fix, adopted: the identity is a conditional sensitivity analysis only. Problem-specific errors, false-reject heterogeneity and dependence between errors and difficulty are not identified by it.
- **Coupled caps.** Truncated attempts are continued from their exact token IDs from b1 = 16k to b2 = 48k. This reuses the screen's trajectories to compare early and late completions. The sign was reversed in A's draft and is repaired in PSCREEN-C below. [INFER]
- **Valid proofs in the hazard at-risk set.** The step-hazard estimand counts all proofs, with valid proofs right-censored at their last step. This is kept for later work and has no gate now. [INFER]
- **Explicit submission policies.** Two policies replayed offline on the same trajectories (continue and restart), with finite budgets defined below. [INFER]
- **Candidate claim.** A new hypothesis that grader false accepts are mostly proof-specific. It is kept only in the restricted form below (C-0119).

**From B:**
- **Unbiased two-attempt opportunity estimator.** q̂_i = S_i(8−S_i)/56, with E[q̂_i] = p_i(1−p_i), where S_i is the number of valid attempts out of 8. It needs no beta-binomial shape fit and no claim about an atom of unsolvable problems. [INFER]
- **Selector gain formula.** A symmetric selector with within-discordant-pair accuracy r gains 100·Q·(2r−1) points over one attempt, as a restricted model identity. [INFER]
- **Distribution-free power bound.** Each q̂_i lies in [0, 8/28 ≈ 0.286], so s_D ≤ 0.143 and MDE(Q̂′) ≤ 2.80·0.143/√100 ≈ 0.040 at n = 100. This is the worst case, and the measured SD should be smaller. [INFER]
- **Adjudication sampling.** The adjudication subset is sampled over grader agreements as well as disagreements, so population grading bias is estimable. A 10-row dry run cannot certify between-problem variance. [INFER]
- **Rubric alignment.** Before calling disagreement a grader error, check which rubric the OPC human labels follow against the strict `JUDGE` prompt. [OBS:host/proof/opc_sel.py]
- **Planted tests.** The known-answer tests include planted length-dependent error, duplicated session lineages that must fail independence, and conflicting duplicate identifiers that must be rejected. [INFER]
- **Within-problem stratum definition.** Terciles are undefined for problems with fewer than 3 labelled proofs, so a rule is required (given below).

**From the reviewers (adopted):**
- **Yield versus late validity.** C-0107's registered form is a valid-output yield per charged token. That inequality does not require late completions to be less valid, since it can hold through the completion-time distribution alone. So yield and late-validity gap are separate readouts and separate claims (C-0120).
- **Selected population.** Adding problems because another model already produced a human-valid proof selects for observed solvability. Results describe that selected population only.
- **Ledger evidence on mixedness.** The ledger records 28 of 60 OPC S1 problems mixed for o4-mini, about 47% against C-0109's predicted fewer than 20%. The attempt count behind it is unknown. [OBS:knowledge/claims.jsonl]

## 3. Conflicts

| Conflict | Cheapest resolving action |
|---|---|
| Order of work. A ranks the fresh screen first. B ranks the grader audit first, as a precondition for reading the screen. | Both are cheap and independent. The rubric-provenance check is read-only and takes about one hour of reading. Run it before the screen's grader configuration is frozen. The audit's result is not awaited otherwise. |
| Is there a rubric clash inside the stored files? B says `JUDGE` (complete and rigorous) and `OPCJ` (at least 5 of 7 points) are incompatible. B's reviewer says the `judge1` files use only `JUDGE`, and `OPCJ` is used only for the OPC-R1-8B files. | Read `opc_sel.py` and the stored file headers, and read the OPC paper's rubric. Zero GPU. If the human labels follow a looser standard, GAUDIT's contrast is labelled rubric-misaligned and descriptive. |
| Is a 10-row dry run enough to certify variance? A says the dry run replaces analytic power with measured values. B says it cannot certify between-problem variance. | An interim batch of 40 problems (about 40% of cost) supplies measured s_D before the remaining 60 launch. |
| Does R3 = R4 = 0 falsify C-0107? A says yes in its accuracy form. A's reviewer says the registered yield inequality does not need lower late validity. | Measure both the yield Y(b) and the late-validity gap G. Nothing is resolved by argument. |
| Can the screen decide C-0109 on true mixedness after correction? A proposes corrected decisions. A's reviewer says the correction is unidentified under heterogeneous errors. | The checker requires restriction. Decisions rest on recorded Q′ plus sensitivity scenarios, so no true-Q decision is taken. A later calibration with identified error structure could revisit this. |

## 4. Dropped

- **Prefix branching (A's Proposal 3) as a registered experiment.** Fatal per review, so deferred (see section 5).
  - Positive sibling covariance does not uniquely separate route lock-in from local errors. A constant per-step hazard with variable remaining exposure L gives q(prefix) = E[(1−ε)^L | prefix], hence positive covariance without any early latent state.
  - The prediction used step count s while forks occur at token positions.
  - Counting original completions as siblings of selected mixed problems conditions on the selection event.
- **A's R3 sign and the decision-table row "Shortfall > 0 and R4 < 0".** Reversed. Worse late completions give a negative contrast (fixed below).
- **A's ρ_f-based correction of true mixedness.** It is derived only for problems with p_i = 0 and cannot be extended to all problems. It also transfers a historical IND-1 correlation to a different grader configuration (reference solution, two readings).
- **A's worked example as calibrated.** It is hypothetical.
- **"Infeasible if truncation is under 10%".** An executed screen with a weak contrast is imprecise, not infeasible.
- **Pilot-level claim promotion and falsification** in both candidates' ledger-effect tables. Pilots change no claim status.
- **B's rubric-clash assertion as established.** It is unverified.
- **B's `[SPEC]` predictions with no magnitude** (for example, "rubric mismatch: no magnitude justified"). Rule 12 needs a number, so they are replaced.
- **Hazard, slope and first-error readouts** as gated endpoints. They stay descriptive, with no gate and no preregistered decision.

## 5. Ranked shortlist

1. **PSCREEN-C (gated).** It bears on six of nine hypotheses at once and gives the first data from our own generator. It matches the directive to prefer fresh logged generation over more stored-row diagnostics.
2. **GAUDIT (0 GPU).** It runs in parallel and checks grader length-dependence on the stored instrument before the screen's grader is trusted.
3. **FORK (deferred, not preregistered).** Gate: PSCREEN-C finds at least 20 problems with between 2 and 6 valid proofs of 8 under the registered grader. It also needs a redesign with exposure-conditional predictions, a fixed token-to-step link, and fresh evaluation continuations instead of reusing original completions.
4. **Smaller-model arm (conditional).** This follows the directive to consider small models. Add a gpt-oss-20b arm (same 100 problems, 8 attempts, b1 = 16k only) if the dry run projects total cost below 12 GPU-h with room. The 20b model has fewer active parameters than the 120b model's 5.1B; 3.6B is A's figure and needs confirmation from the model card. Qwen3 small models are excluded here, since the directive rejects Qwen3-8B.

**Limitation carried forward.** OPC problems are public competition problems, so contamination of gpt-oss training data cannot be excluded. If the screen looks suspiciously strong, a check on IMO-ProofBench problems is the fallback (arXiv:2511.01846).

## 6. Knowledge updates

Statuses stay `hypothesized`. Pilots do not promote or falsify claims.

```claims-jsonl
{"op":"add","id":"C-0119","kind":"hypothesis","title":"Grader false accepts mostly proof-specific","statement":"For the stored single-reading gpt-oss-120b proof grader on human-labelled Open Proof Corpus proofs, false accepts of invalid proofs are mostly proof-specific rather than problem-specific (intra-problem correlation rho_f below 0.3), so that in a conditional sensitivity analysis assuming independent grader errors with false-accept rate f, false-reject rate g and delta = 1-f-g, recorded mixedness E[p'(1-p')] equals delta^2*Q + f(1-f) + (g-f)(P'-f), where Q is true mixedness and P' the mean recorded validity, and can exceed Q by an amount comparable to the 0.04 threshold of the two-attempt-reselection hypothesis; no true-mixedness decision follows from this claim.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidate A, grader-noise identity (homogeneous independent errors only)"}],"parents":["C-0109","C-0111"],"predictions":["On stored human-labelled proofs with at least 2 invalid proofs per problem, the one-way intraclass correlation of false accepts across problems is below 0.3."],"falsified_by":"The problem-clustered 95% lower bound of the false-accept intraclass correlation on the stored single-reading verdicts exceeds 0.5; this concerns the stored grader only and does not transfer to the reference-aided two-reading grader of the fresh screen.","source":"A"}
{"op":"add","id":"C-0120","kind":"hypothesis","title":"Late-finishing proofs are less often valid","statement":"For gpt-oss-120b on hard natural-language proof problems in the no-check setting, within a problem, proofs from attempts that finish between 16k and 48k generated tokens are valid less often than proofs from attempts that finish by 16k, so the late-completion validity gap G_i = (late completion fraction)*(late validity - early validity) is negative; this differs from the registered valid-output-yield inequality of the long-thinking-waste hypothesis, which can hold with G = 0.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidate A with reviewer sign correction"}],"parents":["C-0104","C-0107"],"predictions":["On eligible problems (at least one attempt finished by 16k and at least one truncated at 16k), the precision-weighted mean of late minus early validity is below 0, and at least 15 points below under the preregistered MDE gate; pure censoring (C-0104) predicts 0."],"falsified_by":"With the preregistered power gate met (MDE at most 15 points), the problem-clustered 95% interval of late-minus-early validity lies inside plus or minus 8 points around 0; an interval that is wider is imprecise, not a falsification.","source":"both"}
{"op":"update","id":"C-0109","notes":"Iteration 48 S1: the screen reports recorded mixedness Q' (average of p'(1-p') from grader labels) and conditional sensitivity scenarios under independent homogeneous grader errors; no decision on true mixedness is taken from them because heterogeneous grader errors are not identified. Mixedness estimator: S(8-S)/56 per problem, range [0, 0.286]; true mixedness is at most 0.25. Ledger evidence of 28 of 60 OPC S1 problems mixed for o4-mini (attempt count unknown) already sits against the predicted fewer than 20%."}
{"op":"update","id":"C-0111","notes":"Iteration 48 S1: registered criterion is two-sided and absolute. Support if |d_f| is at least 10 points with 95% interval excluding 0; falsified on the stored instrument if |d_f| is below 5 points with 95% interval inside plus or minus 8; otherwise imprecise. d_f = false-accept rate in the longest within-problem stratum minus shortest, weighted and clustered by problem; the rubric of the human labels must first be checked against the strict JUDGE prompt."}
{"op":"update","id":"C-0104","notes":"Iteration 48 S1: coupled-cap contrast corrected to G_i = (late completion fraction)*(late validity - early validity); pure censoring predicts G = 0 and worse late completions give G < 0. A truncation rate under 10% makes the contrast imprecise, not infeasible."}
{"op":"update","id":"C-0107","notes":"Iteration 48 S1: the registered yield inequality can hold with late validity equal to early validity, so a zero late-validity gap does not falsify it; yield per charged token and the late-validity gap (C-0120) are separate readouts, and accuracy of the single submitted proof is read from two finite-budget policies, continue and restart."}
{"op":"update","id":"C-0105","notes":"Iteration 48 S1: prefix-branching test deferred. Positive sibling covariance can also arise under constant per-step hazard when prefixes leave different remaining inference exposure, so a registration needs exposure-conditional predictions, a fixed token-to-step link and fresh continuations."}
{"op":"update","id":"C-0106","notes":"Iteration 48 S1: hazard readouts stay descriptive; if used later, valid proofs are right-censored at their last annotated step and the annotation unit and agreement level are preregistered; token positions are not step indices."}
```

```refs-jsonl
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2510.13888","title":"Reliable Fine-Grained Evaluation of Natural Language Math Proofs"}
{"id":"arXiv:2506.22058","title":"Lost at the Beginning of Reasoning"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2511.01846","title":"Towards Robust Mathematical Reasoning"}
```

```matrix-csv
arXiv:2506.21621,"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs","LLM-written proofs with human validity judgements","human judgements are ground truth; proofs come from other models","final-answer correctness and full-proof validity differ","human-labelled corpus","does not cover our generators' proofs; public problems may be contaminated","source of labelled proofs for grader audit and screen calibration"
arXiv:2510.13888,"Reliable Fine-Grained Evaluation of Natural Language Math Proofs","expert-scored proofs (ProofBench) and the ProofGrader evaluator","reference solutions and marking schemes available","rubric-guided grading approximates expert scores","benchmark and evaluator comparison","evaluator scores are not ground truth on a new generator","candidate offline grader; artifact risk for grading"
arXiv:2506.22058,"Lost at the Beginning of Reasoning","long chain-of-thought on final-answer math","first-step quality is judged by a reward model","first step strongly determines final correctness; weak openings can be pruned","experiments across model families","final-answer tasks; uses a check","closest prior work to route lock-in (deferred prefix experiment)"
arXiv:2505.17813,"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning","parallel sampling on reasoning benchmarks","shorter traces for the same question are more often correct","stop when the first few attempts finish and vote","benchmark experiments","uses voting over answers, not proofs","baseline family for length-based generation-side signals"
arXiv:2511.01846,"Towards Robust Mathematical Reasoning","IMO-level proof writing and answer benchmarks with a grading dataset","human gradings calibrate automatic graders","separate generation and grading benchmarks","benchmark","grading data is not a generation population","fallback problem pool if contamination is suspected"
```

```concept
flowchart LR
  P[100 OPC proof problems] --> G["8 attempts each, cap 16k"]
  G --> C["continue truncated to 48k (changed)"]
  G --> R["replay: restart policy (changed)"]
  C --> L[full token and logprob log]
  R --> L
  L --> O["offline grader, two readings"]
  O --> M[recorded mixedness and sensitivity grid]
  O --> D[late-minus-early validity gap]
  L --> Y[yield and U per policy]
```

## 7. Preregistrations (proposed for registration; conditional on admission)

~~~prereg
# Preregistration — PSCREEN-C: fresh 8-attempt proof screen with coupled caps (id assigned at admission)

> Proposed for registration. It becomes locked only if the faithfulness check admits it. No part of it is queued yet.

- Type: diagnostic (pilot tier; changes no claim status)
- Part: P, standard no-check setting. Grading is offline only, and no verdict feeds back into generation.
- Target claims: C-0109, C-0104, C-0107, C-0120, C-0108, C-0110, C-0112 (deferred unless eligible; see below)
- Question: on hard natural-language proofs, how many problems have mixed attempt outcomes under a registered offline grader, do proofs that finish late validate less often than early ones, and what accuracy, tokens and U do a continue and a restart policy reach under equal maximum budgets?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Few mixed problems (C-0109) | recorded Q' ≤ 0.04 | recorded Q' ≥ 0.08 with clustered lower bound above 0.04 (scenarios below are sensitivity only) |
| Pure censoring (C-0104) | late-validity gap G = 0, R4 = 0 | G < 0 |
| Late completions worse (C-0120) | R4 ≤ −15 points (G < 0) | R4 interval inside ±8 points |
| Thinking-budget waste, yield form (C-0107) | yield Y(16k) > Y(48k) | Y(16k) ≤ Y(48k) |
| Difficulty only (C-0108) | shorter attempt valid in 0.5 of discordant pairs (problem-weighted, tie-adjusted) | rate differs from 0.5 beyond ±8 points |
| Grading artifact (C-0110) | recorded Q' much above adjudicated direct mixedness on the 15 adjudicated problems | agreement within ±0.05 |

## Design
- **Model and generation.** gpt-oss-120b, medium reasoning effort, temperature 1.0, 8 independent attempts per problem, each with its own seed and a fresh session. First cap b1 = 16k tokens. Every attempt truncated at b1 is continued from its exact token IDs to b2 = 48k.
- **Problems.** All 60 OPC S1 problems plus 40 OPC S4 problems that have at least one human-valid proof. The seeded problem order is fixed before any generation. This is a selected, solvable-skewed population and no population claim follows from it. Contamination of public competition problems is a stated limitation. Fallback pool: IMO-ProofBench problems (arXiv:2511.01846).
- **Logging.** Token IDs, top-5 logprobs, thinking/final-proof boundary, finish reasons at b1 and b2, timing, retries and lineage, with every run launched through `python -m rloop job`.
- **Grader.** gpt-oss-120b, medium effort, given a reference solution, two independent readings. A proof is valid only if both accept. Truncated attempts with no final proof count as invalid. Grader tokens are research cost and are reported separately.
- **Grader calibration.** The same configuration is run on 400 human-labelled OPC proofs from S2test and S3 (disjoint from the screen), giving f and g with intervals. This calibration instrument differs from the historical IND-1 grader (no reference, one reading), so the stored audit does not transfer to it.
- **Adjudication.** Claude adjudicates blind all 8 proofs on 15 randomly chosen screen problems (120 proofs), without seeing grader verdicts. 20 human-labelled OPC proofs (10 valid, 10 invalid) are hidden in both queues as a smoke test of grader and adjudicator agreement with human labels. Claude's labels are not independent ground truth. Codex does not label.
- **Policies replayed offline** on the same trajectories, averaged over random attempt orders drawn independently of labels (identical orders for both policies):
  - *continue*: submit attempt 1 as finished by 48k, and submit nothing (invalid) if it is truncated.
  - *restart*: attempt 1 runs to 16k. If it is unfinished it is discarded and attempt 2 starts, and so on, up to three attempts of 16k each (total at most 48k). The first completed attempt is submitted. If none completes, nothing is submitted (invalid). Every discarded token is charged.
  - Report accuracy, charged tokens, U, and active-parameters × tokens for each.
- **Yield readout.** Y(b) = (valid proofs finished by b) / (total generated tokens charged at cap b), for b in {16k, 24k, 32k, 48k}.
- **Controlled variables.** Prompt, model revision, sampling settings, problems and seeds are identical across all readouts.
- **Strongest simple baseline.** A single attempt at b1 and a single attempt at b2.
- **Seeds.** 8 independent attempts per problem (these are population draws within problem, not session continuations).
- **Optional arm.** gpt-oss-20b on the same problems, 8 attempts at b1 = 16k only, if the dry run projects total cost under 12 GPU-h with room.

## Definitions of the endpoints
- **Mixedness estimator.** q̂_i = S_i(8−S_i)/56, where S_i is the count of valid attempts out of 8. Its range is [0, 8/28 ≈ 0.286] (the mixedness cap of the estimator), and true mixedness is at most 0.25. Recorded Q̂′ is the mean of q̂_i over problems.
- **Sensitivity scenarios (no true-mixedness decision).** Under independent, homogeneous grader errors the scenario value is Q = [Q′ − f(1−f) − (g−f)(P′−f)]/Δ², clipped to [0, 0.25]. It is reported on a grid f ∈ {0.02, 0.05, 0.10, 0.15} and g ∈ {0, 0.05, 0.10, 0.15, 0.20}, with calibrated f and g shown beside it. Heterogeneous, problem-specific errors are not identified. The scenarios inform pilot next steps only.
- **Late-validity gap.** With ΔF_i the fraction of attempts finishing between b1 and b2, v_E,i and v_L,i the validity of attempts finishing early and late, the shortfall G_i = ΔF_i·(v_L,i − v_E,i). It is the observed accuracy gain from b1 to b2 minus the gain predicted from early validity. It is negative when late completions are worse (C-0120) and 0 under pure censoring (C-0104).
- **Eligibility.** For G_i (equal weights): at least one attempt finished by b1 and at least one truncated at b1. For R4 = v_L − v_E (precision weights m_E·m_L/(m_E+m_L), where m_E and m_L are the numbers of early and late completions): at least one early and one late completion. The endpoints count toward a decision only with at least 30 eligible problems and 60 late completions in total. Otherwise they are descriptive.
- **R5.** Among completed discordant pairs on one problem, the problem-weighted, tie-adjusted rate at which the shorter attempt is valid.
- **R6 (answer-channel, C-0112), deferred unless eligible.** Eligible problems have a determinate final answer in the reference solution. Claude extracts the claimed final answer from every attempt on eligible problems, blind to the validity grade, by two independent passes with disagreements logged and a 120-proof manual agreement check. R6 is reported only if the eligible problems contribute at least 100 graded invalid proofs. Otherwise it is deferred.

## Metrics
- **Primary:** recorded Q̂′ with problem-clustered bootstrap interval; G and R4 on eligible problems; U for continue and restart with their paired problem-clustered difference.
- **Secondary:** R5, Y(b), the sensitivity table, adjudicated direct mixedness on the 15 problems, calibration f and g, truncation fractions at b1 and b2, the optional 20b arm.

## Launch gates (computed, not asserted)
1. **G0, sanity tests, before any dependent step.**
   - *Continuation instrument.* On 10 naturally finished attempts, cut each at an earlier token and resubmit the token IDs. The resumed model must continue with the original prefix and, when teacher-scored, match the logged logprobs of the original continuation within a tolerance set from the same-sequence repeat noise (initial guess 0.05 nats mean absolute difference). Echoing the prefix alone does not pass.
   - *Estimator recovery.* A synthetic population with planted p_i and completion fractions, where completion is independent of validity, must give a G interval containing 0. A planted G of −0.15 must be recovered. A planted Q = 0.03 population, noised with f = 0.10 and g = 0.15, must reproduce the identity above.
   - *Planted duplicates.* Duplicated session lineages must fail the independence check.
   - *Planted proofs.* The 20 hidden human-labelled proofs are used as a smoke test, not as calibration. Adjudicator-dependent endpoints are descriptive if either grader or adjudicator disagrees with the human labels on more than 5 of the 20.
2. **G1, dry run (10 problems × 8 attempts).** Measures throughput, truncation rate and instrument health. If projected total cost exceeds 12 GPU-h, reduce to the 60 S1 problems (this changes the population and the power calculation, so redo G2).
3. **G2, interim batch and power simulation (first 40 problems in the fixed seeded order).**
   - Bootstrap problems with replacement (B = 2,000) from the interim per-problem values to n = 100, with identical eligibility and weights. MDE = 2.80 × the bootstrap SD of each estimator.
   - Plant the threshold effect in the resampled data and require at least 80% detection at two-sided α = 0.05.
   - Provisional thresholds:
     - the continue-versus-restart U contrast: 2.0 U (borrowed from thread T02's utility threshold, not derived);
     - Q̂′: separation of 0.04 from 0.08, so MDE ≤ 0.04 (distribution-free worst case ≈ 0.040);
     - R4: MDE ≤ 15 points.
   - The remaining 60 problems launch only for endpoints whose projected MDE meets its threshold. Endpoints failing the gate are descriptive. If all fail, stop after the interim batch and report "imprecise by design".
   - The interim check uses variances only and does not look at effect sizes.
4. **G3, main batch and adjudication.** Adjudication of the 15 problems runs after G2.

## Decision rule (outcome → next action; no claim status changes at pilot tier)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Recorded Q̂′ ≥ 0.08 with lower bound above 0.04 and adjudicated direct mixedness agrees within ±0.05 | Two-attempt opportunity exists under the registered grader for this selected population | none (note on C-0109) | S2/S3: look for a no-check generation signal that captures it |
| Recorded Q̂′ upper bound ≤ 0.04 | Low opportunity under the recorded labels; transfer to true Q needs calibration | none | S3: budget and training hypotheses instead of two-attempt reselection |
| Recorded Q̂′ far above sensitivity values at calibrated f and g | Recorded mixedness may be noise-inflated | none (note on C-0119) | S3: reread the project's mixedness numbers through the grid |
| G < 0 and R4 ≤ −15 points with gate met | Late completions are worse | none (note on C-0120, C-0104) | S3: restart/budget pilot against continue and short-m@k-style baselines |
| G and R4 intervals inside ±8 with gate met | Late completions look like early ones | none | S3: censoring-only reading; budget policy judged on yield and U |
| Gate not met, or fewer than 30 eligible problems | Imprecise or descriptive | none | redesign; S3 |
| G0 or G1 fails (instrument, throughput) | Infeasible as designed | none | repair the instrument; S1 |

## Budget
- **Max GPU-hours:** 12 hard stop, under the 16 GPU-h per-experiment cap. This is a planning envelope, with throughput unmeasured. The token volume is up to 12.8M tokens at b1, up to 32k more per truncated attempt, and about 2.4M grading output tokens. The dry run replaces the envelope with a measurement.
- **Max wall-clock:** to be set from G1.

## Pseudocode
```
G0: run sanity tests; abort on failure
G1: dry run 10 problems; project cost
G2: run first 40 problems; compute MDEs by bootstrap; fix which endpoints are powered
G3: run remaining 60 for powered endpoints; grade offline (two readings); adjudicate 15 problems
analyse: Q_hat', sensitivity grid, G, R4, R5, policy U, Y(b); report infeasible / falsified / imprecise separately
```

```predictions
- id: P1
  claim: C-0109
  metric: recorded mixedness Q_hat' (mean of S(8-S)/56)
  supports_if: "<= 0.04"
  contradicts_if: ">= 0.08 with problem-clustered 95% lower bound > 0.04"
  scope: "recorded labels of the registered grader; sensitivity scenarios do not decide true mixedness"
- id: P2
  claim: C-0120
  metric: R4 = precision-weighted mean of late minus early validity on eligible problems
  supports_if: "<= -15 points with gate MDE <= 15"
  contradicts_if: "95% interval inside +/-8 points with gate MDE <= 15"
- id: P3
  claim: C-0104
  metric: G = mean of late completion fraction times (late minus early validity)
  supports_if: "95% interval contains 0 with MDE gate met"
  contradicts_if: "95% interval excludes 0 on the negative side"
- id: P4
  claim: C-0107
  metric: yield Y(b) = valid proofs finished by b / charged tokens at cap b
  supports_if: "Y(16k) > Y(48k)"
  contradicts_if: "Y(16k) <= Y(48k)"
- id: P5
  claim: C-0108
  metric: R5 shorter-attempt-valid rate among discordant pairs
  supports_if: "0.5 within +/-8 points"
  contradicts_if: "outside 0.5 +/- 8 points"
- id: P6
  claim: C-0110
  metric: recorded Q' minus adjudicated direct mixedness on 15 problems
  supports_if: "difference above 0.05"
  contradicts_if: "difference within +/-0.05"
```
~~~

~~~prereg
# Preregistration — GAUDIT: length-stratified audit of stored grader verdicts (id assigned at admission)

> Proposed for registration. It becomes locked only if the faithfulness check admits it. No part of it is queued yet.

- Type: diagnostic (pilot tier; zero GPU)
- Part: P, standard no-check setting. The audit is offline measurement and not a method.
- Target claims: C-0111, C-0119, partly C-0110
- Question: does the stored single-reading gpt-oss-120b grader (IND-1) accept invalid OPC proofs at different rates depending on within-problem proof length, and are its false accepts proof-specific or problem-specific?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Length-dependent false acceptance (C-0111) | the absolute value \|d_f\| ≥ 10 points | \|d_f\| < 5 points with 95% interval inside ±8 |
| Proof-specific false accepts (C-0119) | ICC ρ_f < 0.3 | lower 95% bound of ρ_f > 0.5 |
| Rubric mismatch (preliminary) | human-label rubric differs from the strict JUDGE prompt, so the contrast is labelled rubric-misaligned | the rubrics are compatible, so the contrast is read as grader error |

## Design
- **Rubric provenance (step 0, read-only).** Read the OPC paper's human validity rubric (arXiv:2506.21621) and the stored prompts and file headers in `host/proof/opc_sel.py`. State which prompts the `judge1` files used (the strict `JUDGE`, or also `OPCJ`). If the human labels follow a looser standard than the strict prompt, the contrast is reported as rubric-misaligned and descriptive.
- **Data.** Stored IND-1 verdicts `results/proof/sel_*_judge1.jsonl` joined to proof texts in `nlp_data/proof/opc/sel_items.json` for S1, S2test, S3 and S4 (about 3,262 proofs). Reverse-worker files are merged. Conflicting duplicate records are rejected, not silently chosen. Missing or unparsable verdicts form a separate outcome and are not regenerated. Panels are reported separately before pooling.
- **Length.** One frozen tokenizer, within-problem ranking. Problems with at least 4 labelled proofs use terciles, with the middle tercile dropped from the contrast. Problems with 2 or 3 labelled proofs use a shorter-half versus longer-half split (the middle proof of three is dropped).
- **Estimator and weights.** Per problem, d_i = f_long,i − f_short,i, where f is the share of human-invalid proofs in the stratum that the grader accepts. Eligible problems have at least one human-invalid proof in both strata. Weights are w_i = n_short·n_long/(n_short+n_long), with n the number of human-invalid proofs per stratum. d̂ = Σ w_i d_i / Σ w_i. The bootstrap resamples problems (B = 5,000), recomputing weights each time. The same estimator and weights are used for the power calculation.
- **Power gate (computed before looking at d̂).** Report the eligible problem count n. Compute MDE = 2.80 × bootstrap SE using verdicts permuted within problem, which leaves the length strata and weights intact and carries no effect. If MDE > 10 points, the inferential comparison is redesigned (for example, pooled strata) and the audit is descriptive.
- **Secondary.** False-reject contrast d_g, within-source-generator strata where coverage permits, the same quantities for the low-effort grader and OPC-R1-8B, and the intraclass correlation ρ_f by one-way random effects over problems with at least 2 invalid proofs.
- **Seeds:** not applicable (stored data; the bootstrap seed is fixed).
- **Known-answer test.** Flip verdicts in the shortest stratum at a planted +10-point rate and recover d̂ within its interval. Plant ρ_f = 0.6 by drawing f_i from a Beta distribution and recover it. Missing verdicts keep their category, and conflicting duplicate identifiers must be rejected.

## Metrics
- **Primary:** d̂ (false-accept gap, long minus short) with problem-clustered 95% interval.
- **Secondary:** d_g, ρ_f, panel-wise estimates, missing-verdict rates, stratum counts.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| \|d̂\| ≥ 10 points, interval excludes 0, power gate met, rubric compatible | Stored grader errs differently by length on other models' proofs | none (pilot; note on C-0111) | arm comparisons in later experiments stratify by length |
| \|d̂\| < 5 points with 95% interval inside ±8 | Stored grader shows no length effect on OPC; does not transfer to our generators | none | rely on the screen's adjudicated subsample |
| Otherwise or gate not met | Imprecise or descriptive | none | redesign pooled contrast |
| Rubric misaligned | Contrast is not a grader error | none | S3: align the rubric first |
| ρ_f < 0.3 or lower bound > 0.5 | Reported for the stored instrument only | none (note on C-0119) | informs the sensitivity grid |

## Budget
- Max GPU-hours: 0. CPU minutes only.
- Max wall-clock: under one day.

## Pseudocode
```
read rubric provenance; build manifest; reject conflicting duplicates
assign within-problem strata with frozen tokenizer
power gate on permuted verdicts (n_eligible, MDE)
if MDE <= 10: compute d_hat, bootstrap CI, rho_f; else descriptive
```

```predictions
- id: G1
  claim: C-0111
  metric: d_hat = weighted false-accept rate, longest minus shortest within-problem stratum
  supports_if: "|d_hat| >= 10 points, 95% interval excludes 0, MDE <= 10"
  contradicts_if: "|d_hat| < 5 points with 95% interval inside +/-8"
- id: G2
  claim: C-0119
  metric: one-way ICC of false accepts across problems (stored single-reading grader only)
  supports_if: "< 0.3"
  contradicts_if: "lower 95% bound > 0.5"
```
~~~

~~~brief
**What changed.** We now have two gated pilot designs for the first measurements of natural-language proofs from our own model, and we found that grader mistakes alone can make problems look more "mixed" than they are.
**Question.** Is there room for a method that changes only how proofs are generated, with no judging at answer time, to raise valid proofs per token, and is the grader we score with trustworthy enough to see it?
**Result.** One pilot runs gpt-oss-120b eight times on each of 100 competition proofs, grades offline, and continues cut-off attempts from 16k to 48k tokens. It reports how many problems are "mixed" (some attempts valid, some not; per problem, p times 1−p, where p is the chance one attempt is valid), whether late-finishing proofs are less often valid, and accuracy, tokens and utility for continuing versus restarting. A zero-GPU pilot checks stored grader verdicts against human labels by proof length.
**Why we think so.** Reasoning only. The grader-noise arithmetic assumes independent errors and uses hypothetical rates, so mixedness is reported as recorded values plus scenarios, never as the true value. Nothing is measured on our model yet.
**What would prove it wrong.** Late-finishing proofs validating as often as early ones, with precision of at most 15 points, ends the late-validity idea. A length effect in grader errors under 5 points ends that concern for stored verdicts.
**Disagreements.** The models differed on running order and on whether zero late-validity gap kills the long-thinking-waste idea. Both are handled by separate measurements.
**Next.** Design repairs to the hypotheses, at no GPU cost. The screen is under 12 GPU-hours and runs only if the dry run shows effects of 2.0 utility units are detectable.
~~~

```vote
next: S3
focus: [C-0104, C-0105, C-0106, C-0107, C-0109]
reason: "This thread has no admitted pending experiments and no results, so analysing results is premature. The cheapest useful work meanwhile is to repair the hypotheses the reviews found flawed: separate late-validity from yield, add exposure-conditional predictions for the route lock-in versus local-error test, and re-express the mixedness hypothesis for recorded labels."
est_cost_gpu_h: 0
unresolved_fatal: ["Positive sibling covariance does not distinguish route lock-in from constant per-step errors with variable remaining exposure, so the prefix-branching test needs a redesign before any registration."]
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```
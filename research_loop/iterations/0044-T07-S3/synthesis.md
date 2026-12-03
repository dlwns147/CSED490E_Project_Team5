# Synthesis: S3 competing hypotheses for C-0102 (thread T07, Part P, natural-language proofs with no answer-time check)

## Summary

Both candidates studied C-0102, the open problem of whether a generation-side method can raise valid-proof accuracy per token on hard natural-language competition proofs. "Generation-side" means stopping, restarting, budgeting or training. In this setting the answering model never judges its own proofs. Proof validity is measured only offline. Both candidates agree that the project has **no data at all on our own generators (gpt-oss-120b, Qwen3-8B) writing natural-language proofs**. Every stored proof result judged proofs that other models wrote, or concerned Lean. So every hypothesis below rests on reasoning, on neighbouring results, or on verified papers about other settings.

The merged set has nine mechanistically distinct hypotheses (C-0104 to C-0112). Three of them are "boring" (difficulty composition, a broad evaluation and accounting artifact, length-dependent grader error) and one is a restricted "little room for two-attempt reselection" null. The recommended order of measurements is:
1. A zero-GPU audit of grader error by proof length, on human-labelled proofs.
2. A fresh, fully logged screen of 8 attempts per problem, graded offline with an adjudicated subsample.
3. Only then, targeted follow-ups: coupled generation caps, and prefix branching with prefix error annotation.

The screen does not separate every mechanism, and the table below says which follow-up resolves each remaining ambiguity. Confidence in the set of hypotheses is moderate. Confidence in any single one is low.

This version fixes every issue the faithfulness checker raised on the previous synthesis:
- C-0109 is restricted to its two-attempt model.
- The discrimination table no longer claims that the screen separates everything.
- C-0110 (broad evaluation and accounting artifacts) is split from C-0111 (narrow length bias).
- C-0107 charges total incurred cost.
- Every ledger symbol is defined locally.
- The solution-space lines are restored.
- The research-overview qualifications are restored.
- Cost and feasibility figures are labelled as provisional.

## Shared setup

- **Validity and cost.** Y or V ∈ {0,1} is adjudicated whole-proof validity, i indexes the problem, and p_i is the per-problem validity rate. K is the fully charged cost in thousands of tokens. It counts thinking, submitted proof, discarded or restarted output, and grader tokens whenever a method uses a grader. The primary report is accuracy and K. The secondary summary is U = 100·E[Y] − 0.5·E[K] [INFER].
- **Cost proxy.** Per the 12-03 directive, the report also gives active parameters × charged tokens as a model-size-aware cost [OBS:process/directives.md].
- **Research cost.** Human grading and offline-grader tokens used only for measurement are reported separately from deployment cost, but stay in the research resource account (A) [INFER].
- **Missing fields.** A missing trace field is missing evidence, not a zero (A) [INFER].
- **Datasets.**
  - OPC (Open Proof Corpus) is more than 5,000 LLM-written competition proofs with human validity judgements [FACT:arXiv:2506.21621].
  - ProofBench is expert-graded proofs, and ProofGrader is a grader that scores 0–7 using reference solutions and marking schemes [FACT:arXiv:2510.13888].
  - IMO-ProofBench is a proof-generation benchmark, and IMO-GradingBench is 1,000 human gradings for calibrating graders [FACT:arXiv:2511.01846].
- **Checks are comparators only.** SKO (the project's earlier selector: one gpt-oss-120b reading of each proof, then a knockout) and GenSelect (pairwise generative selection [FACT:arXiv:2511.13027]) are with-check comparators only.

### Project evidence that bears on Part P
Candidate B tabulated these figures, and review R1 checked them against the proof record `host/PROOF.md`. They come from other models' proofs. They are historical records, not audited ledger claims [OBS:host/PROOF.md PR-SEL].

| Item | Content |
|---|---|
| OPC S1: 60 problems × 8 o4-mini proofs | pass@1 26.8%, pass@8 53.3%, 28 of 60 problems mixed (some but not all attempts valid) |
| OPC S2test: 100 problems, cross-model pools of 2–12 proofs | pass@1 48.7%, any-valid 68.0%, 41 of 100 problems mixed |
| gpt-oss-120b as a proof grader | 85.6% per-proof agreement with OPC human labels at medium effort; 80.0% and 78.1% at low effort; about 1.0k output tokens per verdict |
| SKO vs an independent second reading by the judge | +2.80 U [+0.64, +4.96] on 300 OPC problems. This is a with-check result that charges judging tokens only. |
| Lean, Goedel-Prover-V2-8B at a 16k cap | 23–55% of samples truncated while thinking, at every statement degree |
| E-0023 (multi-hole Lean obligation labelling) | The unit of error is an attempt's first false claim; 21 of 40 failing obligations sit downstream of an earlier false claim |

---

## 1. Convergent

Both candidates support the following points. Agreement between them is not evidence.

- **No target-generator data exists.** There is no measurement of our generators' natural-language proof validity, so a fresh capability screen comes before any method [OBS:host/PROOF.md] [INFER].
- **Route lock-in** is a candidate mechanism: an early route choice persists through the rest of the attempt. A calls it early route persistence and B calls it H1 (C-0105) [SPEC].
- **Local error accumulation** is a candidate mechanism: errors build up step by step with no early latent state. A calls it H3 and B calls it H2 (C-0106) [SPEC].
- **Evaluation can create apparent gains.** Both rely on the project's history of grader and gold defects (C-0005, a reconciliation that left corrected hint-prompting accuracy unidentified; C-0006, where 20 of 40 old-grader errors were benchmark or grader defects). Both treat grading as a first-class alternative explanation (C-0110, C-0111) [OBS:knowledge/INDEX.md] [FACT:arXiv:2510.13888].
- **Grading stays offline.** Judged selection is a comparator only, and power must be computed with a paired, problem-clustered MDE before any comparative run [INFER].
- **Computation results do not transfer.** C-0054 (on stored MathConstruct problems with observed discordance, the shorter attempt is correct at a rate of 0.661) bears on difficulty confounding in computation. It does not transfer to proofs [OBS:knowledge/INDEX.md] [INFER].

## 2. Divergent (from one candidate, survived review)

**From A**
- **Recoverable truncation** (C-0104). The pure censoring identity is A_i(b) = p_i·F_i(b). It is tested with *coupled caps*, meaning the same sampled trajectories are continued to a larger cap. R1 links it to C-0028 (the open question of whether the proof generation cap censors useful completions) [INFER].
- **Difficulty composition** (C-0108). Among exchangeable discordant pairs, the shorter attempt is valid at a rate of exactly 1/2 [INFER].
- **Route lock-in as a covariance.** The covariance of sibling continuations is π_i(1−π_i)(q_i1−q_i0)², taken across independently sampled parent prefixes. Both reviews ask for this sampling hierarchy to be explicit. Conditional on one fixed prefix, the covariance is zero [INFER].
- **Broad evaluation and accounting artifact** (C-0110): ΔŨ = ΔU + 100(B_a−B_b) + 0.5(m_a−m_b) [INFER].
- **Annotation rule.** An abandoned mistake differs from an unsupported dependency that the submitted proof retains. Only the latter invalidates the proof [INFER].
- **Outcome rule.** Infeasible, falsified and imprecise outcomes are kept apart, and none of them revives a graveyard entry [INFER].

**From B**
- **Thinking-budget waste** (C-0107). This hypothesis separates thinking duration from submitted-proof length [SPEC].
- **Capability floor** (C-0109). This is a restricted two-attempt null in the C-0046 form (C-0046: the value of buying a second attempt is 100·p(1−p)(2r−1) minus its cost) [INFER].
- **Length-dependent grader error** (C-0111), with a zero-GPU audit on human-labelled OPC proofs (M1) [INFER].
- **Answer channel** (C-0112): V = A·J. B notes that OPC's reported gap between final-answer accuracy and proof validity counts against it [FACT:arXiv:2506.21621].
- **Related work.** "Lost at the Beginning of Reasoning" (flawed first steps in long chain-of-thought matter; first steps there are pruned with a reward model, which is a check) is the closest work to route lock-in [FACT:arXiv:2506.22058]. short-m@k (prefer shorter thinking chains, with majority vote) is the closest work to budget waste and local error [FACT:arXiv:2505.17813]. B's search found no work on restart or stopping by first-error position for natural-language proofs, which is only a search result.
- **Evidence and cost.** A verified project-evidence table, and a cost estimate for the screen marked as speculation.
- **Restart gain bound.** 100·E[(p_i − q)₊] − 0.5·t₀/1000 per restart at fork position t₀, where q is the validity rate of continuations from the prefix [INFER].

### Per-hypothesis solution space (one line each, not designs)

| Claim | If true, what opens |
|---|---|
| C-0104 truncation | Completion-aware allocation of generation budget (A). |
| C-0105 route lock-in | Prefix-gated restarts, or route-diversifying openings learned offline from graded outcomes (B). Managing persistence of generation state, subject to finding usable signals without judging candidates (A). |
| C-0106 local errors | Reducing necessary inferential exposure while keeping the argument complete (A). Length-controlled generation or RL toward concise valid proofs, shared with thread T06's shortness reward (B). Restarts would buy little (B). |
| C-0107 budget waste | Thinking caps with restart, stopping rules on token and finish signals, and short-m@k-style proof generation without the majority vote, which has no meaning for proofs (B). |
| C-0108 difficulty composition | Only problem-level allocation; a pooled association would not justify attempt-level decisions (A). |
| C-0109 capability floor | Two-attempt reselection or stopping from the unchanged generator has little room. Training, changed budgets, multi-attempt allocation and token reduction at stable accuracy stay open, as does moving to an easier tier with more mixed problems (corrected per R2). |
| C-0110 / C-0111 artifacts | No method space. Evaluation and accounting must be fixed before any gain is attributed (rule 14). |
| C-0112 answer channel | On answer-type problems, stopping or restarting driven by answer consensus, reusing Part A machinery. A plurality over answers is aggregation, not judging (B). |

## 3. Conflicts (not resolved by argument)

| # | Conflict | Cheapest resolving action and cost |
|---|---|---|
| 1 | **Which candidate to build on, and whether B's flaws are fatal.** R1 prefers B and finds no fatal flaw. R2 prefers A and lists three fatal flaws in B: the restart criterion is about yield rather than submitted accuracy; the two-attempt bound was extended to all methods; the prefix-variance discriminator is not exclusive. This synthesis keeps B's hypotheses only in the restricted forms R2 requires (see Dropped). It does not adjudicate further. | Each restriction is already written into the claim. No further action. |
| 2 | **Restart criterion.** R1 calls B's condition, P(V=1, T≤b)/E[min(T,b)] > P(V=1)/E[T], "correct and useful as a policy criterion". R2 says it measures valid outputs per token, not the accuracy of the proof that is submitted. | A paper derivation of submitted-proof accuracy and total cost under an explicitly defined submission policy (for example, restart until the first proof completes within the cap, then submit it). About one hour of reasoning and 0 GPU, before S1. |
| 3 | **Numerical thresholds now, or only after calibration.** A argues that no numerical detectable effect is justified yet, because variance, yield and annotation reliability are unknown. B gives practical thresholds: 0.3 for prefix-explained variance, 0.04 for E[p(1−p)], 10 points for the tercile false-accept gap. R2 says these are assumptions. | Keep B's thresholds as provisional screening values. Recompute every gate from the M1 audit and a 10-row end-to-end dry run before locking. M1 needs 0 GPU. The dry run's cost is unknown; it is the cheapest way to measure cost. |
| 4 | **Who locates first errors.** B reads them from the grader. A requires blinded annotation, and both reviews ask for validation. R2 adds that Claude's adjudication alone is not independent ground truth. | Before reading any hazard shape, measure agreement on first-error position on a small subsample between two independent annotation passes (Claude plus a grader, with a human subsample if available). Cost not yet estimated; human-grading time is unknown. |
| 5 | **Cost of the first fresh screen.** B guesses 4–8 GPU-hours (speculation) for about 800 attempts at about 15k tokens plus about 800k grader tokens. A says cost is unknown. | The 10-row dry run that process rule 4 already requires. It is a provisional budget target, not a measured cost. |

## 4. Dropped or corrected (with the review reason)

- **A's citation of its own temporary workspace** as an observation. Both reviews: not a project record. Replaced by `host/PROOF.md`, which has no natural-language generation data for our generators.
- **B: "accuracy-raising methods are closed" when E[p(1−p)] is small.** R2, fatal as written. C-0109 is now restricted to the two-attempt model with conditionally independent attempts from an unchanged generator and a symmetric selector of within-pair accuracy r. A small value does not bound training, changed budgets, changed generation distributions or more than two attempts.
- **B: cap-and-restart beats ONE "iff" the yield inequality holds.** R2, fatal as an accuracy claim. Restated in C-0107 as a statement about valid-output yield per total incurred generation cost C (thinking plus submitted proof plus discarded output). Submitted-proof accuracy needs a defined submission policy (Conflict 2).
- **B: "no other hypothesis predicts a large early η²."** R2 fatal and R1. Local error accumulation also produces prefix-explained variance when a prefix already contains an irreversible error. The route-lock-in prediction now also requires that the low-validity prefixes contain no annotated material error at the fork point.
- **B: η² estimated naively from 4 continuations, at 10% of each attempt's final length.** R1. Upward-biased by binomial noise, and it uses future information. Replaced by the unbiased pairwise sibling covariance at fixed absolute thinking-token positions.
- **B: the decreasing valid-completion hazard is unique to budget waste.** R1. A mixture of attempts with different completion speeds also produces a decreasing hazard (route lock-in, difficulty pooling). Kept only as a necessary prediction.
- **B: H2's "median first-error fraction > 0.35" and "log-odds slope".** R1 and R2. At validity 0.1, B's own model predicts a median of about 0.26. Under exp(−λL), it is log P(V=1), not the log-odds, that is linear in L. Replaced by a flatness test of the hazard curve and a log-probability slope.
- **A: the measurement M in local error accumulation** is unfalsifiable without an annotation unit (R1, R2). It now requires a reproducible annotation unit with inter-annotator agreement. A's falsifier "strong early concentration" is replaced by hazard flatness, because constant hazard is already geometric.
- **A: discrimination-table cells "no excess dependence"** for local-error and difficulty rows. R2. Changed to "unrestricted".
- **B's grader-artifact formula.** R2. Corrected to subtract the true composition change: spurious gain = Σ_ℓ Δπ_ℓ[f_ℓ + (s_ℓ−f_ℓ)a_ℓ − a_ℓ].
- **B: "binary graders leave most of the best-of-n gap unclosed".** R1: overstated. R1 reads the paper as reporting a best-of-16 selection score of 4.14/7 for ProofGrader against 2.48 for a naive binary judge and 4.62 for the human oracle. That is a comparison with one naive judge, not a general binary-versus-rubric result. B's "IMO-ProofBench has 60 problems" was not found in the abstract and stays unverified.
- **Previous synthesis's claim that the screen M2 separates the capability floor from all hypotheses, or censoring from route lock-in.** Checker. Removed. Low mixedness can coexist with every other mechanism, and route lock-in imposes no completion-length relationship.

## Discrimination table

The measurements are:

- **M1 (0 GPU): grader error by length.** On human-labelled OPC proofs with stored gpt-oss-120b verdicts, measure false-accept and false-reject rates by within-problem length tercile.
- **M2 (fresh GPU): capability screen.** k = 8 fully logged gpt-oss-120b attempts on about 100 hard problems (OPC plus IMO-ProofBench basic; R1 notes possible training contamination of OPC). Graded offline, with a blinded, adjudicated subsample. Readouts:
  - (a) mixedness E[p(1−p)];
  - (b) completion, truncation and valid-completion hazard against thinking tokens;
  - (c) within-problem proof-length association, given thinking length and completion status;
  - (d) first-error locations on the adjudicated subsample;
  - (e) the answer-channel split.
- **M3 (small GPU): coupled caps.** Continue only the truncated M2 trajectories to a larger cap.
- **M4 (about m× continuation cost): prefix branching.** Fork m siblings at fixed absolute thinking-token positions; estimate the unbiased sibling covariance; annotate whether each prefix already contains a material error.
- **M5: full-arm audit.** Blinded adjudication plus complete cost reconciliation of an arm contrast. Only once a method contrast exists.

"Unrestricted" means the hypothesis alone does not determine the outcome. All cells are model predictions, not results [INFER].

| Hypothesis | M1 grader by tercile | M2a mixedness | M2b hazard / truncation | M2c proof length given thinking & completion | M2d first-error hazard | M3 coupled caps | M4 sibling covariance and prefix errors | M5 adjudication & costs |
|---|---|---|---|---|---|---|---|---|
| C-0104 truncation | unrestricted | unrestricted | high truncation; hazard unrestricted | unrestricted | unrestricted | **gain = p_i·ΔF_i; completed validity flat in completion position** | unrestricted | gain persists |
| C-0105 route lock-in | unrestricted | needs mixed problems | decreasing (not unique) | unrestricted | unrestricted | longer cap need not rescue bad routes | **excess covariance at early forks, from prefixes with no annotated error; route defects recur** | persists |
| C-0106 local errors | unrestricted | needs mixed problems | unrestricted | **log P(V) falls linearly in step count** | **flat hazard per annotated step** | completion and exposure can offset | covariance only from error-containing prefixes; error-free prefixes' validity rises with fork depth | persists |
| C-0107 budget waste | unrestricted | needs mixed problems | decreasing (necessary, not unique) | **little extra information** (separates it from C-0106 only) | unrestricted | unrestricted | unrestricted | persists |
| C-0108 difficulty composition | unrestricted | unrestricted | pooled decreasing; within-problem flat | **pooled association vanishes; pair rate 1/2** | no required pattern | no effect once completion is saturated | none under the pure model | pooled confounding remains |
| C-0109 capability floor (two-attempt) | unrestricted | **≤ 0.04 (provisional)** | unrestricted | hard to estimate (few discordant pairs) | unrestricted | unrestricted | hard to estimate | unrestricted |
| C-0110 broad artifact | partly (labels only) | biased | biased | biased | recorded vs adjudicated defects disagree | apparent gain may be cost or label driven | apparent dependence may not survive adjudication | **correction removes the advantage** |
| C-0111 length-biased grader | **false-accept gap ≥ 10 points** | biased | biased | apparent slope vanishes after stratified correction | unrestricted | unrestricted | unrestricted | partial |
| C-0112 answer channel | unrestricted | unrestricted | unrestricted | unrestricted | unrestricted | unrestricted | unrestricted | unrestricted; **M2e: P(A=0 \| V=0) ≥ 0.5** |

**What M2 cannot separate, and what can:**
- A small mixedness value (C-0109) can coexist with every other mechanism. It limits two-attempt reselection only.
- Truncation versus route lock-in needs M3: does validity among newly completed proofs equal p_i?
- Budget waste versus route lock-in and difficulty needs M4, together with within-problem conditioning.
- Route lock-in versus local errors needs M4 with prefix error annotation.
- Any arm gain needs M5.

**Highest discrimination per GPU-hour.**
1. **M1** costs no GPU. Rule 14 requires it before M2's numbers can be read.
2. **M2** is the first GPU measurement. It is the only one that touches five hypotheses at once (mixedness, hazard, the length-given-thinking prediction, first-error hazard on the adjudicated subsample, and the answer channel), and the merged plan already requires it.
3. **M3** is cheap and resolves truncation once M2 shows how often attempts truncate.
4. **M4** runs only if M2 shows enough mixed problems.

**Caveats.** M2's cost is a provisional 4–8 GPU-hour target, not a measurement. A dry run shows feasibility, but it does not establish precision for every mechanism endpoint (R2). Only E[p(1−p)] gets a computed precision target. The hazard, slope and first-error readouts are descriptive unless they get their own gate. M1 uses other models' proofs, so a pass does not calibrate the grader on our generators. An adjudicated M2 subsample is required, and Claude's adjudication is not independent ground truth.

## 5. Ranked shortlist (hypotheses for this stage)

1. **C-0111 (length-biased grader) and C-0110 (broad evaluation and accounting artifact).** These are a prerequisite under rule 14. C-0111 is testable at 0 GPU through M1. C-0110 is decided only at M5, but the M2 protocol has to carry its adjudication and cost-reconciliation requirements from the start.
2. **C-0109 (two-attempt capability floor).** M2a decides it directly. It tells us whether two-attempt reselection or stopping from the unchanged generator has room. It does not decide anything for training or budget changes.
3. **C-0104 (truncation) and C-0107 (thinking-budget waste).** The Lean analogue has truncation rates of 23–55%. M2b plus the cheap M3 test them.
4. **C-0105 (route lock-in) versus C-0106 (local errors).** Highest method relevance, but separating them needs M4 and a validated annotation unit.
5. **C-0108 (difficulty composition).** The default reading of any pooled length association. M2c tests it.
6. **C-0112 (answer channel).** Low prior, given OPC's reported gap between answer accuracy and proof validity. It comes nearly free with M2e.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0104","kind":"hypothesis","title":"Generation cap censors valid proof completions","statement":"For hard natural-language proofs generated in the standard no-check setting, part of the invalidity at a generation cap b is censoring of attempts that would have completed a valid proof: if on problem i the natural completion position T (generated tokens until the attempt would finish) is independent of the validity V of the completed proof, with P(V=1|i)=p_i, then accuracy at cap b is A_i(b)=p_i·F_i(b) where F_i(b)=P(T<=b|i).","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidate A, completion-censoring identity"}],"parents":["C-0102","C-0028"],"predictions":["When the same sampled trajectories are continued from cap b1 to a larger cap b2 (coupled caps), the accuracy gain on each problem equals p_i times the increase in completion fraction F_i(b2)-F_i(b1).","Validity among naturally completed proofs does not vary with completion position within problems."],"falsified_by":"Under coupled caps on the same trajectories, completion rises but validity rises by clearly less than p_i times the completion increase (the problem-clustered interval for the shortfall excludes zero), or completed-proof validity varies systematically with completion position within problems; an interval too wide to decide is imprecise, not a falsification.","source":"A"}
{"op":"add","id":"C-0105","kind":"hypothesis","title":"Early route lock-in fixes proof validity","statement":"For hard natural-language proofs in the no-check setting, an early route choice Z in each attempt (Z=1 with probability pi_i on problem i) largely fixes validity: when independent parent prefixes are sampled for problem i and several suffixes are sampled from each prefix, with suffix validity rate q_i1 after route Z=1 and q_i0 after route Z=0 and suffixes independent given the prefix, two suffixes of the same parent prefix have outcome covariance pi_i(1-pi_i)(q_i1-q_i0)^2 across parent prefixes, whereas fresh independent attempts have zero covariance given the problem.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2506.22058"}],"parents":["C-0102"],"predictions":["Sibling continuations forked at fixed absolute thinking-token positions (for example 1k and 3k tokens) show positive between-prefix outcome covariance, estimated by the unbiased pairwise sibling covariance and clustered by problem.","The low-validity parent prefixes do not contain an annotated material error at the fork point, and route-specific defects recur among their completions.","The prefix-explained share of within-problem validity variance, corrected for binomial noise, is already large at the earliest fork and does not rise strongly at later forks; a share of 0.3 at the earliest fork is a provisional speculative screening value, not a derived threshold."],"falsified_by":"The unbiased sibling covariance at early fixed fork positions is below a registered minimum, or any excess covariance is fully explained by parent prefixes that already contain an annotated irreversible error, which the local-error-accumulation hypothesis also predicts.","source":"both"}
{"op":"add","id":"C-0106","kind":"hypothesis","title":"Local proof errors accumulate at constant hazard","statement":"For hard natural-language proofs in the no-check setting, invalidity accumulates from local unsupported inferences at an approximately constant per-step hazard with no early latent state deciding validity: with M the number of necessary inference steps in the submitted proof, counted under a fixed and reproducible annotation unit, and eps_i the per-step error probability on problem i given that earlier steps are valid, P(V=1|i,M)=(1-eps_i)^M, equivalently exp(-lambda_i*M) with lambda_i=-ln(1-eps_i).","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidates A and B, step-hazard model"}],"parents":["C-0102"],"predictions":["Within problems, the log probability of validity (not the log-odds) falls linearly in the annotated step count M among completed proofs.","The empirical hazard of the first material error per annotated step in invalid proofs is flat; no fixed median first-error position is used, because constant hazard with large cumulative exposure also concentrates first errors early.","Under prefix forking, parent prefixes that contain no annotated error have continuation validity that rises as the fork point moves later."],"falsified_by":"The empirical first-error hazard per annotated step is clearly non-flat, or the fitted survival curve fails to predict held-out validity of completed proofs; the test is valid only if two independent annotation passes agree on step counts and first-error positions at a registered agreement level.","source":"both"}
{"op":"add","id":"C-0107","kind":"hypothesis","title":"Long thinking wastes tokens on proof attempts","statement":"For hard natural-language proofs from long-thinking models in the no-check setting, valid proofs come mostly from attempts that settle early in their thinking: with T the thinking tokens of an attempt, V its proof validity, b a thinking cap and C the total incurred generation cost of a policy in thousands of tokens (thinking tokens plus submitted-proof tokens plus every discarded or restarted output), the valid-completion hazard h_V(t) falls with thinking length and capping at b raises valid-output yield per total cost, P(V=1,T<=b)/E[C_b] > P(V=1)/E[C], which by itself does not imply higher accuracy of the single submitted proof unless a submission policy is specified.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2505.17813"}],"parents":["C-0102"],"predictions":["Within problems, after conditioning on thinking length and completion status, submitted-proof length adds little information about validity; this separates thinking-budget waste from local error accumulation but not from route lock-in or difficulty composition.","The valid-completion hazard decreases with thinking tokens; because mixtures of attempts with different completion speeds also yield a decreasing hazard, this prediction is necessary but not distinguishing.","As provisional screening heuristics not derived from the model, at least 80% of valid proofs finish before the median thinking length of all attempts and at least 20% of attempts truncate or emit no proof at the default cap."],"falsified_by":"The valid-completion hazard is flat or increasing in thinking tokens within problems, or valid proofs are spread over thinking length like all attempts (about 50% before the median) with truncation below 10%, or submitted-proof length carries substantial validity information after conditioning on thinking length and completion status.","source":"B"}
{"op":"add","id":"C-0108","kind":"hypothesis","title":"Difficulty composition explains pooled length-validity link","statement":"For hard natural-language proofs in the no-check setting, any pooled association between attempt length or cost and validity arises only because harder problems produce longer attempts and lower validity: among adequately budgeted completed attempts, validity Y is independent of cost K given problem i, so the pooled covariance equals the across-problem covariance Cov_i(p_i, mu_i) of the problem validity rate p_i and the problem mean cost mu_i.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"candidate A, composition identity"}],"parents":["C-0102"],"predictions":["Among correctness-discordant pairs of completed attempts on the same problem, the shorter attempt is valid at a problem-weighted, tie-adjusted rate of 0.5.","The pooled length-validity association disappears within problems and within completion strata."],"falsified_by":"A reproducible within-problem length-validity association exceeding a registered practical margin, after grading errors and execution differences have been addressed.","source":"A"}
{"op":"add","id":"C-0109","kind":"hypothesis","title":"Two-attempt reselection limited by few mixed problems","statement":"For our generators on hard natural-language proof sets in the no-check setting, per-problem validity rates p_i pile up near 0 and 1, so that in a two-attempt model in which both attempts on problem i are drawn independently given p_i from the unchanged baseline generation distribution and a no-check selection or stopping rule keeps the valid member of a discordant pair with symmetric within-pair accuracy r, the accuracy gain over a single attempt is at most 100*E[p_i(1-p_i)]*(2r-1) percentage points before token cost; this bound does not cover training, changed budgets, changed generation distributions or allocation over more than two attempts.","status":"hypothesized","evidence":[{"type":"log","ref":"host/PROOF.md (PR-SEL: 28 of 60 OPC S1 problems mixed for o4-mini)"}],"parents":["C-0102","C-0046"],"predictions":["On a fresh screen of eight independent attempts per problem, the unbiased estimate of E[p_i(1-p_i)] is at most 0.04 (a provisional practical threshold), fewer than about 20% of problems are mixed (some but not all attempts valid), and the counts fit a beta-binomial with both shape parameters below 0.3."],"falsified_by":"On the fresh eight-attempt screen, E[p_i(1-p_i)] is at least 0.08 with a problem-clustered bootstrap lower bound above 0.04; a small estimate does not falsify any other Part P hypothesis, because low mixedness can coexist with them.","source":"B"}
{"op":"add","id":"C-0110","kind":"hypothesis","title":"Proof gains from grading or cost-accounting artifacts","statement":"An apparent advantage of a generation-side proof method in the no-check setting could arise from evaluation or accounting artifacts rather than better proofs: with true accuracy p_a of arm a, grader false-positive rate f_a and false-negative rate g_a, recorded accuracy p_a(1-g_a)+(1-p_a)f_a, grading bias B_a equal to recorded minus true accuracy, and omitted mean cost m_a in thousands of tokens, the apparent utility contrast between arms a and b equals the true contrast plus 100(B_a-B_b)+0.5(m_a-m_b).","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2510.13888"},{"type":"citation","ref":"arXiv:2506.21621"}],"parents":["C-0102","C-0005","C-0006"],"predictions":["Correcting labels by blinded adjudication and reconciling every incurred cost (retries, discarded generations, grader tokens charged to any method that uses them) removes the apparent advantage without any change to the generated proofs."],"falsified_by":"After blinded adjudication and complete cost reconciliation of the arm contrast, with adjudication and missing-cost uncertainty propagated into the paired problem-clustered interval, a material advantage remains; finding no length-dependent false accepts does not falsify this broader hypothesis, because omitted costs, style-dependent errors and false-negative bias remain, and adjudication by Claude alone is not independent ground truth.","source":"both"}
{"op":"add","id":"C-0111","kind":"hypothesis","title":"Offline proof grader errs differently by length","statement":"The offline grader used to score fresh natural-language proofs (gpt-oss-120b as judge, or ProofGrader) has a false-accept rate f_l among invalid proofs and a sensitivity s_l among valid proofs that differ across within-problem proof-length strata l, so that a method shifting the length mix by Delta_pi_l gains a spurious measured accuracy of sum_l Delta_pi_l*[f_l+(s_l-f_l)*a_l-a_l], where a_l is the true accuracy in stratum l.","status":"hypothesized","evidence":[{"type":"log","ref":"host/PROOF.md (PR-SEL5/PR-SEL7: 85.6% judge agreement at medium effort, about 79% at low effort)"}],"parents":["C-0102","C-0110"],"predictions":["On human-labelled Open Proof Corpus proofs with stored gpt-oss-120b verdicts, the false-accept rate among invalid proofs differs by at least 10 percentage points between the shortest and longest within-problem length terciles (a provisional practical threshold)."],"falsified_by":"The tercile false-accept difference is under 5 points with a 95% interval inside plus or minus 8 points (the expected half-width is about 6-7 points with roughly 230 invalid proofs per tercile, to be computed before the audit); because the audited proofs come from other models, a pass must be complemented by an adjudicated subsample of our own generators' proofs.","source":"B"}
{"op":"add","id":"C-0112","kind":"hypothesis","title":"Wrong final answers dominate proof invalidity","statement":"On hard proof problems with a determinate claimed answer (for example 'find all n'), most invalid natural-language proofs from our generators fail because the claimed answer is wrong rather than because a correct answer is poorly justified, so validity factors as V=A*J, with A the correctness of the claimed answer and J the validity of the justification given a correct answer, and P(V=1)=P(A=1)*P(J=1|A=1).","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2506.21621"}],"parents":["C-0102"],"predictions":["On answer-type problems of a fresh multi-attempt screen, P(A=0|V=0) is at least 0.5, attempts whose answer is in the plurality of the attempts are valid at least 20 points more often than other attempts, and P(J=1|A=1) is at least 0.7 (provisional practical thresholds)."],"falsified_by":"P(A=0|V=0) is below 0.3 on answer-type problems, meaning that most invalid proofs already state the correct answer.","source":"B"}
{"op":"update","id":"C-0102","status":"open","notes":"Iteration 44 S3: nine competing hypotheses C-0104 to C-0112 added. The order of measurements is: a zero-GPU length-stratified grader audit on human-labelled OPC proofs, then a fresh eight-attempt fully logged capability screen graded offline with a blinded adjudicated subsample, then coupled caps and prefix branching only if warranted. No natural-language proof data exists yet for our own generators."}
```

```refs-jsonl
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2510.13888","title":"Reliable Fine-Grained Evaluation of Natural Language Math Proofs"}
{"id":"arXiv:2511.01846","title":"Towards Robust Mathematical Reasoning"}
{"id":"arXiv:2511.13027","title":"Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection"}
{"id":"arXiv:2506.22058","title":"Lost at the Beginning of Reasoning"}
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
```

```matrix-csv
arXiv:2506.21621,"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs","LLM-written competition proofs with human validity judgements","human judgements are ground truth; proofs come from other models","final-answer accuracy and full-proof validity differ","human-labelled corpus","labels do not cover our generators' proofs; possible contamination of public competition problems","offline grader calibration (M1); evidence against the answer-channel hypothesis C-0112"
arXiv:2510.13888,"Reliable Fine-Grained Evaluation of Natural Language Math Proofs","ProofBench expert-graded proofs and the ProofGrader 0-7 evaluator","reference solutions and marking schemes available","rubric-guided grading approaches expert scores","benchmark and evaluator comparison","evaluator judgements are not ground truth on a new generator; scores differ from binary validity","candidate offline grader; artifact risk for C-0110 and C-0111"
arXiv:2511.01846,"Towards Robust Mathematical Reasoning","IMO-ProofBench (proof generation) and IMO-GradingBench (1,000 human gradings)","human gradings calibrate graders","separating generation and grading benchmarks","benchmark","grading benchmark is not a generation population","problem pool for the capability screen; grader calibration"
arXiv:2511.13027,"Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection","generative verification and pairwise selection (GenSelect) of proofs","answer-time judging is allowed","verifier-based selection raises proof accuracy","benchmark experiments","is a check under project rules","with-check comparator only"
arXiv:2506.22058,"Lost at the Beginning of Reasoning","long chain-of-thought on final-answer math","first-step quality is judged with a reward model","a flawed first step strongly lowers final accuracy; pruning weak first steps saves inference cost","experiments across model families","final-answer tasks, not proofs; uses a check","closest prior work to route lock-in C-0105"
```

## Threads

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0109
    key_solution: null
    why: "Whether our own generators have many mixed problems (some attempts valid, some not) bounds what two-attempt reselection or stopping from the unchanged generator can gain, and the first fresh screen measures it directly; a small value would not rule out training or budget changes."
```

## PI-facing blocks

~~~brief
**What changed.** The natural-language proof thread now has nine competing explanations for where generation-side savings could come from, or why there might be none, instead of an open question with no mechanism.
**Question.** Why might a method that only changes how proofs are generated (stopping, restarting, budgets, training), with no judging at answer time, raise valid proofs per token, and what should we measure first?
**Result.** The explanations are: completions cut off by the token cap; an early route choice that locks in success or failure; errors that pile up step by step; wasted long thinking; harder problems simply producing longer attempts; few problems where some attempts succeed and others fail (which limits two-attempt reselection only); grading or cost-accounting artifacts; a grader that errs differently on long and short proofs; and wrong final answers.
**Why we think so.** Reasoning only, plus verified papers on other settings. There are no proof measurements on our own models.
**What would prove it wrong.** Each explanation has its own falsifier. For example, if our models have many mixed problems (average p(1−p) of at least 0.08), the "little room for reselection" explanation dies.
**Disagreements.** The reviewers differ on whether one model's restart criterion and capability ceiling are fatally flawed. Both are now restricted. Whether numerical thresholds can be set before calibration is unresolved.
**Next.** First, a zero-GPU audit of grader error by proof length on human-labelled proofs. Then a fresh screen of 8 attempts per problem on about 100 problems, graded offline with an adjudicated subsample. The budget target is about 4–8 GPU-hours, which is a guess; a 10-row dry run will measure it.
~~~

~~~research-md
# LLM math without a checker: computation and proofs — research overview

## Problem
The project seeks methods that keep or raise accuracy while lowering token cost on LLM math. There are three parts:
- **Part A** (answering-time methods for computation problems).
- **Part B** (reinforcement learning, RL, training).
- **Part P** (hard natural-language competition proofs; Lean optional).

In the standard setting there is no checker: no external verifier, no self-built test, and no model judging candidates. Results are reported as accuracy and fully charged thousands of tokens, together with active parameters × tokens as a model-size cost. The secondary summary is utility, U = 100·accuracy − 0.5·thousands of tokens. Checks are allowed only offline, for measurement.

Part P's open problem is C-0102: can a generation-side method raise valid proofs per token? Proof validity would be measured offline on human-graded sets such as the Open Proof Corpus. Judged selection is a comparator only.

## What is established
- **C-0042 (recorded hindsight opportunity), from the audited experiment E-0035.** Under recorded labels and recorded tokens on the stored Euler, OR and MathConstruct panels, a perfect-hindsight choice among up to two or three stored attempts beats the fixed baselines by more than 2.0 utility units. It does not show that any implementable policy captures this.
- **C-0054 (shorter-attempt discrimination), from the audited experiment E-0040.** Under recorded labels and the registered null assumptions, on stored MathConstruct problems with observed discordance (276 problems, stored seeds 1–12), the shorter attempt is the correct one at a rate of 0.661 against chance 0.5 (simultaneous interval 0.545–0.770). Euler and OR stayed imprecise.
- **C-0058 (token gate plus shorter-attempt selection), from the audited experiment E-0047.** It met its scoped MathConstruct efficiency criterion. No Euler gain is established.
- **C-0031 (corrected hint-prompting comparison on OR), from the audited experiment E-0026.** No utility advantage over the agreement baseline.
- **Proofs.** There are no measurements of our own generators (gpt-oss-120b, Qwen3-8B) writing natural-language proofs. Earlier records judged other models' proofs. For example, gpt-oss-120b agreed with human labels on 85.6% of Open Proof Corpus proofs; that is a recorded result, not an audited ledger claim.
- **Lean.** C-0002 records that Goedel-Prover solved 17 of 120 G1 and 0 of 116 G2 test statements. G1 and G2 are two groups of Lean 4 development statements from the KIT-G set: G1 is indexed by a size parameter, and G2 holds nonzero-count statements.
- **Verified paper.** *TTRL: Test-Time Reinforcement Learning* (arXiv:2504.16084) supplies the majority-vote training baseline. It is external evidence.

## Current hypotheses
**Part P (thread T07).** All are hypothesized, by reasoning only:
- C-0104: the token cap cuts off proofs that would have been valid.
- C-0105: an early route choice locks in success or failure.
- C-0106: local errors accumulate at a constant rate per step.
- C-0107: long thinking wastes tokens. This hypothesis is about valid outputs per total token; it is not an accuracy guarantee.
- C-0108: harder problems explain any pooled length–validity link.
- C-0109: few mixed problems limit two-attempt reselection only.
- C-0110: grading or cost-accounting artifacts.
- C-0111: the grader errs differently by proof length.
- C-0112: wrong final answers dominate invalidity.

The planned measurements are a zero-GPU grader audit, then a fresh screen of 8 attempts per problem, then coupled-cap and prefix-branching follow-ups if warranted. The screen alone does not separate every mechanism.

**Part B.** Hypotheses C-0071 to C-0078 (reward transfer, wrong-mode reinforcement, termination, interference, artifacts, degenerate rewards, difficulty, power) are untested by any training run. Majority-vote test-time RL is the baseline.

**Part A, other threads:**
- Late-arriving information (C-0047).
- The shortcut-mode thread T03, which is paused.
- The selector ceiling (C-0060).
- Censored execution provenance (C-0050).

**Running experiments:**
- E-0050: thread T01, the label-free RL reward question.
- E-0052: thread T02, the shorter-attempt versus tail-confidence selector ceiling on Euler.
- E-0051: thread T04, provenance censoring.

## Tried and dropped
The graveyard holds the following, each with binding revival conditions:
- reduction menus;
- longer timeout replays;
- operator and witness arms;
- constraint compilation;
- zero-inflated failure models;
- hint-adoption mixtures;
- provenance-gated hint prompting;
- proof refutation gates;
- donor-lemma recombination;
- single-hole repair;
- numeric-root hints;
- the infeasible proof resource ladder.

This iteration narrowed some claims instead of adding graveyard entries:
- Few mixed problems no longer means "no proof method can help".
- A falling completion hazard no longer counts as unique evidence of wasted thinking.

## Open questions and next step
We don't know yet how often our models write valid proofs, or whether the offline grader is biased by proof length. The cheapest next steps are:
1. Audit the stored grader verdicts against human labels by length tercile (CPU only).
2. Run a 10-row dry run to measure the screen's cost.
3. Run the screen itself, with a provisional budget of 4–8 GPU-hours.
~~~
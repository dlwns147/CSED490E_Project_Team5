I have everything I need. Writing the merged synthesis now, fixing the four issues the faithfulness checker raised.

# Iteration 52, stage S3 (competing hypotheses), thread T07 (Part P): merged synthesis

## Summary

Thread T07 owns C-0102, the Part P problem. It asks whether a method that only changes how gpt-oss-120b *generates* hard natural-language competition proofs can produce more valid proofs per token. There is no checking or judging at answer time, and accuracy is measured offline against human-graded proof sets. Both candidates rebuilt the same six competing mechanisms and agree on two things: none of the six is supported, and the next measurement is a fresh, fully logged screen with "coupled caps" (attempts cut at 16k tokens are continued from their exact tokens to 48k), graded offline after a grader audit [INFER].

The candidates differ in three places:
- which late-versus-early endpoint to use as primary;
- whether the screen can separate five of the six mechanisms (one candidate says yes, a reviewer judged that claim fatally flawed);
- how far the prefix-forking test for route lock-in has been repaired. It has not been repaired enough, and it stays deferred.

Confidence is low for every mechanism. No natural-language proof from our own generator has been generated or graded yet [OBS:knowledge/claims.jsonl C-0102 notes].

This version fixes the four problems the faithfulness checker raised:
1. An equal late-versus-early validity result now rules out **only** C-0120 (late-finishing proofs are less often valid), and only under its interval and power requirements.
2. C-0107's hazard-and-yield prediction and the explicit submission-policy comparisons are restored.
3. Every two-attempt ceiling is restricted to its assumptions.
4. All abbreviations are defined.

### Vocabulary used throughout

- **p_i**: the probability that one fresh attempt on problem i yields a valid proof.
- **Mixedness** of problem i: p_i(1−p_i). It is half the probability that two independent attempts on that problem disagree in validity.
  - **Q**: the average of p_i(1−p_i) over problems (true mixedness).
  - **Q′**: the same average computed from the offline grader's labels (recorded mixedness). Its per-problem estimator from 8 attempts with S_i graded valid is S_i(8−S_i)/56.
- **r**: a two-attempt selector's accuracy on discordant pairs (pairs where exactly one attempt is valid). It is the probability that the selector keeps the valid one.
- **Early / late completion**: an attempt that finishes by b1 = 16k generated tokens is early. One that is truncated at 16k, continued from its exact token IDs, and finishes by b2 = 48k is late.
  - e_i and ℓ_i are the early and late completion probabilities on problem i.
  - p_E,i and p_L,i are the validity rates of early and late completions.
- **Three late-versus-early contrasts**:
  - **R4**: the precision-weighted within-problem mean of late-completion validity minus early-completion validity. Each problem is weighted by m_E·m_L/(m_E+m_L), with m_E and m_L its counts of early and late completions.
  - **G_i** = ℓ_i(p_L,i − p_E,i): the late-completion shortfall from iteration 48.
  - **W** = E_i[e_i·ℓ_i·(p_L,i − p_E,i)]: candidate B's population-defined version.
- **Yield Y(b)**: valid proofs finished by cap b divided by all charged generated tokens at cap b.
- **U** = 100·accuracy − 0.5·(thousands of charged tokens). Every stage's tokens are charged, including discarded and restarted work.
- **Active-parameter-weighted tokens**: active parameters × tokens. gpt-oss-120b has 5.1B active parameters.
- **MDE** (minimum detectable effect) ≈ 2.80·s_D/√n, with s_D from a paired, problem-clustered bootstrap.
- **OPC**: the Open Proof Corpus, a set of human-judged LLM proofs (arXiv:2506.21621).
- **Claims used but not in focus**:
  - C-0111: the offline grader's false-accept rate differs across within-problem proof-length strata.
  - C-0119: the stored grader's false accepts are mostly specific to individual proofs, not to whole problems.
  - C-0108: pooled length–validity links come only from difficulty composition.
  - C-0120: late-finishing proofs are less often valid.

## 1. Convergent (both candidates; agreement is not evidence)

- **Same six mechanisms, all only hypothesized:**
  1. completion censoring by the cap (C-0104);
  2. early route lock-in (C-0105);
  3. constant-hazard local errors (C-0106);
  4. thinking-related degradation or waste (C-0107, plus a late-validity form);
  5. low within-problem variability (C-0109);
  6. grading or cost-accounting artifacts (C-0110).

  No pilot changes any claim's status [OBS:knowledge/claims.jsonl].
- **Pure censoring has an exact prediction.** If completion position T and validity V are independent given the problem, accuracy at cap b is A_i(b) = p_i·F_i(b), where F_i(b) is the probability of finishing by b. Late completions are then exactly as valid as early ones, and the accuracy gain from 16k to 48k equals ℓ_i·p_E,i [INFER].
- **Lock-in covariance formula.** Suppose an early route Z (taken with probability π_i) sets suffix validity q_i1 or q_i0. Then two continuations of the same prefix have covariance π_i(1−π_i)(q_i1−q_i0)². Both candidates agree that positive sibling covariance alone does not identify lock-in, because variable remaining exposure under constant hazard also produces it [INFER].
- **Constant hazard is a model of inference steps, not tokens.** P(V=1 | M) = (1−ε_i)^M, where M is the number of annotated inference steps and ε_i the per-step error probability [INFER].
- **Low mixedness bounds only a restricted two-attempt rule.** Take two independent attempts drawn from the *unchanged* generation distribution and a no-check selector with symmetric discordant-pair accuracy r. The accuracy gain over one attempt is then at most 100·Q·(2r−1) points before token cost [INFER]. This applies to **true** Q. Recorded Q′ alone does not establish the ceiling for true validity, because grader errors enter Q′.
- **Grader errors inflate recorded mixedness.** Both candidates treat this as a sensitivity analysis, not a correction [INFER].
- **Evaluation first.** The grader configuration and rubric are audited before any screen result is interpreted. Claude's adjudication is not independent ground truth [INFER].
- **Best next measurement.** Both name the fresh coupled-cap screen. Forking is gated and deferred [INFER].
- **Evidence (identical in both candidates):**
  - On final-answer tasks, shorter chains for the same question are more often correct, which is an association [FACT:arXiv:2505.17813].
  - First reasoning steps strongly affect final answers on final-answer tasks, but that work selects openings with a reward model, which is a check [FACT:arXiv:2506.22058].
  - OPC separates final-answer correctness from full-proof validity [FACT:arXiv:2506.21621].
  - On a historical panel, 28 of 60 OPC S1 problems were mixed for o4-mini, an unspecified attempt count and a different generator [OBS:knowledge/claims.jsonl C-0109].

## 2. Divergent (from one candidate, survived review)

### From A

- **Fixed-exposure constant-hazard sibling correlation.** Assume:
  - every trajectory has the same number of steps;
  - the fork is at fraction φ of those steps;
  - errors are absorbing.

  Then the intraclass correlation of sibling continuations is ρ(φ) = p^{1−φ}(1−p^φ)/(1−p). At φ = 0.1 this is about 0.055 for p = 0.3 and 0.072 for p = 0.5. For p = 0.3 it rises to 0.35 at φ = 0.5 [INFER].

  An illustrative lock-in (π = 0.5, q1 = 0.6, q0 = 0.1, p = 0.35) gives about 0.27 with a flat profile. Reviewer qualification: this is a reference calculation under fixed exposure only, not the experiment's statistic (see Dropped).
- **Grader-noise identity with its assumptions.** Assume independent, homogeneous errors with false-accept rate f, false-reject rate g and Δ = 1−f−g. Then E[p′(1−p′)] = Δ²Q + f(1−f) + (g−f)·Δ·E[p]. The f(1−f) term (0.09 at f = 0.10) is present at Q = 0, but the prevalence term can offset or add to it, so f(1−f) is not the total noise [INFER].

  Requiring two readings to both accept squares f only if the readings err independently given the proof. With illustrative rates (f = 0.10, g = 0.15, Q = 0.03, E[p] = 0.33), this "AND rule" moves recorded mixedness only from about 0.12 to about 0.09. The single-reading versus AND comparison therefore does not separate grader noise from real mixedness [INFER]. These are sensitivity scenarios, not guaranteed corrections.
- **Late-completion power warning.** This is a planning illustration and not a clustered gate. With per-proof variance ≈ 0.21 assumed and clustering ignored, R4 needs about 115 late completions (with 200 early) or 146 (balanced) for MDE = 15 points. The iteration-48 gate of 60 late completions gives MDE ≈ 19 points [INFER].
  - The truncation-then-completion rate is unknown. The 10-problem dry run measures it.
  - Balancing early and late completions per problem raises precision. The weight is 2.0 at a 4/4 split against 0.875 at 7/1.
- **Fresh sibling continuations only.** Original completions of selected mixed problems are never reused, which avoids conditioning on the selection event. Conclusions still describe the selected population [INFER].
- **A thinking-length-degradation mechanism as a distinct hypothesis.** Validity falls with the thinking length an attempt reaches, independently of how its opening went. One prediction survived review: the late-minus-early gap stays at or below −15 points after matching submitted-proof length, whereas constant hazard predicts it goes to about 0. B and B's reviewer caution that matching on a realized length is post-treatment conditioning, so this readout is associational. It is entered as new claim C-0121 in that restricted form.
- **Contamination as one cause of near-0/1 validity rates.** Public competition problems may be in the training data. Whether problem dates and the model's training cutoff are recorded: we don't know yet. The cheapest check is a zero-GPU metadata lookup [SPEC].

### From B

- **Population-defined endpoint W and its unbiased estimator.** The per-problem estimator is
  Ŵ_i = [1/(m(m−1))]·Σ_{j≠k}[L_ij·V_ij·E_ik − E_ij·V_ij·L_ik],
  using products across distinct attempts. Its expectation is e_i·ℓ_i·(p_L,i − p_E,i). It is defined on every problem and needs no per-problem validity ratios [INFER].

  B's reviewer checked the unbiasedness and noted two problems:
  - W = e_i·G_i, and e·ℓ ≤ 0.25, so W is at most a quarter of the validity difference. Illustration with hypothetical numbers: e = 0.5, ℓ = 0.3 and a 15-point difference give W ≈ −0.023.
  - The distribution-free bound only gives MDE ≤ 0.08 at 100 problems. No plausible effect or power estimate exists yet.
- **Artifact identity.** ΔU_recorded − ΔU_true = 100(B_a − B_b) + 0.5(m_a − m_b), where B is an arm's grading bias and m its omitted cost in thousands of tokens. Correcting labels and costs on unchanged outputs is a measurement intervention. Only that correction can falsify the artifact explanation of a future arm contrast; mixedness agreement cannot [INFER].
- **A total-token cap is not a thinking-token intervention.** The screen must log the thinking and proof channels separately and report total-cap effects apart from thinking-specific associations [INFER].
- **Identification limits.**
  - Matching forks on realized suffix length is post-treatment.
  - The final annotated step count depends on whether an error occurred.
  - Completion can censor the error process informatively.
  - Without an explicit exposure-and-stopping model, a fork experiment measures how predictive the prefix is, not the mechanism [INFER].
- **C-0109 no longer needs the beta-binomial shape fit.** The unbiased S(8−S)/56 estimator suffices, which keeps the work clear of graveyard entry G-0005 (the unidentifiable zero-success-atom model) [OBS:knowledge/graveyard.jsonl].
- **Report the economic endpoints separately from the mechanistic ones.** Each cap and policy gets single-submission accuracy, fully charged tokens, active-parameter-weighted tokens and U, next to measured baselines [INFER].

### From the reviews (adopted)

- **B's reviewer proposed a fork-test repair.** Fit ε̂ on held-out problems. Constant hazard then predicts each parent prefix's sibling validity as the sibling average of (1−ε̂)^{M_s}, where M_s is sibling s's annotated remaining step count. This uses the whole remaining-exposure distribution rather than its mean, avoiding the Jensen gap noted below. Route lock-in predicts excess between-prefix variation beyond that.
  - It is still conditional on completion.
  - It still requires linking thinking-time forks to submitted-proof steps.
  - It is recorded as a candidate repair, not a registered test.
- **B's reviewer named a boring alternative: public-problem recall mixture.** Within one problem, a mix of quick, valid recall attempts and slower derivation attempts would give W < 0 and positive sibling covariance with no proof-generation mechanism behind it. Cheapest check: compare the late-minus-early contrast on problems published after the model's training cutoff, using the IMO-ProofBench pool [FACT:arXiv:2511.01846] already named as the fallback.
- **Restored from iteration 48 (checker requirement): C-0107's hazard-and-yield prediction.**
  - C-0107 (long thinking wastes tokens) predicts that the valid-completion hazard falls with thinking tokens.
  - It also predicts that the yield inequality holds: Y(16k) > Y(48k).
  - The yield inequality can hold with p_L = p_E, through the completion-time distribution alone [OBS:prev/synthesis.md]. So C-0107 and C-0120 are separate predictions with separate readouts. A zero late-validity gap does **not** falsify C-0107.
- **Restored from iteration 48 (checker requirement): explicit submission policies, replayed offline on the screen's trajectories.** Attempt orders are drawn independently of labels.
  - *Continue*: submit attempt 1 if it finishes by 48k.
  - *Restart*: up to three 16k attempts, submitting the first that completes, with every discarded token charged.
  - Measured baselines: one attempt capped at 16k, one capped at 48k, and the no-check first-finished-of-k rule from the short-m@k family [FACT:arXiv:2505.17813].
  - Each is reported with accuracy, fully charged tokens, active-parameter-weighted tokens and U, plus a paired problem-clustered U contrast.
  - The utility threshold of 2.0 U is borrowed from thread T02 and not derived.

## 3. Conflicts (not resolved by argument)

| Conflict | Cheapest resolving action and cost |
|---|---|
| **Primary late-versus-early endpoint.** A uses R4, which is defined only on problems that have both early and late completions and needs about 115–146 late completions under unclustered assumptions. B uses W, which is population-defined but shrunk by e·ℓ ≤ 0.25 and has no power estimate. | Run a problem-clustered bootstrap MDE for R4, G and W on the dry run (10 problems) and the interim batch (40 problems). Choose as primary the endpoint with the best ratio of plausible effect to MDE, and report all three. No GPU beyond the screen itself. |
| **What the screen separates.** A says readouts A (Q̂′), B (raw R4), C (R4 at matched proof length) and F (recorded minus adjudicated mixedness) separate five of six mechanisms. B says the screen separates only pure censoring from completion-related quality differences, and only in one direction. | Zero-GPU simulation, about 1 hour. Plant each mechanism (censoring, thinking-length degradation, constant hazard with informative stopping, route lock-in with route-dependent duration, recall mixture). Check which screen readouts recover which mechanism. |
| **Is the matched-submitted-proof-length contrast diagnostic?** A uses it to separate thinking-length degradation from constant hazard. B treats realized length as post-treatment. | Same planted-mechanism simulation, at zero GPU. Until it runs, the contrast is descriptive. |
| **Is the fork test repaired?** A says exposure regression on mean remaining length repairs it. B, and A's reviewer, say no. | Derive E[e^{−λL} \| x] under a fitted remaining-length distribution and test the sibling-average repair from B's reviewer in simulation. Zero GPU. A fork experiment is registered only if the simulation separates planted lock-in from planted variable-exposure hazard. |

## 4. Dropped

- **A's exposure-adjusted ρ(0.1) as a lock-in test.** Fatal per review. It regresses on *mean* remaining length, but continuation validity under hazard is E[e^{−λL} | x], and E[e^{−λL}] ≠ e^{−λE[L]} (Jensen gap). Prefixes with equal mean remaining length can therefore differ in validity without lock-in. Forks at token fractions are also not forks at step fractions. C-0106 concerns submitted-proof steps, while forks occur during thinking.
- **A's origin-swap predictions** (late-finisher forks are at least 15 points worse under lock-in and equal under thinking-length degradation). Fatal per review. Lock-in does not imply route-dependent completion time. Under thinking-length degradation, prefixes that predict long continuations would also produce worse forks. The 8- and 15-point margins were stipulated, not derived.
- **A's claim that the screen separates five of six mechanisms and leaves only lock-in open.** Dropped with the origin swap. The screen remains a descriptive pilot.
- **A's falsifier for the artifact hypothesis (C-0110)** as "adjudicated and recorded mixedness agree and reading disagreement is under 0.05". Fatal per review: missing costs and repeated systematic grading errors leave both statistics unchanged. These are kept only as diagnostics of restricted grading mechanisms. C-0110 is falsified only by blinded adjudication plus full cost reconciliation of an arm contrast.
- **A's H5 conclusion that "accuracy cannot be bought by reallocating attempts".** It exceeds C-0109's scope: two independent attempts, unchanged distribution, symmetric selector. Low mixedness says nothing about changed budgets, changed generation distributions or more than two attempts.
- **B's qualitative falsifiers** ("sufficiently precise", "materially positive", "negligible"). They break project rules 11–12, so the ledger thresholds are kept:
  - C-0120: support at ≤ −15 points; falsify with an interval inside ±8 points with MDE ≤ 15.
  - C-0111: ±8 points.
- **B's C-0109 falsifier stated on true Q.** True Q is not identified when grader errors vary by problem. The executable falsifier is recorded Q̂′ ≥ 0.08 with a clustered lower bound above 0.04, together with adjudicated agreement and sensitivity scenarios.
- **B's silent redefinition of C-0107** as P(V | i, x, H, M) = q_i(x)·e^{−γ(h−h0)} (validity decaying in thinking tokens H at fixed prefix x and exposure M). Its mechanism content moves into the new claim C-0121, and C-0107 keeps its registered yield form.
- **Smaller corrections:**
  - B's OBS tag on an inference is retagged INFER.
  - B misdescribed the iteration-48 eligibility: G_i required one early finisher and one truncated attempt, not observed successes.
  - "0-GPU annotation" is reworded to "no GPU, but annotator or model tokens".

## 5. Ranked shortlist (hypotheses and next measurements)

1. **C-0120 (late-finishing proofs are less often valid) via the coupled-cap screen.** It is the only mechanism the screen can test by itself.
   - An interval inside ±8 points with MDE ≤ 15 points falsifies C-0120 **only**.
   - It does **not** rule out early route lock-in (C-0105), because routes need not differ in completion time.
   - It does not rule out yield gains from thinking caps (C-0107), which can arise through the completion-time distribution alone.
2. **C-0107 yield and the submission policies.** Same run, nearly free. These decide whether any policy (continue, restart, first-finished-of-k) beats the one-attempt baselines on U, which is the CHARTER-relevant quantity.
3. **C-0104 (pure censoring) and C-0109 (low mixedness).**
   - Censoring predicts a gap of 0.
   - Recorded Q̂′ from the same run, with at least 100 problems. The worst-case MDE is ≈ 0.040, exactly the 0.04–0.08 gap.
   - A ceiling for true validity requires adjudication and sensitivity scenarios.
4. **C-0110, C-0111 and C-0119 (grading artifacts), checked first at zero GPU.**
   - C-0110: broad artifact explanation of any future arm gain.
   - C-0111: length-dependent false accepts.
   - C-0119: false accepts specific to individual proofs.

   The rubric-provenance check and the stored-verdict audit run before the screen's grader is frozen.
5. **C-0121 (thinking-length degradation).** The matched-length contrast stays descriptive until the planted-mechanism simulation shows that it identifies anything.
6. **C-0105 and C-0106 (lock-in vs constant hazard).** Deferred. Forks are registered only after the simulation shows separation. The gate from iteration 48 also stands: at least 20 problems with 2–6 valid proofs out of 8.
7. **Recall-mixture boring alternative.** Zero-GPU check of problem dates against the training cutoff. IMO-ProofBench is the fallback pool.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0121","kind":"hypothesis","title":"Proof validity degrades with thinking length reached","statement":"For gpt-oss-120b on hard natural-language proof problems in the no-check setting, the validity of a completed proof falls with the number of thinking tokens the attempt reaches rather than only with the length of the submitted proof, so that within a problem, attempts finishing between 16k and 48k generated tokens remain less often valid than attempts finishing by 16k even when compared at matched submitted-proof length; this is an associational restriction, because thinking length and submitted length are both realised after generation.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2505.17813"}],"parents":["C-0107","C-0120"],"predictions":["In the fresh coupled-cap screen, the within-problem late-minus-early validity difference, adjusted for submitted-proof length, is at most -15 points under a problem-clustered MDE of at most 15 points, whereas constant-hazard local error accumulation predicts the adjusted difference is inside plus or minus 8 points."],"falsified_by":"With problem-clustered MDE at most 15 points, the 95% interval of the length-adjusted late-minus-early validity difference lies inside plus or minus 8 points; a wider interval is imprecise, and the test counts only if a planted-mechanism simulation first shows the adjusted contrast separates thinking-length degradation from constant hazard with informative stopping.","source":"both"}
{"op":"update","id":"C-0120","notes":"Iteration 52 S3: an equal-validity result (interval inside plus or minus 8 points with MDE at most 15 points) falsifies only this late-validity claim; it does not rule out early route lock-in (C-0105), because routes need not differ in completion time, nor yield gains from thinking caps (C-0107), which can arise through the completion-time distribution alone. Three estimators are compared by clustered bootstrap MDE on the dry run and interim batch before one is made primary: R4 (precision-weighted late minus early validity), G (late fraction times the difference) and W (early fraction times late fraction times the difference, unbiased cross-attempt estimator, effect shrunk by at most 0.25). A planning illustration with per-proof variance 0.21 and no clustering needs about 115 to 146 late completions for MDE 15 points on R4."}
{"op":"update","id":"C-0107","notes":"Iteration 52 S3: the registered hazard-and-yield predictions stand unchanged: the valid-completion hazard falls with thinking tokens and yield Y(16k) exceeds Y(48k), where Y(b) is valid proofs finished by b over all charged tokens at cap b. A zero late-validity gap does not falsify this claim. The mechanism form in which validity decays with thinking tokens at fixed submitted length is split off as C-0121. Accuracy of the submitted proof is read from continue, restart and first-finished-of-k policies against one-attempt baselines at 16k and 48k, each with accuracy, fully charged tokens, active-parameter-weighted tokens and U."}
{"op":"update","id":"C-0104","notes":"Iteration 52 S3: pure censoring predicts late validity equal to early validity and an accuracy gain from 16k to 48k equal to the late completion fraction times early validity on each problem. A total-token cap tests censoring and is not a thinking-token intervention, so thinking and proof channels are logged separately."}
{"op":"update","id":"C-0105","notes":"Iteration 52 S3: still deferred. Regressing prefix-family validity on mean remaining length does not separate lock-in from constant hazard, because continuation validity under hazard is the expectation of exp(-lambda*L) over the remaining-length distribution, which differs from exp(-lambda*E[L]). Lock-in need not change completion time, so forks from late versus early finishers do not discriminate. Candidate repair from review: compare each prefix's sibling validity with the sibling average of (1-eps_hat)^M_s fitted on held-out problems; a fork registration requires a planted-mechanism simulation showing separation first."}
{"op":"update","id":"C-0106","notes":"Iteration 52 S3: under fixed total exposure, absorbing errors and a fork at fraction phi of the steps, sibling intraclass correlation is p^(1-phi)*(1-p^phi)/(1-p), about 0.055 at phi=0.1 and 0.35 at phi=0.5 for p=0.3; this is a reference calculation only, since forks at token positions during thinking are not step fractions of the submitted proof."}
{"op":"update","id":"C-0109","notes":"Iteration 52 S3: the bound 100*Q*(2r-1) applies only to two independent attempts from the unchanged generation distribution with a symmetric selector of discordant-pair accuracy r, and to true mixedness Q; recorded mixedness alone does not establish this ceiling, because under independent homogeneous grader errors recorded mixedness equals delta^2*Q + f(1-f) + (g-f)*delta*E[p]. The beta-binomial shape prediction is no longer needed. Public-problem contamination is one possible cause of near-0 or near-1 validity rates; checking problem dates against the model training cutoff is zero GPU."}
{"op":"update","id":"C-0110","notes":"Iteration 52 S3: agreement between recorded and adjudicated mixedness, or low disagreement between two grader readings, diagnoses only restricted grading mechanisms and cannot falsify this claim, because omitted costs and repeated systematic grading errors leave both unchanged; only blinded adjudication plus full cost reconciliation of an arm contrast can. Requiring two accepting readings lowers false accepts only if readings err independently and raises false rejects."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.22058","title":"Lost at the Beginning of Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2510.13888","title":"Reliable Fine-Grained Evaluation of Natural Language Math Proofs"}
{"id":"arXiv:2511.01846","title":"Towards Robust Mathematical Reasoning"}
```

~~~brief
**What changed.** The six candidate explanations for wasted tokens in our model's natural-language proofs were sharpened. Only one of them, that late-finishing proofs are less often valid (C-0120), can be decided by the planned first screen alone.
**Question.** Which mechanism could let a method that only changes generation, with no answer-time judging, produce more valid proofs per token? Which measurement separates the mechanisms most cheaply?
**Result.** The screen runs gpt-oss-120b eight times on each of 100 competition proofs. It continues attempts cut off at 16,000 tokens up to 48,000 and grades offline after a grader audit. It compares late and early finishers. It also reports yield (valid proofs per charged token) and, for continuing, restarting and first-finished-of-k against single attempts: accuracy, all charged tokens, active-parameter-weighted tokens and utility (100 × accuracy − 0.5 × thousands of tokens).
**Why we think so.** Reasoning only. No proofs from our model exist yet.
**What would prove it wrong.** If late and early finishers are equally valid (interval within ±8 points, detectable effect at most 15 points), C-0120 dies. Early route lock-in and yield gains from thinking caps would remain open.
**Disagreements.** Which late-versus-early endpoint to make primary, and whether the screen separates more than censoring. A zero-GPU simulation with planted mechanisms decides both.
**Next.** Design one pilot with a 10-problem dry run, at most 12 GPU-hours.
~~~

~~~research-md
# Efficient LLM mathematics without answer-time checks — research overview
## Problem
We want methods that keep or raise mathematical accuracy while cutting computation:
- Part A: answering;
- Part B: reinforcement-learning training;
- Part P: hard natural-language proofs.

The standard setting allows no external verifier, self-built test or model judging at answer time. Accuracy is measured offline. Every result reports accuracy, all charged tokens, active-parameter-weighted tokens, and utility U = 100 × accuracy − 0.5 × thousands of tokens.

The Part A frontier question (C-0100) asks whether restarting unfinished attempts (RESTART) beats measured baselines on Project Euler and MathConstruct. Part P (C-0102) asks whether a generation-only method raises valid proofs per token.

## What is established
- C-0042 (hindsight headroom), from an audited experiment (E-0035): perfect hindsight has more than 2.0 utility units of headroom on stored panels. No implementable policy follows.
- C-0054 (shorter attempt wins), from an audited experiment (E-0040): on 276 MathConstruct problems (seeds 1–12), the shorter of two discordant attempts is correct at rate 0.661 against chance 0.5 (simultaneous interval 0.545–0.770).
- C-0058 (token-gated shorter selection), from an audited experiment (E-0047): met its MathConstruct efficiency criterion. There was no Euler gain.
- C-0031, from an audited experiment (E-0026): Progressive-Hint Prompting (PHP, a second attempt shown the first answer) showed no utility advantage over the agreement baseline on OR, a set of 2,596 operations-research word problems.
- C-0002, from an audited experiment (E-0002): the stored Lean baseline solved 17 of 120 statements in the G1 split and none of 116 in the G2 split of the KIT-G Lean development set, under eight attempts at a 16,000-token cap.
- A verified paper (arXiv:2505.17813) already describes sequential shorter-attempt stopping.

## Current hypotheses
**Part A.**
- E-0100 (fresh Euler RESTART comparison): 53.3% at 14.28 thousand tokens versus one attempt at 50.7% and 10.53 thousand, over 170 problems and six overlapping seed rotations. These records were inspected but not independently audited.
- Hypotheses C-0113 to C-0118 (runaway hazard, difficulty heterogeneity, completed-answer shortness, hint-driven submission, comparator mismatch, evaluation artifacts) await a problem-conditioned diagnostic.

**Part B** keeps its reward-transfer, wrong-mode, termination, reward-artifact and generalization hypotheses. Thread T06 runs fresh Qwen3-4B rollouts.

**Part P.** Every hypothesis rests on reasoning only, and no proof from our model exists yet:
- C-0104, cap censoring: late finishers are exactly as valid as early ones.
- C-0120, late-finishing proofs are less often valid: support needs at least 15 points worse; falsified by an interval within ±8 points with a detectable effect of at most 15 points.
- C-0107, thinking caps raise yield (valid proofs per charged token): can hold even when late and early validity are equal.
- C-0121, validity falls with thinking length at matched proof length: new, associational.
- C-0105 (early route lock-in) versus C-0106 (constant per-step error hazard): the forking test is deferred, because variable remaining length mimics lock-in.
- C-0109, few problems with mixed outcomes: limits only two independent attempts from the unchanged model with a symmetric selector, and only for true, not grader-recorded, mixedness.
- Grading and accounting artifacts:
  - C-0110: grading or cost artifacts explain an apparent method gain;
  - C-0111: grader false accepts depend on proof length;
  - C-0119: grader false accepts are specific to individual proofs.

A fresh coupled-cap screen (16,000 then 48,000 tokens, 100 problems × 8 attempts) tests C-0104, C-0120, C-0107 and C-0109. It also compares continue, restart and first-finished-of-k policies with single attempts. An equal-validity result would kill only C-0120.

## Tried and dropped
- Graveyard: reduction menus, longer timeout replays, operator and witness arms, constraint compilation, zero-inflated success models, hint-adoption mixtures, provenance-gated hints, proof refutation gates, donor recombination, single-hole repair, numerical-root hints, and the infeasible resource ladder.
- This iteration dropped three things:
  - adjusting forks for mean remaining length, because a mean does not capture exposure;
  - comparing forks from late and early finishers, because lock-in need not change completion time;
  - mixedness agreement as a test of grading artifacts, because it misses omitted costs.

## Open questions and next step
- Part P: we don't know which mechanism matters. The next step is one pilot with a 10-problem dry run (at most 12 GPU-hours), a zero-GPU grader and rubric audit, and a zero-GPU planted-mechanism simulation that picks the primary endpoint.
- Part A: whether RESTART beats the strongest fully charged baseline mixture is still unknown.
- Infeasible, falsified and imprecise outcomes stay distinct.
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0120
    key_solution: null
    why: "C-0120 (late-finishing proofs are less often valid) is the one Part P mechanism the planned screen can decide by itself; an equal-validity result would rule out only C-0120, not early route lock-in or yield gains from thinking caps."
```

## Vote

The operator directive requires T07 to lock one executable pilot on fresh generation, with measured baselines and a 10-row dry run. Both candidates converge on the coupled-cap screen. The open design questions (primary endpoint, what the screen identifies, the fork repair) are all settled by zero-GPU simulation plus dry-run variance, which is S1 work. S4 is barred because no hypothesis is supported. The queue has room (20 slots), and this thread has nothing pending. Priority stays high because the screen yields the first Part P data from our own model.

```vote
next: S1
focus: [C-0102, C-0120, C-0104, C-0107, C-0109, C-0110, C-0121]
reason: "Design one fresh pilot for natural-language proofs (C-0102): a coupled-cap screen testing whether late-finishing proofs are less often valid (C-0120), plus yield and continue/restart/first-finished policies against single attempts, with a 10-problem dry run, a grader audit and a zero-GPU simulation to choose the primary endpoint."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The prefix-forking test cannot yet separate early route lock-in from constant per-step errors with variable remaining exposure; no fork experiment may be registered before a planted-mechanism simulation shows separation."
  - "The primary late-versus-early endpoint (R4, G or W) has no clustered power estimate; it must be chosen from dry-run and interim bootstrap MDEs."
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
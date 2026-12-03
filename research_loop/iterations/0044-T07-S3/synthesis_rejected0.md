# S3 synthesis for thread T07 (Part P): competing hypotheses for C-0102

## Summary

This synthesis merges two independent candidate answers and two blind reviews on C-0102. C-0102 is the open problem of whether a generation-side method can raise the accuracy of valid natural-language proofs per token on hard competition proofs. "Generation-side" means stopping, restarting, budgeting or training. The setting is the standard no-check one: nothing judges or verifies a proof at answer time.

The candidates proposed eight distinct mechanisms between them:
- three shared by both (early route lock-in, step-wise error accumulation, and grader or accounting artifacts);
- two from candidate A only (truncation censoring, and difficulty composition);
- three from candidate B only (thinking-budget waste, a two-moded capability floor, and wrong final answers).

All eight are reasoning only. The project has no record of its own generators (gpt-oss-120b, Qwen3-8B) writing natural-language proofs. Every stored proof result judged proofs written by other models.

Both candidates agree on the first measurement: a fresh, fully logged baseline panel of proofs, graded offline, read only after an evaluation audit. Candidate B makes it concrete. First comes a zero-GPU audit of how grader errors depend on proof length, on human-labelled Open Proof Corpus proofs. Then comes a screen of 8 attempts per problem. Several of B's inferential shortcuts were removed or narrowed after review. These include the claim that a falling completion hazard identifies budget waste, the "iff" restart criterion read as an accuracy guarantee, the closing of all accuracy-raising methods from a two-attempt bound, and the claim that early-prefix variance is unique to route lock-in. Confidence in any single hypothesis is low. Confidence that the first measurement is the right one is moderate.

### Terms used throughout
- **OPC**: the Open Proof Corpus, more than 5,000 LLM-written competition proofs with human validity judgments [FACT:arXiv:2506.21621]. The project's earlier proof-selection runs (PR-SEL) scored those judgments as binary labels [OBS:host/PROOF.md PR-SEL].
- **ProofBench / ProofGrader**: expert-graded proofs, and a 0–7 grader that uses reference solutions and marking schemes [FACT:arXiv:2510.13888].
- **IMO-ProofBench / IMO-GradingBench**: a proof-generation benchmark, and a set of 1,000 human gradings for calibrating graders [FACT:arXiv:2511.01846]. One candidate's "60 problems" for IMO-ProofBench is not in the abstract and still needs checking.
- **SKO**: the project's earlier with-check selector (a gpt-oss-120b reading of each proof, then a knockout). **GenSelect**: pairwise generative selection [FACT:arXiv:2511.13027]. Both are comparators only.
- **Notation.** Problem i, attempt j; thinking tokens T, submitted-proof length L, validity V or Y ∈ {0,1}, per-problem validity rate p_i. **ONE** is a single attempt. A **mixed problem** is one where some, but not all, sampled attempts are valid.
- **U** = 100·accuracy − 0.5·(thousands of tokens), with every incurred stage charged. Accuracy and tokens come first, and U is a secondary summary. Following a directive, cost is also reported as active parameters × tokens.

### Project evidence bearing on Part P (all recorded; none of it measures our generators writing natural-language proofs)

| Item | Content |
|---|---|
| OPC S1 (60 problems × 8 o4-mini proofs) | pass@1 26.8%, pass@8 53.3%, 28 of 60 problems mixed [OBS:host/PROOF.md PR-SEL] |
| OPC S2test (100 problems, cross-model pools of 2–12 proofs) | pass@1 48.7%, any-valid 68.0%, 41 of 100 mixed [OBS:host/PROOF.md PR-SEL] |
| gpt-oss-120b as an offline proof grader | 85.6% per-proof agreement with OPC humans at medium effort (about 1.0k output tokens per verdict); 80.0% and 78.1% at low effort [OBS:host/PROOF.md PR-SEL5, PR-SEL7] |
| SKO versus an independent second judge reading | +2.80 U [+0.64, +4.96] on 300 OPC problems. This is a with-check result that charges judging tokens only [OBS:host/PROOF.md PR-SEL6] |
| Lean, Goedel-Prover-V2-8B, 16k-token cap | 23–55% of samples truncated while thinking, at every statement degree [OBS:host/PROOF.md BLOCKER, NUMHINT] |
| E-0023 (multi-hole Lean obligation labelling) | The unit of error is an attempt's first false claim. 21 of 40 failing obligations sit downstream of an earlier false claim [OBS:E-0023] |

Both reviewers checked these numbers against host/PROOF.md and review/MERGED_PLAN.md.

---

## 1. Convergent (supported by both candidates; agreement is not evidence)

1. **C-0102 is open, and there is no project data on our generators writing natural-language proofs.** Every hypothesis is therefore reasoning, literature on other settings, or Lean analogy [OBS:host/PROOF.md] [INFER].

2. **Early route lock-in is a live mechanism.** Early in generation the model commits to a solution route that largely fixes whether the proof will be valid. Continuations from a shared prefix keep that route, while fresh attempts can choose another [SPEC].
   - **Merged model (candidate A's form, adopted by both reviewers).** Route Z ∈ {0,1} with P(Z=1) = π_i, and suffix success rates q_{i1} and q_{i0}. Take independent parent prefixes for a problem, with two or more suffixes sampled from each parent. Two siblings from the same parent then have covariance π_i(1−π_i)(q_{i1}−q_{i0})², averaged across parents. Given one fixed prefix, the covariance is zero. Fresh attempts have zero covariance given the problem [INFER].
   - **Candidate B's normalised version.** Divide by p_i(1−p_i) to get the share of within-problem validity variance that the prefix explains. B's speculative thresholds (at least 0.3 predicted; falsified if at most 0.1 with an upper bound below 0.2) now apply to this unbiased sibling-covariance estimator. They no longer apply to the naive per-prefix variance at m = 4, which is biased upward [SPEC] [INFER].
   - **Where to fork.** Prefixes are taken at fixed absolute thinking-token positions (for example 1k, 3k and 6k), not at a percentage of the eventual length. A percentage uses future information that a deployable policy could not see [INFER].
   - **Evidence.** In final-answer long chain-of-thought, a flawed first step costs large accuracy, and pruning weak first steps saves up to 70% of inference cost. That work selects first steps with a reward model, which is a check under our rules [FACT:arXiv:2506.22058]. The Lean first-false-claim cascade (E-0023) fits lock-in and accumulation equally well [OBS:E-0023]. There is no natural-language proof evidence.
   - **Prior:** medium (both candidates).

3. **Errors may accumulate step by step.** Each necessary step carries a roughly constant chance of a new unsupported inference, so validity decays with the number of steps and no early latent state decides it [SPEC].
   - **Merged model.** P(V=1 | i, M) = (1−ε_i)^M (candidate A) ≈ exp(−λ_i·L) (candidate B). The first material error J is geometric, so the per-step hazard is flat [INFER].
   - **Predictions after review.** log P(V=1) falls linearly with the number of necessary steps. That is log probability, not log-odds: the slope in log-odds is −λ/(1−e^{−λL}). The empirical first-error hazard per step is approximately flat. Shorter complete proofs win correctness-discordant pairs within a problem at a rate above 0.5, growing with the length gap [INFER].
   - **Raw token length is not the step count M.** S1 must define the annotation unit (a "necessary step" in the submitted argument) [INFER].
   - **Evidence.** Shorter thinking chains are more often correct on final-answer tasks [FACT:arXiv:2505.17813]. On MathConstruct, which is computation rather than proof, the shorter attempt is right in 0.661 of discordant pairs [OBS:C-0054].
   - **Prior:** medium. Candidate B adds that proof graders punish missing justification, which can make short proofs less valid.

4. **Grader or evaluation artifacts may manufacture apparent gains.** This is the "boring" hypothesis both candidates include. Fresh proofs have no human labels, so accuracy comes from an offline grader whose errors may depend on length or style.
   - **Candidate A's accounting term.** ΔŨ = ΔU + 100(B_a − B_b) + 0.5(m_a − m_b), where B_a is the grader bias on arm a and m_a is the omitted mean cost in thousands of tokens [INFER].
   - **Candidate B's length-stratified term, corrected after review.** In stratum ℓ, measured accuracy is s_ℓ·a_ℓ + f_ℓ·(1−a_ℓ), with sensitivity s, false-accept rate f and true accuracy a. A method that shifts the length mix by Δπ_ℓ gains a spurious Σ_ℓ Δπ_ℓ[f_ℓ + (s_ℓ−f_ℓ)a_ℓ − a_ℓ]. The last term subtracts the genuine change in true accuracy [INFER].
   - **Evidence.** Evaluation defects carried much of the computation-side signal earlier in the project [OBS:C-0005, C-0006]. Proof-evaluation work separates proof validity from answer correctness and studies grader error [FACT:arXiv:2506.21621] [FACT:arXiv:2510.13888]. The gpt-oss-120b grader agrees with OPC humans on about 79–86% of proofs [OBS:host/PROOF.md].
   - **Prior:** medium (A) to medium-high (B).

5. **The first measurement is a fresh, fully logged baseline panel, graded offline, interpreted only after an evaluation audit.**
   - **What to log.** Complete outputs; tokens for every stage; log-probabilities where available; finish reasons; truncation; retries; lineage; failure kinds.
   - **Missing fields.** An unavailable trace field is missing evidence, not zero (candidate A).
   - **Separate costs.** Human grading and offline-grader tokens are reported separately from deployment cost, but stay in the research account [INFER].
   - **No feedback to the generator.** Grading stays offline, and judged selection is never a headline result.

6. **Power must be computed before any paired comparison.** Use MDE_U ≈ 2.80·s_D/√n, with n the number of independent problem clusters and a paired, problem-clustered bootstrap. Repeated continuations do not add independent problems [INFER].

## 2. Divergent (one candidate only, survived review)

**A1 — truncation censors otherwise valid completions (candidate A).** The generator could finish a valid proof, but the output cap stops it first.
- **Pure censoring model.** A_i(b) = p_i·F_i(b), where F_i(b) = P(T ≤ b | i) and validity V is independent of the natural completion length T given the problem. Raising the cap on identical trajectories must therefore give an accuracy gain equal to p_i × (completions recovered), with validity among completions unchanged [INFER].
- **Falsified if** completions rise but validity does not rise by the predicted amount, or if completed-proof validity varies systematically with completion length within problems.
- **Ancestor.** A reviewer noted that this is the natural-language analogue of C-0028, the open question of whether the proof generation cap censors useful completions. The new claim is linked to it.
- **Evidence.** C-0040 (91 of 360 Goedel G1 attempts at N ≥ 10⁴ were generation-truncated) is a Lean neighbour, not natural-language evidence [OBS:C-0040].
- **Prior:** medium.

**A2 — difficulty composition (candidate A, "boring").** Harder problems produce both longer attempts and lower validity. Any pooled length association can then be zero within every problem.
- **Model.** Given the problem, validity Y is independent of cost K: Y ⊥ K | i. Then Cov(Y, K) = Cov_i(p_i, μ_i).
- **Unique prediction.** Among correctness-discordant pairs within a problem, the tie-adjusted rate at which the shorter attempt is the valid one is exactly 1/2 [INFER].
- **Evidence.** C-0054 rejects difficulty-only on MathConstruct computation, which says nothing about proofs [OBS:C-0054].
- **Prior:** medium.

**B1 — thinking-budget waste (candidate B).** Valid proofs come mostly from attempts that find a route early. Attempts that keep thinking mostly loop, hit the cap or emit no proof.
- **What survived review.** The policy criterion survives, but only as a yield statement: cap-and-restart at budget b produces more valid proofs per token than uncapped attempts iff P(V=1, T ≤ b)/E[min(T, b)] > P(V=1)/E[T] [INFER].
- **What does not follow yet.** Whether this raises the accuracy of the submitted proof depends on a submission policy that S1 must fix, together with a finite-budget derivation. Examples are "submit the first proof completed within b" and "on budget exhaustion, submit the last proof or none" [INFER].
- **Prediction narrowed after review.** Within a problem, validity among proofs completed late in thinking is lower than among those completed early. B's extra thresholds (at least 80% of valid proofs before the median thinking length; at least 20% truncation) are kept only as labelled screening heuristics [SPEC].
- **Evidence.** In Lean, 23–55% truncation [OBS:host/PROOF.md]. An unaudited fresh Euler RESTART run gave +2.65 accuracy points [+1.57, +3.82] for +3.75k tokens over ONE [OBS:host/rloop/review/MERGED_PLAN.md]. short-m@k works on final-answer tasks using a majority vote, which has no meaning for proofs [FACT:arXiv:2505.17813].
- **Prior:** medium-high (B's rating).

**B2 — a two-moded capability floor (candidate B, "boring").** Per-problem validity rates p_i pile up near 0 and 1, so reallocating attempts drawn from the baseline distribution cannot buy accuracy.
- **Model (C-0046 form).** Any K = 2 stopping or selection policy with within-pair accuracy r gains at most 100·E[p(1−p)]·(2r−1) accuracy points over ONE before cost [INFER].
- **Prediction.** On a k = 8 screen, E[p(1−p)] ≤ 0.04 and fewer than about 20% of problems are mixed. The beta-binomial fit has both shape parameters below 0.3 [SPEC thresholds].
- **Falsified by** E[p(1−p)] ≥ 0.08 with a lower bound above 0.04.
- **Scope narrowed after review.** The bound covers reallocation, stopping and selection among attempts from a fixed generation distribution. It does not bound training, changed budgets or changed conditional generation. A problem with no successes in 8 samples is not a problem with zero underlying success probability [INFER].
- **Evidence.** Against it, for strong generators: o4-mini had 28 of 60 mixed problems on OPC S1 [OBS:host/PROOF.md]. Lean analogue: 0 of 116 nonzero-count G2 statements [OBS:C-0002]. Unknown for our generators.
- **Prior:** medium for Qwen3-8B at IMO level; low for gpt-oss-120b at OPC level.

**B3 — wrong final answers dominate invalidity (candidate B).** On problems with a determinate claim ("find all n"), most invalid proofs fail because the stated answer is wrong.
- **Model.** V = A·J, with answer correctness A and justification validity J given a correct answer.
- **Prediction.** P(A=0 | V=0) ≥ 0.5. Attempts whose answer is in the plurality are valid at least 20 points more often. P(J=1 | A=1) ≥ 0.7 [SPEC thresholds].
- **Falsified by** P(A=0 | V=0) < 0.3.
- **Evidence.** Against: OPC reports a substantial gap between final-answer accuracy and proof validity [FACT:arXiv:2506.21621]. Extracting answers counts as labelling, so Claude does it.
- **Prior:** low to medium.

**Other surviving single-candidate content:**
- **Candidate A's annotation rule.** An abandoned mistake that the proof later corrects differs from an unsupported step the submitted proof still relies on. Only the second makes the proof invalid.
- **Candidate A's outcome rule.** Infeasible, falsified and imprecise outcomes are kept apart, and none of them establishes permanent incapability.
- **Candidate B's restart bound.** Restarting at prefix t₀ gains at most 100·E[(p_i − q)₊] − 0.5·t₀/1000 per restart [INFER].
- **Candidate B's thinking-versus-proof-length distinction.** Hazard against thinking tokens is a stopping signal. Length of the submitted proof is a different quantity.
- **Candidate B's literature scan.** It found no work measuring restarting or stopping by first-error position for natural-language proofs. This is a search result, not proof of a gap.
- **Parking-lot link (candidate B).** If error accumulation holds, a reward for concise valid proofs overlaps with thread T06's shortness reward and should share its definition.

## 3. Conflicts (not resolved here)

| # | Conflict | Cheapest resolving action | Cost |
|---|---|---|---|
| 1 | **What the first measurement is.** Candidate A: a joint audit of completion status, first material defect and validity, with blinded human or Claude adjudication of first-error locations. A names no generator, problem set, k or n. Candidate B: a CPU grader audit (M1), then a k = 8 screen (M2) using first-error locations found by the grader. | A 10-row end-to-end dry run (already required by process rule 4). It measures GPU-seconds per attempt, the truncation rate at the default cap, and the agreement between two annotators on first-error position for about 10 invalid proofs. If agreement is poor, neither version can read hazard shapes. | under 1 GPU-hour, plus about 2 hours of annotation |
| 2 | **Whether numerical thresholds and cost can be stated now.** A: no detectable effect can be justified yet. B: thresholds for every hypothesis, plus a speculative 4–8 GPU-hours for about 800 attempts. | The same dry run, plus a bootstrap of the paired difference s_D on its rows, to compute MDE and E[p(1−p)] precision before locking. | included in the dry run |
| 3 | **Priors.** Grader artifact: medium (A) or medium-high (B). Truncation (A, medium) versus budget waste (B, medium-high) make opposite predictions about late completions. | M1 for the grader. A within-problem plot of validity against completion thinking-length from M2 for truncation versus budget waste. | M1: 0 GPU, a few CPU-hours. Second readout: no extra GPU on M2 |
| 4 | **The pooled pair rate.** Difficulty composition predicts exactly 1/2 for "shorter is valid" within problems. Error accumulation predicts above 0.5. | M2's within-problem discordant-pair rate on adjudicated labels. Its power is unknown until the dry run. | included in M2 |

**Reviewer conflict (documented, not resolved by argument).** One reviewer preferred B and found no fatal flaws. The other preferred A and called three of B's inferences fatal: the restart criterion, the floor's scope, and prefix-variance exclusivity. This synthesis keeps B's hypotheses and drops or narrows exactly those three inferences (section 4). Each reviewer's other points are applied as fixes.

## 4. Dropped or corrected

| Item | Source | Reason (from review) |
|---|---|---|
| "A decreasing valid-completion hazard against thinking tokens is unique to budget waste" | B | Not unique. Any mixture of fast- and slow-finishing attempts (route lock-in, or pooling across problems) gives a decreasing aggregate hazard. Both reviewers. |
| Cap-and-restart "beats ONE at equal tokens iff …" read as an accuracy result | B | It compares valid-output yield per token, not submitted-proof accuracy. It needs a submission policy and a finite-budget derivation. One reviewer called it fatal. Kept as a yield criterion only. |
| "Accuracy-raising methods are closed" when E[p(1−p)] is small | B | The two-attempt bound does not cover training or changed generation distributions. One reviewer called it fatal. Narrowed to fixed-distribution reallocation. |
| "No other hypothesis predicts large early prefix-explained variance"; naive η² at m = 4 | B (and A's table cells saying "no excess dependence" for rivals) | Inherited irreversible errors under local accumulation also produce sibling dependence. The naive estimator is biased upward by binomial noise. Replaced by sibling covariance across independent parents, and rival cells set to "unrestricted". One reviewer called it fatal. |
| First-error median thresholds (F/L > 0.35 predicted, < 0.2 falsifies) | B | They contradict B's own model. Under exp(−λL) the median is about 0.36 at validity 0.3 and about 0.26 at validity 0.1. Replaced by a test of hazard flatness. Both reviewers. |
| "Log-odds fall linearly with length" | B | Wrong scale; log probability is linear. Corrected. |
| Grader-artifact formula without subtracting the true composition change | B | It would count genuine validity changes as artifacts. Corrected. |
| "Reject constant hazard if first errors show strong early concentration" | A | A constant hazard already concentrates first errors early (geometric). Replaced by hazard flatness. |
| "Binary graders leave most of the best-of-n gap unclosed compared with rubric graders" | B | Overstated. A reviewer's reading of arXiv:2510.13888 reports best-of-16 selection scores of 4.14/7 for ProofGrader, 2.48 for a naive binary judge and 4.62 for the human oracle. This synthesis has not re-checked those numbers. |
| "Prefix at 10% of the attempt's tokens" | B | It uses future information. Replaced by absolute thinking-token positions. |
| Citations of the agent's temporary workspace path as evidence | A | Not a project record. Replaced by host/PROOF.md, which holds no natural-language generation runs for our models. |

No fabricated citations were found. No item duplicates the graveyard. G-0010 to G-0012, the Lean single-hole, NUMHINT and resource-ladder ideas, are not revived.

## 5. Ranked shortlist

**Hypotheses, by decision value per unit cost:**
1. **C-0109, grader and accounting artifact.** Rule 14 requires it before any gain is attributed, and it can be tested at zero GPU (M1). A reviewer computed that the M1 falsifier is just feasible: about 230 invalid proofs per tercile, 95% half-width about ±6–7 points.
2. **C-0108, two-moded capability floor.** It decides whether fixed-distribution restart, stopping and selection policies can buy any accuracy, and M2a reads it directly.
3. **C-0103, truncation censoring, versus C-0106, budget waste.** They make opposite predictions about the validity of late completions within a problem. One M2 run at a generous cap reads both, with no extra GPU. (Synthesizer's note: lower caps can be read off the same trajectories by truncating them.)
4. **C-0105, error accumulation.** M2c tests it, but it needs an operational step definition and reliable first-error adjudication.
5. **C-0104, route lock-in.** It needs M3 prefix forks, which cost about m times M2. Run them only if C-0108 is rejected.
6. **C-0107, difficulty composition.** It is the null for C-0105 and is read from the same M2 discordant pairs.
7. **C-0110, answer channel.** The prior is low because the OPC answer–validity gap counts against it. It is read cheaply on answer-type problems.

**Measurements, in order:**
- **M1 (0 GPU).** On human-labelled OPC proofs with stored gpt-oss-120b verdicts, compute false-accept and false-reject rates by within-problem length tercile. Add the answer-channel split.
- **Dry run (under 1 GPU-hour).** 10 rows end to end, plus first-error annotation agreement.
- **M2.** gpt-oss-120b, k = 8 fully logged attempts on about 100 hard problems from OPC plus IMO-ProofBench basic. Read off E[p(1−p)], the within-problem validity of completions against thinking length, truncation, length slopes and adjudicated first-error positions.
  - A Claude-adjudicated subsample of M2 proofs bounds how well M1 transfers to our generators' proof style.
  - OPC problems may be contaminated by training data, so IMO-ProofBench is reported separately.
- **M3 (conditional).** Sibling covariance at absolute prefixes.

**Highest discriminative power per GPU-hour:** M2, read through M1. It separates the capability floor from all other hypotheses, separates censoring from {budget waste, route lock-in}, and gives a first look at error accumulation and the answer channel.

## 6. Knowledge updates

```claims-jsonl
{"op":"add","id":"C-0103","kind":"hypothesis","title":"Generation cap censors valid natural-language proofs","statement":"In the standard no-check setting, part of the invalid-proof rate of our generators on hard natural-language proof problems is caused by the output cap interrupting attempts that would have completed a valid proof, with validity of a naturally completed proof independent of its completion length given the problem, so accuracy at cap b equals p_i times the probability of completing by b.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"pure censoring model A_i(b)=p_i*F_i(b)"}],"parents":["C-0102","C-0028"],"predictions":["On the same fully logged trajectories, the accuracy gain from raising the cap from b1 to b2 equals p_i times the fraction of attempts newly completed between b1 and b2, within the paired problem-clustered bootstrap interval.","Within problems, offline-adjudicated validity among completed proofs does not vary with completion thinking length."],"falsified_by":"Completions recovered by a larger cap have markedly lower adjudicated validity than early completions of the same problems (interval excluding equality), or the accuracy gain falls short of the censoring prediction beyond its interval.","source":"A"}
{"op":"add","id":"C-0104","kind":"hypothesis","title":"Early route lock-in in proof generation","statement":"In natural-language proof generation without any check, an early latent route choice largely fixes validity, so continuations sampled from the same early prefix share outcomes: across independent parent prefixes of a problem, the covariance of two sibling continuations equals pi_i(1-pi_i)(q_i1-q_i0)^2, while fresh attempts are uncorrelated given the problem.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2506.22058"}],"parents":["C-0102"],"predictions":["With independent parent prefixes cut at fixed thinking-token positions (e.g. 1k, 3k, 6k) and at least two suffixes per parent, the unbiased sibling-covariance estimate divided by p_i(1-p_i) is at least 0.3 at the earliest position and does not rise at later positions (speculative threshold)."],"falsified_by":"The normalised sibling-covariance estimate at the earliest prefix position is at most 0.1 with a problem-clustered bootstrap upper bound below 0.2; a large value alone does not confirm lock-in because inherited local errors can also produce it.","source":"both"}
{"op":"add","id":"C-0105","kind":"hypothesis","title":"Step-wise error accumulation in proofs","statement":"In natural-language proofs from our generators, each necessary inference step in the submitted argument carries a roughly constant, independent chance of a new unsupported claim, so the probability that a completed proof is valid decays as (1-epsilon_i)^M in the number M of necessary steps, with no early latent state deciding validity.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"constant-hazard survival model"}],"parents":["C-0102"],"predictions":["Within problems, the log of the adjudicated validity rate of completed proofs falls linearly with the annotated necessary-step count.","The empirical first-error hazard per necessary step, from adjudicated first-error locations, is approximately flat.","Among correctness-discordant completed pairs within a problem, the shorter proof is the valid one at a tie-adjusted rate above 0.5 that grows with the step-count gap."],"falsified_by":"The adjudicated first-error hazard per step departs systematically from flat (interval excluding a constant), or the within-problem slope of log validity against step count is non-negative with its interval excluding the predicted magnitude.","source":"both"}
{"op":"add","id":"C-0106","kind":"hypothesis","title":"Thinking-budget waste in proof attempts","statement":"For our long-thinking generators on hard natural-language proofs, valid proofs come mostly from attempts that settle a route early, while attempts that keep thinking mostly loop, truncate or emit no proof, so within a problem the validity of proofs completed late in thinking is lower than that of early completions and capping with restart raises valid proofs produced per token.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2505.17813"}],"parents":["C-0102"],"predictions":["Within problems, adjudicated validity of proofs completed after the median thinking length is lower than of those completed before it, with a problem-clustered interval excluding zero.","There is a cap b with P(V=1, T<=b)/E[min(T,b)] > P(V=1)/E[T]; whether this raises submitted-proof accuracy must be derived under a submission policy fixed in S1."],"falsified_by":"Within-problem validity of completed proofs is flat or increasing in completion thinking length; a decreasing pooled hazard alone does not support the hypothesis because mixtures of fast and slow attempts produce it.","source":"B"}
{"op":"add","id":"C-0107","kind":"hypothesis","title":"Difficulty composition explains length-validity association","statement":"Any pooled association between proof length or thinking tokens and validity for our generators is due to harder problems producing both longer attempts and lower validity, with validity independent of cost given the problem, so attempt-level length carries no within-problem information.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"Cov(Y,K)=Cov_i(p_i,mu_i) under Y independent of K given i"}],"parents":["C-0102"],"predictions":["Among correctness-discordant attempt pairs within a problem, the tie-adjusted rate at which the shorter attempt is the valid one equals 0.5 while the pooled association is non-zero."],"falsified_by":"A within-problem shorter-is-valid rate that differs from 0.5 by more than a margin registered in S1, after grader errors and execution differences are addressed.","source":"A"}
{"op":"add","id":"C-0108","kind":"hypothesis","title":"Two-moded proof capability floor","statement":"On hard natural-language proof sets, the per-problem validity rate p_i of our baseline generator piles up near 0 and 1, so any reallocation, stopping or selection policy over attempts drawn from the fixed baseline distribution gains at most 100*E[p(1-p)]*(2r-1) accuracy points over one attempt; this does not bound training or changed generation distributions.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"C-0046 bound"}],"parents":["C-0102"],"predictions":["On a fresh k=8 screen of about 100 problems, the estimated E[p(1-p)] is at most 0.04, fewer than about 20% of problems are mixed, and a beta-binomial fit has both shape parameters below 0.3 (speculative thresholds)."],"falsified_by":"Estimated E[p(1-p)] is at least 0.08 with a problem-clustered bootstrap lower bound above 0.04.","source":"B"}
{"op":"add","id":"C-0109","kind":"hypothesis","title":"Offline grader and cost-accounting artifacts in proofs","statement":"Apparent Part P gains can be manufactured by an offline proof grader whose false-accept rate depends on proof length or style, or by omitted costs, so the measured utility contrast equals the true contrast plus 100 times the arms' grader-bias difference plus 0.5 times their omitted-cost difference in thousands of tokens.","status":"hypothesized","evidence":[{"type":"citation","ref":"arXiv:2510.13888"},{"type":"citation","ref":"arXiv:2506.21621"}],"parents":["C-0102"],"predictions":["On human-labelled Open Proof Corpus proofs with stored gpt-oss-120b verdicts, the grader's false-accept rate among invalid proofs differs by at least 10 points between the shortest and longest within-problem length terciles."],"falsified_by":"The false-accept difference between the shortest and longest length terciles is under 5 points with a 95% interval inside plus or minus 8 points, and a Claude-adjudicated subsample of fresh generator proofs shows no length-dependent grader error.","source":"both"}
{"op":"add","id":"C-0110","kind":"hypothesis","title":"Wrong final answers dominate proof invalidity","statement":"On proof problems with a determinate answer, most invalid proofs from our generators fail because the stated answer is wrong rather than because a correct answer is poorly justified, so validity factors as answer correctness times justification validity given a correct answer.","status":"hypothesized","evidence":[{"type":"reasoning","ref":"V = A*J decomposition"}],"parents":["C-0102"],"predictions":["On answer-type problems, at least half of invalid proofs state a wrong answer, and attempts whose answer is in the plurality of the k attempts are valid at least 20 points more often (speculative thresholds)."],"falsified_by":"Fewer than 30% of invalid proofs on answer-type problems state a wrong answer.","source":"B"}
{"op":"update","id":"C-0102","status":"open","notes":"Iteration 44 S3: eight candidate mechanisms C-0103 to C-0110 added (all reasoning only). First measurements: a zero-GPU length-stratified grader audit on OPC, a 10-row dry run, then a fully logged k=8 gpt-oss-120b screen graded offline."}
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
arXiv:2506.21621,"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs","LLM-written competition proofs with human validity judgments","Human judgments are ground truth for the proofs in the corpus","Not a method; separates final-answer accuracy from proof validity","Dataset/study paper; checked by both reviewers","Labels do not transfer to proofs from new generators","Source of human-labelled proofs for the zero-GPU grader audit (C-0109) and of problems for the capability screen"
arXiv:2510.13888,"Reliable Fine-Grained Evaluation of Natural Language Math Proofs","Expert-graded proofs (ProofBench) and a 0-7 grader (ProofGrader)","Reference solutions and marking schemes are available","Rubric-based grading improves proof evaluation and best-of-n selection","Benchmark plus evaluator paper; checked by both reviewers","Evaluator performance on its benchmark does not make its judgments ground truth on our generator","Offline grader candidate; with-check selection is a comparator only"
arXiv:2511.01846,"Towards Robust Mathematical Reasoning","IMO-ProofBench (generation) and IMO-GradingBench (1,000 human gradings)","Human gradings calibrate automatic graders","Not a generation method; benchmark for proofs and grading","Benchmark paper; abstract checked","Problem count of IMO-ProofBench not confirmed from the abstract","Possibly less contaminated problem pool for the screen; grader calibration set"
arXiv:2511.13027,"Scaling Generative Verifiers For Natural Language Mathematical Proof Verification And Selection","Proof verification and pairwise selection (GenSelect)","A model judges candidate proofs","Generative verification and selection improve proof accuracy","Method paper; existence checked","Is a check at answer time","With-check comparator only under the charter"
arXiv:2506.22058,"Lost at the Beginning of Reasoning","Long chain-of-thought on final-answer math","First reasoning step quality largely decides outcome; a reward model scores first steps","Pruning weak first steps saves up to 70% inference cost","Method paper; existence checked","Uses a reward model (a check); final-answer tasks, not proofs","Closest work to early route lock-in (C-0104)"
```

---

```brief
**What changed.** Part P's proof-generation problem (C-0102) now has eight concrete candidate explanations instead of none. Only one model proposed three of them, and the other model proposed two. All rest on reasoning only, because we have never measured our own models writing natural-language proofs.

**Question.** Where might a method that only changes generation (stopping, restarting, budgeting or training, with no checking of answers) find slack in valid proofs per token, and is there any slack at all?

**Result.** The mechanisms are:
- the output cap cutting off valid proofs;
- early route lock-in;
- errors accumulating step by step;
- wasted long thinking;
- difficulty differences between problems;
- problems being almost always or almost never solved (a capability floor);
- grader or cost-accounting artifacts;
- wrong final answers.

**Why we think so.** Reasoning only. It is backed by verified papers on other settings and by recorded results from proofs written by other models: o4-mini had 28 of 60 problems mixed between valid and invalid attempts.

**What would prove it wrong.** Some examples:
- If the grader's false-accept rate does not differ by proof length, the artifact explanation fails.
- If per-problem validity rates are not concentrated near 0 and 1, the capability floor fails.
- If late-finishing proofs are as valid as early ones, wasted thinking fails.

**Disagreements.** Both models want an evaluation audit first. One wants carefully annotated first-error locations. The other wants a concrete 8-attempt screen with fixed thresholds. Both reviewers rejected several of the second model's shortcut inferences.

**Next.** First, a CPU-only check of grader error by proof length (no GPU). Then a 10-row dry run (under 1 GPU-hour). Then 8 logged attempts per problem on about 100 problems (cost unknown; a guess is 4–8 GPU-hours).
```

~~~research-md
# LLM math computation and proofs without a checker — research overview

## Problem
The project looks for methods that keep or raise accuracy while cutting tokens on LLM mathematics. It has three parts:
- **A**, answer-time generation, stopping and selection;
- **B**, reinforcement-learning training;
- **P**, hard natural-language proofs.

The standard setting has no check. The method sees only the problem, its attempts and their traces. No external checker, self-written test or model judging candidates is used at answer time. Methods are compared with measured baselines on accuracy and fully charged tokens. Utility (100 × accuracy − 0.5 × thousands of tokens) and a model-size cost (active parameters × tokens) are secondary summaries.

## What is established
- **C-0042 (recorded hindsight opportunity), tested by an audited experiment (E-0035, stored-attempt hindsight analysis).** Perfect hindsight selection over two or three stored attempts would beat fixed baselines by more than 2.0 utility units on Euler, OR and MathConstruct. This does not show that any implementable policy achieves it.
- **C-0054 (shorter attempt tends to be right on MathConstruct), tested by an audited experiment (E-0040, stored trace comparison).** The shorter attempt is the correct one in 0.661 of discordant pairs (interval 0.545–0.770, against chance 0.5). The result was imprecise on Euler and OR.
- **C-0058 (token gate plus shorter-attempt selection), tested by an audited experiment (E-0047).** On MathConstruct it gained +1.87 accuracy points for +1.88k tokens over a single attempt. It brought no improvement on Euler or OR.
- **C-0031 (corrected hint-prompting comparison on OR), tested by an audited experiment (E-0026).** It found no utility advantage over the two-attempt agreement baseline.
- **Lean proofs.** Stored Goedel-Prover runs solved 17 of 120 G1 and 0 of 116 G2 test statements (C-0002).
- **Verified papers** supply the training baseline (TTRL, majority-vote reward) and human-labelled proof sets with grader benchmarks (Open Proof Corpus, ProofBench, IMO-GradingBench). These are external, not project results.

## Current hypotheses
**Part P (thread T07; all hypothesized, reasoning only).** We have never measured our own generators (gpt-oss-120b, Qwen3-8B) writing natural-language proofs. Eight mechanisms compete:
- C-0103: the output cap cuts off proofs that would have been valid.
- C-0104: an early route choice locks in success or failure.
- C-0105: errors accumulate step by step.
- C-0106: long thinking is wasted, so capping and restarting yields more valid proofs per token.
- C-0107: difficulty differences between problems alone create length–validity associations.
- C-0108: per-problem validity is near 0 or 1, leaving no room for policies that reallocate attempts.
- C-0109: the offline grader or cost accounting manufactures gains.
- C-0110: wrong final answers cause most invalid proofs.

The planned tests are a grader-error audit by proof length (no GPU), a 10-row dry run, and then a logged screen of 8 attempts per problem on about 100 problems. Prefix-forking tests for route lock-in follow only if the capability floor is rejected.

**Part A.**
- Thread T05 (C-0100): does restarting, or a successor of it, beat measured baselines on the accuracy–tokens frontier?
- Thread T02 (C-0060): does the shorter-attempt selector limit Euler gains?
- Thread T04 (C-0050): are stored provenance records censored?
- Paused thread T03 (C-0053, a confident shortcut mode, with rival explanations C-0083 to C-0094): reasoning only.

**Part B.**
- C-0070 and C-0101 ask whether label-free RL can cut tokens at stable accuracy, against the untrained model, gold-answer RL, length RL and majority-vote RL.
- Hypotheses C-0071 to C-0078 and C-0081 are untested by any training run.

## Tried and dropped
The graveyard holds, each with conditions for revival:
- reduction menus;
- longer timeout replays;
- operator and witness arms;
- constraint compilation;
- zero-inflated failure models;
- hint-adoption mixtures;
- provenance-gated hint prompting (imprecise, not falsified);
- Lean refutation gates;
- donor-lemma recombination;
- single-hole repair;
- numeric-root hints;
- the infeasible Lean resource ladder.

The self-written checker (E-0045) lost to hint prompting by 10.6 accuracy points at equal tokens. It is a with-check method in any case.

## Open questions and next step
**Part P.** We don't know yet whether our generators produce enough problems with mixed valid and invalid attempts for any generation policy to matter.
- **Cheapest checks:** the grader audit (CPU only), then the dry run (under 1 GPU-hour).
- **Then:** the 8-attempt screen. Its cost is not measured yet; a guess is 4–8 GPU-hours.

Three experiments in other threads are running (E-0050, E-0051, E-0052).
~~~

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0108
    key_solution: null
    why: "Whether our generator's per-problem proof validity is concentrated near 0 and 1 decides whether any restart, stopping or selection policy for proofs can raise accuracy at all; the grader audit for C-0109 must be read first."
```
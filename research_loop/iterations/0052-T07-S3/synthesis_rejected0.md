I've read all the inputs. I'm now writing the merged synthesis, which is the final answer.

# Iteration 52, S3 synthesis, thread T07 (Part P): competing hypotheses for a no-check saving on hard natural-language proofs

## Summary

Thread T07 owns problem C-0102. The question is whether a method that only changes how gpt-oss-120b generates (no answer-time check or judging of any kind) can produce more valid hard natural-language proofs per token, with validity measured offline.

**Where the candidates agree.** Both independent candidates rebuilt the same six competing mechanisms:
- cap censoring;
- early route lock-in;
- constant-hazard local errors;
- unproductive long thinking;
- few mixed problems;
- grading or accounting artifacts.

Both pick the same best next measurement: a fresh, fully logged 8-attempt screen in which attempts truncated at a first token cap are continued on the same trajectory to a second cap. Offline grading is audited before any interpretation.

**Where they part.** They disagree on three things:
- whether a prefix-forking experiment can currently separate route lock-in from constant-hazard errors;
- which late-versus-early endpoint should be primary;
- how to measure mixedness.

**What the reviews killed.** The reviews found three fatal flaws in candidate A:
- the exposure adjustment of its fork test;
- its "origin swap" predictions;
- its falsifier for the artifact hypothesis.

As a result, the proposed new claim C-0121 is dropped and no claim changes status. No experiment has run for this thread. Every hypothesis rests on reasoning or on papers about other task types, so confidence in any of them is low.

**Terms used throughout:**
- **p_i**: the probability that one fresh attempt on problem i yields a valid proof.
- **Mixedness**: p_i(1−p_i). Q is its average over problems; Q′ is the same average computed from grader labels ("recorded mixedness").
- **Coupled caps**: attempts run to b1 = 16k generated tokens, and attempts truncated there are continued from their exact token IDs to b2 = 48k. These caps are design candidates, not validated settings.
- **Early completions** finish by b1; **late completions** finish between b1 and b2.
- **Token channels**: thinking tokens (H), total generated tokens, submitted-proof tokens, and annotated inference steps (M) are kept distinct. They are different exposure units.

---

## 1. Convergent (both candidates; agreement is not evidence)

1. **No target-generator data exists.** Our generator has produced no natural-language proof outcomes, so no mechanism is supported. All priors rest on reasoning, on final-answer-task papers, or on the Lean track. [OBS:knowledge/claims.jsonl C-0102] [OBS:prev/decision.yaml]

2. **Cap censoring (C-0104).** Under pure censoring, the completion position T and validity V are independent given the problem. Accuracy at cap b is then A_i(b) = p_i·F_i(b), with F_i(b) = P(T ≤ b). The model predicts that late completions are exactly as valid as early ones. [INFER]
   - **Evidence against independence.** On final-answer tasks, shorter chains for the same question are more often correct [FACT:arXiv:2505.17813]. That is a different task type, and it shows an association, not a cause.
   - **Prior.** Medium (B) or medium-low (A).
   - **Solution space if true.** Budget allocation over the completion-time distribution.

3. **Early route lock-in (C-0105).** A latent route Z is fixed early. Suffix validity is q_i1 after route 1 and q_i0 after route 0. Two continuations from the same prefix then have covariance π_i(1−π_i)(q_i1−q_i0)², where π_i is the probability of route 1. [INFER]
   - **Raw covariance is not diagnostic.** Constant per-step errors with variable remaining length also produce positive sibling covariance. [INFER]
   - **Indirect evidence.** On long chain-of-thought final-answer tasks, the first reasoning step strongly affects the final answer, and pruning weak first steps with a reward model cut cost by up to 70% without loss of accuracy [FACT:arXiv:2506.22058]. That pruning uses a check, and the task type differs.
   - **Solution space if true.** Generation control before the route is committed, with no judging of candidates.

4. **Constant-hazard local errors (C-0106).** Each necessary inference step adds a false claim with probability ε_i, and a false claim makes the proof invalid. Validity is then (1−ε_i)^M = exp(−λ_i·M), where M counts annotated steps (not tokens). [INFER]
   - **Lean evidence.** The Lean track found that the unit of error is an attempt's first false claim and that false steps cascade. This fits both lock-in and constant hazard, and comes from another model in a formal setting. [OBS:CHARTER.md §6, E-0023]
   - **Prior.** Medium (A) or low-to-medium (B).

5. **A thinking-length mechanism, separate from censoring and from submitted-proof length.** Both candidates propose that validity falls as an attempt thinks longer, independently of how long the submitted proof is. A calls this H2 and B calls it the "unproductive thinking tail". [SPEC]
   - **Evidence.** The only support is the final-answer association in arXiv:2505.17813 [FACT:arXiv:2505.17813].
   - **Identification.** Neither candidate has an identified test for it (see Conflicts and Dropped).
   - **Solution space if true.** Thinking-budget capping or restarting, with the restart's tokens charged. A notes that this is the proof-side analogue of thread T05's RESTART for Part A.

6. **Two-attempt ceiling (C-0109).** Suppose two attempts are drawn independently from the unchanged generator, and a no-check rule keeps the valid member of a discordant pair with symmetric accuracy r. The accuracy gain over one attempt is then 100·Q·(2r−1) points, and the utility gain is ΔU = 100·Q·(2r−1) − 0.5·E[extra ktok]. [INFER]
   - **What the bound implies.** Q ≤ 0.04 caps even a perfect selector at 4 accuracy points before cost. Reviewer B checked the algebra: p² + 2p(1−p)r − p = p(1−p)(2r−1).
   - **Evidence against low mixedness.** 28 of 60 Open Proof Corpus (OPC) problems were mixed for o4-mini. The attempt count is unknown, and it is a different generator. [OBS:knowledge/claims.jsonl C-0109]
   - **Prior.** Low to medium.

7. **Artifacts are a high-prior threat (C-0110).** The stored gpt-oss-120b proof grader agrees with human labels 85.6% of the time at medium effort, about 79% at low effort. These figures are ledger-reported; the underlying rows are not in this bundle. [OBS:knowledge/claims.jsonl C-0111]
   - **Literature context.** OPC reports 90.8% judgment accuracy for GPT-5 using a majority vote over five evaluations, versus 89.3% for a single evaluation, on 292 test proofs. [FACT:arXiv:2506.21621]
   - **Project history.** Evaluation defects carried much of the apparent signal in the computation track. [OBS:CHARTER.md §6]

8. **Best next measurement.** Both pick a fresh coupled-cap screen with complete token logging and audited offline grading. Prefix forking stays gated behind the screen.

9. **Discipline.** The screen is pilot tier and promotes no claims. Self-judged selection stays a with-check comparator only.

## 2. Divergent (one candidate only; survived review, possibly with repairs)

**From A**
- **A1. Fixed-exposure constant-hazard sibling correlation.** Assume every trajectory has a fixed total number of steps and the fork falls at step fraction φ. Then siblings' validity correlation is ρ(φ) = p^{1−φ}(1−p^φ)/(1−p). [INFER]
  - **Values.** About 0.055 at φ = 0.1 and 0.354 at φ = 0.5 for p = 0.3; about 0.072 at φ = 0.1 for p = 0.5.
  - **Contrast.** An illustrative lock-in (π = 0.5, q1 = 0.6, q0 = 0.1, p = 0.35) gives about 0.27, with a flat profile across φ.
  - **Review repair.** The derivation is valid only under those fixed-exposure assumptions. It does not apply to forks at a fraction of median token length, nor to forks inside the thinking channel. It is kept as an analytical reference only.
- **A2. Grader noise can mimic mixedness.** Under independent grader errors, recorded mixedness is E[p′(1−p′)] = Δ²Q + f(1−f) + (g−f)Δ·E[p], where f is the false-accept rate, g the false-reject rate, and Δ = 1−f−g. The f(1−f) term is 0.09 at f = 0.10, which exceeds C-0109's 0.08 falsification line even when true Q = 0. [INFER]
  - **Requiring two accepting readings does not fix this.** With illustrative rates (f = 0.10, g = 0.15 per reading), f falls to about 0.01 but g rises to about 0.28. Recorded mixedness only moves from about 0.12 to about 0.09. [INFER]
  - **Review repair.** These are sensitivity scenarios. The AND-rule figures assume conditionally independent readings, and the other terms can partly offset f(1−f).
- **A3. A precision risk in the late-versus-early contrast.** Take a per-proof validity variance of 0.21 and ignore clustering. With 200 early and 60 late completions, the minimum detectable effect (MDE) of the late-minus-early validity difference is about 2.80 × 0.068 ≈ 19 points, which misses the 15-point line. Reaching 15 points needs about 115–146 late completions, so 15–19% of 800 attempts would have to truncate at 16k and finish by 48k. [INFER]
  - **Balance helps.** Per-problem precision weights m_E·m_L/(m_E+m_L) peak at a 4/4 split (2.0, against 0.875 at 7/1). A first cap near the dry-run median completion length therefore roughly doubles the information per problem. [INFER]
  - **Review repair.** These are planning illustrations, not a clustered gate.
  - **Cheapest check.** The 10-problem dry run gives the truncation-then-completion rate.
- **A4. Contamination is one cause of near-0/1 validity.** Public competition problems may have been memorized. Whether problem dates and the training cutoff are recorded is not yet known; the cheapest check is a metadata lookup with no GPU. [SPEC]
  - **Review addition.** Reviewer B adds that a within-problem mix of fast recall attempts and slower derivation attempts could mimic both a late-completion deficit and sibling covariance. The proposed check is to compare problems published after the training cutoff, e.g. the IMO-ProofBench pool from *Towards Robust Mathematical Reasoning*. [FACT:arXiv:2511.01846]
- **A5. Design details carried from iteration 48.** Fork families use fresh sibling continuations only, which avoids reusing original outcomes that were conditioned on selecting mixed problems. The mixedness MDE is about 0.040 at 100 problems, so the screen should not shrink below 100 problems. [OBS:prev/synthesis.md]

**From B**
- **B1. A population-defined endpoint, W, with an unbiased estimator.**
  - **Definition.** W = E_i[e_i·ℓ_i·(p_Li − p_Ei)]. Here e_i and ℓ_i are the probabilities of early and late completion, and p_Ei and p_Li are the validity rates of early and late completions.
  - **Estimator.** With E_ij and L_ij the early/late completion indicators of attempt j and V_ij its validity, Ŵ_i = Σ_{j≠k}[L_ij·V_ij·E_ik − E_ij·V_ij·L_ik] / (m(m−1)).
  - **Properties.** The reviewer verified that Ŵ_i is unbiased. It is defined on every problem, compares attempts within a problem (so it is robust to difficulty composition, C-0108), and needs no per-problem ratios. Pure censoring predicts W = 0. [INFER]
  - **Review caveat.** Because e·ℓ ≤ 0.25, W is at most a quarter of the validity gap. An illustrative e = 0.5, ℓ = 0.3 and a 15-point gap give W ≈ −0.023, with no power estimate yet.
- **B2. Exact censoring prediction for the accuracy gain.** Under pure censoring, A_i(b2) − A_i(b1) = ℓ_i·p_Ei. [INFER]
- **B3. Unbiased per-problem mixedness without a distribution fit.** Q̂_i = S_i(m−S_i)/(m(m−1)), where S_i is the number of valid attempts out of m. This avoids a beta-binomial shape fit and stays clear of graveyard entry G-0005 (zero-inflated unreachable-mass model). [INFER] [OBS:knowledge/graveyard.jsonl]
- **B4. Artifact identity as a measurement intervention.** ΔU_recorded − ΔU_true = 100(B_a − B_b) + 0.5(m_a − m_b), where B is an arm's grading bias and m its omitted cost in thousands of tokens. [INFER]
  - **What it predicts.** If the advantage is purely an artifact, correcting labels and costs on unchanged outputs removes it.
  - **Falsifier.** An advantage that stays positive after rubric-aligned adjudication and full cost reconciliation, with uncertainty propagated.
- **B5. A total-token cap is not a thinking intervention.** A total-token cap tests censoring. Thinking-token and submitted-proof-token channels must be logged and reported separately. [INFER]
- **B6. Identification limits.**
  - Matching on realised suffix length, or on the final step count, is post-treatment: both are generated after the fork and can depend on whether an error occurred. [INFER]
  - Constant hazard implies the memoryless identity S(m+d)/S(m) = S(d), together with zero residual sibling covariance after error-free prefixes at controlled exposure. [INFER]
- **B7. Coupling and provenance requirements.** Resume exact prefixes with no prompt or decoding change. Keep token IDs, log-probabilities where available, channel boundaries, finish reasons, truncation, retries and session lineage. A continuation is part of one trajectory, not a new independent seed.

**Review-raised option (not from either candidate).** For C-0106, a prefix-level prediction could compare each parent prefix's sibling validity rate with the siblings' average of (1−ε̂)^{M_s}. Here M_s is sibling s's annotated remaining step count and ε̂ is fitted on held-out problems. Lock-in predicts extra between-prefix variation beyond that average. The prediction remains conditional on completion.

## 3. Conflicts (not resolved here)

| # | Conflict | Cheapest resolving action and cost |
|---|---|---|
| 1 | **Can a fork test separate lock-in (C-0105) from constant hazard (C-0106) now?**<br>A: yes. Regress family validity on mean remaining length; about 160 two-sibling families are needed to separate 0.06 from 0.27.<br>B: no. It needs prospectively controlled exposure, or a joint model of exposure, completion and validity. The review sided with B: E[e^{−λL}] ≠ e^{−λE[L]}, and token positions are not steps. | Simulate a constant-hazard generator with variable remaining step counts. Check whether the proposed adjusted statistic, and the review-raised prefix-level (1−ε̂)^{M_s} test, are centred at the null. CPU only, about a few hours of Claude time; 0 GPU-h. |
| 2 | **Primary late-versus-early endpoint.**<br>A: the precision-weighted conditional gap R4, with the ledger's −15 / ±8-point thresholds.<br>B: the population-defined W, which has a smaller effect and no threshold yet. | Power simulation for both endpoints, using the dry run's e_i, ℓ_i and validity rates. Needs the 10-problem dry run (well under 1 GPU-h in the planning envelope; throughput is not measured). |
| 3 | **How to measure mixedness (C-0109).**<br>A: a beta-binomial fit with both shapes below 0.3, plus adjudicated mixedness within ±0.05.<br>B: the unbiased Q̂, with no fit. B states its falsifier on true Q, which reviewer A says cannot be identified. | Read G-0005's scope and the iteration-48 sensitivity grid. 0 GPU, minutes. Both falsifiers must be restated on Q′ with sensitivity scenarios. |
| 4 | **Priors.**<br>Lock-in: A low-to-medium, B medium. Constant hazard: A medium, B low-to-medium. | Only fork data under conflict 1's design resolves these; no action this stage. |

## 4. Dropped

- **A's claim that the screen separates five of six mechanisms.** Fatal (review of A). Routes can differ in validity while having the same completion times, so the screen cannot single out H3 as the only open case. Reviewer B also accepts B's narrower claim: the screen separates pure censoring from completion-related quality differences, without identifying their cause.
- **A's origin-swap predictions, and with them the new claim C-0121** ("validity degrades with thinking length reached, independent of prefix"). Fatal (review of A). The predictions do not follow from the mechanisms:
  - under lock-in, routes need not differ in completion time, so forks from early and late finishers can be equally valid;
  - under thinking-length degradation, a prefix can predict a longer continuation, so forks from late finishers can inherit a deficit without lock-in.

  The mechanism idea is kept as a note on C-0107 and C-0120.
- **A's exposure adjustment by regressing on exp(−λ·mean remaining length).** Fatal (review of A): Jensen's inequality, plus the token-versus-step mismatch.
- **A's falsifier for C-0110 (mixedness agreement plus reading disagreement).** Fatal (review of A). Missing costs and repeated systematic grading errors leave both statistics unchanged. These tests are kept as diagnostics for restricted grading mechanisms only.
- **A's statement that low mixedness means "accuracy cannot be bought by reallocating attempts".** Overreach. Restored to C-0109's restriction: two independent attempts from the unchanged generator with a symmetric selector.
- **B's silent redefinition of C-0107 as P(V | i, x, H, M) = q_i(x)·e^{−γ(h−h0)}.** C-0107 is a hazard-and-yield claim, and conditioning on thinking length H selects on an outcome. Its yield readout must return to the discrimination table.
- **Minor corrections:**
  - one evidence tag in B should be [INFER], not [OBS];
  - B misdescribed the iteration-48 gap as conditioning on successes; it conditions on at least one early and one truncated attempt;
  - "0-GPU annotation" is replaced by a cost that includes annotator tokens.

## 5. Ranked shortlist (hypotheses and the measurement for each)

1. **C-0104 versus C-0120 (pure censoring versus less-valid late completions).** The coupled-cap screen tests this directly. It decides whether the lever is continue-versus-restart allocation or quality.
2. **C-0110 / C-0111 / C-0119 (grading and accounting artifacts).** Rule 14 (evaluation first) means the grader audit runs before or alongside the screen. Nothing else can be interpreted until this is done.
3. **C-0109 (few mixed problems).** Measured by Q̂′ from the same screen, with sensitivity scenarios. It bounds every two-attempt policy.
4. **C-0107 (long thinking wastes tokens).** The screen's yield readout, from thinking-channel logging, at almost no extra cost.
5. **C-0105 versus C-0106 (lock-in versus constant hazard).** Deferred until the conflict-1 simulation shows a null-calibrated statistic.

**Measurement with the most discrimination per GPU-hour:** the fresh 100-problem × 8-attempt coupled-cap screen.
- It has a planning envelope of ≤ 12 GPU-h; throughput is not measured.
- It logs both token channels, takes two grader readings, and includes blind adjudication of a subsample.
- A 10-problem dry run comes first and sets the power for the primary endpoint.

### Discrimination table (merged; cells are predictions of the restricted models)

| Hypothesis | Late-minus-early validity (R4 or W) | Gap at matched submitted length | Error-free prefix forks, controlled exposure | Q̂′ (recorded mixedness) | Label and cost correction |
|---|---|---|---|---|---|
| C-0104 censoring | 0 | 0 | unrestricted | unrestricted | the zero gap survives |
| C-0105 lock-in | either sign | may remain | residual covariance > 0 (about 0.27 illustrative) | must be > 0 | survives |
| C-0106 constant hazard | follows the exposure difference | not identified (post-treatment) | residual covariance 0; fixed-exposure ρ(0.1) ≈ 0.06 | unrestricted | survives |
| C-0107 / thinking tail | negative when late completion means more thinking | not identified | covariance not diagnostic | unrestricted | survives |
| C-0109 low mixedness | mostly ineligible | — | ineligible | ≤ 0.04 (with sensitivity) | the low-Q′ conclusion is preserved |
| C-0110 artifacts | recorded can differ from corrected | spurious if errors depend on length | correlated grading errors can mimic covariance | inflated (f(1−f) term) | correction removes the advantage |

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0104","notes":"Iteration 52 S3: under pure censoring the accuracy gain from cap b1 to b2 equals l_i*p_Ei (late-completion probability times early-completion validity). A population-defined contrast W = E_i[e_i*l_i*(p_Li - p_Ei)] has an unbiased cross-attempt estimator, but because e_i*l_i <= 0.25 its effect is at most a quarter of the validity gap. Under an assumed per-proof variance of 0.21 and no clustering, the conditional late-minus-early contrast needs about 115 to 146 late completions for an MDE of 15 points (60 give about 19 points). These are planning illustrations; the clustered power of either endpoint must be simulated from the 10-problem dry run."}
{"op":"update","id":"C-0105","notes":"Iteration 52 S3: an illustrative lock-in (pi=0.5, q1=0.6, q0=0.1, p=0.35) gives sibling correlation about 0.27, against about 0.06 for constant hazard at fixed exposure with a fork at 10% of steps. Review found that regressing family validity on mean remaining token length does not remove constant-hazard correlation (E[exp(-lambda L)] differs from exp(-lambda E[L]), and token positions are not steps), and that forks from late versus early finishers do not separate lock-in from thinking-length effects. The fork test stays deferred until a simulation shows a statistic centred at zero under variable-exposure constant hazard."}
{"op":"update","id":"C-0106","notes":"Iteration 52 S3: with a fixed total number of steps and a fork at step fraction phi, the constant-hazard sibling intraclass correlation is p^(1-phi)*(1-p^phi)/(1-p), about 0.055 at phi=0.1 and 0.354 at phi=0.5 for p=0.3. This holds only at fixed exposure and in submitted-proof steps, not in thinking tokens. The model also implies the memoryless identity S(m+d)/S(m)=S(d). Final step count and realised suffix length are post-treatment, so matching on them does not identify the hazard. A candidate prefix-level test compares sibling validity with the sibling average of (1-eps_hat)^(M_s), with eps_hat fitted on held-out problems; it is conditional on completion."}
{"op":"update","id":"C-0107","notes":"Iteration 52 S3: the claim stays a hazard-and-yield claim. A total-token cap tests censoring and is not a thinking-token intervention, so thinking tokens and submitted-proof tokens must be logged and reported separately. A proposed version in which validity falls with thinking length independently of the early prefix (candidate claim C-0121) was not added, because its fork-origin predictions do not follow from the mechanisms. A conditional model with validity proportional to exp(-gamma*(thinking tokens - h0)) conditions on an outcome of generation and is not identified by the screen."}
{"op":"update","id":"C-0109","notes":"Iteration 52 S3: the unbiased per-problem estimator S_i(m-S_i)/(m(m-1)) of p_i(1-p_i) needs no beta-binomial fit, which keeps clear of graveyard entry G-0005. True mixedness Q cannot be identified from grader labels, so predictions and falsifiers must be stated on recorded mixedness Q' with grader-error sensitivity scenarios. Contamination of public competition problems is one possible cause of near-0/1 validity; the cheapest check is a zero-GPU lookup of problem dates against the model's training cutoff."}
{"op":"update","id":"C-0110","notes":"Iteration 52 S3: under independent grader errors, recorded mixedness includes a term f(1-f), 0.09 at false-accept rate 0.10, which exceeds the 0.08 falsification line of the two-attempt reselection hypothesis even at zero true mixedness. Requiring two accepting readings (assuming conditionally independent readings) lowers f to about 0.01 but raises false rejects from 0.15 to about 0.28, so recorded mixedness only falls from about 0.12 to about 0.09. Mixedness agreement and reading agreement are diagnostics for restricted grading mechanisms and cannot falsify this claim; only an arm advantage that survives rubric-aligned adjudication and full cost reconciliation does."}
{"op":"update","id":"C-0120","notes":"Iteration 52 S3: the ledger thresholds (at least 15 points worse to support, interval inside plus or minus 8 points to falsify) are kept. The alternative population endpoint W shrinks the effect by the factor e_i*l_i, so a threshold for W must be derived from the dry-run completion rates before any registration. A within-problem mix of fast recalled proofs and slower derived proofs on contaminated public problems could produce a negative gap without any generation mechanism; comparing problems published after the training cutoff is the cheapest check."}
```

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"arXiv:2506.22058","title":"Lost at the Beginning of Reasoning"}
{"id":"arXiv:2506.21621","title":"The Open Proof Corpus: A Large-Scale Study of LLM-Generated Mathematical Proofs"}
{"id":"arXiv:2510.13888","title":"Reliable Fine-Grained Evaluation of Natural Language Math Proofs"}
{"id":"arXiv:2511.01846","title":"Towards Robust Mathematical Reasoning"}
```

```threads
threads:
  - problem: C-0102
    key_hypothesis: C-0120
    key_solution: null
    why: "Whether late-finishing proofs are less valid than early ones decides if the saving comes from stopping or restarting long attempts, or only from giving truncated attempts more budget."
```

~~~brief
**What changed.** The six candidate explanations for proof-generation waste were sharpened. Three proposed tests were shown not to separate the mechanisms. As a result, the next step narrows to one fresh screen with audited grading.
**Question.** For hard natural-language proofs with no answer-time checking, where could a generation-only saving in tokens come from?
**Result.** Six explanations remain: the token cap cuts off proofs that would have been valid; the first part of an attempt locks in its fate; errors accumulate step by step at a constant rate; long thinking is wasted; few problems are sometimes solved and sometimes not; grading or cost-accounting errors. The best next measurement is a fresh run of 100 problems × 8 attempts. Attempts cut off at 16,000 tokens are continued to 48,000, and grading is audited before anything is read from it.
**Why we think so.** Reasoning only, plus papers on final-answer tasks. We have no proof data from our own model yet.
**What would prove it wrong.** If late-finishing proofs are as valid as early ones (within ±8 points), the "long thinking hurts" and "early lock-in" stories lose their main support. Only budget allocation would remain as a lever.
**Disagreements.** The two models disagree on whether a prefix-forking test can separate early lock-in from step-by-step errors, on which late-versus-early measure should be primary, and on how to measure the share of sometimes-solved problems.
**Next.** Design the screen (S1). Run a 10-problem dry run first to set the statistical power. Planning envelope: at most about 12 GPU-hours.
~~~

~~~research-md
# Efficient LLM mathematics without answer-time checks — research overview
## Problem
The project seeks methods that keep or raise mathematical accuracy while cutting computation, for computation problems and for proofs. Part A studies inference-time answering, Part B reinforcement learning, Part P hard natural-language proofs. The standard setting allows no external verifier, no self-built test and no model judging at answer time; accuracy is measured offline. Results report accuracy and fully charged tokens, with utility U = 100·accuracy − 0.5·(thousands of tokens) as a secondary summary. Cross-model comparisons also report active parameters × tokens.

## What is established
- C-0042 (hindsight opportunity), from the audited experiment E-0035: perfect hindsight selection has more than 2.0 utility units of headroom on the specified stored panels. This does not establish an implementable policy.
- C-0054 (shorter-attempt discrimination), from audited E-0040: on 276 MathConstruct problems (stored seeds 1–12), the shorter of two attempts is the correct one at rate 0.661, interval 0.545–0.770, against chance 0.5. Euler and OR remained imprecise.
- C-0058 (token-gated shorter selection) met its scoped MathConstruct efficiency criterion in audited E-0047: +1.87 accuracy points for +1.88 thousand tokens over one attempt. No Euler gain was established.
- C-0031 (corrected PHP on OR), from audited E-0026: no utility advantage over the agreement baseline.
- C-0002 (stored Lean baseline): 17 of 120 G1 and 0 of 116 G2 statements solved with eight attempts and a 16,000-token cap.
- A verified paper, arXiv:2505.17813, already describes sequential shorter-attempt stopping, so that cutoff alone is not new.

## Current hypotheses
**Part A.** E-0100 (fresh Euler RESTART comparison) recorded 53.3% accuracy at 14.28 thousand tokens, against one attempt at 50.7% at 10.53 thousand, over 170 problems and six overlapping seed rotations. These records are inspected, not independently audited. Whether RESTART beats the strongest matched-cost baseline mixture is unknown. The live explanations are within-problem runaway (C-0113), difficulty heterogeneity (C-0114), completed-answer shortness (C-0115), hints that improve restart submission (C-0116), baseline-mixture mismatch (C-0117) and evaluation artifacts (C-0118).

**Part B.** Reward-transfer, wrong-mode reinforcement, termination, reward-artifact and cross-family generalization hypotheses remain untested (thread T06).

**Part P** (thread T07, problem C-0102: a generation-only method that yields more valid proofs per token). Six mechanisms are live, all supported by reasoning only:
- C-0104: the token cap cuts off would-be valid proofs. It predicts late completions are as valid as early ones.
- C-0120: late-finishing proofs are less valid. Support needs a gap at least 15 points below zero; an interval inside ±8 points falsifies it.
- C-0105: the early route locks in the outcome.
- C-0106: errors accumulate at a constant per-step rate.
- C-0107: long thinking wastes tokens.
- C-0109: few problems are mixed, which caps any two-attempt selector at 100·Q·(2r−1) points.

Artifacts (C-0110, C-0111, C-0119) are a high-prior threat. Grader noise alone can push recorded mixedness above the 0.08 line. The planned test is a fresh 100-problem × 8-attempt screen, with attempts cut at 16,000 tokens continued to 48,000, both token channels logged, and audited offline grading. It separates pure censoring from completion-related quality differences but does not identify their cause. Prefix-forking tests of lock-in against constant hazard wait until a simulation shows an adjustment that is unbiased under variable remaining length.

## Tried and dropped
The graveyard holds:
- the reduction menu;
- longer timeout replays;
- operator/witness arms;
- constraint compilation;
- the zero-inflated failure model;
- hint-adoption mixtures;
- provenance-gated hints;
- proof refutation gates;
- donor recombination;
- single-hole repair;
- numerical-root hints;
- the Lean resource ladder.

This iteration dropped three tests rather than mechanisms: regressing fork validity on mean remaining length, comparing forks from late versus early finishers, and using agreement on mixedness to rule out grading artifacts.

## Open questions and next step
Whether natural-language proofs from our generator show any completion-related validity difference: we don't know yet. The cheapest way to find out is a 10-problem dry run to set power, then the screen (planning envelope about 12 GPU-hours), with a grader audit first. Part A still needs a matched-cost frontier comparison. Infeasible, falsified and imprecise outcomes stay separate.
~~~

## Vote

T07 has no experiment queued or running, so S8 is invalid. The queue has room (20 slots). The operator directive requires each active thread to lock one executable pilot-tier preregistration on fresh generation, with a 10-row dry run. Both candidates point to the same coupled-cap screen. A design stage (S1) is the right next step. It must:
- fix the primary endpoint (R4 versus W) from a dry-run power simulation;
- put the grader audit first;
- log both token channels;
- state falsifiers on recorded mixedness.

The fork test stays out until a constant-hazard simulation validates its statistic. That simulation can be specified in the same S1 at zero GPU cost. Splitting is not useful, because one screen serves all the focus claims.

```vote
next: S1
focus: [C-0102, C-0104, C-0120, C-0107, C-0109, C-0110, C-0105, C-0106]
reason: "Design one executable fresh proof screen for problem C-0102 (generation-only savings on hard natural-language proofs): 100 problems x 8 attempts, attempts cut at 16k tokens continued to 48k, audited grading first, with a 10-problem dry run that sets power; the prefix-forking test of early lock-in versus step-by-step errors waits for a zero-GPU simulation."
est_cost_gpu_h: 12
unresolved_fatal:
  - "No identified statistic yet separates early route lock-in (C-0105) from constant-hazard errors with variable remaining exposure (C-0106); the fork test must not be registered until a simulation shows it is unbiased under the null."
  - "The primary late-versus-early endpoint (conditional gap R4 or population contrast W) lacks a clustered power calculation; it must be set from the dry run before the full screen."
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
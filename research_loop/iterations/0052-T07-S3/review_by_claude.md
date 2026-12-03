# Cross review of the candidate's S3 answer for thread T07 (Part P: no-check natural-language proof generation)

## Summary

The candidate restates six competing hypotheses about where a no-check, generation-side saving on hard natural-language proofs could come from. These are the focus claims C-0104 to C-0107, C-0109 and C-0110. Its mathematics is correct where I checked it: the censoring identity, the sibling-covariance formula, the two-attempt ceiling ΔA = Q(2r−1), the artifact identity for the utility contrast, and the unbiasedness of its new estimator Ŵ. All four cited papers appear as verified entries in `knowledge/literature/refs.jsonl`, so I suspect no fabrication.

I found no fatal flaw. There are four substantive weaknesses:
- Most falsifiers lost the numeric thresholds the ledger already had.
- The new endpoint W has no plausible effect size or power estimate, and its weighting shrinks the expected effect.
- The falsifier for the two-attempt-opportunity hypothesis (C-0109) is stated in terms of true mixedness, which the previous synthesis showed cannot be identified.
- Two of the six hypotheses, route lock-in (C-0105) and local error accumulation (C-0106), have no test the proposed next step can run.

I am fairly confident in these points. They come from checking the algebra and comparing against the ledger and the iteration-48 synthesis.

## 1. Fatal flaws

None. The central recommendation is defensible: a fresh screen that uses coupled caps (attempts cut off at 16k tokens are continued to 48k on the same trajectories) and offline grading audited first. The candidate explicitly limits what the measurement can identify, saying it "separates pure censoring from completion-related quality differences without claiming to identify their cause". That keeps it from over-claiming.

## 2. Evidence problems

**Citations.** All four citations are in `refs.jsonl` with `verified: true`:
- arXiv:2506.22058, *Lost at the Beginning of Reasoning*
- arXiv:2505.17813, *Don't Overthink it*
- arXiv:2506.21621, *The Open Proof Corpus*
- arXiv:2510.13888, *Reliable Fine-Grained Evaluation of Natural Language Math Proofs*

The candidate's description of each matches the literature matrix. For example, it says 2506.22058 "uses a reward model to select beginnings" and works on final-answer tasks.

**Minor tag misuse.** Under hypothesis 1, "Earlier formal-proof failures cannot establish independence of completion time and validity here" is tagged `[OBS:knowledge/claims.jsonl]`. It is an inference, not something the ledger records, so the tag should be `[INFER]`.

**Misstated prior design.** The candidate contrasts W with "a mean restricted to problems with observed early and late successes". The iteration-48 design actually restricted the gap G_i to problems with at least one attempt finished by 16k and at least one truncated at 16k. It did not condition on successes. The point that W is defined over the whole frozen population still stands, but the contrast as written misdescribes the earlier design.

## 3. Fixable weaknesses

### 3a. Falsifiers lost their magnitudes

Project rule 12 asks for a quantitative prediction that the proof-of-concept experiment (PoC) can contradict. Rule 11 asks for the detectable effect to be stated in advance. Yet most falsifiers in the candidate are qualitative:
- hypothesis 1: "sufficiently precise … within a prespecified practical margin"
- hypothesis 2: "below a preregistered meaningful minimum"
- hypothesis 3: "systematically violates"
- hypothesis 4: "negligible thinking-length effect"
- hypothesis 6: "materially positive"

The ledger already carries numbers that the candidate drops without replacing:
- C-0120 (late-finishing proofs are less often valid): at least 15 points worse to support it, interval inside ±8 points to falsify it.
- C-0111 (the grader's errors differ by proof length): ±8 points.

The iteration-48 synthesis explicitly removed predictions that had no magnitude for exactly this reason. The fix is to keep the ledger thresholds, or derive new ones, for each falsifier.

### 3b. The W endpoint has no effect size, and its weighting shrinks the effect

W = E_i[e_i·ℓ_i·(p_L,i − p_E,i)], where:
- e_i is the probability an attempt on problem i finishes by the first cap (16k);
- ℓ_i is the probability it finishes between the two caps (16k–48k);
- p_E,i and p_L,i are the validity rates of early and late finishers.

This equals e_i times the earlier gap G_i = ℓ_i·(p_L,i − p_E,i). The product e_i·ℓ_i is at most 0.25, so W is at most a quarter of the validity difference.

Here is an illustration with hypothetical numbers, not data: e = 0.5, ℓ = 0.3, and a 15-point validity difference give W ≈ −0.023.

The distribution-free bound is far looser than that. With 8 attempts per problem, |Ŵ_i| ≤ 16/56 ≈ 0.29, which gives MDE ≤ 2.80·0.29/√100 ≈ 0.08 at 100 problems (MDE is the minimum detectable effect). That bound cannot rule out a powered design, but it does not show one either.

The candidate says correctly that the plausible effect "cannot inherit a 15-percentage-point … threshold unchanged", but it gives no replacement. Because W gains population definability at the cost of a smaller effect, the trade-off against G_i or R4 (the precision-weighted late-minus-early validity) needs at least an illustrative power calculation before S1 commits to W as the primary endpoint.

### 3c. The C-0109 falsifier cannot be observed

C-0109 says two-attempt reselection is limited because few problems are mixed. Its falsifier is written as "true Q ≥ 0.08", and the discrimination table cell reads "True Q ≤ 0.04". Q is true mixedness, the average over problems of p_i(1−p_i).

The previous synthesis concluded that true Q cannot be identified when grader errors vary by problem. Only recorded mixedness Q′ (computed from grader labels) plus a sensitivity grid over grader error rates can be reported. The candidate admits that recorded-label mixedness "cannot do so without sufficient grading calibration". As written, then, hypothesis 5 has no falsifier that the next experiment can execute.

The fix is to restate the prediction on Q′ with its sensitivity scenarios, as the C-0109 ledger notes already do.

### 3d. Route lock-in (C-0105) and local error accumulation (C-0106) cannot be tested by the next step

Both hypotheses' distinguishing predictions need error-free prefix forks with "prospectively defined remaining exposure", meaning the number of inference steps still to come is fixed in advance. The candidate defers that design without proposing any way to identify it. Its own table shows that the chosen measurement leaves these hypotheses either unrestricted or unable to separate them ("either sign is possible", "the gap follows differences in inference exposure").

One concrete route the synthesis could consider is a prefix-level prediction for C-0106. For each parent prefix, the sibling validity rate should equal the sibling average of (1−ε̂)^{M_s}, where:
- M_s is the annotated remaining step count of sibling s;
- ε̂ is the per-step error rate fitted on held-out problems.

Route lock-in predicts excess between-prefix variation beyond that average. This is still conditional on completion, and the synthesis should say so. Its advantage is that it uses a prefix-level average, not each attempt's own length.

### 3e. Hypothesis 4 silently redefines C-0107

C-0107 says long thinking wastes tokens. In the ledger it is a hazard-and-yield claim: valid-output yield per charged token rises under a thinking cap. The candidate replaces this with a new conditional model, P(V | i, x, H, M) = q_i(x)·e^{−γ(h−h0)}, where:
- V is proof validity;
- H is the number of thinking tokens;
- M is the annotated inference exposure;
- x is "the fixed prefix".

This change is not labelled as a restatement. Three further problems:
- "Fixed prefix" means nothing for fresh, independent attempts.
- Thinking length H is observed only for completed attempts, so conditioning on it selects on an outcome of the generation; the candidate notes this only in general terms.
- The yield readout Y(b), which the screen measures almost for free, has dropped out of the discrimination table.

### 3f. Missing boring alternatives

The table's only boring hypothesis is the grading and accounting artifact. The iteration-48 synthesis carried forward a known limitation: OPC problems are public, so gpt-oss-120b may have seen them in training. Within one problem, a mix of quick, valid recall attempts and slower derivation attempts would produce W < 0 and positive sibling covariance. That mimics both the thinking-tail hypothesis and route lock-in, with no proof-generation mechanism behind it. The cheapest check is to compare W on problems published after the model's training cutoff, such as the IMO-ProofBench pool (arXiv:2511.01846) already named as the fallback.

Plain sampling variance (an apparent gap that is pure noise) is likewise only implied by the "imprecise" outcome label, not listed as a hypothesis.

### 3g. The "most discriminative measurement" choice is argued only qualitatively

The coupled-cap contrast separates pure censoring from everything else, and in one direction only. The candidate honestly declines to invent a GPU-hour ranking. Two things are still missing:
- It does not say why coupling is worth its extra cost over an uncoupled screen at one generous cap.
- It drops the zero-GPU grader audit and rubric-provenance check (GAUDIT), which the iteration-48 synthesis ran in parallel and which project rule 14 ("evaluation first") favours.

## 4. Unique value worth keeping in the synthesis

- **The Ŵ_i estimator.** It is unbiased: the expected value of a late-valid attempt paired with a different early attempt is ℓ·p_L·e, and symmetrically for the reverse term, which I checked. It is defined on every problem, needs no per-problem validity ratios, and compares attempts within a problem, which makes it robust to difficulty composition (C-0108).
- **The two-attempt ceiling.** ΔA = Q(2r−1) and ΔU = 100Q(2r−1) − 0.5·E[K_extra], where r is the selector's accuracy on discordant pairs and K_extra the extra charged tokens in thousands. This states compactly that Q ≤ 0.04 caps even a perfect selector at 4 points of accuracy before costs. I verified it: p² + 2p(1−p)r − p = p(1−p)(2r−1).
- **The artifact identity.** ΔU_recorded − ΔU_true = 100(B_a − B_b) + 0.5(m_a − m_b), where B is an arm's grading bias and m its omitted cost in thousands of tokens. The signs are correct, and the candidate frames correction as a measurement intervention.
- **Total cap versus thinking cap.** A total-token cap tests censoring and is not a thinking-token intervention, so the screen must log both token channels and report them separately.
- **Explicit identification limits.** Matching on realised suffix length is post-treatment, and the final step count is endogenous to whether an error occurred.
- **Dropping the beta-binomial shape fit from C-0109.** This keeps the work clear of graveyard entry G-0005, the unidentifiable zero-inflated failure model.

## 5. Clarity problems for the synthesis to rewrite

- **L means two things.** It is "submitted-proof tokens" in the setup and the late-completion indicator L_ij in the estimator. Rename one of them.
- **Undefined terms.** "x describes the fixed prefix" (hypothesis 4) and "prospectively defined remaining exposure" (hypothesis 2) are never defined.
- **Unclear phrase.** "The existing contrast—true Q ≥ 0.08" needs a sentence saying that this is C-0109's ledger falsifier.
- **Pointers instead of restatements.** "The previous review demonstrated …" and "The previous review also established …" should restate the argument in one line, for example: constant per-step hazard with variable remaining length gives positive sibling covariance.
- **Heavy notation.** The LaTeX is accurate but heavy for an outside reader. Each formula needs a one-line plain-English reading, as the iteration-48 synthesis provided.
- **The brief** is clear and free of evidence tags. It should add that the proposed endpoint has no power estimate yet.

```verdict
fatal: []
fabrication_suspected: []
unique_value: ["Unbiased population-defined estimator W_hat_i of e_i*l_i*(p_L-p_E) using cross-attempt products, robust to difficulty composition", "Two-attempt ceiling dA = Q(2r-1): Q<=0.04 caps even perfect reselection at 4 accuracy points before cost", "Artifact identity dU_rec - dU_true = 100(B_a-B_b)+0.5(m_a-m_b) framed as a measurement intervention", "Total-token cap tests censoring, not a thinking-token intervention; log and report both channels separately", "Explicit identification limits: realised suffix length and final step count are post-treatment/endogenous", "Dropping the beta-binomial shape fit from C-0109 avoids reviving G-0005"]
```
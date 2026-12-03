# Review of the other model's S3 answer (iteration 51, main thread)

## Summary

The candidate gives five hypotheses for why second attempts on Project Euler that see the first answer (hinted) differ from fresh second attempts. The five mechanisms are execution confounding, grading and cost errors, fallback to the first answer, a change in submission probability, and a change in solution route. Its notation is clean, it respects the graveyard, and both citations check out. Its main weakness is the measurement it recommends. The bundle already holds a power calculation suggesting that the accuracy endpoint of that panel would be underpowered at 170 problems, and the candidate says no such calculation exists. It also never says how large the historical difference it is explaining is, or which comparator that difference was measured against. It drops the earlier quantitative adoption-cancellation model and leaves out sampling variance as a cheap ordinary explanation. I am moderately confident in these points; each is checked against bundle files cited below.

## 1. Fatal flaws

**F1. The recommended panel conflicts with power numbers already in the bundle (project rule 11).** The candidate writes: "No supplied calculation establishes that the fresh design can detect it," and calls its choice "a qualitative information-per-GPU-hour judgment." But the previous synthesis (`prev/synthesis.md`, table near line 64) gives explicit planning ranges for this panel:
- The predicted hinted-minus-fresh population accuracy difference is about 1.4–3.6 percentage points. This assumes the hinted branch copies the first answer half the time (α = 0.5) and E[p(1−p)] lies in [0.06, 0.15].
- The minimum detectable effect (MDE) for that accuracy difference is about 3.7–5.9 percentage points, with 170 problems and four blocks.

These are speculative planning inputs, not measurements. Taken at face value, though, the MDE is larger than the predicted effect, so the accuracy endpoint is underpowered. Rule 11 says such a proof of concept (PoC) must be redesigned, not run. The same table shows the answer-match endpoint may be adequately powered: a predicted contrast of 0.18–0.27 against an MDE of 0.13–0.20. The CHARTER (§6) also records an MDE of about 4.7 utility units (U = 100·accuracy − 0.5·thousands of tokens) for PHP-style contrasts at n = 170. The candidate should have worked from these numbers. Its recommendation should say which endpoints the panel can actually decide, with match likely powered, accuracy likely not, and utility clearly not. Without that, the claim that it is the most discriminating measurement per GPU-hour is unsupported. This invalidates the "highest-value measurement" conclusion as written, though not the hypothesis list.

## 2. Evidence problems

- **Citations.** Both refs are real and were verified in `knowledge/literature/refs.jsonl`: arXiv:2304.09797 (Progressive-Hint Prompting) and arXiv:2310.01798 (*Large Language Models Cannot Self-Correct Reasoning Yet*). The candidate uses them appropriately. No fabrication is suspected.
- **"The existing wrapper" (H3) is not identified in the bundle.** In E-0049's files (the stored Euler acquisition diagnostic), "wrapper" means the gpu-server job shell script `experiment/results/gpu-server_job.sh`, which handles return codes. It has nothing to do with answer fallback. The answer-fallback rule H3 depends on is supported only by one CHARTER §6 sentence, "fallback copying of the hint". The tag `[OBS:CHARTER.md]` is acceptable for "a concern exists", but the exact mapping R_H = Y_H + (1−S_H)·Y_1 is an assumption, not an observation. The candidate does flag it as "pending verification", which is good. It should still name the PHP code path rather than "the existing wrapper".
- **H5 evidence is incomplete.** CHARTER §6 records that "computational distance does not predict the Euler residue". That is direct, though weak, evidence against a route-redirection account, and the candidate does not cite it.

## 3. Fixable weaknesses

1. **The target contrast is never defined or sized.** The ledger has no historical *hinted-versus-fresh second attempt* contrast. According to `prev/synthesis.md` (table near line 27) and claim C-0085, the record contains:
   - PHP: 59.41% at 23.54k tokens per problem, from one run (seed 73 in the report, while C-0085 says seed 5; this inconsistency should be noted).
   - ONE (one attempt): 51.47% at 10.50k tokens, over six seed rotations.
   - ASC-2 (adaptive two-sample baseline): 54.80% at 27.20k tokens, over six rotations.

   So the recorded differences are about +7.9 points over ONE and +4.6 points over ASC-2. These are recorded labels from multi-round PHP, not a single hinted branch. H1 and H2 explain "the historical contrast" without saying which one. That matters: H3 (fallback preservation) cannot produce any gain over ONE by construction, because returning the first answer gives exactly ONE's answer. It can only explain an advantage over a destructive comparator such as a fresh branch with no fallback. The C-0085 notes say this explicitly.
2. **No variance hypothesis.** PHP is one run and is compared with a six-rotation mean. Seed variance, or selection of a favourable seed, is a cheap ordinary explanation, especially for the +4.6-point gap to ASC-2, which falls inside the 3.7–5.9-point MDE range above. Its distinctive prediction is that a replicated fresh PHP run on new seeds regresses toward ASC-2 with no change in submission or match structure. This should be H0.
3. **Most predictions are structural, not quantitative (rule 12).**
   - H1 (prediction of zero) and H3 (an accounting identity) are quantitative.
   - H4 and H5 give no magnitude that a run could contradict.
   - H3's identity holds by construction once the fallback rule is verified. Its only falsifiable content is whether it accounts for the margin, and no margin is stated.

   The earlier cancellation model, Δa = α·E[p(1−p)(1−s)] with the wrong-first-answer match contrast Δ_W = −α·f_W, gave numeric, falsifiable predictions. The candidate drops it without explanation. It can be kept as a benchmark without reviving G-0006 (the retired adoption-mixture explanation), as the previous synthesis did.
4. **Model-level adoption is missing.** The CHARTER's own leading account is "fallback copying plus adoption". The candidate covers only deterministic fallback (H3). It does not cover the generated hinted answer copying the hint, which helps when the first answer is right and hurts when it is wrong. G-0006 buries adoption-*only* and closeness-based mixtures. Its revive condition is a two-component adoption-plus-recomputation model predicting held-out perturbed-hint outcomes within 8 points. A hypothesis list should still include adoption as a mechanism whose distinctive signature is a positive change on correct-first cases (Δ_C > 0) together with a negative change on wrong-first cases (Δ_W < 0), and should state that the panel cannot meet the revive condition. Leaving it out loses the most direct discriminator, a stratified match contrast.
5. **The discrimination table is weakly discriminating.** Many cells read "Unrestricted" or "need not". The column that best separates the hypotheses is answer match stratified by first-attempt status (correct, wrong, no submission). It is not a column. Under the restricted models, adoption predicts a large match increase on wrong-first cases, H4 predicts none, H5 predicts fewer matches on wrong-first cases, and H3 operates only on non-submissions. No GPU-hour estimate is given, although the prompt asks for discriminative power per GPU-hour.
6. **The H5 falsifier depends on route annotation the candidate admits may be infeasible.** In practice H5 then cannot be tested in this design. The candidate should say so and state H5's population-level residual prediction instead: a raw accuracy gain with unchanged submission and match.

## 4. Unique value worth keeping

- The clean variable set (S_T submission, Y_T valid answer, R_T returned answer, K_T fully charged cost) and the rule that raw-generation and returned-answer estimands each use their own accuracy consistently.
- The H3 identity E[R_H − Y_H] = P(S_H = 0, Y_1 = 1) and the differential form E[(S_F − S_H)·Y_1] when both branches fall back. These turn "fallback copying" into a checkable accounting quantity.
- H4's proportional-expansion restriction P(A_T = a, S_T = 1 | c) = s_T(c)·v_c(a). This is a sharp, testable way to separate a submission change from an answer-quality change, with the correct warning that pooled conditional accuracy is confounded by the problem mix.
- The explicit note that H1's zero population contrast can coexist with cancelling conditional effects, so no single matching statistic identifies the internal mechanism.
- The design hygiene points: randomised branch order, reset sessions, keeping the no-answer placeholder stratum, full traces with logprobs and finish reasons, reporting active-parameter tokens, and keeping infeasible, falsified and imprecise outcomes apart.

## 5. Clarity

- The brief and the opening summary never give the numbers being explained. An outsider cannot tell whether the "hint advantage" is 1 point or 8, or what it was measured against.
- "The existing wrapper" is undefined and clashes with the job-wrapper meaning used in E-0049's files.
- "Restricted causal accounts" and "unrestricted" (in the table) are used without a one-line definition.
- The "0.04 accuracy-fraction contradiction target" should be written as 4 percentage points, with its origin stated: C-0088's provisional falsifier.

```verdict
fatal: ["Recommended matched panel ignores bundle planning numbers: predicted accuracy effect 1.4-3.6 pp vs MDE 3.7-5.9 pp at n=170, so the accuracy endpoint is underpowered per rule 11, and the candidate wrongly states no calculation is supplied"]
fabrication_suspected: []
unique_value: ["Variable set separating submission S_T, valid answer Y_T, returned answer R_T and full cost K_T", "Fallback identity E[R_H-Y_H]=P(S_H=0,Y_1=1) and differential form E[(S_F-S_H)Y_1]", "Proportional-expansion restriction separating submission change from answer-quality change, with mixture warning", "Zero population contrast can coexist with cancelling conditional effects", "Trace-complete fresh-panel hygiene: randomized order, reset sessions, placeholder stratum, active-parameter tokens"]
```
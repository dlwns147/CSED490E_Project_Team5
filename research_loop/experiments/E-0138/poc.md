# E-0138 — sizing against the registered comparator, census of both arms' completed proofs, and an identification and routing ceiling for the medium-effort contrast (CPU only, design decisions only)

**prediction not met** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0140** (hypothesis, now parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, a single attempt at medium reasoning effort is non-inferior in utility, at no more mean charged tokens, to the best replayable high-effort budget policy (fixed caps, restarts, short-1@k and their matched-cost mixtures) chosen on a development half of problems, because lowering effort shortens thinking at a smaller validity cost than truncating or restarting high-effort attempts.
- Tests **C-0239** (hypothesis, now hypothesized): On the 30 development proof problems, the strict gpt-oss-120b judge rejects 45 of 60 completed medium-effort proofs but only 28 of 120 high-effort attempts, so each 0.05 of rejected-but-valid share, equal in both arms, shifts the medium-minus-high utility contrast by about 2.6 utility units (3.75 units per 0.05 in the medium arm alone), which means the registered 2-unit contrast cannot be identified from judge scores alone unless the rejected-valid share is known per arm to within about 0.04.

## 1. What the idea changes

```mermaid
flowchart LR
  S["stored rows: 120 high + 60 medium attempts"] --> V["variance of medium minus each frozen comparator"]
  V --> N["n and cost table at several planned effects"]
  S --> C["blind census of all completed proofs (changed)"]
  C --> I["identification: census-corrected utility contrast"]
  S --> R["router ceiling from problem-by-arm variance (changed)"]
  N --> G{any GPU run decidable?}
  I --> G
  R --> G
  F["PI reads 16 proofs"] --> K["interval for judge precision: 1-B/45 to 1-K/45"]
  K --> I
```

## 2. Prediction vs result

- **met** — sD_one_high_two_medium (design) = 46.29, predicted > 35.0 · Shown only: the proxy from E-0124's forcing contrast says the per-problem standard deviation of the medium-minus-one-high-attempt contrast at one high and two medium attempts is 35 to 55 utility units, not the 22.8 of the forcing contrast.

![sD_one_high_two_medium](figures/prediction-1.svg)

- **met** — n_required_at_dev_effect (design) = 1004, predicted > 560.0 · Shown only: the predicted number of problems for 80% planning power at true effect +2.09 (separation 4.09 from the -2 boundary) at one high and two medium attempts exceeds the 560-problem pool.

![n_required_at_dev_effect](figures/prediction-2.svg)

- **not met** — census_valid_among_rejected_medium (census) = 1, predicted > 2.5 · Shown only: corpus transfer predicts about 6 of the 45 judge-rejected completed medium proofs are valid; at least 3 makes the medium-minus-high utility contrast move by more than 5 units.

![census_valid_among_rejected_medium](figures/prediction-3.svg)

- **met** — delta_u_census_medium_minus_one_high (census) = -0.408, predicted > -2.0 · Shown only: under corpus transfer values the census-corrected contrast is about +9 utility units; at or below -2 would reverse the dev-set direction.

![delta_u_census_medium_minus_one_high](figures/prediction-4.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0105 (parked): For hard natural-language proofs in the no-check setting, an early route choice Z in each attempt (Z=1 with probability pi_i on problem i) largely fixes validity: when independent parent prefixes are sampled for problem i and several suffixes are sampled from each prefix, with suffix validity rate q_i1 after route Z=1 and q_i0 after route Z=0 and suffixes independent given the prefix, two suffixes of the same parent prefix have outcome covariance pi_i(1-pi_i)(q_i1-q_i0)^2 across parent prefixes, whereas fresh independent attempts have zero covariance given the problem.
- C-0106 (parked): For hard natural-language proofs in the no-check setting, invalidity accumulates from local unsupported inferences at an approximately constant per-step hazard with no early latent state deciding validity: with M the number of necessary inference steps in the submitted proof, counted under a fixed and reproducible annotation unit, and eps_i the per-step error probability on problem i given that earlier steps are valid, P(V=1|i,M)=(1-eps_i)^M, equivalently exp(-lambda_i*M) with lambda_i=-ln(1-eps_i).
- C-0108 (parked): For hard natural-language proofs in the no-check setting, any pooled association between attempt length or cost and validity arises only because harder problems produce longer attempts and lower validity: among adequately budgeted completed attempts, validity Y is independent of cost K given problem i, so the pooled covariance equals the across-problem covariance Cov_i(p_i, mu_i) of the problem validity rate p_i and the problem mean cost mu_i.
- C-0109 (parked): For our generators on hard natural-language proof sets in the no-check setting, per-problem validity rates p_i pile up near 0 and 1, so that in a two-attempt model in which both attempts on problem i are drawn independently given p_i from the unchanged baseline generation distribution and a no-check selection or stopping rule keeps the valid member of a discordant pair with symmetric within-pair accuracy r, the accuracy gain over a single attempt is at most 100*E[p_i(1-p_i)]*(2r-1) percentage points before token cost; this bound does not cover training, changed budgets, changed generation distributions or allocation over more than two attempts.
- C-0110 (parked): An apparent advantage of a generation-side proof method in the no-check setting could arise from evaluation or accounting artifacts rather than better proofs: with true accuracy p_a of arm a, grader false-positive rate f_a and false-negative rate g_a, recorded accuracy p_a(1-g_a)+(1-p_a)f_a, grading bias B_a equal to recorded minus true accuracy, and omitted mean cost m_a in thousands of tokens, the apparent utility contrast between arms a and b equals the true contrast plus 100(B_a-B_b)+0.5(m_a-m_b).
- C-0111 (parked): The offline grader used to score fresh natural-language proofs (gpt-oss-120b as judge, or ProofGrader) has a false-accept rate f_l among invalid proofs and a sensitivity s_l among valid proofs that differ across within-problem proof-length strata l, so that a method shifting the length mix by Delta_pi_l gains a spurious measured accuracy of sum_l Delta_pi_l*[f_l+(s_l-f_l)*a_l-a_l], where a_l is the true accuracy in stratum l.
- C-0112 (parked): On hard proof problems with a determinate claimed answer (for example 'find all n'), most invalid natural-language proofs from our generators fail because the claimed answer is wrong rather than because a correct answer is poorly justified, so validity factors as V=A*J, with A the correctness of the claimed answer and J the validity of the justification given a correct answer, and P(V=1)=P(A=1)*P(J=1|A=1).
- C-0131 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, among attempts still in their thinking channel at 16k generated tokens, closing the thinking channel at 16k and forcing a proof of at most 6k tokens from the identical token prefix yields a strictly valid proof at least 15 percentage points less often than letting the same trajectory continue to a 48k cap.
- C-0138 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, the policy that runs fresh attempts sequentially, stops each at b generated tokens, submits the first attempt whose proof message completes and gives up after K attempts, with (b, K) frozen on a development half of problems by maximising replayed mean utility U = 100*accuracy - 0.5*thousands of charged tokens, achieves higher held-out utility than a single 48k-capped attempt and than the matched-cost interpolation of 16k-capped and 48k-capped single attempts, with accuracy reported separately against a noninferiority margin fixed at design.
- C-0139 (parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, closing the thinking channel of attempts still thinking at 16k generated tokens and letting them write a bounded proof from the same prefix, while attempts already writing continue unchanged, changes utility relative to continuing to 48k by E_i[a_i(u^F_i - u^C_i)] and relative to restarting at 16k by E_i[a_i(u^F_i - u^R_i)] + E_i[w_i(u^{C,w}_i - u^{R,w}_i)], where a_i and w_i are the per-problem probabilities of thinking and writing at 16k and u terms are conditional future utilities in units with costs in thousands of tokens; the claim is that the forcing-minus-continuation contrast is positive.
- C-0141 (killed): For hard natural-language proofs in the no-check setting, running one gpt-oss-20b attempt capped at b_s tokens, submitting its proof if it completes and otherwise running one gpt-oss-120b attempt at a 48k cap, keeps accuracy within a design-fixed noninferiority margin of the 120b single attempt while reducing charged tokens and active-parameter tokens, where per problem the accuracy change is G_s,i(b_s) - F_s,i(b_s)*G_l,i(48k) and the token change is M_s,i(b_s) - F_s,i(b_s)*M_l,i(48k), averaged over problems.
- C-0247 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language proofs with a 48k-token cap and no checker or judge, an abort rule whose signal, checkpoint and threshold are selected on training problems under a frozen bound on aborted possibly-usable submissions saves enough tokens that its reader-independent utility guarantee against full generation, 0.5 times saved thousand tokens minus 100 times the rate of aborted possibly-usable submissions, exceeds +2 utility units on held-out problems, and it saves more tokens than a static token cap held to the same completion-loss bound.
- C-0252 (parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, a policy that first generates one medium-effort attempt, skips the 48k high-effort attempt when that probe's generated-token count is at or above a threshold fitted on other problems (submitting the medium proof, which is also the fallback when a high-effort attempt truncates), has a label-free conservative utility certificate against one high-effort attempt, L = mean over problems of -0.5 x probe thousand tokens + skip x (0.5 x high-attempt thousand tokens - 100 x high-attempt completion rate), of at least +2.0 utility units.
  - G-0025: The cascade charged 7.9 to 19.3 thousand more generated tokens per problem at every cap (smallest one-sided 95% lower bound +7.7 thousand) and 29% more active-parameter tokens at the 16k cap, because gpt-oss-20b finished only 7 of 60 attempts by 16k and its finished proofs were about 1.19 times as long as gpt-oss-120b's on the same problems, so even perfect routing would not save tokens.
  - G-0026: killed at iter 187 by both voters: Two of the three results could not be read as designed: redesign the judge-precision audit for C-0217 (the strict proof judge's precision on our 45 accepted proofs) so the PI first confirms the 9 proofs Claude already flagged, and redesign the medium-effort test for C-0140 (medium effort at about a fifth of the tokens) with blinded labels per method and a sample size that fits the 560-problem pool; the 20b-to-120b proof cascade C-0141 is killed.
  - G-0027: In E-0134, which passed all known-answer tests, the long-minus-short false-accept gap on aligned gemini-excluded Open Proof Corpus invalid proofs was +2.59 percentage points (95% CI -1.95 to +6.89, 334 problems), excluding the 10-point practical threshold. The registered kill failed only because a fixed-effects slope (+3.08 pp per length doubling) excluded zero, and that slope fell to +0.68 with CI including zero once flagged short non-proof texts were dropped. The gap's sign also flipped with gemini exclusion, and stored data cannot separate length from generator any further.
  - G-0033: The per-problem paired utility spread of about 32.7 units on the E-0114 bank means a held-out test of a 2-unit gain needs about 2,100 problems against the 560-problem pool, and the fixed RESTART(16k, 2) cell was already about 14.6 units below one 48k attempt because 23 of 30 problems never finish by 16k tokens.
  - G-0042: The registered Stage-0 CPU screen of E-0142 found a best in-sample guarantee of 0.533 utility units per attempt against the 2.0 gate; the rule's four aborts were all attempts of one problem, the signals separated truncation weakly (AUC 0.55 to 0.62, repeat rate reversed) and a static cap saved nothing, while break-even needs about 6:1 odds (AUC near 0.9) because a wrongly aborted completion costs 100 units against 16 units saved per correct abort at 16k.
  - G-0043: The audited CPU screen E-0143 on 30 stored problems gave a cross-fitted certificate of -3.24 utility units (one-sided 90% upper bound -2.87 against the 2.0 kill threshold) because no threshold ever skipped; only 5 of 30 problems were cap-bound, which caps even a perfect probe at +0.76 units, and the medium-probe length ranked cap-bound problems below others (AUC 0.40).

## Model usage

- Running and auditing: Claude 2 calls · ≈$0.00 · 0 tok | Codex 2 calls (6-astra 2) · 123.7k fresh of 783.3k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$2.23 · 3.76M tok | Codex 1 calls (6-astra 1) · 53.8k fresh of 286.4k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._

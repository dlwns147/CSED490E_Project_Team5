# E-0124 — forced proof at 16k from stored prefixes (kill-or-size screen) plus medium-effort diagnostic (E-NEW-A; id assigned by the queue)

**prediction not met** · audit ✗ failed · 0.394 GPU-h (measured)

- Tests **C-0110** (hypothesis, now parked): An apparent advantage of a generation-side proof method in the no-check setting could arise from evaluation or accounting artifacts rather than better proofs: with true accuracy p_a of arm a, grader false-positive rate f_a and false-negative rate g_a, recorded accuracy p_a(1-g_a)+(1-p_a)f_a, grading bias B_a equal to recorded minus true accuracy, and omitted mean cost m_a in thousands of tokens, the apparent utility contrast between arms a and b equals the true contrast plus 100(B_a-B_b)+0.5(m_a-m_b).
- Tests **C-0111** (hypothesis, now parked): The offline grader used to score fresh natural-language proofs (gpt-oss-120b as judge, or ProofGrader) has a false-accept rate f_l among invalid proofs and a sensitivity s_l among valid proofs that differ across within-problem proof-length strata l, so that a method shifting the length mix by Delta_pi_l gains a spurious measured accuracy of sum_l Delta_pi_l*[f_l+(s_l-f_l)*a_l-a_l], where a_l is the true accuracy in stratum l.
- Tests **C-0139** (solution, now parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, closing the thinking channel of attempts still thinking at 16k generated tokens and letting them write a bounded proof from the same prefix, while attempts already writing continue unchanged, changes utility relative to continuing to 48k by E_i[a_i(u^F_i - u^C_i)] and relative to restarting at 16k by E_i[a_i(u^F_i - u^R_i)] + E_i[w_i(u^{C,w}_i - u^{R,w}_i)], where a_i and w_i are the per-problem probabilities of thinking and writing at 16k and u terms are conditional future utilities in units with costs in thousands of tokens; the claim is that the forcing-minus-continuation contrast is positive.
- Tests **C-0140** (hypothesis, now parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, a single attempt at medium reasoning effort is non-inferior in utility, at no more mean charged tokens, to the best replayable high-effort budget policy (fixed caps, restarts, short-1@k and their matched-cost mixtures) chosen on a development half of problems, because lowering effort shortens thinking at a smaller validity cost than truncating or restarting high-effort attempts.
- Tests **C-0185** (hypothesis, now hypothesized): For paired policy contrasts replayed from one bank of m independent gpt-oss-120b proof attempts per problem, the per-problem plug-in utility contrast has variance sigma_b^2 + sigma_w^2/m, where sigma_b^2 is the across-problem variance of the true contrast and sigma_w^2 the within-problem attempt-level noise, so detecting a true gain of 2.0 utility units (U = 100*accuracy - 0.5*thousands of tokens) with minimum detectable effect 2.80*s_D/sqrt(n) needs n = 1.96*(sigma_b^2 + sigma_w^2/m) problems, and for RESTART(16k, 2) minus one 48k attempt the within-problem part dominates.

## 1. What the idea changes

```mermaid
flowchart LR
  P[stored prefix at 16k thinking] --> C[continue to 48k: stored arm]
  P --> F["close thinking, write proof <= 6k (new fork)"]
  C --> J[strict judge + blind audit]
  F --> J
  M["medium-effort attempt (new)"] --> J
  J --> U[paired utility per problem, clustered bootstrap]
```

## 2. Prediction vs result

- **not met** [win] — force16_gain_lb90_U (force16 vs one48) = -8.366, predicted > 0.0 · The one-sided 90 percent lower bound of the paired utility gain of forcing at 16k over continuing to 48k is above zero, so forcing is worth a powered held-out run.

![force16_gain_lb90_U](figures/prediction-1.svg)

- **not met** [win] — forced_valid_rate (force16) = 0.09474, predicted > 0.15 · Break-even forced validity is about 0.15 (continuation validity of thinking prefixes is about 0.25); below it the 16 ktok saved cannot pay for the lost proofs.

![forced_valid_rate](figures/prediction-2.svg)

- **met** [win] — label_or_input_charge_sign_change (force16) = 0, predicted < 0.5 · The sign of the gain must hold under blind-audit labels and with the re-sent 16k prefix charged as input tokens (0 = no sign change, 1 = sign change).

![label_or_input_charge_sign_change](figures/prediction-3.svg)

- **not met** [kill] — force16_gain_ub90_U (force16 vs one48) = 1.917, predicted < 0.0 · The one-sided 90 percent upper bound of the paired gain is below zero: forcing is clearly worse than continuing on this sample (fires with probability about 0.7 at p_F = 0.05 and 0.1 at p_F = 0.15).

![force16_gain_ub90_U](figures/prediction-4.svg)

- **met** — medium_ktok_ratio_vs_one48 (medium) = 0.1858, predicted < 0.65 · Medium effort must cut mean generated tokens per attempt to under 65 percent of one 48k attempt (a saving of at least 12 ktok of 33.8) for a powered run to be worth running.

![medium_ktok_ratio_vs_one48](figures/prediction-5.svg)

- **met** — medium_valid_rate (medium) = 0.25, predicted > 0.2 · Below about 0.20 the proof validity of medium effort is too low for its token saving to pay (break-even about 0.275 at a 17 ktok saving).

![medium_valid_rate](figures/prediction-6.svg)

- **met** — judge_audit_agreement_forced (force16) = 0.8286, predicted > 0.75 · Judge-audit agreement on forced proofs should match the 0.875 balanced accuracy of the instrument check; below 0.75 forced proofs are graded differently and contrasts are evaluation-sensitive.

![judge_audit_agreement_forced](figures/prediction-7.svg)

- **not met** — heldout_n_req_force16_ub90 (force16) = 1346, predicted < 560.0 · The held-out size 1.96*s_D_ub^2 for a 4 U gain fits the 560 frozen problems; above it the powered run is infeasible on this pool.

![heldout_n_req_force16_ub90](figures/prediction-8.svg)

## 3. Figures from the run

### Accuracy, tokens and utility per policy

![Accuracy, tokens and utility per policy](results/figures/policies.png)

30 problems. Continue-to-48k and forced-at-16k use the same 120 stored attempts (rounds 0-3, one judge reading); medium effort is 60 fresh attempts (2 per problem). **How to read:** Forcing at 16k halves the tokens per attempt but also lowers the strict-valid rate; medium effort uses far fewer tokens, with a strict-valid rate (25.0%) equal to forcing and below continuing (36.7%).

### Accuracy against generated tokens

![Accuracy against generated tokens](results/figures/frontier.png)

Absolute strict-valid rate and ktok per attempt. Fixed caps and RESTART come from the stored 120 attempts; medium effort is fresh. **How to read:** A policy to the left and above another uses fewer tokens and is more accurate.

### Judge scores and length of forced proofs

![Judge scores and length of forced proofs](results/figures/forced_scores.png)

Left, share of judged proofs per score for the 95 forced proofs and the 72 completed stored proofs. Right, histogram of forced proof lengths. **How to read:** Forced proofs are short and most score low; a score of 7 with VALID counts as strict-valid.

## Ruled out on the way

- C-0105 (parked): For hard natural-language proofs in the no-check setting, an early route choice Z in each attempt (Z=1 with probability pi_i on problem i) largely fixes validity: when independent parent prefixes are sampled for problem i and several suffixes are sampled from each prefix, with suffix validity rate q_i1 after route Z=1 and q_i0 after route Z=0 and suffixes independent given the prefix, two suffixes of the same parent prefix have outcome covariance pi_i(1-pi_i)(q_i1-q_i0)^2 across parent prefixes, whereas fresh independent attempts have zero covariance given the problem.
- C-0106 (parked): For hard natural-language proofs in the no-check setting, invalidity accumulates from local unsupported inferences at an approximately constant per-step hazard with no early latent state deciding validity: with M the number of necessary inference steps in the submitted proof, counted under a fixed and reproducible annotation unit, and eps_i the per-step error probability on problem i given that earlier steps are valid, P(V=1|i,M)=(1-eps_i)^M, equivalently exp(-lambda_i*M) with lambda_i=-ln(1-eps_i).
- C-0108 (parked): For hard natural-language proofs in the no-check setting, any pooled association between attempt length or cost and validity arises only because harder problems produce longer attempts and lower validity: among adequately budgeted completed attempts, validity Y is independent of cost K given problem i, so the pooled covariance equals the across-problem covariance Cov_i(p_i, mu_i) of the problem validity rate p_i and the problem mean cost mu_i.
- C-0109 (parked): For our generators on hard natural-language proof sets in the no-check setting, per-problem validity rates p_i pile up near 0 and 1, so that in a two-attempt model in which both attempts on problem i are drawn independently given p_i from the unchanged baseline generation distribution and a no-check selection or stopping rule keeps the valid member of a discordant pair with symmetric within-pair accuracy r, the accuracy gain over a single attempt is at most 100*E[p_i(1-p_i)]*(2r-1) percentage points before token cost; this bound does not cover training, changed budgets, changed generation distributions or allocation over more than two attempts.
- C-0112 (parked): On hard proof problems with a determinate claimed answer (for example 'find all n'), most invalid natural-language proofs from our generators fail because the claimed answer is wrong rather than because a correct answer is poorly justified, so validity factors as V=A*J, with A the correctness of the claimed answer and J the validity of the justification given a correct answer, and P(V=1)=P(A=1)*P(J=1|A=1).
- C-0131 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, among attempts still in their thinking channel at 16k generated tokens, closing the thinking channel at 16k and forcing a proof of at most 6k tokens from the identical token prefix yields a strictly valid proof at least 15 percentage points less often than letting the same trajectory continue to a 48k cap.
- C-0138 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language competition proofs in the no-check setting, the policy that runs fresh attempts sequentially, stops each at b generated tokens, submits the first attempt whose proof message completes and gives up after K attempts, with (b, K) frozen on a development half of problems by maximising replayed mean utility U = 100*accuracy - 0.5*thousands of charged tokens, achieves higher held-out utility than a single 48k-capped attempt and than the matched-cost interpolation of 16k-capped and 48k-capped single attempts, with accuracy reported separately against a noninferiority margin fixed at design.
- C-0141 (killed): For hard natural-language proofs in the no-check setting, running one gpt-oss-20b attempt capped at b_s tokens, submitting its proof if it completes and otherwise running one gpt-oss-120b attempt at a 48k cap, keeps accuracy within a design-fixed noninferiority margin of the 120b single attempt while reducing charged tokens and active-parameter tokens, where per problem the accuracy change is G_s,i(b_s) - F_s,i(b_s)*G_l,i(48k) and the token change is M_s,i(b_s) - F_s,i(b_s)*M_l,i(48k), averaged over problems.
- C-0247 (parked): For gpt-oss-120b at high reasoning effort on hard natural-language proofs with a 48k-token cap and no checker or judge, an abort rule whose signal, checkpoint and threshold are selected on training problems under a frozen bound on aborted possibly-usable submissions saves enough tokens that its reader-independent utility guarantee against full generation, 0.5 times saved thousand tokens minus 100 times the rate of aborted possibly-usable submissions, exceeds +2 utility units on held-out problems, and it saves more tokens than a static token cap held to the same completion-loss bound.
- C-0252 (parked): For gpt-oss-120b on hard natural-language proofs in the no-check setting, a policy that first generates one medium-effort attempt, skips the 48k high-effort attempt when that probe's generated-token count is at or above a threshold fitted on other problems (submitting the medium proof, which is also the fallback when a high-effort attempt truncates), has a label-free conservative utility certificate against one high-effort attempt, L = mean over problems of -0.5 x probe thousand tokens + skip x (0.5 x high-attempt thousand tokens - 100 x high-attempt completion rate), of at least +2.0 utility units.
  - G-0025: The cascade charged 7.9 to 19.3 thousand more generated tokens per problem at every cap (smallest one-sided 95% lower bound +7.7 thousand) and 29% more active-parameter tokens at the 16k cap, because gpt-oss-20b finished only 7 of 60 attempts by 16k and its finished proofs were about 1.19 times as long as gpt-oss-120b's on the same problems, so even perfect routing would not save tokens.
  - G-0026: killed at iter 187 by both voters: Two of the three results could not be read as designed: redesign the judge-precision audit for C-0217 (the strict proof judge's precision on our 45 accepted proofs) so the PI first confirms the 9 proofs Claude already flagged, and redesign the medium-effort test for C-0140 (medium effort at about a fifth of the tokens) with blinded labels per method and a sample size that fits the 560-problem pool; the 20b-to-120b proof cascade C-0141 is killed.
  - G-0033: The per-problem paired utility spread of about 32.7 units on the E-0114 bank means a held-out test of a 2-unit gain needs about 2,100 problems against the 560-problem pool, and the fixed RESTART(16k, 2) cell was already about 14.6 units below one 48k attempt because 23 of 30 problems never finish by 16k tokens.
  - G-0042: The registered Stage-0 CPU screen of E-0142 found a best in-sample guarantee of 0.533 utility units per attempt against the 2.0 gate; the rule's four aborts were all attempts of one problem, the signals separated truncation weakly (AUC 0.55 to 0.62, repeat rate reversed) and a static cap saved nothing, while break-even needs about 6:1 odds (AUC near 0.9) because a wrongly aborted completion costs 100 units against 16 units saved per correct abort at 16k.
  - G-0043: The audited CPU screen E-0143 on 30 stored problems gave a cross-fitted certificate of -3.24 utility units (one-sided 90% upper bound -2.87 against the 2.0 kill threshold) because no threshold ever skipped; only 5 of 30 problems were cap-bound, which caps even a perfect probe at +0.76 units, and the medium-probe length ranked cap-bound problems below others (AUC 0.40).

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6-astra 1) · 71.6k fresh of 505.0k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 1 calls · ≈$1.45 · 2.94M tok | Codex –

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._

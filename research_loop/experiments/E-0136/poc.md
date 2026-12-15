# E-0136 — reminder-gated second attempt versus termination-triggered RESTART on a fresh Euler bank

**HOLD (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0047** (hypothesis, now hypothesized): Decision-relevant information arrives mainly after the acquisition decision: terminal traces distinguish good answers, but information available before buying attempt 2 (F1) poorly predicts whether it pays.
- Tests **C-0237** (solution, now parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, the policy RG1, which buys an independent fresh second attempt whenever the first attempt submitted only after at least one solver reminder or never submitted, and then keeps the submitted attempt with fewer reminders (ties broken by higher end-of-attempt DeepConf top-5 confidence over the last 2,048 tokens, then by the first attempt), has higher mean generated-token utility than termination-triggered RESTART on a fresh bank, because reminder count predicts first-attempt correctness before purchase (93% correct with no reminder versus 70% after one) and the reminder order may resolve discordant pairs better than chance.
- Tests **C-0238** (hypothesis, now parked): For gpt-oss-120b Project Euler attempts in the standard no-check tool loop whose first attempt submitted after at least one solver reminder, the perfect-selector incremental generated-token utility of buying an independent second attempt, E[1_G*(100*(1-Y1)*Y2 - 0.5*K2)], is non-positive, so no selector between the two attempts can make this frozen reminder gate pay.

## 1. What the idea changes

```mermaid
flowchart LR
  P[Euler problem] --> A1[attempt 1 fresh]
  A1 --> C{reminders before submit?}
  C -->|0| K1[answer attempt 1]
  C -->|">=1 or never submitted (changed: RESTART buys only if never submitted)"| A2[fresh attempt 2]
  A2 --> S["select: fewer reminders, then end confidence (changed)"]
  S --> ANS[answer]
  ANS --> M[accuracy, generated + input tokens, U]
```

## 2. Prediction vs result

- **not met** [win] — dU_RG1_minus_RESTART_lo95 (RG1) = -1000, predicted > 1.0 · RG1 beats its measured rival RESTART by more than the useful-effect threshold of +1 utility unit with a problem-clustered interval

![dU_RG1_minus_RESTART_lo95](figures/prediction-1.svg)

- **not met** [win] — frontier_margin_lo95 (RG1) = -1000, predicted > 0.0 · RG1 is not below the upper envelope of the frozen baseline panel and its cost-matched mixtures, RESTART included

![frontier_margin_lo95](figures/prediction-2.svg)

- **not met** [kill] — dU_RG1_minus_RESTART_hi95 (RG1) = 1000, predicted < 1.0 · if even the upper end is under +1 utility unit the reminder gate is not worth a method

![dU_RG1_minus_RESTART_hi95](figures/prediction-3.svg)

- **not met** [win] — oracle_payoff_BG_hi95 (G) = 1000, predicted < 0.0 · even a perfect selector cannot make buying a second attempt after a reminder pay

![oracle_payoff_BG_hi95](figures/prediction-4.svg)

- **not met** [kill] — oracle_payoff_BG_lo95 (G) = -1000, predicted > 0.0 · the perfect-selector payoff is clearly positive, so the gate has rescue value that a selector could capture

![oracle_payoff_BG_lo95](figures/prediction-5.svg)

- **not met** [kill] — dU_RG1_minus_ONE_lo95 (RG1) = -1000, predicted > 2.0 · an attempt-1-information gate reaching +2 utility units over a single attempt is C-0047's own falsifier

![dU_RG1_minus_ONE_lo95](figures/prediction-6.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0034 (parked): Where same-class headroom is established above delta_U = 2.0 U, the frozen cross-fitted free-signal policy family (provenance, log tokens, finish reason, tail confidence where stored, agreement; logistic correctness model; noisy-OR or plurality selector; tau grid) does not convert a useful part of it into held-out utility over the comparator.
- C-0035 (parked): Some free trace signal carries within-problem information that converts a useful part of same-class headroom into held-out utility over the strongest supported same-class comparator.
- C-0043 (parked): On the frozen E-0035 stored panels, does a fixed K=2 provenance acquisition-and-selection rule achieve at least 2.0 U over ONE, and how do its rescue, harm, selection and acquisition-cost components explain that result?
- C-0044 (refuted): Difficulty-only: for a declared stored feature set X (scoped per R1 to features not fixed by failure type, e.g. log tokens and tool calls), attempts within a problem are conditionally exchangeable with equal conditional success probability p_i, and the joint feature vector (X_1,X_2) is independent of the correctness vector (Y_1,Y_2) given problem i, so pooled predictive performance reflects difficulty only.
- C-0045 (parked): K=2 hindsight decomposition of E-0035 headroom: O_2-ONE=E[(1-Y1)Y2(100-c2)_+]; the always-continue perfect-verifier policy AC_2 (buy attempt 2 iff Y1=0) has AC_2-ONE=E[(1-Y1)(100Y2-c2)], a lower bound on the best F1-measurable policy when F1 contains Y1 (not a causal ceiling); O_2-AC_2=E[(1-Y1)(1-Y2)c2]+E[(1-Y1)Y2(c2-100)_+] upper-bounds the hindsight-only part, and B approximates its first term by (q-a)*c_bar.
- C-0046 (parked): Under conditionally independent attempts with success p_i, a selector with symmetric within-pair accuracy r and acquisition cost c_A, the value of buying attempt 2 is 100 p_i(1-p_i)(2r-1)-c_A, inverted-U in p_i; with U-shaped difficulty (plain BB fit, E-0012) difficulty-based gates are bounded by G_band(r)=E[(100 p(1-p)(2r-1)-c_A)_+]. Correlation, gate-dependent selector accuracy or heterogeneous costs change the bound.
- C-0049 (parked): Wrong attempts are visible (not submitted, empty/unparseable final, truncated, or answer not printed by own code) or silent (normal, executed, printed, submitted wrong answer); trace features separate only visible failures from correct attempts, so trace-only conversion is bounded by the visible fraction v of first-attempt errors (TPR <= v+f(1-v)).
- C-0051 (parked): Apparent trace-signal value comes from features that identify a stronger seed block, recipe or continuation state b rather than an attempt-specific correctness advantage: P(Y=1|i,b,X)=p_ib.
- C-0052 (parked): Attempts sharing an execution lineage inherit a latent reasoning state Z whose erroneous values concentrate mass on the same wrong answer, making agreement misleading.
- C-0059 (parked): On stored Euler attempt pairs (170 problems, seeds 1-6) in the no-check setting, first attempts that end in an observable process failure (timeout, truncation, no parsable submitted answer, or code error) are rescued by a fresh second attempt more often than first attempts that submit an answer which turns out wrong, so an observable failure-kind partition of first attempts carries acquisition value that the token-count gate GATE-NC does not capture.
- C-0060 (parked): On eligible stored Euler attempt pairs in the no-check setting, the acquisition opportunity is limited by the keep-the-shorter-attempt selector rather than by the purchase decision: under the prespecified submitted-status partition (answer submitted versus no parsable final answer), the population partition ceiling over keeping the first attempt exceeds 2.0 utility units with the existing tail-confidence selector CONF-TAIL but not with the shorter-attempt selector.
- C-0109 (parked): For our generators on hard natural-language proof sets in the no-check setting, per-problem validity rates p_i pile up near 0 and 1, so that in a two-attempt model in which both attempts on problem i are drawn independently given p_i from the unchanged baseline generation distribution and a no-check selection or stopping rule keeps the valid member of a discordant pair with symmetric within-pair accuracy r, the accuracy gain over a single attempt is at most 100*E[p_i(1-p_i)]*(2r-1) percentage points before token cost; this bound does not cover training, changed budgets, changed generation distributions or allocation over more than two attempts.
- C-0113 (parked): On fresh Euler attempts with gpt-oss-120b, the problem-stratified cause-specific discrete-time hazard of submitting a final answer per 2,000-generated-token bin, estimated from several independent attempts per problem with competing terminations censored for that cause, has a negative slope in elapsed generated tokens.
- C-0114 (parked): On fresh Euler attempts with gpt-oss-120b, a declining pooled submission hazard in elapsed generated tokens coexists with a problem-stratified within-problem slope that is practically negligible, meaning its 95% interval lies inside plus or minus 0.20 log-odds per 8,000 tokens, which is compatible with variation in problem-specific submission propensity producing the pooled decline.
- C-0115 (parked): On MathConstruct attempts with gpt-oss-120b, shorter length predicts correctness within normally completed discordant pairs after controlling for problem identity, rather than only identifying non-submission failures.
- C-0116 (parked): On Euler bases that do not submit within the fixed cap, PHP-style hints increase second-attempt submission probability relative to matched fresh attempts, providing a termination channel for overlap between PHP and RESTART gains.
- C-0132 (parked): On Euler with gpt-oss-120b in the standard no-check setting, for attempts still running at the first completed-message boundary after 16,000 generated tokens, abandoning the attempt for a fresh one gives higher charged utility over the next 8,000 generated tokens than continuing the same attempt, where window utility is 100 times the probability of a correct submission within the window minus 0.5 times the thousands of tokens spent in the window.
- C-0144 (parked): On Euler with gpt-oss-120b in the standard no-check setting, answers produced by a first attempt that is still running after 16,000 generated tokens are correct less often than a fresh second attempt yields a correct answer including its fallback, so a two-attempt restart in which the first attempt is hard-capped at 16,000 tokens (the request's max_tokens is limited to the remaining budget and a length-terminated response is not executed) has higher accuracy and lower fully charged tokens than the same policy at the 38,000-token cap.
- C-0145 (parked): On Euler with gpt-oss-120b in the standard no-check setting, most first attempts that fail to submit terminate before 16,000 generated tokens by stopping after the runner's unsubmitted-message nudges, by the 200-call limit or by an error, rather than by running to the 38,000-token cap, so moving the restart cutoff between 16,000 and 38,000 tokens changes neither accuracy nor tokens materially.
- C-0146 (parked): On Euler and MathConstruct with gpt-oss-120b in the standard no-check setting, a two-attempt policy that hard-caps the first attempt at a cutoff chosen by cross-fitting over problem folds from 8,000 to 38,000 generated tokens, or restarts immediately after an unsubmitted termination, and answers with attempt 2's submission, else attempt 2's last non-empty answer, else attempt 1's last non-empty answer, reaches higher accuracy at no more fully charged tokens than termination-triggered RESTART with the identical fallback and lies above the matched-cost mixture frontier of the frozen measured panel, while its increment over capped ONE at the same cutoff is reported as the value of buying the second attempt in accuracy, tokens and utility.
- C-0152 (parked): On fresh Euler attempts with gpt-oss-120b in the standard no-check setting, the chance of submitting a final answer is a property of each completed tool call, so a token-scale decline in the within-problem submission hazard arises because later calls are longer.
- C-0153 (parked): On fresh Euler attempts with gpt-oss-120b, part of the observed shape of the problem-stratified submission hazard in elapsed tokens is produced by the runner's reminder messages after unsubmitted answers, which allow late second-chance submissions, rather than by the model's progress within an attempt.
- C-0167 (parked): For the unmodified hard-cap submit runner tir_submit.solve on the gpt-oss-120b vLLM server, the per-token sampling distribution given an identical history does not depend on the request's max_tokens, so the outcome of a capped run at any cutoff below 38,000 tokens has the same distribution as the truncation of an independent 38,000-token run, which makes replayed marginal accuracy and token estimates unbiased even though same-seed runs do not reproduce token paths.
- C-0174 (parked): In standard no-check gpt-oss-120b Project Euler tool-loop attempts, it is unknown how often a correct final-answer candidate is available in model-delivered tool output before an incorrect final output, under a candidate definition frozen without gold information; the event supplies hindsight accuracy headroom only for the specified printed-candidate selection class.
- C-0190 (parked): On Euler with gpt-oss-120b in the standard no-check tool loop, starting the fresh attempt at the first attempt's second unsubmitted final message instead of at termination after the fourth message changes generated-token utility over termination-triggered RESTART by 0.245 times 0.5 times the mean tail tokens of never-submitters plus a late-submitter term, because never-submitting attempts save their tail while late submitters, 9% of attempts and 11% correct in E-0107, are replaced by a full new attempt.
- C-0191 (killed): On Euler with gpt-oss-120b in the standard no-check tool loop, answering a never-submitting attempt with the last integer printed by its last non-submit tool cell is correct for at least 4.1% of such attempts, whereas the text fallback scores 0 of 125 in E-0107, because some such attempts printed the right value and lost it before submission, so the utility gain at unchanged tokens is 100 times the never-submitter share times rescues minus harms.
- C-0246 (parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, a fixed cap on the number of tool turns before an attempt is stopped without an answer, set before the first request whose marginal value S_j*(100*h_c(j) - c_j) turns negative (with S_j the chance an attempt reaches request j, h_c(j) its chance of a correct submission there, and c_j its charged cost 0.5*(generated tokens + kappa*prompt length)/1000), raises utility 100*accuracy - 0.5*(generated ktok + kappa*re-sent input ktok) over an uncapped single attempt by at least 1.0 unit at the frozen price kappa = 0.0275, and predicts the best fixed turn cap within 0.3 units without per-price tuning, because re-sent input grows with the square of the turn count and the longest attempts are almost never correct.
  - G-0017: The frozen reader was correct in 0 of 77 candidate-bearing and 0 of 125 never-submitting attempts, giving exactly 0.00 utility gain over one attempt against a +0.25 kill threshold, while the same reader matched gold on 138 of 260 correct attempts, so the reader works but never-submitters do not print their answer.
  - G-0018: killed at iter 151 by both voters: The printed-number fallback for Euler attempts that never submit (C-0191) was killed with zero rescues in E-0117; next, settle the broader printed-answer question (C-0174) with a cheap CPU scan and propose a new modelled early-stopping method for attempts that will never submit, tested on fresh generation.
  - G-0024: On the 510-attempt E-0107 Euler bank, the E-0129 frozen gold-free scan found no resolved gold-equal printed number in any of 249 wrong attempts (upper end 0.0059 per attempt counting 3 log-incomplete attempts as hits, below the registered 0.02 line), a gold-dependent oracle matcher also found none, and the related last-printed-integer fallback was already killed (0 of 125 rescues); further stored-row work on this bank cannot add information, and the result covers this bank only.
  - G-0035: Testing needs attempts in matched execution states, which no stored bank provides, and no live Part A policy pools trace signals across states.
  - G-0036: Parked for lack of an active application; its conditional expected-value identity remains valid when the cost is the expected acquisition cost conditional on the gate's available information.
  - G-0038: Parked because no active method needs this stopped-thread stored-row diagnostic; it was not tested and remains scientifically unresolved.
  - G-0039: Parked because no live acquisition method needs it; the identity remains valid, and only its generated-token approximation of the second-attempt cost would need repricing.

## Model usage

- Running and auditing: Claude 3 calls · ≈$0.36 · 244.6k tok | Codex 3 calls (6-astra 3) · 149.3k fresh of 887.7k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$3.08 · 3.70M tok | Codex 1 calls (6-astra 1) · 62.5k fresh of 454.0k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._

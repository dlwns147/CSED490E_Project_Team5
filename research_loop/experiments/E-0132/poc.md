# E-0132 — token-level confidence signals within Euler pairs on the E-0107 bank, with declared floors for missing top-5 entries

**prediction not met** · audit ✗ failed · 0 GPU-h (measured)

- Tests **C-0053** (hypothesis, now hypothesized): Wrong attempts arise partly from a latent confident shortcut mode (fewer tool calls, higher answer confidence), making effort and confidence signals anti-informative within problems.
- Tests **C-0083** (hypothesis, now parked): Within one-right pairs of standard no-check Euler attempts, the wrong member's final message has higher mean sampled-token log-probability over its retained tokens (at most the first 64) than the right member's, at a problem-weighted rate above 0.5, whereas whole-trace confidence does not show this reversal.
- Tests **C-0084** (hypothesis, now parked): Because lowest-group confidence is a minimum over sliding 1,024-token windows, a longer attempt tends to have a lower value regardless of correctness, so the within-pair lowest-group rate depends on whether the right member is the longer one.
- Tests **C-0089** (hypothesis, now parked): Within standard no-check Euler attempts, tool-call count and content-only final-message confidence each differ by correctness (right attempts make more calls, wrong attempts are more confident) but are conditionally uncorrelated given problem and correctness, so their marginal negative association needs no shared latent shortcut state.
- Tests **C-0207** (hypothesis, now hypothesized): In standard no-check gpt-oss-120b Project Euler tool-loop attempts, wrong answers come mainly from a late struggle mode reached after solver reminders, with more tool calls and lower tail token confidence than the correct attempt on the same problem, so that within problems fewer reminders, fewer calls and higher tail confidence each indicate the correct member of a discordant pair.

## 1. What the idea changes

```mermaid
flowchart LR
  B["E-0107 bank: 510 Euler attempts, token log-probs"] --> L["labels from E-0129 regrade"]
  B --> F["final-message tokens: legacy vs content-only (changed)"]
  B --> W["lowest-group confidence: full vs equal-length (changed)"]
  B --> D["DeepConf top-5 with declared floors F1, F2 (changed)"]
  L --> P["one-right-one-wrong pairs per problem"]
  F --> P
  W --> P
  D --> P
  P --> R["problem-clustered bootstrap rates"]
  P --> C["within-cell calls-confidence correlation"]
```

## 2. Prediction vs result

- **not met** [win] — wrong_higher_rate_content_lo_adj (P1_final_message) = 0, predicted > 0.5 · the adjusted lower bound of the rate at which the wrong member has the higher content-only final-message log-probability exceeds 0.5, so the reversal holds beyond structural tokens

![wrong_higher_rate_content_lo_adj](figures/prediction-1.svg)

- **not met** [kill] — wrong_higher_rate_content_hi_adj (P1_final_message) = 1, predicted < 0.5 · the adjusted upper bound of that rate is below 0.5 with the gate passed, so there is no content-only reversal

![wrong_higher_rate_content_hi_adj](figures/prediction-2.svg)

- **not met** [win] — lgc_shift_lo_adj (P2_lowest_group) = -1, predicted > 0.0 · cutting both members to the same token count lowers the right-member win rate by a positive amount, as the order-statistic model predicts

![lgc_shift_lo_adj](figures/prediction-3.svg)

- **not met** [kill] — lgc_shift_hi_adj (P2_lowest_group) = 1, predicted < 0.0 · the equal-length cut does not lower the right-member win rate, so length does not drive the lowest-group rate

![lgc_shift_hi_adj](figures/prediction-4.svg)

- **met** [win] — abs_rho_within_hi_adj (P3_within_cell) = 0.09262, predicted < 0.3 · the within-cell calls-confidence correlation is inside the equivalence margin, so no shared latent state is needed for the marginal association

![abs_rho_within_hi_adj](figures/prediction-5.svg)

- **not met** [kill] — abs_rho_within_lo_adj (P3_within_cell) = 0, predicted > 0.3 · a within-cell correlation reproducibly outside the margin indicates residual shared structure

![abs_rho_within_lo_adj](figures/prediction-6.svg)

- **not met** [win] — early_right_higher_hi_adj_F1 (P4_early_confidence) = 1, predicted < 0.5 · wrong attempts are more confident early (floored statistic, landmark pairs), as the shortcut reading predicts

![early_right_higher_hi_adj_F1](figures/prediction-7.svg)

- **not met** [kill] — early_right_higher_lo_adj_F1 (P4_early_confidence) = 0, predicted > 0.5 · the right member is more confident early, so the shortcut reading has no support from this signal

![early_right_higher_lo_adj_F1](figures/prediction-8.svg)

- **not met** [win] — term_right_higher_lo_adj_F1 (S1_terminal_confidence) = 0.55, predicted > 0.6 · terminal confidence picks the right member above the 0.60 planning rate under the floored statistic

![term_right_higher_lo_adj_F1](figures/prediction-9.svg)

- **not met** [kill] — term_right_higher_hi_adj_F1 (S1_terminal_confidence) = 0.8833, predicted < 0.6 · terminal confidence stays below the planning rate under the floored statistic

![term_right_higher_hi_adj_F1](figures/prediction-10.svg)

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

- C-0034 (parked): Where same-class headroom is established above delta_U = 2.0 U, the frozen cross-fitted free-signal policy family (provenance, log tokens, finish reason, tail confidence where stored, agreement; logistic correctness model; noisy-OR or plurality selector; tau grid) does not convert a useful part of it into held-out utility over the comparator.
- C-0035 (parked): Some free trace signal carries within-problem information that converts a useful part of same-class headroom into held-out utility over the strongest supported same-class comparator.
- C-0043 (parked): On the frozen E-0035 stored panels, does a fixed K=2 provenance acquisition-and-selection rule achieve at least 2.0 U over ONE, and how do its rescue, harm, selection and acquisition-cost components explain that result?
- C-0044 (refuted): Difficulty-only: for a declared stored feature set X (scoped per R1 to features not fixed by failure type, e.g. log tokens and tool calls), attempts within a problem are conditionally exchangeable with equal conditional success probability p_i, and the joint feature vector (X_1,X_2) is independent of the correctness vector (Y_1,Y_2) given problem i, so pooled predictive performance reflects difficulty only.
- C-0046 (parked): Under conditionally independent attempts with success p_i, a selector with symmetric within-pair accuracy r and acquisition cost c_A, the value of buying attempt 2 is 100 p_i(1-p_i)(2r-1)-c_A, inverted-U in p_i; with U-shaped difficulty (plain BB fit, E-0012) difficulty-based gates are bounded by G_band(r)=E[(100 p(1-p)(2r-1)-c_A)_+]. Correlation, gate-dependent selector accuracy or heterogeneous costs change the bound.
- C-0049 (parked): Wrong attempts are visible (not submitted, empty/unparseable final, truncated, or answer not printed by own code) or silent (normal, executed, printed, submitted wrong answer); trace features separate only visible failures from correct attempts, so trace-only conversion is bounded by the visible fraction v of first-attempt errors (TPR <= v+f(1-v)).
- C-0051 (parked): Apparent trace-signal value comes from features that identify a stronger seed block, recipe or continuation state b rather than an attempt-specific correctness advantage: P(Y=1|i,b,X)=p_ib.
- C-0052 (parked): Attempts sharing an execution lineage inherit a latent reasoning state Z whose erroneous values concentrate mass on the same wrong answer, making agreement misleading.
- C-0082 (parked): Among correctness-discordant pairs of standard no-check attempts in which both members finished normally and submitted a parsable final answer, the member with more tool calls is the correct one at a problem-weighted, tie-adjusted rate above 0.5.
- C-0093 (parked): Given the problem, Euler attempts' tool calls, legacy, content-only and whole-trace confidence are independent of correctness, so the C-0083 confidence reversal is small-sample noise on seeds 14 to 17.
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
- C-0237 (parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, the policy RG1, which buys an independent fresh second attempt whenever the first attempt submitted only after at least one solver reminder or never submitted, and then keeps the submitted attempt with fewer reminders (ties broken by higher end-of-attempt DeepConf top-5 confidence over the last 2,048 tokens, then by the first attempt), has higher mean generated-token utility than termination-triggered RESTART on a fresh bank, because reminder count predicts first-attempt correctness before purchase (93% correct with no reminder versus 70% after one) and the reminder order may resolve discordant pairs better than chance.
- C-0246 (parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, a fixed cap on the number of tool turns before an attempt is stopped without an answer, set before the first request whose marginal value S_j*(100*h_c(j) - c_j) turns negative (with S_j the chance an attempt reaches request j, h_c(j) its chance of a correct submission there, and c_j its charged cost 0.5*(generated tokens + kappa*prompt length)/1000), raises utility 100*accuracy - 0.5*(generated ktok + kappa*re-sent input ktok) over an uncapped single attempt by at least 1.0 unit at the frozen price kappa = 0.0275, and predicts the best fixed turn cap within 0.3 units without per-price tuning, because re-sent input grows with the square of the turn count and the longest attempts are almost never correct.
  - G-0017: The frozen reader was correct in 0 of 77 candidate-bearing and 0 of 125 never-submitting attempts, giving exactly 0.00 utility gain over one attempt against a +0.25 kill threshold, while the same reader matched gold on 138 of 260 correct attempts, so the reader works but never-submitters do not print their answer.
  - G-0018: killed at iter 151 by both voters: The printed-number fallback for Euler attempts that never submit (C-0191) was killed with zero rescues in E-0117; next, settle the broader printed-answer question (C-0174) with a cheap CPU scan and propose a new modelled early-stopping method for attempts that will never submit, tested on fresh generation.
  - G-0024: On the 510-attempt E-0107 Euler bank, the E-0129 frozen gold-free scan found no resolved gold-equal printed number in any of 249 wrong attempts (upper end 0.0059 per attempt counting 3 log-incomplete attempts as hits, below the registered 0.02 line), a gold-dependent oracle matcher also found none, and the related last-printed-integer fallback was already killed (0 of 125 rescues); further stored-row work on this bank cannot add information, and the result covers this bank only.
  - G-0031: The preregistered E-0136 development screen on the stored E-0107 bank found RG1 minus termination-triggered RESTART at -1.46 generated-token utility units (95% interval -2.63 to -0.23, 170 problems, 3 seeds), the gate fires on 85% of attempts so it is nearly always-buy, and even a perfect selector in the reminder cells beats RESTART by only +0.11 units because a second attempt costs about 11.7 thousand tokens; this is a resource decision, not falsification.
  - G-0035: Testing needs attempts in matched execution states, which no stored bank provides, and no live Part A policy pools trace signals across states.
  - G-0036: Parked for lack of an active application; its conditional expected-value identity remains valid when the cost is the expected acquisition cost conditional on the gate's available information.

## Model usage

- Running and auditing: Claude 1 calls · ≈$0.00 · 0 tok | Codex 1 calls (6-astra 1) · 59.8k fresh of 333.5k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 3 calls · ≈$1.23 · 1.55M tok | Codex 2 calls (6-astra 2) · 96.7k fresh of 510.7k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._

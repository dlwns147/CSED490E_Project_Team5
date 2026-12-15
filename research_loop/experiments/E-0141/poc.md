# E-0141 — hazard-priced turn cap vs. uncapped attempt and calibrated turn cap on Euler

**KILL (engine)** · audit ✓ passed · 0 GPU-h (measured)

- Tests **C-0246** (solution, now parked): On Project Euler with gpt-oss-120b in the standard no-check tool loop, a fixed cap on the number of tool turns before an attempt is stopped without an answer, set before the first request whose marginal value S_j*(100*h_c(j) - c_j) turns negative (with S_j the chance an attempt reaches request j, h_c(j) its chance of a correct submission there, and c_j its charged cost 0.5*(generated tokens + kappa*prompt length)/1000), raises utility 100*accuracy - 0.5*(generated ktok + kappa*re-sent input ktok) over an uncapped single attempt by at least 1.0 unit at the frozen price kappa = 0.0275, and predicts the best fixed turn cap within 0.3 units without per-price tuning, because re-sent input grows with the square of the turn count and the longest attempts are almost never correct.

## 1. What the idea changes

```mermaid
flowchart LR
  P[Euler problem] --> L[gpt-oss-120b tool loop]
  L --> T{"requests used > J*? (changed)"}
  T -- no --> L
  T -- yes --> S["stop, no answer (changed)"]
  L --> A[submitted answer]
  H["hazard h_c(j) and cost c_j, problem folds"] --> J["J* = argmax cumulative marginal value"]
  J --> T
  K["calibrated fixed cap (control)"] -.compare.-> J
```

## 2. Prediction vs result

- **met** [kill] — dU_k0275_foldheldout (STAGE0_HAZARD_minus_ONE) = -0.1769, predicted < 1.0 · Stage 0 stop rule: if the problem-fold-held-out gain of the hazard cap over the uncapped attempt at kappa 0.0275 on E-0107 is below +1.0 utility unit, the idea is stopped before any generation (a resource decision; claim status unchanged).

![dU_k0275_foldheldout](figures/prediction-1.svg)

- **no data** [win] — dU_k0275_point (HAZARD_minus_ONE) = –, predicted < 1.0 · On fresh attempts the hazard cap beats the uncapped single attempt by at least 1.0 utility unit at the frozen uniform price kappa = 0.0275.
- **no data** [win] — dU_k0275_lo95 (HAZARD_minus_ONE) = –, predicted < 0.0 · The problem-clustered 95% lower bound of that gain must exceed zero.
- **no data** [win] — accuracy_loss_points (HAZARD_minus_ONE) = –, predicted < 1.0 · The utility gain must not be bought with more than 1 point of accuracy.
- **no data** [win] — dU_k0275_lo95 (HAZARD_minus_CAL) = –, predicted < -0.3 · Noninferiority to the calibrated fixed turn cap: lower 95% bound above -0.3 units. Passing shows useful cap calibration, not a distinct mechanism.
- **no data** [kill] — dU_k0275_hi95 (HAZARD_minus_ONE) = –, predicted < 0.5 · If even the upper 95% bound of the gain over the uncapped attempt is below +0.5 units, the idea is falsified at the frozen price.
- **no data** [kill] — accuracy_loss_lo95 (HAZARD_minus_ONE) = –, predicted < 1.0 · If the lower 95% bound of the accuracy loss exceeds 1 point, the cap sacrifices accuracy and the idea is dead.
_Left out as null / non-numeric in metrics.json: accuracy_loss_lo95 (1), accuracy_loss_points (1), dU_k0275_hi95 (1), dU_k0275_lo95 (2), dU_k0275_point (1)._

## 3. Figures from the run

_None listed in `results/figures.yaml`._

## Ruled out on the way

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
  - G-0017: The frozen reader was correct in 0 of 77 candidate-bearing and 0 of 125 never-submitting attempts, giving exactly 0.00 utility gain over one attempt against a +0.25 kill threshold, while the same reader matched gold on 138 of 260 correct attempts, so the reader works but never-submitters do not print their answer.
  - G-0018: killed at iter 151 by both voters: The printed-number fallback for Euler attempts that never submit (C-0191) was killed with zero rescues in E-0117; next, settle the broader printed-answer question (C-0174) with a cheap CPU scan and propose a new modelled early-stopping method for attempts that will never submit, tested on fresh generation.
  - G-0024: On the 510-attempt E-0107 Euler bank, the E-0129 frozen gold-free scan found no resolved gold-equal printed number in any of 249 wrong attempts (upper end 0.0059 per attempt counting 3 log-incomplete attempts as hits, below the registered 0.02 line), a gold-dependent oracle matcher also found none, and the related last-printed-integer fallback was already killed (0 of 125 rescues); further stored-row work on this bank cannot add information, and the result covers this bank only.
  - G-0031: The preregistered E-0136 development screen on the stored E-0107 bank found RG1 minus termination-triggered RESTART at -1.46 generated-token utility units (95% interval -2.63 to -0.23, 170 problems, 3 seeds), the gate fires on 85% of attempts so it is nearly always-buy, and even a perfect selector in the reminder cells beats RESTART by only +0.11 units because a second attempt costs about 11.7 thousand tokens; this is a resource decision, not falsification.

## Model usage

- Running and auditing: Claude 4 calls · ≈$0.00 · 0 tok | Codex 1 calls (6-astra 1) · 67.7k fresh of 494.1k tok
- The iteration that designed it (shared with any other experiment it designed): Claude 2 calls · ≈$1.27 · 2.60M tok | Codex 1 calls (6-astra 1) · 78.3k fresh of 505.0k tok

_Tokens and calls; ≈$ is an API-equivalent estimate, not a bill._

---
_Built by the engine from `prereg.md`, `results/metrics.json`, `results/figures.yaml`, `concept.mmd` and `audit.json`. Raw report: [exec_report.md](exec_report.md)._

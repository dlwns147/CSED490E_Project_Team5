# Preregistration — First-reminder restart admission screen

- Type: poc; pilot-tier CPU preparation; Part A; standard no-check setting.
- Target claims: C-0181 (first-reminder restart improves fully charged utility).
- Code change: small. Claude adds an event-boundary policy reader and paired analysis using E-0107's existing records. No generator changes or new model calls.
- Depends on: none. E-0107 outputs are exploratory inputs; the ticket does not assume that experiment passes audit.
- Question: Does aborting at the first reminder offer enough fully charged policy benefit to justify a fresh prospective comparison?
- Readiness: source records and policy code were inspected; the new reader and fixtures have not been implemented or executed.

## Machine-readable predictions

```predictions
- claim: C-0181
  role: win
  metric: utility_all_tokens
  group: reminder_restart
  vs: restart
  direction: above
  threshold: 2.0
  why: "More than 2 utility units is the prespecified useful-effect screen under full token charging."
- claim: C-0181
  role: kill
  metric: utility_all_tokens
  group: reminder_restart
  vs: restart
  direction: below
  threshold: 0.0
  why: "A negative pilot mean screens out this fixed policy from immediate prospective follow-up without changing its ledger status."
```

Machine PROMOTE/KILL labels are pilot screening labels only. Confidence intervals, validity, accuracy, and the length comparison determine the next action.

## Hypotheses under test & predictions

| Explanation | Predicted outcome if true | Outcome against the explanation |
|---|---|---|
| C-0181: useful first-reminder restart | Mean fully charged utility improvement exceeds 2 U | Upper interval below 2 U contradicts the useful-effect prediction within the exploratory bank |
| Length supplies the usable signal | The length comparator matches or exceeds reminder restart | Positive reminder-minus-length utility interval favors this particular reminder policy |
| Continued computation is valuable | Aborting loses sufficient accuracy to erase token savings | Accuracy is maintained while total tokens fall |
| Measurement artifact | Boundary or evaluation corrections alter the decision | Decision survives documented corrections |

## Design

- Data: E-0107's 170 Euler problems and seed labels 151–153, as recorded in its execution report. Freeze the existing problem/attempt manifest and input hashes before computing policy outcomes.
- Inputs: `bank_attempts.jsonl`, request-level HTTP logs, event logs, reconstructed response text, configuration, and job records under `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/`.
- Existing implementation reference: `code/e0107_analyze.py`, especially `capped_restart`; use its fallback semantics but independently test event-boundary reconstruction.
- Controlled variables: the recorded model, prompts, sampling configuration, original per-request token caps, tool execution, and reminder protocol.
- Manipulated variable: policy acquisition and stopping decisions applied to complete independent sessions.

### Frozen arms

1. **restart:** Keep a submitted first answer. Otherwise purchase one complete second attempt; select its submitted answer, else its last nonempty answer, else the first attempt's last nonempty answer.
2. **reminder_restart:** At the first completed unsubmitted final message, stop before issuing the reminder-conditioned continuation request and purchase one complete second attempt. Apply the same fallback order, but the first attempt's fallback is restricted to text available at that boundary. If the first attempt never reaches that boundary, follow restart. Never acquire a third attempt.
3. **length_restart:** At a completed-request boundary, if no submission has occurred and cumulative generated tokens exceed a training-fold threshold q, stop and acquire the second attempt. Submitted answers take precedence over stopping at the same boundary. Otherwise follow restart. Fallback uses only retained-prefix text.
4. **one:** Use one complete attempt.
5. **reminder_replace:** Descriptive only: after a reminded first submission, buy attempt 2 and replace only with an unreminded second submission; otherwise follow restart.

The primary measured rival is restart. ONE and the length comparator prevent interpreting an isolated RESTART win as frontier superiority.

### Length comparator calibration

Use five folds formed by sorted original problem IDs assigned cyclically. Fit q using only other folds, without correctness labels. Search the finite set of observed completed-request cumulative lengths plus zero and infinity. Choose the threshold minimizing the absolute difference in total second-attempt purchase rate from reminder_restart; break ties toward the larger threshold. Report the residual rate mismatch.

This matches purchase rates approximately on training problems, not costs. Do not inspect final length to decide an earlier stop.

### Estimator and scope

Average over all ordered distinct attempt pairs within each problem, then weight problems equally. Sessions and overlapping pairs are not independent replications.

Completed-request replay preserves the original requests preceding the boundary; no changed-token-cap replay is used. Missing boundary identities, unavailable prefix fallback text, or unaccounted retries make the affected policy non-identifiable. Do not silently drop problems or impute missing costs as zero.

## Sizing and detectable effect

The smallest useful utility effect is 2 U. The reminder-policy standard deviation is unknown; neither E-0107's cutoff-policy MDE nor its accuracy variance may substitute.

This ticket estimates the contrast and its variance from already-generated data; it authorizes no prospective efficacy run. Claude reports

MDE_U = 2.80 * s_D / sqrt(170),

where s_D is the between-problem standard deviation of the exact pair-averaged utility contrast. Report the paired problem-bootstrap interval and corresponding accuracy precision. For the fitted length comparator, refit its calibration inside every problem bootstrap.

Fresh generation is not authorized by this ticket. A later design must demonstrate MDE_U <= 2 U and MDE no larger than its plausible effect. Additional seeds must not be counted as additional independent problems. Failure of that gate means underpowered, not falsified.

## Known-answer / sanity test

Before reading policy outcomes, execute deterministic fixtures covering:

- Abort immediately before the first reminder-conditioned request.
- A reminder followed by a later correct submission, ensuring that answer is unavailable to the aborted arm.
- A first attempt that never submits, ensuring the second attempt is charged to both policies.
- Empty second-answer fallback, ensuring only the stopped first prefix can be used.
- Submission and length crossing at the same boundary.
- Retries and failed requests before versus after the boundary.
- The exact cost identity C_method - C_restart = H*(S1*K2 - tail).
- A synthetic bank with a planted 3 U mean difference.
- Bootstrap copies of one original problem remaining in the same fold.

Use ten deterministically selected retained attempts for an end-to-end schema dry run. This CPU reader check is not a prospective model dry run.

## Metrics

- Primary screening statistic: paired difference in U_all = 100*accuracy - 0.5*(input_tokens + output_tokens)/1000.
- Required presentation: each arm's accuracy, input tokens, generated tokens, total tokens, active-parameter-token cost proxy, paired differences, and accuracy–cost plot.
- Report accuracy in fractions and percentage points, identifying the baseline and the 170-problem, three-seed bank.
- Report generated-only utility as a sensitivity, never as a replacement for full charging.
- Report method-minus-length utility, actual purchase rates, saved tail costs, additional acquisition costs, rescues, harms, and fallback sources.
- Report available logprobs, finish reasons, truncation, event provenance, retry costs, and failure kinds.
- Separate historical bank-generation expenditure from policy-incurred cost and this ticket's CPU expenditure.

## Evaluation validity

Before interpreting any gain, Claude reviews up to 30 policy-answer disagreements, selected deterministically by problem and attempt keys, including disagreements with the length arm. Retain the problem specification, gold provenance, selected answers, extraction, and adjudication. Agreement among model samples is not independent gold validation.

Correct systematic defects across affected rows. Unresolved gold/specification uncertainty blocks a positive interpretation; report raw and corrected contrasts separately.

## Statistical criterion

Use 2,000 paired problem-clustered bootstrap resamples. Keep every copy of an original problem in the same fold and refit label-free length calibration within each resample. Report 95% intervals; do not treat them as prospective confirmation because the policy was motivated by this bank.

Report the ONE–RESTART mixture only where the method's cost lies between the two endpoint costs; never extrapolate a chord. A fixed-comparator pilot cannot establish superiority over the broader measured frontier.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Mean utility gain >2 U, lower interval >0, accuracy maintained, tokens reduced, and method beats length comparator | Promising accuracy-preserving candidate | None | A, then fresh D |
| Utility passes but accuracy falls | Utility trade-off; project objective unmet | None | A |
| RESTART beaten but length comparator not beaten | Reminder-specific advantage unresolved | None | A |
| Mean utility gain <0 | Negative exploratory screen | None | A |
| Upper interval <2 U | Useful-effect prediction unsupported in this bank | None | A |
| Interval covers both 0 and 2 U | Imprecise | None | A |
| Missing records, invalid fallback, unresolved grading, or budget overrun | Infeasible as evidence | None | A, then D only if cheaply repairable |

## Budget

- Max GPU-hours: 0.
- Max CPU-hours: 2, including fixtures and bootstrap.
- Max wall-clock: 4 hours.
- No model calls, historical-log recovery campaign, or automatic generation extension.
- If the bounded analysis cannot finish, retain partial artifacts and report incomplete.

## Pseudocode

```text
Claude freezes manifest, source hashes, policy definitions, and fold assignment
run deterministic fixtures and ten-record schema dry run
if required event, answer, or cost fields are unavailable:
    report infeasible; stop
reconstruct first-reminder prefixes without reading future answers into them
evaluate fixed policies on ordered distinct session pairs
fit length threshold only on other problems without labels
validate sampled disagreements and propagate justified corrections
aggregate policy outcomes by original problem
bootstrap whole problems, preserving identities and refitting calibration
report accuracy, costs, utility, variance, MDE, and failure categories
emit exploratory screening verdict; change no claim status
```

# Preregistration — Pilot 2: fresh logged Euler bank (noise model for the C-0146 contrast, submission-hazard clocks, input-token charging)

- Type: diagnostic (pilot tier; Part A; standard no-check setting; no claim status can change; decides whether the full bank is admitted, undecided, or not admitted)
- Target claims: C-0152 (submission hazard follows the per-call clock), C-0153 (reminder protocol shapes the hazard), C-0113 / C-0114 (within-problem token slope), C-0145 (early unsubmitted stops), C-0161 (input-token charging); calibrates C-0146 and C-0144.
- Code change: small (event logger additions: call index, tokens per call, final-message versus tool-call, reminder markers, `/detokenize` text and token-id logprobs; the solver is unmodified)
- Depends on: none (generation is independent of Pilot 1; replay arms are labelled conditional, and if Pilot 1 detects a cap-associated change only the cap-38k analyses and the hazard tests are reported)
- Question (one sentence): on 170 Euler problems × 3 fresh seeds, how large are the problem-heterogeneity and sampling parts of the noise of the paired contrast "cutoff-16k restart with fallback minus termination-triggered restart", which submission clock (per call, per token exposure, with call index) predicts held-out submissions best, how sensitive is the token slope to the termination definition, and does charging input tokens change the sign of any frontier gap?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0152: submission is a property of each completed call | Held-out log-likelihood of the per-call model exceeds the per-token exposure model (Δ interval above 0); the call-index coefficient β has an interval containing 0 | Δ interval below 0 (token clock fits better), or β interval excluding 0 (per-call hazard is not constant) |
| C-0153: termination definition changes the token slope | Recoding the first unsubmitted final message as a terminal failure changes the stratified slope by more than 0.20 log-odds per 8k tokens or flips its sign (sensitivity only, no causal reading) | Difference interval inside ±0.10 (expected imprecise: see Design) |
| C-0145: most unsubmitted first attempts end before 16k | More than half of non-submitting first attempts end below 16k by stop, call limit or error | Majority end after 16k (E-0103: 4 of 7, small sample) |
| C-0146 contrast is large enough to test | Projected K = 6 MDE for accuracy ≤ 2.0 points at 170 problems, with the projection interval below 2.0 | Interval entirely above 2.0: not admitted; straddling: undecided |

```predictions
setting: no_check
tier: pilot
kind: calibration
model: gpt-oss-120b (reasoning medium, S0 prompt, unmodified tir_submit.solve, cap 38k)
bank: {euler_problems: 170, seeds: 3, attempts: 510}
reach_probability_16k_euler_range: [0.12, 0.30]
s_D_accuracy_k6_projected_range: [0.07, 0.14]
mde_accuracy_points_k6_projected_range: [1.5, 3.0]
per_call_minus_per_token_loglik: positive
call_index_coefficient_interval_contains_zero: true
nudge_recode_slope_change_abs: above_0.20_or_imprecise
claim_promotion: none
```

## Design
- **Manipulated variable:** the policy applied offline to the same logged attempts: first attempt hard-capped at τ ∈ {8k, 12k, 16k, 24k, 38k} with replay (conditional on C-0167).
- **Controlled variables:** the solver (unmodified `solve()` at the E-0103 commit hash); temperature 1.0, top-p 0.95, 3 reminders, 200-call limit, 64k context; same grader and normaliser as E-0103. Added instrumentation is passive.
- **Fixes carried from E-0103:** text rebuilt via `/detokenize` of token ids (C-0165); token-id logprobs; retried and failed requests charged, not overwritten; per-call events (call index, tokens, tool-call or final message, submit, reminder).
- **Dry run (inside the ceiling, before scaling):** 10 Euler attempts end to end, including one deliberately failed request, checking that retried and failed requests, input tokens and detokenized text are all logged and charged. Scaling starts only after every logged field passes a schema check.
- **Estimator frozen before generation:** the contrast is the all-pairs mean over attempt pairs per problem (3 pairs at K = 3; 15 at K = 6). Problem-clustered bootstrap throughout.
- **Strongest simple baseline:** termination-triggered RESTART with the identical fallback order (attempt 2 submission, else attempt 2 last answer, else attempt 1 last answer), and ONE capped at the same τ. Reference points reported alongside: ONE, ASC-2 (adaptive self-consistency, two samples), PHP (progressive-hint prompting) and ALWAYS-SHORTER from E-0100 (the earlier 1,020-attempt Euler record; labelled unaudited).
- **Model / data:** all 170 Euler problems; seeds 151–153 (checked unused in `results/`; E-0103 used 141–143, E-0100 used 21–26).
- **Seeds / independent items and sizing:**
  - Decision informed: whether to admit the full bank (≈ 14 GPU-h: Euler plus MathConstruct, 6 seeds, plus a direct 16k subset arm).
  - Smallest effect of interest: 2 accuracy points or 2 U.
  - Noise model: Var(D̄_i) = τ² + [4(K−2)ζ₁ + 2ζ₂]/[K(K−1)], where τ² is the persistent between-problem variation of the policy difference and ζ₁, ζ₂ are the pair-level covariances from shared attempts. Prior guess s_D ≈ 0.14 at K = 3 and ≈ 0.10 at K = 6 [SPEC, measured here]. The MDE is 2.80·s_D/√170, about 3.0 points at K = 3 and about 2.1 at K = 6 under that guess. The pilot's own contrasts are calibration, not effect claims.
  - Projection: τ², ζ₁ and ζ₂ are estimated from the K = 3 data and re-estimated in every bootstrap replicate to give an interval for the K = 6 MDE. The fixed-16k calibration and a 5-fold cross-fitted cutoff policy (cutoff chosen on four fifths of problems, applied to the rest) are reported separately.
  - Hazard slope: standard error expected 0.15–0.25 per 8k tokens, so the ±0.20 (C-0114) and ±0.10 (C-0153) bands are probably imprecise; the pilot reports the standard error to size any later bank.
- **Hazard event table and models:** one table of opportunities (turn ends) with outcome in {submit, continue with a tool call, unsubmitted final message, terminal failure: cap, call limit or error}, exposure in tokens since the previous opportunity, and call index. Models: per-call (logit = α_i), per-token exposure (P = 1 − exp(−g_i·exposure)), and per-call plus β·log(call index). All have the same ridge penalty on problem effects (λ = 1.0, frozen before generation), are fit on two seeds and scored on the third (rotated), and are compared on identical held-out opportunities.
- **Termination recode (sensitivity):** primary version makes the first unsubmitted final message a competing terminal failure; the sensitivity version makes it a completion event. The slope change is reported only as sensitivity to the definition.
- **Known-answer / sanity test:**
  - E-0103's hard-cap replay fixtures re-run; 500 of 500 full-state matches required before analysis.
  - Synthetic bank with a constant per-call hazard of 0.15 and no token or call-index dependence: Δ(per-call − per-token) > 0 and β interval containing 0.
  - Synthetic bank with a constant per-token-exposure hazard: Δ < 0.
  - Synthetic bank with a planted call-index decline β = −0.3: recovered with the interval excluding 0.
  - A fixture with a problem that has no training submissions: all three likelihoods finite.
  - A planted headroom of 3 U in a synthetic contrast is recovered inside its interval; a planted τ² and shared-attempt structure is recovered by the K = 6 projection within its interval.

## Metrics
- **Primary (calibration):** τ², ζ₁, ζ₂, the measured K = 3 MDE and the projected K = 6 MDE with its bootstrap interval, for accuracy and for U of C-0146 (fixed τ = 16k) minus RESTART. Hazard: Δ held-out log-likelihood (per-call minus per-token) and β with intervals.
- **Secondary:**
  - accuracy, mean generated ktok, U = 100·acc − 0.5·ktok, and active-parameter tokens (5.1B × generated tokens) for each policy;
  - reach probability at each τ; termination-cause table (stop, call limit, error, cap) by 2,000-token bin; stratified slope (C-0113 / C-0114) with standard error; slope under both recodes;
  - input-token charging at cache coefficients 0, 0.5 and 1 (C-0161): sign of each frontier gap, labelled robust, flips, or imprecise;
  - accuracy and tokens of RESTART and C-0146 next to ONE, ASC-2 and the matched-cost mixture frontier (refit inside each bootstrap replicate).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Projected K = 6 MDE interval entirely ≤ 2.0 points, ΔU point estimate ≥ +1.0 or its upper bound ≥ 2.0, and Pilot 1 shows no detected cap-associated change | The full bank is worth running (precision only; replay still conditional, and the bank must carry a direct 16k subset arm) | none | A, then D for the full-bank preregistration |
| Projected K = 6 MDE interval entirely > 2.0 points, or ΔU interval entirely below 1.0 | Underpowered or too small to matter: not run (not falsified) | none | Park C-0146's accuracy contrast; report the tokens-only frontier from directly observed arms |
| Projected MDE interval straddles 2.0 | Undecided | none | D to buy three more seeds on the same problems (≈ 3.5 GPU-h) and measure K = 6 noise directly |
| Pilot 1 detected a cap-associated change | Replay arms unusable | none | Report only cap-38k analyses and hazard tests; accuracy contrast needs direct arms |
| Per-call Δ above 0 and β interval containing 0 | Per-call model preferred predictively and no call-index decline detected | notes on C-0152 | Design a call-count cutoff policy as a successor |
| Per-token model preferred, or β interval excludes 0 | Token clock preferred, or per-call hazard not constant | notes on C-0152 | Keep token cutoffs |
| Recoded slope differs by more than 0.20 | The slope is sensitive to the termination definition (not a causal reminder effect) | notes on C-0153 | Optionally register a randomized reminder intervention |
| Standard errors too large for any band | Hazard claims imprecise | none | State the size needed |
| Bank incomplete at the ceiling | Incomplete (imprecise, not falsified) | none | Report completed problems |

## Budget
- Max GPU-hours: 4.5 in aggregate, including the dry run, retries and server startup on every GPU used (about 3.7 expected: 510 attempts × ≈ 9.2k generated tokens ≈ 4.7M tokens at ≈ 485 tokens/s ≈ 2.7 h, retries ≈ 10%, dry run ≈ 0.2 h, server loads ≈ 0.25 h per GPU). The bank may be spread over gpu-server GPUs 2–5. Together with Pilot 1 (ceiling 2.0) the overall ceiling is 6.5 GPU-h.
- Max wall-clock: 5 hours.

## Pseudocode
```text
freeze: solver commit hash, client version + max_retries, event logger, /detokenize text, token-id logprobs, estimator, ridge lambda
CPU: re-run E-0103 replay fixtures (need 500/500)
GPU dry run: 10 Euler attempts incl. one forced failed request; schema-check every logged field and charge
GPU: for p in 170 Euler: for s in 151..153: solve(CAP=38k) with logger; charge retries and prefill
replay: for tau in {8k,12k,16k,24k,38k}: truncate each logged attempt under the hard-cap rule (class: conditional)
policies: RESTART(term), C-0146(tau, fallback), ONE(tau); all-pairs contrast per problem
stats: problem-clustered bootstrap for dA, dktok, dU; estimate tau2, zeta1, zeta2; project s_D and MDE at K=6 per replicate; 5-fold cross-fitted tau
hazard: event table of opportunities; fit per-call, per-token exposure, per-call+call-index with frozen ridge; cross-fit by seed; stratified slope (+SE); both recodes
cost: charge input tokens at coefficient 0, 0.5, 1; report sign robustness
write artifacts; release GPUs; clean temp files
```

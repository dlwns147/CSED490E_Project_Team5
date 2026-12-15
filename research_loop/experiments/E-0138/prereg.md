# Preregistration — EFFORT-0: sizing against the registered comparator, census of both arms' completed proofs, and an identification and routing ceiling for the medium-effort contrast (CPU only, design decisions only)

- Type: diagnostic
- Target claims: C-0140 (medium effort versus the best high-effort policy; no status change), C-0233 (observation: medium effort uses 0.19× tokens at higher judged utility), C-0217 (precision), new C-0239 (identification)
- Code change: small
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` and `judge.jsonl` (30 problems × 4 high-effort 48k attempts, 120 attempts; 73 completed)
  - `host/rloop/experiments/E-0114/results/manifest.json` (problem statements)
  - `host/rloop/experiments/E-0124/results/medium.jsonl` (30 problems × 2 medium-effort attempts, 60 attempts, keyed by `pid` and `j`)
  - `host/rloop/experiments/E-0124/results/judge.jsonl` (90 rows with arm medium for the 60 medium attempts: the run must resolve the registered reading per attempt)
  - `host/rloop/experiments/E-0124/results/analysis.json` (arm means, forcing variance components)
  - `host/rloop/experiments/E-0124/results/audit/audit_labels.json` (Claude's 21 earlier blind labels of accepted continued high-effort proofs, plus forced-arm labels)
  - `host/rloop/experiments/E-0124/code/pforce.py` (imported read-only: `restart_perm`, `one_at`, `comp`, `vc_from_pairs`, `pairs_from_d`, `paired_bound`, `parse_judge`, `strict`, `stored_labels`, `stored_attempts`, `load_bank`)
- Start from: `host/rloop/experiments/E-0124/code/pforce.py`. Copy the policy and variance-component functions into `code/effort_size.py` and add the medium arm as a second attempt source. Do not run `pforce.py analyze`: it writes into E-0124's results.
- One-item command: `python3 host/rloop/experiments/<this E-id>/code/effort_size.py --smoke --n-problems 1 --out host/rloop/experiments/<this E-id>/results/smoke`
- Expected fields: `results/design.json` with per-problem per-attempt utility for every arm and comparator, σ_b², σ_wh², σ_wm² with 4,000-draw problem bootstrap intervals, an n-and-cost table, a census table, an identification table and a router-ceiling table.
- Question (one sentence): On the 30 development problems, what is the variance of the paired medium-minus-comparator utility contrast against each frozen high-effort policy, which held-out designs could decide the registered noninferiority test at several planned effects, what does a blind census of every stored completed proof say about the utility contrast, and how much could a perfect-information effort router add?

## Machine-readable predictions
```predictions
- claim: C-0140
  metric: sD_one_high_two_medium
  group: design
  direction: above
  threshold: 35.0
  why: "Shown only: the proxy from E-0124's forcing contrast says the per-problem standard deviation of the medium-minus-one-high-attempt contrast at one high and two medium attempts is 35 to 55 utility units, not the 22.8 of the forcing contrast."
- claim: C-0140
  metric: n_required_at_dev_effect
  group: design
  direction: above
  threshold: 560
  why: "Shown only: the predicted number of problems for 80% planning power at true effect +2.09 (separation 4.09 from the -2 boundary) at one high and two medium attempts exceeds the 560-problem pool."
- claim: C-0239
  metric: census_valid_among_rejected_medium
  group: census
  direction: above
  threshold: 2.5
  why: "Shown only: corpus transfer predicts about 6 of the 45 judge-rejected completed medium proofs are valid; at least 3 makes the medium-minus-high utility contrast move by more than 5 units."
- claim: C-0140
  metric: delta_u_census_medium_minus_one_high
  group: census
  direction: above
  threshold: -2.0
  why: "Shown only: under corpus transfer values the census-corrected contrast is about +9 utility units; at or below -2 would reverse the dev-set direction."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0140's registered test is feasible on the 560-problem pool at an affordable design | n_required(Δ* = 0) ≤ 560 for some design costing at most 13 GPU-hours | no design reaches it; only planning at Δ* ≥ +1 or +2.09 does, or none |
| C-0239: judge scores alone cannot identify the medium-minus-high contrast to ±2 units | census finds at least 3 valid among the 45 rejected medium proofs, or the rejected-valid share differs between arms by at least 0.10 | at most 1 valid among the 45 rejected medium and at most 1 among the 28 rejected high proofs (shift under 2 units) |
| A perfect router has ceiling H ≥ 4 units | the oracle gain from the estimated σ_b² and mean contrast is at least 4 units | H < 4: a router capturing half of it adds less than the 2-unit margin |

## Design
- Manipulated variable: none. Stored rows only.
- Controlled variables: the same 30 problems, the strict judge with the repaired parser, tokens charged as all generated tokens (a truncated high-effort attempt is charged at its cap), the 48k cap for high effort.
- Frozen comparator set (replayable policies, chosen before reading any row; the registered comparator is whichever of these is best on the 280-problem development half of a future held-out design):
  - C0: one high-effort attempt at 48k.
  - C1: best fixed cap c ∈ {8, 12, 16, 24, 32, 48} thousand tokens, choosing c on the 30 problems (optimistic, and labelled so).
  - C2: restart with up to two attempts at cap c ∈ {8, 16, 24, 32}.
  - C3: shortest-of-two (run two attempts, take the first to complete).
  - C4: the matched-token mixture, which is the upper-convex-hull point of the policy replays evaluated at medium's mean charged tokens.
  - Utility is linear in accuracy and tokens, so mixtures cannot beat the best policy on U. They matter only for the token constraint "no more charged tokens than the comparator".
- Strongest simple baseline: C0 (U = 19.77 old-parser, 36.7% validity, 33.80 ktok) and C1.
- Seeds / independent items: 30 problems (clusters), 4 high and 2 medium attempts per problem. Items are problems, not attempts. Within-problem attempts are not replications of a problem.
- Stage-0 checks (abort and report infeasible if one fails):
  1. `medium.jsonl` carries (pid, j) and token counts; the 90 medium judge rows resolve to exactly one registered reading per attempt, and the rule is reported.
  2. The reproduced utilities are 19.77 for C0 under the old parser (44 accepted of 120) and 21.86 for medium; the repaired parser (45 accepted) is also reported. The primary table uses the repaired parser.
- Known-answer / sanity test: simulate 30 problems with planted σ_b = 14, σ_wh = 36 and σ_wm = 43, 4 high and 2 medium attempts, 500 replications. Each component must be recovered within ±25% on average. Then simulate the noninferiority test: at n = (2.80·s_D/(Δ* + 2))², planted effect Δ*, paired problem-clustered bootstrap, power should be Φ(2.80 − 1.645) ≈ 0.88 ± 0.05 (the 2.80 multiplier is conservative for a one-sided test).

Steps:
1. **Variance and sizing (CPU).**
   - Per comparator: d_i = Ū_med,i − Ū_comp,i, with σ_b² (problem-by-arm interaction), σ_wh² and σ_wm² from the attempt-level ANOVA for single-attempt comparators and from the three 2|2 splits for multi-attempt comparators (pforce `vc_from_pairs`), with 4,000 problem-bootstrap resamples.
   - s_D(m_h, m_m) = √(σ_b² + σ_wh²/m_h + σ_wm²/m_m), reported at its point value and its 80% upper limit.
   - n_required = (2.80·s_D/(Δ* + 2))² for Δ* ∈ {−1, 0, +1, +2.09}, and the minimum detectable true effect 2.80·s_D/√n − 2 for n ∈ {109, 560, 669}.
   - Designs (m_h, m_m) ∈ {(1, 2), (1, 4), (2, 4), (4, 4)}. Cost in GPU-hours at 565 tokens/s using the dev token means (high 33.8 ktok, medium 6.28 ktok). "Affordable" means at most 13 GPU-hours. The worst-case comparator (largest s_D) is reported next to the median.
2. **Blind census (Claude).** Claude labels all 112 stored completed proofs not yet read: 24 judge-accepted high, 28 judge-rejected high, 15 judge-accepted medium and 45 judge-rejected medium. They are shuffled across arms and judge outcomes, with arm, judge score, verdict and any length bucket hidden. Reading order is fixed at random up front so that a truncated census is still a random subsample; if the wall-clock cap hits, the report states exactly what was read and uses hypergeometric bounds for the rest. Labels use the OWNADJ-4 rubric (INVALID, BORDERLINE, VALID, CANNOT-DECIDE). Blindness covers metadata only: proof style or length may still leak the arm, and this is reported. Combined with the 21 earlier labels, this covers every completed proof of both arms.
3. **Census-corrected contrast and identification.**
   - A_true,a = Claude-labelled VALID completed proofs divided by all attempts in arm a. Report ΔU_census = medium − each comparator, with a problem-clustered 90% interval, and the separate accepted-only conditional diagnostic.
   - Evaluator error is propagated through a grid of Claude false-valid and false-invalid rates {0, 0.1, 0.2}. If OWNADJ-4's PI adjudications are available they set the grid; this is not a dependency.
   - Report the identification half-width of ΔU_true as a function of the rejected-valid share unknown, and the number of rejected proofs per arm that would have to be read to bound it to ±2 U.
4. **Router ceiling (descriptive).**
   - With estimated mean contrast μ and interaction standard deviation σ_b, the perfect-information router gain is H = μ·Φ(μ/σ_b) + σ_b·φ(μ/σ_b) − max(μ, 0).
   - It is an upper bound that charges no acquisition cost, so a real router would capture a fraction of it. Report H with a problem-bootstrap interval for each comparator.

## Metrics
- Primary: s_D per comparator and design; n_required table; cost table; ΔU_census with interval; census counts per arm and judge outcome; identification half-width.
- Secondary: accepted-only conditional contrast; Claude-labelled precision per arm with exact intervals (descriptive only; 15 against 45 proofs cannot detect a precision difference below about 0.42); router ceiling H; token ratio medium/high; U of C1, C2, C3, C4.

## Decision rule (outcome → next action); design decisions only, no claim status changes
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| ∃ design with n_required(Δ* = 0) ≤ 560 and cost ≤ 13 GPU-h | The registered noninferiority test is feasible as registered | none | P: design the held-out run at that design |
| Feasible only at Δ* = +2.09 (or +1) but not at 0 | A held-out run is a bet on the dev effect surviving; its power at Δ* = 0 is stated | none (design note) | P, and ask the PI whether to buy a probably-imprecise confirm-tier run |
| Infeasible even at Δ* = +2.09 on the pool at cost ≤ 13 GPU-h | The registered test cannot be decided on this pool; this is a design finding, not about medium effort | none (design note; C-0140 stays hypothesized) | P: no GPU run; look for another lever or ask the PI about the pool or margin (a margin change is a decision-rule change, CHARTER §9) |
| Census interval for ΔU excludes −2 from below at Claude error 0.1 | The dev-set direction survives under census labels (descriptive) | none | counts toward the sizing choice above |
| Census interval upper bound below −2 | Medium loses under census labels (descriptive, development set) | none | P: no medium-effort GPU run unless the PI asks |
| Census interval straddles −2, or identification half-width exceeds 4 U | The contrast is evaluation-limited | none (C-0239 evidence) | any held-out design must carry a per-arm labelling budget; report the accuracy and token points side by side rather than a single U |
| Router ceiling H ≥ 4 U | A router has headroom if an answer-time signal exists | none | P: a separate router design with answer-time observables and all acquisition tokens charged |
| Router ceiling H < 4 U | A router capturing half of the ceiling adds under 2 U | none | P: no router PoC from this evidence |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: about 2 hours of CPU plus about 4 hours of Claude blind reading (112 proofs, about 100k tokens). If a stage-0 check fails, the run stops and reports infeasible, not falsified.

## Pseudocode
```
stage 0: key check on medium.jsonl; reading-resolution for the 90 judge rows; reproduce 19.77 / 21.86 (old parser), report repaired-parser values
U_a,i,j = 100*valid - 0.5*T/1000 per attempt; comparators C0-C4 per problem
components (sb2, swh2, swm2) via ANOVA / 2|2 splits; 4,000 problem-bootstrap; s_D per design
n_required over Delta* in {-1,0,1,2.09}; MDE over n in {109,560,669}; cost at 565 tok/s
census: shuffle 112 unread completed proofs across arms; Claude blind labels; merge with 21 prior labels
A_true per arm; DeltaU_census with problem-clustered 90% interval; error grid; identification half-width
H = mu*Phi(mu/sb) + sb*phi(mu/sb) - max(mu,0) per comparator, with bootstrap
unit test: planted components, planted power at n_required
write design.json
```

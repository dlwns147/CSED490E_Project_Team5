# S1 Diagnose: thread T03 (confident-shortcut signals on Project Euler), iteration 36

## Summary

The goal of this stage is to find out whether attempt traces on Project Euler (Euler) carry any information, within a problem, about which attempt is right. If they do, the question is whether that information comes from a hidden "confident shortcut" mode (C-0053) or from something more mundane: a logging artefact, a length artefact, a selection effect, or noise. I propose three experiments, ranked by information gained per GPU-hour.

1. **P1** is a fresh, fully logged Euler panel that discriminates C-0090, C-0084, C-0092 and C-0093.
2. **P2** is a CPU-only audit of the logger code combined with a grader and gold-answer audit of disagreeing pairs. It is cheap and it gates P1.
3. **P3** samples more attempts per problem on a subset, to separate C-0053 from C-0089 and C-0091.

None of these hypotheses has experimental support yet. All predicted outcomes below are derived from the restricted models recorded in iteration 34. The GPU-hour figures are allocations, not measured costs. No method is proposed.

**Notation.** Throughout:
- *Y* is validated correctness (1 = right).
- *N* is the number of tool calls an attempt makes.
- *Q* is the content-only mean log-probability of the final message (higher means more confident).
- *L* is the legacy logger statistic: the mean of at most the first 64 retained final-message log-probabilities, with missing values dropped and the result rounded to 3 decimals.
- *T* is the whole-trace mean log-probability.
- A *discordant pair* is a pair of attempts on the same problem where exactly one is right. W is the wrong member and R is the right member.
- The *wrong-higher rate* for a confidence statistic X is r_X = P(X_W > X_R) + ½·P(tie). A value above 0.5 means wrong attempts look more confident.
- The *more-calls-is-right rate* is s_N = P(N_R > N_W) + ½·P(tie).
- Every rate is averaged within each problem first, then across problems. Intervals come from a bootstrap that resamples whole problems.

**Setting and part.** All three proposals are Part A, standard no-check setting (iii). They are diagnostics only. They change no method and use no checker at answer time.

---

## P1 (top). Fresh fully logged Euler two-attempt panel, endpoints M1–M3

**Target claims.**

| Claim | Short description |
|---|---|
| C-0083 | Stored final-message confidence is higher on the wrong attempt |
| C-0090 | Logger composition: structural tokens inflate the legacy confidence statistic |
| C-0084 | Minimum-window confidence penalises longer traces |
| C-0092 | The finish-and-submit filter distorts the call signal |
| C-0093 | No within-problem trace information on Euler |
| C-0082 | The attempt with more tool calls is the right one (secondary) |

**What is measured.** Every Euler problem (170) gets two fresh attempts from gpt-oss-120b under one frozen recipe. This also controls C-0051 (execution-state composition), because both attempts share the same recipe and session lineage policy. Each attempt keeps full logs: token identities, aligned log-probabilities with no silent missing values, finish reason, truncation flag, complete tool outputs and execution provenance.

- **M1.** The per-problem paired contrast D_i = mean over discordant pairs of [win(L_W, L_R) − win(Q_W, Q_R)]. It is reported together with r_L, r_Q, r_T and the exact structural term h·(μ_s − Q). Here h is the share of structural tokens in the retained slice and μ_s is their mean log-probability.
- **M2.** The minimum-window wrong-higher rate, split by whether the right member is the longer one. A fixed-count comparison controls window positions.
- **M3.** s_N computed two ways: (a) with the finish-and-submit filter, and (b) without it, counting non-finishing members as wrong.

**Predictions.**

| Hypothesis | M1 | M2 | M3 |
|---|---|---|---|
| C-0090 (artefact only) | r_L > 0.5 and r_Q ≈ 0.5; D > 0, and the structural term accounts for the shift | — | — |
| C-0090 (partial) and C-0053 or C-0089 | r_Q > 0.5 and D > 0 | — | s_N > 0.5 in both |
| C-0084 (window-length effect) | — | the two strata differ; ≈ 0.5 at equal window counts | — |
| C-0092 (filter selection) | — | — | filtered ≠ unfiltered (direction not specified) |
| C-0093 (no information) | r_L ≈ r_Q ≈ r_T ≈ 0.5 and D ≈ 0 | ≈ 0.5 in both strata | ≈ 0.5 in both |

These rows differ in at least one cell, so the experiment discriminates between them.

**Power gate (rule 11, computed before the run).**
- The detectable effect is MDE ≈ 2.80·s_D/√n_disc, where n_disc is the number of problems with at least one discordant pair.
- At two attempts per problem and ONE accuracy of about 51.5% on Euler, the expected discordant count is about 170·E[2p(1−p)]. The per-problem spread of p is not known.
- **Cheapest check, zero GPU:** compute the discordance rate from stored Euler seeds 1–6. This must be done before launch.
- If n_disc ≈ 40 and s_D ≤ 0.5, the MDE is about 0.22. The panel can then detect only large reversals, such as r = 0.72 against 0.5.
- **Pre-registered decision.** If the stored-row estimate gives MDE > 0.25, raise the design to 4 attempts per problem. That gives 6 pairs per problem and roughly 2–3× more discordant problems. Do not run the 2-attempt version in that case.

**Known-answer sanity check.** Plant a synthetic panel with the same pair structure in which r_Q = 0.65 and the structural term is fixed. The analysis code must recover both within its interval. It must also return D ≈ 0 when the structural tokens are removed.

**Cost.** About 6–8 GPU-hours at 2 attempts, or about 14 at 4 attempts, on gpu-server. Both are under the 16 GPU-hour cap. These are allocations, not measured costs.

**What each outcome changes in the ledger.**
- **r_Q > 0.5 with an interval excluding 0.5:** C-0093 is falsified, the artefact-only version of C-0090 is falsified, and C-0083 survives in content form. P3 follows.
- **D > 0, r_Q ≈ 0.5, and the structural term accounts for the shift:** C-0090 is supported at the pilot tier and C-0083 is downgraded. T02 is notified if CONF-TAIL (the existing tail-confidence selector) shares this statistic.
- **Every rate inside the equivalence margin:** C-0093 is supported and C-0053 heads toward the graveyard. Its revive condition would be "a ≥4-attempt panel shows dispersion".
- **Intervals too wide to decide:** recorded as imprecise, not falsified (rule 15).

**Baselines reported alongside.** Each is an (accuracy, mean thousands of tokens) point with every request charged:
- ONE (keep the first attempt);
- CONF-TAIL (the existing tail-confidence selector);
- ASC-2 (the project's two-attempt agreement baseline).

---

## P2. Logger-code reading plus a disagreement audit (CPU only, gates P1)

**Targets.** C-0090 (logger composition) and C-0094 (grader or gold-answer errors in Euler discordant pairs). Running the audit first is required by rule 14.

**What is measured.**
- **(a) Logger reading.** Read the logger code path (`poc/lp_session.py` and its writer). Determine whether structural tokens such as `<|message|>` can enter the 64-value slice, and how missing values and rounding are handled.
- **(b) Grader audit.** Audit a random sample of 40 stored Euler discordant pairs, stratified by problem, against complete outputs, gold answers and problem statements.

**Predictions.**

| Hypothesis | Prediction |
|---|---|
| C-0090 | (a) structural tokens can enter the slice |
| C-0090 cannot hold | (a) the slice is content-only by construction |
| C-0094 | (b) material flip rate; the upper bound of the interval reaches a prespecified 10% |
| Not C-0094 | (b) the upper bound is below 10% |

**Known-answer sanity check.**
- For (a), run the slicer on a hand-built message whose structural token positions are known.
- For (b), include 3 planted mislabelled pairs, blind to the auditor.

**Cost.** 0 GPU-hours.

**What each outcome changes.**
- If (a) shows the slice is content-only, the artefact-only branch of C-0090 is falsified and P1's M1 reduces to r_Q alone.
- If (b) shows a material flip rate, every T03 rate must be recomputed on corrected labels before P1 is analysed.
- **Caveat.** Under rule 9, Claude does the labelling. Codex only reviews it.

---

## P3. Four or more attempts per problem on a discordant-rich subset

**Targets.**

| Claim | Short description |
|---|---|
| C-0053 | A latent confident-shortcut mode |
| C-0089 | Separate outcome-linked call and confidence signals, with no shared state |
| C-0091 | A problem-dependent solution route reverses the call signal |

**What is measured.** The covariance Cov(N, Q | problem, Y), and the between-problem dispersion of the per-problem s_N, both under a model of pair dependence. The subset is about 60 problems with stored success rates between 0.2 and 0.8, chosen from stored seeds before any new outcome is seen. Each gets 8 attempts.

**Predictions.**

| Hypothesis | Cov(N, Q given problem and Y) | Dispersion of s_N across problems | Sign tracks a pre-defined route label |
|---|---|---|---|
| C-0053 | < 0; its size is bounded below by α, β and overlap bounds fixed **before** the run | modest | no |
| C-0089 | inside an equivalence region around 0 | modest | no |
| C-0091 | — | exceeds the dependence-adjusted common-rate variance | yes |
| C-0093 | ≈ 0 | no excess | no |

**Prerequisite.** Lower bounds on α (the shortcut state's loading on calls), β (its loading on confidence) and π_y(1−π_y) (the overlap of the shortcut mode within each correctness level) must be fixed before the run, for example from P1's mean contrasts. Without them, a null covariance cannot falsify C-0053. A route label, enumeration versus closed form, must also be fixed per problem from the problem statement alone.

**Known-answer sanity check.** Simulate the binary-state model with α = β = 0.5 SD and π = 0.3. The covariance estimator must recover −αβπ_y(1−π_y) within its interval.

**Cost.** About 12–16 GPU-hours (allocation).

**What each outcome changes.** It separates C-0053 from C-0089 and C-0091. It should run only if P1 rejects C-0093. Otherwise it is wasted.

---

## Why the top proposal beats the others

- **P1 is the only experiment that can contradict the no-information null.** It tests C-0093, the artefact-only and partial versions of C-0090, the window-length effect C-0084 and the filter effect C-0092 at once, on identical trajectories, for about 8 GPU-hours. It also produces the fully logged attempts the directives ask for, which stored rows lack.
- **P2 costs nothing but cannot settle the science by itself.** It is a prerequisite, so it runs first in the same iteration.
- **P3 is uninformative if C-0093 holds.** It also needs strength bounds that only P1 can supply, so it comes strictly after P1.

**Ordering:** P2 (now, CPU) → stored-row discordance count, which fixes 2 versus 4 attempts → P1 → P3 only if P1 rejects C-0093.

## Parking lot

- Prefix-fork persistence (M5) is not runnable, and even if it were, it would not uniquely identify a shortcut mode.
- Test whether the cap-length dependence of C-0092 holds, which needs a second cap arm.
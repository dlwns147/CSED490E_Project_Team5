# Synthesis — iteration 36, Stage S1 (Diagnose), thread T03 (latent confident-shortcut mode on Project Euler)

## Summary

Two candidates, A and B, proposed diagnostics for the T03 thread. T03 owns C-0053: the hypothesis that some wrong attempts come from a latent "confident shortcut" mode, which makes fewer tool calls and shows higher answer confidence. Both candidates converge on one core design. It is a fresh, fully logged, two-attempt-per-problem Euler panel that compares the legacy logger's confidence statistic with a content-only confidence statistic on identical trajectories, plus a cheap CPU-side check of the logger. They differ on ordering, on power gating, and on how far pilot outcomes may move ledger claims. Reviewer R1 preferred B and R2 preferred A. Neither found a fabrication or a citation; neither candidate cites an external paper. The merged design takes B's structure (panel first among GPU work, a stored-row launch gate, a full prediction table, the covariance follow-up) and A's verified logger definitions and claim discipline. It drops B's invalid "2–3×" power claim and B's pilot-driven claim transitions. I am moderately confident this merge is faithful. Nothing here is evidence about the model yet.

**Terms used throughout.**
- Euler: the project's 170-problem Project Euler computation set.
- No-check setting: the standard setting, with no external checker and no self-built test. Gold answers are used only for offline grading.
- Discordant pair: two attempts on the same problem where exactly one is right. W is the wrong member and R is the right member.
- L (legacy statistic): the mean of the first 64 retained final-message log-probabilities. Missing values are dropped first, and **each value is rounded to 3 decimals before averaging** [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py].
- Q: the mean log-probability over the content tokens within that same retained slice.
- T: the whole-trace mean sampled-token log-probability.
- N: the number of tool calls.
- Wrong-higher rate: r_X = P(X_W > X_R) + ½·P(tie). A value above 0.5 means the wrong attempt looks more confident.
- More-calls-is-right rate: s_N = P(N_R > N_W) + ½·P(tie).
- Rates are averaged within each problem first, then across problems. Intervals come from a bootstrap that resamples whole problems.

## 1. Convergent

1. **The fresh paired Euler panel is the central empirical design.** Both candidates propose two independent clean-session attempts per Euler problem under one frozen gpt-oss-120b recipe. Each attempt keeps full logs: token identities, aligned log-probabilities, finish and stop reasons, truncation, tool calls and execution provenance, retries, and session lineage. All request tokens are charged. [INFER]
2. **The primary endpoint is the paired contrast D_i = w(L_W, L_R) − w(Q_W, Q_R)**, with w(x,y) = 1[x>y] + ½·1[x=y]. It is reported together with r_L, r_Q and r_T. Both candidates read the predictions the same way [INFER]:
   - Artefact-only C-0090 (logger composition) predicts r_Q ≈ 0.5 with a positive legacy reversal.
   - A genuine content reversal (C-0083, which says stored final-message confidence is higher on the wrong attempt) predicts r_Q > 0.5.
   - C-0093 (no within-problem trace information) predicts r_L = r_Q = r_T = 0.5.
3. **The structural term is algebraic.** Within the retained slice, L_raw − Q = h(μ_s − Q), where L_raw is L before rounding, h is the structural-token fraction and μ_s is the mean structural-token log-probability. Rounding moves L by at most 0.0005. [INFER]
4. **A CPU-only logger check with known-answer fixtures should come before or alongside the panel.** Both use zero GPU-hours. [INFER]
5. **A known-answer check on planted synthetic panels is required.** A planted ordering must be recovered within its interval. [INFER]
6. **Baselines are reported alongside on the accuracy–tokens trade-off.** The baselines are ONE (keep the first attempt), CONF-TAIL (the existing tail-confidence selector) and ASC-2 (the agreement baseline). U = 100·acc − 0.5·ktok is a secondary summary. [OBS:process/directives.md]
7. **Filtered and unfiltered call rates are both reported.** The filtered rate keeps only attempts that finished and submitted an answer, which bears on C-0092 (the finish-and-submit filter distorts the call signal). [INFER]
8. **C-0053 is not identified by the panel alone.** Both candidates agree on this. [INFER]

## 2. Divergent (survived review)

**From A:**
- **A1. Exact logger facts.** These were verified against the code by both reviewers [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]:
  - The retained slice starts two tokens after `<|channel|>`, so a structural `<|message|>` token can enter it, depending on the returned tokenization.
  - Missing values are dropped before the first 64 values are kept.
  - Rounding is applied per value.
  - Minimum-window confidence uses the negative mean of the top-K log-probabilities (K = 5 by default), over 1,024-token windows with stride 128. This is not the sampled-token probability.
  - The summary does not keep aligned token identities.
- **A2. Content-only confidence over the whole final message is a separate measurement.** Changing the retained range adds a truncation or position effect, so it cannot be compared directly with Q. [INFER]
- **A3. The restricted shortcut-mixture algebra.** Let M ∈ {0,1} be the latent mode and Y be correctness. Assume N = n − αM + ε_N and Q = q + βM + ε_Q, with zero conditional residual means. Then E[N_W − N_R] = −αd and E[Q_W − Q_R] = βd, where d = P(M=1|Y=0) − P(M=1|Y=1). This alone does not imply a specific ranking-rate effect. [INFER]
- **A4. ASC-2 must keep its actual stopping rule,** including any extra attempt it buys. A two-attempt panel cannot silently stand in for it. [OBS:knowledge/claims.jsonl]
- **A5. Pilot results never promote ledger claims.** Outcomes are kept apart as infeasible, imprecise or falsified. [OBS:process/directives.md]

**From B:**
- **B1. Zero-GPU launch gate.** Before launch, compute from stored Euler seeds 1–6 the discordance rate and a stored-row estimate of s_D (the spread of D_i). Then compute MDE ≈ 2.80·s_D/√n_disc. Per the reviews, s_D must be estimated, not assumed ≤ 0.5. [INFER]
- **B2. Secondary endpoints M2 and M3 on the same trajectories.**
  - M2 is the minimum-window wrong-higher rate, split by whether R is the longer attempt. It bears on C-0084 (minimum-window confidence penalises longer traces). It is descriptive only: R2 notes that equal window counts do not guarantee chance rankings.
  - M3 is s_N, filtered and unfiltered (C-0082, C-0092). The two versions are different populations, not a causal filter effect.
- **B3. Grader and gold audit with blinded planted errors** (C-0094, grader or gold errors in discordant pairs). It is moved onto the panel's fully logged outputs because stored rows lack full outputs. An upper bound that reaches 10% means "compatible with a material error", not evidence for it. [OBS:process/directives.md]
- **B4. Follow-up covariance and heterogeneity experiment (P3).** It estimates Cov(N, Q | problem, Y) and the between-problem dispersion of s_N on a preselected subset with 8 attempts per problem, to separate C-0053 from C-0089 (separate signals with no shared state) and C-0091 (a problem-dependent route reverses the call signal). The reviews add these repairs: identification assumptions stated in advance, a reliability check on the route label, conclusions restricted to the selected population, and a rule for missing cells. It is not prereg'd this iteration (see Section 5). [INFER]

## 3. Conflicts

| Conflict | Position A | Position B | Cheapest resolving action | Cost |
|---|---|---|---|---|
| What ranks first | The CPU logger replay ranks first; it is instrument-only | The panel ranks first; the CPU work is a same-iteration prerequisite | Not a scientific disagreement. Running the replay and the stored-row gate in parallel (both CPU) removes the ordering question | <2 CPU-hours |
| Is P2(a), "can structural tokens enter the slice?", still open? | Inclusion depends on real tokenization | Proposed as an open code-reading question | R1 says the code alone settles that inclusion is *possible*. Whether `<|message|>` is *actually* at that position needs ~20 real returned sequences checked | ~0.1 GPU-hours, or the first panel rows |
| Should C-0053 be retired if pooled rates are near 0.5? | No; pooled rates cannot establish conditional independence | B proposes heading C-0053 to the graveyard, and P3 runs only if C-0093 is rejected | R2: heterogeneous effects can cancel in pooled rates. Resolved by the panel's per-problem dispersion estimate of s_N and r_Q, without a pooled-null retirement rule | No extra cost; it is part of the panel analysis |
| Does 4 attempts give "2–3× more discordant problems"? | — | Claimed | An algebraic check settles it. The eligibility ratio is (1 − p⁴ − (1−p)⁴)/(2p(1−p)) = 2 − p(1−p) ≤ 2. B's claim is wrong; the stored-row gate gives the real numbers | Zero |

## 4. Dropped

- **B's illustrative power numbers** (n_disc ≈ 40, s_D ≤ 0.5, MDE ≈ 0.22). Both reviewers rejected them. D_i lies in [−1, 1], so s_D is unconstrained by that bound, and precision for D is not precision for a single rate. Replaced by the computed stored-row gate.
- **B's "2–3× more discordant problems" at 4 attempts.** Algebraically wrong: the ratio is at most 2.
- **B's definition of L as a rounded mean.** It contradicts the code, which rounds per value. Replaced by A's definition.
- **B's pilot-tier ledger transitions** ("C-0093 falsified", "C-0090 supported at the pilot tier", "C-0083 downgraded", "C-0053 heads to the graveyard"). These break directive 12-03, under which pilots never promote claims. They are rephrased as triggers for a confirm-tier run.
- **B's rule "P3 is wasted unless P1 rejects C-0093".** R2 flagged it as invalid because heterogeneity can hide under a pooled null. Dropped as a rule; P3 stays deferred for budget reasons only.
- **Prefix-fork persistence (B's parking lot).** It cannot be run in the current harness.

## 5. Ranked shortlist

1. **E-0053: pilot fresh, fully logged two-attempt Euler confidence panel.** This is the only design that yields a new observation able to contradict C-0093 and artefact-only C-0090. It also produces the full logs the directives ask for. It is gated by a zero-GPU computed MDE.
2. **E-0054: logger replay plus stored-row power gate (CPU).** It validates the instrument the panel's endpoint depends on and computes the panel's MDE. It produces no model observation by itself.
3. **Deferred: the P3 covariance and heterogeneity follow-up.** It needs bounds on α, β and the mode overlap, which only the panel can motivate. It also needs a route-label reliability check.

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0090","notes":"Code inspection in iteration 36 confirms the legacy confidence slice starts two tokens after <|channel|>, so a structural <|message|> token can enter it depending on tokenization; each retained log-probability is rounded to 3 decimals before averaging. Whether structural tokens actually occur in real returned sequences is still unmeasured and will be read from the E-0053 panel logs."}
{"op":"update","id":"C-0053","notes":"Iteration 36: pooled within-pair rates near 0.5 cannot retire the latent shortcut-mode hypothesis, because problem-dependent effects can cancel; any retirement requires a confirm-tier panel that also bounds between-problem dispersion. Covariance test deferred until panel results give bounds on the call and confidence loadings."}
{"op":"update","id":"C-0084","notes":"Iteration 36: minimum-window confidence uses negative mean top-5 log-probabilities over 1,024-token windows with stride 128, not sampled-token probabilities; equal window counts do not by themselves imply chance ranking, so E-0053 reports the length-stratified window rate descriptively only."}
```

```concept
flowchart LR
  P[Euler problem, 170] --> A1[attempt 1, full logging]
  P --> A2[attempt 2, full logging]
  A1 --> G[offline gold grading + audit]
  A2 --> G
  G --> DP[discordant pairs W vs R]
  DP --> L["legacy L: per-value rounded, retained slice"]
  DP --> Q["content-only Q (changed: structural tokens removed)"]
  L --> D["D = w(L_W,L_R) - w(Q_W,Q_R)"]
  Q --> D
  DP --> N[tool-call rate s_N, filtered / unfiltered]
```

~~~prereg
# Preregistration — E-0053: Pilot fresh fully logged two-attempt Euler confidence panel

- Type: discriminative (PILOT tier; never promotes claims)
- Setting: (iii) no check, standard. Part A.
- Target claims: C-0083, C-0090, C-0093 (primary); C-0082, C-0084, C-0092 (secondary, descriptive); C-0094 (audit)
- Depends on: none at the queue level. The internal launch gate is the stored-row MDE computation in step 0, which is also reported by E-0054.
- Question (one sentence): On fresh, fully logged Euler attempt pairs in the no-check setting, is the wrong member's higher legacy final-message confidence explained by the logger's slice composition (structural tokens and per-value rounding), or does content-only confidence also rank the wrong member higher?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0090 artefact-only (logger composition explains the reversal) | r_L > 0.5, r_Q within 0.5 ± MDE, mean D > 0, and mean structural term h(μ_s − Q) for W minus R accounts for D within its interval | r_Q's interval excludes 0.5, or D ≈ 0 |
| C-0083 content form (wrong attempts genuinely more confident) | r_Q > 0.5 with bootstrap 95% interval excluding 0.5 | r_Q interval includes 0.5 |
| C-0093 (no within-problem trace information) | r_L, r_Q, r_T and s_N all have intervals containing 0.5, and per-problem dispersion is no larger than the binomial dispersion expected under a common rate | any rate interval excludes 0.5, or excess dispersion |
| C-0082 (more calls on right attempt; secondary) | filtered s_N > 0.5 | s_N ≈ 0.5 |
| C-0084 (window-length penalty; descriptive) | minimum-window wrong-higher rate differs between "R longer" and "R shorter" strata | no stratum difference |

A pooled null does not retire C-0053, because heterogeneous effects can cancel.

## Design
- Manipulated variable: none at generation. The analysed contrast is the confidence statistic: legacy L versus content-only Q on the same retained slice.
- Controlled variables: one frozen gpt-oss-120b recipe identical to the stored Euler S0 seed recipe (same prompt, tools, sampling temperature, max tokens and tool-call cap, copied verbatim from the stored-run config into the manifest before launch). Clean session per attempt. Fixed problem manifest and generation order.
- Strongest simple baseline: ONE (keep attempt 1). Also reported: CONF-TAIL on the same trajectories (only if its implementation matches), and ASC-2 with its real stopping rule (reported from its measured run if the panel cannot reproduce that rule).
- Model / data: gpt-oss-120b, Euler 170 problems, 2 attempts each, gpu-server GPUs via `python -m rloop job`.
- Seeds: 2 independent attempts per problem (attempt seeds 1001, 1002). These are independent sessions, not continuations.
- Logging: token ids, aligned per-token sampled log-probabilities and top-5, finish/stop reason, truncation flag, complete tool outputs and execution provenance, retries, session lineage, and per-request token counts. Missing log-probabilities are counted and reported, never silently dropped.
- Eligibility: problems with at least one discordant pair after grading. An attempt whose retained slice has no content tokens is excluded from the Q endpoint and the exclusion is counted.
- Known-answer / sanity tests:
  1. A synthetic panel with the real pair structure, planted r_Q = 0.65 and a fixed structural term, must be recovered within its interval.
  2. Removing structural tokens must make D ≈ 0 on the synthetic panel.
  3. E-0054's logger fixtures must pass on the analysis code.
- Evaluation audit (rule 14): Claude audits a simple random sample of 30 discordant pairs (or all of them if fewer) against full outputs, gold answers and problem statements, with 3 blinded planted mislabels. Unresolved labels stay unresolved and are excluded and reported.

## Metrics
- Primary: mean over eligible problems of D_i = w(L_W,L_R) − w(Q_W,Q_R), with r_L, r_Q, r_T reported separately. Each has a 95% bootstrap interval resampling problems (10,000 resamples).
- Step 0 launch gate (computed, before any GPU): from stored Euler seeds 1–6, estimate the eligible fraction and s_D using stored L and the best available proxy. Compute MDE = 2.80·s_D/√n_disc, separately for D and for r_Q.
  - If MDE_rQ > 0.15 (i.e., an r_Q of 0.65 would not be detectable), do not launch the 2-attempt design. Record the gate result and recompute for 4 attempts per problem, using the dependence-adjusted variance of pair averages (6 pairs per problem are not 6 independent observations).
  - Launch only if that design fits 16 GPU-hours on measured throughput from a 5-problem timing run.
- Secondary: M2, the minimum-window wrong-higher rate by length stratum (descriptive). M3, s_N filtered (finished and submitted only) and unfiltered (non-finishing counted as wrong), reported as two populations. Per-problem dispersion of r_Q and s_N. Arm points (accuracy, mean fully charged ktok) and U for ONE, CONF-TAIL and ASC-2. Audit flip rate with its interval.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| r_Q interval excludes 0.5 (above) | Content-level reversal; artefact-only C-0090 contradicted at pilot tier | none (pilot) | CONFIRM-tier prereg of the panel; then P3 covariance design |
| D > 0, r_Q within 0.5 ± MDE, structural term accounts for D | Logger composition is the likely driver | none (pilot) | CONFIRM tier; notify T02 if CONF-TAIL shares the transformation |
| All rates within 0.5 ± MDE and no excess dispersion | Compatible with no information | none; C-0053 NOT retired | S2 re-ranking; consider a 4-attempt dispersion design |
| Intervals wider than the gate allowed | imprecise | none | S6 redesign |
| Logging fields missing or gate not computable | infeasible | none | fix the instrument |
| Audit flip-rate upper bound ≥ 10% | labels may be unreliable | none | recompute all T03 rates on corrected labels before interpreting |

## Budget
- Max GPU-hours: 16 (hard stop). Allocation: about 8 for 2 attempts; measured throughput is required before launch.
- Max wall-clock: 24 h.

## Pseudocode
```
# step 0 (CPU)
stored = load_euler_seeds(1..6); n_disc, sD = discordance_and_sd(stored)
if 2.80*sD_rQ/sqrt(n_disc) > 0.15: write_gate_report(); stop_or_redesign_4att()
time5 = timing_run(5 problems); assert projected_gpu_h <= 16
# generation
for prob in manifest: for s in (1001,1002): run_attempt(prob, seed=s, full_logging=True)
grade_offline(); audit(sample=30, planted=3)
for problem with discordant pair:
    L = mean(round(lp,3) for lp in first64(dropna(slice_after_channel+2)))
    Q = mean(lp for tok in same_slice if not structural(tok))
    D_i = w(L_W,L_R) - w(Q_W,Q_R)
report bootstrap_by_problem(D, rL, rQ, rT, sN_filt, sN_unfilt, M2, dispersion)
report arms(ONE, CONF-TAIL, ASC-2): acc, ktok, U
```
~~~

~~~prereg
# Preregistration — E-0054: Exact logger replay and stored-row power gate (CPU)

- Type: diagnostic (instrument validation; PILOT tier)
- Setting: (iii) no check. Part A. 0 GPU-hours.
- Target claims: C-0090 (prerequisites only); launch gate of E-0053
- Question (one sentence): Does a reimplemented confidence statistic reproduce the legacy logger exactly, how much can structural tokens and per-value rounding move it, and what MDE would the E-0053 panel have on Euler?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Reimplementation matches the logger | Zero reconstruction error on all fixtures (beyond floating-point error) | Mismatch on some fixture class → the E-0053 L endpoint is blocked until fixed |
| Structural-composition identity (algebra) | L_raw − Q = h(μ_s − Q) exactly on synthetic fixtures; abs(L − L_raw) ≤ 0.0005 | Violation indicates a bug in the harness |

Outcomes validate the instrument only. They neither support nor falsify C-0090 as an explanation of real errors.

## Design
- Manipulated variable: synthetic responses (structural fraction h, missing log-probabilities, retention boundary at 64, rounding ties, interrupted completions).
- Controlled variables: the logger code `~/SJ/POSTECH/nlp/poc/lp_session.py`, unchanged.
- Strongest simple baseline: the legacy logger itself, used as the oracle.
- Model / data: synthetic fixtures; stored Euler S0 seeds 1–6 for the gate.
- Seeds: 3 random fixture seeds plus the deterministic boundary cases.
- Known-answer test: with h = 0, L_raw = Q. With identical content values and h ∈ {0.02, 0.05, 0.10}, μ_s = −0.001, the recovered shift equals h(μ_s − Q).

## Metrics
- Primary: max absolute reconstruction error. The count of pairwise-ordering changes caused by (a) structural inclusion and (b) rounding, separately.
- Secondary: stored-row n_disc, s_D and the MDE for D and r_Q at 2 and 4 attempts (dependence-adjusted). Handed to E-0053 step 0.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Exact reconstruction, MDE_rQ ≤ 0.15 | Instrument and power OK | none | launch E-0053 at 2 attempts |
| Exact reconstruction, MDE_rQ > 0.15 | Underpowered at 2 attempts | none | E-0053 uses the 4-attempt variant if it fits 16 GPU-h, else redesign |
| Reconstruction fails | Implementation mismatch | none | repair before E-0053 |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 CPU-hours

## Pseudocode
```
for fx in fixtures: assert abs(reimpl_L(fx) - legacy_logger(fx)) < 1e-9
check identity L_raw - Q == h*(mu_s - Q); check abs(L - L_raw) <= 5e-4
count ordering flips from structural inclusion and from rounding
stored = load_euler_seeds(1..6); report n_disc, s_D, MDE(2 att), MDE(4 att, clustered)
```
~~~

```brief
**What changed.** Nothing new was measured. Both models now agree on one concrete, power-gated experiment that can tell whether "wrong Euler attempts look more confident" is real or a logging artefact.
**Question.** On Project Euler, does the model's final-message confidence really run higher on wrong attempts than on right ones? Or does the old logger cause this, by mixing formatting tokens into the confidence average and rounding each value?
**Result.** Two experiments are queued.
- First, a CPU-only check (no GPU) confirms we can reproduce the logger exactly. It also computes, from stored Euler runs, the smallest effect a new panel could detect.
- If that check passes, a fresh panel runs two fully logged attempts on each of the 170 Euler problems, about 8 GPU-hours with a 16-hour cap. It compares the old confidence statistic with a cleaned, content-only one.

Both are pilots and will not change any claim's status.
**Why we think so.** Reading the logger code confirms that formatting tokens *can* enter the confidence slice and that each value is rounded before averaging. Everything else is reasoning only.
**What would prove it wrong.** The artefact story is wrong if content-only confidence still ranks the wrong attempt higher, with a 95% interval above 0.5. The real-signal story is wrong if the difference disappears once formatting tokens are removed.
**Disagreements.** The two models disagree on two points:
- whether the CPU check or the panel should rank first;
- whether near-chance overall rates could retire the "confident shortcut mode" idea. The synthesis says no, because effects that differ between problems can cancel out.
**Next.** Run the CPU check (about 2 hours), then the panel (about 8 GPU-hours) if the computed detectable effect is 0.15 or smaller.
```
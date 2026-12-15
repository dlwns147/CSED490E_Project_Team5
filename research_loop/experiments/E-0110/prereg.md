# Preregistration — T08 S0: fresh no-check reader panel (text vs canonical reader) on MathConstruct

- Type: discriminative (pilot tier; Part A; standard no-check setting; fresh generation)
- Target claims: C-0133, C-0134, C-0135
- Code change: small (a generation wrapper with a plain prompt, no TS.OWN self-test instruction and no parser feedback, full submission logging; the CPU reader replay)
- Depends on: none
- Question (one sentence): In the genuine no-check setting, does reading answers as reference-free canonical objects instead of whitespace-stripped boxed text raise ASC-2's agreement-stop rate and lower its tokens, and are the newly merged pairs true equivalents?

## Machine-readable predictions
```predictions
- claim: C-0133
  role: win
  metric: stop_rate
  group: ASC2_G
  vs: ASC2_T
  direction: above
  threshold: 0.10
  why: "the text reader splits identical constructions often enough to change the baseline"
- claim: C-0133
  role: kill
  metric: stop_rate
  group: ASC2_G
  vs: ASC2_T
  direction: below
  threshold: 0.05
  why: "the text reader is not what makes agreement rare"
- claim: C-0134
  metric: stop_rate
  group: ASC2_G
  direction: below
  threshold: 0.35
  why: "agreement stays rare under a sound reader; counted only if the residual-split audit finds distinct objects"
- claim: C-0135
  metric: inequivalent_share_new_merges
  group: ASC2_G
  direction: above
  threshold: 0.10
  why: "a gain built on false merges is an evaluation artifact"
```

## Hypotheses under test & predictions
| Hypothesis | Predicted if true | Predicted if false |
|---|---|---|
| C-0133 (reader splits) | ΔA ≥ 0.10, lower limit > 0; exact ΔTok = −mean[(A_G−A_T)·L3] | ΔA upper limit < 0.05 |
| C-0134 (distinct constructions) | A_G < 0.35 and audit finds most separated valid-looking pairs are distinct objects | A_G lower limit > 0.5, or audit finds them equivalent (residual splitting) |
| C-0135 (artifact) | at least 10% of new merges inequivalent | audited upper bound < 5% |

## Design
- **Data.** Fresh gpt-oss-120b generation, 276 MathConstruct instances, K = 4 seeds, plain prompt with no self-test instruction and no parser feedback. Cost accounting follows P03 (all generated tokens charged). Logged per attempt: full submitted string, executing request index, finish state, cumulative tokens at submission.
- **Manipulated variable.** The reader. T is whitespace-stripped boxed text. G is balanced last-box extraction, then E-0104's frozen validating public-schema reader, then sorted-key JSON. Type and depth come from public text only. The primitive-type manifest is hashed before any agreement is computed.
- **Controlled.** Same attempts, same rotations, same ASC-2 rule (stop on equal non-empty reads, else a third attempt and the latest non-empty read).
- **Baselines.** ASC2_T on the same panel. ONE and short-1@4 from the same panel, reported with accuracy, tokens and U. P03's OWN-EF numbers are a different setting and are not used as baselines.
- **Frozen before outcomes:** this panel is primary. Feedback-assisted comparisons are secondary whatever their size.
- **Power.** The stop-indicator difference is label-free. Compute the paired source-problem clustered bootstrap SE of ΔA on the first seed-pair before labels, and MDE = 2.80·SE. If MDE > 0.10, the run is a descriptive pilot with no status decision, and K is raised only if it fits the budget. The accuracy difference is secondary and probably imprecise.
- **Merge audit (C-0135).**
  - Units are (instance, unordered pair of complete outputs) merged by G and not by T.
  - Inferential bound: a frozen uniform random sample (seeded before looking) of up to 60 units, adjudicated by Claude against the public specification. Discordant benchmark labels are adjudicated, not counted automatically.
  - Report the finite-panel identification interval [e/N, (e+u)/N], with every unreviewed pair unresolved. If discordant pairs are reviewed separately, stratify and combine stratum bounds.
- **Residual-split audit (C-0134).** Claude adjudicates up to 30 random pairs that both readers separate yet look valid, including order-only differences. Unresolved identity is reported separately. C-0134 stays unresolved if distinct objects cannot be established.
- **Known-answer tests.** E-0104 fixtures pass at 100%. A planted pair `\boxed{\{\frac{1}{2},1\}}` versus `\boxed{\{ \tfrac12 , 1\}}` is merged by G while T reads the first as empty. A synthetic panel with planted ΔA = 0.15 is recovered within its CI.

## Metrics
- **Primary:** ΔA (stop rate, G minus T) and ΔTok (k), with clustered 95% CIs; ΔTok by the exact identity above.
- **Secondary:** Δaccuracy, ΔU, A_G against the p_i² floor, agreement precision against ONE, the audit intervals, the share of T-empty, G-nonempty reads.
- **Traces:** extraction failures by kind, finish states and truncation of attempts in merged pairs, third-attempt lengths, ONE accuracy under the plain prompt.

## Decision rule
No claim status changes from this pilot; outcomes are recorded and the follow-up chosen.
| Outcome | Interpretation | Next stage |
|---|---|---|
| Fixtures or manifest fail | infeasible | D |
| ΔA ≥ 0.10, lower limit > 0, merge bound < 5% | reader split real and safe | A; T05 re-measures ASC-2 with G; confirm tier |
| ΔA upper limit < 0.05, audit finds distinct objects | agreement rare because constructions differ | A; inform T06 on majority reward |
| ≥ 10% of new merges inequivalent | reader gain is an artifact | A; G not adopted |
| otherwise | imprecise | A; report |

## Budget
- Max GPU-hours: 2.0 on gpu-server (276 × 4 attempts; reduce K to 3 if the 10-row dry run projects over budget); CPU replay ≤ 2 h; Claude adjudication ≤ 90 pairs.
- Max wall-clock: 5 h

## Pseudocode
```
dry run 10 rows -> check logging fields and projected GPU-h
generate panel (plain prompt, no feedback), log full submission + request idx + finish + cum tokens
assert E0104 frozen hashes; build and hash manifest_276
aT=text(final); aG=canon(valid_reader(balanced_box(final)))
ASC-2 under T and G per rotation -> stop indicators, tokens, correct
mde = 2.8*SE(paired clustered dA) before labels
audits: uniform sample of new merges; residual-split sample
bootstrap B=20000 clustered by source -> metrics.json groups ASC2_T, ASC2_G, ONE, short1@4
```

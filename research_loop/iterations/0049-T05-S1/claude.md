# T05 · Stage S1 — Diagnostic designs for the RESTART frontier question (C-0100)

## Summary

I read the RESTART scoring code (`poc/restart_confirm.py`), the solver (`poc/tir_submit.py`, `poc/tir_native.py`), the E-0100 scoring log and the P01 pilot notes. E-0100 is the fresh Euler RESTART confirmation (gpt-oss-120b, seeds 21–26). Four facts from that reading change the design: [OBS:poc/tir_native.py] [OBS:poc/restart_confirm.py]

1. **The RESTART cap does nothing.** The solver already stops every attempt at `CAP = 38000` generated tokens, so on Euler RESTART simply means "start a fresh second attempt when the first did not submit." [OBS:poc/tir_native.py]
2. **E-0100's utility gain is only +0.78 U.** RESTART − ONE is +2.65 accuracy points for +3.75 thousand tokens, so U = 100·0.0265 − 0.5·3.75 ≈ +0.78. Here ONE means keeping one attempt and U = 100·acc − 0.5·ktok. About 8 artifactual rescues among the 1,020 rotations would erase it. [OBS:host/rloop/experiments/E-0100/results/jobs/score_20261202192942.log] [INFER]
3. **The MathConstruct half of C-0100 rests on rows from the self-test setting.** P01's MathConstruct RESTART point (+1.78 points over ONE) used the stored OWN-EF rows. The OWN instruction tells the model to write a function that tests the stated conditions, run it, and submit only if it passes. That is setting (ii), a self-built test, not the standard no-check setting. [OBS:poc/tir_submit.py:89] [OBS:host/rloop/pilots/P01/README.md]
4. **Lower caps can be replayed exactly from stored rows.** Generation up to token t does not depend on `max_tokens`, so an attempt that submitted at T tokens would have submitted under any cap ≥ T, and would have been cut at t (costing t) under any smaller cap. Every lower-cap and extra-attempt policy can therefore be scored from `out_tokens` and `finish` alone. [INFER]

I propose three experiments, ranked by information per GPU-hour:

| Rank | Experiment | GPU-h |
|---|---|---|
| 1 | Accounting and failure-kind audit of E-0100 (C-0118) | 0 |
| 2 | Within-problem submission-hazard test (C-0113 vs C-0114) | 0 |
| 3 | Fresh standard-setting MathConstruct attempts with per-call token timelines | ≈ 5 |

The decisive frontier test for C-0117 against PHP is **underpowered** at feasible n (minimum detectable effect, MDE, ≈ 1.9–2.4 points on Euler, against a plausible gap of ≈ 0.5 points). Under project rule 11 it is not proposed as a run. I am confident about facts 1, 2 and 4. Fact 3 needs one check of how the P01 MathConstruct rows were generated.

---

## Proposal 1 — Accounting and failure-kind audit of the E-0100 RESTART − ONE gap (0 GPU-h, about 0.1 CPU-h on gpu-server)

**Targets.**
- C-0118: differential grading errors or missing costs explain the apparent gain.
- C-0117 (partly): baseline mixtures explain the apparent frontier gain. This proposal covers only the mixtures that can be replayed from stored rows.
- C-0100: the parent frontier question.

**What is measured.** One CPU job reads the 1,020 fresh attempts (170 Euler problems × seeds 21–26). Their row files are on gpu-server at `results/x44/tirsub3_S0_{euler,eulert}_medium_s2[1-6].jsonl`; they are not readable from this host. The job computes four things.

1. **Rescue/harm decomposition.** It splits the per-rotation RESTART − ONE difference by the first attempt's `finish` kind:
   - `error …`: an infrastructure exception, with `out_tokens = 0`;
   - `length`: the 38k cap or the 64k context limit;
   - `stop`: the model stopped after more than 3 messages without calling `submit`;
   - `calls`: more than 200 tool calls.

   Within each kind it reports gross rescues and the credit RESTART loses. ONE also credits a parsed `final` from a non-submitted attempt; RESTART never does.
2. **Fair-ONE variant.** "ONE-retry-infra" re-runs attempt 1 only after an infrastructure error. A deployed one-attempt system would retry such crashes too, so this is the fair one-attempt baseline. [INFER]
3. **Cost re-accounting.** Generated tokens (the current metric) are reported alongside `prefill_tokens` and `tool_tokens`. The job also counts cap hits and context-limit hits, which E-0100 never tabulated.
4. **Label audit.** Claude labels every discordant rotation (RESTART ≠ ONE in correctness). For each, the label covers gold-answer validity, answer normalization (`RC.norm`: leading zeros, scientific notation, separators), and whether ONE's fallback `final` came from `submit` or from free text. Codex reviews the labels but does not produce them.

**Replayable frontier (secondary).** The same job scores the baselines that can be replayed exactly on the same 6 seeds and draws the accuracy–tokens frontier with mixtures:
- ASC-2;
- ESC (early-stopping self-consistency) with window 2, over up to 6 attempts;
- sequential short-1@2 and parallel short-m@k for k ≤ 4. *Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning* (arXiv:2505.17813) defines short-m@k as stopping once the first m of k generations finish. [FACT:arXiv:2505.17813]
- ALWAYS-SHORTER;
- RESTART with m = 3 attempts.

It also reports g_replay = A_RESTART − F_replay(K_RESTART) with a problem-clustered bootstrap (B = 20,000). Here F_replay(k) is the best accuracy any mixture of the replayable baselines reaches at mean cost k. PHP, online DeepConf and PROV2 cannot be replayed:
- PHP and online DeepConf need new generation or logprobs, which are not stored;
- PROV2 depends on the censored output prefix that thread T04 owns (C-0050).

**Predictions.**

| Quantity | C-0118: artifacts explain the gain | Gain is real termination recovery |
|---|---|---|
| Rescues whose first attempt crashed (`error`, 0 tokens) | ≥ 8 of 1,020 rotations, enough to cancel +0.78 U | Few; RESTART − ONE-retry-infra stays ≥ +2 points |
| Label corrections on discordant rotations | 100·Δε + 0.5·Δm ≥ +0.78 U against RESTART | Corrected U gap stays > 0 |
| Where the rescues come from | Concentrated in `error` | Concentrated in `length` / `stop` |

C-0117, restricted to replayable baselines, predicts g_replay ≤ 0. The descriptive ONE/ASC-2 mixture (≈ 51.5% at RESTART's cost) predicts g_replay ≈ +1.8 points. These forecasts differ, so the experiment can discriminate. [OBS:prev/synthesis.md] [INFER]

**Smallest setup.** The stored fresh rows plus one script that extends `restart_confirm.py`. No generation.

**Known-answer sanity checks.**
1. The script must reproduce the logged E-0100 numbers exactly: ONE 50.7% at 10.53k tokens, RESTART 53.3% at 14.28k.
2. A synthetic copy with 10 planted crashed first attempts (planted attempt 2 correct) must have exactly 10 rescues attributed to `error`.

**Estimated cost.** 0 GPU-h, under 0.1 CPU-h, plus about 2 hours of Claude labelling for at most about 150 discordant rotations.

**Ledger consequences.**

| Outcome | Ledger change | Next stage |
|---|---|---|
| Artifacts cancel the +0.78 U | C-0118 supported for E-0100; C-0100's notes say the Euler RESTART gain is an accounting artifact | S2/S3, re-scope the thread |
| Corrected gap stays positive with audit bounds below +0.78 U | C-0118 falsified for Euler | Proposals 2 and 3 |
| g_replay lower bound > 0 | C-0117 rejected for the replayable baseline set only; PHP remains open | — |

---

## Proposal 2 — Within-problem submission hazard: runaway (C-0113) vs difficulty mixing (C-0114) (0 GPU-h)

**Targets.**
- C-0113: within a problem, the chance of submitting soon falls as an attempt runs longer ("runaway").
- C-0114: each problem's chance is constant, and mixing easy and hard problems only makes the pooled chance appear to fall.
- C-0100: this decides whether a lower-cap restart policy can beat the current RESTART at all.

**Model.** Each attempt (problem i, seed j) gives three things:
- the token count T_ij at `submit`;
- a censoring time C_ij (the cap, the context limit, or a `stop`/`calls` exit, treated as a competing risk);
- correctness Y_ij.

Attempts still running at a prespecified t0 = 8,000 tokens (sensitivity analysis at 4k and 16k) are left-truncated there. Their residual time R = T − t0 is modelled with hazard h_i(r) = λ_i·k·r^(k−1):
- k is the shared shape: k < 1 means a falling hazard, k = 1 a constant one;
- λ_i is the problem's own rate, given a gamma frailty with variance θ.

Two estimators of k:
- the marginal Weibull–gamma-frailty maximum likelihood estimate, which has a closed form and handles censoring;
- a problem fixed-effect estimate whose small-cluster (Neyman–Scott) bias is corrected by simulation. With λ_i fixed, the within-problem spread of log R depends only on k: its standard deviation is (π/√6)/k ≈ 1.28/k.

**Policy link.** Per problem, the restart efficiency ratio is ρ_i(t) = P(T ≤ t)/E[min(T, t)]. Under a constant hazard after t0, ρ_i(t) never falls for t ≥ t0, so restarting earlier cannot raise submissions per token. Under k < 1 it peaks before 38k, which is the case for a fixed restart cutoff (Luby, Sinclair and Zuckerman, *Optimal speedup of Las Vegas algorithms*, doi:10.1016/0020-0190(93)90029-9). [FACT:doi:10.1016/0020-0190(93)90029-9] Their optimality assumes every terminated run is correct; submitted LLM answers are not. So the job also fits a problem-conditional logistic regression of Y on log T among submitted attempts. It estimates q(t), the accuracy of a submission made at t, which decides whether earlier restarts lose accuracy. [INFER]

**Exact replay.** Using the prefix argument from fact 4, the job scores RESTART on the grid t ∈ {12, 16, 20, 24, 28, 32, 38} thousand tokens × m ∈ {2, 3} attempts, giving accuracy and tokens for each cell. All 14 cells are reported. None is picked as "the result."

**Predictions.**

| Measurement | C-0113 (runaway) | C-0114 (difficulty mixing) | Neither (rising hazard) |
|---|---|---|---|
| Within-problem k (frailty and fixed-effect) | 95% CI upper bound < 1 | CI covers 1, while the pooled no-frailty k is < 1 | CI lower bound > 1 |
| Frailty variance θ | Any | > 0, and enough to produce the pooled decline when k = 1 (checked by simulation) | Any |
| Restart ratio, averaged within problems | Maximum below 38k | Highest at 38k | Highest at 38k |
| Replay: a lower cap with m = 3 against cap 38k, m = 2, at equal mean tokens | More submissions | Equal submissions within the bootstrap error | Fewer submissions |

One existing observation leans toward C-0114 on Euler: P01's cross-fitting chose the full 38k cap in every Euler fold, but caps as low as 12,099 tokens on MathConstruct. Those MathConstruct rows come from the OWN self-test arm, and it is reasoning only. [OBS:host/rloop/pilots/P01/README.md] [INFER]

**Power.** This is computed, not asserted. The job first counts problems with at least 2 attempts still running at t0 and bootstraps the standard error of k̂ over the 170 problems. If the 95% CI width for k exceeds 0.4, the result is declared **imprecise** before anything is interpreted. A width of 0.4 cannot separate k = 0.8 from k = 1. The cheapest fix in that case is Proposal 3's per-call timelines, which put many more measured time points in each attempt. [INFER]

**Known-answer sanity check.** The simulation copies the empirical censoring pattern and the fitted θ and is run twice:
- with planted k = 1: the within-problem CI must cover 1 while the pooled estimate is < 1;
- with planted k = 0.7: the CI must cover 0.7.

**Estimated cost.** 0 GPU-h, under 0.5 CPU-h.

**Ledger consequences.**

| Outcome | Ledger change |
|---|---|
| k upper bound < 1 | C-0113 supported for the scoped Euler population; C-0114 falsified there. The successor "restart at t*" becomes a hypothesis for S2/S3. |
| Within-problem k ≈ 1 with pooled k < 1 | C-0114 supported; C-0113 falsified. Lower-cap restarts are closed on Euler, and the thread's remaining Euler question is the PHP comparison. |
| CI too wide | Both claims stay `hypothesized`, recorded as imprecise. Proposal 3 adds the timeline measurements. |

---

## Proposal 3 — Fresh standard-setting MathConstruct attempts with per-call token timelines (≈ 5 GPU-h)

**Targets.**
- C-0100's MathConstruct half, which currently has no standard-setting evidence (fact 3).
- C-0113 / C-0114 replicated on a second family, with much better time resolution.
- C-0118, through one question: is P01's MathConstruct gain produced by the self-test instruction?

**What is measured.**
- Arm S0 (no OWN instruction): gpt-oss-120b, 276 MathConstruct instances × 6 fresh seeds, graded offline with the repaired statement checker (E-0004).
- Instrumentation: a small change to `tir_submit.py` that saves the cumulative generated-token count and the finish state after every model call. This gives each attempt a token timeline, where the stored rows have only the endpoint.
- Measured quantities:
  - the per-attempt non-submission rate;
  - P(Y = 1 | not submitted), which drives RESTART's lost credit;
  - RESTART − ONE on the m × t replay grid;
  - Proposal 2's hazard fit, run on the timelines.

**Predictions.** "H-own" says P01's MathConstruct gain exists because the OWN self-test filters submissions. "H-gen" says the gain is generic recovery of unfinished attempts.

| Measurement | H-own | H-gen |
|---|---|---|
| P(Y=1 \| not submitted), S0 vs OWN-EF | Higher in S0: non-submitted S0 attempts are not pre-filtered for failed tests | About equal |
| RESTART(38k, m=3) − ONE, S0 | Shrinks from +1.78 to about 0, or turns negative | Stays positive, close to +1.8 points |
| Hazard shape k on timelines | No necessary prediction | Same reading as on Euler |

**Smallest setup.** S0 only. MathConstruct's mean tokens per attempt are about half Euler's (ONE was 5.17k on OWN-EF, against 10.53k on Euler). 1,656 attempts at about 5k tokens is roughly 80% of E-0100's 10.7M generated tokens, and E-0100's generation took about 6 GPU-h, which gives the estimate of about 5 GPU-h on gpu-server. This is under the 16 GPU-h per-experiment cap. A 10-row dry run measures the real throughput first. [OBS:docs/prereg/PREREG_DIFF.md] [INFER]

**Known-answer sanity checks.**
1. The checker accepts 100% of gold constructions and rejects planted mutated ones.
2. The timeline's final cumulative count equals `out_tokens` on every row.
3. In the dry run, the RESTART replay on the new rows matches a hand computation on those 10 rows.

**Ledger consequences.**

| Outcome | Ledger change |
|---|---|
| H-own pattern | C-0100's MathConstruct evidence is reclassified as setting (ii), a secondary extension; C-0100 narrows to Euler unless S0 shows its own gain. |
| H-gen pattern | MathConstruct joins Euler as a standard-setting family for C-0100, which raises n to 446 problems for any later frontier test. |
| Either way | The hazard replication goes to C-0113/C-0114. |

---

## Why the decisive C-0117 test against PHP is not proposed as a run

The C-0117 question is whether RESTART beats the cheapest mix of ONE and PHP at its own cost.
- **Mixture weight.** On Euler that mix puts weight w ≈ (14.28 − 10.53)/(23.54 − 10.53) ≈ 0.29 on PHP. The PHP cost here is historical (seed 5).
- **Spread of RESTART − ONE.** E-0100's interval implies a per-problem standard deviation of RESTART − ONE of about 0.574·√170 ≈ 7.5 points.
- **Spread of PHP − ONE.** If the per-problem standard deviation of PHP − ONE is 15–30 points and uncorrelated with RESTART − ONE, the standard deviation of the paired difference s_D ≈ √(7.5² + (0.29·s)²) ≈ 8.7–11.3 points.
- **MDE.** That gives MDE ≈ 2.80·s_D/√170 ≈ **1.9–2.4 points** on Euler, and about 1.2–1.5 points with MathConstruct pooled in (n = 446).

The only estimate of the gap is the descriptive PHP-chord figure of about +0.55 points, which compares across seed populations. The test is therefore underpowered, and rule 11 says to redesign rather than run it. A positive correlation between rescues would lower s_D. Proposal 1 can rule out the artifact explanation first, and Proposal 3 decides whether MathConstruct can be pooled at all. [OBS:prev/synthesis.md] [INFER]

## Why the top proposal beats the others

Proposal 1 costs nothing and can overturn the thread. The utility margin it tests is only +0.78 U, so a handful of crash rescues or label errors would decide it. Rule 14 also requires auditing grading and accounting before a gain is credited to a method. Proposal 2 is equally free and resolves the main mechanism question, but its answer matters only if the gain survives Proposal 1, and it may come back imprecise with 6 attempts per problem. Proposal 3 is the only one that costs GPU time. It is still worth queuing in parallel: it repairs a setting defect (the MathConstruct evidence comes from the self-test arm) that no stored-row analysis can fix.

## Parking lot
- Restarting with a PHP hint (C-0116, and C-0085 owned by the main thread) waits on Proposal 1's accounting and Proposal 2's hazard shape. No method design is proposed here.

```refs-jsonl
{"id":"arXiv:2505.17813","title":"Don't Overthink it. Preferring Shorter Thinking Chains for Improved LLM Reasoning"}
{"id":"doi:10.1016/0020-0190(93)90029-9","title":"Optimal speedup of Las Vegas algorithms"}
```

Sources: [arXiv:2505.17813](https://arxiv.org/abs/2505.17813) · [Optimal speedup of Las Vegas algorithms (UT Austin PDF)](https://cs.utexas.edu/~diz/Sub%20Websites/Research/optimal_speedup_of_las_vegas_algorithms.pdf)
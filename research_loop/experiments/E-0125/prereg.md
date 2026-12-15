# Preregistration — PCASC: token cost of the gpt-oss-20b to gpt-oss-120b completion-gated cascade (E-NEW-B; id assigned by the queue)

- Type: poc (pilot tier; token-gated screen; no claim status changes)
- Part: P, standard no-check setting. The cascade uses only completion by a token cap; the judge is an offline measurement.
- Target claims: C-0141 (completion-gated 20b-to-120b cascade), C-0185 (sizing)
- Code change: small (reuses E-0114's `pscreen.py` generation, judging and replay functions; new: a 20b generation phase, a cascade replay and a second server stage)
- Depends on: none
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` (120 balanced high-effort 120b attempts, rounds 0–3, as the large leg) and `manifest.json` (exist).
  - `host/rloop/experiments/E-0114/code/pscreen.py` and `e0114_lane.sh` (exist).
  - A gpt-oss-20b server from `/SSD/huggingface/openai/gpt-oss-20b` (the path used by `poc/queues/queue_oss.sh`; not visible from this host, so a missing checkpoint makes the run infeasible).
  - A gpt-oss-120b server for judging, as in PFORCE.
- Start from: `pscreen.py` (functions `gen`, `judge_one`, `strict`, `restart_perm`, `paired_bound`); copy to `code/pcasc.py` and add `cascade_perm(small_atts, large_atts, b_s)`.
- One-item command: `python host/rloop/experiments/E-NEW-B/code/pcasc.py one --pid putnam_1965_b3 --j 0 --cap 24000 --out /tmp/one.json` (new subcommand `one`: runs one 20b attempt at a 24k cap and judges it if it completes; needs a running 20b server).
- Expected fields: `pid`, `j`, `model`, `T` (generated tokens), `cat` (COMPLETED or TRUNCATED at 24k), `finish_reason`, `final_text`, `judge_score`, `v`.
- Question (one sentence): Does running a gpt-oss-20b attempt capped at b_s tokens before a gpt-oss-120b attempt cut charged tokens relative to one 48k 120b attempt on these 30 problems?

## Machine-readable predictions
Charged tokens are the gating quantity: their variance is low (SD about 8k per problem, SE about 1.5k at n = 30, MDE about 4.1 ktok = 2 U), so this screen is powered for the token change. Accuracy non-inferiority within 5 points needs hundreds of problems (MDE about 15 points at n = 30) and is left to a confirm stage. The win rows therefore decide only whether the cascade reaches that stage.
```predictions
- claim: C-0141
  role: win
  metric: token_change_ub95_ktok
  group: cascade_b16
  vs: one120_48
  direction: below
  threshold: 0.0
  why: "The upper 95 percent bound of the charged-token change of the cascade with b_s = 16k is below zero, so it saves tokens and may proceed to a powered accuracy non-inferiority test."
- claim: C-0141
  role: win
  metric: cascade_gain_U_point
  group: cascade_b16
  vs: one120_48
  direction: above
  threshold: 0.0
  why: "The point estimate of the utility change, with every stage's tokens charged equally, is positive."
- claim: C-0141
  role: kill
  metric: token_change_lb95_ktok_min_over_caps
  group: cascade
  direction: above
  threshold: 0.0
  why: "The lower 95 percent bound of the token change is at or above zero in every cap cell (8k, 16k and 24k): the cascade increases charged tokens whatever cap is used (the claim's own falsifier; predicted by the token model, about +7 to +12 ktok)."
- claim: C-0141
  metric: small_completion_rate_b16
  group: oss20b
  direction: above
  threshold: 0.40
  why: "The token model needs the small model to finish at least about 40 percent of attempts by 16k, or the wasted 16k budget on the rest cannot be recovered."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0141 cascade reduces charged tokens | 20b finishes at least about 40% by 16k, cascade token change negative | Token change positive in every cap cell (about +7 to +12 ktok predicted); accuracy not tested |
| Token model (analytic) | M_s(b) < F_s(b)*M_l on easy problems | M_s(b) above F_s(b)*M_l: the wasted small budget exceeds the saving |

## Design
- **Manipulated variable.** The small-model cap b_s in {8k, 16k, 24k} (replayed by truncation of 20b attempts generated once at a 24k cap; exact because a capped attempt is the prefix of the longer one under the same seed).
- **Controlled variables.** Same problems, prompt, date and decoding as PFORCE; 20b at high effort, 2 attempts per problem (seeds crc32("pid|30+j")); the large leg is a stored 120b attempt (rounds 0–3, 48k cap). The cascade is replayed by exact expectation over the 2 × 4 pairs of (small, large) attempts per problem.
- **Strongest simple baseline (compute-matched).** One 120b attempt at 48k (U = 18.9 on the bank), plus the cost-matched cap frontier of the 120b bank.
- **Primary cell.** b_s = 16k, fixed here. Other caps are descriptive. The kill rule needs all three cells to fail, so no cell selection can create a kill.
- **Cost accounting.** Charged tokens are all generated tokens of both models at equal weight (the standard U); active-parameter tokens (20b: 3.6 billion active parameters; 120b: 5.1 billion) are a secondary row. Judge tokens are measurement cost.
- **Sizing.**
  - **Decision.** Whether the cascade proceeds to a powered accuracy non-inferiority test (hundreds of problems) or is closed.
  - **Smallest effect that matters.** Any token reduction with an upper 95% bound below 0; U gain at least +2.
  - **Noise.** Per-problem token-change SD about 8k, so the SE is about 1.5k and MDE about 4.1 ktok (2 U) at n = 30. The accuracy part is not powered here (stated).
- **Known-answer / sanity tests.**
  1. **Cascade accounting (CPU).** Hand-built small and large attempts, including both-fail and small-finished-late cases, reproduce hand-computed accuracy and tokens.
  2. **Planted effects (CPU).** Synthetic banks with n = 30: a planted small model that finishes 50% of problems at 0.3 of the large model's cost makes the win rule fire in at least 0.8 of replications; a planted small model with the same cost as the large one makes the kill rule fire in at least 0.8.
  3. **Fork-free identity (CPU).** With the 120b bank used as both legs, the cascade at b_s = 48k charges the sum of both and exceeds ONE@48k in tokens.
  4. **Feasibility stop (CPU).** Projected cost above the ceiling terminates before any non-dry request.
  5. **Judge sanity (GPU).** Strict balanced accuracy at least 0.75 on the 40 labelled proofs.

## Metrics
- **Primary:** the problem-clustered (2,000 draws) charged-token change in ktok, with one-sided 95% bounds, at b_s = 16k; the minimum over caps of the lower bounds.
- **Secondary:** the utility change; the accuracy change in points with its interval (labelled not decisive at n = 30); F_s and M_s per cap; active-parameter tokens; the 20b valid rate among completed attempts; terminal categories.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any CPU test fails or the projection exceeds the ceiling | Infeasible (not falsified) | none | D: repair |
| Kill row met (token lower bounds at or above 0 in all caps) | Ran and the prediction failed: the cascade increases charged tokens | none (pilot); recommend a gate-endorsed kill note on C-0141 | P: other levers |
| All win rows met | The cascade saves tokens in the pilot | none (pilot) | D: confirm tier with a powered accuracy non-inferiority test sized from the measured spread |
| Neither | Imprecise or mixed across caps | none | P: decide whether a larger n is worth it |
| 20b valid rate among completed attempts below 0.5 of the 120b's | Small model unreliable even when it finishes | note on C-0141 | close the cascade |

## Budget
- **Max GPU-hours:** 1.2 hard ceiling, including both servers' start-up and the dry run. Planned about 0.8 (20b generation about 0.4; 20b start-up 0.1; 120b start-up 0.15; judging about 0.1).
- **Max wall-clock:** 3 h. At 1.0 GPU-h the generator stops issuing and cancels in-flight requests with tokens recorded.

## Pseudocode
```
cpu:   cascade accounting tests 1-3; planted-effect test 2; feasibility-stop test 4
gpu:   start 20b server; dry run (3 problems x 1 attempt at 4k); project cost; exit INFEASIBLE if over ceiling
gen:   for j in 0..1: for each of 30 problems: 20b attempt, cap 24k (streamed, deadline cancels and records tokens)
       stop 20b server; start 120b server; judge sanity (stop if < 0.75); judge every completed 20b proof, reading 1
replay: for caps 8k, 16k, 24k: cascade_perm over 2 x 4 (small, large) pairs per problem; paired clustered bootstrap vs one120_48
stats: token change bounds, utility, accuracy, active-parameter tokens; write metrics.json with every predicted key; cleanup
```

# Preregistration — Label-free finish-short LoRA vs a dev-frozen decoding policy (deployment-costed redesign)

**In plain words:** We train Qwen3-4B with a small label-free LoRA update (reward: finished with a parsable answer, adjusted for length) and compare it with the best frozen decoding picked beforehand on separate families. A win needs accuracy within 3 points and at least 15% fewer charged tokens per served problem, training cost included. Stage 0 first checks that the panel can reach both WIN and KILL, and stops if not.

- Type: poc
- Target claims: C-0347
- Code change: new
- Depends on: none
- Actions: win → add gold-answer RLVR, TTRL majority-vote and ShorterBetter arms and a second seed on bucket 0; kill → park C-0347 and keep the frozen policy as the Part B reference
- Retry because: E-0147 failed its audit on a fixed-price endpoint with no margin and no live frozen policy. This version fixes the cost denominator (N = 100,000), a kill-power gate, and one frozen runner configuration.
- Rival mechanism: the update only slides along the frozen frontier by adding finishers (finish-only arm saves the same tokens, accuracy falls in proportion on long-trace problems). The shortness reward predicts conditional finisher length falling beyond what finish rate explains.
- Threshold basis: 3 points because base accuracy is about 10–20% and a larger loss is a large relative loss; 15% because a smaller saving would not repay retraining. Both are set from deployment, not from the MDE. Noise comes from the stage-0 smoke study.
- Size: held-out bucket 1, about 53 problems × 8 attempts per arm, clustered by source family. Stage 0 counts families, measures paired SDs on dev families (upper 90% bound), and bootstraps paired accuracy and cost records at planned sizes.
- Units per arm: 53
- Inputs: ~/SJ/POSTECH/nlp_data/construct/instances.jsonl; E-0112/results/deps/model_sha256_ref_E0102.txt; E-0112/results/deps/mathconstruct_parsing.py.txt; E-0112/results/deps/e0102_grade.py.txt; E-0112/code/e0112_gen.py; E-0112/code/e0112_grade.py; Qwen3-4B under /SSD/huggingface (GPU server; revision hash recorded at stage 0)
- Start from: E-0112/code/e0112_gen.py (generation, stop-thinking forced close) and e0112_grade.py. New: LoRA trainer, comparator selection, paired analysis.
- One-item command: none (new code; the executor runs 1–2 units through the real runner and the fixtures first)
- Expected fields: problem, family, split, arm, seed, tokens_serving, tokens_failed, finish_reason, parsed, correct, reward
- Question (one sentence): Does the label-free finish-short update lie within 3 accuracy points of the dev-frozen policy at ≥15% fewer charged tokens per served problem?

```predictions
- claim: C-0347
  role: win
  metric: acc_diff_lower95
  group: trained_short
  direction: above
  threshold: -0.03
  why: "paired family-clustered lower bound of trained minus frozen_selected accuracy excludes a loss of 3 points"
  p: 0.45
- claim: C-0347
  role: win
  metric: ktok_rel_diff_upper95
  group: trained_short
  direction: below
  threshold: -0.15
  why: "upper bound of the relative charged-token difference per served problem (N=100,000) shows at least 15% saving"
  p: 0.3
- claim: C-0347
  role: kill
  metric: kill_slack_min_upper95
  group: trained_short
  direction: below
  threshold: 0
  why: "one-sided 97.5% upper bound of the smaller of (accuracy slack/0.03, saving slack/0.15) is negative, so one requirement is ruled out"
  p: 0.35
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0347 | both win rows met | one requirement ruled out (kill) or bounds straddle (hold) |
| Mechanism (no role) | finisher length falls about α·Var(L given F)/Lmax per unit finish-logit shift; finish-only arm ≈ 0 | no length shift beyond finish shift |

## Design
- **Manifest (frozen and hashed before any generation):** bucket = int(sha256(family)[:8],16) mod 5. Bucket 1 is held out and bucket 0 is untouched. Buckets 2–4 are split by parity of sha256(family+"p"): even trains, odd is dev. `per_unit.jsonl` carries `split`.
- **Cost:** c = mean serving tokens per attempt (forced-close segments, failed and retried attempts included) + T/N, with N = 100,000. T is the one-time tokens (training rollouts, smoke, calibration; for frozen_selected, the dev selection tokens). Report serving and one-time tokens beside it, and the break-even N.
- **Frozen candidates (live):** cap16; forced close (Qwen stop-thinking text, answer ≤ 2,048) at 4k/8k/12k/16k; non-thinking; two-point mixtures. frozen_selected is the cheapest candidate within 1 point of cap16 on dev, locked before bucket 1 is read. The mixture comparison is secondary and has no role.
- **Runner config (`code/runner_config.json`, hash recorded before smoke):**
  - Rollouts: 16 per problem, 32 train problems per round.
  - Loss: token-level clipped policy gradient (ratio clip 0.2), advantage = reward − group mean (no std scaling), loss divided by the constant 16,384.
  - Update schedule: 3 rounds × 4 minibatches, one AdamW step each (lr 5e-5, weight decay 0, grad clip 1.0). LoRA rank 16, alpha 32, all attention and MLP projections.
  - Training seed: 0. The final checkpoint is taken after round 3, with no selection on held-out data.
  - Shortness term is 0 in groups with fewer than 2 finishers.
  - Arms: trained_short and trained_finish_only (reward F), identical except for the reward.
- **Failures:** a crashed generation is retried once with the same seed. After that it is scored wrong and charged. Cap hits count as unfinished (F=0), never dropped.
- **Stage 0 gate:** run the full 3-round schedule on a dev subset and bootstrap at planned family sizes. Proceed only if all of these hold:
  - P(WIN) ≥ 0.7 at (loss 0, saving 25%).
  - P(KILL) ≥ 0.7 at (loss 6 points, saving 25%) and at (loss 0, saving 5%).
  - False-win ≤ 0.05 at both failure alternatives.
- **Known-answer fixtures:**
  - Reward matches the formula to 1e-6.
  - One step raises the log-probability of a positive-advantage sample and lowers a negative one.
  - Checkpoint reload reproduces fixed-token log-probabilities within 1e-3.
  - Grader fixtures with known false accepts and rejects pass.
  - A 20-row audit of real grader disagreements runs before any gain is attributed.
- **Metrics:** primary are the three rows above. Secondary are finish rate, finisher length, cap-hit rate, active-parameter tokens, and the break-even price range.

## Decision rule
| Outcome | Interpretation | Claim change | Next |
|---|---|---|---|
| Both win rows met, kill not met | above the dev-frozen policy (scoped to that policy, not the frontier) | C-0347 candidate for support | add baseline arms |
| Kill row met | a requirement ruled out | C-0347 refuted here | park |
| Otherwise | imprecise | none | do not rerun |
| Stage-0 gate fails | underpowered | none | stop, report as infeasible |
| Fixture, smoke or manifest failure | infeasible, not falsified | none | repair |

## Budget
- Max GPU-hours: 14 (stage 0 about 4; training about 4; evaluation about 6)
- Max wall-clock: 12 h

## Pseudocode
```
stage0: manifest+config hash; fixtures; dev smoke (3 rounds, real runner); SDs; power/kill/false-win gate; select frozen_selected
train short and finish_only; evaluate all arms and frozen candidates on bucket 1, 8 attempts; charge all stages
paired family bootstrap -> metrics.json (win, kill, break-even N, mixture row)
```

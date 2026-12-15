# Preregistration — Paraphrase sampling versus original-wording resampling

**In plain words:** We ask whether rewording an English theorem before translating it yields the intended, provable formal statement more often than simply sampling the original wording again, for the same number of tokens.

- Type: poc
- Target claims: C-0303
- Code change: new
- Depends on: none
- Actions: win → run a confirm-tier test with a second model and new theorems; kill → drop paraphrase ensembling and use the recorded class shares to choose between selection and coverage work
- Retry because: none
- Rival mechanism: meaning errors come from the model's formal-language habits. Rewording then changes the guard pass rate q_j but not the faithful share f_j, and the matched-token selection difference is near 0.
- Threshold basis: 0.10 is the smallest gain taken to justify an extra paraphrase stage (a judgement). With an assumed s_D of 0.45 and n = 80 the MDE is about 0.14.
- Size: 80 evaluation theorems plus 12 calibration theorems excluded from evaluation. The declared plausible effect is at most 0.15; run the evaluation only if 2.80·s_D/√80 from calibration is at most 0.15, and report underpowered otherwise. Report infeasible if fewer than 92 theorems pass admission. If calibration shows s_D = 0, treat it as underpowered.
- Inputs: `~/SJ/POSTECH/nlp_side_ro/side/bipartite_matching/`, `host/rloop/context/teammate_formal_pipeline.md`
- Start from: the same copied teammate guard, search and Lean export (commit d5cb40a); never edit the source. The paraphrase and token-budget runner is new. Check readability first.
- One-item command: none
- Expected fields: none
- Question (one sentence): At equal total tokens, does mixing paraphrases increase faithful, Lean-proved selections?

## Machine-readable predictions
```predictions
- claim: C-0303
  role: win
  metric: faithful_proved_selection_rate
  group: paraphrase
  vs: original_resample
  direction: above
  threshold: 0.10
  why: "Paraphrasing buys a decision-relevant gain at matched tokens."
  p: 0.12
- claim: C-0303
  role: win
  metric: paired_diff_ci_low
  group: paraphrase
  direction: above
  threshold: 0.0
  why: "The gain is resolved across theorems."
  p: 0.12
- claim: C-0303
  role: kill
  metric: paired_diff_ci_high
  group: paraphrase
  direction: below
  threshold: 0.10
  why: "A useful gain is excluded."
  p: 0.55
```

## Hypotheses under test & predictions
| Hypothesis | If true | If false |
|---|---|---|
| C-0303 | selection rate up by at least 0.10; f_j or class redistribution favours the faithful class | difference near 0; f_j unchanged or mass moves among wrong classes |

## Design
- Manipulated variable: wording (original only, or 4 paraphrases with draws split evenly).
- Controlled variables: model, sampling settings, guard, proof-filtered plurality selector, Lean budget per theorem, total model tokens.
- Token matching: the original arm gets 32 draws. The paraphrase arm gets the same token total, minus paraphrase generation and retries, and includes longer inputs. Draws are taken round-robin; the first draw that would exceed the budget is not used.
- Strongest simple baseline: original-wording resampling. Also report the first attempt and mixtures of the two.
- Paraphrases: written by Qwen3-4B from the English only. Each is audited against the original before translation; a rejected one is replaced by the original wording, and its tokens stay charged.
- Model / data, classes and faithfulness audit: Qwen3-4B, T 0.6, top-p 0.95, top-k 20, 2048 output tokens; teammate and matching-domain theorems with audited references; truth tables separate classes, Lean certifies equivalence, and labels are blind to arm with unresolved ones counted both ways.
- Seeds / independent items: see Size.
- Known-answer / sanity test: a synthetic pool with planted q_j and f_j must reproduce 1 − ∏(1 − q_j f_j)^{k_j} within its simulation interval.

## Metrics
- Primary: paired difference in faithful, Lean-proved selection rate, theorem bootstrap, 10,000 resamples.
- Secondary: q_j, f_j, faithful pool hit rate, unconditional class shares, largest-wrong-class share. For the original arm, also the gap between pool hit rate and selection rate (the concentration diagnostic). Tokens by stage, finish reasons, truncation, failure kinds.

## Decision rule
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| both win rows met | promising method | none (pilot) | P: confirm design |
| kill row, pool hit rate up | selector fails to recover extra faithful candidates | refuted for this selector if audited | P: selection |
| kill row, hit rate flat | rewording adds no useful coverage | refuted if audited | A |
| neither | imprecise | none | A |
| gate fails | infeasible or underpowered | none | D |

## Budget
- Max GPU-hours: 4
- Max wall-clock: 36 h

## Pseudocode
```
admit theorems; stop if < 92
original arm: 32 draws, record token total
paraphrase arm: generate, audit, draw to the same total
guard; search; Lean; classify; select
calibration 12 -> MDE gate; evaluate 80; audit; bootstrap
```

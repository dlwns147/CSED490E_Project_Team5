# Preregistration — E-0179: non-thinking resampling versus thinking-mode retries under the countermodel veto

**In plain words:** A small model writes a formal statement and a free check discards statements a tiny graph disproves. Thinking costs thousands of tokens per try. We test whether many short non-thinking tries, with a retry cap fixed in advance on development theorems, reach the same faithful and Lean-proved success on unseen theorems at half the tokens. A win lets builders swap thinking for cheap resampling; a loss shows the thinking tokens are what buys faithful meaning.

- Type: poc
- Target claims: C-0322
- Code change: small
- Depends on: none
- Actions: win → run a second family and a 4B-versus-8B check to confirm, then adopt non-thinking draws in the T18 pipeline; kill → record that reasoning tokens are needed for faithfulness here and keep thinking-mode retries.
- Retry because: none
- Rival mechanism: binding errors (an omitted ambient graph, swapped roles) come from missing reasoning, so non-thinking draws are correlated and rarely faithful (survival a_i and faithful rate f_i near 0 on hard theorems). This predicts accuracy far below the thinking frontier at every cap, whereas the idea predicts only a modest loss. A second rival is budget-forced thinking: shortened thinking reaches the same frontier at equal tokens.
- Threshold basis: with n = 128 held-out theorems and an assumed paired SD of about 0.25 for binary success, MDE ≈ 2.80·0.25/√128 ≈ 0.062, so the non-inferiority margin is 6 points; the dev data re-estimate s_D before any evaluation run and the run is redesigned if the MDE exceeds 6 points. The 50% token limit is the saving that would make a builder switch.
- Size: independent units are theorems (24 dev, 128 held-out, from the E-0172 panel in `experiment/inputs/manifest.json`, pairwise non-isomorphic), each with 2 wordings treated as clustered within theorem; draws per theorem up to 16.
- Inputs: `experiment/inputs/manifest.json` (204 admitted theorems, split dev and eval), `experiment/code/panel.py`, `experiment/code/gen.py`, `experiment/code/grading.py`, `experiment/code/fl_run.py`, `experiment/code/teammate_d5cb40a/` (guard, countermodel and Lean glue).
- Start from: `experiment/code/gen.py` (add a `--mode {think,nothink,forced25,forced50}` flag that changes the chat template and the thinking cap), then `fl_run.py` for guard, veto and Lean.
- One-item command: `python experiment/code/gen.py experiment/inputs/manifest.json /tmp/x.jsonl 0 1 --max_tokens 8192 --tag smoke` (existing flags; the new `--mode` flag is added in this run).
- Expected fields: per draw `{theorem_id, mode, tokens, finish_reason, guard_ok, survives, faithful, lean_ok}`.
- Question (one sentence): Does a non-thinking first-survivor policy with a dev-locked cap keep faithful Lean-proved accuracy within 6 points of the best thinking-mode retry mixture at half the tokens?

## Machine-readable predictions
```predictions
- claim: C-0322
  role: win
  metric: tokens_per_theorem
  group: nothink_locked_cap
  vs: thinking_frontier
  relative: true
  direction: below
  threshold: -0.5
  why: "At least half the total tokens of the matched thinking-mode frontier, with the accuracy row below also met, is the saving that changes the builder's choice."
  p: 0.3
- claim: C-0322
  role: win
  metric: accuracy
  group: nothink_locked_cap
  vs: thinking_frontier
  direction: above
  threshold: -0.06
  why: "Accuracy no more than 6 points below the frontier is the non-inferiority margin from the paired MDE."
  p: 0.35
- claim: C-0322
  role: kill
  metric: accuracy
  group: nothink_locked_cap
  vs: thinking_frontier
  direction: below
  threshold: -0.15
  why: "More than 15 points lost means reasoning tokens, not retries, buy faithfulness."
  p: 0.4
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0322 cheap draws suffice | accuracy ≥ frontier − 6 points at ≤ 50% tokens | accuracy more than 6 points below at every cap whose tokens are ≤ 50% |

## Design
- Manipulated variable: decoding mode (thinking; non-thinking; thinking forced closed at about 25% and 50% of the usual trace) and retry cap k.
- Controlled variables: guard, countermodel veto, Lean proof pipeline, models (Qwen3-4B), temperature 0.6, same theorems and wordings.
- Strongest simple baseline: thinking-mode first-survivor at caps 1 to 4, generated fresh on the same held-out theorems, plus its matched-cost mixtures; budget-forced thinking as the second baseline.
- Model / data: Qwen3-4B, E-0172 panel (24 dev, 128 held-out). Every model call is charged in tokens; checker CPU time is reported.
- Seeds / independent items: 128 held-out theorems; draws are independent given the theorem. Dev theorems fit per-theorem a_i and f_i, lock the cap by the forecast f_i·Σ(1−a_i)^j, and re-estimate s_D.
- Known-answer / sanity test: replaying the stored E-0170 first-survivor counts through the same scoring code must reproduce 20 of 64 and 59 of 64 (tolerance ±1 theorem); a hand-built wrong statement that fails a small graph must be vetoed.

## Metrics
- Primary: faithful, Lean-proved accuracy versus total tokens per theorem.
- Secondary: counts of truncated or malformed draws, no-survivor theorems, wrong first survivors and downstream proof failures, kept separate; paired disagreements between the strict grade and a Claude hand-audit of a sample.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| both win rows met, no kill | cheap draws keep faithfulness at half cost | PROMOTE | second family |
| kill row met | reasoning is needed | KILL C-0322 | keep thinking mode |
| budget-forced thinking matches at equal tokens | depth reduction, not mode, explains it | HOLD, redesign | compare forced-thinking |
| dev MDE above 6 points | underpowered | none (infeasible as designed) | enlarge the held-out set |

## Budget
- Max GPU-hours: 6
- Max wall-clock: 12 hours

## Pseudocode
```
fit a_i, f_i on dev for each mode; lock cap k* where forecast tokens <= 0.5 * frontier and accuracy >= frontier - 0.06
for t in heldout: for mode in modes: draw up to 16 samples; first_survivor(k) for k in 1..16
score every cap with the same grader; report accuracy and tokens, cluster-bootstrap paired against the frontier
```

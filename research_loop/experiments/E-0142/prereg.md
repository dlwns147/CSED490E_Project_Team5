# Preregistration — STAGE0-GATE-ABORT: completion-risk early abort for proof attempts, CPU screen first, certified fresh confirmation second

- Type: poc
- Target claims: C-0247
- Code change: new (a replay and selection module `abort_replay.py`; the generation runner is `pscreen.py`'s `gen` with the judge, medium-effort and fork phases removed)
- Size: Stage 0 uses 30 stored problems (120 attempts) as a resource screen only. Stage 1 uses N fresh problems with one attempt each (independent units are problems), N = ceil((2.80·ŝ/2.0)²), with ŝ the Stage-0 attempt-level standard deviation of L; the planning value ŝ ≈ 15 U (from a 2% false-abort rate: sqrt(100²·0.02·0.98 + about 30)) gives N ≈ 441 and MDE ≈ 2.0 U. The threshold is +2.0 U, so a true +4 U effect is resolved and a true 0 U effect is not mistaken for a win. N is not clipped: if N exceeds the 520-problem pool or the 16 GPU-hour cap, Stage 1 is reported infeasible or underpowered and is not run. Plausible effects are bounded by the oracle ceilings 8.3 U (8k), 6.7 U (16k) and 5.0 U (24k). Risk certification is one-sided Clopper–Pearson at 95% for each of rule and cap (simultaneous 90%).
- Depends on: none
- Inputs (existence of the bank files was checked by the reviewer under the absolute project root; weights are on GPU hosts only):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0114/results/bank.jsonl` (180 rows; use rows with `cat` COMPLETED or TRUNCATED and `j` ≤ 3). E-0114 is budget-incomplete descriptive data, and its original audit recorded pass: false and outcome: infeasible.
  - same folder: `manifest.json`, `seeded_order.json`, `heldout_pool.json` (520 pool problems disjoint from the 40 manifest problems), `descriptive.json`
  - `E-0114/code/pscreen.py` and `e0114_lane.sh` (generation and server start)
  - `<POC_DATA>/proof/opc/sel_items.json` (problem statements)
  - gpt-oss-120b weights at `/SSD/huggingface/openai/gpt-oss-120b` (GPU hosts only)
- Start from: `E-0114/code/pscreen.py` functions `gen`, `complete`, `boundary`, `seed_of` for Stage 1; `e0114_lane.sh` for the server; new code for Stage 0. Change: one attempt per fresh problem, cap 48k, high effort, `logprobs=1`, `return_token_ids=True`, no judge phase.
- Preparation (before the screen): verify trace alignment (`T == n_ids == len(logprobs)`), final-channel parsing and row inclusion without regrading any proof; distinguish the full issued bank from the 120-attempt replay subset; reconcile the execution-report and audit cost records before using throughput figures.
- One-item command (run from the experiment directory): `python3 code/abort_replay.py one-item --bank ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0114/results/bank.jsonl --pid BMOSL_2021_9 --j 0 --out results/one_item.json`
- Expected fields: per attempt `pid, j, cat, T, cprime` (COMPLETED, or TRUNCATED with nonempty final text), `open_at_tau` for tau in 8k, 16k, 24k, `tail_logprob_2k`, `ngram8_repeat_2k`, and for a test threshold `saved_ktok, aborted_cprime`. The first stored item (BMOSL_2021_9, j = 0) is TRUNCATED with T = 48000.
- Submission contract (frozen): aborting returns no proof; retained output is unchanged; nonempty truncated final-channel text counts as possibly usable (C′).
- Question: Does a rule selected on 30 stored proof problems give, on fresh problems and under a certified completion-loss bound of at most 0.02 without proof labels, a guarantee above +2 U against one full 48k attempt and more savings than an equally certified static cap?

## Machine-readable predictions
```predictions
- claim: C-0247
  role: win
  metric: guarantee_L_lower95
  group: signal_rule
  direction: above
  threshold: 2.0
  why: "The held-out one-sided 95% lower bound of 0.5*saved ktok minus 100*aborted possibly-usable submissions, per attempt, against one full attempt exceeds +2 U; this supports a conservative guarantee, not accuracy maintenance."
- claim: C-0247
  role: win
  metric: completion_loss_upper95
  group: signal_rule
  direction: below
  threshold: 0.02
  why: "The frozen rule's held-out completion loss E[A*C'] has a one-sided 95% upper bound of at most 0.02; the static cap must meet the same bound, or its savings are not comparable."
- claim: C-0247
  role: win
  metric: saved_ktok_per_attempt_paired
  group: signal_rule
  vs: static_cap
  direction: above
  threshold: 2.0
  why: "Counted only when both policies pass the loss certification: the rule saves at least 2 ktok per attempt more than the cap, paired by problem, selected by maximum training saved tokens under the same training loss constraint."
- claim: C-0247
  role: kill
  metric: guarantee_L_upper95
  group: signal_rule
  direction: below
  threshold: 2.0
  why: "If the held-out one-sided 95% upper bound of the guarantee is below +2 U while the risk certification holds, the conservative guarantee is retired; actual utility stays undecided. Only Stage 1 can trigger this."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0247 completion-risk abort adds savings under a certified loss bound | Held-out guarantee lower bound above 2, loss upper bounds at most 0.02, paired saving over cap at least 2 ktok | Guarantee upper bound below 2, or certification fails |
| Static cap suffices | Calibrated cap saves almost nothing at the 0.02 bound (completions run past 40k), so the rule must catch truncation from the signal | Cap saves as much as the rule |
| Difficulty only (boring) | Signal tracks problem difficulty; within-problem AUC near 0.5, but the rule may still pay as a between-problem gate | Within-problem AUC clearly above 0.5 (descriptive) |

## Design
- **Manipulated:** abort rule over signal in {mean sampled-token logprob of the last 2k tokens (abort if at most theta), 8-gram repeat rate of the last 2k tokens (abort if at least theta)} and checkpoint tau in {8k, 16k, 24k}, directions fixed by theory. Abort is considered only if the thinking channel is still open at tau.
- **Selection (frozen):** choose (signal, tau, theta) with the largest training L subject to at most 2 aborted C′ attempts among 120; ties go to the later tau, then to signal order as listed; if no candidate has training L above 0, the rule abstains. The static cap b in {8, 12, 16, 20, 24, 28, 32, 40, 48}k is chosen by maximum training saved tokens under the same constraint.
- **Controlled:** the same traces for rule and cap (an aborted attempt is a prefix of its full trace, so replay is exact); generated tokens charged; no judge, restart or second attempt.
- **Baselines:** one full 48k attempt (L = 0 by definition) and the static cap.
- **Known-answer tests:**
  1. A never-abort replay reproduces the stored token total, and 52 of 125 truncated; for the 120 clean attempts `T == n_ids == len(logprobs)`.
  2. A synthetic bank with a planted separation (d′ = 2.2 at 16k) is recovered to within ±1.0 U of the analytic L.
  3. With d′ = 0, the pipeline abstains in at least 90% of 200 simulated banks.
  4. The policy file is hashed (sha256) before any fresh generation.
  5. The Clopper–Pearson routine reproduces the known upper bound for 0 events in 441 trials.
- **Stage 1 draw:** N problems by seeded draw (seed 20261204) from `heldout_pool.json`, in two blocks. After block 1 the look may stop spending only (for example if the lower bound cannot reach 2.0); it changes no claim status. One final inferential decision after all N.

## Metrics
- **Primary:** `guarantee_L` per attempt = 0.5·saved ktok − 100·(aborted C′ attempts); mean with problem-clustered one-sided 95% bounds, no refit.
- **Risk:** `completion_loss` = mean of A·C′, one-sided Clopper–Pearson 95% upper bound for rule and cap.
- **Secondary (descriptive):** empirical AUC and ROC of truncated against later finishers at each tau; in-sample best L; oracle ceiling; saved ktok of rule and cap; abort and false-abort counts; within-problem AUC; error and cancelled attempts as their own categories.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 in-sample best L below 2.0 | Resource screen only: stop spending on this configuration; population performance unresolved | none; park C-0247 | P: new idea |
| Stage 0 in-sample best L at least 2.0 and N fits pool and GPU cap | Worth a fresh confirmation | none | run Stage 1 |
| Stage 0 passes but N exceeds the pool or 16 GPU-hours | Infeasible or underpowered; no clipping | none | D: redesign |
| Stage 1: lower bound above 2.0, both loss bounds at most 0.02, paired saving over cap at least 2 ktok | Extra savings under the certified bound; not a utility win | C-0247 to supported only if the reviewer endorses | P or D: second pool, then offline validity adjudication |
| Stage 1: loss certification fails for rule or cap | Savings not comparable | none; report an exploratory trade-off | P |
| Stage 1: lower bound above 2.0 but cap saves as much | Signal adds nothing over a calibrated cap | none | fold into the static-cap line |
| Stage 1: upper bound below 2.0 and certification holds | Guarantee retired; actual utility undecided | C-0247 killed | P |
| Interval straddles 2.0 | Imprecise | none | P |
| Generation or replay could not run as designed | Infeasible, not falsified | none | D: redesign |

## Budget
- Stage 0: 0 GPU-hours, about 1 CPU-hour.
- Stage 1 (only if the screen passes, about 25% [SPEC]): about 0.02 GPU-hours per attempt from E-0114's recorded 2.59 GPU-hours for 125 attempts, so N = 441 costs about 8.8 plus 0.5 for server start, about 9.3 GPU-hours, below the 16 GPU-hour cap. The cost records are to be reconciled during preparation. Expected cost over both stages about 2.3.

## Pseudocode
```
S0: rows = bank[cat in {COMPLETED,TRUNCATED}, j<=3]                  # 120 attempts, 30 problems
    signals at tau in {8k,16k,24k} from logprobs, token_ids; open = think is None or think >= tau
    in_sample_best = max L over (signal,tau,theta) s.t. aborted_Cprime <= 2
    s_att = sd of attempt-level L; N = ceil((2.80*s_att/2.0)^2)
    gate = in_sample_best >= 2.0 and N <= min(520, GPU cap); write policy.json, sha256
S1: draw N fresh problems; generate 1 attempt each (cap 48k, high effort, logprobs); store traces
    apply frozen rule and cap by replay; guarantee_L, saved_ktok, aborted_Cprime per attempt
    problem-clustered one-sided 95% bounds (no refit); Clopper-Pearson loss bounds; write metrics.json
```

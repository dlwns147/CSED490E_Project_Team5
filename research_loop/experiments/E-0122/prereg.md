# Preregistration — Any-position printed-gold scan: hindsight ceiling on wrong E-0107 Euler attempts

- Type: diagnostic (CPU only; a hindsight bound for one frozen reader class, not a selector)
- Target claims: C-0174; related: C-0191 (killed, not revived), C-0100
- Code change: small (extends the E-0117 reader to every number in every delivered tool output)
- Depends on: none
- Decision this informs: whether any literal-number printed-candidate reader has accuracy headroom worth a deployable reader test. The smallest effect that matters is h = 0.02 (2 accuracy points); 0.05 is the exploratory target.
- Inputs (the executor confirms the three raw logs are readable at launch, because they are symlinks):
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_attempts.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results/bank_events.jsonl`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/code/e0107_bank.py`
  - `~/SJ/POSTECH/nlp/host/rloop/experiments/E-0117/code/e0117_printfb.py`
- Start from: `e0117_printfb.py` (event join, 4,000-character delivery boundary, number tokenizer); change the reader to collect every integer and decimal from every cell of every try. Freeze the grammar before reading any gold value.
- One-item command: `python <engine-assigned experiment dir>/code/e0xxx_anyscan.py ~/SJ/POSTECH/nlp/host/rloop/experiments/E-0107/results <new results dir> onecheck` (problem pe153)
- Expected fields: per attempt `key`, `pid`, `wrong`, `n_cells`, `n_tries`, `n_numbers`, `H` (wrong and gold present), `first_hit_cell`, `first_hit_try`, `shuf_H`, `submitted`.
- Question: Over the attempt-level, problem-weighted population, how often is a wrong attempt's gold answer visible in tool output the model actually saw?

## Machine-readable predictions
```predictions
- claim: C-0174
  role: kill
  metric: h_hi
  group: all_attempts
  direction: below
  threshold: 0.05
  why: "the exploratory 5% lost-correct target is rejected for the frozen literal-number class; the 2% question stays open unless the bound is also below 0.02"
- claim: C-0174
  role: win
  metric: h_minus_shuffled_lo
  group: all_attempts
  direction: above
  threshold: 0.02
  why: "the gold answer is printed in wrong attempts at least 2 accuracy points more often than coincidence, so a reader frozen before labels deserves a fresh-bank test"
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0174 headroom ≥ 0.05 | h ≥ 0.05 and above the shuffled-gold h | Upper bound of h below 0.05 |
| Coincidence artifact | h about equal to shuffled-gold h | h minus shuffled above 0 |

## Design
- **Estimand:** h = (1/N) Σ_i (1/m_i) Σ_j H_ij over problems i with m_i attempts, H_ij = 1 when attempt j is wrong and the gold appears (numeric equality) in an eligible delivered output. 100h is the hindsight accuracy-rescue ceiling in percentage points for selectors restricted to the frozen candidate set.
- **Descriptive only:** fraction of problems with any hit among wrong attempts (never multiplied with an error share).
- **Controlled:** same E-0107 attempts, same 4,000-character delivery boundary, same strict grader. Shuffled-gold control uses the gold of 20 random other problems with identical weighting.
- **Precision:** bootstrap whole problems (10,000 resamples), keeping their attempts. With about 100 wrong-attempt problems and zero events, the problem-level upper bound is near 3%, which excludes 5% but not 2%; this is stated before running.
- **Sanity tests:** positive control (correct attempts show gold in at least 138 of 260, the E-0117 final-cell floor); planted test (insert gold into one earlier cell of 10 wrong attempts, recover 10 of 10).

## Metrics
- **Primary:** h with its bootstrap interval, and h minus shuffled-gold h.
- **Secondary:** problem-level any-hit rate (descriptive), first-hit position relative to submission, finish and output-kind strata, token cost of attempts with a hit (rule 13).

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| h upper bound < 0.02 | No substantial accuracy headroom for this class | None (exploratory; C-0174 noted as excluded for this class) | A; no reader work |
| 0.02 ≤ h upper bound < 0.05 | 5% target rejected, 2% unresolved | None | A; fold into the next fresh bank |
| Win row met | Hindsight headroom above coincidence | None; does not revive C-0191 | P: a reader frozen before labels on a fresh bank |
| Interval crosses boundaries otherwise | Imprecise | None | A |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 1 h CPU

## Pseudocode
```
A = attempts(E-0107); freeze grammar G (integers, decimals, numeric equality)
for a in A: nums = numbers(G, every delivered cell of every try)
            a.H = wrong(a) and any(eq(n, gold[a.pid]) for n in nums)
            a.shuf_H = mean over 20 donors of (wrong(a) and any(eq(n, gold[donor])))
h = mean over problems of (mean over attempts of H); CI = problem bootstrap
write metrics.json {group: all_attempts, h, h_hi, h_minus_shuffled_lo, ...}
```

**HOLD at the pilot stage.** The 24 development theorems show a gain of **16.15 percentage points**. The projected 95% half-width on 128 theorems was **3.90 points**, above the registered 3-point limit. The precision rule therefore required a stop. All six arms cover the 24 development theorems. None has a fresh result on the 128 held-out theorems.

| Arm | Pilot success | Mean charged tokens |
|---|---:|---:|
| First countermodel survivor | 46/48 = 95.83% | 3,948.54 |
| Guard-1 | 32/48 = 66.67% | 2,488.13 |
| Guard-2 | 37/48 = 77.08% | 2,941.77 |
| Guard-3 | 37/48 = 77.08% | 3,044.81 |
| Guard-4 | 38/48 = 79.17% | 3,098.90 |
| Majority-4 | 40/48 = 83.33% | 9,950.50 |

Each theorem contributes the mean of its two wordings. At 3,948.54 tokens, the matched hull mixes 87.60% Guard-4 with 12.40% Majority-4, giving 79.68% success. The per-theorem gain rows independently give the same margin: 16 zeros, four gains of 0.5, three of 0.4380 and one of 0.5620 average to 0.1615.

The reported 5,000-resample paired theorem bootstrap recomputes the hull and gives a pilot 95% interval of **[7.93, 25.10] percentage points**. Thus the observed pilot gain clears even the 5-point win threshold within sampling uncertainty. The precision gate asks a different question. Scaling the bootstrap SE of 0.04594 from 24 to 128 theorems gives the 3.90-point half-width and a projected requirement of **217 theorems**. The fixed-weight paired SD of 0.23456 also fails the gate, giving 4.06 points and 235 theorems.

**Two implementation issues affect the comparison.** First, `proc209.py` passes reference classes from every split into `proc171.class_info`. That function automatically admits a matching reference class as veto-free and can reuse its stored Lean result. The selector therefore has access to held-out reference information through the veto flag. The production typed grader is in use, the historical replay matched all 256 labels (182 successes), and the planted test found 60/60 countermodels. Neither test measures how often candidate-only search would reproduce the reference-assisted selector’s choices.

Second, Majority-4 merges equal isomorphism-class IDs without invoking the registered bidirectional equivalence grader. The production grader explicitly distinguishes class equality from name-sensitive equivalence. A merge can therefore change the largest class and its representative. Majority-4 has positive weight in the observed hull, so this can change the gain and its projected precision. The hull code also flattens the curve beyond its highest-success point, which can spend less than the registered token target in bootstrap resamples. The full-pilot mixture itself matches the token target.

The development generation and processing jobs both have rc 0 and logs covering 192 draws and 48 wording groups. The successful smoke generation has an rc-0 log for job 1731302 but no `jobs.jsonl` entry. Its separately recorded duplicate, job 1731398, was cancelled with rc 1. The final analysis also lacks a ledger entry. These provenance gaps do not change the arithmetic of the pilot stop.

On development data, the veto fired on 30/159 guard-passing draws, and 128/129 survivors scored faithful. Of 16 unsuccessful one-shot submissions, nine failed the guard, seven were vetoed, and zero passed the guard and survived the veto.

```audit
pass: false
verdict: hold
interval: "24-theorem pilot gain +16.15 pp; reported paired hull-recomputed 95% bootstrap CI [+7.93, +25.10] pp. Held-out interval unavailable."
blocking:
  - "Reference-class lookup across splits can determine veto survival and reuse stored Lean labels."
  - "Majority-4 bypasses registered bidirectional equivalence checks for equal isomorphism-class IDs, potentially changing the matched rival and precision gate."
nonblocking:
  - "The registered precision stop explains the absence of fresh held-out coverage. The finalizer exports development rows in eval mode."
  - "The hull flattens after peak success, allowing a cheaper baseline in some resamples. The observed full-pilot mixture is exactly token-matched."
  - "The successful smoke generation and final analysis lack jobs.jsonl entries. The cancelled smoke duplicate is recorded separately."
```
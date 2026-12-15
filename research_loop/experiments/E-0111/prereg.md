# Preregistration — T08 F1: bounded feedback replay for ONE inside the self-test-prompted setting

- Type: descriptive pilot (secondary; Part A; NOT the standard no-check setting; zero GPU)
- Target claims: C-0177; reports on C-0150
- Code change: small (CPU replay reading P03 rows)
- Depends on: prereg 1 manifest and frozen reader code (shared reconstruction rules)
- Question (one sentence): For ONE only, how many accuracy points does the reference-derived parser feedback add on P03 rows, with unidentifiable attempts bounded?

## Machine-readable predictions
```predictions
- claim: C-0177
  role: win
  metric: accuracy_pct
  group: ONE_EF
  vs: ONE_FIRST
  direction: above
  threshold: 1.5
  why: "feedback adds at least 1.5 points to ONE inside the self-test setting"
- claim: C-0177
  role: kill
  metric: accuracy_pct
  group: ONE_EF
  vs: ONE_FIRST
  direction: below
  threshold: 1.0
  why: "below 1 point the feedback is immaterial for ONE"
```

## Design
- **Identity (ONE only).** acc_EF − acc_first = π_u·ρ under the fixed benchmark grader, applied only to attempts whose first submission is verified to be zero-scored by the identical parser. Not extended to RESTART, short-1@k or ASC-2.
- **Reproduction first.** Reproduce the P03 text baseline from stored `a_norm`.
- **Unresolved handling.** Attempts whose first-submission object is a 300-character prefix or whose execution boundary is ambiguous are unresolved. Report the accuracy difference as bounds over those attempts, and a point estimate only on the identifiable subset.
- **Power.** MDE = 2.80·SE from the paired source-problem clustered bootstrap, computed before labels. If it exceeds the plausible 2.4 points, the run stays descriptive with no status decision.
- **Known-answer tests.** A synthetic panel with planted π_u = 0.05, ρ = 0.5 recovers 2.5 ± 0.3 points. Attempts with no feedback give equal EF and first-submission outputs.

## Decision rule
| Outcome | Interpretation | Next stage |
|---|---|---|
| Identifiable subset below 50% of triggered attempts | only bounds reported | A |
| Lower limit ≥ 1.5 | feedback is material inside the self-test setting; prereg 1 is the primary comparison regardless | A |
| Upper limit < 1.0 | feedback immaterial for ONE | A |
| otherwise | imprecise | A |

Claim statuses do not change.

## Budget
- Max GPU-hours: 0 (CPU, ≤ 2 h); wall-clock 3 h

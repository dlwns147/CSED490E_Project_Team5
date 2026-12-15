# Preregistration — OWNADJ-3: bounded blind audit of the strict judge's precision on our own completed proofs (id assigned by the queue; replaces the never-executed E-0128)

- Type: diagnostic (pilot tier; instrument check; no policy is compared; no automatic claim-status change)
- Part: P, standard no-check setting. The judge, the labeller and the PI are offline measurement instruments and are never part of a method. Claude does all labelling; Codex only reviews (rule 9).
- Target claims: C-0217 (strict-judge precision on its 45 accepted completed own proofs). It informs how the running E-0124 (forced bounded proof) and E-0125 (gpt-oss-20b to 120b cascade) screens are read: they stay judge-labelled and exploratory whatever this returns. It does not test C-0111 (length-dependent judge error) or self-preference.
- Code change: small (new script `code/ownadj.py` with subcommands `gate`, `dump`, `score`; it calls no judge and no GPU, and imports `parse_judge` from `host/rloop/experiments/E-0124/code/pforce.py`).
- Depends on: none.
- Inputs:
  - `host/rloop/experiments/E-0114/results/bank.jsonl` (180 rows; the 73 with `cat` = COMPLETED hold the proof text and `pid`; exists).
  - `host/rloop/experiments/E-0114/results/judge.jsonl` (73 stored strict-judge readings with `pid`, `j`, `verdict`, `score`; exists).
  - `host/rloop/experiments/E-0114/results/sanity_set.json` (40 human-labelled OPC proofs; exists) and `host/rloop/experiments/E-0114/results/sanity.json` (the judge's rows on them; exists).
  - `host/rloop/experiments/E-0124/code/pforce.py` (function `parse_judge`, the repaired score parser; exists) and `host/rloop/experiments/E-0124/results/tests.json` (45 accepted under the repaired parser; exists).
- Start from: `host/rloop/experiments/E-0124/code/pforce.py` (`parse_judge`) and `host/rloop/experiments/E-0114/code/pscreen.py` (strict prompt wording, used as the labelling rubric). New script for everything else.
- One-item command: `python host/rloop/experiments/E-NEW/code/ownadj.py dump --n 1 --out /tmp/oa1` (the queue replaces `E-NEW` with the assigned id; it writes one blinded proof file and a separate key file).
- Expected fields: blinded item `item_id`, `problem`, `proof_text` (final channel only); key file `item_id`, `source` (own or sanity), `pid`, `j`, `judge_verdict`, `judge_score_repaired`, `human_label` (sanity only).
- Question (one sentence): Among the 45 judge-accepted completed own proofs, can the PI certify at least 7 invalid ones (precision at most 0.844 against about 0.93 predicted), or certify at most 9 invalid with one-sided 90% confidence (precision at least 0.80), or neither?

## Machine-readable predictions
Diagnostic of an instrument: no win or kill role. The analysis stage must read `metrics.json` directly, because the engine's summary of a `direction: above` row can print "predicted < threshold".
```predictions
- claim: C-0217
  metric: pi_confirmed_invalid_count_K
  group: strict_judge_own
  direction: above
  threshold: 6.5
  why: "At least 7 of the 45 judge-accepted own proofs confirmed invalid by the PI certifies precision of at most 0.844, at least 0.086 below the 0.93 predicted from corpus error rates."
- claim: C-0217
  metric: adequacy_lb90_precision
  group: strict_judge_own
  direction: above
  threshold: 0.80
  why: "A one-sided 90 percent exact lower bound of at least 0.80 on precision, valid only when K is at most 6 and the random unflagged sample was read, falsifies the shortfall prediction at this size."
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0217: precision of the strict judge on its 45 accepted own proofs is materially below corpus prediction (about 0.79 vs 0.93) | I about 9–10 invalid; K about 8 of 9 if Claude detects 90 percent of invalid proofs; P(K at least 7) about 0.95; about 0.46 if detection is 0.7 | I about 3; K at most 3; P(K at least 7) at most about 0.05 |
| Trivial rival 1: Claude over-flags valid proofs | Many flags, few confirmations; K stays near 3; no certificate | Flags and confirmations both high |
| Trivial rival 2: precision is low because fewer own proofs are valid or the makeup differs | A certificate fires but is reported as "judge overstates our accuracy on these proofs", never as self-preference | A certificate fires together with a matched own-versus-other gap, to be bought only afterwards |
| Trivial rival 3: Claude misses invalid own proofs more than invalid sanity proofs | Shortfall under-detected; a null result is only unresolved; the random unflagged sample measures the miss rate | n/a |

## Design
- **Decision informed.** Whether a material precision problem of the strict judge on our own proofs is established (then adjudicated labels are required before any Part P gain is credited, and C-0110 is reviewed for revival), or not established (the screens remain exploratory and the proof-judging instrument is audited further).
- **Smallest effect that would change the decision.** A precision shortfall of about 0.09–0.14 (precision of at most 0.844, against 0.93 predicted). Reference MDE ≈ 2.80·s_D/√n with s_D = 0.28, n = 45 and a design effect of 1.2 is about 0.13 [INFER].
- **Expected noise.** The primary procedure is a failure certificate, so noise enters through Claude's unknown detection rate on its own proofs. Hand-derived power at precision 0.79 is about 0.95 if detection is 0.9 and about 0.46 if it is 0.7 [INFER]; the gate recomputes these by simulation.
- **Manipulated variable.** None; observational audit.
- **Controlled variables.**
  - Rubric: the strict 7/7 prompt wording.
  - Proof text: final channel only.
  - Order: a shuffled list mixing own and sanity proofs, with no origin tag.
  - Blinding: the labeller sees no judge verdict, score, arm, token count, length or origin.
  - Parser: the repaired parser (45 accepted); the old-parser (44) version of every number is also reported.
- **Strongest simple baseline.** The prediction from stored corpus error rates (false-accept 0.10, false-reject 0.15, acceptance 44/73): precision about 0.93, so about 3 invalid among 45. The old design's labeller-only precision is reported as a biased comparison.
- **Population and limits.**
  - The 73 completed attempts of E-0114's high-effort arm over 30 problems; completion selects against long attempts, so no population claim and no arm contrast (rule 16).
  - Claude's detection rate on own proofs may differ from its rate on sanity proofs; the random unflagged sample measures it.
  - The PI is assumed to confirm invalidity without error.
- **Flag rule (fixed before reading).** For each proof Claude gives one of VALID, INVALID (quoting the first false step) or CANNOT-DECIDE. CANNOT-DECIDE counts as a flag.
- **Step 1: confirmation of flagged proofs.**
  - The PI sees flagged judge-accepted proofs in seeded random order with Claude's quote.
  - Each gets one of four states: confirmed-invalid, confirmed-valid, undecidable, unread.
  - Review stops at 7 confirmed-invalid, or after 14 items read, or when flags run out.
  - Undecidable and unread count as possibly invalid in every upper bound on invalid counts.
- **Step 2 (adequacy, run only if Step 1 ends with K at most 6 and the PI agrees).**
  - The PI reads 10 unflagged judge-accepted proofs drawn by seed, independent of Claude's labels within that stratum.
  - Exact one-sided 90% hypergeometric upper bound M on invalid proofs in the unflagged stratum.
  - Total upper bound on invalid proofs: B = K + (possibly-invalid flagged proofs) + M.
  - Adequacy lower bound on precision: 1 − B/45.
- **Outcomes, mutually exclusive by precedence.**
  1. INFEASIBLE, decided before any labelling.
  2. SHORTFALL if K is at least 7.
  3. ADEQUATE if K is at most 6 and 1 − B/45 is at least 0.80.
  4. UNRESOLVED otherwise.
- **Sanity-set screen (mechanical, fixed before labelling).** A sanity proof is excluded from the detection-rate sensitivity analysis if its text is under 600 characters or contains a failure-to-solve notice from a fixed keyword list. E-0127's audit found one such OPC row labelled valid [OBS:host/rloop/experiments/E-0127/audit_codex.md]. Excluded items are listed.
- **Known-answer and sanity tests.**
  1. **Join (CPU).** Each of the 73 completed bank rows matches exactly one stored judge reading by (`pid`, `j`), and the repaired parser reproduces 45 accepted and 28 rejected; otherwise INFEASIBLE.
  2. **Planted operating characteristics of the actual procedure (CPU, before labelling).**
     - Simulated procedure: seeded random review order, the 14-item cap, stop at K = 7, undecidable outcomes, missed errors, K = 0, and problem-level clustering of invalidity (beta-binomial draw with intraclass correlation 0.1 over 30 problems).
     - Planted cells: precision 0.93, 0.86 and 0.79; Claude detection 0.9 and 0.7; Claude false-flag rate 0.0 and 0.2.
     - Required: P(SHORTFALL) at least 0.80 at precision 0.79, detection 0.9, at both false-flag rates; P(SHORTFALL) at least 0.40 at precision 0.79, detection 0.7; P(SHORTFALL) at most 0.08 at precision 0.93 at both detection rates.
     - Also required: the exact hypergeometric bound in Step 2 covers at least 0.90 on planted data.
     - If any requirement fails, the run is INFEASIBLE by design (not falsified) and no proof is labelled.
  3. **Blinding (code).** Labels are written and their sha256 stored before the key file is opened; `score` refuses to run otherwise.

## Metrics
- **Primary:**
  - K, the count of PI-confirmed invalid proofs among the 45 accepted.
  - The hard bounds V/45 ≤ precision ≤ 1 − K/45, where V is the count of confirmed-valid accepted proofs (reported with the states of every flagged proof).
  - The outcome label from the precedence rule.
- **Secondary, descriptive only:**
  - K_flag and the share of flags the PI confirmed.
  - Step 2: invalid count x among the 10 sampled unflagged proofs, and Claude's own-proof miss-rate estimate with its exact interval.
  - Conditional sensitivity analysis, labelled as conditional on t_own = t_L: precision_c = 1 − (K/t_L)/45, with t_L the detection rate on the screened human-invalid sanity proofs and a Jeffreys interval; not used for any decision.
  - Claude's false-reject rate and balanced accuracy on the human-valid and human-invalid sanity proofs.
  - Of the 28 judge-rejected own proofs, how many Claude calls valid.
  - Own-versus-sanity false-accept contrast (minimum detectable difference about 0.25 [INFER]).
  - The old-parser (44) version of every number.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| INFEASIBLE: join fails or planted-gate fails | Could not be run as designed; neither falsified nor imprecise | none | D: a human-adjudicated sample of judge-accepted proofs or a ProofBench subset |
| SHORTFALL: K at least 7 | Precision of the strict judge on these proofs is at most 0.844, at least 0.086 below corpus prediction; the judge overstates our accuracy on these completed proofs; not self-preference | note on C-0217; no automatic status change at pilot tier; C-0110 reviewed for revival | P: adjudicated labels are required before any proof-method gain is credited; a matched own-versus-other test may then be bought |
| ADEQUATE: K at most 6 and lower bound at least 0.80 | No material precision problem at this size on the completed baseline proofs; smaller biases and other arms are not covered | note on C-0217; no automatic status change at pilot tier | A: E-0124 and E-0125 stay exploratory; adjudicate a blinded sample per compared arm before crediting any gain |
| UNRESOLVED: otherwise, including an exhausted cap with K below 7, Step 2 not run, or PI confirmation not returned | Imprecise: ran, but too few human-established labels to decide; the hard bounds are reported | none | A: report bounds; enlarge with proofs from E-0124 and E-0125, or buy the PI sample |

## Budget
- **Max GPU-hours:** 0.
- **Max wall-clock:** 3 h of Claude time (gate, dump, labelling of 113 proofs at about 5–6 thousand tokens each, about 0.65 million tokens, and scoring), plus PI time: Step 1 at most 14 items (about 30–60 minutes) and optional Step 2 at most 10 items (about 40–60 minutes). Labelling tokens are measurement cost and are never charged to a policy's utility.

## Pseudocode
```
gate:   test 1 (join); test 2 (planted operating characteristics of the capped procedure, 300+ clustered replications per cell; Step 2 bound coverage); INFEASIBLE if any fails
dump:   screen the 40 sanity proofs; write the 40 + 73 blinded items in random order (identical rubric text) and the key file separately
label:  Claude labels every item VALID / INVALID(quote the first false step) / CANNOT-DECIDE without opening the key; save labels.json and its sha256
step1:  pi_confirm.md = flagged judge-accepted proofs in seeded random order, with Claude's quote; PI marks confirmed-invalid / confirmed-valid / undecidable; stop at 7 confirmed-invalid or 14 read
step2:  only if K <= 6 and the PI agrees: pi_sample.md = 10 seeded-random unflagged accepted proofs, no Claude verdict shown; PI marks the same four states
score:  open the key; K, V, hard bounds; if step 2 ran, exact hypergeometric upper bound M and B = K + possibly-invalid flagged + M; outcome by precedence; write metrics.json with every predicted key
```

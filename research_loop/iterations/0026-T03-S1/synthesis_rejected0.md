# Synthesis: iteration 26, stage S1 (diagnose), thread T03

**Summary.** Only one candidate (B) proposed anything. Candidate A turned in a two-sentence status note with no proposals, and both reviews call it fatally incomplete. B proposes a zero-GPU, CPU-only feasibility diagnostic. It asks what the stored final-message confidence field `final_lp` actually measures, which decides whether C-0083 (wrong Euler attempts have the more confident final message within same-problem pairs) can be tested on stored rows. Both reviews checked B's code observations against the source and confirmed them. One review added a concrete confound that B's own code reading implies: the first retained value is probably a near-deterministic boundary token, `<|message|>`. That token inflates the mean confidence of short final messages. The review also gave a closed-form conservative power bound. I merged both additions into one preregistered diagnostic, E-0101. Confidence is moderate. The code facts are solid, but how often they affect historical rows is unknown until the census runs.

## 1. Convergent

Only B has content, so nothing is supported by both candidates. Both reviews agree on four points about B. Review agreement is not evidence; it only shows which points survived review.
- B's code observations are accurate. Both reviewers checked them against `poc/lp_session.py` and `poc/tir_dispute2.py`. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py]
- B does not overclaim. The diagnostic settles a measurement question and cannot by itself establish or falsify the confident-shortcut mode in C-0053. [INFER]
- The statistical repair is valid but not finished. Tie and eligibility counts alone cannot give the covariance between two seed blocks of the same problem. [INFER]
- B's distinction between "infeasible on these artifacts" and "falsified" must be kept. [INFER]

## 2. Divergent (single-source points that survived review)

**From B:**
- **`final_lp` construction.** The logger finds the last `<|channel|>` token that is followed by a token beginning with `final`. It keeps log-probabilities from position j+2 onward, drops `None` values, keeps the first 64 and rounds them to 3 decimals. Token identities are not stored. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py]
- **Prefix and suffix mismatch.** `tir_dispute2.py` stores the final text as its *last* 2,000 characters (`fin[k][-2000:]`), while `final_lp` keeps a *prefix* of the final message. Re-tokenizing the stored text therefore cannot in general recover the retained positions. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]
- **Finish-reason bug in the previous design.** The writer stores the raw `finish_reason` and compares it with `"stop"`. The E-0052 pseudocode from the previous iteration filtered on `finish=="normal"`, which on these fields would make every row ineligible. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [OBS:prev/synthesis.md]
- **Contamination identity.** Suppose the retained positions are exactly m content positions plus b boundary positions, and no content probabilities are missing. Then, before rounding, the stored mean minus the content-only mean equals b/(m+b) × (mean boundary log-probability − content-only mean). [INFER]
- **Problem-level pair score.** For a future correctness test, each pair scores 1 if the wrong member is more confident, 0 if the right member is, and ½ for a tie. Scores are averaged within each problem first, and both seed blocks of a problem are resampled together. [INFER]

**From the reviews (repairs adopted into the merged design):**
- **Boundary-token length confound (R2).** Because the slice starts at j+2, the first retained value is probably `<|message|>`, which has a log-probability near 0. This is an inference from token layout and has not been verified on stored rows. Such a token raises the mean more for short final messages. If wrong members write shorter final messages, this artefact alone could produce the C-0083 reversal. The check: recompute the within-pair rate with the first retained value dropped, and stratify by final-message length. [INFER]
- **C-0083 already targets the logger-defined statistic (R2).** Its ledger statement defines confidence as the mean over the retained tokens, at most the first 64. Recovering the rounded stored statistic is therefore the claim's own endpoint, not a fallback. An unrounded content-only mean is a separate, secondary object. [OBS:knowledge/claims.jsonl]
- **Name each recovered object separately (R1).** Token positions, rounded stored values and the unrounded content mean are three different targets. Rounding alone already rules out exact recovery of unrounded values. [INFER]
- **Stronger known-answer test (R2).** A fixture pair that is non-identifiable by construction proves little on its own. Add a byte-identical replay: a synthetic response with known token identities, passed through the actual `LPSession` slicing and `summary()` code, must reproduce `final_lp` exactly. [INFER]
- **Fixture witness versus dataset finding (R1).** Fixtures show non-identifiability *of the schema*. Recoverability of each historical row must be reported separately. [INFER]
- **Conservative MDE (R2).** A tie-adjusted problem-level score lies in [0, 1], so its standard deviation is at most 0.5 and MDE ≤ 2.80 × 0.5/√n. At n ≈ 49 problems that is about 0.20. [INFER]
- **The same bug affects C-0082 (R2).** The `"normal"`/`"stop"` error also sits in the eligibility filter planned for C-0082 (more tool calls identify the right attempt in the restricted stratum). [INFER]
- **Execution handoff (R1).** The diagnostic needs a fixed input-discovery rule, field paths, duplicate handling, a fixture entry point and a list of output artifacts. The prereg below specifies them.

## 3. Conflicts

There are no conflicts between the candidates, since A has no content. There is one tension between B and a review: whether the goal is the unrounded content-only mean (B) or the logger-defined statistic (R2). The ledger text settles it. C-0083's endpoint is the stored statistic, so that is the primary target in the prereg, and the content-only and boundary-dropped variants become secondary. The cheapest remaining check is to inspect `tokens[j+1:j+3]` on one synthetic fixture to confirm that `<|message|>` is included. It costs minutes of CPU.

## 4. Dropped

- **Candidate A in full.** Both reviews found it fatal: it is a status note that contains no proposal, so there is nothing to merge. Its mention of `PREREG_DIFF.md` carries no claim that could be checked.
- **Adding C-0082 as an endpoint of this diagnostic.** B advised against it and both reviews agreed: it would widen scope without resolving the measurement question. Only the bug note is carried forward.

## 5. Ranked shortlist

1. **E-0101: `final_lp` recoverability plus a boundary-token check on stored Euler initial attempts (0 GPU-hours, at most 2 CPU-hours).** It is the only proposal, it is cheap, and it fixes a design bug that would have emptied the previous eligible set. It also tests the most likely artefactual explanation of C-0083.
2. **(Deferred) Correctness test of C-0083 on the stored statistic.** It runs only if E-0101 shows the statistic is recoverable and the conservative MDE ≤ 0.20 is met with the actual number of eligible problems.
3. **(Deferred) C-0082 restricted-stratum test with the corrected `"stop"` filter.** It is owned by this thread, but only after E-0101.

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0083","status":"hypothesized","notes":"Iteration 26: the stored final_lp field (poc/lp_session.py) keeps log-probabilities from two tokens after the final-channel marker, drops missing values, keeps the first 64 and rounds to 3 decimals, while tir_dispute2.py stores only the last 2,000 characters of the final text; the first retained value is probably the near-deterministic <|message|> token, which would inflate short messages' mean confidence. E-0101 checks recoverability and whether dropping that value removes the reversal. The previous E-0052 eligibility filter used finish=='normal', but the writer records 'stop', so that filter would exclude every row."}
{"op":"update","id":"C-0082","status":"hypothesized","notes":"Iteration 26: the planned eligibility filter for 'finished normally' must use the raw finish reason 'stop' written by tir_dispute2.py, not 'normal' as in the iteration-22 pseudocode."}
{"op":"add","id":"C-0085","kind":"hypothesis","title":"Boundary token inflates short final-message confidence","statement":"The stored final-message mean log-probability in Euler no-check attempts includes a near-deterministic boundary token (<|message|>) as its first retained value, which raises the mean more for shorter final messages, so any within-pair confidence reversal in C-0083 may be a final-message-length artefact rather than a confident-shortcut mode.","status":"hypothesized","evidence":[{"type":"log","ref":"~/SJ/POSTECH/nlp/poc/lp_session.py"}],"parents":["C-0083"],"predictions":["On a synthetic fixture replayed through LPSession, the first retained final_lp value corresponds to <|message|> with log-probability above -0.01.","On stored Euler one-right pairs, the wrong-member-more-confident rate moves toward 0.5 when the first retained value is dropped, and the move is larger for pairs whose shorter final message has under 16 retained values."],"falsified_by":"The fixture replay shows the first retained value is a content token, or dropping the first retained value changes the stored within-pair rate by less than 0.02 in every length stratum.","source":"B"}
```

~~~prereg
# Preregistration — E-0101: Recoverability of stored final-message confidence and boundary-token check (Euler, no-check)

- Type: diagnostic (PILOT tier; it promotes no claim)
- Setting: (iii) no check (standard). No model calls, 0 GPU-hours.
- Target claims: C-0083 (final-message confidence reversed within Euler pairs), C-0085 (a boundary token inflates the confidence of short final messages), with C-0082 for the eligibility fix only.
- Question: does the stored `final_lp` field identify the statistic C-0083 names, and does dropping its first retained value (probably `<|message|>`) change the within-pair direction of confidence?

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| H-rec: the stored statistic is recoverable per row (C-0083 precondition) | ≥ 90% of eligible initial attempts have a non-empty `final_lp`, a known lineage and a finish reason in {stop, length, calls} | < 90%, or lineage missing → INFEASIBLE |
| C-0085: boundary token at position 0 | Fixture replay: index 0 of `final_lp` is the `<|message|>` token with log-probability > −0.01; on stored rows, the median of the first value > −0.01 while the median of the remaining values is lower | Index 0 is a content token, or the stored first-value median ≤ −0.01 |
| C-0085: artefact drives the reversal | The wrong-is-more-confident rate r_F moves toward 0.5 by ≥ 0.02 when the first value is dropped, with the largest move in the short-message stratum (fewer than 16 retained values) | The change is < 0.02 in every stratum |

## Design
- Manipulated variable (analytic only): include or drop the first retained `final_lp` value.
- Controlled variables: the same stored rows, model gpt-oss-120b, `tir_dispute2` S0 harness and problems. Pairs are formed only within seed pair 14/15 and within 16/17. Only initial attempts are used; keys `ref`, `judge` and `small` are excluded.
- Eligibility, fixed before correctness is joined: `finish == "stop"` (raw writer value; NOT "normal"), parsable `ans`, non-empty `lp.final_lp`. Missing fields stay missing.
- Strongest simple baseline: whole-trace `tail_conf` within-pair rate on the same pairs (descriptive).
- Data discovery rule: the stored Euler `tirdis2` result rows for seeds 14–17 that `docs/prereg/PREREG_DIFF.md` refers to. Write a manifest (path, sha256, row count per seed). If they cannot be located, or two files claim the same seed, stop → INFEASIBLE. For duplicate (problem, seed) rows, keep the first and count the rest.
- Seeds: two seed pairs (fewer than 3; stated limitation). Results are reported per seed pair and pooled.
- Known-answer tests (must pass before any stored row is read):
  1. Byte-identical replay. Build synthetic token and log-probability lists covering the marker, `<|message|>`, `None` entries, more than 64 content tokens and a final text longer than 2,000 characters. Feed them through the actual `LPSession` slicing line and `summary()`. The output must exactly equal hand-computed `final_lp`, and the stored final text must be the last 2,000 characters.
  2. Non-identifiability witness. Two fixtures with the same `final_lp` but different unrounded content means: the code must report "not identifiable" for the content mean.
  3. Planted effect. On a synthetic paired panel of 50 problems with planted r_F = 0.80, the clustered bootstrap interval must contain 0.80 and exclude 0.5.

## Metrics
- Primary (descriptive feasibility): the per-row recoverability census, with counts per failure kind: missing `final_lp`, missing lineage, finish not "stop", unparsable answer, duplicates, fewer than 64 values (short message), exactly 64 values (truncated prefix).
- Secondary (descriptive; no claim promotion in the pilot tier):
  - r_F computed with and without the first value, in two length strata (shorter member's retained count < 16 or ≥ 16), with problem-clustered 95% bootstrap intervals (10,000 resamples, seed blocks kept together, ties scored ½);
  - the first-value distribution;
  - final-message length difference, wrong member minus right member;
  - the `tail_conf` rate;
  - panel accuracy, mean fully charged ktok and U = 100·acc − 0.5·ktok of the underlying attempts.
- Power statement for any later confirm-tier test: MDE ≤ 2.80 × 0.5/√n_problems (conservative, since the score is in [0, 1]). It is reported with the realised n; a later test is allowed only if this is ≤ 0.20.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any known-answer test fails | Instrument failure | none | fix the code; rerun E-0101 |
| Manifest or lineage missing, or < 90% recoverable | INFEASIBLE on stored artifacts (not falsified) | C-0083 note: infeasible on stored rows | S1: decide whether fresh generation logging token ids is worth GPU time |
| Recoverable, first value ≈ 0 and r_F moves ≥ 0.02 toward 0.5 when it is dropped | Boundary artefact contributes | C-0085 note (pilot; no promotion) | CONFIRM-tier prereg on the boundary-dropped endpoint if MDE ≤ 0.20 |
| Recoverable, and dropping changes r_F by < 0.02 | Artefact is not the driver | C-0085 note (pilot) | CONFIRM-tier test of C-0083 on the stored statistic if MDE ≤ 0.20; otherwise mark it imprecise by design |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 CPU-hours. Run via `python -m rloop job`, which logs t, cmd, rc, secs and the log; all evidence is kept under `experiments/E-0101/results/`.

## Pseudocode
```
assert run_fixtures(LPSession)            # tests 1-3; abort on failure
man = discover(PREREG_DIFF_refs, seeds=[14,15,16,17]); write(man, sha256)
rows = [r[k] for r in load(man) for k in initial_keys(r)]   # exclude ref/judge/small
census = count_failures(rows)              # per failure kind, per seed
if missing_lineage or recoverable_frac < 0.90: record("INFEASIBLE"); stop
elig = [x for x in rows if x.finish=="stop" and x.ans is not None and x.lp.final_lp]
pairs = one_right_pairs(elig, seedpairs=[(14,15),(16,17)])   # correctness joined here
for drop in (0,1):
    q = lambda x: mean(x.lp.final_lp[drop:]) if len(x.lp.final_lp)>drop else NA
    for stratum in ("short<16","long>=16","all"):
        rF, ci = clustered_bootstrap(score(pairs, q, ties=0.5), by="problem",
                                     keep_seed_blocks=True, B=10000)
report(census, first_value_dist, rF_table, len_diff, tail_rate, acc, ktok, U,
       mde_bound = 2.80*0.5/sqrt(n_problems(pairs)))
```
~~~

~~~brief
**What changed.** The confidence-reversal test for the confident-shortcut idea now has a concrete suspected artefact, a fixed eligibility bug and an executable zero-GPU design, instead of an unlockable plan.
**Question.** Can the stored final-message confidence of Euler attempts test whether wrong attempts write more confident final messages than right ones on the same problem?
**Result.** One model proposed a CPU-only check (E-0101) of what the stored field measures. The logger keeps only the first 64 rounded log-probabilities of the final message (log-probability: the log of the probability the model gave each generated token), while the stored text keeps the last 2,000 characters. The previous design filtered on a finish value ("normal") that the writer never records. The writer records "stop", so that filter would have excluded every row. A reviewer pointed out that the first retained value is probably a fixed formatting token with near-certain probability. That token would make short final messages look more confident. E-0101 recomputes the comparison with and without that value, split by message length.
**Why we think so.** The code facts were checked in the source by both reviewers. The artefact itself is reasoning only.
**What would prove it wrong.** A fixture shows the first value is real content, or dropping it changes the within-pair rate by less than 0.02.
**Disagreements.** None. The other model's submission was empty.
**Next.** Run E-0101: 0 GPU-hours, at most 2 CPU-hours.
~~~
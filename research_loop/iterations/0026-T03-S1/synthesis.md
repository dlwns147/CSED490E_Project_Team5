# Synthesis — iteration 26, thread T03 (C-0053, the latent confident-shortcut hypothesis), stage S1 (diagnose)

## Summary

Only one of the two candidates contains a proposal. Candidate A is a two-sentence status note whose proposals were never captured, and both reviews judged it fatally incomplete. Candidate B proposes a zero-GPU feasibility diagnostic. It asks whether the stored final-message log-probability field (`final_lp`) can measure what C-0083 (wrong Euler attempts have higher final-message confidence than right ones within same-problem pairs) needs. Both reviewers checked B's code observations against the source and confirmed them. They also found a real bug in the previous design: it filtered on finish reason `"normal"`, but the writer stores `"stop"`. This synthesis keeps B's diagnostic, applies the reviewers' repairs, and registers one reviewer's boundary-token check only as a descriptive sensitivity analysis. That sensitivity analysis is gated on the feasibility phase. Confidence is high in the code-level facts (they were read in source) and low in anything about stored rows: in this session the input files could not be found at the path the writer uses, so the first phase may end as "infeasible on these artifacts". [OBS:candidates/A.md] [OBS:candidates/B.md] [OBS:reviews/R1.md] [OBS:reviews/R2.md] [INFER]

This version also fixes every issue the faithfulness checker raised against the previous draft (see "Changes relative to the rejected draft" at the end).

---

## 1. Convergent

There are no convergent points. Candidate A makes no substantive claim, so nothing can be supported by both candidates. [OBS:candidates/A.md]

## 2. Divergent (single-candidate points that survived review)

All of the points below come from candidate B. Both reviewers rated B "no fatal flaw" and preferred it.

- **B1. The stored `final_lp` field is a logger-defined statistic, not a direct record of answer-content confidence.** In `poc/lp_session.py` the logger finds the last `<|channel|>` token that is followed by a token starting with `final`. It takes log-probabilities from two positions after that marker onward, drops `None` entries, keeps at most the first 64 values, and rounds each to three decimals in `summary()`. It stores no token identities. (A log-probability is the logarithm of the probability the model gave to the token it actually sampled; values closer to 0 mean higher confidence.) Both reviewers verified this in source. [OBS:~/SJ/POSTECH/nlp/poc/lp_session.py] [OBS:reviews/R2.md]
- **B2. The stored text and the stored probabilities cover different parts of the final message.** `poc/tir_dispute2.py` stores `"final": fin[k][-2000:]`, which is the last 2,000 characters, while `final_lp` keeps a prefix of at most 64 tokens. Re-tokenizing the stored text therefore cannot in general recover which positions entered `final_lp` or where dropped `None` values were. Verified by both reviewers. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [INFER]
- **B3. The previous design's eligibility filter was wrong.** The writer copies the raw server `finish_reason`, whose value is `"stop"` on normal completion (or `"length"`/`"calls"` on failure), and flags `s.fin != "stop"`. The previous pseudocode filtered on `r.finish=="normal"`, which on these fields would make every row ineligible. One reviewer called this the most valuable single finding of the iteration. [OBS:~/SJ/POSTECH/nlp/poc/tir_dispute2.py] [OBS:prev/synthesis.md] [OBS:reviews/R2.md]
- **B4. Three outcomes must stay apart.** "Infeasible on these artifacts" (the needed data are absent), "falsified" and "imprecise" are different results. A missing field must never be reported as evidence against C-0083. [OBS:candidates/B.md]
- **B5. Statistical repair for any later correctness test.** Eligibility and tie counts do not determine the covariance between the two seed blocks (14/15 and 16/17) of one problem, so they cannot supply the clustered standard deviation s_D that the power gate needs. Pair scores must be averaged within a problem first, and both seed blocks must be resampled together. The previous declared effect of 0.20 is a planning assumption, not an estimate. [OBS:prev/synthesis.md] [INFER]
- **B6. C-0082 should not be added to this diagnostic.** C-0082 is the hypothesis that more tool calls identify the right attempt among normally finished, submitted pairs. Adding a calls endpoint would widen the experiment without resolving its measurement question. [OBS:candidates/B.md]

Repairs the reviewers required, now applied to B:

- **C-0083's target is already the logger-defined statistic.** Its ledger statement defines the endpoint as the mean over "retained tokens (at most the first 64)". Recovering the stored rounded values therefore tests the claim as written; it is not a fallback. An unrounded, content-only mean is a different and stricter object. The diagnostic reports three objects separately (see the preregistration): O1, the stored rounded values; O2, the token positions they came from; O3, an unrounded content-only mean. [OBS:knowledge/claims.jsonl] [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The boundary-contamination identity holds only under stated assumptions.** It requires the stored positions to be exactly the compared content positions plus b boundary positions. Missing probabilities and different retention windows add further discrepancies. These failure modes can co-occur and are reported as separate counts, not as mutually exclusive explanations. [OBS:reviews/R1.md]
- **A fixture showing non-identifiability proves something about the schema, not about every stored row.** Two complete synthetic records that produce the same stored summary but different content means show that O3 cannot be identified from the stored fields. That result is reported separately from row-by-row recoverability. [OBS:reviews/R1.md] [OBS:reviews/R2.md]
- **The C-0082 eligibility filter carries the same `"stop"`/`"normal"` bug** and is corrected in its ledger notes. [OBS:reviews/R2.md]

Reviewer-originated addition (source: one reviewer, not either candidate):

- **Boundary-token hypothesis and drop-first sensitivity analysis.** The slice starts two positions after the `<|channel|>` marker, at `j+2`, so it skips the `final` token at `j+1`. If the next token in the layout is `<|message|>`, the first retained value is probably that near-deterministic token, whose log-probability is about 0. A value near 0 raises the mean more when fewer values are retained. If wrong members write shorter final messages, this artefact alone could produce C-0083's "reversal". The reviewer proposed comparing the within-pair rate with and without the first retained value, stratified by final-message length. This is a hypothesis about token layout. It has not been checked on stored rows, and the stored rows hold no token identities that could check it. [OBS:reviews/R2.md] [INFER] [SPEC]

## 3. Conflicts

**Conflict 1: should this iteration compute any correctness-based quantity?**
- Candidate B excludes every correctness endpoint and keeps the statistical analysis downstream. One reviewer agrees that the statistical repair must stay downstream. [OBS:candidates/B.md] [OBS:reviews/R1.md]
- The other reviewer asks for a correctness-based comparison (the drop-first rate change) in this iteration, so that the step discriminates between hypotheses instead of only measuring feasibility. [OBS:reviews/R2.md]
- **Cheapest resolving actions, in order:**
  1. Run the feasibility phase. It costs at most 2 CPU-hours and no labels. If O1 is not recoverable on both members of enough pairs, the comparison cannot be run and the conflict becomes moot.
  2. Do the arithmetic for a conservative power bound, which costs minutes. The per-problem change in rate lies in [−1, 1], so its variance is at most 1 and the MDE (minimum detectable effect) is at most 2.80/√n. With n ≈ 51 problem clusters (at most the 24 + 27 one-right pairs reported earlier) that bound is about 0.39, which is far larger than any plausible artefact-driven change.
- **How the preregistration handles it, without settling the argument.** The comparison is registered only as a descriptive sensitivity analysis in Phase 2. It runs only if Phase 0 passes, it carries no inference about C-0083 or C-0053, and it changes no claim status. Whether the comparison is worth more than that stays open. [INFER]

**Conflict 2: how strong a known-answer check is needed?**
- B proposes handcrafted fixtures. [OBS:candidates/B.md]
- One reviewer asks for a replay of a real stored row with known token identities, which would require byte-identical `final_lp` output. [OBS:reviews/R2.md]
- **Resolving fact.** The stored rows contain no token identities or token ids, so a real-row replay is impossible from the stored data. The cheapest real replay is to regenerate a handful of attempts with full token logging. That needs a GPU (rough guess, under 1 GPU-hour) and is not registered here.
- **Consequence.** The synthetic fixture validates the slicing code only. It cannot establish the model's actual probability on the boundary token or the token identities of historical rows, and that weaker historical validation is stated in the preregistration. [INFER]

## 4. Dropped

| Item | Source | Reason |
|---|---|---|
| All of candidate A's content | A | Fatal per both reviews: the submission is a status note that omits every element S1 requires (target, prediction table, setup, sanity check, budget, ledger consequences). No fabrication suspected. |
| Previous draft's C-0085 claim ("boundary token inflates short-message confidence") | earlier draft, wrongly attributed to B | The checker found it misattributed. The idea comes from a reviewer, and it cannot be tested on stored rows without token identities. It is kept as an unlabelled sensitivity analysis in the preregistration, not as a ledger claim. |
| Previous draft's 90% recoverability threshold | earlier draft | It had no defined denominator and no justification. It is replaced by coverage counts reported with explicit denominators. |
| Previous draft's labels "short message" (fewer than 64 values) and "truncated prefix" (exactly 64) | earlier draft | These labels do not follow from the logger: dropped `None` values reduce the count, and exactly 64 values does not establish truncation. Retained-value counts are now reported as plain counts. |

## 5. Ranked shortlist (S1 experiments)

1. **Stored-confidence feasibility census plus fixture test (B, repaired).** Zero GPU, at most 2 CPU-hours. It decides whether C-0083 can be tested on the existing rows at all and fixes the eligibility bug before anything else is computed. Information gain per unit cost is the highest because every later test depends on it.
2. **Drop-first-value sensitivity analysis, stratified by final-text length (reviewer).** Zero GPU, minutes of CPU, and run only if item 1 passes. It is descriptive, and the conservative MDE of about 0.39 means it can show a large change but cannot rule one out.
3. **Regeneration of a small panel with full token-identity logging (follows from Conflict 2).** A few GPU-hours, not yet designed. It is the only route to O2 and O3, to the boundary-token probability, and to a proper test of C-0083. It is deferred until item 1 shows whether the stored statistic is usable.

C-0082 (more calls identify the right attempt) stays deferred. Its eligibility filter now uses `"stop"`.

## 6. Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0083","status":"hypothesized","notes":"Iteration 26: the endpoint as stated is the logger-defined statistic, the mean of up to 64 retained final-message log-probabilities rounded to three decimals, from which None values were dropped; token identities are not stored, so an unrounded content-only mean is not identifiable from stored rows. Eligibility must use the writer's raw finish reason 'stop', not 'normal'. A zero-GPU feasibility census is preregistered before any correctness test."}
{"op":"update","id":"C-0082","status":"hypothesized","notes":"Iteration 26: the 'finished normally' filter must test the writer's raw finish reason equal to 'stop' (tir_dispute2.py); the earlier pseudocode's 'normal' literal would make every row ineligible."}
{"op":"update","id":"C-0053","status":"hypothesized","notes":"Iteration 26: no new evidence; the confidence component (C-0083) is gated on a feasibility census of the stored final_lp field, and a boundary-token artefact (first retained value possibly the near-deterministic <|message|> token) is an unverified alternative explanation for any reversal."}
```

---

~~~prereg
# Preregistration — E-id assigned by the engine at lock: stored final-message confidence feasibility census for C-0083, with a descriptive drop-first sensitivity analysis

- Type: diagnostic
- Setting: (iii) standard no-check. The analysis only reads stored attempts; no checker, no generation.
- Target claims: C-0083 (wrong Euler attempts have higher mean retained final-message log-probability than right ones within one-right pairs); context C-0053 (latent confident-shortcut mode).
- Question (one sentence): Can the stored Euler attempt rows from seed blocks 14/15 and 16/17 supply, for both members of each one-right pair, the statistic C-0083 is defined on? And does dropping the first retained value change the within-pair rate by a large amount?

## Hypotheses under test & predictions
Phase 0 discriminates explanations about measurement, not about behaviour. No outcome of this experiment supports or refutes C-0083 or C-0053.

| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| M1: the stored rounded values O1 are present for both members of the one-right pairs | O1 coverage over one-right pairs is high, and clipping or absent-value counts are small | Many pairs lack O1 for at least one member: the C-0083 test is infeasible on these artifacts |
| M2: the token positions O2 behind `final_lp` are identifiable from stored fields | Some stored field holds token identities or offsets that map each retained value to a position | No such field exists, which the writer code predicts: O2 is non-identifiable for every row |
| M3: an unrounded content-only mean O3 is recoverable | Requires M2 plus unrounded values | Rounding and the absence of O2 make O3 non-identifiable; the fixture pair demonstrates this |
| Boundary-token artefact (reviewer hypothesis, unverified) | Dropping the first retained value moves the within-pair rate toward 0.5, more so for short final texts | The rate change interval includes 0. This is not evidence of no effect, because the comparison is underpowered (conservative MDE ≈ 0.39) |

## Design
- Manipulated variable: none in Phase 0. In Phase 2, whether the first retained value is included in the per-attempt mean.
- Controlled variables: the same frozen rows, the same pairs, the same corrected grader, and the same problem-level averaging in both arms of Phase 2.
- Strongest simple baseline: the within-pair rate using all retained values (the C-0083 statistic as defined).
- Model / data:
  - Model: gpt-oss-120b at medium effort, attempts stored by `poc/tir_dispute2.py` with confidence summaries from `poc/lp_session.py`.
  - **Input discovery (deterministic).** Read exactly four paths: `results/x44/tirdis2_{euler,eulert}_medium_s{14_15,16_17}.jsonl` under the project root `~/SJ/POSTECH/nlp`, which is the path `tir_dispute2.main` writes and `tir_dispute_score.py` reads. A missing path is recorded as missing. No other location is searched and no substitute file is used. In the synthesizing session a recursive search for `tirdis2*` under the project root found nothing. If all four paths are missing, the result is "INFEASIBLE ON THESE ARTIFACTS: inputs absent" and the experiment stops.
  - Record the sha256, byte size and mtime of every file found.
  - **Row rules.**
    - Skip lines containing `"error"`.
    - The problem key is (set, `id`), where set ∈ {euler, eulert} comes from the file name.
    - Duplicates within one file: keep the first occurrence, matching `tir_dispute_score.py`. If a later duplicate differs in `A.final`, `B.final`, `A.lp` or `B.lp`, mark the key "conflicting duplicate" and exclude it from every analysis; count such keys.
  - **Field mapping (initial attempts only).** For k ∈ {A, B} the initial attempt is the top-level object `z[k]`. The nested `z[k]["small"]`, `z["ref"]` and `z["judge"]` objects are continuation, referee and judge outputs and are never read for confidence or correctness. `lp` is computed before any continuation (`tir_dispute2.py` line 108).
    - confidence values: `z[k]["lp"]["final_lp"]` (list of floats);
    - correctness: recomputed with the corrected reader `ma_effort.ans(z[k]["final"])`, normalized by `run_compute.norm` and compared with the gold answer from `run_compute.problems(set)`, exactly as `tir_dispute_score.py` line 26 does; the stored `z[k]["correct"]` is reported but not used;
    - finish reason: `z[k]["finish"]` (eligible only if equal to `"stop"`);
    - submitted: `z[k]["ans"]` non-empty;
    - tool calls: `z[k]["calls"]`;
    - output tokens: `z[k]["out_tokens"]` (the writer stores no prefill or tool-token totals per attempt; that gap is reported, not imputed);
    - final text: `z[k]["final"]`.
  - **Lineage.** A row counts as written by the `final_lp`-capable writer if `z[k]["lp"]` exists and contains the key `final_lp`. A row without that key gets "missing lineage" and is not treated as having zero values. File mtimes are compared with the writer docstring date (2026-11-26) and reported. If the files themselves cannot be tied to that writer, the outcome is reported as missing lineage.
- Seeds: no new sampling. The analysis covers the two stored seed blocks (14/15 and 16/17). These are two independent sessions per problem, but problems overlap across blocks, so every inference clusters by problem. Bootstrap seed 0, 10,000 resamples.
- **Known-answer test (implementation only).** The entry point is `poc/t03_census.py --fixtures`, which builds fake completion objects with `tokens` and `token_logprobs` and passes them through a copy of the exact slicing expression from `lp_session.py` lines 45–46 and the rounding in `summary()`. Cases:
  1. a boundary token at `j+2`;
  2. `None` values in the slice;
  3. more than 64 values;
  4. a final text longer than 2,000 characters, checked against the `[-2000:]` clip;
  5. two complete records with identical stored `final_lp` and `final` but different content-only means. The census must report O3 as non-identifiable for this pair; reporting unique recovery fails the test.
  - A planted-effect check for Phase 2: 40 synthetic problems whose wrong members get an added first value of 0 and fewer content tokens. Drop-first must move the rate by the planted amount within the bootstrap interval.
  - Limitation, stated plainly: these fixtures validate the slicing and statistics code only. They cannot establish the model's real probability on the boundary token or the token identities of historical rows. The reviewer's requested real-row replay is impossible because stored rows contain no token identities, so historical validation is weaker than requested.

## Metrics
- **Phase 0 (primary; no correctness labels used).** Counts over all initial attempts found (denominator 1) and, after grading, over attempts in one-right pairs (denominator 2):
  - O1, stored rounded values: the number of attempts whose `final_lp` key is present and non-empty, present but empty, or absent. Retained-value count is reported as a histogram over 0, 1, 2–63 and 64. No count is labelled "short message" or "truncated".
  - O2, token positions: the number of rows with any field giving the token identities or offsets of retained values. The writer code predicts zero.
  - O3, unrounded content-only mean: identifiable only where O2 is identifiable and unrounded values exist. Otherwise it is reported as non-identifiable, with the fixture pair as the schema-level witness.
  - Failure kinds, each counted separately and allowed to co-occur:
    - absent probabilities (`final_lp` missing or empty);
    - discarded-position ambiguity (always undeterminable under this schema, reported as such, not as "occurred");
    - boundary ambiguity (always undeterminable without token identities);
    - clipped text (`len(final) == 2000`, meaning possibly clipped; shorter means not clipped);
    - conflicting duplicates;
    - missing lineage.
  - Finish-reason distribution, `"stop"` versus other values, per seed block.
- **Phase 1 (evaluation validity, before any rate).** Audit the grader on 20 one-right pairs drawn with seed 0 from the frozen pair list: corrected reader, gold answer and specification. Report corrections. If corrections could flip a pair's one-right status, report both versions of every Phase 2 number.
- **Phase 2 (secondary, descriptive sensitivity; runs only if Phase 0 has at least 20 problem clusters in the common population).**
  - Common population: one-right pairs in which both members have `finish == "stop"`, non-empty `ans`, `final_lp` present, at least 2 retained values, and no conflicting duplicate. Pairs with only one retained value in either member are excluded from both arms and counted.
  - Pair score s = 1 if the right member has the lower mean, 0 if the wrong member does, 0.5 on a tie. Compute it with all retained values (s_full) and without the first retained value (s_drop).
  - Problem score: the mean of s over the problem's contributing pairs, across both seed blocks. Each rate is the mean over problems.
  - Report r_full, r_drop and Δ = r_drop − r_full, each with a 95% interval from a problem-clustered paired bootstrap that resamples whole problems with both seed blocks together.
  - Strata by final-text length in characters, an independent measure of message length: under 500, 500–1,999, and 2,000 (possibly clipped). The cut at 500 is fixed now and was not chosen on data. A pair joins a stratum only if both members fall in it; mixed pairs are reported as their own count. A stratum with zero problems is reported as "empty" with no rate.
  - Context, descriptive only: accuracy, mean output ktok, and U = 100·acc − 0.5·ktok of the underlying attempts. Only output tokens are charged, because the stored rows lack per-attempt prefill and tool-token totals.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All four input paths missing, or no row has `lp.final_lp` | Infeasible on these artifacts (not falsified) | None; note on C-0083 | S1: decide whether to regenerate a small panel with token-identity logging (shortlist item 3) |
| Fixture test fails | Instrument failure | None | Fix the instrument, then re-run Phase 0 |
| O1 present for both members of at least 20 problem clusters in the common population | C-0083's statistic, as defined, is measurable on stored rows. O2 and O3 are expected to be non-identifiable | None. C-0083 stays hypothesized; its statement must keep calling the endpoint the logger-defined retained-token statistic | S1: a separate preregistration of the C-0083 test with a computed power gate (B5) |
| O1 present but fewer than 20 clusters | Imprecise by construction | None | S1: regeneration design |
| Phase 2: Δ interval excludes 0 | Dropping the first value changes the rate. This is consistent with a boundary artefact but does not establish one, because token identity is unknown | None | The C-0083 test must report both statistics; token-logging regeneration rises in priority |
| Phase 2: Δ interval includes 0 | Imprecise. Not evidence that the boundary value is irrelevant; a point Δ under 0.02 (two percentage points) does not establish absence | None | No change in plan |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 2 CPU-hours for Phase 0 and the fixtures; 1 CPU-hour for Phases 1–2. Stop and report "incomplete" at the cap.
- Retained artifacts under `results/t03_census/`: input manifest (paths, sha256, sizes, mtimes), per-attempt census CSV, fixture log, the frozen pair list, the audit sheet, the bootstrap outputs, and a `jobs.jsonl` row per run written via `python -m rloop job`.

## Pseudocode
```
ROOT = "~/SJ/POSTECH/nlp"
PATHS = [f"{ROOT}/results/x44/tirdis2_{st}_medium_s{b}.jsonl"
         for st in ("euler","eulert") for b in ("14_15","16_17")]
assert run_fixtures()                              # cases 1-5 + planted Phase 2 effect; else INSTRUMENT_FAIL
found = [p for p in PATHS if exists(p)]; manifest(found)  # sha256, size, mtime
if not found: report("INFEASIBLE: inputs absent"); stop
rows = {}; conflicts = set()
for p in found:
    st, blk = parse(p)
    for line in open(p):
        z = json.loads(line)
        if "error" in z: continue
        key = (st, z["id"], blk)
        if key in rows:
            if differs(rows[key], z, fields=["A.final","B.final","A.lp","B.lp"]): conflicts.add(key)
            continue
        rows[key] = z
for key, z in rows.items():
    for k in ("A","B"):
        a = z[k]                                   # initial attempt only; never a["small"], z["ref"], z["judge"]
        a.correct2 = norm(ans(a["final"]) or "") == norm(gold[key[:2]]) and bool(ans(a["final"]))
        census(a, lineage=("final_lp" in a.get("lp", {})),
               n_ret=len(a["lp"].get("final_lp", [])) if lineage else None,
               clipped=len(a["final"]) == 2000, finish=a["finish"])
report_census(O1, O2, O3, failure_kinds, denominators=[all_attempts, one_right_attempts])
pairs = [(key, z) for key, z in rows.items() if key not in conflicts and z.A.correct2 != z.B.correct2]
audit(sample(pairs, 20, seed=0))                   # Phase 1
common = [q for q in pairs if all(m["finish"]=="stop" and m["ans"] and len(m["lp"].get("final_lp",[]))>=2
                                   for m in (q.A, q.B))]
if n_problems(common) < 20: report("IMPRECISE BY CONSTRUCTION"); stop
def s(q, drop):
    r, w = right(q), wrong(q); f = (lambda v: mean(v[1:] if drop else v))
    fr, fw = f(r["lp"]["final_lp"]), f(w["lp"]["final_lp"])
    return 0.5 if fr == fw else float(fr < fw)
prob = group_by(common, key=lambda q: q.key[:2])  # both seed blocks pooled within a problem
rf = mean_over(prob, lambda qs: mean(s(q,False) for q in qs)); rd = same with drop=True
ci = cluster_bootstrap([rf, rd, rd - rf], B=10000, seed=0, by=problem)  # whole problems, blocks together
for stratum in ("<500", "500-1999", "==2000"): describe(rf, rd, delta) or "empty"
report(acc, mean_out_ktok, U, finish_dist, coverage)
```
~~~

~~~brief
**What changed.** Nothing new is known about the model's behaviour yet. We found that the earlier test design would have discarded every stored attempt (it filtered on a finish label the code never writes), and we now know which confidence quantities stored data can and cannot supply.

**Question.** Can stored Euler attempts measure the claim C-0083: when two attempts at the same problem disagree on correctness, is the wrong one written with higher final-message confidence?

**Result.** We propose a zero-GPU check, at most 3 CPU-hours. It counts, with stated denominators, how many attempts carry the stored final-message confidence values, and it tests the analysis code on synthetic examples. Only if enough problems qualify (at least 20) does it compare the within-pair rate with and without the first stored value. The within-pair rate is how often the less confident attempt is the right one, out of pairs with exactly one right answer. The first stored value may be a formatting token that inflates confidence for short messages.

**Why we think so.** Code reading, checked by both reviewers. Nothing has been measured on stored rows, and in this session the input files could not be found.

**What would prove it wrong.** Stored rows in which the confidence values are missing for most pairs would make the claim untestable on these data. That would be "infeasible", not "false".

**Disagreements.** One reviewer wanted the comparison with and without the first value done now. The candidate and the other reviewer wanted it kept for later. It is included only as a description, because with about 50 problems it can detect only changes of roughly 39 percentage points or more.

**Next.** Run the check. If the files are missing, a small regeneration with full token logging (a few GPU-hours) is the only route.
~~~

### Changes relative to the rejected draft (checker issues)
1. **Disagreements.** The disagreement over computing a correctness-based comparison now is listed as Conflict 1, with its resolving checks (feasibility first, then the conservative bound MDE ≤ 2.80/√n ≈ 0.39). It is also stated in the brief.
2. **Attribution.** The boundary-token hypothesis and the drop-first comparison are attributed to a reviewer, not to B. The C-0085 claim was withdrawn instead of misattributed. The impossibility of replaying a real stored row (no stored token identities) is stated, along with the weaker historical validation that follows.
3. **Three objects.** O1, O2 and O3 are defined and reported separately. The missing-position and clipped-text failure kinds are kept. The 90% threshold was removed, and every coverage count carries its denominator.
4. **Retained-value counts** are reported as counts only. Message length comes from a separate measure (final-text characters), and clipping is flagged only at exactly 2,000 characters.
5. **Execution handoff.** It now specifies exact input paths with a missing-file rule, a duplicate and conflict rule, field mappings for problem, initial attempt, correctness, finish, confidence, calls and tokens, a lineage rule, a fixture entry point and the retained artifacts.
6. **Drop-first comparison.** It now has a frozen common population (at least 2 retained values per member), within-problem averaging in the pseudocode, a paired clustered interval for Δ, empty-stratum handling, and an explicit statement that an interval including 0 is "imprecise", not evidence of no effect.
7. **Fixtures versus empirical hypothesis.** They are separated, and drop-first is labelled a sensitivity analysis.
8. **Brief.** It no longer overstates readiness or agreement. It defines the within-pair rate and expresses 0.02 as two percentage points.
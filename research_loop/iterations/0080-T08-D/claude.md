## Summary

This is a redesign (stage D) of thread T08's reader-validity check. Thread T08 asks whether the answer reader is secretly part of the reward. The check is attached to E-0102, the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts, with full text logged. The last two design rounds stalled on one unresolved fatal flaw: there was no logged dry run. A text-only stage cannot produce one. In this session I tried to run a read-only replay of the benchmark parser on E-0102's 80 calibration rows from a scratch directory, but the command was not approved, so **the dry run still does not exist**. I did not retry it.

The redesign therefore makes the dry run a hard-gated Stage 0 of the experiment itself. It runs on calibration rows only, any failure stops the run, and Codex reads the Stage 0 log before Stage 1 is allowed to read E-0102's main panel. This matches the pilot-tier rule in the user directives: a short fixed design, one Codex pre-flight, then run.

Two code facts read this session tighten the design:
- **Where the reference shape comes from.** The parser takes its type and depth from the problem *class's* original-parameter solution, not from the variation instance actually being graded.
- **How the public-schema reader can be defined.** Its schema can be derived mechanically from the benchmark's own formatting-template constants, so it no longer needs a hand-written schema file.

I am confident in the code facts only as far as I read the source. Every effect size is reasoning only. No claim status changes are proposed.

## Analysis

### Code facts (read-only this session)
- **The reference shape is class-level.** `Problem.parse` is a classmethod. It takes `primitive_type` and `depth` from `cls.config.original_solution` and then applies `match_list_depth`. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337, 365-380]
  - E-0102 grades variations 5–7 built with new parameters (`mcong_problems` in `poc/run_compute.py:186-201`). The reader's "reference" is therefore the shape of the *original* problem's published solution, a benchmark-level prior, not the gold answer of the instance being graded. [OBS:poc/run_compute.py] [INFER]
  - This narrows C-0154 (the observation that E-0102's label-free rewards use the reference-shaped parser). It also adds a failure mode: if a variation's parameters change the answer's nesting, ρ_ref (the benchmark parser) can reject or reshape a valid answer. [INFER]
- **`match_list_depth` can destroy structure.** When the target depth is 0, a multi-element list is joined into one string if the type is `str` or `None`, and otherwise raises an error. When the target depth is 1, each nested item is reduced recursively, so an answer like `[[1,2],[3,4]]` can be joined element by element into strings. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40]
  - A public-schema reader that naively gives "list" templates depth 1 would introduce this same artefact. ρ_S (the public-schema reader) therefore applies depth coercion only where the public template fixes a scalar answer. [INFER]
- **The formatting text is a fixed template constant.** `templates.py` defines `get_integer_template`, `get_fraction_template`, `get_list_template` and `get_matrix_template`, each a constant plus optional extra instructions. The model sees that text after "Format your reply as follows:". [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/templates.py:11-36] [OBS:poc/run_compute.py:200]
  - Template kind can be detected by prefix match, so ρ_S's schema is computed by code from public text only, before any outcome is read. [INFER]
- **E-0102's state.** It is running: a lease was taken at 2026-12-03 08:08. `graded.jsonl` holds 80 rows, all with phase "dry" or "calib". The main panel is not graded yet. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] [OBS:host/rloop/experiments/E-0102/lease.json]
  - Its jobs run on gpu-server with `/root/venvs/llm_algo_poc/bin/python` and `POC_DATA=/NAS/SJ/POSTECH/nlp_data`. The Stage 0 command must use that same interpreter. [OBS:host/rloop/experiments/E-0102/results/jobs.jsonl]

### Mathematical model (unchanged from iteration 75, restated)
Setup: for instance i with K = 8 rollouts, reader ρ, reward r_ρ and valid correctness Y\*, the first-order accuracy effect of reweighting by r_ρ is S(r_ρ) = mean_i Cov_i(r_ρ, Y\*), using denominator-K moments as E-0102 does. [INFER]

Definitions: D⁺ is the set of rows finished only under ρ_S; D⁻ is the set finished only under ρ_ref; p\* is the share of valid answers within the instance.

| Endpoint | Formula or bound | What it isolates |
|---|---|---|
| Finish-only reward F, exact identity | Cov_i(F_ref − F_S, Y\*) = P_i(D⁻, Y\*=1) − P_i(D⁺, Y\*=1) − (P_i(D⁻) − P_i(D⁺))·p\*_i | how reader disagreements move the reward's alignment with valid answers [INFER] |
| Shortness reward R = F·g (shortness score g held fixed) | \|ΔC_R\| ≤ δ, where δ is the share of rows whose reward differs | label-free ceiling on the total covariance shift; the actual shift of the rank score S is computed exactly and reported separately |
| Within-state covariance | \|ΔW\| ≤ (1/2IK)·Σ\|b_ij\|, where b_ij is the difference of the two readers' reward residuals after subtracting the within-state mean | the term E-0102's registered analysis uses [INFER] |
| Majority vote | compare actual membership vectors under lexicographic tie-breaking | majority-reward changes, including tie-order effects |

Rule for the majority comparison: if any pair that ρ_S merges is split by ρ_ref, that refinement violation blocks any coarsening conclusion.

**New in this redesign: how Y\* is obtained for D⁺ rows.** For rows parsed only by ρ_S, Y\* comes first from the benchmark's own `check()` applied to ρ_S's parsed object. That is an offline measurement, which the project allows. Claude adjudicates manually only when the checker throws an exception or times out. This replaces a fully manual census and makes Y\* reproducible. [INFER]

### Hypotheses (all stay `hypothesized`)

| ID | Mechanism | Unique prediction | Falsified by |
|---|---|---|---|
| C-0155: reference parser steps add nothing beyond the public schema | The public template already fixes the answer shape, and Qwen3-4B rarely departs from it | δ ≤ 2/512, and each of the three endpoints is below 0.005 | δ ≥ 3/512 and some endpoint ≥ 0.005, with unresolved labels set against the claim |
| C-0156: the reference shape raises reward alignment with valid answers | Reference coercion rejects or repairs answers in a way that tracks valid mathematics | Adjudicated finish-only or shortness contrast ≥ 0.005, in the reading least favourable to the claim | Contrast < 0.005 in the reading most favourable to the claim, or D⁺ and D⁻ both empty |
| C-0157: the reference shape merges majority-vote classes | Depth or type coercion merges answers of different shape | On commonly parsed rows, partitions differ on ≥ 5% of eligible instances, through merges only | Identical partitions, or any refinement violation |
| Grader artefact (no claim ID) | The recorded label disagrees with Y\* on reader-disagreement rows | Recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | They agree within 0.005 |

Prior: none of these is favoured beyond reasoning. On the 80 unaudited calibration rows, 46 hit the 16,384-token cap and give identical results under every reader. That weakly suggests δ is small, but it is not evidence. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] [SPEC]

### Power (rule 11)
The primary quantities are exact panel values and deterministic bounds, not tests, so they have no MDE gate. A population claim would be underpowered: with δ ≈ 0.02 concentrated on 2 of 64 instances, s_D ≈ 0.11 and MDE ≈ 2.80·0.11/√64 ≈ 0.039, against a plausible effect of 0.005. [INFER] Every statement is therefore scoped to E-0102's panel (rule 16). Bootstrap intervals are reported as achieved precision only.

### Sceptic's check
- **Graveyard.** No entry covers reader validity. C-0149 (the gpt-oss stored-row reader contrast) is parked, and this design does not revive it.
- **Cheapest trivial explanation.** If D⁺ and D⁻ are empty, the result is "no reference effect on this panel". That is the C-0155 outcome, a finding rather than a failure.

## Open questions
- **Can the dry run run at all?** Unknown, because my replay command in this session needed approval and was not approved. The cheapest check is to approve the read-only Stage 0 command, about 5 CPU-minutes on gpu-server.
- **Do any of E-0102's variation instances change answer nesting relative to the original parameters?** Unknown. Stage 0 can detect this without outcomes: for each instance, apply ρ_ref's coercion to that instance's own checker-validated construction, if the class exposes one. Otherwise the question is reported as not checkable.
- **Will thread T06's training reward reuse `poc/e0102_grade.py`?** Unknown. The cheapest check is to read T06's code when it exists.

## Ranked shortlist
1. **Reader-validity component attached to E-0102, with Stage 0 dry run gated inside it** (0 GPU-hours). This is the only design carried forward.
2. **Disclosure to thread T06.** E-0102's label-free rewards and recorded label use a parser whose type and depth come from the original problem's solution, not the graded instance's.
3. **Deferred:** C-0158 (Qwen3 multiplicity) and C-0159 (Qwen3 degenerate plurality).

## Knowledge updates

```claims-jsonl
{"op":"update","id":"C-0154","notes":"Iteration 80 D (thread T08), code reading: Problem.parse is a classmethod that takes primitive type and list depth from cls.config.original_solution, the class-level solution of the original problem parameters, not from the variation instance being graded; E-0102 grades MathConstruct variations 5-7 (poc/run_compute.py mcong_problems), so the reference information entering its label-free rewards is the original problem's published solution shape, and a variation whose parameters change answer nesting could be rejected or reshaped by the benchmark parser."}
{"op":"update","id":"C-0155","notes":"Iteration 80 D (thread T08): redesigned so that the logged dry run is a hard-gated Stage 0 of the experiment on E-0102's 80 calibration rows, reviewed by Codex before the main panel is read; the public-schema reader's type and depth are now computed by code from the benchmark's formatting-template constants (integer, fraction, list, matrix), with depth coercion only for scalar templates. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","notes":"Iteration 80 D (thread T08): valid correctness for rows parsed only by the public-schema reader is now taken first from the benchmark's own offline checker applied to that reader's parsed object, with manual adjudication only for checker exceptions or timeouts; the reference in question is the original problem's solution shape, not the graded instance's gold. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 80 D (thread T08): adds a descriptive decomposition into type-only and depth-only reference readers, and a fixture showing that applying list-depth 1 to a list of tuples joins tuples into strings, which is why the public-schema reader does not coerce depth for list or matrix templates. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 80 D (thread T08): the reader-validity component is redesigned with its dry run as a gated Stage 0 because the stage itself could not execute the replay (the read-only command was not approved in-session); no claim status changes."}
```

```concept
flowchart LR
  G["E-0102 rollouts (64 x 8, full text)"] --> X[answer text after think]
  X --> P["benchmark parser: original-solution type + depth"]
  X --> S["public-template reader, same backend (changed)"]
  P --> R1[F, R = F*S, majority membership]
  S --> R2["F, R, majority membership (changed)"]
  R1 --> D["bounds: dC_R, dW, majority vectors"]
  R2 --> D
  D --> C["Y* for D+/D-: offline checker, then manual"]
  Z["Stage 0: fixtures + dry run on 80 calib rows"] -.gate.-> D
```

~~~prereg
# Preregistration — E-xxxx (assigned by the queue): reader-validity component attached to E-0102, with gated dry run (T08)

- Type: diagnostic (pilot tier; exact panel-level evaluation-validity check; Part B, standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157 (outcomes recorded as notes only); reports on C-0154.
- Question (one sentence): On E-0102's fresh, fully logged Qwen3-4B MathConstruct rollouts, does replacing the benchmark parser, whose type and depth come from the original problem's reference solution, with a same-backend reader whose type and depth come only from the public formatting template change the label-free rewards (finish-only F, shortness R = F·S, majority membership), and is any change aligned with valid constructions rather than with the recorded grader?
- Depends on: E-0102 (running). Adds no generation and does not alter E-0102's registered gates.
- Scope: Qwen3-4B; E-0102's registered development panel (64 instances × 8 seeds, listed in its manifest.json); cap 16,384 tokens. Panel-level statements only.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0155 no effect beyond public schema | δ ≤ 2/512; total, within-state and majority endpoints each < 0.005 (unresolved labels set against the claim) | δ ≥ 3/512 and some endpoint ≥ 0.005 |
| C-0156 reference shape improves alignment with valid constructions | adjudicated F or R contrast ≥ 0.005 in the least-favourable reading | contrast < 0.005 in the most-favourable reading, or D⁺ and D⁻ empty |
| C-0157 reference-shaped merging | on commonly parsed rows, partitions differ on ≥ 5% of eligible instances by merges only | identical partitions, or any refinement violation (takes precedence) |
| Grader artefact | recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | agree within 0.005 |
| Infrastructure artefact | any Stage 0 fixture fails, or ρ_ref does not reproduce stored `parsed`/`canonical` exactly | none |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 development panel, 64 instances x 8 seeds)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: row_level_reward_difference_share_delta
bound_total: "|dC_R| <= delta for fixed shortness scores; the shift of S itself is computed exactly"
bound_within: "|dW| <= (1/(2IK)) * sum |b_ij|"
materiality: 0.005 per endpoint (half of E-0102's registered W effect 0.010)
C-0155: {delta_rows_lte: 2, abs_dC_R_lt: 0.005, abs_dW_lt: 0.005, abs_dMAJ_lt: 0.005}
C-0156: {adjudicated_dS_gte: 0.005, falsified_if_Dplus_and_Dminus_rows: 0}
C-0157: {partition_change_share_gte: 0.05, refinement_violations: 0}
stage0_gate: all fixtures pass and rho_ref reproduces 80/80 calibration rows exactly
```

## Design
- Manipulated variable: the reader.
  - ρ_ref: E-0102's `o.parse` (`Problem.parse`, type and depth from `cls.config.original_solution`).
  - ρ_S (primary): the same last-box extraction and the same `parse_answer` backend. Template kind is detected by code from the prefix of `o.get_formatting()` against the template constants in `math_construct/templates.py`. The mapping is fixed now:
    - integer template → (int, depth 0);
    - fraction template → (Fraction, depth 0);
    - list or matrix template → (no type, no depth coercion);
    - any other text → (no type, no depth coercion).
    Extra instructions are logged verbatim and not used. `config.original_solution` is never read: ρ_S runs with `config` replaced by an object that raises on any attribute access other than `formatting_instructions` and `timeout`. The schema file (instance → kind, type, depth, source text hash) is written and hashed before any outcome is read.
  - Descriptive only: ρ_type (reference type, no depth coercion), ρ_depth (reference depth, no type), ρ_0 (`parse_answer(s, None)`).
- Controlled variables: identical rows and answer texts, finish reasons, think closure and token lengths. E-0102's rank score S is used as registered, and is also recomputed after F changes; both are reported. States are built with each reader's own submission status. Recorded labels are read only after all reader outputs are fixed.
- Strongest simple baseline: the status-quo ρ_ref rewards exactly as E-0102 computes them, paired row by row.
- Model / data: no new generation; E-0102's stored full texts.
- Seeds: E-0102's 8 generation seeds per instance (≥ 3). Bootstrap seed 20261207, B = 20,000, clustered by source family; achieved precision only.
- Known-answer / sanity tests (Stage 0; calibration rows and synthetic data only; any failure stops the run as infeasible):
  1. ρ_ref reproduces stored `parsed` and `canonical` on all 80 calibration rows.
  2. Planted shape mismatch: an answer boxed as a flat list for a problem whose original solution has depth 0 is rejected or joined by ρ_ref and parsed as a list by ρ_S.
  3. A list of tuples under a forced depth 1 is joined into strings, and ρ_S leaves it intact.
  4. Ellipsis command (`\ldots`), arbitrary strings, exact `\frac` against a decimal, singleton unwrapping, outer-bracket removal, and `json.dumps` serialization each behave as recorded in a fixture table, compared against expected outputs written before running.
  5. 10⁴ synthetic panels: the general identity holds to 1e-12, \|ΔC_R\| ≤ δ holds with fixed S, and the ΔW bound holds on every panel.
  6. ρ_S raises no access error under the guarded `config`.
  7. Permuting Y leaves δ, D⁺/D⁻ membership, partitions and majority vectors unchanged.
  8. `\{1,2\}` and `\{2,1\}` stay separate classes under both readers; a majority fixture with equal partitions but a different key order is detected by the membership-vector comparison.
  9. Dry run end to end on the 80 calibration rows through `python -m rloop job` with `/root/venvs/llm_algo_poc/bin/python`, writing jobs.jsonl and the manifest.
  Codex reads the Stage 0 log and fixture table. Stage 1 starts only after that pre-flight passes.

## Metrics
- Primary (label-free, computed first): δ (share of the 512 main-panel rows whose reward differs), D⁺ and D⁻ counts, Σ\|b_ij\|, majority membership-vector differences, refinement violations, eligible-instance counts.
- Secondary (labels read afterwards):
  - recorded-label contrasts (implementation diagnostic);
  - adjudicated contrasts for total covariance, within-state covariance and majority membership. Y\* for D⁺ rows comes from the benchmark's `check()` on ρ_S's object; checker exceptions or timeouts go to Claude's adjudication against the public statement, and Codex audits those labels. Unresolved rows enter lower and upper values.
  - Token and utility derivatives are reported as hypothetical reweighting diagnostics only.
- Traces: finish reasons, cap share, think closure, parse error message by reader, template kind per instance.
- Merge audit: pairs merged by ρ_ref and not by ρ_S. Census if there are ≤ 60, otherwise a uniform sample of 60 (seed 20261207). The invalid-merge share is reported as [e/N, (e+u)/N] (e confirmed invalid, u unresolved, N pairs), with finite-population bounds on each end.

## Decision rule (outcome → next action)
No claim moves to supported or refuted from this pilot.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Any Stage 0 fixture fails, ρ_ref reproduction < 80/80, or E-0102 main panel incomplete | infeasible | none | D |
| δ ≤ 2/512 and all three endpoints < 0.005 in both recorded and adjudicated readings | no material reference effect on this panel | none (note on C-0155) | tell T06; recommend freezing ρ_S anyway |
| Recorded and adjudicated contrasts differ in sign or by ≥ 0.005 | grader artefact | none | T06 repairs the grader before using recorded labels |
| Some endpoint ≥ 0.005 in the adjudicated reading | reference shape changes rewards in line with valid constructions | none (note on C-0156) | T06 reports both readers |
| Some endpoint ≥ 0.005 in the recorded reading only | alignment with the grader, not with valid constructions | none | T06 freezes ρ_S |
| Refinement violation present | type-dependent parsing, not coarsening; takes precedence | none (note on C-0157) | A analyses the violating pairs |
| Partitions differ on ≥ 5% by merges only, no violation | reference-shaped merging | none (note on C-0157) | T06's majority arm reports both readers |
| Lower and upper values straddle a threshold | imprecise | none | record as imprecise |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: Stage 0 ≤ 15 CPU-minutes; Stage 1 ≤ 1 CPU-hour plus ≤ 120 adjudication items, within 4 hours of E-0102's main panel being graded.

## Pseudocode
```
stage0 (calibration rows only; does not read main panel):
  write schema file from templates (no original_solution access); hash it
  run fixtures 1-8; dry run 9 via rloop job; any fail -> STOP INFEASIBLE
  emit stage0.log + fixtures.json; WAIT for Codex pre-flight pass
stage1:
  assert E-0102 main panel graded (512 rows, full gen texts); extend manifest with row hashes
  per row: rho_ref, rho_S, rho_type, rho_depth, rho_0 -> parsed flag, canonical, F, R, majority membership
  label-free: delta, D+, D-, sum|b|, membership vectors, refinement violations, eligible counts
  labels: recorded contrasts; Y* for D+/D- via offline check() on each reader's object; exceptions -> Claude adjudication; Codex audits
  merge audit; adjudicated contrasts with lower/upper bounds
  write results.md (readers side by side), jobs.jsonl, manifest
```
~~~

~~~brief
**What changed.** The check of whether Part B's label-free rewards depend on the reference answer shape now has its dry run built in as a gated first step. Code reading also showed that the "reference" is the original problem's solution shape, not the graded instance's answer.
**Question.** Do the finish-only, shortness and majority-vote rewards in E-0102 (the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts) change when the benchmark parser is replaced by a reader built only from the public format text? If they do, is the change aligned with valid answers?
**Result.** A zero-GPU replay with two stages. First, tests and a dry run on 80 calibration rows, reviewed before anything else is read. Then a comparison of the two readers on the full panel, with label-free bounds and validity labels from the benchmark's own offline checker.
**Why we think so.** Code reading and algebra only. The dry run I attempted this session was not approved, so it has not run.
**What would prove it wrong.** Three or more rows change and a reward-correctness shift of at least 0.005 appears, which would mean the reference shape matters. Or the recorded and checker-based results disagree, which would mean the grader is the problem.
**Disagreements.** None open. The earlier blocking issue (no dry run) is handled inside the experiment.
**Next.** Queue the check behind E-0102. It needs about 15 CPU-minutes for the first stage and about 1 CPU-hour plus up to 120 manual labels after that. 0 GPU-hours.
~~~

## Vote
The only open fatal flaw was the missing dry run. A text-only stage cannot produce it, and my attempt to run it this session was not approved. Making it a gated Stage 0 that Codex pre-flights before the main panel is read solves this within the pilot-tier rules. The experiment should queue behind E-0102, and this thread then waits for results. Priority stays normal: T06's training has not started, and the check costs no GPU time. I escalate (non-blocking) so the PI knows that read-only replay commands need approval.

```vote
next: A
focus: [C-0155, C-0156, C-0157]
reason: "The reader-validity check on the running Part B screen E-0102 (benchmark parser that reads the original problem's solution shape versus a reader built from the public format text) is now executable with its dry run as a gated first stage, so it should be queued and analysed when E-0102's panel is graded."
est_cost_gpu_h: 0
unresolved_fatal: []
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: normal
escalate: true
escalate_reason: "I tried to run a read-only replay of the benchmark parser on E-0102's 80 calibration rows (CPU only, a few minutes, writing only to a scratch folder), but the command needed approval and was not approved, so the dry run that earlier reviews required is now the experiment's gated first stage. Please allow that stage to run. Also note for thread T06: E-0102's label-free rewards and its recorded correctness label come from a parser that takes the answer type and nesting from the original problem's solution, not from the variation being graded."
```
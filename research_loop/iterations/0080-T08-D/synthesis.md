Status: I checked the reviewer's code claims against the source. I confirmed that `poc/e0102_analysis.py` ranks shortness over all 8 attempts, so the draft's "rank shift" analysis was wrong. The MathConstruct repo on the NAS isn't reachable from here, so I could not open the custom-format files the reviewer cites. Below is the final version.

## Summary

This is the stage-D redesign for thread T08. T08 asks whether the answer parser acts as hidden information inside the "label-free" rewards of E-0102, the running Part B screen. E-0102 uses fresh Qwen3-4B rollouts on MathConstruct, 64 instances × 8 attempts, with full text logged. The reviewer rejected the draft on five counts, and I accept all five, with one change to how the first is done. The dry run still does not exist, because a text-only stage cannot produce one and my earlier replay command was not approved. It is therefore split into its own queued experiment (P0). The reader comparison (P1) depends on P0 and cannot start until Codex has pre-flighted P0's log.

The other four fixes change the comparison itself:
- **Public-schema reader.** It is now built from a frozen manifest of the rendered public statements and format text, with a quoted source for every field. The four-prefix reader becomes a labelled ablation.
- **Shortness score.** The shortness score is held fixed, as E-0102 defines it, so my "rank-shift" analysis is dropped.
- **Validity and bounds.** A reader-independent validity label Y\* is defined for every row that carries weight in an endpoint. Unreviewed labels are bounded, not assumed.
- **Decision rules.** Each hypothesis now has its own signed endpoints and its own decision rows.

All effect sizes are reasoning only, and no claim status changes. Code facts are labelled with how I verified them.

## Answers to the review

| # | Reviewer's issue | Decision | What changes |
|---|---|---|---|
| 1 | No logged dry run or frozen command, so moving it inside the experiment does not establish readiness. | alternative | I agree that nothing here proves the replay runs. The dry run becomes a separate queued preparation experiment (P0), so it is a queue item with its own audit trail and not a private step. P0 freezes the command, source hashes, calibration manifest, schema manifest, fixture expectations and execution log. P1 declares `Depends on: P0` and is released only after Codex's pre-flight of P0. |
| 2 | The four-prefix reader ignores custom formats and element types, so it cannot test "beyond the public schema". | accept | The schema comes from a frozen manifest with a quoted public source for every field. Unclear fields stay unspecified, with no coercion. The four-prefix reader is kept only as a descriptive restricted-template ablation, outside the C-0155 decision. I could not open the two cited problem files, but the fix holds whether or not they say what the reviewer reports. |
| 3 | E-0102's shortness score ranks all eight attempts regardless of parsing, and parse disagreement was conflated with reward disagreement. | accept | I confirmed this in `poc/e0102_analysis.py`: S = (8 − midrank(L))/7 over all attempts, and R = F·S. S is fixed. Parse, finish, shortness and majority disagreement are reported separately. P0 must reproduce F, R, state and majority outputs as well as `parsed` and `canonical`. |
| 4 | Exception-only checker adjudication is not validity, and reviewing only finish-disagreement rows misses centred-covariance weight. | accept | Y\* is the validity of the original submitted answer against the public specification. Checker outputs are evidence, and checker-conditioned results are reported separately. Review covers all rows with a nonzero coefficient. Unreviewed rows go into the reviewer's lower/upper bounds. |
| 5 | The decision table is incomplete and routes any positive endpoint to C-0156. | accept | Each hypothesis gets independent rows, with signed contrasts (reference minus public schema). C-0156's positive prediction needs the finish-only or shortness total-covariance lower bound ≥ 0.005. C-0157 gets eligibility, sub-threshold and non-evaluable rows. |

## Analysis

### Code facts
- **The reference shape is class-level.** `Problem.parse` takes type and depth from `cls.config.original_solution`. E-0102's variations are built with new parameters, so the "reference" is the original problem's published shape and not the graded instance's gold answer. I read this in the earlier session. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/problems/problem.py:320-337] [OBS:poc/run_compute.py:186-201]
- **`match_list_depth` can destroy structure.** A target depth of 0 can join a list into one string. A depth of 1 can reduce nested items recursively. A public-schema reader therefore must not coerce depth unless the public text fixes a scalar. [OBS:nlp_data/mathconstruct_dl/repo/src/math_construct/parsing.py:15-40] [INFER]
- **The shortness score is reader-independent.** It ranks token lengths over all eight attempts per instance and ignores parsing. R = F·S is zero wherever F is zero. [OBS:poc/e0102_analysis.py:6,19-32,57] Consequence: R differs between readers only where F differs, and F differs only on rows that stop with closed thinking and whose parse status differs. So the number of rows where R differs is at most the number where F differs, which is at most the number where parse status differs. [INFER]
- **E-0102 state.** It is leased and running. `graded.jsonl` holds 80 rows (dry and calibration phases), and the main panel is not graded. Jobs run on gpu-server with `/root/venvs/llm_algo_poc/bin/python` and `POC_DATA=/NAS/SJ/POSTECH/nlp_data`. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] [OBS:host/rloop/experiments/E-0102/results/jobs.jsonl]
- **Not verified this session.** The reviewer's claims about custom formats in `tot/problem_2018_1.py` and `imo_shortlist/problem_2017_n6.py`, and about the parser's rational-versus-float branching. The NAS repo was not reachable. The schema-manifest design does not depend on them.

### Model (restated with the reviewer's corrections)
Setup: I instances, K = 8 attempts, reader ρ, reward r_ρ, valid correctness Y\*. For a reward difference d_ij = r_ref,ij − r_S,ij (signed, reference minus public schema), the total-covariance contrast is

ΔT = Σ_ij c_ij · Y\*_ij, with c_ij = (d_ij − d̄_i)/(IK).

Here d̄_i is the instance mean of d. [INFER]

- **Where the weight sits.** c_ij is nonzero on all eight rows of any instance where some d_ij ≠ 0. This is the centring effect the reviewer identified. Instances with d ≡ 0 contribute nothing.
- **Endpoints.** Each has its own label-free coefficients, frozen before any label is read:
  - T_F: finish-only reward F.
  - T_R: shortness reward R.
  - W_R: within-state covariance of R, using each reader's own submission state, as E-0102 registered.
  - M: covariance of the two readers' majority-membership vectors with Y\*, using lexicographic tie-breaking.
- **Bounds with unreviewed labels.** With known = reviewed rows and unknown = the rest:
  - L = Σ_known c·Y\* + Σ_unknown min(0, c)
  - H = Σ_known c·Y\* + Σ_unknown max(0, c)
  - The true panel contrast lies in [L, H]. If every row is known, L = H. [INFER]
- **Majority.** Restrict to commonly parsed attempts. Eligible instances are those with at least two commonly parsed attempts. If any pair merged by the public-schema reader is split by the reference reader, that is a refinement violation, and it blocks the coarsening claim.

### Hypotheses (all stay `hypothesized`)
- **C-0155 (reference parser steps add nothing beyond the public schema).**
  - Prediction: parse-status disagreement ≤ 2 of 512 rows, and |T_R|, |W_R| and |M| are each < 0.005.
  - Falsified by: parse disagreement ≥ 3 and some endpoint ≥ 0.005, with unreviewed rows counted against the claim.
- **C-0156 (reference shape raises reward alignment with valid answers).**
  - Prediction: the lower bound L for T_F or T_R is ≥ 0.005.
  - Falsified by: both upper bounds H below 0.005 in the most favourable reading, or no row differs.
- **C-0157 (reference shape merges majority classes).**
  - Prediction: on eligible instances the partitions differ on ≥ 5% of them, through merges only.
  - Falsified by: identical partitions, or any refinement violation.
- **Grader artefact (no claim ID).** Recorded-label contrasts and Y\*-based contrasts differ in sign, or their intervals are disjoint by at least 0.005.

Prior: none is favoured beyond reasoning. On the 80 unaudited calibration rows, 46 hit the 16,384-token cap and are read the same by every reader. That weakly suggests small disagreement and is not evidence. [OBS:host/rloop/experiments/E-0102/results/graded.jsonl] [SPEC]

### Power (rule 11)
All primary quantities are exact panel values with deterministic bounds, so there is no test and no MDE gate. A population claim would need clustered bootstrap over 64 instances. I do not make one, so every statement is scoped to E-0102's panel (rule 16). The detectable difference is defined by resolution: a contrast is decided when its [L, H] lies fully on one side of 0.005, and otherwise it is reported as imprecise (rule 15). [INFER]

### Sceptic's check
- No graveyard entry covers reader validity. C-0149 (the gpt-oss stored-row reader contrast) stays parked.
- Empty disagreement sets are a finding ("no reference effect on this panel"), not a failure.
- **Selection:** the manifest author (Claude) has read the original-solution code. Codex therefore audits that no manifest field is copied from `original_solution`.

## Open questions
- **Can the replay run?** Unknown. The cheapest check is to approve P0, about 15 CPU-minutes on gpu-server.
- **Do the custom-format statements fix element types the manifest can capture?** Unknown. P0's manifest reports how many of the 64 instances have each field unspecified. If most are unspecified, the public-schema reader is near-unconstrained and C-0155 is weakly tested.
- **Will T06's training reward reuse `poc/e0102_grade.py`?** Unknown. The cheapest check is to read T06's code once it exists.

## Ranked shortlist
1. **P0, Stage 0 preparation** (0 GPU-hours, ~15 CPU-minutes). It is the precondition for everything else here.
2. **P1, the reader-validity comparison** (0 GPU-hours, ≤ 1 CPU-hour plus bounded review). It depends on P0 and on E-0102's main panel.
3. **Disclosure to T06.** E-0102's label-free rewards and recorded label come from a parser that reads the original problem's solution shape.
4. **Deferred:** C-0158 (Qwen3 multiplicity) and C-0159 (Qwen3 degenerate plurality).

## Knowledge updates

```response
- issue: "No logged dry run, frozen command or passing fixtures, so moving the dry run inside the experiment does not establish queue readiness."
  decision: alternative
  reason: "Agreed that nothing proves the replay runs; the dry run becomes its own queued preparation experiment P0 that freezes command, hashes, manifests and fixtures, and the main comparison P1 depends on it and is released only after Codex pre-flights P0's log."
- issue: "The four-prefix public-schema reader ignores custom formats and element types, so it cannot isolate reference information beyond the full public specification."
  decision: accept
  reason: "The schema is now a frozen manifest from the rendered public statements and format text with a quoted source per field and unspecified where unclear; the four-prefix reader is kept only as a labelled restricted-template ablation outside the C-0155 decision."
- issue: "E-0102's shortness score ranks all eight attempts independently of parsing, and parse-status disagreement was conflated with reward disagreement."
  decision: accept
  reason: "I confirmed in poc/e0102_analysis.py that S = (8 - midrank(L))/7 over all attempts; S is held fixed, the four disagreements are reported separately, and P0 must reproduce F, R, state and majority outputs."
- issue: "Checker calls with exception-only adjudication do not establish reader-independent validity, and reviewing only finish-disagreement rows leaves centred-covariance weight unidentified."
  decision: accept
  reason: "Y* is validity of the original submitted answer against the public specification, checker output is evidence reported separately, all rows with nonzero coefficient are reviewed in order of weight, and unreviewed labels enter lower/upper bounds."
- issue: "The decision table routes any positive endpoint to C-0156 and omits intermediate, sub-threshold and non-evaluable outcomes."
  decision: accept
  reason: "Each hypothesis now has independent rows with signed endpoints, C-0156's positive prediction is limited to the finish-only or shortness total-covariance lower bound, and C-0157 has eligibility, sub-threshold and non-evaluable rows."
```

```claims-jsonl
{"op":"update","id":"C-0154","notes":"Iteration 80 D (thread T08): Problem.parse is a classmethod that takes primitive type and list depth from cls.config.original_solution, the class-level solution of the original problem parameters, not from the graded variation instance (E-0102 grades MathConstruct variations built with new parameters), so the reference information entering E-0102's label-free rewards is the original problem's solution shape, and a variation whose parameters change answer nesting could be rejected or reshaped. Also confirmed in poc/e0102_analysis.py that the shortness score S = (8 - midrank(L))/7 ranks all eight attempts regardless of parsing, so the shortness reward R = F*S differs between readers only where the finish indicator F differs."}
{"op":"update","id":"C-0155","notes":"Iteration 80 D (thread T08): redesign after gate review. The comparator reader's schema will come from a frozen manifest of the rendered public statements and format text, with a quoted public source for every field and no coercion where unspecified, instead of a four-template-prefix mapping, which is kept only as a restricted-template ablation outside this claim's decision. Parse-status disagreement (threshold 2 of 512 rows) is separated from finish-reward, shortness-reward and majority-membership disagreement, and the shortness score is held fixed as E-0102 defines it. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0156","notes":"Iteration 80 D (thread T08): redesign after gate review. Valid correctness is defined for the original submitted answer against the public specification, with the benchmark checker's output kept as separate evidence, and every row with a nonzero covariance coefficient is eligible for review; unreviewed labels enter lower and upper bounds. The positive prediction is limited to the finish-only or shortness total-covariance contrast (reference minus public schema) having a lower bound of at least 0.005. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0157","notes":"Iteration 80 D (thread T08): redesign after gate review. Eligible instances are those with at least two commonly parsed attempts; no eligible instance means non-evaluable; any refinement violation means the coarsening prediction fails; merge-only change below 5% is below the registered magnitude. Majority alignment is defined as the covariance contrast of the two membership vectors with the same validity labels, with lower and upper bounds. Status unchanged (hypothesized)."}
{"op":"update","id":"C-0024","notes":"Iteration 80 D (thread T08): the reader-validity check is redesigned as two queued zero-GPU experiments, a Stage 0 preparation (frozen command, schema manifest, fixtures, dry run on E-0102's 80 calibration rows, Codex pre-flight) and a main comparison that depends on it. The in-session replay command was not approved, so no dry run exists yet. No status change."}
```

```concept
flowchart LR
  G["E-0102 rollouts (64 x 8, full text)"] --> X[answer text after think]
  X --> P["benchmark parser: original-solution type + depth"]
  X --> S["public-schema reader, frozen manifest (changed)"]
  P --> R1["parse, F, R=F*S fixed, majority"]
  S --> R2["parse, F, R=F*S fixed, majority (changed)"]
  R1 --> D["coefficients c_ij, signed contrasts"]
  R2 --> D
  D --> Y["Y* review by weight, bounds [L,H]"]
  Z["P0: manifest + fixtures + dry run on 80 calib rows"] -.Codex gate.-> D
```

~~~prereg
# Preregistration — P0: Stage 0 preparation for the reader-validity check (T08)

- Type: diagnostic (pilot tier; infrastructure and fixture preparation; Part B, standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157 (preparation only; no outcome is read).
- Question (one sentence): Can the planned replay of E-0102's two readers be executed as frozen, with a public-schema manifest built before any outcome is read and with E-0102's graded fields reproduced exactly on its 80 calibration rows?
- Depends on: E-0102 (running; only its 80 stored calibration rows and its 64-instance manifest are read; the main panel is not read).

## Hypotheses under test & predictions
| Hypothesis | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| Replay is executable as frozen | all fixtures pass; the benchmark-parser reader reproduces stored `parsed`, `canonical`, F, R, state and majority membership on 80/80 calibration rows; the manifest is complete | any fixture fails or any row fails to reproduce: infeasible, redesign |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 calibration rows and instance manifest)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: reproduction_rate_of_stored_graded_fields
stage0_gate: all fixtures pass and reproduction is 80/80 on parsed, canonical, F, R, state and majority membership
```

## Design
- Manipulated variable: none (preparation).
- Controlled variables: E-0102's stored rows, answer texts and token lengths; its grading code and `poc/e0102_analysis.py` reward definitions.
- Strongest simple baseline: E-0102's stored graded fields (exact match required).
- Model / data: no generation. Rendered public statements and formatting text of E-0102's 64 panel instances; its 80 calibration rows.
- Seeds: not applicable (no sampling); fixtures are deterministic. Synthetic panels use seed 20261207.
- Deliverables, all hashed and retained under results/:
  1. Schema manifest. One entry per instance: template kind, element type, depth, and for each field a verbatim quote from the rendered statement or format text. Fields not stated are `unspecified` and get no coercion. Depth is set only when the public text fixes a scalar answer. `config.original_solution` is never read; Codex audits that no field is copied from it.
  2. Restricted-template reader. Four template-prefix kinds (integer, fraction, list, matrix). This is a descriptive ablation only.
  3. Frozen command (`python -m rloop job`, `/root/venvs/llm_algo_poc/bin/python`), source file hashes, calibration manifest and a fixture table with expected outputs written before running.
- Known-answer / sanity tests (calibration rows and synthetic data only; any failure stops the run as infeasible):
  1. Both readers reproduce the stored fields on 80/80 rows, including the instance with the literal ellipsis command.
  2. Planted shape mismatch: a flat list for a depth-0 reference is rejected or joined by the benchmark parser and parsed by the manifest reader.
  3. A list of tuples under forced depth 1 is joined into strings by the benchmark parser and left intact by the manifest reader.
  4. Ellipsis command, arbitrary strings, `\frac` versus decimal, singleton unwrapping, outer-bracket removal and `json.dumps` serialization behave as the fixture table states.
  5. 10⁴ synthetic panels: the coefficient identity ΔT = Σ c_ij·Y\* holds to 1e-12, and [L, H] contains the true contrast under every completion of unknown labels.
  6. Permuting Y leaves disagreement sets, partitions and majority vectors unchanged.
  7. `\{1,2\}` and `\{2,1\}` stay separate classes under both readers; a fixture with equal partitions but different key order is detected by the membership-vector comparison.
  8. The manifest reader raises on any attribute access to `original_solution`.

## Metrics
- Primary: reproduction rate per stored field (target 80/80); fixture pass count (target all).
- Secondary: share of the 64 instances with each manifest field unspecified (how constrained the public-schema reader is); template kind counts.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| All fixtures pass, reproduction 80/80, Codex pre-flight passes | executable as frozen | none | release the main comparison (P1) |
| Any fixture fails or reproduction < 80/80 | infeasible as designed | none | D |
| Manifest leaves almost all instances unspecified | public-schema reader nearly unconstrained; C-0155 weakly testable | none | record, release P1 with that caveat |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: 15 CPU-minutes plus manifest writing for 64 instances.

## Pseudocode
```
read E-0102 manifest (instances), 80 calibration rows; read public statement + format text per instance
write schema manifest with quoted sources; hash it
run fixtures 1-8 and the calibration reproduction via rloop job; any fail -> STOP INFEASIBLE
write stage0.log, fixtures.json, hashes; WAIT for Codex pre-flight
```
~~~

~~~prereg
# Preregistration — P1: reader-validity comparison on E-0102's panel (T08)

- Type: diagnostic (pilot tier; exact panel-level evaluation-validity check; Part B, standard no-check setting; no claim promotion)
- Target claims: C-0155, C-0156, C-0157 (outcomes recorded as notes only); reports on C-0154.
- Question (one sentence): On E-0102's fresh Qwen3-4B MathConstruct rollouts, does replacing the benchmark parser, which takes type and depth from the original problem's solution, with a same-backend reader built from the frozen public-schema manifest change the finish, shortness and majority-vote rewards, and is any change aligned with valid answers rather than with the recorded grader?
- Depends on: P0 (Stage 0 preparation, including Codex pre-flight) and E-0102 (main panel graded). Adds no generation and does not alter E-0102's gates.
- Scope: E-0102's registered panel (64 instances × 8 attempts); cap 16,384 tokens. Panel-level statements only.

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| C-0155 no effect beyond the public schema | parse disagreement ≤ 2/512 and \|T_R\|, \|W_R\|, \|M\| each < 0.005 (upper bounds below 0.005) | parse disagreement ≥ 3 and some endpoint lower bound ≥ 0.005 in magnitude |
| C-0156 reference shape raises alignment with valid answers | lower bound of T_F or T_R ≥ 0.005 (reference minus public schema) | both upper bounds < 0.005, or no row differs |
| C-0157 reference-shaped merging | on eligible instances, partitions differ on ≥ 5% by merges only, no refinement violation | identical partitions, or any refinement violation |
| Grader artefact | recorded-label and Y\* contrasts differ in sign, or their intervals are disjoint by ≥ 0.005 | they agree |

```predictions
setting: no_check
model_scope: Qwen3-4B
family: MathConstruct (E-0102 panel, 64 instances x 8 attempts)
tier: pilot_diagnostic
claim_promotion: none
gpu_hours: 0
primary_metric: signed_contrasts_T_F_T_R_W_R_M_with_bounds
materiality: 0.005 per endpoint (half of E-0102's registered W effect 0.010)
C-0155: {parse_disagreement_rows_lte: 2, abs_T_R_lt: 0.005, abs_W_R_lt: 0.005, abs_M_lt: 0.005}
C-0156: {lower_bound_T_F_or_T_R_gte: 0.005}
C-0157: {partition_change_share_gte: 0.05, refinement_violations: 0, eligible_min_common_attempts: 2}
```

## Design
- Manipulated variable: the reader. Reference reader ρ_ref is E-0102's `o.parse`. Public-schema reader ρ_S uses the same last-box extraction and `parse_answer` backend, with type and depth from the P0 manifest (hash asserted). Descriptive only: restricted-template reader, type-only and depth-only reference readers, and `parse_answer(s, None)`.
- Controlled variables: identical rows, texts, finish reasons, thinking closure and token lengths. The shortness score S = (8 − midrank(L))/7 is E-0102's, computed over all eight attempts and held fixed. R = F·S; F = stop & thinking closed & parsed. States use each reader's own submission status.
- Strongest simple baseline: ρ_ref rewards exactly as E-0102 computes them, paired row by row.
- Model / data: no new generation; E-0102's stored full texts.
- Seeds: E-0102's 8 generation seeds per instance (≥ 3). No test statistic is used; bootstrap, if shown, is clustered by source family and reported as achieved precision only (seed 20261207, B = 20,000).
- Known-answer / sanity test: P0's fixtures and synthetic panels (P0 must have passed). In P1, re-run reproduction of stored fields on the main panel; any mismatch stops the run as infeasible.
- Endpoints (signed, reference minus public schema): T_F and T_R (total covariance of F and R with Y\*), W_R (within-state covariance of R), M (covariance of majority-membership vectors with Y\*). Each has label-free coefficients c_ij frozen and hashed before any label is read.
- Validity Y\*: validity of the original submitted answer against the public specification, judged by Claude. The benchmark checker's outputs on each reader's parsed object are recorded as evidence, in separate columns. Checker-conditioned results are reported separately from Y\* results. Codex audits the retained evidence.
- Review order and budget: all rows with c_ij ≠ 0 (all eight rows of every instance with some reward difference), highest |c_ij| first, up to 160 rows. Stop early when every endpoint's [L, H] lies on one side of 0.005. Rows not established stay unknown, with L = Σ_known c·Y\* + Σ_unknown min(0,c) and H = Σ_known c·Y\* + Σ_unknown max(0,c).

## Metrics
- Primary (label-free, computed first): four separate disagreement counts (parse status, F, R, majority membership), disagreement set sizes D⁺ (finished only under ρ_S) and D⁻ (finished only under ρ_ref), refinement violations, eligible-instance count (instances with at least two commonly parsed attempts), coefficient mass Σ|c_ij|.
- Secondary (labels read afterwards): recorded-label contrasts (implementation diagnostic); Y\*-based [L, H] for T_F, T_R, W_R, M; checker-conditioned contrasts; token and utility derivatives as hypothetical reweighting diagnostics only.
- Traces: finish reasons, cap share, thinking closure, parse error message by reader, template kind and unspecified-field flags per instance.
- Merge audit: pairs merged by ρ_ref and not by ρ_S. Census if ≤ 60, otherwise a uniform sample of 60. Invalid-merge share reported as [e/N, (e+u)/N].

## Decision rule (outcome → next action)
No claim moves to supported or refuted from this pilot. Rows are evaluated independently per hypothesis.
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Stage 0 not passed, reproduction < 100% on any stored field, or E-0102 main panel incomplete | infeasible | none | D |
| C-0155: parse disagreement ≤ 2 and all four upper bounds < 0.005 in magnitude | prediction met on this panel | note only | tell T06; freeze ρ_S anyway |
| C-0155: parse disagreement ≥ 3 and some endpoint lower bound ≥ 0.005 in magnitude | prediction failed on this panel | note only | T06 reports both readers |
| C-0155: any other combination (e.g. more disagreement than predicted but endpoints below threshold, or intervals straddling 0.005) | partial or imprecise | note only | record the specific combination |
| C-0156: lower bound of T_F or T_R ≥ 0.005 | positive prediction met | note only | T06 reports both readers |
| C-0156: both upper bounds < 0.005 | positive prediction not met | note only | none |
| C-0156: upper bound of T_F or T_R ≤ −0.005 (resolved harmful reference effect) | reference shape misaligned with valid answers; reported separately | note only | T06 freezes ρ_S |
| C-0156: bounds overlap 0.005 | validity unresolved | note only | record as imprecise |
| C-0157: no eligible instance | non-evaluable | none | none |
| C-0157: any refinement violation | coarsening prediction failed (type-dependent parsing) | note only | A analyses violating pairs |
| C-0157: merge-only share < 5%, no violation | below registered magnitude | note only | none |
| C-0157: merge-only share ≥ 5%, no violation | panel prediction met; alignment of merged classes judged by M | note only | T06 majority arm reports both readers |
| Recorded and Y\* contrasts differ in sign or by ≥ 0.005 with disjoint intervals | grader artefact | none | T06 repairs the grader before using recorded labels |

## Budget
- Max GPU-hours: 0.
- Max wall-clock: ≤ 1 CPU-hour for readers and bounds, plus ≤ 160 review rows, within 4 hours of E-0102's main panel being graded.

## Pseudocode
```
assert P0 pre-flight passed; assert manifest hash; assert E-0102 main panel graded (512 rows, full texts)
per row: rho_ref, rho_S, ablation readers -> parsed flag, canonical, F, R (S fixed), majority membership
reproduce stored fields for rho_ref; any mismatch -> STOP INFEASIBLE
label-free: four disagreement counts, D+, D-, refinement violations, eligible counts
coefficients c_ij per endpoint (T_F, T_R, W_R, M); hash
labels: recorded contrasts; review rows with c_ij != 0 by |c_ij| (cap 160) -> Y*; checker outputs as evidence
bounds [L, H] per endpoint; merge audit; apply decision rows per hypothesis
write results.md (readers side by side), jobs.jsonl, manifest
```
~~~

~~~brief
**What changed.** The check of whether Part B's label-free rewards depend on the reference answer shape is now two zero-GPU steps. The first builds and tests the tooling, and the second runs the comparison only after Codex approves the first. The review also exposed a wrong assumption: the shortness score cannot change between readers.
**Question.** Do the finish-only, shortness and majority-vote rewards in E-0102 (the running Part B screen: fresh Qwen3-4B rollouts on MathConstruct, 64 problems × 8 attempts) change when the benchmark parser is replaced by a reader built only from the public problem and format text? If so, does the change favour valid answers?
**Result.** Step one freezes the public-text schema, runs tests and replays 80 calibration rows. Step two compares the two readers on the full panel and gives lower and upper bounds on each reward's alignment with validity, since not every answer can be hand-checked.
**Why we think so.** Reasoning and source-code reading only. The replay has not yet run, because the command was not approved in this session.
**What would prove it wrong.** Three or more answers change status and a reward-validity shift of at least 0.005 appears, which would mean the reference shape matters.
**Disagreements.** None. All five review objections were accepted, one with a modified mechanism.
**Next.** Approve and queue step one (about 15 CPU-minutes), then step two (about 1 CPU-hour plus up to 160 manual labels). 0 GPU-hours.
~~~

## Vote

The reviewer's objections were all substantive and are resolved in the design. The one remaining gap is the missing dry run. It is a precondition that P0 exists to produce, and P1 cannot start without it. Both experiments cost no GPU time and queue behind E-0102. This thread now waits for their results. I escalate (non-blocking) because read-only replay commands have needed approval and P0 will need it too.

```vote
next: A
focus: [C-0155, C-0156, C-0157]
reason: "The reader-validity check on the running Part B screen E-0102 is now two zero-GPU experiments, a Stage 0 preparation with a dry run on 80 calibration rows and a main comparison that starts only after Codex pre-flights it, so the thread should wait and analyse their results."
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
escalate_reason: "A read-only replay of the benchmark parser on E-0102's 80 calibration rows was not approved in this session, so no dry run exists yet; please approve the Stage 0 preparation experiment (CPU only, about 15 minutes). Also for thread T06: E-0102's label-free rewards and recorded correctness label come from a parser that takes answer type and nesting from the original problem's solution, not from the variation being graded."
```
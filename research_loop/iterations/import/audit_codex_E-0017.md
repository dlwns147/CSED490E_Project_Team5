Read-only audit completed. I did not run project scripts, models, Lean, experiments, or new labeling. **Blocking findings: E-0019 and E-0023.** The other verdicts apply to the limited claims stated below, not every interpretation retained in their records.

**E-0017 — G-a provenance beyond difficulty**

- **Preregistration:** Explicitly descriptive; no registered decision rule. The unadjusted OR analysis uses seed 1, while G-a uses seeds 1, 2, 5. Thus the two OR analyses do not use identical populations. Missing token/call values become zero; MathConstruct additionally excludes missing-token rows ([implementation](~/SJ/POSTECH/nlp/host/collab/data/ga_provenance.py:25)). These are **nonblocking**, but should accompany the comparison.
- **Correctness and fairness:** Both feature models use identical retained rows and problem-grouped folds, preventing within-problem train/test leakage. This is a paired predictive comparison, not a token-matched intervention. “Difficulty” means only two log-linear effort covariates, not comprehensive difficulty adjustment. There are no duplicate/completeness assertions or optimizer-success checks ([CV](~/SJ/POSTECH/nlp/host/collab/data/ga_provenance.py:7)).
- **Nonblocking — detector limitations:** Euler uses exact numeric-token matching, OR approximate numeric matching, and MathConstruct a greedy boxed extraction followed by a 60-character substring check. These are materially different proxies; printed output is not computational verification ([detectors](~/SJ/POSTECH/nlp/host/collab/data/ga_provenance.py:30)). Gold answers enter grading, not the inspected prompt construction.
- **Raw results:** **Raw not readable** for the named Euler, OR and MCOP runs. The reported log-loss differences are arithmetically consistent, but I could not check their underlying rows or refit—and did not attempt to.
- **Nonblocking — scope:** “The provenance signal is Euler-specific” and raw gaps “are mostly carried by difficulty” exceed this model comparison ([results, line 12](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0017/results.md:12)). It establishes reported incremental prediction under these features and detectors, not exclusivity or causal explanation.

```verdict E-0017
pass: true
blocking: []
nonblocking:
  - "Different detectors, selected answer-bearing populations, and limited effort adjustment restrict interpretation."
  - "No completeness or optimizer-success guards; raw not readable."
  - "Euler-specific and difficulty-explanation language exceeds the descriptive comparison."
prereg_deviations:
  - "No preregistration."
  - "OR expands from seed 1 in the raw-gap analysis to seeds 1,2,5 in G-a."
  - "Missing effort values are zero-imputed; MathConstruct drops missing-token rows."
licensed_claim: "The recorded grouped-CV analysis reports appreciable incremental prediction from output support on retained Euler attempts, with little increment on the analyzed OR and MathConstruct rows."
```

**E-0018 — G2-2 provenance beyond agreement multiplicity**

- **Preregistration:** Explicitly descriptive; no registered threshold or hypothesis test.
- **Correctness:** Values are grouped by problem and extracted answer; all values from a problem share a CV fold. Both models use the same rows. However, multiplicity is the number of appended rows, without checking uniqueness of `(problem, seed)` or completeness of the six seeds ([aggregation](~/SJ/POSTECH/nlp/host/collab/data/g2_agree_prov.py:10)). Missing effort values become zero. These are **nonblocking** unverified risks, not demonstrated duplicate contamination.
- **Baseline fairness:** The stated baseline—multiplicity plus effort—is implemented. It uses a linear coefficient on `log(multiplicity)`, rather than an unrestricted multiplicity effect ([features](~/SJ/POSTECH/nlp/host/collab/data/g2_agree_prov.py:32)). Consequently, an increment over this baseline need not establish information beyond every reasonable multiplicity model. Token/sample matching between experimental arms is inapplicable.
- **Raw results:** **Raw not readable.** The six reported multiplicity-bin sizes sum to 300, and their rounded correctness rates are consistent with 112 right values. The 0.314 → 0.298 CV result remains unverified against rows.
- **Nonblocking — scope:** “Small, consistent increment” is stronger than a single pooled CV difference without uncertainty or foldwise results ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0018/results.md:6)). The explicit noncausal/“printed, not verified” qualification is appropriate.

```verdict E-0018
pass: true
blocking: []
nonblocking:
  - "Multiplicity lacks per-seed uniqueness/completeness checks; raw not readable."
  - "Increment is relative to a restricted log-linear baseline, without reported uncertainty."
  - "Consistency across folds or populations is not established."
prereg_deviations:
  - "No preregistration."
  - "Analysis retains only extracted submitted answers and zero-imputes missing effort."
licensed_claim: "The recorded descriptive Euler analysis reports lower grouped-CV log loss after adding output-support fraction to the specified multiplicity-and-effort model."
```

**E-0019 — SPEC-AGG**

- **Preregistration:** The prelaunch amendment fixes identity, invalid-vector handling, ties, denominator and sequence bootstrap. Population/seeds match the intended design in code. Prior seed-4 knowledge and different seed sets are explicitly disclosed; neither is an undisclosed deviation.
- **Blocking — invalid-vector rule is not implemented:** [`vec()`](~/SJ/POSTECH/nlp/poc/spec_agg_score.py:16) accepts **every nonempty list**. The underlying grader stores execution-status strings inside prediction vectors ([run_seq](~/SJ/POSTECH/nlp/poc/run_compute.py:233)). Identical error vectors can therefore count as three-way agreement and compete in plurality, contrary to “empty / error vectors invalid and never agree” ([registration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0019/prereg.md:9)). The unreadable rows prevent establishing that this defect was inactive. The registered directional decision is not audit-cleared.
- **Other correctness:** Exact coverage of the selected 55 IDs once per seed is checked; ties are averaged over tied distinct values; bootstrap differences are paired and clustered by sequence. Missing token values are silently counted as zero ([scorer](~/SJ/POSTECH/nlp/poc/spec_agg_score.py:10)). Generator exceptions are recorded as error rows, not silently dropped.
- **Fairness/raw results:** Same 55 sequences and three samples per condition; different seeds and unequal realized tokens, 2.37k versus 2.85k. Added reference names supply definitions; no answer-key injection is apparent. **Raw not readable** for the six named run files, so the headline rates and intervals could not be spot-checked.
- **Nonblocking — scope:** The opposite pass@3-headroom direction is honestly disclosed and was outside the explicit two-part decision rule. Claims that remaining disagreements are “no longer competing readings” infer mechanism without measuring readings ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0019/results.md:6)).

```verdict E-0019
pass: false
blocking:
  - "Error-containing prediction vectors remain valid for agreement/plurality, violating the registered rule; unreadable rows prevent ruling out headline impact."
nonblocking:
  - "Prompt is confounded with seed set and prior seed-4 knowledge; realized token use differs."
  - "Missing token values become zero."
  - "Interpretation of disagreement mechanisms exceeds the measured endpoints."
prereg_deviations:
  - "Prelaunch amendment freezes scoring conventions and exploratory status."
  - "Implemented vector validity omits the registered error-vector exclusion."
licensed_claim: "The record reports directional differences on 55 selected sequences, but registered agreement and plurality conclusions require validation under the specified invalid-vector rule."
```

**E-0020 — REFUTE**

- **Preregistration:** Both precheck amendments are documented: branch-free unconditional eligibility, elaborated target types, closing portfolios, uncertified-sorry handling, completeness checks, timeout, and regex repairs. The gate remains ≥15 unconditional certificates among 100.
- **Raw checks:** The four shards cover the frozen 100 IDs exactly once. I reproduced **93 “not refuted,” six timeouts, one conditional success, zero unconditional successes**. Sample and split hashes match the recorded prefixes.
- **Nonblocking — failure classification:** Any nonempty error list becomes “not refuted,” including extraction/prefix/suffix failures ([status assignment](~/SJ/POSTECH/nlp/host/proof/refute/refute.py:78)). Rendering retains the original suffix; diagnostics preserve only the first line of at most three errors ([error collection](~/SJ/POSTECH/nlp/host/proof/splice/splice.py:104)). There is no planted positive control. These defects undermine a biological-style “negative rate,” but not the narrow count of produced certificates.
- **Controls/fairness:** Negation and False-control use the same portfolio and one combined timeout. Failure to prove False is not evidence of context consistency. The conditional flag indicates uncertified material is present, not demonstrated proof dependence.
- **Scope:** The invalid 12.7% population-bound interpretation and broad bottleneck conclusion are explicitly withdrawn in the [final correction](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0020/results.md:10). I accept that correction. Earlier lines 7–9 must not be cited independently as evidence of rarity.

```verdict E-0020
pass: true
blocking: []
nonblocking:
  - "Infrastructure failures contaminate 'not refuted'; diagnostics are truncated and suffixes retained."
  - "No planted positive control; combined timeouts and conditional flags limit interpretation."
  - "Selected clustered observations do not support the withdrawn refutation-rate bound."
prereg_deviations:
  - "Two documented precheck amendments refine eligibility, elaboration, controls, completeness and regexes."
  - "Post-hoc measurable-subset analysis and rate claim were subsequently corrected/withdrawn."
licensed_claim: "This implementation produced zero flagged unconditional refutation certificates on the frozen 100 obligations and therefore failed its continuation gate."
```

**E-0021 — DONOR-ENTAIL**

- **Preregistration:** Two documented precheck amendments add context/positive controls, donor elaboration checks, source/dependency metadata, hash validation and suffix removal. The subsequent decision **not** to continue overrides the registered action after PASS; it does not change PASS to FAIL.
- **Correctness/raw checks:** Rows cover all **51 obligations exactly once**; stored pool/code hashes match current files. I reproduced **49 compiling contexts, 49/49 positive controls, six entailed obligations on six statements**, and one entailed row with a dependency-free donor. The [report guards](~/SJ/POSTECH/nlp/host/proof/refute/donor_entail.py:125) enforce coverage, hashes and control validity.
- **Baseline fairness:** A same-recipient no-donor portfolio is present, plus Q-elaboration and planted-False controls. Donor arms try multiple propositions, so this measures existence within a bounded donor pool, not equal-compute superiority. No answer key is injected; donor propositions are deliberately assumed with `sorry`, which licenses candidate implications only.
- **Nonblocking — certificate scope:** `_cond()` flags preceding uncertified material; it is not a complete proof-dependency or transport audit ([implementation](~/SJ/POSTECH/nlp/host/proof/refute/donor_entail.py:39)). Five successful rows use conditional `S.card = 0` donors. The remaining notation-equivalence case is a candidate, not a newly completed theorem.
- **Nonblocking — wording:** “Only dependency-free certificates are transportable” is overly restrictive: a fully discharged dependency closure can also transport. The [post-hoc correction](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0021/results.md:9) makes that distinction.

```verdict E-0021
pass: true
blocking: []
nonblocking:
  - "Entailment under assumed donors does not establish donor transport or completed proofs."
  - "Dependency-free flags are structural checks, not complete dependency audits."
  - "The donor search is not compute-matched to its no-donor control."
prereg_deviations:
  - "Two documented precheck amendments strengthen controls, diagnostics and provenance."
  - "Post-hoc decision overrides the promised continuation despite nominal PASS."
licensed_claim: "The bounded donor test met its nominal gate with six candidate implications, only one of which had a donor flagged dependency-free, without demonstrating recombination success."
```

**E-0022 — BLOCKER**

- **Preregistration:** The prelaunch amendment excludes `g2_dev_081`, changes 31 targets to 30, adds SHOW and axiom rechecks, and retains the FILL-versus-WHOLE gate. The later APOLLO-style reframing changes interpretation, not arms. Implementation-holdout reuse is disclosed. Truth/burden diagnosis is post hoc.
- **Raw checks:** Each arm has exactly the expected **30 × 8 problem/seed pairs**, and each check artifact covers all 30 targets. Closures reproduce as **0/30 in every arm**. Extracted bodies reproduce as **148, 139, 185**; length terminations as **92, 101, 55**. Mean output tokens match 10.1k, 11.1k, 8.8k.
- **Nonblocking — guards/reporting:** The report checks aggregate unique-pair counts rather than each target’s prescribed seeds, and does not validate check-artifact freshness ([report](~/SJ/POSTECH/nlp/host/proof/blocker/blocker_fill.py:95)); the inspected files nevertheless satisfy actual pair coverage. Logs retain a stale `/31` denominator. Promised Lean CPU-seconds are replaced by elapsed wall time ([logging](~/SJ/POSTECH/nlp/host/proof/blocker/blocker_fill.py:65)).
- **Fairness/correctness:** Equal sample counts and output caps, but different seeds, prompt lengths and realized tokens. SHOW is the appropriate stronger exposure baseline. Whole proofs are checked against frozen statements, with independent axiom checks for accepted candidates. No answer-key injection is apparent.
- **Nonblocking — scope:** Textual overlap is not semantic localization; 64% of 148 extracted FILL proofs does not establish “most FILL sessions” complied. The later diagnosis file contains the reported **15 FALSE / 15 TRUE and 14 SAME / one EASIER** labels, but this verifies annotation counts, not exact root completeness or intrinsic difficulty. “0/30 is explained by construction” remains unsupported, especially because full-proof rewriting was allowed ([results, line 11](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0022/results.md:11)). These limitations do not overturn registered NOT SHOWN.

```verdict E-0022
pass: true
blocking: []
nonblocking:
  - "Sample/cap matching is not token or compute matching; promised CPU-seconds are absent."
  - "Completeness guards are weaker than intended, although inspected artifacts have exact coverage; logs retain /31."
  - "Text overlap does not establish semantic localization or majority-session compliance."
  - "Post-hoc truth/burden annotations do not establish a causal explanation of zero closures."
prereg_deviations:
  - "Prelaunch population reduction to 30, SHOW addition and stronger checking."
  - "Documented implementation-holdout reuse and later baseline reframing."
  - "Post-hoc truth/burden diagnosis; wall time reported instead of CPU-seconds."
licensed_claim: "On these 30 selected development statements, none of the three arms produced an accepted whole proof in eight samples per statement under the recorded budget."
```

**E-0023 — FALSE-STEPS**

- **Preregistration/raw checks:** Diagnosis rows cover the frozen 40 `(name, sample, obligation)` IDs exactly once. Stored annotations reproduce **28 FALSE / 12 TRUE**, **24 numeric-refutable**, and **15 rows from `g1_dev_030`**; excluding that attempt reproduces 13/25 FALSE. These are annotation-count checks, not new truth judgments.
- **Blocking — the registered endpoint is inconsistently labeled:** Registration specifies **truth in context** ([preregistration](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0023/prereg.md:7)). Yet `g2_dev_060` is labeled FALSE for `S.card = 0` while its evidence explicitly says it follows from earlier `h₁ : S = ∅` ([diagnosis, line 15](~/SJ/POSTECH/nlp/host/proof/blocker/multi40_diagnosis_claude.jsonl:15)). Lines 32, 34 and 38 similarly label `False` obligations FALSE while acknowledging ex-falso derivability from earlier false assumptions. Conversely, line 16 accepts a vacuous contextual consequence as TRUE. The labels mix standalone truth and contextual entailment; therefore **70% and the registered falsification cannot be trusted as measurements of the registered endpoint**. This does not establish that a corrected verdict would reverse.
- **Nonblocking — inference/fairness:** The exact-binomial intervals follow the planned reporting convention but ignore substantial within-attempt/statement dependence. The single-hole comparison is selected differently; the cross-paper 1–7% comparison changes models, populations and labeling methods. Neither establishes enrichment relative to all subgoals from this prover ([result](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0023/results.md:6)).
- **Nonblocking — provenance/scope:** Frozen IDs and label coverage are readable, but I did not find a saved sampling implementation or adjudication protocol sufficient to verify seed-20 selection or claimed blindness. The combined “≈85%” evaluation claim is not directly tabulatable from the single-hole file, which lacks a corresponding numeric-refutable field. No model prompt for diagnosis was available to audit independently.

```verdict E-0023
pass: false
blocking:
  - "Labels inconsistently mix standalone falsity and contextual entailment, invalidating the registered truth-in-context rate and its falsification decision."
nonblocking:
  - "Binomial intervals ignore clustered obligations."
  - "Selected single-hole and external all-subgoal comparisons do not establish population enrichment."
  - "Sampling/blinding provenance and combined numeric-refutability accounting are incomplete."
prereg_deviations:
  - "Operational labels depart from the registered truth-in-context endpoint."
  - "Post-hoc exclusion of the dominant attempt and pooled 70-obligation/external comparisons."
licensed_claim: "The saved annotations mark 28 of 40 selected multi-hole obligations FALSE, but inconsistent context handling prevents interpreting that tally as the registered false-in-context rate."
```
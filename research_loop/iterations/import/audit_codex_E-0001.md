Audit completed using only file reads and aggregation of stored rows. No experiment, grader, verifier, model, or job was run; no files were written.

**Blocking findings: E-0001’s OR comparison is not reusable under corrected grading; E-0005’s claimed corrected PHP bound is invalid and internally inconsistent.** Other experiments pass with the qualifications below. “Pass” means no blocking audit finding, not experimental success.

**E-0001 — PHP baselines**

- **Conformance and correctness.** The scripts implement the registered base seeds, PHP seeds, maximum two hint rounds, and agreement stopping. Pairing and bootstrap units match the registrations: OR by set, Euler by problem, MathConstraint by family. However, all three scorers silently intersect available IDs and overwrite duplicates; runners print exceptions without retaining failed rows. The acknowledged OR reduction from 2,596 to 2,591 is an actual population deviation. See [php_or.py:44](~/SJ/POSTECH/nlp/poc/php_or.py:44), [php_eul.py:57](~/SJ/POSTECH/nlp/poc/php_eul.py:57), and [mcst_php.py:41](~/SJ/POSTECH/nlp/poc/mcst_php.py:41). These integrity weaknesses are **nonblocking** absent evidence of additional losses.
- **Blocking — defective OR grading remains in the imported headline.** The grader extracts the last numeric substring from a symbolic boxed answer, and PHP uses that extracted value as its hint. Thus the defect affects both evaluation and treatment construction. E-0005 expressly requires rescoring PHP-OR and RECIPE3 before reuse, but E-0001 retains the original “PHP-equivalent” conclusion. See [tir_native.py:175](~/SJ/POSTECH/nlp/poc/tir_native.py:175), [php_or.py:29](~/SJ/POSTECH/nlp/poc/php_or.py:29), and [E-0005 results:12](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0005/results.md:12). This does not invalidate the Euler or official-checker MathConstraint contrasts.
- **Fairness.** Problems and first attempts are shared; subsequent seeds, sample counts, and realized tokens differ by policy. Costs include base and continuation tokens. These are cost-accounted policy comparisons, not token- or sample-matched mechanism tests. PHP is the registered comparator; superiority to every simple alternative is not established.
- **Nonblocking — terminology and comparator ambiguity.** “Contains zero” establishes neither equivalence nor noninferiority. The “ties,” “as good,” and three-family “indistinguishable” language needs narrowing ([results:6](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0001/results.md:6)). OR/Euler `ONE` is the average of the recipe’s two candidates, not PHP’s particular base; the OR “PHP − ONE +0.79” is **utility**, as [php_or.py:63](~/SJ/POSTECH/nlp/poc/php_or.py:63) confirms.
- **Raw results:** **raw not readable** for the PHP, recipe, and MathConstraint grading panels. Reported confidence intervals cannot be independently reconciled. No answer-key insertion into solver prompts was found in the inspected paths.

```verdict E-0001
pass: false
blocking:
  - "The OR headline uses known-defective grades and has not been reconciled under corrected evaluation."
nonblocking:
  - "Scorers intersect IDs and overwrite duplicates; failed sessions are omitted."
  - "Policies are cost-accounted, not token- or sample-matched."
  - "Zero-containing intervals do not establish equivalence; ONE and utility labels need clarification."
  - "Raw not readable."
prereg_deviations:
  - "OR scored 2591 common problems instead of the registered 2596 after five failed sessions."
licensed_claim: "Under the recorded graders and policies, recipe superiority over PHP was not demonstrated on Euler or MathConstraint; the OR comparison requires corrected evaluation before reuse."
```

**E-0002 — KIT-G whole-proof baseline**

- **Conformance.** No preregistration exists, correctly disclosed. Excluding count-zero G2 statements was a **post-dev-result population amendment**, made before the teammate’s evaluation; it is not a prospectively fixed baseline population. The test checking run was repeated after the documented UTF-8 decoding repair, without reported regeneration ([results:8](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0002/results.md:8), [results:13](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0002/results.md:13)).
- **Correctness.** Generation receives headers and statements, not reference proofs. Checking uses frozen statements and excludes native-decision proofs ([model.py:11](~/SJ/POSTECH/nlp/host/proof/kit_gen/model.py:11)). **Nonblocking hardening issue:** the shared batch checker checks absence of `sorryAx`, not a complete standard-axiom whitelist, and its timeout fallback uses a weaker individual check ([run_lean.py:88](~/SJ/POSTECH/nlp/poc/run_lean.py:88)). This is weaker than the kit scorer’s documentation. No evidence inspected establishes that a counted proof exploited it; dev proofs also have a recorded independent kit recheck.
- **Fairness.** Same dev statements, but Goedel gets eight 16k attempts and OSS four 24k attempts, with different prompt formats. This is descriptive calibration, not a matched model ranking. Brute force supplies useful simple-baseline context; these runs do not establish absence of other model shortcuts.
- **Raw checks passed.** Stored panels contain 960 unique Goedel dev attempts, 480 unique OSS dev attempts, and 1,920 unique Goedel test attempts, with no missing statements. Aggregating stored acceptance flags reproduces:
  - Dev: Goedel six G1 and three count-zero G2 statements; OSS zero.
  - Test: 17 G1 and four count-zero G2 statements, hence zero counted G2 successes.
  - Truncations: 320 dev and 678 test Goedel attempts.
  
  Sources: [Goedel dev rows](~/SJ/POSTECH/nlp/results/proof/lean_goedel_kitg_dev.jsonl), [OSS dev rows](~/SJ/POSTECH/nlp/results/proof/lean_oss120M_kitg_dev.jsonl), [Goedel test rows](~/SJ/POSTECH/nlp/results/proof/lean_goedel_kitg_test.jsonl).
- **Nonblocking scope:** “no model shortcut” and “the model’s reach is the 10³ tier” overstate finite-budget observations; the latter also overlooks the explicitly reported 10⁴ success ([results:17](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0002/results.md:17)).

```verdict E-0002
pass: true
blocking: []
nonblocking:
  - "Models have unequal sampling and token budgets."
  - "Checker implementation is weaker than its documented axiom whitelist."
  - "Finite-budget failures do not establish no model shortcut or a universal capability boundary."
prereg_deviations:
  - "No pre-run registration."
  - "Count-zero G2 statements excluded after dev baseline outcomes, before teammate evaluation."
  - "Test proofs rechecked after a UTF-8 decoding fix."
licensed_claim: "The stored checks record Goedel solving 17/120 G1 and 0/116 nonzero-count G2 test statements under eight 16k attempts, while OSS solved none of the 120 dev statements under its separate budget."
```

**E-0003 — MENU-PROBE**

- **Conformance and correctness.** The scorer pairs frozen IDs, refuses missing non-error rows, counts non-submissions wrong, and correctly implements one-sided exact McNemar plus the four-net-success requirement ([menu_probe.py:106](~/SJ/POSTECH/nlp/poc/menu_probe.py:106)). Duplicate rows can still overwrite. The pre-run amendment changed artifact storage, retained the 38k harness budget, revised matching/size parsing and frozen inputs, and narrowed the interpretation. These are disclosed amendments, not post-hoc outcome changes.
- **Fairness.** Both arms share problems, seed 91, base hints, harness, one round, and artifact instruction. Realized tokens differ. P is PHP **with the artifact instruction**, not unmodified production PHP. This supports the incremental menu comparison only. Gold is used for selection/evaluation, not inserted into prompts.
- **Nonblocking — supplemental statistics lack a reproducible path in the named scorer.** The current `score()` prints accuracy, McNemar results, median tokens, and artifacts; it does not calculate the reported mean-token/call/utility table or confidence intervals ([menu_probe.py:119](~/SJ/POSTECH/nlp/poc/menu_probe.py:119)). Those secondary figures need their analysis provenance.
- **Nonblocking scope:** the claim that the residue “is not a recognition problem” exceeds the null answer result, particularly with only 18/152 artifacts ([results:12](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0003/results.md:12)). Missing artifacts do not identify missing mathematical reasoning.
- **Raw results:** **raw not readable**. The reported zero discordances imply the stated decision, but that is record consistency, not row verification. No resumed run affecting outcomes was established; the recorded lane renaming occurred before rows.

```verdict E-0003
pass: true
blocking: []
nonblocking:
  - "Duplicate rows can overwrite; supplemental utility statistics lack provenance in the named scorer."
  - "The recognition-mechanism conclusion exceeds the null answer result."
  - "Raw not readable."
prereg_deviations:
  - "Pre-run amendment changed artifact capture, retained the harness budget, revised matching and frozen inputs, and narrowed the interpretation."
  - "Planned artifact-based follow-up audit was not feasible."
licensed_claim: "On the selected 57 previously unsolved problems, this single-round menu intervention did not demonstrate an answer-accuracy benefit over the matched artifact-instructed PHP control."
```

**E-0004 — MUTVER**

- **Conformance and correctness.** The official-grade conjunction P1/P2/P3 drives the decision; corrected grading and complete-result sensitivity remain separate. Manifest/result uniqueness, completeness, and grade joins are checked. Resampling clusters candidates by instance, including within-instance pairs ([mutverify_mcst.py:151](~/SJ/POSTECH/nlp/poc/mutverify_mcst.py:151), [line 205](~/SJ/POSTECH/nlp/poc/mutverify_mcst.py:205)). Mutants do not use gold labels. Exceptions and non-bool results are recorded, not counted as kills.
- **Nonblocking extraction/estimand limitations.** Extraction drops top-level assignments and selects the last matching verifier; recovery failures therefore mix absent checks with extraction failure ([xexec_mcst.py:29](~/SJ/POSTECH/nlp/poc/xexec_mcst.py:29)). P2 gives ties half credit: its displayed `P(right > wrong)` notation should say so. The registered script docstring does disclose this convention. Neither issue rescues the reported failed conjunction.
- **Fairness.** Primary MUTVER is an association screen, not a method comparison. The appended SV-GATE analysis uses the same instances and charges selected attempts, but varies sample counts and token costs; it is descriptive and outside MUTVER’s preregistered decision ([svgate_mcst.py:28](~/SJ/POSTECH/nlp/poc/svgate_mcst.py:28)).
- **Nonblocking scope:** “binding constraints … not verifier strength” is stronger than this selected recoverable-verifier association supports ([results:12](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0004/results.md:12)). SV-GATE’s “dominated at every K” should mean observed utility for these policies, not a general rejection of verification-gated sampling.
- **Raw results:** **raw not readable**, including mutation outputs, manifest, and grading panels. The reported FAIL is consistent with the displayed thresholds; AUROC, discordance, and precision figures were not independently verified.

```verdict E-0004
pass: true
blocking: []
nonblocking:
  - "Extraction restricts inference to recoverable verifiers; P2 notation omits half-credit ties."
  - "Claims about binding constraints and verification-gated methods exceed the association screen."
  - "Raw not readable."
prereg_deviations:
  - "Pre-run amendments added persisted manifest checks, failure diagnostics, full sensitivity metrics, and explicit P2 eligibility."
  - "SV-GATE is an appended descriptive analysis, not a registered MUTVER endpoint."
licensed_claim: "The recorded official-grade analysis fails the registered mutation-discrimination and coverage criteria among recoverable self-accepted verifiers, without falsifying verifier-based methods generally."
```

**E-0005 — OR-REGRADE**

- **Conformance and correctness.** This is explicitly descriptive. The original last-number extraction defect is visible in code and supported by exported symbolic-answer examples. The ASC corrections retain zero as an answer, choose the last nonempty answer, and avoid regrading the internal `NBS` token ([asc2_offline.py:10](~/SJ/POSTECH/nlp/poc/asc2_offline.py:10), [or_regrade.py:56](~/SJ/POSTECH/nlp/poc/or_regrade.py:56)).
- **Blocking — “upper bound” is not a bound.** The imputation is `PHP_old_correct OR base_symbolic_correct` ([or_regrade.py:65](~/SJ/POSTECH/nlp/poc/or_regrade.py:65)). An unretained PHP final could be symbolically correct even when its base was not; conversely, a corrected base does not make PHP’s final correct. Correcting hints would also create an unobserved trajectory. Therefore neither corrected PHP accuracy ≤83.60% nor its derived utility/comparator bounds follow.
- **Blocking — headline arithmetic is unreconciled.** On the stated 2,591-row population, the baseline correction from 81.78% to 82.83% corresponds to 27 repaired grades. If 20 already belong to PHP’s recorded repairs, the stated OR-imputation rule adds seven PHP successes. The table’s 83.44%→83.60% instead corresponds to four. The common-population figures and “20 of 56” attribution cannot all describe that implementation without an additional, undocumented population distinction ([results:6](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0005/results.md:6)).
- **Fairness and scope.** ASC and PHP share the comparison population but have different stopping, seeds, and realized costs; no yoked-stopping mechanism control was run. Withdrawing the hint-content attribution was appropriate. “ASC ties corrected PHP” remains unsupported because corrected PHP is unidentified, independently of the usual distinction between nonsignificance and equivalence.
- **Raw checks:** the readable [40-case export](~/SJ/POSTECH/nlp/host/collab/data/or_wrong40_v2.json) contains the recorded `158/27` and `15*sqrt(15)/2` examples with their gold values. **Full raw not readable** for the 27/26/28 flips, 20/56 repairs, and policy comparisons. The symbolic fallback is partial and preserves all old positive grades; it is not a comprehensive grader validation.

```verdict E-0005
pass: false
blocking:
  - "Base-answer imputation does not upper-bound corrected PHP final-answer accuracy or counterfactual corrected-hint performance."
  - "Reported baseline flips, artifact repairs, and PHP imputation increment are internally inconsistent on the stated common population."
nonblocking:
  - "Symbolic fallback is partial and preserves old positive grades."
  - "Unmatched stopping prevents hint-content attribution; nonsignificance does not establish a tie."
  - "Full raw not readable; exported examples support the extraction defect."
prereg_deviations:
  - "No pre-run registration."
  - "Post-hoc symbolic and NBS corrections, last-nonempty/zero fixes, seed-order sensitivity, and PHP outcome imputation."
licensed_claim: "Stored examples and scorer code establish symbolic-answer grading defects that contaminate apparent OR repairs, but corrected PHP accuracy and its advantage over ASC or one attempt remain unidentified."
```

**E-0006 — OR wrong-answer audit**

- **Nonblocking provenance issue.** The imported `prereg.md` is actually the earlier, withdrawn Codex **result**, including labels and conclusions ([prereg:6](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0006/prereg.md:6)). The prospective sample/category/30% screening rule is recoverable from [audit prompt:1](~/SJ/POSTECH/nlp/host/collab/prompts/audit_c05_orinterp_v2.md:1) and [decisions:44](~/SJ/POSTECH/nlp/host/collab/decisions.md:44). The import should cite those as protocol and identify Claude’s relabeling as the replacement measurement.
- **Raw checks passed.** All 40 unique Claude-labeled IDs match the frozen full export. Stored categories reproduce GOLD 15, GRADER 5, MODELLING 10, TWO-READINGS 8, ARITH-DATA 1, UNCLEAR 1; consequently the reported 20/40 defect labels and 8/40 two-reading labels reconcile ([Claude labels](~/SJ/POSTECH/nlp/host/collab/data/or_wrong40_claude_labels.jsonl)). I did not relabel cases or validate them by executing solutions.
- **Correctness and fairness.** The point-estimate screen gives DROP because 20%<30%; the interval extending above 30% does not contradict that operational rule. It does prevent claiming the population share is established below 30%. Model-comparator token matching is inapplicable. Gold access is necessary for this audit; claimed blindness to prior labels cannot be established from the label file alone.
- **Nonblocking scope:** the approximately 9% “model-attributable” rate treats every non-defect label—including UNCLEAR—as attributable and ignores labeling uncertainty. The sample is conditioned on old-grader errors, not all OR problems or method-disagreement cases ([results:6](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0006/results.md:6)). A defect prevalence does not quantify bias in paired method gains. The original 471-row sampling frame is not readable.

```verdict E-0006
pass: true
blocking: []
nonblocking:
  - "Imported preregistration contains withdrawn results rather than the actual prospective protocol."
  - "Blinding and the original sampling frame cannot be independently verified."
  - "The 9% attribution extrapolation and population-threshold interpretation exceed the labels."
prereg_deviations:
  - "Truncated initial export voided and replaced by full statements and code."
  - "Codex measurements withdrawn; Claude relabeled the same frozen sample."
licensed_claim: "Claude labeled 20 of the 40 frozen old-grader errors as benchmark/grader defects and eight as two-readings cases, so the registered point-estimate screen drops the proposal."
```

**E-0007 — TOREPLAY**

- **Conformance and correctness.** The three pre-run amendments materially narrowed HIT: reproduced control timeout, successful long-call termination after 60 seconds, submitted/last-number extraction, literal-gold exclusion, explicit decision precedence, and exploratory interpretation. Scoring implements these conditions and checks session-key completeness ([toreplay.py:123](~/SJ/POSTECH/nlp/poc/toreplay.py:123)). Harness failures are retained. Gold is used in evaluation/literal exclusion, not supplied to replayed code.
- **Nonblocking reconstruction limitations.** Context tracebacks are counted but execution continues; such rows can remain eligible. Submission extraction searches the accumulated submission file, not explicitly only the target call ([toreplay.py:69](~/SJ/POSTECH/nlp/poc/toreplay.py:69), [line 88](~/SJ/POSTECH/nlp/poc/toreplay.py:88)). These are limitations of the intended frozen-state counterfactual.
- **Fairness.** The control and long replay use the same stored chain and harness with different target limits. Randomness is unseeded, reconstructed state may differ, and resource contention is not matched evidence of causal budget effects. No new model sampling is involved.
- **Nonblocking overclaim:** “the never-solved residue is not a compute-budget problem” is not licensed by zero recoveries from this selected, partly reconstructed set ([results:6](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0007/results.md:6)). Sixteen chains were excluded; many others crashed, retained context errors, or exceeded 30 minutes. The operational DROP can stand without that causal exclusion.
- **Raw results:** **raw not readable** for 175 sessions, 84 eligible completions, and zero HITs. These counts cannot be independently verified.

```verdict E-0007
pass: true
blocking: []
nonblocking:
  - "Context failures remain eligible and submission extraction is not restricted explicitly to the target call."
  - "Unseeded execution and incomplete state reconstruction limit the counterfactual."
  - "Zero registered recoveries do not exclude compute-budget limitations generally."
  - "Raw not readable."
prereg_deviations:
  - "Three pre-run amendments narrowed the counterfactual, extraction, eligibility, literal exclusion, and rule precedence."
  - "Sixteen truncated chains were excluded as specified; context failures were reported rather than excluded."
licensed_claim: "The recorded replay protocol found no qualifying recovery and therefore met its DROP screen, without establishing that additional computation cannot help the broader Euler residue."
```

**E-0008 — MCOP**

- **Conformance and correctness.** The amended scorer checks population sizes/families, row uniqueness, paired membership, and unknown-token status; family bootstrap and explicit INCONCLUSIVE precedence match the rule ([mcop.py:87](~/SJ/POSTECH/nlp/poc/mcop.py:87)). Later SWI-specific imputation is conditional on SWI and does not alter OPER scoring.
- **Nonblocking — displayed cost figures impute zero despite the guard.** Before returning INCONCLUSIVE, the scorer converts unknown tokens/calls to zero in tables and utility bootstrap ([mcop.py:118](~/SJ/POSTECH/nlp/poc/mcop.py:118)). Thus HARD OWN’s reported cost/utility and the difference interval are conditional on zero-cost imputation, not fully measured quantities. The guard protects the final decision; the table needs explicit labeling.
- **Fairness.** OWN and OPER share selected problems, seed 21, harness, and per-session cap; realized tokens differ. Fresh OWN is the appropriate simple control for the added instruction. Stored 12-seed rates and judge baselines are context, not matched treatment comparators. Only format-parser feedback enters the session; correctness checking remains evaluation-side ([tir_submit_fmt.py:16](~/SJ/POSTECH/nlp/poc/tir_submit_fmt.py:16)).
- **Nonblocking scope and compliance.** The compliance proxy only detects three function definitions, not a correctly checked extension chain, and code logging truncates cells ([mcop.py:52](~/SJ/POSTECH/nlp/poc/mcop.py:52), [line 125](~/SJ/POSTECH/nlp/poc/mcop.py:125)). “Every-size-failing” means below 50% on each **stored sampled instance**, not failure at every possible size. The net-success gate remains unreachable by changing the single failed OWN outcome, so “not shown” is defensible alongside INCONCLUSIVE.
- **Raw results:** **raw not readable** for the full frozen panel and arms. The reported percentages/net differences are mutually consistent, but not row-verified.

```verdict E-0008
pass: true
blocking: []
nonblocking:
  - "Displayed cost and utility statistics use zero imputation for unknown usage despite the correct INCONCLUSIVE guard."
  - "Compliance detects function definitions, not valid chain execution, and uses truncated logs."
  - "Selected sampled-instance difficulty does not establish failure at every size."
  - "Raw not readable."
prereg_deviations:
  - "Pre-run amendment added completeness and unknown-cost guards plus numeric decision bounds."
  - "CONTROL tolerance changed from minus three percentage points to minus one instance."
  - "Budget changed to a 75-minute session-start deadline per lane with a three-GPU-hour allowance."
  - "One harness failure retained unknown cost; descriptive statistics nevertheless impute zero."
licensed_claim: "MCOP is formally inconclusive because one cost is unknown, while its recorded HARD accuracy outcomes cannot meet the registered three-net-success gate and therefore do not demonstrate benefit on the selected families."
```
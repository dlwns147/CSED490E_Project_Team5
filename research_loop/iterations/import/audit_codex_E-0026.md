**E-0026 passes; E-0001 passes as a calibration baseline with E-0026 replacing its OR row.** This does not rehabilitate E-0001’s original OR RECIPE-versus-PHP conclusion.

I performed read-only inspection. No models, experiments, graders, or scoring jobs were run; no files were changed.

**E-0026**

- **Prereg conformance — no blocking finding.** The runner implements seed 73, the stored seed-1 base, medium reasoning, S0, the registered hint, and at most two rounds. The primary contrasts and set-clustered bootstrap match the registration. All arms are paired on IDs with stored seeds 1/2/5. See [runner/scorer](~/SJ/POSTECH/nlp/poc/php_or_r.py:26) and [bootstrap](~/SJ/POSTECH/nlp/poc/tir_score.py:10).

- **Resume handling — nonblocking ambiguity.** [phr6b](~/SJ/POSTECH/nlp/host/gpu-server/phr6b.sh:5) retries optibench; [phr6c](~/SJ/POSTECH/nlp/host/gpu-server/phr6c.sh:5) retries optc, using the same runner and settings. Completed IDs are skipped. The record therefore describes one retry per missing problem, implemented through two launches because scoring stops at the first incomplete set. This is consistent with one completion-repair pass, although [“incomplete after one resume”](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/prereg.md:30) does not explicitly define that interpretation. There is no reported retry of an already retried problem or selection on accuracy. Actual execution, retry counts, and resource-budget compliance remain unverified: **raw not readable**.

- **Correctness — the earlier blocker is removed.** [or_reader.read](~/SJ/POSTECH/nlp/poc/or_reader.py:32) receives only answer text; gold enters only the correctness comparison. Correctness does not control hints, stopping, or answer selection. One attempt and ASC-2 use the same reader. PHP selects the last nonempty submitted prediction, otherwise its base. ASC-2 charges two attempts on agreement and three otherwise. The completeness guard rejects missing, extra, or duplicated PHP IDs before any comparison prints.

- **Remaining implementation limitations — nonblocking.** [Exceptions](~/SJ/POSTECH/nlp/poc/php_or_r.py:50) print a short error without a traceback or problem ID and discard partial work. Thus reported tokens/U charge retained sessions, but omit any work consumed by the three failed attempts before resumption. Baseline dictionaries overwrite duplicate IDs; the registered count is not enforced independently of current task membership. Symbolic parsing remains limited, with last-number fallback; fixing extraction does not validate benchmark gold. PHP scoring trusts saved correctness rather than regrading retained text.

- **Fairness.** The policies share problems and the initial attempt, with common extraction and grading. Subsequent seeds, sample counts, and realized tokens differ. This is a cost-accounted policy comparison, not a token- or sample-matched mechanism experiment. ASC-2 is the registered simple comparator.

- **Recorded-number consistency.** The readable summaries reconcile: 36 repairs minus 11 regressions gives 25 net successes, consistent with +0.96 points over 2,596; 2,489 one-round plus 107 two-round cases gives 2,703 rounds, matching 2,702 submitted plus one stop. The reported 2,150 base successes plus 25 gives PHP’s rounded 83.78%. These are checks of recorded arithmetic, **not row verification**. Stored rows are on gpu-server: **raw not readable**, so exact tokens, confidence intervals, completeness, and trace counts cannot be independently confirmed.

- **Claim scope — nonblocking corrections.** The preregistered “artifact mostly explains the gain” screen is not met: accuracy +0.96 exceeds +0.8 and its CI excludes zero. Utility improvement is not demonstrated. The old-versus-new difference cannot isolate grading effects because seeds, population, and hint trajectories changed. “Equals independent stop-at-agreement” and “worth the same” in the [result](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2797) should mean equal rounded accuracy and no detected difference, not established equivalence. Agreement traces support a descriptive stopping pattern, not a causal mechanism. The hint-match statistic is tolerance-based and can include a retained answer matching itself in a later hint; its generic implementation omits base-only fallback finals. The result appropriately disclaims causal copying.

```verdict E-0026
pass: true
blocking: []
nonblocking:
  - "Raw not readable: gpu-server rows/logs cannot independently verify counts, CIs, retry history, or resource-budget compliance."
  - "php_or_r.py:46-53 omits partial failed-attempt costs from reported tokens and utility after resume."
  - "php_or_r.py:67-75 overwrites baseline duplicates and does not independently enforce the registered population count."
  - "or_reader.py:21-39 has limited symbolic parsing; corrected extraction does not validate benchmark gold."
  - "php_or_r.py:84-86 measures tolerant answer matches, not causal copying, and omits base-only fallback finals."
  - "PREREG_DIFF.md:2797-2805 overstates equivalence; the accuracy artifact screen is not met, and old-versus-new differences do not isolate grading effects."
  - "php_or_r.py:8 retains stale seed-72 output documentation."
prereg_deviations:
  - "Three missing rows were completed through two set-specific resume launches; this is one retry per missing problem as reported, but the preregistration did not explicitly define one resume this way."
  - "Any work consumed by discarded failed attempts is absent from the registered all-stage token accounting."
licensed_claim: "For the reported 2596-problem OR panel under the fixed gold-independent reader, PHP improves accuracy over its stored base by 0.96 points but does not demonstrate a utility gain or a difference from ASC-2, with costs excluding discarded failed-attempt work."
```

**E-0001**

E-0026 supplies the missing valid **PHP calibration measurement**: the defective reader no longer constructs hints or determines agreement, and the reported replacement covers all 2,596 problems. The original five-row loss and defective OR result remain historical limitations; they are superseded for calibration, not retrospectively corrected.

E-0026 compares PHP with one attempt and ASC-2, **not RECIPE**. Therefore E-0001’s original OR “PHP-equivalent” contrast and three-family equivalence language remain unlicensed. The prior audit’s Euler and MathConstraint conclusions survive: neither registered contrast demonstrated RECIPE superiority over PHP. Their earlier integrity, unequal-budget, and inaccessible-raw qualifications remain.

For [CHARTER §4](~/SJ/POSTECH/nlp/host/rloop/CHARTER.md:40), **E-0001 together with E-0026 satisfies the computation calibration requirement** under that narrowed interpretation. E-0002 already has a recorded passing audit. This response supplies the substantive re-audit verdict; it does not update the audit JSON files required by the charter’s recorded gate.

```verdict E-0001
pass: true
blocking: []
nonblocking:
  - "Pass applies to calibration with E-0026 replacing the OR row, not to the original defective OR RECIPE-versus-PHP comparison."
  - "E-0026 does not test RECIPE; the old OR comparison and three-family equivalence claim remain unlicensed."
  - "Original scorers intersect available IDs and overwrite duplicates; failed sessions can be omitted."
  - "Policies are cost-accounted rather than token- or sample-matched; zero-containing intervals do not establish equivalence."
  - "Original OR/Euler ONE averages recipe candidates rather than denoting PHP's particular base; the original OR +0.79 is utility."
  - "Raw not readable for the relevant gpu-server panels; E-0026's retry-cost and verification qualifications carry forward."
prereg_deviations:
  - "Original OR comparison used 2591 rather than 2596 problems after five failed sessions."
  - "A separately preregistered repair, E-0026, replaces OR calibration with seed-73 fixed-reader PHP on the reported full panel and one-attempt/ASC-2 comparators, rather than reproducing the original RECIPE contrast."
licensed_claim: "E-0001 with E-0026's corrected OR replacement supplies the PHP computation calibration baseline for CHARTER section 4, while RECIPE superiority remains unshown on Euler and MathConstraint and its original OR comparison remains unvalidated."
```
**Pass for the narrow registered result; the record’s broader interpretations need qualification.** Read-only inspection only: I ran no experiments, scorers, or sanity routines.

The supplied pre-flight path does not exist; I read `host/collab/reviews/preflight_e0046_by_codex.md` and `host/collab/reviews/preflight_e0047_by_codex.md`.

1. **Conformance and correctness — no blocking finding.** The script hash matches the registered prefix. [gate_nc.py:37](~/SJ/POSTECH/nlp/poc/gate_nc.py:37) implements token-only buying, shorter-answer selection, first-attempt tie-breaking, and charging both attempts. Cross-fitting excludes test-cluster labels; paired bootstrap resamples problem clusters with the registered count and seed. PHP correctly uses each problem’s held-out threshold and the revised superiority/noninferiority rules. The E-0046 blockers are fixed.

2. **Reported decisions reconcile with the log.** [run.log:28](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0047/run.log:28) reports MathConstruct’s +1.87-point accuracy gain, positive lower limit +0.89, and +1.88k tokens; the reported efficiency 1.00 exceeds ALWAYS’s 0.40. Euler/OR collapse to ONE, and Euler’s PHP comparison correctly says “not shown.” These three headline comparisons match the record. **Raw not readable:** the named attempt/PHP files were not available locally, so this verifies record-to-log consistency, not row-level reproduction.

3. **Nonblocking validation and reporting gaps.** [gate_nc.py:149](~/SJ/POSTECH/nlp/poc/gate_nc.py:149) checks aggregate accuracy only, not exact outcomes and tokens; no executed sanity output was found. Explicit Pareto reporting is absent. Bootstrap intervals do not refit thresholds and are marginal. The family-wide token grid is registered transductive feature use. OR rotations follow seed-list positions `1→2→5`, rather than literal seed increments. No additional imputation, resumed-run change, or population change is evidenced.

4. **Nonblocking fairness limitations.** Arms share problems and cyclic seed assignments but deliberately spend different tokens/sample counts; this supports the registered trade-off comparison, not superiority at equal budgets. ASC-2 uses textual agreement for MathConstruct. [gate_nc.py:93](~/SJ/POSTECH/nlp/poc/gate_nc.py:93) silently overwrites duplicate PHP keys and uses an unchecked intersection, although the log reports all 170 problems. PHP and GATE differ in eligibility of non-submitted answers. Zero-token/error flags are ignored; `tau=0` skips zero-token first attempts. These are unresolved qualifications, not demonstrated corruptions. OR’s symbolic-reader exceptions silently fall back to numeric extraction; no resulting error is established. The gate/selector do not consult answer keys.

5. **Nonblocking claim-scope corrections in [PREREG_DIFF.md:2956](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2956):**
   - “Matches ASC-2’s accuracy” should say **similar point estimates, with an inconclusive accuracy difference**; the interval does not establish equivalence.
   - “Works only where shorter-is-right carries information” and “no label-free selector worth paying for” at lines 2965–2966 overgeneralize this particular gate, selector, grid, and utility.
   - The hindsight result at line 2967 is a **label-informed utility upper bound for this selector**, not demonstrated attainable no-check improvement or an accuracy bound.
   - “About half” the earlier recipe’s gain is descriptive across different seeds, not a controlled comparison.
   - MathConstruct’s registered efficiency win is not Pareto dominance over ONE: accuracy and cost both increase.

```verdict E-0047
pass: true
blocking: []
nonblocking:
  - "Raw not readable; headline values reconcile with run.log only."
  - "Bootstrap omits threshold refitting and provides marginal intervals; family-wide token grid is transductive."
  - "Sanity checks cover aggregate accuracy only; execution is not evidenced."
  - "PHP uniqueness/completeness, answer eligibility, and zero-token/error costs remain qualified."
  - "ASC-2 equivalence, selector-wide impossibility, mechanism, and attainable-hindsight claims exceed the evidence."
prereg_deviations:
  - "Explicit Pareto reporting is omitted."
  - "Registered exact sanity identities are checked only for aggregate accuracy; sanity-before-run is unverified."
  - "Seed s+1 means next sorted seed position, including OR 1→2→5."
licensed_claim: "On the stored 276-instance MathConstruct evaluation, the reported cross-fitted GATE-SHORT results satisfy the registered efficiency criterion versus ONE (+1.87 accuracy points for +1.88k tokens, with point-estimate efficiency above ALWAYS-SHORT), while Euler and OR select ONE and no advantage over Euler PHP is established."
```
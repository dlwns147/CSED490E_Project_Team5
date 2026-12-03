**Pass for the scoped C-0041 result; the “Reading” paragraph needs qualification.** This was read-only inspection: no measurements, jobs, or file changes.

The implementation follows the E-0035 lock: specified populations and seeds, all distinct ordered triples, ONE for K=2, ASC-2 for K=3, recorded-label/token utility, and 20,000 cluster-bootstrap resamples with tail probability 0.05/12. Tuple differences are paired before bootstrapping; MathConstruct variants are clustered by source. OR extraction is gold-independent and agreement uses the registered tolerance. The prior pre-flight blockers are resolved.

The known-answer record reports **186/200 joint coverage**, exceeding the registered 184 threshold; its full script hash matches `poc/headroom.py`. All six reported lower limits exceed 2.0 U. Spot-checks against readable summaries agree: Euler K=2 **7.14 [5.10, 9.27]**, OR K=3 **3.89 [3.02, 4.80]**, and MathConstruct K=3 **12.32 [8.72, 16.36]** appear consistently in `run.log`, `results.md`, and the ledger. **Raw not readable**; these are summary reconciliations, not independent row verification.

Nonblocking findings:

- **Oracle versus achievable improvement.** [PREREG_DIFF.md:2830](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2830) supports descriptive hindsight-oracle gaps over stored PHP of 3.79 and 8.43 U. It does not establish an implementable selector achieving them, resolve C-0025’s correctly evaluated scope, or establish headroom over the strongest comparator. PHP uses a separate recipe and seed; it is problem-paired, not attempt- or token-matched. The registered ONE/ASC comparisons share attempt streams and price differing consumption rather than equalizing it.
- **Unsupported mechanism and prerequisite claims.** [PREREG_DIFF.md:2831](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2831) correctly reports lower mean Euler ASC utility, but does not demonstrate that agreement is “often wrong” or isolate stopping as the cause. Line 2832 motivates identification research; it does not establish identification as the binding constraint or satisfy every prerequisite of C-0034/C-0035.
- **Unestablished direction of parser bias.** [PREREG_DIFF.md:2826](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2826) reports 43 graded-right rows with empty extracted text. This changes stopping and selection, but does not prove ASC utility is understated: changed continuation can improve or worsen utility.
- **Limited sensitivity visibility.** [headroom.py:166](~/SJ/POSTECH/nlp/poc/headroom.py:166) correctly reprices all flagged zero-token/error rows. Lines 173–176 downgrade changed decisions, so the unchanged MathConstruct verdicts support the recorded “flipped nothing” statement. Sensitivity estimates and intervals are not printed, preventing numerical reconciliation here.
- **Remaining validation limits.** Population checks enforce counts and seed completeness, not independently frozen identities ([headroom.py:97](~/SJ/POSTECH/nlp/poc/headroom.py:97)). Bootstrap coverage is nominal and approximate; passing the Monte Carlo calibration does not prove exact 95% coverage. Recorded labels and tokens retain grading and omitted-cost limitations. The previously stale C-0041 experiment reference is now corrected.

No deviation from the final E-0035 preregistration was identified. Replacements of E-0030/E-0032/E-0034 are explicitly documented.

```verdict E-0035
pass: true
blocking: []
nonblocking:
  - "PREREG_DIFF.md:2830: descriptive hindsight gaps over PHP do not establish achievable gains or resolve broader C-0025/C-0033 claims."
  - "PREREG_DIFF.md:2831-2832: aggregate utilities do not establish wrong-agreement frequency, a stopping mechanism, or identification as the binding constraint."
  - "PREREG_DIFF.md:2826: empty extracted text affects ASC, but the direction of utility bias is unestablished."
  - "headroom.py:173-176: sensitivity classifications are enforced, but sensitivity estimates and intervals are not retained in the supplied output."
  - "headroom.py:97-137: population identity is not independently checked against a frozen manifest."
  - "ka_result.json:3: 186/200 passes the registered calibration criterion; exact nominal coverage is not established."
  - "Raw not readable; numerical checks reconcile supplied summaries only, and inference remains restricted to recorded labels and tokens."
prereg_deviations: []
licensed_claim: "For the specified stored populations under recorded-label and recorded-token utility, all six registered prefix hindsight-oracle gaps over ONE at K=2 and ASC-2 at K=3 have nominal simultaneous bootstrap lower limits above 2.0 U, refuting scoped C-0041 without establishing achievable policy gains."
```
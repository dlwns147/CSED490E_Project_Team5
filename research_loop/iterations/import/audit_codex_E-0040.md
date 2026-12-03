**Pass for the scoped registered result; the “Reading” overstates what it establishes.** Read-only inspection only; no measurements or files changed. I located the preflights as `host/collab/reviews/preflight_e0039_by_codex.md` and `preflight_e0040_by_codex.md`.

- **Conformance:** Pairing, half-credit ties, equal problem weighting, signal directions, seed sets, MathConstruct source clustering, 20,000 bootstrap draws, and decision thresholds match registration. MathConstruct PROV is correctly omitted; retaining the 12-cell correction is conservative. The script SHA matches `ka_result.json`; both KA records report 200/200. E-0039’s direction/provenance fixes were documented before E-0040, not post-hoc amendments.
- **Correctness:** [discord.py:40](~/SJ/POSTECH/nlp/poc/discord.py:40) implements the estimator correctly. OR extraction is gold-independent; gold enters grading, not signal selection. No model prompts are generated. **Nonblocking:** loaders overwrite duplicate IDs, skip incomplete OR problems before asserting the total, and default missing calls/MathConstruct tokens to zero ([line 60](~/SJ/POSTECH/nlp/poc/discord.py:60)). Actual duplicates, omissions, imputation, or resumed-row effects cannot be checked here.
- **Validation limits — nonblocking:** KA tests three singleton-cluster synthetic cells, not the complete clustered analysis or extractors ([line 144](~/SJ/POSTECH/nlp/poc/discord.py:144)). PROV remains a retained-output numeric-matching proxy, with OR `NBS` always false. FIN/PROV are pooled associations, not visible/silent-stratum tests.
- **Baseline fairness:** K=2 selection and ONE share problems and attempt 1; selection pays both attempts and breaks ties toward attempt 1 ([line 134](~/SJ/POSTECH/nlp/poc/discord.py:134)). This conforms to the registered utility comparison, but is neither sample/token-matched nor evidence against every stronger selection policy.
- **Results:** **raw not readable**. `run.log` and `results.md` agree on MathConstruct TOK **0.661 [0.545, 0.770]**, OR CALL **0.521 [0.446, 0.594]**, and Euler TOK utility **−4.15 [−7.83, −0.49]**. Their reported decisions follow the registered rules; these are record reconciliations, not independent raw verification.
- **Claim scope — nonblocking:** [PREREG_DIFF.md:2850](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2850) should describe a **problem-weighted, tie-adjusted** rate, not simply “66% of pairs.” The [corrected “Reading”](~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md:2858) still treats a pooled point estimate as an upper bound and evidence of conditional profitability. Its formula requires additional sampling assumptions; the aggregate results establish neither mid-difficulty gains nor an inverted-U mechanism. “Every signal loses” is supported as a point-estimate statement; several utility intervals include zero. Rejection concerns recorded labels and the stated null assumptions, not validated correctness or a causal mechanism.

```verdict E-0040
pass: true
blocking: []
nonblocking:
  - "Raw not readable; headline figures reconcile across readable records only."
  - "Loader duplicate handling, incomplete-OR filtering, and missing-field defaults cannot be audited against stored rows."
  - "KA validates three singleton-cluster synthetic cells, not the complete production pipeline."
  - "PROV is a censored numeric-matching proxy; FIN/PROV do not test visible/silent strata."
  - "Reading overclaims conditional profitability, an accuracy upper bound, and an inverted-U mechanism; utility losses are point estimates."
  - "The MathConstruct result is problem-weighted, tie-adjusted, and restricted to recorded labels and observed discordance."
prereg_deviations:
  - "FIN/PROV are pooled descriptive estimates rather than the preregistration's literal 'visible stratum'; already flagged in preflight."
licensed_claim: "Under recorded labels and the registered null assumptions, shorter attempts discriminate correctness on MathConstruct problems with observed discordance (problem-weighted, tie-adjusted rate 0.661; simultaneous interval [0.545, 0.770]), rejecting scoped C-0044 there, while C-0044 remains imprecise on Euler and OR and C-0053 remains imprecise in all three families."
```
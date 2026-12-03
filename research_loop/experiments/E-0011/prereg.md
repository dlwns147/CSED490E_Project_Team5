# Preregistration — E-0011: OEIS-REF referenced-sequence names in the fresh-OEIS prompt

- Imported 2026-12-02 from `docs/prereg/PREREG_DIFF.md` lines [2649] (registered).
- Registration text copied verbatim from the record; it was written before the run (see its timestamp).

## Registration OEIS-REF — is part of the fresh-OEIS failure our prompt's omission? (written 2026-12-01 16:14 UTC, before any row; an environment fix measured as such, not a method)
55 / 309 fresh-OEIS names cite another A-number whose definition our prompt does not show (12 / 30 sampled never-right sequences were judged undetermined for that reason). Arms on all 55, same harness and seed 4: BASE (stored prompt) vs REF (+ one line per cited A-number with its OEIS name, fetched from oeis.org on 12-01, names only, no terms). **Rule:** complete 55, no unknown token use, REF − BASE ≥ +5 net fully-right sequences and accuracy lower bound > 0 → the omission is a measured part of the failures and later fresh-OEIS comparisons use REF; else not shown. Utility and tokens reported. poc/oeis_ref.py; GPU 6 = BASE, GPU 7 = REF; ≤ 0.5 GPU-h each.

*OEIS-REF amendment (2026-12-01 16:15 UTC, Codex pre-flight STOP → fixed, before any row):* score enforces exactly the 55 ids once per arm and finite token counts (else INCONCLUSIVE) and evaluates the rule in code; endpoint stated as the stored harness's ("fully right" = all available terms up to 20; A390109 has 11, A390585 13); called a prompt-information intervention, not pure omission repair (some cited names are themselves underspecified, e.g. A389908 / A056539); no target back-reference found among the cited names. Harness settings as the stored tir_oeisf runs (default 30-call cap, no TIR_ENV).

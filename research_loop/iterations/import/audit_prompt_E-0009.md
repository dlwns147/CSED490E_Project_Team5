# Import audit (Codex, read-only) — rloop adoption, 2026-12-02

You are the **auditor** of experiments that Claude (another model) designed, implemented and ran in this project before it adopted the ai-research-loop process. Claude alone runs code and experiments; you never produce measurements, labels or new results. You may read any file (code, records, raw rows, logs, reviews) and use read-only inspection commands (cat, grep, wc, head, python one-liners that only READ stored files) to spot-check that reported numbers match stored rows. Do not call any model, start any job or write any file.

Project root: ~/SJ/POSTECH/nlp. Each experiment is a folder `host/rloop/experiments/<E-id>/` with `prereg.md` (the registration as written before the run, or a note that none exists), `results.md` (result text as recorded) and `meta.json`. Code lives in `poc/*.py`, `host/collab/data/*.py`, `host/proof/**`; Codex pre-flight / post-hoc reviews in `host/collab/reviews/`; decisions in `host/collab/decisions.md`; raw rows mostly under `results/` and the paths the scripts name (some raw rows stay on the GPU host and are not readable — then say "raw not readable", which is nonblocking unless the claim depends on a number you cannot reconcile with anything readable).

For EACH experiment listed below, check:
1. **Prereg conformance** — was the reported decision made with the registered rule, population, seeds, arms and metric? List every deviation (post-hoc amendments, imputation, resumed runs, changed populations).
2. **Correctness** — scorer logic in the named script: pairing, completeness checks, clustering of the bootstrap, grading/extraction, silent exception swallowing, leakage of answer keys into prompts.
3. **Baseline fairness** — token- and sample-matched? same problems and seeds? Is the baseline the strongest simple one stated?
4. **Raw results** — spot-check 1–3 headline numbers against stored rows where readable.
5. **Claim scope** — what is the strongest statement the evidence licenses (one sentence)? Flag any record sentence that overclaims (mechanism from correlation, population claims from a selected subset, "shown" from an underpowered contrast).

Classify each finding `blocking` (the headline result cannot be trusted as recorded) or `nonblocking`. Be concrete: file, line, why. Zero blocking findings is a valid outcome.

After each experiment's discussion, emit exactly one block with the experiment id in the fence tag:
```verdict E-0000
pass: true            # false if any blocking finding
blocking: []
nonblocking: []
prereg_deviations: []
licensed_claim: "one sentence"
```
Experiments in this batch:
- E-0009: SWI small-witness induction + SWI-R replication
- E-0010: CPS-ORACLE CP-SAT oracle on hard MathConstruct families
- E-0011: OEIS-REF referenced-sequence names in the fresh-OEIS prompt
- E-0012: THEORY-ZIBB / THEORY-DIST finite-budget failure models
- E-0013: ADOPT-FIT hint-adoption mixture model
- E-0014: HINT-DIST wrong-hint closeness
- E-0015: LOSSY-HINT and P-PHP (cycle 15)
- E-0016: P-PHP-R prospective replication

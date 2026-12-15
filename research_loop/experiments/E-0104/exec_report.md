# E-0104 execution report — T08 P0: preparation and dry run for the reader-validity check

**Summary.** E-0104 checks whether E-0102's stored answer parsing (Qwen3-4B on MathConstruct) can be replayed exactly. It also prepares two "public-schema" readers, which take answer type and nesting depth from the problem's public formatting text instead of from the original problem's reference solution. Every preregistered gate and known-answer test passes on the final freeze (v4): the replay reproduces all 80 stored calibration rows, and the readers agree with the reference reader on all 80 of them.

The preregistered "all fields explicit match" outcome did not occur. On the 64-instance panel:
- the nesting depth matches on 61 instances; 1 instance has a depth-0 string reference and 2 have no uniform depth;
- the parser-mode type matches on 48, conflicts on 7 and is unspecified on 9.

So P1 (E-0105) runs in full, by stratum. Codex's pre-flight passed on the third round, after two rounds of repairs (listed under deviations). No GPU was used, and no correctness label was loaded.

## Question
Can E-0102's parser and reward functions be replayed import-safely and exactly on its 80 stored calibration rows, and do the two public-schema readers pass fixture contracts frozen in advance? For how many of the 64 panel instances do the public type and depth fields match, conflict with, or leave unspecified the reference shape?

## What was run
Everything ran from `host/rloop` through `python -m rloop job --exp E-0104 -- srun -p cpu-max16,cpu-max10,cpu-max24 -q nogpu --gres=none -c 4 --mem=16G ~/venvs/bfcl/bin/python experiments/E-0104/code/t08_p0.py <stage>`, with `<stage>` as follows:
- **`freeze`** writes `results/fixtures.json` (all expected outputs), `contract_s_rules.json` (the ordered rule table mapping formatting phrases to depth and type), `primitive_type_mapping.json`, `validator_rules.txt` and `manifest_public.json` (64 instances, each with a verbatim quote and example). It then stores their sha256 in `frozen_hashes.json`, together with the hashes of the script, its dependencies (the E-0102 analysis and grading code, run_compute, llm.py, the benchmark's parsing.py, utils.py and problem.py, instances_g.jsonl, graded.jsonl and the manifest) and the extracted segments. While the manifest is written, any access to `config.original_solution` raises an error.
- **`run`** first asserts all of those hashes. It then performs these steps in order:
  1. AST-extracts `midrank`, `shortness`, `decomp`, `zkey`, `majority`, `_j` and `fixtures` from `poc/e0102_analysis.py`, and the parse branch plus the failure_kind/F assignments from `poc/e0102_grade.py`, into `code/t08_pure.py`. Neither module is imported.
  2. Runs the original `e0102_analysis.py <scratch> fixtures` in an empty scratch directory and compares its output with the isolated copy.
  3. Imports `run_compute` in a scratch working directory under a file-write audit hook.
  4. Loads only whitelisted fields from E-0102's graded rows; `correct` and `detail` are asserted absent.
  5. Checks gate (a) and gate (b), then known-answer tests 2–9.
  6. Applies the three readers to the 80 calibration rows.
  7. Only after that, computes the reference shapes under contract B and builds the strata table.
- **Environment.** Slurm CPU node, Python 3.11.13, sympy 1.14.0, numpy 1.26.4 (venv `bfcl`; it is the only local environment that has `openai`, which `run_compute` imports). `instances_g.jsonl` (sha256 af7bae83…, the E-0102 instance parameters) was copied from gpu-server into `nlp_data/construct/`. Gate (a) shows the copy reproduces E-0102's stored parses.

## Results (final freeze v4)
| Check | Prediction | Observed |
|---|---|---|
| Gate (a): replayed parsed, canonical, failure_kind, F vs stored | 80/80 | 80/80 (includes the 8 stored parse failures) |
| Gate (b): S, R, Z and majority from replayed vs stored fields | 10/10 instances | 10/10 |
| Original fixtures mode = isolated extraction | equal | equal; original all_pass true |
| Import write audit (run_compute + 276 instances built) | no writes | 0 writes, scratch directory empty |
| KAT2: contract B (7 fixtures), contract S (5), contract equality (4), wrapping rule read from source | pass | pass |
| KAT3: integer-set original raises; coerce at depth 1, type int → [1,2,3]; depth-0 str reference concatenates to "123" | pass | pass |
| KAT4: manifest equal to the reference shape → coerce = ref (every non-set, defined reference type, Fraction included) | 0 mismatches | 0 of 678 comparisons |
| KAT5: validator fixtures (exact, one below, two below, deeper, mixed, unspecified, empty, exceptions) | pass | 10/10 |
| KAT6: 10,000 synthetic panels, identities for T_F, T_R, W_R, T_M | error < 1e-12; [L,H] holds every completion | max error 6.9e-17; 0 containment failures |
| KAT7: labels permuted → coefficients, modal memberships, partitions unchanged | 0 changes | 0 |
| KAT8: majority categories (5 cases) and partition relations (6 cases) | pass | pass |
| KAT9: every F = 1 row has Z = stop/closed/parsed/none under each reader | pass | pass |
| Primary contrast identically zero (all fields an explicit match) | if true: zero | **false** (see strata) |

**Strata (64 instances; `results/strata.json`).**

| Field | Explicit match | Explicit conflict | Unspecified | Other |
|---|---|---|---|---|
| Depth | 61 | 0 | 2 | 1 depth-0 str/None |
| Parser-mode type | 48 | 7 | 9 | — |

- **Depth.** The two unspecified instances are konhauser-2016-1 g4 and g5: public text gives heterogeneous lists and the reference depth is undefined (mixed). The depth-0 str/None instance is usamts-1998-4-1 g4, whose reference is the string type while the public text says integer. There are no integer-set originals and no reference-undefined (IndexError) depths.
- **Type conflicts (7).** The public text says int where the reference says float (swiss-2024-3 g4, croatian-2022-1 g5 and g6, emc-2023-2 g6), Fraction (usamo-2006-4 g4 and g6) or str (usamts-1998-4-1 g4).
- **Unspecified types (9).** These are mostly fractions, which the preregistered int/float/str/None range cannot express. The separate `semantic_type` field records them as Fraction.

**Calibration rows (80; `results/calib_readers.jsonl`).**
- Parse-status disagreements with the reference reader: 0 for coerce and 0 for valid (26 rows parse under each reader).
- Canonical disagreements among rows parsed by both readers: 0.
- Majority categories: identical on 10/10 instances; partition relation identical with no domain change.

## Deviations from the prereg
1. **Freeze run several times.** All repeats came before any reference shape or panel disagreement was computed.
   - v1→v2: the type example was taken from the placeholder `\boxed{...}`; it is now the first `\boxed` with real content.
   - v2→v3 (Codex pre-flight 1, pass false; PF01–PF08):
     - the script hash is enforced;
     - a semantic_type and provenance field is added beside the preregistered parser-mode type;
     - KAT4 now covers every reference type;
     - a partition relation on the common parsed domain (merges only / splits only / crossing, plus a domain-change flag) is added, with fixtures;
     - strata get independent status fields;
     - KAT6 covers T_F and T_M;
     - KAT7 permutes the labels;
     - the gates include original-fixture success and exact 80-row coverage, KAT9 is exact, and the script exits nonzero on any gate failure;
     - the example grammar accepts signed decimals.
   - v3→v4 (pre-flight 2, pass false, PF01 major): dependency and segment hashes are frozen and asserted; the KAT7 partition comparison and the provenance labels were repaired. Pre-flight 3 passed.

   Earlier artifacts are kept in `results/freeze_v2_preflight1/` and `results/freeze_v3_preflight2/`. The Codex reviews are in `results/preflight_codex.raw.md`, `preflight2_codex.raw.md` and `preflight3_codex.raw.md`.
2. **Minor test weaknesses left open** (pre-flight 3). The segment-hash assertion runs right after extraction rather than before `exec` of the extracted definitions; the source-file hashes are asserted before it. The KAT7 partition comparison uses unchanged canonical inputs, which is still tautological.
3. **For P1, from the pre-flight.** C-0155's "parse disagreement" event is to be frozen as `parsed_ref != parsed_coerce`, with canonical disagreements among rows parsed by both readers reported beside it.
4. **Interpreter.** The `bfcl` venv was used instead of the gpu-server container. Gate (a) shows identical parse outputs.
5. **Failed early runs** (rc 1; recorded in `results/jobs.jsonl`): a missing `openai` module, the missing local `instances_g.jsonl`, and an indentation bug in the extraction. None of them produced results.

## Files
`code/t08_p0.py`, `code/t08_pure.py`; `results/p0_log.json` (every gate and KAT), `strata.json`, `manifest_public.json`, `calib_readers.jsonl`, `frozen_hashes.json`, `metrics.json`, `jobs.jsonl`. No figures: a preparation run.

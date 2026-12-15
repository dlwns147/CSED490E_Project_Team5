status: running

All 7 tasks have run end to end and `results/metrics.json` / `per_unit.jsonl` are final. One detached CPU job is still
running: sanity test (0), the backward-compatibility check over every stored v2 statement
(`sanity0_backcompat`, log `results/jobs/20261205-172533_070c45_sanity0_backcompa.log`). Its first attempt failed on an
import and was rerun under the same name. `code/finalize.sh` folds its result (`results/sanity0.json`) into
`results/summary.json` under `sanity`.

## Results (facts)
| task | closed | class | search, teammate budget | search, larger budget | Lean (independent plan) | plan nodes | scorer probes |
|---|---|---|---|---|---|---|---|
| empty_matching | yes | search-only | FOUND (110 attempts) | FOUND | ACCEPTED, 8.1 s | 5 | 3/3 pass |
| matching_subset | yes | search-only | FOUND (906) | FOUND | ACCEPTED, 7.6 s | 7 | 3/3 |
| cover_monotone | yes | plan-assisted | BUDGET_EXHAUSTED (attempts 5000) | BUDGET_EXHAUSTED (4000 facts, round 6) | ACCEPTED, 7.5 s | 9 | 3/3 |
| equality_certificate | yes | plan-assisted | BUDGET_EXHAUSTED (128 facts) | FOUND, Lean ACCEPTED | ACCEPTED, 7.3 s | 8 | 3/3 |
| disjoint_matching_union | yes | search-only | FOUND (1120) | FOUND | ACCEPTED, 9.4 s | 10 | 3/3 |
| konig_single_edge | yes | plan-assisted | BUDGET_EXHAUSTED (128 facts) | FOUND, Lean ACCEPTED | ACCEPTED, 7.5 s | 13 | 3/3 |
| konig_general | no | — | BUDGET_EXHAUSTED (128 facts) | SATURATED (no new conclusions, round 9) | no eligible plan in the frozen library | — | 3/3 |

- **tasks_closed = 6 / 7** (ours); V2 = 0 / 7, because the teammate's parser rejects every v3 reference ("Only integer
  schema_version 1 is supported"). search_only_closed = 3 (teammate budget). With the registered larger budget, 5.
  plan_assisted_closed = 6. scorer_valid = 7 / 7.
- Each closure passed all of the following. The ProofAudit kernel replay accepted it, with axioms ⊆ {propext, Quot.sound,
  Classical.choice}. Lean checked `Exported ↔ Intended.<task>` by `Iff.rfl`. Lean checked
  `Intended.<task> := @candidate`, using the audited theorem itself. Every search-found plan that was exported also passed
  Lean and the bridge.
- Failure attribution:
  - cover_monotone, equality_certificate and konig_single_edge: failure under the teammate budget is attributed to
    search. Their independent certificate passes the downstream path.
  - konig_general: not attributable to search. The library has no lemma chain for it (no augmenting-path, Hall or
    induction rule), and under the larger budget the search saturated.
- Translator gate: 6 tasks are eligible. Excluded: konig_general, which failed the closure gate; its scorer probes pass.
- Per-task detail is in `results/summary.json`. Full records, including search statistics, Lean step times and probe
  grades, are in `results/e2e/<task>.json`.

## What was run (all `--profile cpu`, 0 GPU, 0 model tokens)
`setup_lean` built Basic.olean from the unedited teammate source. `check_intended` froze and elaborated the intended
propositions. `smoke` ran 2 tasks, and `rloop smoke E-0218` printed OK. `sanity123` ran sanity tests 1–3. `full` ran
`code/full.sh` on all 7 tasks in about 2 minutes, in the foreground. `sanity0_backcompat` is detached.

The order was:
1. Intended propositions frozen: `results/intended_props.lean`, sha256 c8f3f7f9…; second reader in `results/second_reader.md`.
2. Backend frozen: rule library, search order, budgets and plan eligibility, in `results/frozen_backend.json`.
3. Lean scoring.

## Sanity tests
- (1) All 11 teammate reference proofs are ACCEPTED by our Lean gate, using the tasks.json declarations.
- (2) All 11 planted false statements are refuted by `fl3.veto`, one per new construct. None of the 7 references is
  refuted.
- (3) ProofAudit rejects a `sorry` proof ("Disallowed axiom dependency: sorryAx") and a custom-axiom proof. The bridge
  rejects a correct empty_matching proof checked against `Intended.matching_subset`.
- (0) Pending: job `sanity0_backcompat`.

## Deviations (each: registered → ran; effect on win / kill rows)
1. **Library and search were designed with the 7 tasks in view.** There was no separate development set. The executor
   (an LLM) also wrote the plans. One search-only diagnostic pass ran on the 7 references, with no Lean. It led to two
   search changes before the freeze:
   - new set terms must be statement subterms, introduced term nodes, or endpoint images of these;
   - `add_empty` binds atomic equalities only.

   The v3 rules are stated generally, e.g. `cover_left_image`, `maximum_intro`, `minimum_intro`, `forall_elim`,
   `filter_mono`. Their selection was still informed by the tasks. The win row counts plan-assisted closures, so this
   bears on how the WIN is read. It does not change the count under the registered rules.
2. Registered larger budget: the prereg did not set its value. It was set before scoring and frozen: 200k attempts,
   4000 facts, 40 rounds, 300 s. The plan bound stays at the teammate's 128 nodes. `tasks_closed` uses search under the
   teammate budget or a plan. The larger budget is reported separately (5). No effect on the rows.
3. The Lean gate has no bubblewrap sandbox, because bwrap is not installed. The ProofAudit program is the same, and so
   are the compile and audit steps. Mathlib rev 9837ca9 and Lean 4.15.0 are the same as the teammate's, reused
   read-only from `nlp_data/mf2f`. No effect.
4. Changes to the v3 grader (`fl3`) relative to E-0171:
   - v3 pairs get no ambient-drop step;
   - 3x3 sampling uses 400 assignments for quantified statements and 50k otherwise; E-0171 used 200k.

   v1/v2 pairs go to E-0171's `grading.grade`, unchanged. This affects only the scorer-probe column, which is 7/7.
5. In `per_unit.jsonl`, each unit's value for a count metric is 7 × its 0/1 indicator, which is kept as `indicator`. The
   engine averages units, so the mean equals the registered count; `metrics.json` holds the plain counts. The rows are
   unchanged: the win row reads 6, the kill row 6.

## Code and files
- In `code/`:
  - `v3.py`: language, compiler, rule library, search, plan check and Lean export. v1/v2 input goes to the teammate's
    parser unchanged.
  - `fl3.py`: evaluator, veto and grader.
  - `statements_v3.py`: references, probes and planted falses.
  - `plans_v3.py`: independent certificates.
  - `leancheck.py`: the Lean gate and bridge.
  - Runners and scripts: `run_e2e.py`, `aggregate.py`, `finalize.sh`, `sanity0_backcompat.py`, `sanity123.py`, and the
    shell runners.
- Assets: `~/SJ/POSTECH/nlp_data/rloop_raw/E-0218/` holds the Lean env, search plans and per-run Lean
  sources (`lean_runs/`), 0.4 MB.
- No files outside `experiments/E-0218/` were changed. The teammate tree, E-0171 and E-0217 were only read.

status: blocked

# E-0219 executor report — STAGE 2 (below) and STAGE 1 (build + freeze on development lemmas only)

## STAGE 2 (panel formalization, then arms)
**Result: 5 of 16 panel lemmas are statable in frozen v3 (H05, H06, H07, H09, H14). The prereg needs >= 10, so this is
HOLD. No arm was run and no GPU was used in stage 2.**

- [x] `code/freeze219.py --check` → FROZEN_OK at the start, before the check job and after it. No stage-1 artifact changed.
- [x] Sealed panel copied to `inputs/panel_english.md`. Its sha256 002b2400922b31e294a7deea29b7e426a328ddba884471acf724626f9f546489
  equals the prereg value.
- [x] All 16 lemmas classified (`results/panel/statability.json`). The 5 statable ones are formalized as a v3 reference
  plus 3 scorer probes (`results/panel/units_statable.json`) and a frozen intended proposition
  (`results/panel/intended_panel.lean`, sha256 9327d4119f815c18ba7b8bb6bad9c4cf6d2011e6aa4519f7c13e9c985538b0b3, also in
  `intended_panel.sha256`).
- [x] Check job `E-0219-panel-check` (CPU, slurm:1732831, n28, rc 0, 8 s). It built `E219.IntendedPanel` via
  `build_panel_lean.sh` (PANEL_INTENDED_OK). It then compiled, for each statable lemma,
  `theorem : (exported v3 prop) ↔ Intended.<unit> := Iff.rfl`, with no proof (`results/panel/bridge/*.lean|.log`).
  Last, it ran the scorer probes through E-0218 `fl3.grade`, the countermodel veto and sanity (0) on the panel names
  (`results/panel/checks.json`).
- [ ] Arms: not run, because fewer than 10 lemmas are statable. The prereg sets HOLD in that case.

### Statability (statable = frozen v3 states the English lemma with an export that is definitionally, by the frozen Iff.rfl bridge, the faithful intended proposition)
In frozen v3, a set expression is one of: a name, empty, a union, image(side, edge set) or a single edge {(l,r)}. The
atoms are matching, cover, subset, disjoint, maximum, minimum_cover, konig and card sums (le / eq / ge). v3 also has
conjunctions and one top-level forall / exists over edge / left / right sets. It has no negation, no difference /
intersection / filter, no neighbourhood, no degree and no paths. nu(E) is written as |M| with IsMaximum E M, and tau(E)
as |CL|+|CR| with IsMinimumCover E CL CR. This follows E-0218's intended propositions. A maximum always exists in a
finite graph.

| id | lemma | statable | reason |
|---|---|---|---|
| H01 | hall | no | needs N(S), the right neighbourhood of a left set S (a filter of E by left endpoint, then an image); v3 has no filter / neighbourhood expression. The cover-form condition (every cover (DL,DR) of E has |L_E| <= |DL|+|DR|, as in the frozen Hall rule) is equivalent only by a proof, not by Iff.rfl. |
| H02 | deficiency | no | needs N(S) and the maximum of |S| - |N(S)| over S (neighbourhood and natural subtraction); neither exists in v3. |
| H03 | augmenting_step | no | needs the M-augmenting-path notion (alternating path whose end vertices are unmatched) and symmetric difference M xor P; v3 has no path, difference or unmatched-vertex expression. |
| H04 | berge | no | needs 'no M-augmenting path in E' (paths and negation); v3 has neither. |
| H05 | cover_union | yes | states as its v3 reference (units_statable.json) |
| H06 | edge_monotone | yes | states as its v3 reference (units_statable.json) |
| H07 | add_edge_nu | yes | states as its v3 reference (units_statable.json) |
| H08 | remove_left_vertex | no | needs 'E restricted to left vertices other than v' (a filter / set difference by a vertex); v3 has no filter or difference, and a vertex-free reformulation (a split E = E1 u E2 with |L_{E2}| <= 1) is a different (more general) statement, not definitionally the lemma. |
| H09 | add_edge_tau | yes | states as its v3 reference (units_statable.json) |
| H10 | tight_pair | no | the conclusion 'endpoint of EXACTLY one edge of M' needs uniqueness (or a degree count); v3 can state only 'at least one' (CL subset of L_M, CR subset of R_M). Uniqueness follows from M being a matching, but only by a proof: the v3 export is not definitionally the English conclusion. |
| H11 | neighbourhood_monotone | no | the statement is about N(S) and N(T); v3 has no neighbourhood expression. |
| H12 | regular | no | needs vertex degrees (every vertex of E has degree d); v3 has no degree or per-vertex count. |
| H13 | maximal_matching | no | 'no edge of E can be added to M keeping it a matching' needs negation (or a forall over single edges); v3 has no negation and binds only sets. Equivalent forms (M's endpoints cover E; or every F with M u F a matching has F subset of M) need a proof to match the English. |
| H14 | disjoint_union_nu | yes | states as its v3 reference (units_statable.json) |
| H15 | two_matchings | no | needs symmetric difference M1 xor M2 and per-vertex degree (at most two incident edges); v3 has neither. |
| H16 | cover_complement | no | the conclusion is the negated form of the cover hypothesis (no edge with left end outside CL and right end outside CR); v3 has no negation / complement, and the only v3 goal (the cover atom itself) is rejected because it equals the assumption. |

**Robustness of the count (fact about the formalization only):** a looser reading would also accept 4 lemmas whose v3
form is equivalent only by a proof: H01 with the cover-form Hall condition, H10 with "at least one" in place of
"exactly one", H13 with M's endpoints covering E, and H08 as the more general split form. That gives at most 9 of 16,
which is still < 10.

### The 5 statable lemmas: checks (all passed)
| unit | Iff.rfl bridge type | faithful probe | edit 1 | edit 2 | countermodel veto (2x2 exhaustive, 3x3 sampled) |
|---|---|---|---|---|---|
| H05_cover_union | OK | faithful_smallmodel | second_cover_dropped: unfaithful | right_union_lost: unfaithful | none |
| H06_edge_monotone | OK | faithful_smallmodel | subset_reversed: unfaithful | inequality_reversed: unfaithful | none |
| H07_add_edge_nu | OK (`+ 1` is definitionally `+ ({(l,r)}).card`) | faithful_smallmodel | plus_one_dropped: unfaithful | inequality_reversed: unfaithful | none |
| H09_add_edge_tau | OK | faithful_smallmodel | plus_one_dropped: unfaithful | inequality_reversed: unfaithful | none |
| H14_disjoint_union_nu | OK | faithful_smallmodel | right_disjointness_dropped: unfaithful | second_summand_dropped: unfaithful | none |

Sanity (0) on the panel: the frozen library text (rule docs + Lib.lean) mentions no panel unit id and no panel constant
longer than 2 letters (CL1, CL2, CR1, CR2, Esub, Msub). Hits: none.

### Stage-2 files (all inside experiments/E-0219/)
- `inputs/panel_english.md` (copy of the sealed panel)
- `code/stage2_formalize/panel219.py` (statements, probes, intended propositions, reasons; `write` / `check`),
  `panel_check.sh`, `panel_check.sbatch`. freeze219 allows new code only under `code/stage2_formalize/`; top-level
  `code/` is unchanged.
- `results/panel/`: statability.json, units_statable.json, intended_panel.lean, intended_panel.sha256, bridge/,
  checks.json; `results/jobs/E-0219-panel-check.log`; `jobs.jsonl` row `E-0219-panel-check`.
- The units file is named `units_statable.json`, not `units.json`. `finalize.sh` / `stage2_cpu.sh` key on
  `results/panel/units.json`, so the panel does not count as launched. If the PI decides to run the 5 anyway, renaming
  the file is the only change needed (the frozen code reads `bridge_module`, `units[].unit/statement/intended`).
- Outside the project root: `build_panel_lean.sh` (frozen) wrote `E219/IntendedPanel.lean` and its `.olean` into the
  asset folder ~/SJ/POSTECH/nlp_data/rloop_raw/E-0219/lean/.
- `results/per_unit.jsonl` / `results/metrics.json` still hold the stage-1 SMOKE scoring (development units, not decision
  data). No panel scores exist.

GPU use, stage 2: 0 GPU-h (budget left about 2.7 GPU-h, unchanged).

Stage 1 per prereg: build and freeze the rule library (generic rules, Hall rule with its own Lean proof), plan prompts,
plan checker / exporter and every arm's harness on development lemmas (E-0218's tasks; konig_general = development);
sanity (0)-(3); `results/frozen_stage1.json`; then stop. Stage 2 (panel formalization + arms) is launched by the PI.

## Milestones
- [x] code written; Lean base built (jobs `setup_lean`, `setup_lean_v2`, cpu)
- [x] sanity (0)(1)(2) + library Lean self-test passed (job `sanity_full`; rerun `sanity_full_v2` after the SEARCH change)
- [x] smoke (3) generations: dev units cover_monotone + konig_general through every arm (GPU jobs `smoke_gen`
  slurm:1732732 rc 0, 0.164 GPU-h; `smoke_long` slurm:1732799 rc 0, 0.088 GPU-h; gpu48). No arm missing.
- [x] smoke scored through the production scorer (CPU job `E-0219-smoke-score2`, slurm:1732815, n28, rc 0, 11 s;
  `code/smoke_score2.sbatch` → `smoke_cpu.sh score2`) and `python scripts/score.py experiments/E-0219` shows both
  win / kill rows with values (output: `results/smoke/score_smoke.json`)
- [x] `results/frozen_stage1.json` written (sha256 2ffdb8d9b531826bbb75b44e681749eca9a15ea544174582d95c5d532b463313);
  `code/freeze219.py --check` → FROZEN_OK

STAGE 1 frozen; waiting for the PI's stage 2

## Smoke result (DEVELOPMENT units cover_monotone, konig_general; not decision data)
SEARCH (both libraries) = BUDGET_EXHAUSTED on both units, so every model arm ran.

| arm | closed (2 units) | mean charged tokens / unit | per-draw outcome |
|---|---|---|---|
| SEARCH | 0/2 | 0 | budget exhausted ×2 |
| OURS | 1/2 (cover_monotone, draw 0) | 29856 | konig_general: 3 plan_rejected ("Expected 1-128 nodes"), 1 length-truncated (no JSON) |
| OURS-NOHALL | 1/2 (cover_monotone, draw 0) | 13199 | konig_general: 4 plan_rejected (3 forward reference, 1 empty) |
| PLAN-QWEN | 0/2 | 36321.5 | 8/8 plan_rejected (wrong final fact, wrong params, forward refs) |
| DIRECT-LEAN | 1/2 (cover_monotone, draw 0) | 19150 | konig_general: 1 no `by` body, 2 ELABORATION_FAILED, 1 PARSE_REJECTED |
| LONG-LEAN-1 (cap 27400) | 1/2 (cover_monotone) | 16708.5 | konig_general: finish=length at 27400 completion tokens, no proof body |

Rows from `scripts/score.py` (2 dev units; units_short gain/ours = 2 < 10, verdict field "hold"; lock_ok true):
- win  gain ≥ 0.30 : value 0.0, not met, ci95 [-0.5, 0.5]
- kill gain < 0.05 : value 0.0, met, ci95 [-0.5, 0.5]
- plan_gain 0.5 (ci [0, 1]); hall_dependence 0.0. Hull at OURS' 29856 tokens = 0.5 (DIRECT-LEAN reaches 0.5 at k=1).

Finish reasons: oss main 21 stop / 3 length; qwen 8 stop; long 1 stop / 1 length. Retries: 0 recorded in the scored
draws. Scored draws: 25 (stop at first closure per arm/unit), 4 closed.

## GPU use (budget 3 GPU-h)
smoke_gen 0.164 + smoke_long 0.088 = 0.252 GPU-h (RTX 6000 Ada, n67). CPU jobs: setup_lean ×2, sanity ×4, smoke search ×2,
score1, score2.

## Frozen stage-1 artifacts (`results/frozen_stage1.json`: 40 file hashes + settings)
- Rule library + checker / exporter / search: `code/lib219.py`, E-0218 `v3.py`, `statements_v3.py`, `plans_v3.py`;
  library listing sha256 b6549546…f377c; variants full (51 rules) / nohall (50), search order and budget.
- Lean lib / gate: `code/lean/Lib.lean`, built `MatchingProofs/Lib.lean`, `Basic.lean`, `ProofAudit219.lean`,
  `E219/IntendedDev.lean` (under nlp_data/rloop_raw/E-0219/lean/src), `code/leancheck219.py`, E-0218 `leancheck.py`.
- Prompts / arm harnesses: `code/arms219.py` (settings of all 5 model arms), `gen219.py`, `lane219.sh`, `pipe219.py`,
  `finalize.sh`, `stage2_cpu.sh`, `build_panel_lean.sh`, `code/teammate/*`, teammate scripts (E-0217 copy). Prompt-text
  sha256 on a probe unit per arm recorded (DIRECT-LEAN and LONG-LEAN-1 share the same prompt text; they differ in effort
  and cap).
- Not hashed: `code/freeze219.py` itself and `code/smoke_score2.sbatch` (smoke launcher only).

## Files changed outside experiments/E-0219/
None in this continuation. (Raw generations, Lean sources and scored draws are under
~/SJ/POSTECH/nlp_data/rloop_raw/E-0219/, the asset folder.)

## What was built (all in `code/`)
- `lean/Lib.lean` → trusted module `MatchingProofs.Lib` (imports teammate Basic + `Mathlib.Combinatorics.Hall.Finite`):
  `hall_left/right` (Mathlib's `Finset.all_card_le_biUnion_card_iff_existsInjective'` wrapped for an edge set and a vertex
  set) and `hall_cover_left/right` (cover form, below). `#print axioms`: only propext, Classical.choice, Quot.sound
  (`results/lib_axioms.txt`).
- `lib219.py`: frozen library = E-0218 v3 library (imported unchanged) + 15 generic rules: image_term, union_term,
  and_left, and_right, exists_elim (witnesses `<id>_wK`), le_antisymm, subset_card, image_card_le, union_card_le,
  disjoint_union_card, subset_union_left/right, cover_split, linarith (checker verifies the claim follows from ≤4 premises
  with integer weights; Lean `omega`), hall. Variants `full` (51 rules) / `nohall` (50). Plan checker, two-phase SEARCH,
  Lean export.
- `leancheck219.py`: E-0218 gate with base `MatchingProofs.Lib` and `ProofAudit219.lean` (teammate ProofAudit with
  `MatchingProofs.Basic` → `MatchingProofs.Lib`, 3 lines; diff in the setup log) + intended-proposition bridge.
- `arms219.py` (prompts, settings, extraction), `gen219.py` (vLLM client, retries ≤4 with backoff, recorded),
  `lane219.sh` (GPU lane), `pipe219.py` (search / prompts / score / cap / aggregate with per-resample hull),
  `sanity219.py`, `smoke_cpu.sh`, `stage2_cpu.sh`, `build_panel_lean.sh`, `finalize.sh`, `freeze219.py`.

## Deviations / design decisions (each: registered → ran; effect on win / kill rows)
1. **Hall rule in cover form.** Registered: Mathlib's Hall theorem wrapped as one generic rule. Frozen v3 has no
   neighbourhood / filter set expression, so the classical Hall condition (|A| ≤ |N(A)|) cannot be stated in any v3
   lemma. The rule therefore takes the v3-statable condition "every cover (DL,DR) of E has |Image(side,E)| ≤ |DL|+|DR|"
   and concludes "∃ M, Matching(E,M) ∧ Image(side,E) ⊆ Image(side,M) ∧ |M| = |Image(side,E)|". The Lean proof applies
   Mathlib's Hall (`hall_left`) with the cover (X \ A, N(A)). This is still Hall's theorem: the conclusion saturates one
   side and does not give Konig's equality. Effect: hall_dependence measures this rule.
2. **No deficiency-Hall rule; konig_general has no plan.** The prereg's route (Hall → deficiency version → Konig) needs
   either a deficiency lemma (dummy vertices, a different theorem that Mathlib lacks) or plan-level ∀-introduction,
   which the plan language does not have. I did not add a deficiency or Konig-shaped rule. The reviewer's issue 2
   warned against generic-looking rules aimed at konig_general. konig_general remains a development case. Smallest
   change that would give it a plan: a Lean-proved `hall_defect` library rule
   (∃ A ⊆ X, ∃ M, Matching(E,M) ∧ |X|+|N(A)| ≤ |M|+|A|) plus `cover_split` + `linarith` (both already in the library).
   No effect on the decision rows (konig_general is not a panel unit).
3. **Trusted base change.** Registered "Lean ProofAudit as in E-0218". The E-0218 gate admits only
   `import MatchingProofs.Basic`, which does not contain Hall. So the gate now trusts `MatchingProofs.Lib`
   (Basic + Mathlib Hall + the 4 library lemmas, each proved once and axiom-audited). ProofAudit itself is otherwise
   unchanged. The same gate applies to every arm. DIRECT-LEAN and LONG-LEAN see the Lib statements in their prompt.
4. **Two-phase SEARCH.** Registered: "bounded search at the E-0218 larger budget with the frozen library". On the
   development tasks, single-phase search over the extended library lost konig_single_edge (FOUND by E-0218's search),
   because the new rules use up the 4000-fact budget. Frozen SEARCH = phase A (E-0218 rules and order, larger budget),
   then phase B (full or nohall library, larger budget) only if A fails. Worst case is 2× the per-lemma CPU budget.
   0 tokens either way. Effect: SEARCH can only close more than either phase alone. This applies to every arm's prefix.
5. **PLAN-QWEN = the teammate's route with our plan language.** Their schema-v1 rule language and checker are pinned to
   weak_duality and cannot state v3 goals. PLAN-QWEN keeps their SYSTEM text (verbatim), their prompt layout (Basic
   contents + task + declaration + rule language), raw Qwen3 chat rendering, think mode, T 0.6 / top_p 0.95 / top_k 20,
   their 8192 output cap and their strict `extract_plan`. Its rule-language block is the same frozen library listing
   and worked example that OURS gets. Model: Qwen3-4B bf16 on vLLM (theirs: qwen3:4b-q4_K_M on Ollama).
6. **Draws are generated up front.** Draws are feedback-free with fixed seeds, so all 4 are generated at once. Scoring
   charges and Lean-checks them in order and stops at the first closure. This is equivalent to sequential stopping.
7. **LONG-LEAN-1 cap.** The completion cap = OURS' mean charged tokens over the lemmas OURS ran on (SEARCH failed),
   minus OURS' mean prompt tokens, floor 4096 (`pipe219.py cap`). Generated in a second GPU job after OURS is scored.
   gpt-oss max-model-len is 65536.
8. **Worked example.** Every plan prompt (OURS, OURS-NOHALL, PLAN-QWEN) shows one development lemma (matching_subset)
   with a valid plan. That lemma is never a smoke or panel unit.

## Frozen arm settings (code/arms219.py)
OURS / OURS-NOHALL: gpt-oss-20b, reasoning effort medium, max_tokens 16000, T 1.0, top_p 1.0, 4 draws, lenient JSON
extraction (last json fence or outer braces; no repair). DIRECT-LEAN: gpt-oss-20b, effort medium, 16000, 4 draws,
teammate proof_model SYSTEM text. LONG-LEAN-1: effort high, 1 draw, matched cap. Seeds = sha256("E219|arm|unit|draw").
Profile gpu48 for the whole experiment.

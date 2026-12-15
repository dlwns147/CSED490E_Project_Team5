status: running        # running | smoke_pending | done | failed | infeasible | blocked

# STAGE 2 (executor call exec_3): 32 sealed units (panel 16 + reserve 16), HOLD-bound before reveal

The run is HOLD-bound (prereg pre-reveal note): the verdict cannot exceed HOLD; results are descriptive.

## Stage-2 milestones
- [x] freeze221.py --check: FROZEN_OK at start
- [x] **0. Leak check: all_ok** (`results/leak_check_stage2.json`, script `code/stage2/leak_check_stage2.py`).
  - static (before reveal): 24/24 programmatic checks with file:line evidence. No prompt builder (arms221 / arms220)
    reads `Intended`, `v4_reference` or sealed files; prompts1 builds only lean_stmt, v3_stmt, team, typed_v4, lean_lib
    (no proof_given). Every credited closure runs the arm's own candidate through its own backend: TYPED-V4 own draw →
    v4.parse → engine221.script(own statement) → ProofAudit221; LEAN-STMT+LIB own decl/body → elaborate → ProofAudit221
    (task=None); LEAN-STMT / V3 / TEAM = E-0220 frozen paths (own decl+proof / lib219.search + export / fl_prove on own
    statement). engine221 reads no reference (dev_refs221 only under `__main__`). ENGINE-GIVEN is not in ARMS / hull.
    The intended proposition enters only in the bridge, after commit.
  - scan (frozen leak_check221 on the 544 panel requests): 0 violations, names all occur in the English, TYPED
    examples do not overlap the units. Extra scan for Q/R ids, slugs, `IntendedPanel`, `sealed`: 0 hits, except two
    benign ones: `reserve` (inside "Preserve" in the teammate SYSTEM text), and `nu_le_card` in every LEAN-STMT+LIB
    prompt: a stage-1 Lib221 theorem (`nu E ≤ E.card`) that has the same name as my Q13 slug. **Fact:** Q13's
    content is already a frozen library theorem.
- [x] **1. Reveal.** inputs/E-0221_panel.md sha256 1b6779d1…42d5a and inputs/E-0221_reserve.md sha256 a22270f1…074a:
  both match the prereg.
- [x] **2. Intended propositions + v4 references.** Written in a separate pass from the English, before any arm ran.
  - `code/stage2/IntendedPanel221.lean` (module E221.IntendedPanel, Basic only, same convention as IntendedDev221),
    sha256 176895b2b8112ef266f5107f572bdb6c86e732236aef204e4db648eb62745328 (`results/panel/IntendedPanel221.lean.sha256`).
  - Check (`code/stage2/intended_panel221.sh` + `check_intended221.py`, job E-0221-panel-intended4, slurm:1734141, rc 0;
    `results/panel/intended_check.json`): **32/32** intended propositions build, elaborate in binder form and are
    `Iff.rfl` to their defs. **None is unfixed**, so the bounded best/worst completion is not needed. A negative
    control (Q01's binder form vs Intended.Q02) fails as it should (`results/panel/negctl_intended.txt`).
  - Earlier attempts: intended (1734129) and intended2 (1734131) failed to build R16 (`×ˢ`, then `Finset.product`, not
    in scope with Basic only). R16's "E has all four edges" is now written elementwise as
    ∀ l ∈ L_E, ∀ r ∈ R_E, (l, r) ∈ E. intended3 (1734138) built the module but my check script had a format-string
    bug (rc 1).
  - Conventions (my choices, from the English): nu/tau via IsMaximum / IsMinimumCover witnesses (as dev); "reversed
    edge set" = `E.image Prod.swap` (R09, R10); Q12's M1-augmenting path is written out inline (the same content as
    Lib221's IsAugPath, but without importing it); Q14 and R12 take the matching in some E; Q15's X is a left-vertex set;
    Q10's "vertex of E" = element of L_E / R_E.
  - v4 references (`code/stage2/units_panel221.py`; used only by ENGINE-GIVEN, never in a prompt): **30/32 expressible
    in v4**, and all 30 elaborate. Not expressible: R09 and R10 (v4 has no edge reversal). They count as TYPED-V4
    misses only if its parse is not faithful; the arm still runs on them.
  - Units file `results/panel/units.json` sha256 09715eeb915a8aa76ed7307a29cbe7f067b769f5a38a28367fb9e5ca03362108.
    - Ids: Q01..Q16 / R01..R16 with slugs.
    - English: verbatim except E' → Esub (Q01, Q03), the stage-1 units221 convention.
    - Setting: the dev P-units' text (E-0219 + E-0220 setting).
    - Names: the ASCII object names in the English. `e` is omitted (reserved in v3 / v4).
  - Statability flags (mine, offline; reasons per unit in the file):
    - v3: 15/32: Q02 Q03 Q07 (max split) Q11 Q13 Q14 Q15 R01 R02 R03 (existential hypothesis) R07 R08 R12 R13 R15.
    - v2: 2/32: Q14, and R03 (existential hypothesis as matching M + two card_le).
    - **For the PI:** check Q07 (max split), R03 (∃ in the hypothesis) and Q13 / R02 (judged not v2 because nu
      needs `maximum`).
  - Requests built: `requests_p1.jsonl` has 544 rows (32 × (4 LEAN-STMT + 4 V3 stmt + 1 TEAM + 4 TYPED-V4 + 4
    LEAN-STMT+LIB)), sha256 939b03bf… (`results/panel/requests_p1.sha256`).
- [x] **3. Arms launched** with the frozen chain (`code/chain221.sh results/panel/units.json panel gpu48 E-0221-panel`;
  FROZEN_OK printed before every launch). All five arms + ENGINE-GIVEN run on the same 32 ids, with stop-at-first-acceptance
  costing as frozen. Chained with afterok:

  | run_id | slurm | kind | state when I ended |
  |---|---|---|---|
  | E-0221-panel-gen1 | 1734148 | GPU (gpt-oss-20b + Qwen3-4B, 544 requests) | RUNNING on n46 (A6000), START 1796477427 |
  | E-0221-panel-score1 | 1734149 | CPU (all arms' first phase, ENGINE-GIVEN) | PENDING (dependency) |
  | E-0221-panel-gen2 | 1734150 | GPU (V3-ROUTE plan draws) | PENDING (dependency) |
  | E-0221-panel-score2 | 1734151 | CPU (score2, commit selections + sha256, bridge) | PENDING (dependency) |

  - The frozen jobs221.py submits GPU jobs to RTX6000ADA,L40S. I widened gen1 / gen2 with `scontrol update
    Partition=RTX6000ADA,L40S,A6000,RTXPro6000`, as the brief allows. The metrics are not logprob-based.
  - The chain rebuilt requests_p1.jsonl, and it is byte-identical to the scanned file (sha256 check OK).
  - The GPU estimate from the smoke (6 units: 1091 s + 419 s) scaled to 32 units is about 2.2 GPU-h. With stage 1's
    0.42 GPU-h, that is about 2.6 of the 3 GPU-h budget.
- [ ] **4. After E-0221-panel-score2 ends with `EXIT 0`** (PI or next executor, login node, project root):
  `bash experiments/E-0221/code/stage2/finalize_panel.sh`. It does the following:
  1. checks FROZEN_OK, the score2 EXIT 0 stamp, and the units / intended / requests hashes;
  2. checks that selections.json.sha256 exists, so selections were committed before review;
  3. runs the frozen `finalize.sh ... panel --verdict`: arm-blind reviews by fresh Claude calls (the reviewer is an
     LLM), aggregate → results/per_unit.jsonl + metrics.json, then `scripts/score.py --out verdict.json`.

  The run is HOLD-bound: whatever score.py prints, the registered verdict cannot exceed HOLD.

Stage-2 files, all inside experiments/E-0221:
- code/stage2/: leak_check_stage2.py, IntendedPanel221.lean, units_panel221.py, intended_panel221.sh,
  check_intended221.py, negctl_intended.py, finalize_panel.sh
- inputs/: E-0221_panel.md, E-0221_reserve.md
- results/: leak_check_stage2.json, panel/ (units.json + .sha256, IntendedPanel221.lean.sha256, intended_check.json,
  intended_build.log, negctl_intended.txt, requests_p1.sha256, leak_check.json)

No frozen file was edited (FROZEN_OK), and no file outside experiments/E-0221 changed. The asset folder has
`lean/{src,build}/E221/IntendedPanel.*` and `panel/requests_p1.jsonl`.


# STAGE 1 record (exec_1 / exec_2)


# Report E-0221 — STAGE 1 frozen; waiting for the PI's stage 2

**STAGE 1 frozen; waiting for the PI's stage 2.** `results/frozen_stage1.json` sha256 9daf7e19…003e89 (77 files);
`freeze221.py --check` → FROZEN_OK. All numbers below are DEVELOPMENT numbers on the 6 smoke dev units.

**Smoke chain (all rc 0, from the log stamps):**

| run_id | slurm | host | START | EXIT rc / epoch |
|---|---|---|---|---|
| E-0221-smoke-gen1 (GPU) | 1733920 | n60 | 1796474987 | 0 / 1796476078 |
| E-0221-smoke-score1 (CPU) | 1733921 | n15 | 1796476079 | 0 / 1796476180 |
| E-0221-smoke-gen2 (GPU) | 1733922 | n64 | 1796476192 | 0 / 1796476611 |
| E-0221-smoke-score2 (CPU) | 1733923 | n28 | 1796476611 | 0 / 1796476625 |

GPU time ≈ 1091 s + 419 s ≈ 0.42 GPU-h. These 4 jobs.jsonl rows still have no end rows; the PI reconciles them from the
stamps above.

**after_smoke.sh** (login node, rc 0; full log `results/smoke/after_smoke.log`):
1. Arm-blind review: 20 items reviewed by fresh Claude calls (the reviewer is an LLM), 0 adjudicated, cost $0.985.
2. Aggregate: `results/per_unit.jsonl` (72 lines), `results/metrics.json`.
3. `scripts/score.py` (`results/smoke/score_smoke.json`): lock_ok true; every win / kill row has a value; verdict
   `hold` because n = 6 < units_required 16.

   | role | metric | dir | threshold | value | 95% CI | status |
   |---|---|---|---|---|---|---|
   | win | gain_vs_hull (ours) | above | 0.1999 | 0.457 | [0.124, 0.624] | met |
   | win | token_ratio (ours) | below | 0.5001 | 0.221 | [0.087, 0.393] | met |
   | kill | gain_vs_hull (ours) | below | 0.001 | 0.457 | [0.124, 0.624] | not met |

   (summary.json's own bootstrap CI for gain: [0.138, 0.792].)
4. Leak check (p1 + p2): all_ok, 122 requests scanned, 0 violations, TYPED example overlap none. Reported as before:
   weak_duality's names E, M, CL, CR do not occur in its English.
5. Decision simulation (`results/decision_sim.json`, 4000 sims, base = 6 paired dev units):

   | n | true gain | q_ours | P(WIN) | P(KILL) | P(HOLD) |
   |---|---|---|---|---|---|
   | 16 | 0.00 | 0.376 | 0.081 | 0.495 | 0.424 |
   | 16 | 0.20 | 0.576 | 0.493 | 0.093 | 0.415 |
   | 32 | 0.00 | 0.376 | 0.022 | 0.508 | 0.471 |
   | 32 | 0.20 | 0.576 | 0.497 | 0.026 | 0.478 |

   P(WIN | gain 0): 0.081 (n16), 0.022 (n32). P(WIN or KILL | gain 0.20): 0.585 (n16), 0.522 (n32).
   calibrated_16 = false, calibrated_32 = false, **reserve_panel_needed = true**, hold_bound = true.
6. Freeze: 77 files, FROZEN_OK.

**Per-arm smoke results (6 dev units; closed = faithful ∧ proved ∧ bridged; tokens = mean over units, all stages charged):**

| arm | closed | has_statement | faithful | proved | statable | mean tokens |
|---|---|---|---|---|---|---|
| TYPED-V4 (ours) | 5/6 (0.833) | 1.0 | 1.0 | 0.833 | 1.0 | 5716 |
| LEAN-STMT | 2/6 (0.333) | 0.5 | 0.5 | 0.5 | 1.0 | 25899 |
| LEAN-STMT+LIB | 5/6 (0.833) | 0.833 | 0.833 | 0.833 | 1.0 | 18023 |
| V3-ROUTE | 0/6 | 0.833 | 0.833 | 0.0 | 0.667 | 49058 |
| TEAM | 0/6 | 0.167 | 0.0 | 0.0 | 0.167 | 5058 |

- Hull at ours' tokens 0.376; gain_vs_hull 0.457; token_ratio 0.221. ENGINE-GIVEN on the smoke units: 0.833.
- Per unit closures (typed / lean_stmt / lean_lib / v3 / team): weak_duality T/F/T/F/F; H11 T/T/T/F/F; H06 T/T/T/F/F;
  P03 T/F/T/F/F (lean_stmt: faithful and proved but not bridged); H10 F/F/F/F/F (typed: faithful, not proved after 4
  draws); P14 T/F/T/F/F.
- TYPED-V4 draws used: 1 on 4 units, 3 on H11, 4 (all failed) on H10.
- Fact: V3-ROUTE has 5 faithful statements and 0 proved.

I did not open, list or search process/sealed/. Only development units were used (the teammate's 12 tasks and the 32
revealed lemmas of E-0219 / E-0220).

## Milestones
- [x] **Lean base**, in `nlp_data/rloop_raw/E-0221/lean`:
  - a byte copy of E-0220's base: teammate Basic, E-0219 `MatchingProofs.Lib` (Hall wrapper) and ProofAudit219;
  - new `MatchingProofs.Lib221` (`code/lean/Lib221.lean`, sha256 7f52ff60…);
  - `ProofAudit221.lean`: ProofAudit219 with the trusted import changed from Lib to Lib221 (only the module name changes);
  - `E221.IntendedDev` (`code/lean/IntendedDev221.lean`): E-0220's 4 dev intended propositions unchanged, plus P03,
    H10 and P14, which I wrote in the same convention.
- [x] **v4 language** `code/v4.py` (sha256 3ab26932…), schema_version 4:
  - Input with schema 1/2/3 goes to E-0218 `v3.parse_statement`, imported read-only, and is returned unchanged.
  - New set expressions: inter, diff, symdiff, vertex, neighbours (N(S)), left_neighbours, and restrict (filter by side).
  - Numbers: card, nu, tau, degree, const, a nat symbol, add / sub / mul / min / max.
  - Atoms: v3's atoms plus compare (le/lt/eq/ne/ge/gt), member, edge_in, nonempty and augmenting_path.
  - Formulas: all / any / not / implies / iff, with forall / exists over any sort, nested to depth ≤ 8.
  - Lean rendering uses Finset operations and the MatchingProofs.V4 definitions.
  - All 44 development lemmas have a v4 reference (`code/dev_refs221.py`; written by me, an LLM). Each one parses and
    renders to a Lean statement that elaborates (checked by the engine runs below).
- [x] **Generic rule library Lib221**:
  - 70 theorems, each proved once, with no task names.
  - Definitions: nbr, lnbr, degL, degR, nu (sup of matching sizes), tau (sInf of cover sizes) and IsAugPath (an
    explicit alternating vertex sequence).
  - Rules:
    - spec lemmas for nu and tau (le_nu, exists_maximum, isMaximum_iff, tau_le, exists_minimum_cover,
      isMinimumCover_iff);
    - weak duality, Hall (neighbourhood form, both sides), the deficiency version of Hall (proof: add d dummy right
      vertices, then Hall), Kőnig (`nu_eq_tau`, `konig`, from deficiency Hall);
    - the augmenting step (`augment`: M △ P is a matching of size |M| + 1) and Berge's easy direction;
    - neighbourhood and edge monotonicity, degree counting (handshake, double counting, deg ≤ 1 ⇒ matching);
    - matching and cover union and insert lemmas, and nu / tau side bounds.
  - Fact: Lib221 proves Kőnig's theorem for every finite edge set, which is the teammate's open `konig_general` target.
- [x] **Engine** `code/engine221.py` (sha256 76de14da…), frozen after 7 development iterations; the history is in
  results/dev_engine_v1..v7.json and dev_engine_frozen.json. The engine:
  - reads only the statement;
  - introduces binders and rewrites with the iff lemmas;
  - obtains a maximum matching / minimum cover for every nu / tau term;
  - instantiates a fixed list of generic templates over the statement's term inventory, bounded at MAX_FACTS = 160
    `try have` lines;
  - closes with a fixed 11-tactic portfolio (omega, simp_all, aesop with library apply rules, solve_by_elim over the
    library).

  Budget: maxHeartbeats 400000 per declaration, TIMEOUT 300 s.
- [x] **ENGINE-GIVEN on the 44 dev references (development; fast check, not the audited path): 23 / 44.**
  - Closed: empty_matching, matching_projections, cover_monotone, weak_duality, konig_single_edge, konig_general,
    submatching_cover_bound, H01, H02, H06, H07, H09, H11, H14, P01, P03, P04, P05, P06, P10, P11, P14, P15.
  - Not closed (21): matching_subset, equality_certificate, disjoint_matching_union, submatching_projections,
    expanded_left_cover_bound, H03, H04, H05, H08, H10, H12, H13, H15, H16, P02, P07, P08, P09, P12, P13, P16. Most
    failures are heartbeat timeouts in the closing portfolio, not missing rules.
  - Some failures need a rule the library has, for example matching_subset → isMatching_of_subset and H03 → augment.
    The closing order is what makes them fail: aesop / simp_all use up the heartbeats before solve_by_elim runs.
    Putting solve_by_elim earlier (v6, v7) closed fewer lemmas (20 and 22).
- [x] **Prompts** (`code/arms221.py`). Revision history is in PROMPT_REVISIONS; both prompts are at rev 0, so 0 tuning
  revisions are used on each side.
  - TYPED-V4 parser:
    - system text and sampling are the same as E-0220's V3-ROUTE translator: the teammate translator SYSTEM, gpt-oss-20b,
      T 1.0, effort medium, cap 8192, 4 draws;
    - the prompt is the v4 language text, 3 fixed dev examples (equality_certificate, H07_add_edge_nu,
      P13_unmatched_neighbours_matched; none is a smoke unit) and the names line;
    - stopping rule: the first draw that parses and whose engine proof passes ProofAudit221; otherwise the last draw.
  - LEAN-STMT+LIB:
    - E-0220's LEAN-STMT prompt with the Lib221 definitions in full and its theorem statements with proofs elided;
    - same settings as LEAN-STMT (cap 16000, 4 draws);
    - stopping rule: the first draw that elaborates over Lib221 and passes ProofAudit221.
- [x] **Harness**:
  - `code/pipe221.py`: prompts1 / score1 / score2 / commit / bridge / aggregate. LEAN-STMT, V3-ROUTE and TEAM use
    E-0220's frozen functions, copied unchanged into code/.
  - `chain221.sh`, `finalize.sh`, `lane221.sh` (lane220 with EXP changed), `jobs221.py`.
  - `review221.py`: E-0220 review220 with the five E-0221 arms, and with reviewers shown the Basic definitions followed
    by the V4 definitions.
  - `lean221.py`: elaborates / proof_audit / bridge.
  - CPU test on fake generations (one dev unit, then deleted): score1, commit and bridge ran. The faithful TYPED-V4 and
    LEAN-STMT+LIB candidates bridged to `Intended.H11`; a planted `True` statement did not; the no-candidate control was
    not vacuous.
- [x] **Sanity (0) v3 backward compatibility: pass.** `results/sanity/sanity_cpu.json`; job E-0221-sanity-cpu3,
  slurm:1733934, rc 0.
  - 159 checks over 83 distinct stored statements:
    - E-0218's 7 references, probes, edits and 11 planted false statements;
    - E-0219's panel units_statable;
    - E-0220's stored V3 selections;
    - the v2 teammate statements.
  - Each was checked as a dict and as a string. v4.parse_statement gave the same result or error as v3.parse_statement,
    and the same Lean declaration: 0 mismatches.
- [x] **Sanity (1) library: pass.**
  - libcheck221 accepts Lib221 (70 theorems).
  - It rejects a planted task-specific rule (`H05_cover_union_rule`, flagged for naming H05 / cover_union) and a planted
    `sorry` rule.
  - `#print axioms` lists all 70 theorems, each ⊆ {propext, Classical.choice, Quot.sound}, with no sorryAx.
- [x] **Sanity (2) planted cases: pass.**
  - (2a) `results/sanity/sanity_review.json`: frozen rubric, 2 fresh Claude reviewers, adjudicator on disagreement,
    $0.16. The faithful v4 H11 parse was scored faithful. A planted reversed hypothesis and a planted different
    conclusion were both scored unfaithful. The reviewers agreed on all 3 items.
  - (2b) Engine shortcut: on H11, the engine's own proof is ACCEPTED. A `sorry` body, a custom-axiom proof and a proof
    of a different statement (H06's) are each KERNEL_AUDIT_REJECTED.
- [x] **Sanity (3) leak check** on the smoke dev prompts (`code/leak_check221.py`, `results/smoke/leak_check.json`):
  all_ok.
  - 102 requests scanned, 0 violations: no `Intended`, no unit id, no v4 reference JSON.
  - The TYPED examples do not overlap the run units.
  - Reported as fact: weak_duality's names (E, M, CL, CR) do not occur in its English; E-0220 used the same names.
- [x] **Sanity (4) / smoke**: chain done (rc 0 ×4), after_smoke.sh rc 0; results at the top. Units are `results/dev_units.json`: weak_duality,
  H11_neighbourhood_monotone, H06_edge_monotone, P03_tau_monotone, H10_tight_pair, P14_nu_union_subadditive. In H06 and
  P03, E' is renamed Esub so the names are ASCII.
- [x] Decision simulation (`code/decision_sim221.py`, run; results at the top; reserve_panel_needed = true). It uses the paired smoke dev closures and
  computes P(WIN | gain 0) and P(WIN or KILL | gain 0.20) at n = 16 and 32 → reserve_panel_needed.
  - Fact for the PI: the simulation will rest on only 6 dev units.
- [x] frozen_stage1.json (`code/freeze221.py`): 77 files + settings, sha256 9daf7e19d20b33572b55ed8ac457ccea7c96eca1956b23465c19940987003e89, --check FROZEN_OK.

## Deviations / design decisions (each: registered → built; effect on the win / kill rows)
1. **Bridge as the closure's "Lean checks it against the frozen intended proposition".**
   - The audited candidate, compiled with its own proof, is used to prove `Intended.<unit>` by a frozen bounded tactic:
     exact / apply candidate, or rewrite with the iff lemmas, then aesop with candidate as a safe rule.
   - A no-candidate control is reported (`vacuous`).
   - For TEAM, the declaration is fl_prove's v2 export with no stored proof body, so bridged = None. This does not veto
     TEAM's closure.
   - For V3-ROUTE, the body is read back from the kept Lean files.

   Effect: a faithful, proved statement whose form the bridge tactic cannot connect to the intended proposition counts
   as not closed. This applies to every arm except TEAM.
2. **ENGINE-GIVEN development coverage is 23/44**, below what the hypothesis needs (≥ 12/16 expressible, and the engine
   proving most of them). Fact: every one of the 44 dev lemmas is expressible in v4.
3. **Decision simulation base = 6 paired dev units** (the smoke), not all 44, to stay inside the GPU budget. Running all
   44 through 5 arms would take about 3 GPU-h, the whole budget.
4. **jobs.jsonl end rows**: `jobs221.py` now appends the end row (rule 6). The 4 smoke chain jobs and sanity-cpu /
   sanity-cpu2 were submitted before that change. For the latter two I added the end rows from their log stamps. The
   chain jobs' rows need the PI's reconciliation from the log stamps.

## Problems
- E-0221-sanity-cpu (slurm:1733924) failed with rc 1: units_statable.json had a different format than my script
  expected. It was fixed and rerun as sanity-cpu2.
- sanity-cpu2 (rc 0) listed only 44 of the 70 axiom lines because the output was truncated. It was rerun as sanity-cpu3
  (rc 0), which lists all 70.
- GPU used so far: ≈ 0.42 GPU-h (smoke gen1 + gen2). Lean dev checks were short srun CPU steps (job name nlp_E-0221-devlean).

## Files
- New in `code/`:
  - Python: v4.py, dev_refs221.py, engine221.py, arms221.py, pipe221.py, lean221.py, leancheck221.py, review221.py,
    units221.py, sanity221.py, sanity2a221.py, libcheck221.py, leak_check221.py, decision_sim221.py, freeze221.py,
    jobs221.py, dev_engine_eval.py (dev tool)
  - Shell: chain221.sh, finalize.sh, after_smoke.sh, lane221.sh, lean_env221.sh, devlean.sh / devlib.sh (dev tools)
  - Lean: lean/Lib221.lean, lean/ProofAudit221.lean, lean/IntendedDev221.lean
- Copied unchanged from E-0220 (which is not edited): arms219/220, pipe219/220, lean220, leancheck219, lib219, gen219,
  gen171_teammate_prompt, review220, rubric.md, lane220.sh, jobs220.py, leak_check220.py, lean/Lib.lean, teammate/,
  teammate_d5cb40a/.
- results/: dev_units.json, dev_engine_v1..v7.json, dev_engine_frozen.json, sanity/, smoke/leak_check.json, jobs/.
- Files changed outside experiments/E-0221/: none. The asset folder holds the Lean base and dev outputs.

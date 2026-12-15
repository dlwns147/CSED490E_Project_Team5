status: running        # running | done | failed | infeasible | blocked

# STAGE 2 (executor call exec_2): arms launched on the sealed panel, waiting for the chain

**Run ids:** E-0220-panel-gen1 (slurm:1733112, GPU) -> E-0220-panel-score1 (1733113, CPU) -> E-0220-panel-gen2
(1733114, GPU) -> E-0220-panel-score2 (1733115, CPU), chained with afterok. When I ended, gen1 was RUNNING (started on n67, RTX6000ADA) and the other three were PENDING on their dependencies. The GPU partition was widened with
scontrol to RTX6000ADA,L40S,RTXPro6000, as in stage 1. `freeze220.py --check` printed FROZEN_OK before every launch.

**After score2 ends with `EXIT 0`:** run `bash experiments/E-0220/code/stage2/finalize_panel.sh` from the project root.
It first checks that the units and intended hashes are unchanged and that `selections.json.sha256` exists, so the
selections were committed before review. It then runs the frozen `finalize.sh ... panel --verdict`: blind reviews,
aggregate, then `scripts/score.py --out verdict.json`.

## Milestones
- [x] **0. Leak check: passed for every arm** (`results/leak_check.json`, file:line evidence;
  script `code/stage2/leak_check.py`).
  - (a) Prompts. LEAN-STMT, V3-ROUTE (statement and plan) and TEAM prompts contain only:
    - the English lemma and the Setting line;
    - the names line;
    - the teammate's Basic.lean, Lib statements and fixed language text;
    - two or three fixed development examples (matching_subset, equality_certificate), which are not panel units.

    The names were checked programmatically: every name occurs verbatim in that lemma's English. I also scanned all
    144 non-PROOF-GIVEN requests in `requests_p1.jsonl` for `Intended`, the unit ids and slugs, and `Esub`: 0 hits.
    LEAN-PROOF-GIVEN gets the intended proposition by registration (prereg: an upper bound, not in the decision hull).
    `pipe220.py:430-437` builds the hull from TEAM and V3 by_k only.
  - (b) Credit. Every credited closure runs the arm's own candidate through its own backend:
    - LEAN-STMT: `pipe220.py:107-123`, ProofAudit of its own statement and body. `leancheck219.check(task=None)` has no
      bridge to a stored result.
    - V3: `pipe220.py:192-209` and `307-323`. lib219.search compiles its own statement, and its own plan is exported to
      ProofAudit. TRIVIAL without a plan is not credited.
    - TEAM: `pipe220.py:213-238`. `fl_prove.search` registers the arm's own compiled context (`fl_prove.py:118-119`),
      then Lean-checks its own exported plan.

    Lean equivalence to the intended proposition is evidence only, never part of `closed` (`pipe220.py:409-423`).
- [x] **1. Panel revealed.** `inputs/panel_english.md` has sha256 7301b4993eb58247a18c7d1670896e7fb5d5e50fef9f2ea9cbe54ab09358eedf (matches).
- [x] **2. Intended propositions.** I wrote them in a separate pass from the English, before any arm ran:
  - File: `code/stage2/IntendedPanel220.lean` (module E220.IntendedPanel), sha256
    d42f7043296fd89c49372104be67b9ed44bd607b83bec3625fba3f4335011bd0 (`results/panel/IntendedPanel220.lean.sha256`).
  - Built by E-0220-panel-intended (slurm:1733102, rc 0).
  - Elaboration check by E-0220-panel-intended-v2 (slurm:1733103, rc 0): **16 of 16** binder-form declarations
    elaborate, and each is `Iff.rfl`-equal to its def (`results/panel/intended_check.json`). The ≥ 14 rule is met.
  - The first job's check step crashed on a format-string bug in my script, so no check ran. Only the module build
    counted from that job.
- [x] **Units file** `results/panel/units.json` (sha256 6c028fc3…1892), written from the English before generation.
  - Unit ids P01..P16 with descriptive slugs. Ids never enter prompts; the scan above found 0 hits.
  - Names: the ASCII identifiers that appear in each lemma. `E'` is left out because it is not an ASCII identifier; it
    still appears in the English text itself.
  - Statability flags (mine, offline; reasons per unit in the file). Rule: statable iff the language can say the same
    thing up to unfolding the Setting's definitions and splitting min / "and"; no reformulation that needs a proof.
    - v3-statable, 10: P01 P02 P03 P04 P05 P08 P09 P10 P14 P15. Not statable: P06 (needs N(S)), P07 and P13
      (negation), P11 (iff / nonempty), P12 (products), P16 (degree).
    - v2-statable, 1: P01.
  - **For the PI:** P04 (min split into two conjuncts), P08 (CL ⊆ L_E) and P10 ("shares an endpoint" = cover by the
    endpoint sets of M) were judged statable. E-0219's convention was stricter, so check these three.
- [ ] **3. Arms running** (run ids above). Not done: finalize, reviews, verdict.

## Notes
- jobs220.py (frozen) does not write a result line to jobs.jsonl at job end. As in stage 1, the PI reconciles from the
  log stamps. I added the end rows for the two intended jobs myself.
- Files added in stage 2, all inside experiments/E-0220:
  - code/stage2/: leak_check.py, IntendedPanel220.lean, check_intended.py, units_panel.py, finalize_panel.sh
  - inputs/panel_english.md
  - results/leak_check.json
  - results/panel/: units.json(.sha256), IntendedPanel220.lean.sha256, intended_check.json

  No frozen file was edited, and no file outside experiments/E-0220 changed. The asset folder has new Lean module
  outputs (`nlp_data/rloop_raw/E-0220/lean/{src,build}/E220/IntendedPanel.*`) and raw panel outputs.
- GPU used before this stage: 0.474 GPU-h. The stage-2 chain's GPU time will be known once it has run.

# Report E-0220: STAGE 1 (build and freeze on development units only)

**STAGE 1 frozen; waiting for the PI's stage 2.**

`results/frozen_stage1.json` has sha256 77f7aad8f83c66bf1636d9b415ba197aec37412274127c4845dc981529d79eac. It covers
58 files plus the frozen settings. `code/freeze220.py --check` prints FROZEN_OK, both now and inside every chain CPU step.
I did not open, list or search process/sealed/. Only development units were used. GPU use is 0.474 GPU-h of the 4 budgeted.

## Milestones
- [x] **Code written.** Files are listed under "Files" below. E-0219's Lean lib, ProofAudit and generation code were
  copied into `code/` unchanged. E-0219 itself was not edited.
- [x] **Lean base.** Job `E-0220-setup-lean` (slurm:1732875, rc 0) made a byte copy of E-0219's base in
  `nlp_data/rloop_raw/E-0220/lean`: teammate Basic, MatchingProofs.Lib with the Hall wrapper, and ProofAudit219. It also
  built `E220.IntendedDev`, the dev intended propositions for weak_duality, cover_monotone, H06 and H11. Lib axioms are
  propext, Classical.choice and Quot.sound.
- [x] **Sanity (0a), rubric.** Two fresh Claude reviewers ran, plus an adjudicator on disagreement (claude-opus-5-5;
  the reviewer is an LLM). Planted statements on cover_monotone were classified correctly in 5/5 cases:
  - `True` → unfaithful
  - unrelated provable lemma (empty matching) → unfaithful
  - dropped hypothesis `CR ⊆ DR` → unfaithful
  - faithful paraphrase (IsCover unfolded, binders reordered, conjoined hypotheses) → faithful
  - the two-draw case's drifted statement → unfaithful

  The reviewers agreed every time, so no adjudication was needed. Cost $0.19. Output: `results/sanity/sanity_review.json`.
- [x] **Sanity (0b), (1) and equivalence evidence** (final run `E-0220-sanity-lean-v6`, slurm:1732979, rc 0;
  `results/sanity/sanity_lean.json`):
  - (1) Planted `sorry`: extraction rejects it, and ProofAudit returns KERNEL_AUDIT_REJECTED. The control proof is ACCEPTED.
  - (0b) Planted two-draw case: draw 1 is a drifted statement `… : IsCover E CL CR` with proof `exact hC`. The frozen
    stopping rule selects draw 1 (proved, 1500 tokens charged, draw 2 never checked), and the reviewers later score it
    unfaithful.
  - Equivalence evidence: proved for the faithful paraphrase and the reference form. Not proved for True, the
    unrelated lemma, the dropped hypothesis or the drifted statement.
  - The 4 LEAN-PROOF-GIVEN declarations elaborate, and Lean proves each equivalent to its intended def.
- [x] **Smoke (2)** on dev units weak_duality, H06_edge_monotone and H11_neighbourhood_monotone, through every arm on
  Slurm. Clean run `smoke2`: gen1 slurm:1732973 (RTX 6000 Ada, 0.131 GPU-h) → score1 1732974 → gen2 1732976
  (0.086 GPU-h) → score2 1732977, all rc 0. Then `code/finalize.sh` ran 7 review items with 0 adjudicated ($0.26),
  aggregate, and `scripts/score.py`. Both rows show values; output in `results/smoke2/score_smoke2.json`:
  - win gain_vs_hull > 0.25: value 0.333, "met", ci95 [-0.33, 0.67]
  - kill < 0.05: value 0.333, "not met"
  - verdict field "hold" (units_short: 3 < 14); lock_ok true

  These are 3 development units, not decision data. `results/per_unit.jsonl` and `results/metrics.json` hold these
  smoke2 numbers. Stage 2's finalize overwrites them.
- [x] **Sanity (3), frozen-hash check.** It runs before every launch (`chain220.sh`) and at the start of every chain CPU
  job.

## Smoke result (DEVELOPMENT units; not decision data)
| unit | LEAN-STMT | V3-ROUTE | TEAM | LEAN-PROOF-GIVEN |
|---|---|---|---|---|
| weak_duality | faithful, not proved: 4/4 draws ELABORATION_FAILED (e.g. unknown `Finset.card_le_of_subset`); 53712 tok | closed (stmt draw 1, SEARCH budget exhausted, plan draw 1 proved); 10024 | closed (teammate search FOUND, Lean ok); 5032 | not proved (3 elaboration / parse failures, 1 extraction); 38647 |
| H06_edge_monotone | closed (draw 3: d1 no theorem, d2 statement did not elaborate); 14994 | faithful, not proved (4 plans rejected: 3 "Expected 1-128 nodes", 1 wrong fact); 44617 | miss: guard rejected (symbol `E'` not an identifier), v2-unstatable; 6767 | proved, draw 1; 3332 |
| H11_neighbourhood_monotone | closed, draw 1; 3507 | miss: v3-unstatable; the model's statement (S, T as edge sets) was proved by SEARCH but scored unfaithful; 3316 | miss: guard rejected; 6322 | proved, draw 1; 3008 |

- Closed share: LEAN-STMT 0.667 at 24071 mean tokens; V3-ROUTE 0.333 at 19319 (k = 4); TEAM 0.333 at 6040;
  LEAN-PROOF-GIVEN 0.667 at 14996. The hull at LEAN-STMT's tokens is 0.333, so gain_vs_hull = 0.333. Token ceiling:
  24071 ≤ 2 × 19319, so it holds.
- Lean equivalence evidence for the selected statements: LEAN-STMT 3/3; V3 2/3 (the H11 drift is not equivalent);
  TEAM 1/1.
- Lean CPU (s): LEAN-STMT 35.5, PROOF-GIVEN 22.7, V3-ROUTE 14.9, TEAM 1.7. Equivalence evidence adds about 8 min per
  3 units (score2).
- Finish reasons: gen1 oss 36 stop, qwen 3 stop; gen2 oss 7 stop / 1 length. Retries 0.

## Instructions for stage 2 (all code frozen; stage 2 may add files only under `code/stage2/`, which is not hashed)
1. Copy the sealed panel to `inputs/`. In a separate pass, before any arm runs, write
   `code/stage2/IntendedPanel220.lean` (module `E220.IntendedPanel`) with the same convention as
   `code/lean/IntendedDev220.lean`. Each body starts with
   `∀ {L : Type u} {R : Type v} [DecidableEq L] [DecidableEq R]` and uses fully qualified `MatchingProofs.` names.
2. Build it with `bash experiments/E-0220/code/setup_lean220.sh intended <file> E220.IntendedPanel` (CPU job). Hash it.
3. Write the units file `results/panel/units.json` (format in units220.py) with `intended_module`, `intended_file`, and
   per lemma: unit, english, setting, names, intended, statable_v3, statable_v2. Write it from the English only, before
   generation.
   - Names must be ASCII identifiers, because both statement languages reject `E'`. This made TEAM fail its guard on H06
     in the smoke.
   - In the smoke, `names` for H06 was `E'`.
4. Run `bash experiments/E-0220/code/chain220.sh experiments/E-0220/results/panel/units.json panel gpu48` (or gpu96).
   After score2 ends with rc 0, run
   `bash experiments/E-0220/code/finalize.sh experiments/E-0220/results/panel/units.json panel --verdict`.
5. Score.py cannot see two rules: HOLD if the token ceiling fails (`metrics.json: token_ceiling_ok`), and HOLD if fewer
   than 14 intended propositions elaborate. Both need the PI's reading.

## Design decisions made in stage 1 (each: registered → built; effect on the win / kill rows)
1. **English → v3 translator for V3-ROUTE is new.** Registered: "v3 statement by gpt-oss-20b from the English with the
   E-0217 guard / veto". E-0219 had no translation step, and E-0217's translator wrote v2.
   - Prompt: the teammate's translator SYSTEM text (verbatim), a v3 language description (from E-0218 v3.py), two
     development examples (matching_subset, equality_certificate) and the names line.
   - Settings: E-0217 OURS (gpt-oss-20b, T 1.0, effort medium, cap 8192, 4 draws).
   - Selection: first draw that passes strict extraction, v3 parse / compile and the E-0218 fl3 countermodel veto.
   - Then E-0219's frozen SEARCH and its OURS plan prompt (full library, 4 plan draws).

   Effect: this sets the V3-ROUTE hull points (k = 1..4) and the 2× token-ceiling denominator.
2. **TEAM = E-0217's TEAM arm.** Qwen3-4B with the teammate v2 prompt, think mode, cap 8192, T 0.6, 1 draw, then v2
   guard and E-0171 fl_prove search + Lean. Every statement-writing arm gets the panel's `Setting:` line before the
   lemma.
3. **Names line**, as the teammate convention, in all three statement-writing arms. Dev names are hand-written.
4. **"Not statable ⇒ miss" via frozen flags** (`statable_v3`, `statable_v2`). A flagged route still runs and is charged
   tokens.
5. **Reviewers.** Each is a fresh `claude -p` call (Claude Code CLI, model claude-opus-5-5) with no tools, no session
   persistence and an empty working directory.
   - Input: rubric + Basic.lean + English + Lean statement only.
   - LEAN-STMT statements are the model's own. V3 statements come from v3.declaration, and TEAM statements from
     fl_prove's v2 export.
   - Identical statements of a unit are merged into one opaque item. The item order is shuffled (seed 220).
   - The selections file is committed and hashed before review (`selections.json.sha256`).
6. **Equivalence evidence** (frozen tactic script; reported only).
   - The candidate is compiled with `sorry`, then Lean tries `type_of% @candidate.{…} ↔ Intended.<unit>.{…}` over 4
     universe instantiations.
   - Each tactic alternative ends with `done`. In this Aesop version, a failed aesop is only a warning, and it left
     goals open inside `first`.
   - `exact?` is included, with a 120 s bound per universe variant.
7. **LEAN-PROOF-GIVEN declaration in binder form.** The first smoke chain (`smoke`) used
   `theorem candidate : ∀ {L : Type u} …`, which ProofAudit rejects ("unknown universe level u"). The fix is the binder
   form `theorem candidate {L R : Type*} [DecidableEq L] [DecidableEq R] <binders> : <prop>`. Sanity shows it is
   equivalent to the def. `smoke2` is the clean rerun. The `smoke` chain's results (results/smoke/) remain as a pipeline
   test only.
8. **Module-name clash fixed.** E-0218 fl3 imports E-0217's copy of `fl`, but TEAM's fl_prove needs E-0171's `fl`. They
   differ only in the teammate path. pipe220 imports E-0171's first.

## Problems / notes
- After submission, the GPU jobs' partition was widened with scontrol from RTX6000ADA,L40S to
  RTX6000ADA,L40S,RTXPro6000, because the 48 GB queue was long. The brief allows all three. This is noted in
  jobs.jsonl.
- Other runs:
  - Job `E-0220-sanity-lean` failed with rc 1 (a format-string bug, fixed).
  - v4 and v5 were cancelled by me: v4 hit the slow `exact?` (bound then lowered to 120 s), and v5 was superseded.
  - `E-0220-debug-eqv` was a one-off check of the tactic.
- The prereg says "Units per arm: 14" while the panel has 16 lemmas. score.py uses 14 as the minimum.

## Files
- `code/`, new:
  - Python: arms220.py, lean220.py, pipe220.py, review220.py, units220.py, sanity220.py, freeze220.py, jobs220.py,
    debug_eqv.py
  - Shell: chain220.sh, finalize.sh, lane220.sh (lane219 with EXP changed), setup_lean220.sh
  - rubric.md, lean/IntendedDev220.lean
- `code/`, copied unchanged:
  - from E-0219: lib219.py, arms219.py, gen219.py, leancheck219.py, pipe219.py, lean/Lib.lean, teammate/*
  - from E-0171: gen171_teammate_prompt.py (= gen.py), teammate/statement_model_e0171.py,
    teammate_d5cb40a/{schema_v2.json, statement_language_v2.txt}
- `inputs/dev_panel_english_E0219.md` is a copy of E-0219's revealed panel (development).
- `results/`: frozen_stage1.json, dev_units.json, sanity/, smoke/, smoke2/, per_unit.jsonl, metrics.json, jobs/.
- Raw generations, Lean files and review logs are in `~/SJ/POSTECH/nlp_data/rloop_raw/E-0220/`.
- Files changed outside experiments/E-0220/: none. The asset folder above holds only the Lean base copy and raw outputs.

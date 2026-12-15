# E-0264 · Frame-only control for FACT's information effect (D-104)

**In plain words**: E-0258's information effect (FACT-k minus FRESH-k) compares a re-solve with facts AND two extra prompt
lines (solver-package line, output-contract line) against a re-solve with neither. A stored-row analysis (d102 P1) found
that failures with no library symbol also gain (q8b MAMO: about half of the +6.6 pt). Here one round of three re-solves is
run on the same CHEAP failures, same seeds: FACT-1, FRAME-1 (the two lines only), FRESH-1 (neither). FACT-1 minus FRAME-1 is
the effect of the facts themselves.

- Id: E-0264 · Type: discriminative
- Gap: whether the checked facts (the method's claim, G-14) or the prompt frame produce E-0258's information effect.
- Parent: E-0258 (HOLD; information effect +4 to +15 pt on Qwen MAMO / OptiBench, unaudited post-hoc confound in
  E-0258/results/post_d102/NOTE.md). Its conclusion flips if FACT-1 = FRAME-1.
- Premises: E-0258 FACT-1 minus FRESH-1 (k1): q4b MAMO +10.8, q4b OptiBench +4.8, q8b MAMO +6.6, q8b OptiBench +6.3 pt
  (HISTORY, E-0258 Deviation 3; not audited). d102 P1 confound (CPU, stored rows, not audited).
- Strongest comparator: Self-Debugging (stored SD-1, E-0239) is reported beside it; the question here is internal (which
  component carries the gain), so the decisive rival is FRAME-1, not a published method.
- Published reference numbers: none.
- Gate lines: none (user-picked, D-104).
- Suite: CHARTER 3b idea-1 suite restricted to MAMO (656) and OptiBench (202), where the information effect exists.
- Estimand: per model x task, accuracy after one re-solve (CHEAP correct counts as correct; a CHEAP visible failure takes
  the re-solve's answer), FACT-1 minus FRAME-1, paired over problems (mean over seeds 1..3).
- Hypothesis: the checked facts fix invented / misused API calls (most CHEAP failures are made-up pywraplp members, P1), so
  FACT-1 > FRAME-1 by most of the E-0258 effect.
- Rival mechanism: the output-contract and solver lines fix format / library-choice failures; FACT-1 = FRAME-1 > FRESH-1.
- Code change: small (FRAME arm = fact_loop round 1 with the fact block empty but the two lines kept; prompts reuse
  method/facts.py HEADER / solver line / contract; existing arms unchanged), frozen (sha) before eval lanes.
- Arms (one non-thinking re-solve on each CHEAP visible failure, max_tokens 8,192, E-0258 round-1 seed formula, E-0239
  CHEAP rows as the start; ALL THREE run fresh on gs07 so hardware / vLLM build are identical):
  - FACT-1: original prompt + facts of the failure (E-0258 extractor) + solver line + contract line (E-0258 round 1 prompt).
  - FRAME-1: original prompt + solver line + contract line.
  - FRESH-1: original prompt only (E-0258 FRESH round 1 prompt).
- Models: Qwen3-4B, Qwen3-8B (bf16; E-0239 sampling; gs07 settings in process/sites.md).
- Inputs: E-0239/raw *_free_s{1,2,3} (q4b, q8b) CHEAP rows; nlp/code; DATA_DIR; E-0258 rows for the stored-vs-new sanity.
- Units: (problem, seed); scored per problem (mean over 3 seeds). Units per arm: MAMO 656, OptiBench 202 problems per
  model (every CHEAP visible failure re-solved in each arm; non-failures carried unchanged).
- Pairing: paired (same CHEAP start, same seed formula).
- Runs on: gs07 RTX 3090 (ran_on from nvidia-smi).
- Scorer: analysis/analyze_main.py grader and token rule; new function for the three one-round arms.
- Breakdown: model x task; CHEAP failure kind (missing member / misused real member / no library symbol / no answer /
  timeout); fact length; outcome of the re-solve.
- Recorded: per call prompt sha, program, stdout, stderr, facts text, tokens in / out.
- Sanity test: (0) new FACT-1 and FRESH-1 accuracies within the paired 95% interval of the stored E-0258 k1 cells;
  (1) FRAME prompt = FACT prompt minus the fact block (diff check on 5 units); (2) smoke 5 failures x 3 arms per model.
- Sample size: E-0258 k1 cells give FACT-1 - FRESH-1 = +4.8..+10.8 pt; CHEAP visible-failure share q4b MAMO ~.5, q8b MAMO
  ~.3, OptiBench ~.5-.6; paired discordance planned 0.15-0.25 of units -> SE of the per-problem mean difference ~1.0-1.3 pt
  (MAMO, 656) and ~2.0-2.4 pt (OptiBench, 202); one-sided 95% detectable ~2-4 pt.
- Test: paired bootstrap over problems (10k, seed 0), Holm over the 4 cells, per contrast (FACT-FRAME primary; FRAME-FRESH
  secondary).
- Threshold basis: the facts carry "most" of the effect if FACT-1 - FRAME-1 >= half of the cell's E-0258 k1 effect
  (q4b MAMO 5.4, q4b OptiBench 2.4, q8b MAMO 3.3, q8b OptiBench 3.2 pt); kill if ucb < +1.5 pt.
- Decision table (filled before review):
  | FACT-1 - FRAME-1 | reading | action |
  |---|---|---|
  | Holm lcb > 0 in >= 3 of 4 cells | facts carry the effect | CLAIM KEPT: "checked facts" stays the stated mechanism; FRAME numbers added to the main table |
  | Holm lcb > 0 in 1-2 cells | facts matter in part | PARTIAL: claim restricted to those cells; frame effect reported |
  | ucb < +1.5 pt in all 4 cells | the frame carries the effect | CLAIM CHANGED: the method's gain is stated as prompt frame + retry; facts not claimed |
  | otherwise | unresolved | HOLD: report per cell |
  Under the rival (frame) the reachable outcome is CLAIM CHANGED: a different action from CLAIM KEPT.
- Budget: CHEAP visible failures ~ q4b 1,000 + 300, q8b 600 + 250 rows x 3 arms x 1 call (~1k tokens) ~ 6.5k calls;
  <= 2 GPU-h; executor $10; readable <= 4 h.
- Where: ssh gs02-gs07, GPUs freed by E-0262 / E-0263 (assigned at launch in RESEARCH.md Now); released at the last end line.
- Actions: CLAIM KEPT -> paper states facts as the mechanism; CLAIM CHANGED -> rewrite the claim and the FACT definition.

```predictions
- {role: win, metric: cells_lcb_pos, group: fact1, vs: frame1, direction: above, threshold: 2.5}
- {role: kill, metric: cells_ucb_over_1p5, group: fact1, vs: frame1, direction: below, threshold: 0.5}
```

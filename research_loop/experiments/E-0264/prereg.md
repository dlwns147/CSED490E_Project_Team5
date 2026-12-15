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
- Strongest comparator: Self-Debugging (stored SD-1 = E-0239 repplain1 rows, joined by model, task, problem and seed on
  the same CHEAP failures; conditional repair, whole-task accuracy and charged tokens in results/cells.md) is reported beside it; the question here is internal (which
  component carries the gain), so the decisive rival is FRAME-1, not a published method.
- Published reference numbers: none.
- Gate lines: none (user-picked, D-104).
- Suite: CHARTER 3b Part A (answering), idea-1 suite restricted to MAMO (656) and OptiBench (202), where the information
  effect exists, and to Qwen3-4B / Qwen3-8B, the two models with a measured information effect (gpt-oss ~0, Nemotron at
  floor, E-0258).
- Estimand (Revision 1, after review 1 and probe p1): CONDITIONAL repair rate on CHEAP visible failures, per model x task:
  repair = the one re-solve's answer is correct. Primary contrast FACT-1 minus FRAME-1, paired by (problem, seed), clustered
  by problem, on the MECHANISM units = failures whose FACT block names at least one library symbol (non-empty facts; the
  diagnosed API failures). Secondary: the same on all failures (the method as used), FRAME-1 minus FRESH-1, and whole-task
  accuracy (CHEAP correct + repaired) with charged in+out tokens per cell (D-027, D-039).
- Hypothesis: the checked facts fix invented / misused API calls, so FACT-1 > FRAME-1 on the mechanism units by at least
  half of E-0258's conditional information effect.
- Rival mechanism: the solver and contract lines carry the effect: FACT-1 = FRAME-1 > FRESH-1 on the same units.
- Code change: small, built in probe p1 and frozen: code/method/frame_one.py sha256 00fd024b...f82b; fact_loop.py
  f9903cc2...e5d8 and facts.py 9bcf80fb...a345 unchanged; FACT round-1 prompt sha = stored E-0258 on 20 / 20 units; FRAME =
  FACT minus the fact block (5 / 5 diff check).
- Reference configuration (all arms, recorded in results/ref_config.md per cell): Qwen3 bf16 weights at
  /SSD/huggingface/Qwen, vLLM 0.22.0 (flags per process/sites.md), gs07 sandbox module list; FACT and FRESH prompt-sha match
  rate vs E-0258 round 1 and FRAME = FACT minus the block check, per cell. FACT is the prompt as built by
  method/frame_one.py on gs07: where the gs07 sandbox's installed-module hint differs from E-0258's, the gs07 text is the
  treatment (registered deviation; smoke 1 / 48), and its share is reported per cell.
- Arms (one non-thinking re-solve per CHEAP visible failure, max_tokens 8,192, seed (100 + s) * 1000 + crc, the same in all
  three, E-0239 CHEAP rows as the start; all run on gs07): FACT-1 (E-0258 round-1 prompt as built on gs07 by method/frame_one.py; see Reference configuration), FRAME-1 (FACT minus the fact
  block), FRESH-1 (original prompt).
- Models: Qwen3-4B, Qwen3-8B. Decided cells: MAMO for each model (2 tests). OptiBench is run and reported, not decided:
  probe p1 gave 0 / 0 / 0 (q4b) and 3 / 3 / 3 (q8b) repairs there and 435 / 372 failures cannot separate the gaps.
- Inputs: E-0239/raw *_free_s{1,2,3} (q4b, q8b) CHEAP rows; nlp/code (/SSD/sj_nlp/code on gs07); DATA_DIR.
- Units (probe p1 counts, every CHEAP visible failure): q4b MAMO 1,380, OptiBench 435; q8b MAMO 908, OptiBench 372
  (problem-seed rows; 9,285 calls). Mechanism units: rows with a non-empty FACT block (probe p1: 80% q4b, 63% q8b of
  sampled failures).
- Pairing: paired. Runs on: gs07 RTX 3090 (ran_on from nvidia-smi).
- Scorer: analyze_main grader and token rule; repair per (unit, arm); cluster bootstrap by problem.
- Breakdown: model x task; failure kind (missing member / misused real member / no library symbol / no answer / timeout);
  fact block empty or not; fact length; re-solve outcome (repaired, valid wrong, new crash, same crash).
- Recorded: per call prompt + sha, program, stdout, stderr, facts text, tokens, logprobs (on).
- Sanity test: done in probe p1 (prompt sha 20/20, FRAME diff 5/5, smoke 40 units x 3 arms x 2 models, 0 failed calls);
  full run: FACT-1 conditional repair within the 95% interval of E-0258's stored FACT round-1 repair on the same cells.
- Sample size (probe p2, results/probes/p2.md; join audit clean: 0 unmatched / duplicate rows in all cells): mechanism
  units q4b MAMO 1,211 (574 problems, DEFF 1.17), q8b MAMO 532 (364 problems, DEFF 1.02). Holm half-width (1.96 x cluster
  SE) from the smoke FACT-FRAME discordance on mechanism units (0.35 / 0.56) and the stored FACT-FRESH proxy (0.35 /
  0.44): q4b 3.4-3.6 pt (< the 5 pt WIN-KILL gap), q8b 5.6-6.4 pt (> 5 pt). Reachable per cell: q4b WIN and KILL both;
  q8b WIN (estimate >= 7 with lcb > 0) and KILL only at an estimate <= ~+1 pt (tie ucb 5.6-6.4 < 7), else HOLD. The
  action table is per model, so a q8b HOLD leaves only q8b unresolved.
- Test: paired cluster bootstrap over problems (10k, seed 0), Holm step-down over the 2 decided cells: the cell with the
  larger estimate / SE is tested first with one-sided 1.25% bounds (98.75% one-sided); if it rejects (WIN or KILL
  reached), the other cell is tested with one-sided 2.5% bounds; otherwise the other cell also uses the 1.25% bounds. Ties in estimate / SE: q4b MAMO is tested first; a cell
  with SE 0 has ratio +inf if its estimate is non-zero and 0 if it is zero.
  WIN / KILL / HOLD per cell use the bounds of the step at which that cell is tested.
- Verdict path: code/finalize.sh runs analyze.py (per-model table -> results/decisions.json, results/actions.md = the
  single action report), then score.py on the per-model prediction rows as a cross-check; results/reconcile.md states
  any disagreement and decisions.json governs.
- Threshold basis: E-0258's conditional information effect (k1 effect / CHEAP failure share): q4b MAMO +10.8 / 0.70 =
  +15 pt, q8b MAMO +6.6 / 0.46 = +14 pt; "most of it" = half = +7.5 / +7 pt. WIN: Holm lcb > 0 and estimate >= that
  half. KILL: estimate <= +2 pt and Holm ucb below that half. The WIN-KILL estimate gap (>= 5 pt) exceeds q4b's Holm
  half-width (3.5 pt) and is close to q8b's (6.6 pt), so q8b may end HOLD.
- Decision table (filled before review):
  | per decided cell (FACT-1 - FRAME-1 on mechanism units) | reading |
  |---|---|
  | WIN: Holm lcb > 0 and estimate >= half the historical effect | the facts carry most of the effect |
  | KILL: estimate <= +2 pt and Holm ucb < half the historical effect | the frame carries it |
  | otherwise | HOLD |
  Actions are scoped per model (no cross-model claim from one cell):
  | cell result | action for that model's MAMO claim |
  |---|---|
  | WIN | CLAIM KEPT for that model: facts stated as the mechanism; FRAME numbers in the main table |
  | KILL | CLAIM CHANGED for that model: its gain stated as prompt frame + retry |
  | HOLD | UNRESOLVED for that model: numbers reported, no mechanism claim |
  A claim across both models is made only if both cells return the same decided result.
  Under the rival (frame) the reachable outcome is CLAIM CHANGED (different action from CLAIM KEPT).
- Budget: 9,285 calls, ~4 M output tokens; projected ~1 h on 4 GPUs (p1); cap 3 GPU-h; executor $10; readable <= 4 h.
- Where: ssh gs02-gs07 GPUs 4-7 (E-0262 closed; E-0263 idle pending decisions); released at the last end line.
- Actions (per model): CLAIM KEPT -> facts stated as the mechanism for that model on MAMO; CLAIM CHANGED -> that model's
  gain rewritten as frame + retry; UNRESOLVED -> reported without a mechanism claim.
- Review 3 issue 1: accepted — actions scoped per model; q8b HOLD = q8b unresolved; cross-model claim only when both
  cells agree.
- Review 2 issue 1: accepted — probe p2 done (join audit, mechanism-unit counts, per-model paired discordance and
  cluster precision); the design is unchanged: q8b may end HOLD, which the action table already handles.
- Review 1 issue 1: accepted — redesigned around the mechanism units (non-empty facts) and a conditional paired repair
  contrast, decided on the two MAMO cells only, WIN at half the historical effect and KILL by estimate + upper bound,
  precision from probe p1; OptiBench reported, not decided; per-cell whole-task accuracy and tokens reported.
- Reviewed: review_4, sha256 375856d3efc0946fbdf43785ff1072687dc26b5f03e5729ed54aeea05622db56 (ok_to_lock true, no issues)
- Revision 4 (2026-12-13, before any eval data; launch check launch_1): prediction rows split per model to match the
  reviewed per-model table (no threshold, arm or estimand change); Suite line names Part A and the model restriction;
  registered deviation: FACT prompts built on gs07 carry the gs07 sandbox's installed-module hint where it differs from the
  E-0258 sandbox (smoke: 1 / 48 prompts); the share per cell is reported and the treatment is FACT as built on gs07.
- Launch check 1 dispositions: issue 1 accepted (Verdict path); issue 2 accepted (Holm step-down order + tie rule);
  issue 3 accepted (SD-1 join); issue 5 accepted (Suite); issue 4 partly rejected: the estimand compares the three arms
  run together on gs07 with one checkpoint, one vLLM build and one sandbox (ref_config.md records them), so historical
  runtime equivalence to E-0258 is not part of the comparison; the E-0258 prompt-sha match and FACT-1 conditional repair
  vs stored round 1 are sanity checks reported per cell, not a matched-reference requirement.
- Fix check 6 dispositions: issue 2 accepted (SE-0 rule added); its flip (FACT = FRAME on all 1,211 q4b units) is not
  reachable at the measured discordance 0.35 (p ~ 0.65^1211). Issue 4 rejected: all three arms are scored in the same run
  by the same production grader (analyze_main.correct via frame_one rows), so there is no per-arm scorer to mismatch; the
  E-0258 comparisons are sanity checks, not part of the estimand.
- Revision history: Revision 0 = prereg.r1.md (review 1, blocked); Revision 1 = prereg.r2.md (review 2, blocked: probe); Revision 2 = prereg.r3.md (review 3, blocked: action scope).

```predictions
- {role: win, metric: repair_rate_mech_mamo, group: fact1_q4b, vs: frame1_q4b, direction: above, threshold: 0.075}
- {role: kill, metric: repair_rate_mech_mamo, group: fact1_q4b, vs: frame1_q4b, direction: below, threshold: 0.02}
- {role: win, metric: repair_rate_mech_mamo, group: fact1_q8b, vs: frame1_q8b, direction: above, threshold: 0.07}
- {role: kill, metric: repair_rate_mech_mamo, group: fact1_q8b, vs: frame1_q8b, direction: below, threshold: 0.02}
```
The prediction rows are the machine-readable form of the per-model decision table; the authoritative verdict is the per-model
table computed by code/analyze.py (results/decisions.json) with the interval gates and Holm step-down above; score.py's
output is a cross-check only.

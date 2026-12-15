# Preregistration — E-xxxx (id assigned by the engine): is non-thinking translation failure a grader artifact, one repairable class, or diffuse?

**In plain words:** In E-0179, non-thinking Qwen3-4B never produced a faithful formal statement among 108 statements that passed the countermodel filter, while thinking-mode did 42 times in 47. Because the policy submits the first survivor, only the faithful share of survivors matters. We relabel the stored survivors by whether they mean the same as the reference on all small graphs, group the wrong ones by what they change, and ask whether even a perfect one-class repair could reach the required share. One outcome means the old grade was wrong, one means design a repair, and one means kill the idea.

- Type: diagnostic
- Target claims: C-0322
- Code change: new
- Depends on: none
- Actions: win (a repair or the re-grade could reach the required precision) → if the re-grade alone reaches it, write the corrected dev gap and design a larger held-out test with the corrected grader; if only the one-class ceiling reaches it, design one repaired non-thinking arm on fresh development theorems only, 128 held-out theorems untouched; kill (even the ceiling is below the requirement) → propose kill of C-0322 (reviewer must endorse), record that reasoning tokens buy faithful meaning in this family, and keep thinking-mode retries.
- Retry because: C-0322's registered test (E-0179 held-out stage) stopped at its power gate (MDE 0.096 > 0.06) and could not decide, and its follow-up E-0180 was refused at admission because it also targeted C-0316 and C-0320, which have used their two runs. This version targets C-0322 only, measures a different quantity (survivor equivalence and class structure on stored draws, not held-out accuracy), and adds the grader-artifact rival that changes the expected decision between re-grade, repair and kill. Held-out is not rerun. It does not test C-0316 or C-0320 (plurality of the faithful class across 8 to 32 draws or cross-wording collisions).
- Rival mechanism: (R3) grader artifact: many of the 108 survivors are logically equivalent to the reference, so corrected survivor precision f_now is high, and the stored zero is wrong. (R1) one repairable mistake: no survivor is equivalent but one wrong class is large enough that removing it lifts precision to f_req. (R2) diffuse binding errors: neither reaches f_req. R3 predicts the survivors that change are those labelled equivalent (a different set of items, not a different sign); R1 and R2 make opposite predictions on the share held by the single largest non-equivalent class on the same survivors.
- Threshold basis: With r_max = the largest retry cap ≤ 16 whose expected non-thinking tokens stay at or below half of the thinking frontier's tokens (computed from stored token counts), f_req = (A_t − 0.06) / (1 − (1 − s_n)^r_max), where A_t is the thinking first-survivor accuracy at its largest stored cap (4 draws per unit), 0.06 is C-0322's own margin, and s_n = 108/768 is the non-thinking survivor rate. From the stored counts this is about 0.59 at r_max = 16 and 0.77 at r_max = 8; a cap of 4 is unreachable. The asymmetry is deliberate: a false "go" costs one small fresh-development test, a false kill loses the idea, so go needs only a point estimate at or above f_req while kill needs the upper 95% bound below it. Noise: survivors per theorem are heterogeneous; I assume a per-theorem SD of about 0.35, so with 24 theorems the 95% half-width is about 0.14. This is recomputed from stored data in step 0 before any label is shown; a result whose interval contains f_req is called imprecise and nothing is promoted.
- Size: 24 development theorems (2 wordings each, clustered by theorem), 1,728 stored draws: 768 non-thinking, 192 thinking, 768 forced-closed; 108 non-thinking survivors are the main units, but they are not independent within a theorem. At least 12 theorems must contribute survivors; otherwise the result is imprecise. All intervals are 95% theorem-clustered bootstrap. The 128 held-out theorems are not read. This is a selected subset of one synthetic family and licenses no population claim.
- Inputs: `E-0179/results/dev_an/candidates.jsonl` (1,728 rows: mode, key, status, guard_ok, survives, faithful, strict, lean_ok, tokens), `~/SJ/POSTECH/nlp_data/rloop_raw/E-0179/dev_all.jsonl` (raw model text per draw, with token counts; confirmed present in this session), `E-0179/inputs/manifest.json` (reference statements, wordings, split field), `E-0179/code/grading.py`, `E-0179/code/fl.py`, `E-0179/code/fl_run.py`, `E-0179/code/analyze179.py`, `E-0179/code/teammate_d5cb40a/` (guard and veto evaluator, unmodified). Only dev_all.jsonl could be listed in this session; the others rely on the engine's input check.
- Start from: `E-0179/code/fl.py` (the countermodel evaluator that decides truth of premises and conclusion on a small graph) and `E-0179/code/analyze179.py` (draw loading and keys); the new script `an_equiv.py` enumerates all bipartite graphs with at most 3 left and 3 right vertices and every assignment of the sets the theorem names, evaluating each candidate's premise conjunction P_c and conclusion Q_c, and the reference's P_r and Q_r.
- One-item command: `python E-0179/code/an_equiv.py --raw ~/SJ/POSTECH/nlp_data/rloop_raw/E-0179/dev_all.jsonl --cands E-0179/results/dev_an/candidates.jsonl --manifest E-0179/inputs/manifest.json --n 1 --out /tmp/x.json` (new script; smoke on the 2 theorems with the most survivors first).
- Expected fields: per draw `{theorem_id, wording, mode, survives, premise_rel, conclusion_rel, class_id, equiv, tokens_in, tokens_out}`; per arm the counts s, f_now, class sizes, per-theorem survivor counts.
- Question (one sentence): Among non-thinking Qwen3-4B draws that survive the countermodel veto, what fraction are logically equivalent to the reference, and is the largest non-equivalent class big enough that perfectly repairing it would lift survivor precision to the level C-0322 needs?

## Machine-readable predictions
```predictions
- claim: C-0322
  role: win
  metric: ceiling_precision_minus_req_point
  group: nothink
  direction: above
  threshold: 0.0
  why: "The point estimate of the one-class-repair precision ceiling (equivalent survivors plus the largest non-equivalent class, divided by all survivors) is at least the required precision, so a repaired arm is worth one small test."
  p: 0.25
- claim: C-0322
  role: kill
  metric: ceiling_precision_minus_req_upper95
  group: nothink
  direction: below
  threshold: 0.0
  why: "The upper 95% bound of the ceiling is below the required precision, so no single-class repair can meet C-0322's target and the idea is dead."
  p: 0.45
- claim: C-0322
  metric: equiv_precision_minus_req_point
  group: nothink
  direction: above
  threshold: 0.0
  why: "Corrected survivor precision already reaches the requirement under semantic equivalence, so the stored zero was a grading artifact."
  p: 0.10
```

## Hypotheses under test & predictions
| Hypothesis (claim id) | Predicted outcome if true | Predicted outcome if false |
|---|---|---|
| R3 grader artifact (C-0322 alive as registered) | equivalent share of the 108 survivors is high enough that f_now ≥ f_req | f_now < f_req |
| R1 one repairable class (C-0322 alive after repair) | f_now < f_req ≤ f_ceiling (point estimate) | f_ceiling below f_req |
| R2 diffuse errors (C-0322 killed) | upper 95% bound of f_ceiling < f_req | upper bound ≥ f_req |

## Design
- Manipulated variable: none (read-only analysis of stored draws); arms are compared on the same theorems.
- Controlled variables: guard, veto and strict grade exactly as stored (teammate code d5cb40a, unmodified); no new generation; the same labeller is applied to the non-thinking, thinking and forced-closed arms, so f_t is also corrected before f_req is computed.
- Strongest simple baseline: thinking-mode draws on the same theorems under the same corrected labels (47 survivors; 42 faithful under the stored grade). Forced-closed draws are reported as the budget-forced-thinking comparator named in C-0322's falsifier, descriptive only.
- Model / data: Qwen3-4B draws on 24 dev theorems of the synthetic bipartite-graph family (manifest split = dev). Setting: the countermodel veto is an answer-time check, so this is a with-check secondary line under CHARTER §3a; Lean is the accepted check for the formal track.
- Seeds / independent items: 24 theorems; draw seeds are those stored.
- Known-answer / sanity test: (a) recounting the stored non-thinking draws must reproduce 768 draws, 622 guard failures, 38 vetoed, 108 survivors and 0 faithful, and the thinking arm 192 draws, 47 survivors, 42 faithful (exact, tolerance 0, as these are counts of stored rows); (b) planted cases: a reference deleted of a premise that the conclusion mentions must be labelled premises "weaker" and not equivalent, the same deletion where the conclusion does not mention that set must be labelled equivalent (as hand-verified in C-0310), two swapped roles must be non-equivalent, and the reference itself identical; (c) Claude hand-audits 30 survivors (15 labelled equivalent or in the top class, 15 others, randomly drawn); label agreement must be at least 80%, else classes are redefined before any share is printed.

## Metrics
- Primary: f_now = (equivalent survivors) / (survivors); f_ceiling = (equivalent + largest non-equivalent class) / (survivors); f_req from step 0; each with theorem-clustered 95% interval and number of contributing theorems.
- Secondary: per arm s, f, tokens per draw (input and output separately, so a cached-prefix price can be read off later), class table; guard-failure classes (descriptive only: they do not enter any decision because guard repair changes s, not f); forced-closed survivor precision. Kept separate: guard failures, vetoed draws, wrong survivors.

## Decision rule (outcome → next action)
| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| f_now point ≥ f_req | the stored zero was a grading artifact | none (C-0322 stays hypothesized, with a corrected dev gap recorded) | design a larger held-out test with the corrected grader and enough theorems for MDE ≤ 0.06 |
| f_now < f_req ≤ f_ceiling (point) | one mechanical class could account for the deficit | none | design one repaired non-thinking arm on fresh dev theorems only |
| upper 95% bound of f_ceiling < f_req | no single-class repair reaches the target | propose kill C-0322 (reviewer must endorse) | keep thinking-mode retries; stop the non-thinking line |
| interval of f_ceiling contains f_req without the point at or above it, or fewer than 12 contributing theorems, or hand audit under 80% | imprecise | none; park C-0322, no rerun | continue other T18 claims |

## Budget
- Max GPU-hours: 0
- Max wall-clock: 3 hours of CPU and Claude time (about 108 non-thinking and 47 thinking survivors need labels; each evaluation is a small-structure enumeration of at most 3+3 vertices).

## Pseudocode
```
load candidates.jsonl, dev_all.jsonl, manifest.json; join on key (theorem, wording, rep, sample)
step 0: recount (known-answer a); read grading.py to record whether `faithful` is strict or equivalence;
        count contributing theorems, per-theorem SD (gate); compute r_max and f_req from stored tokens and counts
for each survivor (all arms): enumerate structures up to 3+3; P_c, Q_c, P_r, Q_r;
    premise_rel in {=, weaker, stronger, incomparable}; conclusion_rel on P_r-structures likewise;
    class_id = (premise_rel, conclusion_rel); equiv = (=,=)
known-answer (b); hand audit of 30 labels (c); only then print shares
f_now, f_ceiling per arm with theorem-clustered bootstrap; compare with f_req
write per_unit.jsonl (split: dev) and metrics.json
```

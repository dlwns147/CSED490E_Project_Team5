# E-0254 · Single-shot OR specialists: extra samples only when needed vs always-k majority, per task x model (D-070)

**In plain words**: single-shot specialists (one program, no thinking mode) have no "expensive mode"; the standard way to
buy accuracy is k samples + majority vote. Our method spends extra only on a label-free failure signal. Same model only.

- Id: E-0254
- Type: discriminative
- Models (each alone): SIRL-Qwen2.5-7B-COPT, OptMATH-Qwen2.5-7B, ORLM-LLaMA-3-8B; E-0235 / E-0240 serving, prompts, wrappers,
  sampling (temperature as published; if a model's published decoding is greedy, the extra samples use temperature 0.7,
  stated per model).
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem; seeds 1..3 averaged.
- Generation: for every problem, K = 8 samples per seed block (s, s+100, ...) in one pass, programs run in the production
  sandbox; first sample = the E-0240 / E-0235 row when it exists (reused). Token counts per sample.
- Policies (all tokens charged; same model):
  - ONE: first sample.
  - MAJ-k (k = 3, 5, 8): majority of parseable answers among the first k samples (ties -> first sample's answer).
  - NEED-k (k = 3, 5, 8; ours): ONE; if its answer is a visible failure (no parseable answer, crash, "No Best Solution") ->
    the E-0252 FRESH+FB re-solve (stored row if present, else generated with the same prompt); if that still fails -> MAJ-k
    over further samples (samples 2..k+1), charged.
  - NEED-REP-only = ONE + FRESH+FB (E-0252's policy) as a reference.
  - RAND-k (control): the same escalation rate as NEED-k, but escalated problems chosen at random (fixed seed 0) among all
    problems; isolates the trigger.
- Primary decision (per cell = model x task, 15 cells; tested policies NEED-3 / NEED-5 / NEED-8 = 45 tests): gain = policy
  minus the upper hull of {ONE, MAJ-3, MAJ-5, MAJ-8, RAND-3/5/8, NEED-REP-only} (+ null, mixtures, free disposal) at its
  in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt per draw); studentized max-t over 45 tests;
  WIN gain >= +0.01 and lcb > 0; FUTILE ucb < +0.01; fixed-benchmark cap rule of E-0252 (gain <= triggered share) for
  futility. Rows: models_improved (>= 1 winning test). WIN iff >= 2 of 3; KILL iff all tests FUTILE; else HOLD.
- Secondary: trigger rate and its precision (share of triggered ONE answers that are wrong); MAJ-k vs ONE per cell;
  failure categories (E-0231) per model.
- Hypothesis: these models' errors are concentrated in visible failures, so extra samples on triggers buy most of MAJ-k's
  gain at a fraction of its tokens.
- Rival: their errors are silent (runs-but-wrong); triggers miss them and MAJ-k's gain comes from silent errors -> NEED-k
  matches RAND-k.
- Sanity: (0) reused first samples equal E-0240 / E-0235 per-cell accuracy; (1) K samples distinct per seed formula; (2) smoke
  2 tasks x 5 problems x all policies through the production scorer.
- Budget: ~6 GPU-h (8 samples x 1,160 problems x 3 seeds x 3 models, ~1k tokens each; batched); executor $12.
  Where: gpu-server + gs11 only (D-064/066), queue lines first.
- Actions: win -> single-shot specialists are used with NEED-k in the named cells; hold -> named cells; kill -> no.

```predictions
- {role: win, metric: models_improved, group: need, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: tests_not_futile, group: need, direction: below, threshold: 0.5, p: 0.25}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; override the lines above where they differ):
- Two decisions (issue 1): (D1 routing) NEED-REP-only and NEED-k vs the frontier {ONE, MAJ-3/5/8, RAND-k, FIRST-k} (below);
  (D2 voting after repair) NEED-k vs the frontier that also contains NEED-REP-only, gain capped by the share still failing
  after repair. models_improved counts D1 wins; D2 reported per cell with its own simultaneous bounds.
- FIRST-k rival (issue 2): same first attempt and repair, then further draws sequentially, stopping at the first parseable
  answer (or k draws), realized tokens charged; in both frontiers.
- Ninth draw (issue 3): K = 9 draws per seed block; MAJ-8 uses draws 1-8; NEED-8 / RAND-8 / FIRST-8 use draws 2-9 when
  escalated; the ninth draw is generated wherever consumed and charged.
- Revision 1: 2026-12-07, before any data. Locked after review 1 (fixes as the reviewer proposed).

Revision 2 (2026-12-08, user directive D-078 "5번까지만 해봐"; after OptMATH lanes had started, before any scoring): k in {3, 5}
only. K = 6 draws per seed block (draw 1 + draws 2-6); MAJ-8, NEED-8, RAND-8, FIRST-8 dropped; max-t families shrink
accordingly (D1 = NEED-REP, NEED-3, NEED-5; D2 = NEED-3, NEED-5). OptMATH draws 7-9 already generated are not used.
WIN / KILL rules otherwise unchanged.

Revision 2 WITHDRAWN (2026-12-08, D-080, before any lane ran under it): the user allowed 9 draws since their cost is small;
the reviewed design (k in {3, 5, 8}, K = 9 draws) stands. Primary decision unchanged; per task x model tables also list the
k <= 5 policies alone (secondary).

Revision 3 (2026-12-08 00:4x, user directive D-082 "OptMATH 은 일단 그렇게 진행해" / "SIRL, ORLM 도 3개까지만"; OptMATH lanes
partly generated, NO scoring done): k = 3 only for all three models. K = 4 draws per seed block (draw 1 + draws 2-4); policies
ONE, MAJ-3, RAND-3, FIRST-3, NEED-REP, NEED-3. D1 tests: NEED-REP, NEED-3 vs {ONE, MAJ-3, RAND-3, FIRST-3}; D2: NEED-3 vs D1
frontier + NEED-REP. Max-t over the smaller family. Draws 5-9 already generated for OptMATH are not used. WIN / KILL rules
otherwise unchanged (models_improved >= 2 of 3).

Revision 4 (2026-12-08 00:3x, D-084 "베이스라인에 쓸데없는거 빼고 최신연구를 넣어도 됨"; no scoring done): add ADAPT-4,
adaptive / early-stopping self-consistency (Aggarwal et al. 2023; Li et al. 2024): draws taken in order, stop once one
parseable answer has 2 votes, at most 4 draws, majority answer; all draws taken charged. Replayed from the same draws (no GPU).
Member of the D1 / D2 frontiers.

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

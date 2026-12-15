# E-0242 · Does tool-sourced one-repair feedback (FB-1) beat execution-feedback repair on non-Qwen small models? Per task x model

**In plain words**: our one-repair feedback (FB-1) clearly beat stderr-only repair (SD-1) and a fresh draw on Qwen3-8B (interim,
MAMO +16.9 pt, OptiBench +5.0, BWOR +3.7). If this is a property of small code-writing models and not of Qwen3's training,
it must reappear on small models of other families under the same harness. Win -> FB-1 is a general small-model method;
kill -> the effect is Qwen-specific and the claim is narrowed to Qwen3.

- Id: E-0242
- Type: discriminative
- Gap (D-053): every FB measurement so far is on Qwen3 (E-0232 / E-0234 / E-0239). Small models of other families
  (different pretraining data, tokenizer, chat template, API priors) may make different first failures (fewer API errors,
  more formulation errors), so the FB - SD gap could vanish.
- Models (locally available, <= 8B, three families, none Qwen): google/gemma-4-E4B-it, ibm-granite/granite-4.1-8b,
  nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. Each with its own chat template, greedy-equivalent sampling as E-0239 (same
  temperature / top-p / max tokens as E-0239's non-thinking CHEAP). Qwen3-1.7B / 4B / 8B cells come from E-0239 (same
  harness) and are shown beside, not re-run.
- Code change: small (copy E-0239's harness: gen.py, feedback.py, lane.sh, build239.py, strict reader, sandbox; add the three
  models to lane.sh; prompts byte-identical to E-0239 except the chat template applied by the server).
- Inputs: experiments/E-0239/code (harness, scorer, budgets, hull, studentized max-t); experiments/E-0232/inputs/run_nlopt.py,
  eval_ids.json; the five task files E-0239 uses; HF cache weights of the three models.
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128 (as E-0239); unit = problem x model;
  seeds 1..3 averaged into the unit.
- Arms (every call's input + output tokens charged; non-thinking unless named):
  - Ours: FB-1 (CHEAP s; on a visible failure under the strict contract, one FEEDBACK repair; answer = repaired program's).
  - One-repair controls, same trigger and frame: SD-1 (stderr / status), SD+C-1 (+ solver list + contract line), SYM-C-1
    (+ failing-symbol names, no facts), RESAMPLE-1 (fresh draw).
  - Single pass: CHEAP; THINK only for a model whose chat template has a documented reasoning switch (else omitted, stated).
  - Not run here (cost; E-0239 covers them on Qwen3): DOC-1, SD-10, OPTIMIND-5, SC-3, DIFF.
- Primary estimand (per task x model, 15 cells): paired accuracy difference FB-1 - SD-1 (same CHEAP s, so the first pass is
  shared; differences only on rows with a visible failure), bootstrap over problems within cell (2,000 draws, seed 0),
  studentized simultaneous max-t over the 15 cells. Token difference reported beside each.
- Secondary (reported, same bootstrap, not used for the verdict): FB-1 - SD+C-1, FB-1 - SYM-C-1 (fact credit),
  FB-1 - RESAMPLE-1; each arm's (accuracy, tokens); FB-1 vs the upper hull of {CHEAP, THINK, SD-1, SD+C-1, SYM-C-1,
  RESAMPLE-1} (+ null point, mixtures) at FB-1's tokens.
- Mechanism (reported per task x model): first-failure category shares of CHEAP wrong answers (E-0231 / E-0238 classifier:
  A API, B environment, C status, D contract, E runs-but-wrong, X own-code crash) and fix rate per category for FB-1 / SD-1 /
  SD+C-1 / RESAMPLE-1, beside the Qwen3 cells from E-0238 / E-0239.
- Hypothesis: small models of any family call solver APIs from memory and fail on names / signatures / output format; the
  failing call is named in the traceback and the fact is in the installed library, so FB-1 > SD-1 wherever the API + contract
  share of CHEAP failures is high.
- Rival mechanism: the Qwen3 gain comes from Qwen3-specific wrong API priors (it hallucinates specific names, e.g.
  Objective.Minimize, that FB happens to correct); other families fail mostly by formulation (E) or own-code crash (X), so
  FB-1 - SD-1 within +-1 pt in every cell and A+D shares far below Qwen3's.
- Decision: a cell WINS iff FB-1 - SD-1 >= +0.01 and its simultaneous lcb > 0. A model GENERALIZES iff >= 1 of its 5 tasks
  wins. WIN iff models_generalizing >= 2 of 3; KILL iff models_generalizing = 0 and every cell's simultaneous ucb < +0.03
  (no cell where a 3-pt effect is still possible); else HOLD. Per-cell table is the primary report (no pooled number).
- Threshold basis: as E-0234 / E-0239 (+1 pt smallest worthwhile; simultaneous bounds). Size: 1,160 problems per model x 3
  seeds; on Qwen3-8B the same contrast gave CI half-widths of 1.5-3.6 pt per task, enough to resolve +1 pt on MAMO /
  OptiBench and +4 pt on the small tasks.
- Sanity test: (0) the three servers start and a CHEAP row parses for each model; (1) FB / SD / SD+C / SYM-C prompts differ
  only in the detail block (byte check on 5 stored failures per model); (2) smoke: each model x 2 tasks x 5 problems x every
  arm through the production scorer.
- Budget: 12 GPU-h; executor $15. If a model's server cannot start in the site image (unsupported architecture), that model
  is reported as not run (infeasible for that model only) and the decision uses the models that ran (WIN needs >= 2 of the
  models that ran, and at least 2 must run, else the experiment is infeasible).
- Where (D-044, D-046): gpu-server unified queue process/gpu-serverq (driver_p.sh, GPUs with < 1 GB used) + Slurm -p
  RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64; pack several 4B servers per GPU where memory allows.
- Actions: win -> FB-1 is claimed for small code-writing models generally (Qwen3 + >= 2 other families), slides show the
  per-cell table; hold -> the claim names the families and tasks where it held; kill -> the claim is restricted to Qwen3 and
  the mechanism rows say why (failure mix of other families).

```predictions
- {role: win, metric: models_generalizing, group: fb1, direction: above, threshold: 1.5, p: 0.45}
- {role: kill, metric: models_generalizing, group: fb1, direction: below, threshold: 0.5, p: 0.25}
```

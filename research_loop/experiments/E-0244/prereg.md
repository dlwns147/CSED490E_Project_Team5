# E-0244 · Does tool-sourced one-repair feedback (FB-1) beat execution-feedback repair on non-Qwen small models? Per task x model

**In plain words**: our one-repair feedback (FB-1) clearly beat stderr-only repair (SD-1) and a fresh draw on Qwen3-8B (interim,
MAMO +16.9 pt, OptiBench +5.0, BWOR +3.7). If this is a property of small code-writing models and not of Qwen3's training,
it must reappear on small models of other families under the same harness. Win -> FB-1 is a general small-model method;
kill -> the effect is Qwen-specific and the claim is narrowed to Qwen3.

- Id: E-0244
- Revises: none (extends E-0242 to three more families; design, arms, decision and mechanism rules are E-0242's, locked after its
  reviews 1-2; only the model list differs). Why: in E-0242 gemma-4-E4B-it cannot start in the site image (Transformers 4.57 does not
  know gemma4), leaving two non-Qwen families.
- Type: discriminative
- Gap (D-053): every FB measurement so far is on Qwen3 (E-0232 / E-0234 / E-0239). Small models of other families
  (different pretraining data, tokenizer, chat template, API priors) may make different first failures (fewer API errors,
  more formulation errors), so the FB - SD gap could vanish.
- Models (<= 8B, three families not in E-0242, all supported by the site image): google/gemma-3-4b-it (Google),
  microsoft/Phi-4-mini-instruct (Microsoft), meta-llama/Llama-3.1-8B-Instruct (Meta; the byte-identical ungated mirror
  unsloth/Meta-Llama-3.1-8B-Instruct, since the gated repo is not accessible). Sampling as E-0242 / E-0239 non-thinking CHEAP;
  none has a documented reasoning switch, so THINK is not run (stated). Qwen3 cells from E-0239 and the E-0242 families
  (granite-4.1-8b, Nemotron-3-Nano-4B) are shown beside.
- Code change: small (copy E-0242's harness, itself a copy of E-0239's harness: gen.py, feedback.py, lane.sh, build239.py, strict reader, sandbox; add the three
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
- Decision (review_1 issues 1-3): a cell (task x model) WINS iff FB-1 minus the upper hull of the registered controls
  {CHEAP, THINK if run, SD-1, SD+C-1, SYM-C-1, RESAMPLE-1} (+ null point, randomised mixtures, free disposal) at FB-1's input +
  output tokens is >= +0.01 with simultaneous lcb > 0 (bootstrap rebuilds the hull per draw; studentized max-t over the cells
  that ran). A cell is FUTILE iff its simultaneous ucb < +0.01 (same margin as superiority). FB-1 - SD-1 is reported per cell
  as the whole feedback package's gain over stderr, not used for the verdict.
  - models_generalizing = number of non-Qwen models with >= 1 winning cell. WIN iff >= 2; KILL iff every cell that ran is
    FUTILE; else HOLD. The claim names the winning (family, task) pairs only.
  - Task transfer: "FB-1 transfers across families on task T" iff >= 2 non-Qwen models win on that same T (with the E-0239
    Qwen3 cells shown beside). Without it, no task-level method recommendation beyond the named pairs.
- Mechanism decision (review_1 issue 2, review_2 issues 2-3; separate from deployment): strata = (task, failure key), the
  failure key being the diagnosed failing library call + error class for type A (e.g. "pyomo Objective.Minimize:
  AttributeError") and the violated contract form for type D, from the E-0231 classifier on the CHEAP first failure.
  Shared support = strata with >= 1 row in Qwen3-8B (E-0239 cells) and in the family. Conditional fact gain = fix
  rate(FB-1) - fix rate(SYM-C-1) on shared-support rows, each stratum weighted by its pooled row count over Qwen3-8B + that
  family (same weights for both). Bootstrap over problems.
  - "Mechanism transfers to family f" iff f's conditional fact gain has lcb > 0; "comparable magnitude" in addition iff the
    paired difference (f - Qwen3-8B, same weights) lies within +-0.05.
  - "Qwen-specific response" iff f's gain has ucb < +0.01 and the difference f - Qwen3-8B has ucb < 0.
  - Otherwise unresolved. With < 30 shared-support rows for f, no mechanism reading; the conclusion is limited to f's
    observed failure mix (share of A / D rows and the unconditional result).
- Threshold basis: as E-0234 / E-0239 (+1 pt smallest worthwhile; simultaneous bounds). Size: 1,160 problems per model x 3
  seeds; on Qwen3-8B the same contrast gave CI half-widths of 1.5-3.6 pt per task, enough to resolve +1 pt on MAMO /
  OptiBench and +4 pt on the small tasks.
- Sanity test: (0) the three servers start and a CHEAP row parses for each model; (1) FB / SD / SD+C / SYM-C prompts differ
  only in the detail block (byte check on 5 stored failures per model); (2) smoke: each model x 2 tasks x 5 problems x every
  arm through the production scorer.
- Budget: 12 GPU-h; executor $15. If a model's server cannot start in the site image (unsupported architecture), that model
  is reported as not run (infeasible for that model only) and the decision uses the models that ran (WIN needs >= 2 of the
  models that ran, and at least 2 must run, else the experiment is infeasible).
- Where (D-044, D-046, D-055): gs11 (weights on gs11 /SSD) and gpu-server via the unified queue process/gpu-serverq (driver_p.sh, GPUs with < 1 GB used) + Slurm -p
  RTX6000ADA,L40S,A6000,RTXPro6000 --exclude=n46,n62,n63,n64; pack several 4B servers per GPU where memory allows.
- Actions: win -> FB-1 helps outside Qwen in the named (family, task) pairs; a general method choice is claimed only for tasks
  passing task transfer; slides show the per-cell table; hold -> the claim names the families and tasks where it held; kill -> FB-1 is not deployed for those families; whether
  that is Qwen-specific or a failure-mix effect is read only from the mechanism decision.

```predictions
- {role: win, metric: models_generalizing, group: fb1, direction: above, threshold: 1.5, p: 0.45}
- {role: kill, metric: cells_not_futile, group: fb1, direction: below, threshold: 0.5, p: 0.2}  # evaluated only if >= 2 models ran
```

Review 1 (Codex, 3 blocking, all accepted): cell decision against the control hull incl. SYM-C-1 and SD+C-1 (not SD-1 alone),
superiority and futility at the same +1 pt; Qwen-specificity only from a conditional fact gain on shared failure types with
common weights; WIN names (family, task) pairs and a task-level transfer claim needs >= 2 non-Qwen wins on the same task.

Review 2 (Codex, 3 blocking, all accepted, fixes as proposed): KILL prediction = cells_not_futile < 0.5 (>= 2 models ran);
mechanism transfer needs a positive lcb per family, comparable magnitude needs the family difference within +-5 pt;
family comparison on shared (task, failing call + error / contract form) strata with common weights, else unresolved.

Joint reading (reported, not a new decision): the per-cell table of E-0242 + E-0244 (up to 5 non-Qwen families) beside Qwen3; the
task-transfer statement of each experiment is made on its own models only.

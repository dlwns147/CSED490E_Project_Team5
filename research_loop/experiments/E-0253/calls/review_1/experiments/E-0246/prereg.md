# E-0246 · Fresh solve with the tool facts, without the failed code (FRESH+FB), per task x model

**In plain words**: on non-Qwen small models a fresh draw (RESAMPLE-1) fixes more visible failures than our code repair
(FB-1) (gemma MAMO 15% vs 8%, Phi MAMO 6% vs 2%, Phi contract 63 vs 0 of 978), while on Qwen3-8B FB-1 wins (55% vs 37%).
Reading: weak models stay anchored to the failed program they are shown. FRESH+FB keeps the fresh draw and adds only the
facts about what failed. Win -> the repair step should be "re-solve with facts", not "edit the code"; kill -> the facts do
not help a fresh draw, and the FB-1 gain on Qwen3 needs the code context.

- Id: E-0246
- Type: discriminative
- Gap (D-058): no arm so far gives the facts about THIS problem's failure without the failed code. Nearest: E-0233 gave a
  per-model errata of past failures up front (not this failure; MakeRowConstraint fact rendered '(self, *args)'):
  E-CHEAP - CHEAP +1.8 pt at +787 tokens; E-0239/E-0242/E-0244 always included the failed code.
- Models: Qwen3-1.7B / 4B / 8B (E-0239), granite-4.1-8b, Nemotron-3-Nano-4B (E-0242), gemma-3-4b-it, Phi-4-mini,
  Llama-3.1-8B (E-0244, unsloth mirror) — 8 models, same servers / sampling as their source experiment.
- Tasks / units: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; unit = problem x model; seeds 1..3
  averaged into the unit. 40 cells (8 models x 5 tasks).
- Code change: small (copy E-0239's harness incl. feedback.py; two new prompt builders; reuse stored CHEAP s rows and stored
  FB-1 / SD-1 / SYM-C-1 / RESAMPLE-1 / THINK rows of E-0239 / E-0242 / E-0244 byte-for-byte; generate only the new arms on
  rows whose CHEAP s is a visible failure).
- New arms (one extra call, triggered exactly like FB-1: a visible failure of CHEAP s under the strict contract; tokens of
  every call charged incl. CHEAP s; non-thinking):
  - FRESH+FB: the ORIGINAL CHEAP prompt, unchanged, followed by one block "Facts from the installed libraries about calls
    that failed in an earlier attempt:" + the FB-1 fact lines for this row (introspected signature or non-existence of
    the failing call + real names; solver list; contract line) exactly as feedback.py renders them for FB-1. No program
    text, no stderr, no traceback, no mention of the earlier output's value. Fresh seed = the RESAMPLE-1 seed.
  - FRESH+SYM (fact-content control): same block with only the failing-symbol names + solver list + contract line (the
    SYM-C-1 content), no signatures / existence facts. Same seed.
  - FRESH+FB+CODE (anchoring control, review_1 issue 2): FRESH+FB's prompt, block and seed, plus one more block
    "Program from the earlier attempt:" with the failed CHEAP program verbatim (no stderr, no status line, no revision
    instruction). Same seed. FRESH+FB+CODE - FRESH+FB on the same triggered attempts = the effect of seeing the failed code.
  - Byte check: the three prompts differ only inside their blocks; all equal the CHEAP prompt outside them.
- Reused arms (stored rows): CHEAP, RESAMPLE-1, FB-1, SD-1, SD+C-1, SYM-C-1, THINK (Qwen3 and Nemotron only, as stored),
  and E-0243's >T policies for Qwen3 (replayed).
- Fallback policies (offline replay, models with a stored THINK only: Qwen3-1.7B/4B/8B, Nemotron; on Nemotron the E-0243
  policies CHEAP>T, FB-1>T, SD-1>T, SD+C-1>T, SYM-C-1>T, RESAMPLE-1>T and AGREE are replayed from its stored rows too): FRESH+FB>T = FRESH+FB,
  then THINK if its output is still a visible failure; FRESH+SYM>T likewise; tokens of every call charged.
- Primary decision (per cell, as E-0242/E-0244): FRESH+FB minus the upper hull of {CHEAP, THINK if stored, RESAMPLE-1, FB-1,
  SD-1, SD+C-1, SYM-C-1, FRESH+SYM, FRESH+FB+CODE; on Qwen3 and Nemotron cells also every E-0243 policy at its charged cost (review_2 issue 2): CHEAP>T,
  FB-1>T, SD-1>T, SD+C-1>T, SYM-C-1>T, RESAMPLE-1>T and the AGREE policies (review_1 issue 3)} (+ null point, randomized mixtures, free disposal) at FRESH+FB's input+output tokens.
  Paired bootstrap over problems within cell (2,000 draws, seed 0, hull rebuilt per draw), studentized simultaneous
  max-t over the 40 cells. A cell WINS iff gain >= +0.01 and simultaneous lcb > 0; FUTILE iff simultaneous ucb < +0.01.
  - Boundary rule (review_2 issue 1): a cell where FRESH+FB and every hull arm score 0 on every seed (max-t undefined) is
    never FUTILE by the bootstrap; its upper bound is the exact Clopper-Pearson bound on the share of problems where
    FRESH+FB solves any seed (n = problems, not problem-seeds), Bonferroni over the 40 cells; FUTILE only if that bound
    < +0.01, else unresolved (counts as not futile for KILL).
  - For >T (separate family of 20 tests, same rule): FRESH+FB>T vs the hull of all single-pass, one-repair and >T policies
    of E-0243 + FRESH+SYM>T + FRESH+FB.
- Fact use (review_1 issue 1; reported in EVERY cell, the only basis of any fact-use claim): FRESH+FB - FRESH+SYM paired
  correctness difference on triggered attempts whose FB fact is informative (rule below), bootstrap clustered by problem,
  95% interval; also on all triggered attempts. "Facts used by model m on task t" iff lcb > 0; "no detectable fact use"
  iff ucb < +0.05 on >= 100 informative attempts; else unresolved.
- Code anchoring (review_1 issue 2; every cell): FRESH+FB+CODE - FRESH+FB paired difference on triggered attempts, same
  bootstrap. "Seeing the failed code hurts" iff ucb < 0; "helps" iff lcb > 0. Only this contrast supports an anchoring claim.
- Descriptive (per cell): FRESH+FB - FB-1 and RESAMPLE-1 - FB-1 fix rates on the same visible failures (FB-1 also changes
  stderr / status / instruction, so no causal reading).
- Mechanism (descriptive, per cell): fix rate of FRESH+FB per CHEAP failure category (E-0231 A-E/X); for A, split by
  whether the delivered fact is informative (named parameters, or explicit non-existence + real names) vs not
  ('(self, *args)', '(*args, **kwargs)', empty) — the same rule as E-0245.
- Hypothesis (review_2 issue 3: two separately identified effects, no interaction claim): (i) weak models can use the
  facts when re-solving (fact-use contrast > 0); (ii) seeing the failed program lowers correctness (code-anchoring contrast
  < 0). Whether code suppresses the fact benefit itself (an interaction) is not tested and not claimed. Prediction: FRESH+FB fix rate > max(RESAMPLE-1, FB-1) on non-Qwen MAMO / OptiBench cells, and
  FRESH+FB - FRESH+SYM > 0 where the fact is informative.
- Rival: weak models cannot use facts in any form; RESAMPLE-1 wins only by luck of the draw. Prediction: FRESH+FB within
  +-1 pt of RESAMPLE-1 in every non-Qwen cell, fact credit ~0. Second rival (Qwen3): FB-1's gain needs the code (local edit
  is cheaper than re-solving); then FRESH+FB < FB-1 on Qwen3-4B/8B MAMO.
- Decision rows: models_winning = number of models (of 8) with >= 1 winning FRESH+FB cell. WIN iff models_winning >= 2 and
  at least one of them is non-Qwen; KILL iff every cell is FUTILE; else HOLD. The claim names (model, task) pairs only.
- Threshold basis: +1 pt smallest worthwhile, as E-0239..E-0244. Size: visible failures per cell 160-1,950 rows (E-0244
  table), the same CI half-widths as E-0244 (~1-3 pt on MAMO / OptiBench).
- Sanity: (0) stored rows reproduce E-0239 / E-0242 / E-0244 per-cell accuracies of CHEAP, FB-1, RESAMPLE-1 exactly;
  (1) the byte check above on 5 stored failures per model; (2) the fact block of FRESH+FB equals FB-1's fact lines for that
  row (string equality); (3) smoke: each model x 2 tasks x 5 problems x both new arms through the production scorer.
- Budget: ~9 GPU-h (only visible-failure rows x 3 arms x 3 seeds); executor $15.
- Where (D-055): gpu-server + gs11 queue (driver_p.sh / driver_h.sh) + Slurm --exclude=n46,n62,n63,n64,n85; GPUs with < 1 GB used.
- Actions: win -> the repair step becomes "re-solve with facts" for the named (model, task) pairs; slides show FRESH+FB
  beside FB-1 and RESAMPLE-1; hold -> named pairs only; kill -> FRESH+FB is not deployed; whether weak models use facts is read only
  from the fact-use contrast, and whether the code anchors only from the code-anchoring contrast.

```predictions
- {role: win, metric: models_winning, group: fresh_fb, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: cells_not_futile, group: fresh_fb, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted): fact-use contrast on informative-fact attempts in every cell (KILL = not deployed,
not "facts unused"); FRESH+FB+CODE arm isolates seeing the failed program; Qwen3 primary hull includes the E-0243 policies.
- Revision 1: 2026-12-07, the three fixes above, before any data.

Review 2 (Codex, 3 blocking, all accepted as proposed): exact boundary rule for all-zero cells; E-0243 policies replayed
on Nemotron into its hulls; hypothesis restricted to the two separate effects (no FRESH+SYM+CODE arm).
- Revision 2: 2026-12-07, the three fixes above, before any data. Locked after review 2 (fixes as the reviewer proposed).

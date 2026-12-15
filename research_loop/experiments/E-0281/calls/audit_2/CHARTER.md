# Research Charter — POSTECH NLP: LLM math computation and proof parts

> Adapted 2026-12-02 from ai-research-loop-template (engine 0.2) for the active /goal. Changes are logged in `process/CHANGELOG.md`.
> Highest priority for both agents. The goal text itself is quoted in §1 and stays authoritative.

## 1. Goal
<!-- Organized into 1.1-1.4 at kit 97ddc0c (2026-12-13); old text kept word for word in 1.1-1.2; user words in process/goal_sources.md (G-ids). Clauses citing G-16..G-21 updated 2026-12-13 (kit cc6bce0, directives consolidation; process/CHANGELOG.md). -->
### 1.1 Main goal
**Restated by the user (2026-12-03): increase or maintain accuracy while reducing cost (tokens) in solving math problems with LLMs. This covers both computation and proof.** Every method is judged on the accuracy–tokens trade-off against measured recent baselines, in the standard no-check setting (§3a). (G-1)
- The point of the idea-1 method is giving the model accurate, checked information (G-14).
- Idea-1 method (FACT): solve once; on a visible failure re-solve without the failed code, with checked facts on the failing call
  (verified signatures, accepted argument forms, usage; no up-front card, no names-only facts) (G-18, G-19). Rounds: E-0258 ran up
  to 3 (G-19); new runs use one repair (D-054; user 12-14, D-108).

**Deliverable components** (kit 616e7e0; filled 2026-12-13, shown to the user once):
- D1 (G-7, G-8, G-11, G-12): one idea-1 table, FACT vs baselines per task x model on small general models (accuracy, in+out
  tokens, paired intervals) — acceptance: every cell measured — done (E-0258 results/medium; code at nlp/code).
- D2 (G-9): recent-research baselines — acceptance: the closest recent method (EvoR, EMNLP Findings 2024) measured in the same
  loop, or a written reason it cannot be — missing: EvoR not run (DAG++ only) — open.
- D3 (G-9): failure analysis of small models — done (E-0258 secondary, E-0260).
- D4 (G-13, G-14): evidence for the story "code fails on APIs absent from training; checked facts fix it" — acceptance:
  failures and the FACT-minus-FRESH gain concentrate on APIs the model saw least, against a control — missing: no measure
  of API exposure; information effect shown only on Qwen MAMO / OptiBench — open.
- D5 (G-10, G-20): natural-language baselines — closed (no more text-only runs, G-20).

### 1.2 Areas
The project has three parts:
- **Part A — answering.** Inference-time methods.
- **Part B — RL training.**
- **Part P — proofs.** Mainly hard natural-language proofs (competition / olympiad-style), with Lean optional. Part P is entirely ours. The teammate is no longer a consideration (user 2026-12-03): no boundary, hand-off or hidden-test constraints shape Part P.
  - **Part P main line = the formal track (user 2026-12-05: "we can extend his jobs as main of our proof part").** The teammate's Lean route (model-written formal statement -> guard -> faithfulness audit -> symbolic search -> certificate -> Lean; read-only at ~/SJ/POSTECH/nlp_side_ro/side, summary in context/teammate_formal_pipeline.md), extended by us, is the headline of Part P. Lean verification is the accepted check for this track (this overrides §3a's no-check default for Part P only); the open problems are faithful statement translation without a reference, at low token cost, and scaling the task set beyond the teammate's 3-5 development theorems. The natural-language proof work becomes secondary: baselines (T17) and judge calibration against Lean ground truth (T19). Reuse by copying and citing; never edit the teammate's branch.
- **Idea 1 (OR program synthesis with tool feedback; the work of 12-06 to 12-08).** One consolidated method, fixed tasks and
  models, our method and the baselines in every cell, missing cells measured (G-7, G-8); failure analysis of small models and
  comparison with recent research (G-9). Target = small models, run first (G-9, G-11, G-12). Specialist / trained OR models
  are not considered: the story is training-free use of tools absent from training, on general models (G-13).
  - Silent wrong answers (G-23, user 12-14): after FACT, the residual is programs that run and print a wrong answer
    (mostly formulation errors; NBS covers only 13-81% of them, E-0265 p1). Find methods that fix them, from related
    research, through the kit process; two-sample agreement already failed here (E-0232 KILL, E-0243 AGREE, E-0214).
  - Persistent failures (G-25, user 12-15): units still wrong after FACT rounds 3-7 (E-0273 / E-0278 / E-0281). Analyse
    what they are (invented API calls that survive the fact, runtime errors, silent wrong formulations; per task x model)
    and find methods that fix them, through the kit process (analysis -> batch -> gate).

### 1.3 How work is chosen
- New work extends the project's earlier positive results first (G-4).
- STOPPED 2026-12-08 (D-099 / D-100); resumed 2026-12-13 on gs07 for two follow-ups of E-0258 the user picked (G-21; D-103):
  E-0262 solver-status trigger + status facts (P4), E-0263 THINK + one fact re-solve (P2). P1 (API exposure) a test on stored
  rows only; EvoR comparison (P3) parked (G-21).

### 1.4 Rules the user set for the research
- No check is the standard setting (§3a, §3e); decisions on the accuracy–tokens trade-off against measured recent baselines (§4).
- Idea-1 tables carry natural-language (no code, no tool) baselines of the same models (G-10; measured once in E-0237, no further
  text-only runs or baselines, G-20) and recent-research baselines (G-9).
- Konig (Part P formal): search over the given base only — exactly Basic.lean and its import closure + the teammate's 15 rules, no
  other Mathlib modules (G-5 as narrowed by G-16) — no project-written lemma library, no method that widens the problem (G-17); the estimand is the 16 lemmas, how
  many are proved and at what cost (G-5, G-6).

Research follows Observation → Gap → Hypothesis → Falsification → Minimal PoC. Every hypothesis has a mathematical model. Claude and Codex review each other.

## 2. Mode
**discover**: find research gaps and test methods that close them. There is no single fixed problem.

## 2b. Weak for this project
<!-- Patterns that look like research here but are not (the value gate and the scouts read this). Drafted by the PI 2026-12-06 from the records; the user confirms (decisions.jsonl D-theses). -->
- Porting an earlier recipe to a new domain and calling it a method (E-0222 name cards; E-0224 verifier on proofs).
- Re-measurement / confirmation runs and larger panels of a tested question (E-0223 at 650 theorems; E-0221 reserve).
- Supplying a project-written lemma library and crediting the method (E-0218 hand chains; E-0221 Lib221).
- Moving a stop / restart trigger or a threshold (E-0185 close@k; E-0212 restart point).
- Proposal rule (PROCESS.md, word for word): Never propose heuristic, incremental or superficial ideas (an easy test of an important question is welcome): a knob, threshold, prompt or pipeline tweak; a subset, stratum or variant of an earlier question; a re-measurement, more seeds or a larger run; an association read as a mechanism; a peripheral application. Propose only questions whose answer would change what the field believes or does. A method is not a tweak when its design follows from an established mechanism or a published failure and it is tested against the strongest existing method at matched cost.

## 3. Scope / Non-goals
- **In scope:**
  - Computation problem sets:
    - Project Euler (170)
    - OR word problems (2,596)
    - MathConstraint / MathConstruct (329 / 503)
    - fresh OEIS (309)
    - AIME
  - Proof work:
    - KIT-G dev G1/G2 in Lean 4 + Mathlib
    - T2
  - Models:
    - gpt-oss-120b / 20b (computation)
    - Goedel-Prover-V2-8B (proof)
  - Scope of work: inference-time methods, evaluation validity, theory of sampling / aggregation / verification.
- **Out of scope (agents must not propose these):**
  - Heuristic or incremental tweaks (prompt wording, threshold tuning, "add a step"); an easy test of an important question is welcome (kit 4ad6cc4).
  - Analysis-only or measurement papers as the end product (user 11-26: methods paper only).
  - Anything in `graveyard.jsonl` unless its `revive_if` condition is met.
  - Editing other sessions' files (paper/, PREREG_GRLO/IFRL, docs/progress/**).
  - 

## 3a. The standard case is NO CHECK (user 2026-12-02)
**The project's standard setting is no check:**
- no external verifier, grader, solver or Lean at answer time;
- no assumption that the model can build a meaningful test of its own answer.

The model has only the problem, its attempts and their traces. All methods, baselines and headline results are defined and reported in this setting.

Settings that use a check are **secondary extensions**. They are labelled as such and never presented as the main result:
- (i) an external checker;
- (ii) a self-built test.

In a setting (ii) run, the problems where no test could be built belong to the standard setting and are reported there.

Methods are compared with measured baselines on the accuracy–tokens trade-off in the standard setting. The baselines are one attempt, ASC-2, PHP, PROV2, DeepConf-style confidence and the earlier recipes.

## 3b. Two parts (user 2026-12-03)
- **Part A — answer (inference-time).** Methods that change how the frozen model produces, chooses or stops among answers. Examples: the gated second attempt, selectors, stopping rules. This is the work done so far (E-0001 … E-0047).
- **Part B — RL training.** Methods that change the model by reinforcement learning on math computation. Ideally the RL is label-free or no-check (standard setting §3a), e.g. rewards from agreement, consistency or self-generated signals rather than gold answers.
  - **Baselines measured on the same problems:** the untrained model, RL with gold-answer rewards (RLVR), and recent label-free RL / test-time RL, e.g. TTRL-style majority-vote rewards (TTRL, arXiv:2504.16084; 2603.02203 is tool-verification TTRL, a different paper).
  - **Report:** accuracy and tokens for each.
  - **Coordination:** the label-free grid RL work in docs/prereg/PREREG_GRL*, PREREG_GRLO and PREREG_IFRL belongs to the other (paper-extension) session. Part B reuses ideas only by citation and never edits those files.
- Both parts follow the same process: observation → gap → hypothesis → falsification → minimal PoC, Codex review, a measured-baseline comparison on the accuracy–tokens trade-off, and the no-check standard.
- Every proposal states which part it belongs to.

## 3c. Two tiers: pilots and confirmations (user 2026-12-03)
- **Pilot tier (default).** For new ideas: short design, measured baselines, the accuracy–tokens metric, a quick Codex pre-flight, then run, many in parallel on gpu-server GPUs 0–7 and Slurm GPUs. No claim changes.
- **Confirm tier.** Only for pilots that beat a measured baseline; full preregistration, power and audit.

## 3d. Merged plan and process rules (2026-12-03)
The merged plan is in host/rloop/review/MERGED_PLAN.md, produced from both independent reviews and both cross-reviews. Its process rules 1–8 bind every thread. In short:
- one executable accuracy–tokens comparison against the strongest baseline per unit of progress;
- fresh, fully logged data instead of historical recovery;
- a dry run before review;
- severity-classed reviews;
- never apply a rejected synthesis;
- charge every cost.

## 3e. What counts as a check (user 2026-12-03: "check is not impressive since no check is the normal case")
A **check** is any answer-time step that judges or verifies a candidate. Examples:
- an external verifier, grader, solver or Lean;
- a self-written test;
- **the model judging its own or other candidates** (LLM-as-judge, self-verification, knockout / GenSelect selection, proof graders).

Methods that need a check are secondary extensions, never the headline. The **headline methods** use no check. They change how the model **generates**: decoding, stopping or restarting on generation-side signals (length, completion, token statistics), budget allocation, hints, or a model **trained** (Part B) to be more accurate per token. Checks may be used **offline** only, to measure accuracy during development or to build training data.

**Consequence for Part P (natural-language track, secondary since 2026-12-05):** proof selection by self-judging (SKO / GenSelect) is a with-check comparator only. Part P's headline must be a no-check generation method, e.g. a budgeted proof-generation policy trained offline, or generation-side stopping or restarting, evaluated offline on human-graded proof sets.

## 4. Baseline (S0 calibration target)
- **Computation.** Progressive-Hint Prompting (arXiv:2304.09797) on OR / Euler / MathConstraint, measured in E-0001. Also the plain multi-sample, plurality and self-verification-gated sampling rows in the record.
- **Proof.** Goedel-Prover-V2-8B whole-proof sampling, ×8, 16k, card prompt, on KIT-G dev (E-0002). Also APOLLO-style single-hole repair (arXiv:2505.05758), as BLOCKER, E-0022.
- **Required recent baselines (user 12-04: "you must set baselines with recent research and compare with them").** Every Part's headline comparison includes measured rows of these, on the same problems, seeds and token accounting as ours (a missing one is a stated gap, not a silent omission):
  - Part A (frozen model, no check): one attempt; ASC/ESC; short-m@k (arXiv:2505.17813); DeepConf online (arXiv:2508.15260); early exit EAT (arXiv:2509.26522) or ThinkBrake (arXiv:2510.00546); budget forcing s1 (arXiv:2501.19393); PHP (older, kept for continuity).
  - Part B (training): untrained model with the best frozen decoding (forced close / early exit above); length RL L1-LCPO (arXiv:2503.04697) or ShorterBetter; SelfBudgeter (arXiv:2505.11274); TTRL majority reward (arXiv:2504.16084); gold-answer RLVR as the label-using reference.
  - Part P (proofs): one long attempt at matched tokens; generate-then-self-verify in the DeepSeekMath-V2 style (arXiv:2511.22570); best-of-n with a generative verifier (arXiv:2511.13027); SPLIT allocation (arXiv:2610.23255) for any generate-versus-verify split.
- **Metric (user 12-02, repeated 12-04: no fixed-price score).** The decision is made on the accuracy–tokens trade-off. Each arm is one point (accuracy, mean tokens with every stage charged) beside the measured baselines and their matched-cost mixtures (randomizing between two baselines), which form the baseline frontier. A method wins only if it lies above that frontier: higher accuracy at matched tokens, or fewer tokens at accuracy within a non-inferiority margin stated in the prereg, each with a paired interval. There is no fixed token price. If a scalar is shown, it is the break-even price range: the token prices λ for which the method beats each baseline. U = 100·acc − 0.5·ktok is retired as a decision metric; earlier results stated in U are re-read as (Δaccuracy, Δtokens).
- **Calibration.** Passes when Codex's import audit passes E-0001 and E-0002 (`experiments/E-000{1,2}/audit.json`).

## 5. Resources & Constraints
- **Compute.**
  - gpu-server: all GPUs 0–7 (user 12-03), via container sj_nlp and lanes (`host/gpu-server/enqueue.sh`).
  - Slurm CPU for Lean (`--wrap`, never docker cpu_job.sh).
  - The Slurm GPU partitions may be used.
- **Budget.** No total GPU-hour or $ budget (user 12-11, G-15; the provisional gpu_h_cap 300 line was removed 2026-12-13). The per-experiment cap below stays.
  - Max per single experiment: 16 GPU-h unless a stated detectable effect justifies more (research standards: hypothesis + falsifier before > 8 GPU-h).
  - **Use the GPUs (user 12-05: "why are you conservative using gpus?").** GPU-hours are not the scarce resource (22.8 of 300 used by 12-05). Keep every usable gpu-server GPU busy and add Slurm RTXPro6000 GPUs through parallel shards. Prefer fresh generation over replays of old stored banks whenever fresh data decides the question better (more problems, new baselines, online methods). Split every full GPU run into independent shards submitted together (Slurm / gs lanes; the engine command once named here is retired, D-014). Size runs by the precision the decision needs, not by a wish to save GPU-hours.
  - **Focus on small models (user 12-05: "note that you could focus on small models").** New experiments use small models by default (Qwen3-4B / Qwen3-8B, gpt-oss-20b): they fit the less crowded Slurm cards (profiles gpu24, gpu48, gpu_a6000), allow more seeds and problems per GPU-hour, and match the formal track's teammate model (Qwen3-4B). Use gpt-oss-120b only when the question needs it (e.g. continuing an existing 120b panel), and say why in the prereg.
- **Cycle.** 4 h (kit default, e2889b2: wall clock from submission to a readable result per run; a longer value needs a reason).
- **Data.** ~/SJ/POSTECH/nlp_data (never committed), stored rows under results/ and the NAS mirror.
- **Environment.**
  - Codex runs with `codex exec -m gpt-6-astra -s read-only -C <nlp> --ephemeral -o <file> - < <prompt>`.
  - There is no `claude` CLI on this host, so this session plays the Claude role. The engine is used for the ledger, validation, citation verification and status (see `process/ADAPTATION.md`).

## 6. What we already know (tacit knowledge, up to 2026-12-02)
- **Evaluation defects carry much of the apparent signal.**
  - OR: a last-number grader; 20/40 sampled wrong answers are gold or grader defects (E-0005, E-0006).
  - MathConstruct: statement/checker mismatches. Verifier AUROC goes from 0.44 to 0.83 after the grading fix (E-0004).
  - Fresh-OEIS: the prompt omits referenced definitions. Adding them gives +20 points on 55/309 (E-0011).
  - These are the main positive findings so far.
- **Hints act through adoption, not better computation.**
  - The PHP gain on Euler comes from fallback copying of the hint plus adoption.
  - A wrong hint helps through "any number", not closeness (E-0013, E-0014).
  - Lossy constraints add about 0 (E-0015).
  - P-PHP is consistently about +1 U but underpowered (MDE ≈ 4.7 U at n = 170; E-0015, E-0016).
- **Provenance** (the answer value printed by the session's own code) predicts correctness beyond difficulty only on Euler (+0.057 nats). Beyond agreement multiplicity it adds +0.016 nats (E-0017, E-0018). Execution-weighted consensus is known (arXiv:2603.02203).
- **Theory attempts that failed:**
  - Zero-inflated vs plain beta-binomial: **not distinguishable** with 3 seeds under the registered refit bootstrap (E-0012, corrected 12-02). The earlier "zero mass refuted" is withdrawn.
  - Moment-LP bounds were too wide.
  - The adoption mixture model fails calibration.
  - Computational distance does not predict the Euler residue.
- **Proof:**
  - Conditional certificates prove Γ → Q, not Q (E-0021).
  - Single-hole repair closed 0/30. 15/30 holes are false, and the 15 true ones carry the whole difficulty (E-0022).
  - Failing obligations: 72% of multi-hole obligations are standalone false, but 21/40 sit downstream of an earlier false claim. Only 8/40 are false in a consistent context (E-0023, re-labelled 12-02).
  - The unit of error is the attempt's **first** false claim; false steps cascade.
  - NUMHINT is running (E-0024).
- **Process failures to avoid** (Codex G1 critique):
  - Attributing gains before repairing graders.
  - Treating extraction coverage or compliance as science.
  - Treating conditional certificates as proofs.
  - Rediscovering published theory.
  - Promoting non-significant contrasts into mechanisms.
  - Treating continuation seeds as population replication.
  - Claiming more novelty than the cited work allows.

## 7. Success criteria for this charter
At least one method claim of kind `solution` that is `supported` by an audited, preregistered experiment. It must beat the strongest measured recent baseline on U with a paired CI excluding 0, on at least two problem families or a proof population. The gap behind it must be cross-reviewed and verified against the closest work in `refs.jsonl`.

## 8. Direction-level kill criteria
Two consecutive retros, both models independent, conclude that no reachable gap remains on these problem sets with the available models. In that case, propose a direction change to the PI (blocking).

## 9. Human checkpoints
- **Blocking:**
  - A direction kill or pivot.
  - Changes to gates, budgets or decision rules.
  - Confirming a key positive result.
- **Non-blocking (notify and continue):** everything else. `human_timeout_h` = 0, because the user said "decide, don't ask".

# Research Charter — POSTECH NLP: LLM math computation and proof parts

> Adapted 2026-12-02 from ai-research-loop-template (engine 0.2) for the active /goal. Changes are logged in `process/CHANGELOG.md`.
> Highest priority for both agents. The goal text itself is quoted in §1 and stays authoritative.

## 1. Goal
**Restated by the user (2026-12-03): increase or maintain accuracy while reducing cost (tokens) in solving math problems with LLMs. This covers both computation and proof.** Every method is judged on the accuracy–tokens trade-off against measured recent baselines, in the standard no-check setting (§3a).

The project has three parts:
- **Part A — answering.** Inference-time methods.
- **Part B — RL training.**
- **Part P — proofs.** Mainly hard natural-language proofs (competition / olympiad-style), with Lean optional. Part P is entirely ours. The teammate is no longer a consideration (user 2026-12-03): no boundary, hand-off or hidden-test constraints shape Part P.

Research follows Observation → Gap → Hypothesis → Falsification → Minimal PoC. Every hypothesis has a mathematical model. Claude and Codex review each other.

## 2. Mode
**discover**: find research gaps and test methods that close them. There is no single fixed problem.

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
  - Heuristic, easy or incremental tweaks (prompt wording, threshold tuning, "add a step").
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

**Consequence for Part P:** proof selection by self-judging (SKO / GenSelect) is a with-check comparator only. Part P's headline must be a no-check generation method, e.g. a budgeted proof-generation policy trained offline, or generation-side stopping or restarting, evaluated offline on human-graded proof sets.

## 4. Baseline (S0 calibration target)
- **Computation.** Progressive-Hint Prompting (arXiv:2304.09797) on OR / Euler / MathConstraint, measured in E-0001. Also the plain multi-sample, plurality and self-verification-gated sampling rows in the record.
- **Proof.** Goedel-Prover-V2-8B whole-proof sampling, ×8, 16k, card prompt, on KIT-G dev (E-0002). Also APOLLO-style single-hole repair (arXiv:2505.05758), as BLOCKER, E-0022.
- **Metric.** U = 100·acc − 0.5·ktok, with every stage's tokens charged. Accuracy and utility are both reported: both efficiency and accuracy count.
- **Calibration.** Passes when Codex's import audit passes E-0001 and E-0002 (`experiments/E-000{1,2}/audit.json`).

## 5. Resources & Constraints
- **Compute.**
  - gpu-server: all GPUs 0–7 (user 12-03), via container sj_nlp and lanes (`host/gpu-server/enqueue.sh`).
  - Slurm CPU for Lean (`--wrap`, never docker cpu_job.sh).
  - The Slurm GPU partitions may be used.
- **Budget.** gpu_h_cap 300 is provisional and set by Claude, because the user said the 24-hour limit does not apply. Changing it needs the PI.
  - Max per single experiment: 16 GPU-h unless a stated detectable effect justifies more (research standards: hypothesis + falsifier before > 8 GPU-h).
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

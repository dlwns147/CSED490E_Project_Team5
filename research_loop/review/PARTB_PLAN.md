# Part B plan, merged from Claude's and Codex's independent views (2026-12-03)
Sources: rl_tradeoff_codex.md and small_models_codex.md (Codex); Claude's answers in the session.

- **Objective.** Minimise cost subject to accuracy ≥ baseline − 1 point. Train with reward Y − λ·T/1000 plus a KL term, with λ ∈ {0, 0.005, 0.02}. Each policy is selected on validation and evaluated on held-out test data. A budget-conditioned policy (one model, a whole frontier) comes later; it is close to L1 (arXiv:2503.04697).
- **Rewards.** Offline gold rewards are honest: "offline correctness-supervised RL, checker-free inference". Label-free rewards (termination-controlled shortness; majority vote minus cost) are research arms. Majority vote is unreliable on MathConstruct, where valid constructions differ as text.
- **Cost.** Report all of:
  - accuracy;
  - raw input and output tokens;
  - active-parameter tokens Σ P_active·(T_in + T_out);
  - GPU-seconds and latency p50 / p95;
  - training cost kept separate, with a break-even number of queries.

  Active parameters: Qwen3 0.6 / 1.7 / 4 / 8B; gpt-oss-20b 3.6B; gpt-oss-120b 5.1B. So Qwen3-4B is only about 22% cheaper per token than gpt-oss-120b, and Qwen3-8B is not cheaper.
- **Baselines at matched cost.**
  - The frozen base model with token caps.
  - Gold RL with and without a length penalty.
  - ShorterBetter (arXiv:2504.21370), L1, QLPO (arXiv:2607.21793), TTRL (arXiv:2504.16084).
  - RESTART and short-m@k (arXiv:2505.17813) on the base model.
  - Frozen gpt-oss-120b and gpt-oss-20b.
  - Random small / large routing at matched cost.
- **Small models.**
  1. Screen with no training: about 64 audited problems per computation set plus 32 hard proofs (graded offline). Arms: Qwen3-0.6B / 1.7B / 4B / 8B and gpt-oss-20b / 120b.
  2. A small→large cascade that escalates on generation-only signals: no finish within the budget, repetition, token entropy. Gates are frozen on development data. Escalation restarts from the problem. Closest work: arXiv:2404.10136, 2508.15260, 2305.05176. A confidence cascade alone is a baseline, not a novelty claim.
  3. Train the most promising small model: teacher SFT, then matched-budget gold RL against gold RL with a cost term. Evaluate it standalone and inside the cascade.
- **PoC order.**
  1. A 10-row dry run.
  2. The small-model and cascade screen (replaying stored generations where possible).
  3. A Qwen3 reward screen: 64 problems × 8 rollouts.
  4. Four RL arms under one compute cap of 16 GPU-h each.
- **Targets.** At least 15% fewer tokens, or at least 20% lower serving cost, with an observed accuracy loss of at most 1 point. Confirmation follows separately.
- **Kill if:**
  - it does not beat the capped base model, RESTART or matched-cost random routing;
  - the savings come from invalid answers or abandoned hard problems;
  - the gain disappears on held-out families;
  - frozen gpt-oss still dominates;
  - valid proofs are near zero (no proof RL at that size).

## Decision (operator, 2026-12-03): use smaller models, but the right ones
**Yes, small models become a first-class axis**, chosen on compute (active parameters × tokens), not on nominal size:
- **Deployment candidates:**
  - gpt-oss-20b (3.6B active): same family and format as our 120b runs, so it drops into the pipeline;
  - Qwen3-1.7B and Qwen3-4B.
- **Not Qwen3-8B as a "cheap" model.** Per token it is not cheaper than gpt-oss-120b (5.1B active). It stays only as an RL capability reference.
- **The RL training target (T06)** is Qwen3-4B, plus Qwen3-1.7B if the screen shows any correct solutions. The baseline to beat is frozen gpt-oss-120b, alone and with RESTART, at matched compute.
- **Cascade:** gpt-oss-20b (or Qwen3-4B) answers first. Escalate to gpt-oss-120b only on generation-side signals (no finish within the budget, repetition). This is a no-check method, compared against random routing at matched cost.
- **Proofs (Part P):** small models enter only after the capability screen. If valid-proof yield is near zero at 4B, Part P uses gpt-oss-120b / 20b.
- **First run:** the no-training screen on Euler, MathConstruct and OR, with fully logged generation and costs measured per model.

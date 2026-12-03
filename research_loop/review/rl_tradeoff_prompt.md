Question from the user (Part B, RL training): "for rl part, this should consider accuracy / cost trade off — how do you think?"

Context:
- host/rloop/CHARTER.md: §1 objective; §3a / §3e no-check standard. The trained model answers with no check; offline graders are allowed for training rewards and measurement.
- host/rloop/review/MERGED_PLAN.md (Part B).
- host/rloop/pilots/P01/README.md: the shortness-reward screen found within-problem Cov(correct, shortness) ≈ 0 on Euler and OR and +0.010 on MathConstruct.

Project root: ~/SJ/POSTECH/nlp. Answer independently and concretely:
1. **Objective.** How should RL training trade accuracy against token cost? Give the objective mathematically. Options include a Lagrangian with a token price λ, a constrained form (minimise E[tokens] subject to accuracy ≥ baseline − ε), or learning a whole frontier (a budget-conditioned policy). Say which you recommend and why, given that answers are produced without any check.
2. **Rewards without labels versus with offline gold.** What is honest in our setting? Offline gold rewards are allowed for training. What does a label-free reward add?
3. **Failure modes.** Length hacking, truncation and early abandonment, accuracy collapse on hard problems, a train/test cost mismatch. How do you detect each?
4. **Evaluation.**
   - Compare frontiers, not points: sweep the budget or λ.
   - Baselines: the untrained model with a token cap, ShorterBetter / L1 / length-penalty RL, gold RLVR, TTRL-style majority reward, and inference-time methods such as RESTART on the base model, at matched cost.
   - Count training cost separately from deployment cost.
   - Verify closest work by search (exact titles and arXiv ids; mark anything unverified).
5. **The minimal PoC.** Model, data, arms, budget, the prediction, and what kills it.

6. **Smaller models (the user added this).** How should model size enter the cost? For example, cost ∝ active parameters × generated tokens, alongside tokens alone. Questions:
   - Is a small RL-trained model (Qwen3-0.6B / 1.7B / 4B / 8B) better per unit cost than the larger untrained model (gpt-oss-120b, 5.1B active) on our sets?
   - What do no-check small-to-large cascades look like? The escalation signal must come from generation only, e.g. no completion within a budget.
   - Which PoC would show this cheaply?

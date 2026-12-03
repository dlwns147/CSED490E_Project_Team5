**What changed.** The Part B question is now split into six testable explanations. Each is stated as separate changes in accuracy, finish rate and the accuracy of finished attempts, after the other model showed that the single ratio we proposed mixed these up.

**Question.** If label-free efficiency training of Qwen3-4B on MathConstruct (constructive math problems) saves tokens, where do the savings come from? And does it beat simply giving the frozen model a smaller budget or its non-thinking mode?

**Result.** In a 10-attempt dry run of the untrained model, 6 attempts hit the 16,384-token cap and all 3 attempts that finished with an answer were correct. Six competing explanations:
1. a finish-only reward moves runaway attempts into the model's own accurate finishing modes;
2. training teaches the model to stop early and guess;
3. a shortness reward changes which finished answers survive, so precision moves with how shortness relates to correctness;
4. nothing is gained beyond the frozen model's built-in modes and budgets;
5. the length change appears even when rewards are shuffled within each problem;
6. continuing capped attempts rarely produces correct answers.

**Why we think so.** Reasoning only, plus an unaudited 10-row dry run and verified papers on mode switching, budget forcing and optimizer length bias.

**What would prove it wrong.** Each explanation predicts a different sign or size of the precision change among finished attempts, a different length pattern, or a different result from the shuffled-reward arm.

**Disagreements.** None remaining. All six review issues were accepted, and the escalation about switching the training model was withdrawn until a matched comparison exists.

**Next.** Design the frozen frontier (non-thinking mode, forced answers at 2k to 16k tokens, roughly 3–4 GPU-hours, unmeasured), then one matched training experiment with four reward arms (planning estimate 3–6 GPU-hours per arm).

_Written by claude, checked by codex — not approved by the review (codex); read with care._

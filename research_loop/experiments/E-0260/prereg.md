# E-0260 · What the extra thinking tokens are spent on (Qwen3-8B, descriptive; user request 12-08 "think 를 쓰면 어떤 내용이 더 늘어나는지")

- Type: descriptive (no decision rule). Model Qwen3-8B, E-0239 / E-0258 harness (P_FREE prompt, sampling, sandbox, strict reader),
  seed 1, the first 20 eval problems of each of the five tasks (eval_ids order), CHEAP and THINK on the same problems with the
  full reasoning text and final text kept (POC_KEEP_THINK).
- Analysis: split each THINK reasoning into paragraphs; label each paragraph (keyword rules first, ambiguous ones by an LLM
  reader that does not see gold): restate / formulate (variables, constraints, objective) / hand-solve (arithmetic, enumerating
  values) / API-code planning (library calls, syntax) / verify-recheck ("wait", "double-check") / switch approach / other.
  Report token share per label per task; contrast problems THINK solves that CHEAP fails (by CHEAP failure type) vs others.
- GPU: one lane (one GPU, ~10-15 min) queued when GPUs are free (user: "gpu 남으면 해"). Code: E-0258 code copy + keep flags.

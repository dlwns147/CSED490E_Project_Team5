# Literature map: self-debugging, EvoR, solver feedback, OR program synthesis

1 papers (newest 2025-09); showing 1. Ids listed here need not be searched again.

- arXiv:2509.22979 (2025-09) OptiMind
  - result: Trained gpt-oss-20b + hint library + up to 5 turns solver-feedback revision; base gpt-oss-20b 5 turns no hints Mamo-Complex 86.8 / OptMATH 81.5 (cleaned)
  - assumption: error-class hints transfer (Qwen3.5-9B)
  - endpoint: cleaned MAMO-C, OptMATH, IndustryOR
  - open: multi-turn solver feedback baseline; hint library usable training-free

## Searches already made

- LLM self-debugging sample input output example in problem statement execution feedback retry decision value of information restart -> Example-triggered retry is known in code generation. The open delta is the matched-token decision in single-answer tool-assisted math with a no-check fallback.

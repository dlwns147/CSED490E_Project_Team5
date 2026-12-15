# Literature map: NED-Tree, LinearizeLLM, IR2Solve, ASTOR, SyntAGM

6 papers (newest 2026-10); showing 6. Ids listed here need not be searched again.

- arXiv:2610.26819v2 (2026-10) ASTOR: Benchmarking and Improving Autoformulation for Soft-Constraint Optimization with a Formal Grammar
  - result: Table 6 gives 68.5% versus Codegen's 72.8% on LogiOR and 87.6% versus 87.2% on NLP4LP.
  - assumption: One request produces a quantified AST under a benchmark contract, followed by deterministic compilation.
  - endpoint: Executed solution accuracy under the benchmark evaluator.
  - open: Whether source-derived binding and grounding add value beyond an ordinary quantified AST on small frozen models at matched tokens.
- arXiv:2608.02641 (2026-08) IR2Solve
  - result: GPT-4o, one call: NL4Opt 86.4, IndustryOR 64.3, EasyLP 97.4, ComplexLP 70.3, NLP4LP 90.4, ReSocratic 86.6%; ablation on 153 IndustryOR+ComplexLP: direct code 7.2 -> IR 35.9 -> +scalar instruction 57.5 -> +deterministic verifier 68.6%; 1,603 tokens/instance vs SAC-Opt 22.9x
  - assumption: finite LP/MILP; one frontier model
  - endpoint: objective-correct on six cleaned benchmarks
  - open: compiler vs LLM-compiler not isolated; no nonlinear coverage; no small models; IR contrast bundles schema, prompt and path
- arXiv:2604.01588 (2026-04) NED-Tree
  - result: 72.51% average accuracy over 10 benchmarks (abstract); new NEXTOR nonlinear benchmark
  - assumption: nonlinear terms decomposed by the model into solver-compatible sub-elements
  - endpoint: accuracy on OR benchmarks
  - open: models, cost and baselines not read (abstract only)
- arXiv:2510.15969v2 (2026-02) LinearizeLLM: An Agent-Based Framework for LLM-Driven Exact Linear Reformulation of Nonlinear Optimization Problems
  - result: At composition depth 3 or greater, Gemini 2.5 Flash LinearizeLLM achieved 73.33% overall success, versus 13.33% for the Pyomo pipeline and 6.67% for the one-shot LLM route.
  - assumption: Input is already formulated in LaTeX. The 40 instances are selected for exact reformulability.
  - endpoint: Executed objective agreement on ComplexOR-derived and synthetic nonlinear instances.
  - open: Native MINLP and direct compiler ingestion of the same generated expression tree at matched cost.
- arXiv:2601.17670 (2026-01) SyntAGM (PyOPL, compiler-in-the-loop)
  - result: gpt-oss-20b NL4Opt 61.6% vs CoE 69.1% at ~10k vs ~75k tokens; grammar in prompt (not constrained decoding); compile-passing models still wrong 2.4-41.6%
  - assumption: LP/MILP only; LLM judge for alignment
  - endpoint: objective accuracy
  - open: undeclared-symbol and nonlinear failures left to revision loops
- arXiv:2510.15969 (2025-10) LinearizeLLM
  - result: Gemini 2.5 Flash agents OSR 78.9/66.7/73.3 at nonlinear depth 1/2/>=3 vs one-shot 10.5/9.1/6.7 vs pyomo.gdp 22.8/15.2/13.3 on 40 instances (27 ComplexOR-derived)
  - assumption: an LLM must detect the pattern and choose the linearization; the Pyomo arm's code is LLM-written (RSR=CSR, 'syntactic' bottleneck)
  - endpoint: end-to-end optimal-value success
  - open: no rule-based rewrite from a typed IR; one LLM; 40 instances; token cost not matched

## Searches already made

- IR2Solve intermediate representation LLM optimization modeling deterministic lowering solver -> no small models; LP/MILP only; LLM-compiler vs deterministic compiler not isolated (§4.4)
- LinearizeLLM HTML v2: Pyomo baseline, models, Table 2 -> the 'deterministic' Pyomo arm is LLM-written code; no rule-based rewrite from a typed IR

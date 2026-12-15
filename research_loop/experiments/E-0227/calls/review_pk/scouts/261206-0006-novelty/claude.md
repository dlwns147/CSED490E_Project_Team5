# Novelty check: conjecture → refute → prove → reuse (Lean 4, bipartite matching / Kőnig)

**How the IDs were checked:** Every arXiv ID or venue below appeared as a result title on arxiv.org, a proceedings site (ICLR, ICML/PMLR, NeurIPS, Nature) or a conference page. I read abstracts and excerpts, not full papers. Items marked † were seen only in short excerpts, so read their methods before citing them.

## (a) LLM lemma or skill libraries that grow during proving
- **LEGO-Prover: Neural Theorem Proving with Growing Libraries** (ICLR 2024; arXiv:2310.00656).
  - **What it does:** In Isabelle, a prover pulls lemmas from a growing library of verified lemmas, and an "evolver" rewrites them to be more general. The library reached about 22.5k lemmas. Pass rate on miniF2F-valid went from 48.0% to 57.0%.
  - **How it differs:** There is no step that tries to refute conjectures before proving them. Token cost is not counted, and the task is miniF2F competition maths, not a fixed set of definitions.
- **Library Learning Doesn't: The Curious Case of the Single-Use "Library"** (arXiv:2410.20274) and **LLM Library Learning Fails: A LEGO-Prover Case Study** (arXiv:2504.03048; an ACL Anthology EACL 2026 copy also appeared in results†).
  - **What they do:** They examine LEGO-Prover's released logs. Lemma reuse is almost absent: no lemma is reused twice. Once compute cost is counted, the accuracy gain over simply re-prompting the model disappears. They publish token counts for all runs.
  - **How they differ:** This is the closest prior work for part (c), and it is a negative result. It contains no refutation filter and no new system.
- **DreamProver: Evolving Transferable Lemma Libraries via a Wake-Sleep Theorem-Proving Agent** (arXiv:2604.26311, April 2026).
  - **What it does:** A wake/sleep loop in the style of DreamCoder. The wake phase proves theorems and proposes lemmas; the sleep phase abstracts and merges them. Rarely used lemmas are evicted when the library is full. It reports about 48% fewer output tokens than an agentic baseline.
  - **How it differs:** It tracks tokens, but it compares against other systems rather than the same model and budget without a library. There is no step that filters conjectures for counterexamples.
- **Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving** (ByteDance; arXiv:2507.23726).
  - **What it does:** A Lean 4 prover that works lemma by lemma. A lemma pool stores proved lemmas and their dependencies. Its "Heavy" mode fills a pool with thousands of conjectures, tries each one and moves the proved ones into the lemma pool.
  - **How it differs:** This is the closest prior system to the "shared conjecture pool" part. Conjectures are filtered by whether they get proved and by relevance, not by searching small models for counterexamples. The pool serves one hard problem, not a fixed set of lemmas, and there is no same-budget comparison without the pool.
- **LeanAgent: Lifelong Learning for Formal Theorem Proving** (arXiv:2410.06209).
  - **What it does:** Curriculum learning plus a growing database of premises across Lean repositories.
  - **How it differs:** The growth is in training and retrieval data. The model does not propose its own conjectures.
- **STP: Self-play LLM Theorem Provers with Iterative Conjecturing and Proving** (ICML 2025, PMLR 267; arXiv:2502.00212).
  - **What it does:** In Lean, a conjecturer proposes statements and a prover tries them. The conjecturer is trained on conjectures that are "barely provable."
  - **How it differs:** Conjectures are training data, not a lemma pool used while proving. There is no counterexample filter, and costs are reported as training tokens.
- **Learning Formal Mathematics From Intrinsic Motivation (Minimo)** (arXiv:2407.00695; NeurIPS 2024).
  - **What it does:** Conjecturing and proving loop in dependent type theory, with conjectures sampled by type-guided decoding.
  - **How it differs:** It learns from scratch in toy domains, and conjectures are checked only for being well formed, not tested against models.
- **AlphaProof: Olympiad-level formal mathematical reasoning with reinforcement learning** (Nature 2025, DOI 10.1038/s41586-025-09833-y).
  - **What it does:** At test time it generates variants of a problem and trains on them with reinforcement learning.
  - **How it differs:** The variants feed training, not a shared lemma pool. There is no counterexample filter, and costs are in TPU time, not tokens.
- **CircuitProver: Agentic Lean 4 Theorem Proving with Reusable Circuit Proof Library for Hardware Verification** (arXiv:2607.27259)†.
  - **What it does:** A 2×2 ablation of library on/off in Lean 4, reporting output tokens. The library adds a little coverage (60 → 63 of 63 tasks).
  - **How it differs:** The library is curated, not built from conjectures, and there is no refutation step.

## (b) Counterexample or model-checking filters on LLM-proposed subgoals or conjectures
- **Beyond the Compile Check: Separating False from Unproven in LLM Conjecture Generation** (NeurIPS 2026, poster 168537; I saw only the abstract).
  - **What it does:** Generates 240 conjectures from axiom families. For the 120 that fail to compile, it negates the statement and searches for finite countermodels that Lean certifies: 31 are false, 89 stay unresolved. Proof automation closed none of the negated goals, so every refutation needed a concrete finite model.
  - **How it differs:** This is the closest prior work on finite-structure refutation. The refutation happens after proving fails, as a diagnosis. It is not a filter before proving, and there is no lemma pool, reuse or token comparison.
- **Mining Math Conjectures from LLMs: A Pruning Approach** (NeurIPS 2024 MathAI workshop; arXiv:2412.16177).
  - **What it does:** In group theory, the LLM writes GAP code that searches for counterexamples to its own conjectures; false ones are logged.
  - **How it differs:** The conjectures are informal, there is no formal proof, and nothing is reused.
- **Lemmanaid: Neuro-Symbolic Lemma Conjecturing** (arXiv:2504.04942).
  - **What it does:** In Isabelle, the LLM proposes lemma templates and symbolic tools fill them in.
  - **How it differs:** I found no clear sign that it filters conjectures with Nitpick or QuickCheck. It is not tied to a proving loop with a token budget.
- **arXiv:2603.19715** (LLM-guided proof search for seL4 in Isabelle)†.
  - **What it does:** Nitpick and QuickCheck discard candidate proof states that have counterexamples, and the LLM ranks the rest.
  - **How it differs:** It filters proof steps, not conjectured lemmas, and nothing is pooled.
- **IsabeLLM: Automated Theorem Proving Applied to Formally Verifying Consensus** (arXiv:2606.18098)†.
  - **What it does:** Nitpick counterexamples are fed back to the LLM because the model kept trying to prove false goals.
  - **How it differs:** The counterexamples repair proof attempts; they do not select lemmas.
- **Learning to Disprove: Formal Counterexample Generation with Large Language Models** (arXiv:2603.19514).
  - **What it does:** The LLM finds counterexamples and proves them in Lean 4.
  - **How it differs:** Counterexample search is done by the LLM and costs tokens. It is not a free, exhaustive enumeration, and there is no lemma pool.
- **Lemur: Integrating Large Language Models in Automated Program Verification** (ICLR 2024; arXiv:2310.04870).
  - **What it does:** A sound loop in which the LLM proposes invariant subgoals and model checkers (ESBMC, UAutomizer) check them. It is CEGIS-like in shape.
  - **How it differs:** The domain is program verification, not a theorem library.
- **Can LLM Aid in Solving Constraints with Inductive Definitions?** (arXiv:2603.03668)†.
  - **What it does:** The LLM proposes inductive lemmas, and a solver filters them for validity and usefulness.
  - **How it differs:** It works in constraint solving, with no Lean pool and no token comparison.
- **Prover Agent: An Agent-Based Framework for Formal Mathematical Proofs** (arXiv:2506.19923).
  - **What it does:** The LLM proposes auxiliary lemmas, which are then proved and checked in Lean. One prompt reportedly has the model try small cases first. Budgets are counted in LLM calls.
  - **How it differs:** Lemmas are used for one problem only. Small-case testing is done by the LLM, not by exhaustive enumeration.

## (c) Token-accounted comparisons of library reuse against per-problem proving
- **arXiv:2504.03048 and arXiv:2410.20274** (both above): the most direct prior work. With cost counted, the library shows no benefit, and lemmas are almost never reused.
- **DreamProver** (arXiv:2604.26311): reports token savings, but against other systems, not the same model without a library.
- **CircuitProver** (arXiv:2607.27259)†: a library on/off ablation with output tokens, in hardware verification.
- **Prover Agent** (arXiv:2506.19923): compares under a matched budget counted in calls, not tokens.

## Verdict: has the full combination been done?
**I found no paper that combines all of these:**
1. LLM conjectures stated over a fixed set of given definitions;
2. exhaustive countermodel search on small finite structures, using no LLM tokens, run **before** proving;
3. surviving conjectures proved in Lean and added to a **shared pool reused across a fixed set of target lemmas**;
4. an accuracy-versus-tokens comparison against the same model and budget **without the pool**, with conjecturing tokens included.

**Closest neighbours, and what each covers:**
- **Seed-Prover** (2507.23726) has a conjecture pool feeding a lemma pool (3). It filters by whether conjectures get proved, not by finite refutation, and has no token comparison.
- **Beyond the Compile Check** (NeurIPS 2026) has Lean-certified refutation on finite models (2). It is run afterwards as diagnosis, with no pool or reuse.
- **arXiv:2504.03048 and 2410.20274** have the cost-counted comparison (4), and their result is negative: reuse is rare and the gain disappears.
- **LEGO-Prover and DreamProver** have growing libraries (3), without a refutation filter or a same-model, no-library token comparison.

I found no LLM or Lean work on bipartite matching or Kőnig's theorem, so the domain looks unclaimed.

**Risks for the claim:**
- **Each part exists separately.** The novelty is the combination and the cost-counted test, so the paper has to be framed that way.
- **The cost-counted test is the key claim, and prior work points against it.** The LEGO-Prover studies found library gains vanish once cost is counted. To test this properly, report how often pool lemmas are actually reused, and how many tokens conjecturing costs.
- **Gaps in what I read.** I read abstracts and excerpts, not full texts. Before submitting, check the full text of Seed-Prover's Heavy mode, the NeurIPS 2026 paper, and the items marked †.

Sources:
- [LEGO-Prover arXiv:2310.00656](https://arxiv.org/abs/2310.00656v3) · [ICLR 2024](https://iclr.cc/virtual/2024/poster/19499)
- [arXiv:2410.20274](https://arxiv.org/html/2410.20274v1) · [arXiv:2504.03048](https://arxiv.org/html/2504.03048v1) · [EACL 2026 pdf](https://preview.aclanthology.org/ingest-eacl/2026.eacl-long.163.pdf)
- [DreamProver arXiv:2604.26311](https://arxiv.org/html/2604.26311v1)
- [Seed-Prover arXiv:2507.23726](https://www.arxiv.org/abs/2507.23726)
- [LeanAgent arXiv:2410.06209](https://arxiv.org/abs/2410.06209)
- [STP arXiv:2502.00212](https://arxiv.org/abs/2502.00212v2) · [PMLR v267](https://proceedings.mlr.press/v267/dong25h.html)
- [Minimo arXiv:2407.00695](https://arxiv.org/abs/2407.00695)
- [AlphaProof (Nature)](https://www.nature.com/articles/s41586-025-09833-y/tables/1) · [Google Research](https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/)
- [CircuitProver arXiv:2607.27259](https://arxiv.org/pdf/2607.27259)
- [Beyond the Compile Check (NeurIPS 2026)](https://neurips.cc/virtual/2026/168537)
- [Mining Math Conjectures arXiv:2412.16177](https://arxiv.org/abs/2412.16177v1) · [NeurIPS 2024 workshop](https://neurips.cc/virtual/2024/98505)
- [Lemmanaid arXiv:2504.04942](https://arxiv.org/abs/2504.04942v4)
- [arXiv:2603.19715](https://arxiv.org/html/2603.19715v1) · [IsabeLLM arXiv:2606.18098](https://arxiv.org/pdf/2606.18098)
- [Learning to Disprove arXiv:2603.19514](https://arxiv.org/abs/2603.19514)
- [Lemur arXiv:2310.04870](https://arxiv.org/html/2310.04870v5)
- [arXiv:2603.03668](https://arxiv.org/html/2603.03668v2)
- [Prover Agent arXiv:2506.19923](https://arxiv.org/pdf/2506.19923)
- [LeanConjecturer arXiv:2506.22005](https://arxiv.org/pdf/2506.22005)

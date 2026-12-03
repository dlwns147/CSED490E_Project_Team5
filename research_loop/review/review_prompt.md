# Whole-project review (independent; the other model writes its own without seeing yours)

**Project objective (user, 2026-12-03).** Increase or maintain accuracy while reducing cost (tokens) when LLMs solve math problems, both computation and proof. There are three parts:
- **Part A:** inference-time answering.
- **Part B:** RL training.
- **Part P:** proofs. Mainly hard natural-language proofs (olympiad / competition style); Lean is optional; this part is OURS; the teammate is not a consideration.

The standard setting is NO CHECK: no external verifier at answer time.

Read:
- host/rloop/CHARTER.md;
- host/rloop/RESEARCH.md if present;
- host/rloop/knowledge/claims.jsonl and graveyard.jsonl;
- docs/prereg/PREREG_DIFF.md, especially the last ~600 lines (E-0035 … E-0100);
- host/rloop/pilots/P01/README.md and pilots/ideas_*.md;
- host/PROOF.md (last ~300 lines; proof work so far);
- host/proof/BOUNDARY.md.

Project root: ~/SJ/POSTECH/nlp.

Write, with evidence (cite E-ids / claim ids) and **checked related research**. Search to verify; give exact titles and arXiv ids; mark anything unverified.

1. **Honest assessment against the objective.**
   - What do we have that actually moves the accuracy–tokens frontier versus measured baselines? List each method with its numbers.
   - What is diagnostic noise?
   - What process failures cost the most time? Look at the stored-row diagnostics, preregistrations withdrawn at pre-flight, and the S1 loops.
2. **Related recent work per part.** Cover token-efficient reasoning, adaptive compute, early stopping, self-consistency variants, RL for reasoning efficiency (length penalties, label-free / TTRL-style RL), and natural-language proof generation and evaluation without a checker (e.g. proof graders, self-verification for proofs). For each part:
   - the strongest baselines we must measure;
   - what is already solved;
   - where the real gaps are.
3. **Part P plan.**
   - A concrete, non-heuristic research direction for hard NL proofs in the no-check setting, with a mathematical model.
   - How to measure accuracy without a checker during development: an offline judge or graded benchmark. Name candidate datasets and graders and verify they exist.
   - Baselines.
   - A minimal PoC.
4. **Part A and Part B next steps.**
   - Build on what worked (RESTART: +2.65 on fresh Euler; GATE-NC on MathConstruct; the shortness reward signal only on MathConstruct).
   - Give the 3 highest-value PoCs per part, each with: model, prediction, baselines, cost, kill criterion.
5. **Process changes for the loop.** Changes that would make it produce accuracy–tokens results faster, without weakening rigor.

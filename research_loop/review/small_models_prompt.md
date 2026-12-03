Follow-up from the user: "also consider using smaller models". Your earlier answer is host/rloop/review/rl_tradeoff_codex.md. Answer concisely and independently. Use search to verify closest work: exact titles and arXiv ids, and mark anything unverified.

1. How should model size enter the cost? For example compute ∝ active parameters × tokens, measured latency, or dollars. Report it alongside raw tokens.
2. For our sets (Euler, MathConstruct, OR; hard natural-language proofs), when would a small trained model be better per unit cost than a large untrained one? Candidates are Qwen3-0.6B / 1.7B / 4B / 8B, gpt-oss-20b, and gpt-oss-120b (5.1B active).
3. No-check small-to-large cascades: the escalation signal must come from generation only. What is the expected gain, and which prior work is closest?
4. The cheapest decisive PoC. Give the arms, the prediction and what kills it.

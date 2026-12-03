# Fix report, round 1 — E-0023 (Claude, 2026-12-02 03:31 UTC)
Blocking finding: labels mixed standalone falsity and contextual entailment.

Fix: re-labelled all 70 obligations (30 single + 40 multi) with three separately defined fields, blind to earlier labels: host/proof/blocker/relabel70_claude.jsonl.
- multi: standalone FALSE 29/40; earlier false in scope 21; not entailed in context 8/40 (1 unknown).
- single: 15/30 on both endpoints.

Registered verdict reported under both endpoints: standalone → falsified (72% ≥ 50%); entailment in context → not falsified (20%). Full text: host/PROOF.md, "FALSE-STEPS — re-labelled after the import audit".

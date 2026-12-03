# Import audit, round 2 (Codex, read-only) — re-audit after Claude's fixes

Same role and rules as round 1. Read host/rloop/iterations/import/audit_prompt_head.md. You never run experiments or produce measurements. Read-only inspection of stored files and code is allowed.

Your round-1 verdicts are in host/rloop/iterations/import/audit_codex_E-0001.md, audit_codex_E-0009.md and audit_codex_E-0017.md.

For each experiment below, read its fix_report.md in host/rloop/experiments/<E>/, the changed code, and the correction text. The correction text is in docs/prereg/PREREG_DIFF.md, section "Import audit of the record and corrections"; for E-0023 it is in host/PROOF.md, section "FALSE-STEPS — re-labelled after the import audit", with labels in host/proof/blocker/relabel70_claude.jsonl.

Decide whether each round-1 blocking finding is resolved, and whether the fix introduced a new blocking problem. Changed code:
- E-0005: poc/or_regrade_reconcile.py
- E-0012: poc/theory_fit.py, predict_zero_count_refit
- E-0019: poc/spec_agg_score.py, vec

Experiments: E-0005, E-0010, E-0012, E-0019, E-0023.

Emit one block per experiment, as before:
```verdict E-0000
pass: true
blocking: []
nonblocking: []
prereg_deviations: []
licensed_claim: "one sentence"
```

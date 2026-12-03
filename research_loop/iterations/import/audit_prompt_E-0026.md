# Audit (Codex, read-only): E-0026 result and the E-0001 OR row
Read host/rloop/iterations/import/audit_prompt_head.md. It sets your role and rules: you never measure; read-only inspection is allowed.

Inputs:
- host/rloop/experiments/E-0026/{prereg.md, results.md}
- poc/php_or_r.py and poc/or_reader.py
- your pre-flights host/collab/reviews/preflight_e0025_by_codex.md and preflight_e0026_by_codex.md
- docs/prereg/PREREG_DIFF.md, section "E-0026 PHP-OR-R — result"
- the lane scripts host/gpu-server/phr6.sh, phr7.sh, phr6b.sh, phr6c.sh

Stored rows are on gpu-server and are not readable here. Say so where it matters.

1. Audit E-0026 as before: prereg conformance, including the resume handling; correctness; fairness; claim scope.
2. Re-audit E-0001. Its round-1 blocking finding was that the OR row used defective grading. Does E-0026 now supply a valid OR row, so that E-0001 together with E-0026 passes as the project's calibration baseline (CHARTER §4)?

Emit `verdict E-0026` and `verdict E-0001` blocks in the round-1 format, each with licensed_claim.

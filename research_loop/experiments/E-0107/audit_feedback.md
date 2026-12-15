# Blocking issues from audit round 0

- Gold validation remains circular: experiment/results/grader_audit_adjudication.json:27 uses generated attempts matching the existing answer key to validate that key within a correctness-disagreement sample. Retain independent gold provenance or checked derivations tied to the exact specifications, and bound the decision impact of unresolved cases.

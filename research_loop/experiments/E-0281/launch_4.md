All three `launch_3` findings are resolved.

1. `smoke.sh submit` records the selection before submitting jobs, and `finish` requires that file. The reused GPU smoke is explicitly marked as retrospectively checked.
2. Selection validation requires every expected cell and seed key and rejects unexpected rows even for empty selections. The saved fixtures confirm both cases.
3. The manifest identifies the current code hash and traces the medium-effort E-0258 `raw_tmed` seed-1 rows through gpt-oss eligibility, scoring, and the promotion token limit. The THINK comparator is labelled a stored local variant.

```launch
ok_to_launch: false
code_sha256: 2977308cb980ef132721434a1920353b34387c40d7ff2f27902e0ed2991cca05
issues:
- {where: "prereg.md:Reviewed/Fix-checked", registered: "This pre-launch check requires a passing review_N or fixcheck_N entry in the locked prereg", computed: "Both entries say none. The smoke notes record the PI's baseline-brief exception under kit issue 261215-0057", flip: "The locked prereg lacks the sign-off required by this check", fix: "Run the fix check and record the passing fixcheck_N in the locked prereg"}
```
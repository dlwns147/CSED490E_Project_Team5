The smoke packet now shows matching prompt hashes, server input-token counts, and regrade flags against the stored E-0258 rows for FACT-1 through FACT-3 on both models. FACT-4 and FACT-5 are documented as new rounds, and the preregistration specifies the q8b serving settings and how to count context overflows. [Smoke reference matches](~/SJ/POSTECH/nlp/host/rloop/experiments/E-0273/calls/fixcheck_3/smoke.md:25)

```fix_check
issues:
- {issue: 1, status: "not applicable"}
- {issue: 2, status: "not applicable"}
- {issue: 3, status: "not applicable"}
- {issue: 4, status: "not applicable"}
- {issue: 5, status: "not applicable"}
- {issue: 6, status: closed, clause: "q8b serving for rounds 4-5: vLLM max-model-len 20480, gpu-memory-utilization 0.85 on RTX 3090 24 GB (E-0258 source: 40960 / 0.92, which does not fit 24 GB with the Qwen3-8B weights), part of the same local variant; any prompt over 20480 tokens is a counted `context_overflow` no-output row, reported per task x seed x round."}
- {issue: 7, status: "not applicable"}
- {issue: 8, status: "not applicable"}
- {issue: 9, status: "not applicable"}
ok_to_lock: true
```
```fix_check
issues:
- {issue: 1, status: "not applicable"}
- {issue: 2, status: "not applicable"}
- {issue: 3, status: "not applicable"}
- {issue: 4, status: "not applicable"}
- {issue: 5, status: "not applicable"}
- {issue: 6, status: partial, clause: "q8b serving for rounds 4-5: vLLM max-model-len 20480, gpu-memory-utilization 0.85 on RTX 3090 24 GB (E-0258 source: 40960 / 0.92, which does not fit 24 GB with the Qwen3-8B weights), part of the same local variant; any prompt over 20480 tokens is a counted `context_overflow` no-output row, reported per task x seed x round.", gap: "The clause registers the q8b continuation as a local variant, but the packet lacks the requested source-to-emitted row matches for each stored arm, so differences in charged tokens or scorer outputs remain unverified."}
- {issue: 7, status: "not applicable"}
- {issue: 8, status: "not applicable"}
- {issue: 9, status: "not applicable"}
ok_to_lock: false
```
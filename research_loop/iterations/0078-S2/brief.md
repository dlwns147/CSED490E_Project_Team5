**What changed.** We narrowed one finding and withdrew one: the cost we charge tool-loop answers leaves out re-sent context, which is a requirement for the active threads and not a new thread, and the claim that the construction-size question cannot be tested is withdrawn.

**Question.** Is the accuracy-versus-cost comparison between our methods fair, and can we test whether output size changes how well "shorter is correct" works?

**Result.** The gpt-oss tool-loop code records the length of the context it re-sends at each call, but the scorer charges only generated tokens. We don't know whether charging it changes any ranking. Published work already covers the general issue. New question C-0161 (does cost accounting change the frontier conclusions) is attached to the restart and Qwen3 training threads, which will log and report input tokens, cache use and timing separately. C-0122 (output size may reverse shortness alignment) stays open at low priority, and its detectable effect will be measured inside the fresh Qwen3 reward screen.

**Why we think so.** Code reading confirms the omission, and the two paper abstracts were checked. Everything else is reasoning from reported numbers. No audited experiment supports either point.

**What would prove it wrong.** C-0161 is a non-problem if the restart-versus-baseline gap keeps its sign over a declared range of cache assumptions, or if almost all input is served from cache. C-0122 is dropped if its measured detectable effect stays far above 0.10.

**Disagreements.** None remaining; all eight review points were answered, seven adopted and one adapted.

**Next.** Add input-token and cache logging to the fresh restart and Qwen3 runs, about 0 extra GPU-hours.

_Written by claude, checked by codex — not approved by the review (codex); read with care._

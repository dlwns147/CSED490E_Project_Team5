# E-0283: First test of batch 261215-1533-40UV K3 (whitelist decoding over real solver-API members)

Gate: Codex REJECT moderate (objections about the test: hull must include unmodified CHEAP, FACT-1, FRESH+FACT-1, the measured FACT family, verified-only rewriting without forced nearest-member edits; exposure measured on the first-pass opportunities WL changes; fact availability vs executed recovery; claim limited to tested cells). Claude PARK moderate, missing: per q4b cell the share of ALL problem-seeds whose terminal FACT-5 failure is an invented member on a receiver the type tracker resolves AND with no fact-base replacement; >= 6% in some cell -> step 1 on the top two such cells, < 6% in every cell -> REJECT (WIN unreachable, decoder grounding retired on these cells without GPU).

## K3
- **title:** Whitelist decoding over real solver-API members vs verified deterministic rewrites, FACT and the native / IR hull, on cells where invented members are new each round
- **root_question:** For small general models writing solver code, should API knowledge be enforced at decoding time, on the cells where invented members are not covered by any checked replacement (new symbols each round)? The alternatives are in-context facts or deterministic rewrites from checked facts. The decision is made on the full-cell accuracy, tokens and wall-clock frontier.
- **contribution:**
  - If WL wins on uncovered-invention cells, the decoder is the right place for API knowledge when invented symbols are open-ended, and verified rewrites are the right place when they recur. Practitioners would choose by recurrence, measurable from logs.
  - If WL loses, decoder-side grounding is retired for OR synthesis with small models: rewrites or the native / IR route cover what is recoverable.
- **source_type:** bridge (our observation x a paper's account)
- **source:**
  - (1) Obs E-0282 p1: on MAMO/OptiBench, half of invention rounds repeat a flagged symbol (rewritable); on optc/logior most are new symbols each round (not rewritable). This split is the whole design; removing it removes the cell choice.
  - (2) arXiv:2406.09834: an in-context replacement prompt is insufficient, while a decoding-time edit works. This is the account; without it WL is an analogy.
  - (3) arXiv:2601.19106: deterministic AST repair. It sets the zero-token family; without it the rewrite arm has no published basis.
  - (4) arXiv:2504.13139: masking distortion. It sets the legal-but-wrong rival.
  - (5) Obs E-0280 p1: NATIVE-first 76.9% @ 2516 vs FACT-5 69.2% @ 2239 (q8b OptiBench, 26 dev IDs). This is why the native arm is measured fresh.
- **first_pass:** Stage-1 entry 1, then stage-2 K3, repaired after the pre-gate attack:
  - the zero-token control is now verified rewrites from the fact base;
  - cells are chosen by low rewrite coverage;
  - serving overhead is charged;
  - missing hull rows are measured on the same IDs.
- **thesis:** Serves Idea 1 / D4: should checked API information go to the decoder or into a rewrite?
- **hypothesis:**
  - Verified rewrites (VR) fix exactly the invented sites whose symbol has a checked replacement in the fact base, for example `Solver.INFINITY` → `solver.infinity()`, including cross-receiver ones.
  - WL additionally prevents symbols no fact covers. WL's advantage over VR should therefore scale with the uncovered share u_c of invented sites in a cell.
  - Prediction: on cells with u_c ≥ 50% (expected optc and logior, from E-0282), WL+FACT-1 − VR+FACT-1 ≥ 1.5 pt. On cells with u_c < 30% (expected MAMO / OptiBench), WL ≈ VR and VR ships because it is cheaper.
- **rival:**
  - (a) VR (fact-base rewrites, then AST nearest-member for the rest, then re-execution, then the same one repair) ties WL at zero decoding overhead. VR is selected.
  - (b) Plan error: masked sites become legal but wrong, so WL ≈ FACT-5.
  - (c) NATIVE-first or DET on the same corrected-key IDs is above WL at matched tokens and seconds. That recipe is selected.
  - Counterexample: on q4b optc, WL+FACT-1 is +2.4 over the stored hull and +1.6 over VR, but the logits processor cuts batched throughput by 40%. In wall-clock seconds, a FACT-5/THINK mixture then matches WL. The clause "WL's wall-clock seconds ≤ hull mixture's at that point" fails, so the mixture ships.
- **estimand:** Per eligible cell, Δ_c is the accuracy of WL+FACT-1 minus the accuracy of the hull. The hull is built from VR+FACT-1, FACT-5, FB-1>T, THINK, NATIVE-first and DET (where they compile) and their mixtures, at WL's mean in+out tokens and its mean wall-clock seconds. The wall-clock seconds include masking, receiver tracking, host–device synchronization and lost batching. Δ_c is paired over problem-seeds.
- **poc:**
  - **Step 0 (CPU, stored rows, ≤ 2 h), per cell (q4b/q8b × OptiBench 127 kept IDs, BWOR, LogiOR, optc):**
    - the share of residual units whose terminal failure is an invented member (eligible if ≥ 15%);
    - u_c, the share of those sites with no fact-base replacement;
    - type-tracker coverage of invented sites (PARK if < 80%);
    - VR replayed on the stored failing programs (zero GPU), which gives VR's executed recovery directly.
    - Decisive cells are those with u_c ≥ 50%. If none qualify, report `dropped: VR covers the recoverable invention residual`.
  - **Step 1:** the two highest-u_c q4b cells, seeds 1–3.
    - Arms: WL+FACT-1, VR+FACT-1, FRESH+FACT-1, and NATIVE-first and DET regenerated on the same IDs (stated as not applicable where the IR cannot express the problem).
    - Serving: the same vLLM engine with and without the processor, the same batch size, wall-clock GPU-s logged per unit.
  - **Scorer:** strict reader, corrected key.
  - **Precision:** paired CI ≈ ±1–2 pt per cell (E-0273 q4b OptiBench kept-ID half-width ~2.2).
  - **Resources:** about 6–10 GPU-h for step 1 with the regenerated native/DET rows, in 4 h shards.
- **win_kill:**
  - **WIN:** in a cell, Δ_c ≥ +2 pt with the paired 95% CI above 0, WL − VR ≥ 1.5 pt, and WL's wall-clock seconds ≤ those of the hull mixture at that point. WL then becomes the default for the API residual on cells with u_c ≥ 50%.
  - **VR ships:** VR ≥ WL − 1.5 and VR is on or above the hull. The decoder is not needed, and fact-base rewrites replace extra FACT rounds there.
  - **NATIVE / DET ships:** NATIVE-first or DET tops the hull.
  - **KILL:** the CI excludes +2 in every eligible cell. Decoder-side API grounding is retired for this setting.
  - **Inconclusive:** a crossing interval is reported as inconclusive, with no adoption.
- **secondary:**
  - The fate of masked sites (right / misused real member / silent wrong).
  - WL − VR as a function of u_c across cells. This is the mechanism read; it is not part of WIN.
  - The logit mass on the invented member.
  - The throughput ratio with and without the processor.
- **arithmetic:**
  - **Tokens:** WL adds 0 tokens per pass; a WL+FACT-1 unit costs ~0.8–1.1k plus one repair (E-0267 CHEAP 790–1145). VR costs 0 tokens, plus CPU for parsing and re-execution. FACT-5 costs FACT-3 + 121–829 tokens (E-0273).
  - **Seconds:** WL's per-step CPU cost (incremental detokenization and type tracking per request, a batch-level processor in vLLM V1) is unmeasured. The search found no published throughput figure, so step 1 measures it.
  - **Borrowed:** E-0280's NATIVE numbers are from q8b on 26 dev IDs, a projection only; the native arm is re-measured.

```repair
repair:
- {id: "K3", answers: ["omitted zero-token verified rewrites -> VR arm (fact-base cross-receiver rewrites + AST fallback, re-execution, same one repair); WL must beat VR by 1.5 pt; VR ships on a tie", "recoverable share on OptiBench/optc unmeasured -> step 0 measures invention share, uncovered share u_c and VR's executed recovery on stored rows; decisive cells need u_c >= 50%", "unpriced serving cost -> wall-clock GPU-s/CPU-s with and without the processor on the same engine and batch; WIN needs seconds <= the hull mixture", "incomplete hull (NATIVE-first 76.9% @2516 on q8b) -> NATIVE-first and DET regenerated on the same corrected-key IDs before any WIN"], changed: "test: VR replaces nearest-member AST as the zero-token control; cell selection by the uncovered-invention share (new mechanism prediction: WL - VR scales with u_c); wall-clock-matched hull with fresh native/DET rows", dropped: ""}
```

```searches
searches:
- {query: "vLLM custom logits processor per-request throughput overhead V1 constrained decoding 2026", where: "web", hits: ["NVIDIA NIM Custom Logits Processing docs (batch-level V1 LogitsProcessor, per-request opt-in via vllm_xargs)", "Dynamo vLLM logits processing doc"], open: "no measured throughput overhead; K3 must measure it"}
refs:
- {id: "NIM custom logits", title: "Custom Logits Processing", url: "https://docs.nvidia.com/nim/large-language-models/3.0.0/advanced-use-cases/custom-logits.html", checked: "2026-12-15"}
- {id: "Dynamo vLLM logits", title: "logits processing", url: "https://docs.nvidia.com/dynamo/zh-CN/v1.3.0/backends/v-llm/logits-processing.md", checked: "2026-12-15"}
papers: []
```

**Evidence I could not verify:**
- **Project records not in this folder:** the E-0262 outcome, the per-cell NBS prevalence and u_c, and the CPU time of the certificate LPs. Each is step 0 of its test.
- **Not measured anywhere I could find:** the throughput cost of the vLLM processor.
- **Assumed theory:** Meyer's theorem is cited from standard MILP theory, not from a paper read in this session.

Sources: [NIM Custom Logits Processing](https://docs.nvidia.com/nim/large-language-models/3.0.0/advanced-use-cases/custom-logits.html) · [Dynamo vLLM logits processing](https://docs.nvidia.com/dynamo/zh-CN/v1.3.0/backends/v-llm/logits-processing.md)
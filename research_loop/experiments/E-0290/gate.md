# E-0290: First test of batch scouts/261216-0212-PypB K2 (name-free fact display: does naming the invalid member in the fact cause its reuse; FACT vs placeholder vs ban vs deterministic PATCH)

Gate: Codex REJECT moderate (strawman-rival: replacement-conditioned suffix regeneration, FRESH and measured one-repair controls missing; PATCH applicability must not use gold; KILL could retire a winning display policy). Claude PARK moderate (missing: round-1 headroom e x rho). Both valuable; the more cautious verdict is REJECT with only test objections -> First test; Claude's missing fact is its step 0 (CPU, stored rows), as in E-0283.

## First test brief (PI, from both gates' design lines)
- **Step 0 (CPU, stored rows, 0 GPU-h; a Slurm CPU job if heavy):** per cell (q4b MAMO, q4b OptiBench corrected 127 IDs, q8b MAMO; FACT-1 = E-0273 round 1 rows): e = share of unit-seeds with an invented member s whose fact offers a verified replacement r; rho = share of those whose FACT-1 output accesses s first; distinct symbols; Solver.INFINITY share; e and e x rho with and without INFINITY. Also run deterministic PATCH (the fact's resolved replacement incl. receiver / attribute-to-call rewrites, e.g. Solver.INFINITY -> solver.infinity()) on all stored failures where the edit applies syntactically (applicability decided without execution or gold), and report its executed accuracy per cell vs FACT-1.
- **Step 0 rule (Claude gate):** e x rho < 4 pt of all units in every cell, or the non-INFINITY part < 2 pt while PATCH fixes INFINITY -> retire name removal on the bound (no step 1). e x rho >= 4 pt in a cell with >= 8 distinct symbols (INFINITY <= half) -> step 1 on that cell.
- **Step 1 (GPU, only if step 0 passes; <= 4 GPU-h on gs07 4-7 or Slurm):** on the passing cell's development problems, one trigger per problem: FACT-1 (named), FACT-PH (placeholder, s stripped from traceback and echoed code; prompt diff verified), FACT-1+BAN, FACT-PH+BAN, replacement-prefix suffix regeneration, PATCH with observable fallback, FRESH, the short no-repeat instruction control; reuse compatible stored CHEAP, FRESH, FRAME, FACT-1, FB rows. One repair call per policy; routing fixed before grading. Charge measured in+out tokens, CPU-s (logits processor, PATCH), GPU-s; clustered CI by symbol; conclusions repeated without INFINITY.
- **Go:** a name-free policy clears the matched frontier (all arms above, mixtures) by >= 2 pp with paired lower bound > 0, or is non-inferior within 2 pp at lower cost -> confirmatory prereg. **Retire** name removal only if both name-free variants lack a meaningful gain against the best named policy across both ban conditions on both accuracy and cost routes. **In between:** stop with a `finding` line.

## Codex gate (K2)
- id: "K2"
  verdict: REJECT
  class: moderate
  pattern: "strawman-rival"
  parent: ""
  missing: ""
  searched: "Reused 2026-12-15 'deprecated APIs code completion ReplaceAPI', 'type-constrained decoding API hallucination monitor-guided decoding small models' and 'LLM repeats hallucinated API after error feedback documentation in context ignored repair 2026 arXiv', plus 2026-12-16 'arXiv:2406.09834 ReplaceAPI / InsertPrompt details' and the negative-instruction priming search. Live 2026-12-16 searches for failed-action abstraction and suppression, API error identifier masking, EFRRCoder, Gumaan ToolShed implementation and newer failed-call repair work. Searched internal records for E-0248, E-0261, E-0264, E-0282, E-0283, deterministic replacement, invented calls and decoding constraints."
  nearest: "[arXiv:2608.23651](https://arxiv.org/html/2608.23651v1) §4.3 Algorithm 1 and §8 Table 8. [arXiv:2406.09834v3](https://arxiv.org/html/2406.09834v3) RQ4 Algorithms 2–3. arXiv:2601.19106 deterministic AST correction. E-0248 audited hold, E-0264 audited hold with q4b MAMO WIN, E-0261 stopped, E-0283 retired after unaudited first test, E-0277 corrected-key probe."
  shown: "Gumaan already crosses verbatim versus abstract feedback with and without decoder suppression. On Qwen2.5-0.5B ToolShed, success was 42%, 33%, 42%, 33% respectively, with exact repeats 31%, 16%, 8%, 7%. The instruction arm reached 58% success at 47 generated tokens versus 67 for standard feedback. ReplaceAPI substitutes the verified token prefix and regenerates the suffix, including arguments. It achieved over 85% deprecated-use fixes across evaluated open models. A static edit and a ban each omit that capability. Deterministic AST work reports 77% automatic correction of detected hallucinations on 200 snippets. E-0248's actual M1 uses fresh generation, whole-reply failing-call bans and grammar. Its q4b MAMO gain was +2.5 pp [0.5,5.7] against FRESH+FB. The +5.7/+8.2 figures compare random bans. E-0283 restricted first-pass decoding on other tasks and cannot rule out targeted repair suppression."
  open: "With a checked replacement available after an actual solver failure, does withholding its invalid counterpart improve executed answers per token beyond prefix replacement with suffix regeneration, targeted constrained regeneration, deterministic editing and the measured one-repair frontier? Existing work does not settle that contest."
  reason: "The proposed five-arm hull can select PH while a cheaper replacement-conditioned continuation or the measured fresh-ban recipe would be preferable. For example, an invalid member requiring different arguments defeats static PATCH, while ReplaceAPI can preserve the correct prefix and regenerate the arguments. Neither BAN arm forces the valid replacement. The proposed hull also omits FRESH and the measured one-repair controls. Moreover, a PH versus FACT-1 upper bound below +2 pp can coexist with PH+BAN beating named BAN and every other recipe by more than 2 pp. The KILL would then retire the winning display policy. Skipping generation on units PATCH gets right uses gold to define an unavailable deployment route unless the route is fixed by observable edit applicability. These defects decide rejection independently of precision. The projected 3,000 retries at 1,024 tokens require 42.7 GPU-h at 20 tokens/s or at least 53.3 tokens/s to fit 16 GPU-h before overhead. The corrected OptiBench population has only 127 distinct problems, so 250 eligible seeds cannot be treated as independent problems."
  contribution: "A win would show that suppressing a known false identifier while preserving checked positive information improves end-to-end solver repair even against direct correction and constrained regeneration. A valid loss would retire that information-removal strategy wherever the tested alternatives dominate it, identifying whether the checked replacement is better applied directly or through generation."
  repair: "Include replacement-conditioned suffix regeneration and faithful measured one-repair alternatives in the cost frontier. Define PATCH applicability without execution correctness, retain all eligible units in the policy comparison, and retire name removal only against the best policy with names across both suppression conditions and both accuracy and cost routes."
  accept_if: ""
  design: "First test on Qwen3-4B MAMO development problems with one pretreatment trigger per problem. Inventory eligible share e, verified replacements and syntactic edit applicability. Execute deterministic PATCH on all applicable stored failures, with an observable fixed fallback elsewhere. Reuse compatible CHEAP, FRESH, FRAME, FACT-1, FRESH+FB and E-0248 M1 controls or regenerate missing pivotal controls. Compare the four named/placeholder × free/banned arms with replacement-prefix suffix regeneration and PATCH. Include the short no-repeat instruction from Gumaan as a control for its observed success gain. Fix all routing before grading and allow one repair call per policy. For policies identical elsewhere, full-population gain is e times the eligible paired difference. If e is below 0.02 even perfect incremental recovery cannot reach +2 pp through accuracy alone. Assess cost savings separately. At 20 tokens/s and 1,024 output tokens, 32 eligible problems cost 0.455 GPU-h per generated arm, 2.73 GPU-h for six new arms, plus 0.455 for each regenerated control, prefill and CPU execution. Check the four-hour cycle against actual throughput. Record input and output tokens, active parameters × tokens, GPU/CPU seconds, logits and finish reasons. Advance if a name-free policy clears the matched frontier by 2 pp with paired evidence of superiority or establishes cheaper non-inferiority within 2 pp. Retire name removal only if both name-free variants lack a meaningful accuracy gain and qualified savings against the best named or direct-correction alternatives. Otherwise retain uncertainty. Separately estimate recurrence, valid replacement use and the display-by-ban interaction as diagnostics."

## Claude gate (K2)
- {id: "K2", verdict: PARK, class: moderate, pattern: "", parent: "", missing: "Round-1 headroom. (1) In stored FACT-1 rows (E-0273 round 1, q4b MAMO, q4b OptiBench corrected 127 IDs, q8b MAMO), count units with an invented member s whose fact offers a verified r, as a share e of all unit-seeds. (2) Count the share rho of those whose FACT-1 output accesses s first. (3) Report both with and without Solver.INFINITY, plus distinct symbols. Cheapest measurement: CPU grep and parse of stored rows, 0 GPU-h, also running Stage 0 PATCH. Decision: if e x rho < 4 pt of all units in every cell (removing every repeat cannot clear +2 pt with a paired CI above the hull), or the non-INFINITY share of rho x e is < 2 pt and PATCH fixes INFINITY, retire the name-removal option on the bound with no Stage 1. If e x rho >= 4 pt in a cell with >= 8 symbols (INFINITY <= half of the eligible units), run Stage 1 on that cell.", searched: "2026-12-16; 'LLM code repair error message repeats hallucinated API name feedback priming copy invalid identifier' (extended); 'self-debugging LLM repeated error after feedback same error recurrence masking identifier in compiler feedback 2026'; opened abs pages arXiv:2601.08070, 2511.12381, 2601.19106, 2406.09834; no prior entry in searches.jsonl / map.jsonl", nearest: "arXiv:2601.08070 abstract (priming in 27% of failures vs 13% of successes; violations 5% -> 44% with intrinsic pressure, Qwen2.5-7B, prose negation); arXiv:2601.19106 abstract (deterministic AST + introspected KB: detection F1 0.934, auto-corrects 77.0% of identified hallucinations, 200 Python snippets, no LLM repair loop); arXiv:2406.09834 (ICSE'25, ReplaceAPI vs InsertPrompt for deprecated APIs in completion; the abs page gave no definitions or numbers, so the candidate's figures are unverified); internal: E-0248 hold (M1 ban +2.5 [+0.5,+5.7] q4b MAMO only; bans were whole-reply substrings), E-0283 done (whitelist decoding ties hull; first-pass inventions 219/384), E-0264 audited (FACT 216/217 net repairs on missing members), E-0261 stopped (uptake 56%/48-53%), E-0282 p1 unaudited (400/784 rounds repeat; 232 Solver.INFINITY)", shown: "Prose negation can prime the named token, but in high-pressure cases most failures come from weak suppression (2601.08070). A deterministic AST patch fixes most library-introspectable hallucinations with no LLM call (2601.19106). Internally, decoding-side suppression has a weak record outside q4b MAMO (E-0248, E-0283), and FACT already repairs missing members at round 1 (E-0264).", open: "On solver-API repair at one round for Qwen3-4B/8B: does withholding the invalid identifier (placeholder, same location, same r) beat FACT-1, BAN, PH+BAN and a 0-token PATCH by >= 2 pt on all units at <= hull tokens? No paper tests feedback with vs without the identifier in a code-repair loop.", reason: "The contest is valid and the WIN rule needs PH to beat every incumbent's hull, so no named rival recipe can satisfy it. Two facts block running it now. (a) The deficit is not shown at one repair: E-0282's 400/784 are unaudited round counts pooled over rounds (later rounds concentrate stubborn units), and 232/400 are one member. Under D-128 one repair only, the headroom is e x rho at round 1, and E-0264 (216/217 net FACT repairs on missing members) and E-0261 (48-56% uptake) suggest rho may be small. The candidate's own +2 pt all-unit target already needs +10 pt on eligible units at a projected e of about 20%. (b) PATCH as specified ('same receiver and arity') excludes the dominant case Solver.INFINITY -> solver.infinity() (class attribute -> instance call), so PATCH is a strawman exactly where most repeats sit. A PH win there could be beaten by a one-line deterministic rewrite. One stored-row count settles (a).", contribution: "Win: for small models repairing invented solver-API members, repair feedback should withhold the invalid identifier (placeholder plus the same location and replacement), beating decoding bans and deterministic patching at matched tokens, so self-repair loops should stop echoing it. Loss: echoing the name costs nothing measurable at one repair on these cells, so the gap comes from the prior/suppression account (2601.08070), and 'stop echoing' is retired for Qwen3-4B/8B OR-Tools repair.", repair: "", accept_if: "", design: "Re-gate after the headroom count. Stage 0 must report e, rho, distinct symbols and the INFINITY share per cell. PATCH must apply the fact's resolved replacement including receiver and attribute-to-call rewrites (Solver.INFINITY -> solver.infinity()), not only same-receiver and same-arity swaps. PH must strip s from the traceback and from any echoed code; verify the prompt diff. Clustered CI by symbol, plus the conclusion repeated with INFINITY omitted, before any multi-symbol claim. Each arm is charged its measured in+out tokens plus CPU seconds (logits processor, PATCH execution)."}

## K2

- **title:** Should repair feedback name the invalid API symbol? A matched-cost contest of naming, placeholder, suppression and deterministic patching for invented solver-API calls that keep coming back.

- **Original decision and the rival that makes it matter**
  - Original decision: does a checked fact that spells out the invalid symbol s cause its reuse? If so, repair feedback should stop echoing s.
  - Consequential rival: the reuse comes from the model's own prior (missing knowledge or a familiar look-alike). Then the name is harmless, and the fix belongs at decoding or in a deterministic patch.
  - The objections show that a forward-pass margin cannot carry this decision. On a WIN, the replacement r can gain from clearer location text. On a KILL, teacher forcing removes the earlier code path where the displayed name could act.
  - Under the stage-2 rule, I recast K2 as a method contest. The decision itself is unchanged: which repair form a loop should use when the fact offers r. This is not a new question.

- **root_question:** When a checked fact offers a valid replacement r for an invented solver-API symbol s, which recipe gives small models the highest accuracy per in+out token? The five candidates:
  - FACT-1 names s.
  - FACT-PH gives the same card with s replaced by a placeholder.
  - FACT-1+BAN suppresses s at decoding (the project's E-0248 family).
  - FACT-PH+BAN combines the two.
  - PATCH rewrites s → r in the failed program deterministically, with no LLM call.
  - Smallest difference that matters: +2 pt on the full population (all units) per task x model.

- **contribution:** If FACT-PH beats FACT-1 and the suppression and patch recipes at matched cost, repair loops and API-documentation tools should stop echoing the hallucinated identifier. If PATCH or BAN wins, deterministic or decoding-time handling of named invalid symbols should replace re-solve feedback for these failures. In either case, D4's repeat evidence is read through the winning recipe, not through a margin.

- **source_type:** bridge (our observation x papers that disagree)

- **source:**
  - E-0282 p1: q4b MAMO 400/784 invention rounds repeat a flagged symbol, and Solver.INFINITY recurs 232 times after its fact. Without it, no deficit to repair.
  - E-0248: banning failing calls during a fresh re-solve helps Qwen MAMO +6/+8 pt vs random bans. Without it, there is no measured suppression incumbent, and the BAN arms would be guesswork.
  - E-0241: the fix target is present in the feedback in 76-84% of q8b MAMO cases, yet the fix rate is 33% vs 30% for SD. Without it, nothing shows that delivery alone is not enough.
  - E-0264 p3: 157/294 fact blocks offer no replacement. Without it, no eligibility rule.
  - arXiv:2601.08070 and arXiv:2511.12381: naming a forbidden token primes it. Without them, there is no reason for the PH arm.
  - arXiv:2406.09834: ReplaceAPI fixes 85-99.6% vs InsertPrompt (names the deprecated API) 25.7% on CodeGen-350m. Without it, there is no published case for decoding replacement over naming.
  - arXiv:2601.19106: deterministic AST correction of API conflicts, with no LLM in the loop. Without it, there is no PATCH arm.

- **first_pass:** Stage-1 entry 1, then stage-2 K2 (forward-pass margins). The pre-gate attack showed:
  - The margin WIN can fire because r gains from location text.
  - A KILL under teacher forcing cannot retire a behavioural effect.
  - Completion lengths were not charged.
  - The repair therefore moves the decision to generated outcomes. The placeholder holds the location text constant. Suppression and PATCH incumbents are added. The forward pass is demoted to a secondary read.

- **thesis:** Serves Idea 1 (FACT's repair form, one-repair rule D-054/D-108) and D4 (the frontier row 'Idea 1 / D4 rank 1: FACT vs FRESH'). It also opens a field question: is echoing the invalid identifier in repair feedback harmful for small models?

- **hypothesis:** Design principle: in a small model, an invalid string spelled out in the context is a candidate the decoder can copy (arXiv:2601.08070, 2511.12381). Removing the string while keeping the same location sentence and r removes that candidate and loses no repair information. Predictions on eligible units:
  - FACT-PH lowers first-invalid-access to s by ≥ 15 pt vs FACT-1 (secondary).
  - It raises eligible-unit accuracy by ≥ 10 pt, which is about +2 pt on all units if eligible units are about 20% of the population. That share is a projection to be measured by the inventory.
  - It does this at ≤ FACT-1's tokens. Its prompt is shorter by |s| tokens, and completion length is measured.
  - A second mechanism I considered and set aside: a familiar look-alike's prior (interference). It predicts that BAN beats PH and that PH ≈ FACT-1. It is weaker as a design principle because E-0283 whitelist decoding barely moved inventions (219/384), so suppression alone has a measured weak record outside MAMO. It stays as an arm (BAN), not as the hypothesis.

- **rival:** These are the incumbents and what each predicts on the same units and endpoint.
  - FACT-1 (the project's method): PH ≈ FACT-1 or PH < FACT-1, because without s the model cannot tell which call to change. E-0264 p3 shows fact wording can add crashes.
  - FACT-1+BAN (E-0248 family): s is blocked outright, so the name's presence is irrelevant. BAN ≥ PH at equal tokens.
  - PATCH (arXiv:2601.19106 style): when r is a drop-in replacement, a 0-token edit of the failed program reaches the same answers. PATCH ≈ the best generated arm at about 0 LLM tokens.
  - Outcomes that select an incumbent while PH beats FACT-1 are below. Each one blocks WIN, because WIN requires PH to sit above the hull of every incumbent.
    - BAN ties PH: BAN ships, or the mixture does.
    - PATCH reaches PH's accuracy: PATCH ships.

- **estimand:** Per task x model, the paired accuracy difference on all units between each arm and the hull of the other arms and their matched-cost mixtures, with in+out tokens charged per arm (CHARTER §4 frontier rule). Eligible units carry the whole difference, because non-eligible units get identical prompts in every arm.

- **poc:**
  - **Cells:** q4b MAMO, q4b OptiBench (127 corrected-key IDs), q8b MAMO. q8b OptiBench is excluded until the gs07 RLIMIT_NPROC artifact is fixed (E-0266 p5).
  - **Units:** stored problem-seeds that entered FACT-1 with an invented symbol s and a fact offering r, preselected before any new generation.
  - **Stage 0 (stored rows, CPU, 0 GPU-h, within CHARTER 1.3 P1):**
    - Count eligible units and distinct symbols per cell.
    - Check whether s also appears in a traceback inside the stored prompt (grep), so that PH removes every occurrence.
    - Run PATCH: apply s → r in the stored failed program wherever r has the same receiver and arity, execute it in a clean sandbox, and grade it against the key.
    - Count how many PATCH answers are correct, and on which units FACT-1 already succeeded.
  - **Stage 1 (generation, priced by the gate):**
    - Arms: FACT-1, FACT-PH, FACT-1+BAN, FACT-PH+BAN. One repair round each, same model, decoder, seed, cap and sandbox, with arm order shuffled.
    - Stored FACT-1 serves only as a drift check, not as the comparator, because E-0264 p3 saw 84% agreement on re-runs.
  - **Scorer:** gold key accuracy (NBS lines count as wrong). Secondaries are first-invalid-access identity, r use, finish reasons and in+out tokens.
  - **Precision (projection):** assume about 250 eligible unit-seeds per cell and a discordant share of about 0.3. The paired half-width on eligible units is then about ±7 pt, and the symbol-clustered interval is wider. Stage 0 replaces these assumptions with counts. If a cell has fewer than 120 eligible units or fewer than 8 distinct symbols, the cell is reported as underpowered, not as a finding.
  - **Compute:** 4 arms x about 250 x 3 cells ≈ 3k retries at about 1k output tokens each. With vLLM batching at about 1-2k tok/s per GPU (assumed for 4B/8B, from no archived measurement I can see), that is about 1-2 GPU-h. A pessimistic 20 tok/s/GPU would need about 40 GPU-h, over the 16 GPU-h cap. Check archived E-0273 throughput before submission. Wall clock is under 4 h with 2-4 shards.

- **win_kill:**
  - **WIN:** an arm ships for a task x model only if it lies above the hull of all other arms (including PATCH at its measured cost) by ≥ +2 pt on all units with a paired CI > 0, at mean in+out tokens ≤ the matched hull point.
    - FACT-PH wins: FACT drops the literal invalid name; the placeholder becomes the FACT form.
    - BAN or PH+BAN wins: FACT keeps or drops the name according to which BAN arm wins, and gains decoding suppression of s.
    - PATCH wins (it ties the best generated arm within 2 pt at about 0 LLM tokens): drop-in invalid symbols are patched before any re-solve, and generation is used only for non-drop-in cases.
  - **KILL** the name-removal option over these cells: the CI of FACT-PH minus FACT-1 has an upper bound < +2 pt in every powered cell. FACT keeps its form, and 'stop echoing the identifier' is retired for solver-API repair with Qwen3-4B/8B on MAMO and OptiBench.
  - **Inconclusive:** an interval crossing +2 pt, or an underpowered cell. These are reported as such.
  - **Why Stage 0 comes first:** if PATCH already solves most eligible units, Stage 1 is not needed for those units, and the contest shrinks to the non-drop-in units.

- **secondary:**
  - The causal read, never needed for WIN:
    - Δ first access to s between FACT-1 and FACT-PH (priming).
    - Δ r use (location clarity).
    - The PH effect under BAN vs without BAN (interaction: priming predicts the name effect shrinks once s is blocked).
  - Forward-pass reads on stored programs:
    - Whole-program log-likelihood ratio, FACT-1 vs FACT-PH, which includes tokens before the call site and so answers the pathway objection descriptively.
    - log P(s) and log P(r) reported separately.
  - BORROWED vs UNATTESTED symbols and M(C0) as a model-specific exposure read for D4.

- **arithmetic:**
  - Stage 0: CPU only. Execution time is about the same as the stored control re-executions (E-0275: 270 + 478 programs).
  - Stage 1 tokens per arm: FACT-1 prompt P, FACT-PH about P − |s| + |placeholder| (length-matched), BAN arms with the same prompt plus a logits processor (CPU time charged). Output tokens are measured, not assumed, and all arms charge the shared CHEAP attempt.
  - PATCH charges CHEAP plus CPU execution, with 0 repair tokens.
  - Borrowed effect sizes, each labelled with its source:
    - E-0248 ban +6/+8 pt (Qwen MAMO, fresh re-solve, not FACT).
    - E-0273 FACT-5 − FACT-3 +4.37 pt (q4b MAMO, basis for the +2 pt margin).
    - ReplaceAPI 85-99.6% vs InsertPrompt 25.7-97.2% (arXiv:2406.09834, deprecated APIs, completion setting, other models).
    - 400/784 repeats (E-0282, unaudited round counts, not independent units).
  - The ±7 pt half-width and the throughput figures are projections.

```repair
repair:
- {id: "K2", answers: ["the location pointer lets r gain while s is unchanged, so PRIMING-WIN fires -> the contrast is now placeholder vs name with the same location sentence; the decision rests on generated accuracy above the hull of every arm, and log P(s) / log P(r) are reported separately as secondary", "a teacher-forced null cannot retire a behavioural effect (earlier code path) -> the forward pass has no KILL authority; KILL comes only from the generation contest; the whole-program likelihood ratio, including earlier tokens, is a secondary read", "equal prompt lengths leave completion lengths free -> every arm is charged its measured in+out tokens and judged on the CHARTER §4 hull, not on prompt length", "illustrative numbers / E-0241 does not isolate the display effect -> Stage 0 counts eligible units and distinct symbols from stored rows before any claim; underpowered cells are reported as feasibility results"], changed: "Method contest instead of margin mechanism: FACT-1 vs FACT-PH vs FACT-1+BAN vs FACT-PH+BAN at one repair, plus a 0-token deterministic PATCH arm (arXiv:2601.19106 style) evaluated first on stored rows; the cause is a secondary read", dropped: ""}
```


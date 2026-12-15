# E-0271 gate record: First test of batch scouts/261215-0221-Ack2 K3 (last repair, re-gate 2)
- Codex regate_2: REJECT moderate, strawman-rival (same-IR repaired writer missing from the frontier); Claude regate_2: PARK moderate. Both valuable, every objection about the test -> First test (PROCESS step 1). Both accept_if texts are applied together (the more cautious go rule).

## Candidate (repair_1_claude.md)
## K3

K3 is no longer a side case of K1. It now has its own derived prediction and a different test. The decision it informs: for a small model on an LP/MILP word problem, should extra tokens go to a short reasoning prefix that ends in a deterministically lowered model, or into repair of model-written code?

**Why the original K3 stands rebutted.** E-0268 p2 gives K1's compiler on development units: G 0.13 (q4b) and 0.05 (q8b) on MAMO. That meets the gate's "compiler works" condition. It also exposes a headroom problem the original text never priced.

- **q4b MAMO:** DET 74.0% at 2,459 tokens. Its IR-only ceiling is 78.6%, so only about 5 pt of formulation headroom remains.
- **q8b MAMO:** DET 88.5% at 2,229 tokens against an IR ceiling of 93.9%, so again about 5 pt.
- **OptiBench:** G is 0.30 / 0.43, so lowering is not usable there. K3 is scoped to MAMO only.

The ceilings are measured without thinking. Reasoning can raise the ceiling, but that is the quantity K3 must measure first. The development evidence is unaudited, the units were seen in p1, and the confirmatory prereg E-0270 is still in review.

### Objections: what each requires

| Objection | What it requires |
|---|---|
| Codex r0: no separate falsifiable principle, the no-think-to-short-think inference is invalid, the cost was 10.7 GPU-h | A derived prediction about how reasoning changes the formulation/translation split. Cost corrected. K1's no-think result must not be used to retire or ship K3. |
| Claude r0 (PARK): gate on compiler feasibility, measure retention first | A slice test, with a hull that includes s1+FACT. |
| Codex re-gate (PARK): go/retire thresholds, timing | A slice test with go and retire rules. A timed throughput check before the full run. |
| Claude re-gate (REJECT): "only a configuration choice survives" | Derive gain(B) ≈ P_B·L_B − G_B, predict its direction in B, test at 2 or more budgets against s1-code@B + FACT and no-think lowering. |

### Two candidate mechanisms

- **(M1, kept) Translation loss does not shrink with thinking.** The loss L comes from invented API members and unfaithful encodings, not from missing reasoning. The lowering advantage over model-written code is then gap_B = P_B·L − G_B, which grows with the correct-formulation rate P_B.
- **(M2, rejected as the primary) Thinking removes translation slips.** This is the account in arXiv:2610.36952, where a half-trace plus a reasoning-off writer loses nothing. It predicts gap_B shrinking with B. It is the rival, not a separate method: no new intervention follows from it beyond s1-code + FACT, which is already a hull arm.

### Counterexample tests

1. **The attack's case.** s1+FACT gets 85% at 2,950 tokens and COMPILE@B gets 84.5% at 3,000. The hull now contains s1-code@B + FACT-1, so WIN needs at least 3 pt over 85% and fails. The incumbent is chosen.
2. **No-think DET already wins.** Take q4b: COMPILE@B is 76% at 3.0k, and DET with no thinking is 74% at 2.4k. The hull at 3.0k is DET, 76 − 74 = 2 pt, so WIN fails and DET is chosen. This is intended: thinking must pay at least +3 pt for its extra tokens.
3. **Cheaper qualified recipe: escalate on visible failure.** Run DET with no thinking first. On a schema or compile failure (about 13% on q4b), re-solve once with the budgeted COMPILE@B. This costs about 2.4k + 0.13 × 3k ≈ 2.8k. It is a no-routing-by-difficulty recipe, since the trigger is a visible failure, as in FB-1>T. It is added to the hull. If COMPILE@B on every unit beats it by under 3 pt, the escalation wins and ships.
4. **Selected slice.** The E-0266 slice (THINK-fixed silent-wrong units) is selected on the outcome. It supports only the go/retire screen and is never a WIN basis. WIN needs full-cell units.

### Method

COMPILE@B is a live budgeted run:
- Qwen3 thinking is forced closed at B tokens.
- The model emits the IR from K1's schema.
- The IR goes through K1's verifier and deterministic lowering, with one schema/compile retry.
- All tokens are charged.

B is registered before any scoring, at two points: **B1 = 1k and B2 = 2k**. The 1k point sits near the median decisive position, 5-12% of about 8k tokens in E-0266 p6-p8. The 2k point covers most of the 0.7-3k range at which p9 saw the changed element. These points are fixed, not tuned.

## K3
- **title:** Short reasoning that ends in deterministic lowering versus the same reasoning that ends in repaired code, on MAMO, at matched tokens
- **root_question:** On Qwen3-4B/8B MAMO, does a live 1k or 2k reasoning prefix that ends in a deterministically lowered model beat the hull of no-think lowering, escalate-on-failure lowering, FACT/FB repair, and the same prefix ending in model-written code with one FACT re-solve, by at least 3 pt at matched in+out tokens?
- **contribution:** If it wins: on small models' OR word problems, extra reasoning is worth paying for only when the output is compiled. Practitioners would stop reasoning-then-code pipelines and set the reasoning budget to stop at the formulation. If it loses: the thinking prefix adds no value over no-think lowering, or budget forcing plus FACT matches it. The compile-from-IR practice then stands without a reasoning stage, and the s1-style practice is retired for these cells.
- **source_type:** bridge (our observation × a paper's account)
- **source:**
  - E-0268 p2 (dev, unaudited): DET vs model-written code from the same IR. q4b MAMO 51 DET-right/IRCODE-wrong vs 6 the other way (of 131); q8b MAMO 37 vs 7. This is the no-think translation loss L_0, and it supplies the prediction below. Removing it removes the premise that lowering matters on these models.
  - E-0266 p4-p9: the decisive formulation sits at 5-37% of the reasoning, and cut-and-close kept 8/27 fixes. Removing it removes the budget range.
  - arXiv:2610.36952: a half-trace handed to a reasoning-off writer loses no significant correctness on Python tasks. This is the rival M2.
  - arXiv:2501.19393 s1: the budget-forcing comparator.
  - IR2Solve arXiv:2608.02641: no thinking-budget arm (read on abstract only).
  - The old source arXiv:2609.03436 is dropped as decoration: it changes neither the test nor the rival.
- **first_pass:** Stage-1 entry 3 (K3), repaired. K1's compiler and its p2 results are new since the gate.
- **thesis:** G-24 (carry THINK's effect into a cheaper pipeline), now with a derived allocation principle. The question it opens: does reasoning change the split between formulation and translation loss?
- **hypothesis:**
  - **Decomposition:** acc(COMPILE@B) ≈ P_B × (1 − G_B), where P_B is the rate of correct formulation after B reasoning tokens.
  - **Counterpart:** acc(s1-code@B + FACT) ≈ P_B × (1 − L_B) × (1 − e), where L_B is the translation loss from model-written code and e is the residual after FACT.
  - **Principle (M1):** L is set by API invention, not by reasoning, so L_B ≈ L_0 and the gap P_B·(L_B − G_B) grows with P_B. The mechanism predicts that on IR-correct units the DET-minus-IRCODE gap at B ≥ 1k stays ≥ 0.8 × its B = 0 value (q4b +34 pt, q8b +23 pt in p2, dev).
  - **Quantitative claim:** on q4b MAMO, COMPILE@2k ≥ 77% at ≤ 3.3k tokens. That is +3 over DET at no thinking (74.0% at 2.46k), possible if P rises by ≥ 4 pt, which would need about 30% of the 21% formulation errors fixed. THINK fixed 30% of CHEAP silent-wrong units on q4b MAMO (52/175).
  - **Headroom limit:** q8b MAMO has about 5 pt of headroom before thinking (DET 88.5%, IR ceiling 93.9%). A +3 win there needs at least 60% of that headroom recovered. It is treated as a secondary cell.
- **rival:**
  - **M2 (thinking removes translation slips):** gap_B shrinks toward 0 and s1-code + FACT ties COMPILE@B, so the s1+FACT hull point is chosen.
  - **Formulation-bound:** thinking does not raise P (the same wrong formulation recurs, E-0266 p2, 68-89% same wrong number), so COMPILE@B equals no-think DET at higher tokens and DET is chosen.
  - **Strongest eligible alternatives:** s1-code@B + FACT-1 (the attack's recipe), DET no-think, DET → COMPILE@B on visible failure, FB-1>T, FACT-3 (historical, reported separately under D-108), FRESH+FB>T, and THINK.
  - **An outcome WIN excludes:** the attack's 85% at 2,950 tokens for s1+FACT versus 84.5% at 3,000 for COMPILE@B. The tie or loss selects s1+FACT.
- **estimand:** Per cell (q4b MAMO primary, q8b MAMO secondary), the paired difference in accuracy between COMPILE@B and the hull of the eligible recipes above, evaluated at COMPILE@B's mean in+out tokens, with a problem-clustered 95% interval over seeds.
- **poc:**
  - **Step A, slice screen (about 1.3 GPU-h projected):**
    - **Units:** the E-0266 THINK-fixed CHEAP silent-wrong units, q4b MAMO 52 and q8b MAMO 107, plus 40 CHEAP-right controls per cell. That is 239 rows.
    - **Arms at both budgets:**
      - IR@B → DET.
      - IR@B → model-written code + FACT-1 (first stage shared).
      - s1-code@B + FACT-1.
    - **Outputs:** per budget and cell, the fixes kept, control damage, and the DET-minus-code gap on IR-correct units.
    - **Cost:** about 2 × (3k IR path + 1.4k code + 3.5k s1-code) × 239 ≈ 3.8M tokens, about 1.3 GPU-h at the gate's assumed 800 tok/s (projection, not measured). Time one shard first.
    - **Gate:** go if COMPILE@B retains at least 2/3 of the fixes with at most 10% control damage while s1-code@B + FACT retains at most 1/3. Retire the claimed advantage if COMPILE@B retains under 1/3, or if s1-code@B + FACT is within 1/6. Otherwise inconclusive, no full run. A slice result is never a WIN.
  - **Step B, decisive:**
    - **Units:** E-0270's confirmatory MAMO units on q4b (E-0267 eval ids, count unverified; planned 656 × 2 seeds ≈ 1,312). K1's arms are shared from that run. q8b MAMO is added only if the slice shows at least 5 pt headroom.
    - **New arms at the single chosen B\*:** IR@B\*→DET, IR@B\*→code + FACT-1 (sharing the first stage), s1-code@B\* + FACT-1, and DET → COMPILE@B\* on visible failure.
    - **B\* rule:** the budget with higher slice retention, written into the prereg before scoring.
    - **Cost:** about 10.6k tokens per unit × 1,312 ≈ 13.9M tokens, about 4.8 GPU-h per model at 800 tok/s (projection). Throughput is timed in Step A. The cap is 16 GPU-h per experiment.
    - **Precision:** paired SE about 1.5 pt on MAMO at this size (borrowed from the K1 plan, not measured).
- **win_kill:** Decided per cell, never pooled.
  - **WIN (q4b MAMO, q8b MAMO):** COMPILE@B\* is at least +3 pt over the full hull, with the paired 95% lower bound above 0. The hull includes s1-code + FACT-1, escalate-on-failure DET, no-think DET, FB-1>T, FRESH+FB>T, THINK, and their randomized mixtures. Ships: short reasoning plus deterministic lowering replaces the no-think DET recipe in that cell.
  - **Practical tie (interval within ±3):** choose the cheaper measured recipe, normally no-think DET or escalate-on-failure DET.
  - **KILL (upper bound < +3):** retire reasoning-then-lowering at this B in that cell.
    - If s1-code + FACT-1 is the hull point, budget forcing plus repair is the practice.
    - If no-think DET is the hull point, thinking adds no value after lowering.
    - Either way this retires only the tested B and model; it does not claim late reasoning has no value.
  - **Inconclusive:** an interval crossing the margin. A failed slice screen is a feasibility result.
  - **No inference from K1.** A K1 loss or win in a cell is not used to retire or ship K3 there.
- **secondary:**
  - The gap_B curve (B = 0, 1k, 2k) on IR-correct units: M1 predicts it stays at or above 0.8 × gap_0, M2 predicts a shrink of at least half.
  - P_B versus B (IR correct at B versus none).
  - API-error share of s1-code@B losses.
  - The element THINK changed (p7 / p9 classes) appearing in the IR at B.
  - Control damage.
  - Output tokens of the scalar IR.
- **arithmetic:**
  - **Tokens, borrowed:** DET 2,459 (q4b MAMO) and 2,229 (q8b MAMO) from E-0268 p2 (dev). THINK 7,950-8,109 and FB-1>T 3,038 (q8b MAMO) from E-0258. Per-arm estimates above are mine.
  - **Escalate-on-failure cost:** 2.46k + 0.13 × 3k ≈ 2.85k (q4b), with the escalation rate G = 0.13 borrowed from p2 (dev).
  - **Slice:** 3.8M tokens, about 1.3 GPU-h projected.
  - **Step B:** 4.8 GPU-h per model projected. This corrects the original 4-5 GPU-h for both models together, which the gate rightly said was off.
  - **Precision:** the slice has n = 52 and 107, selected on outcome, so it supports only the screen.
  - **Provenance:** all E-0268 numbers are development results on units seen in p1, not audited.

```repair

## Codex regate_2 gate row
```gate
gate:
- id: K3
  verdict: REJECT
  class: moderate
  pattern: strawman-rival
  parent: "K1 / E-0268, related development probe, untested reasoning interaction"
  missing: ""
  searched: "2026-12-15. Reused the previous gates’ reasoning-prefix handoff, budget-forcing and deterministic-compiler searches, the dated literature records and E-0243/0258/0266/0267 evidence. Read the newly supplied E-0268 p2 report. Searched the new interaction and fallback operation under 'MAMO reasoning budget optimization modeling LLM deterministic IR compilation formulation translation code error solver 2026' and 'optimization autoformulation LLM compilation failure fallback retry reasoning budget escalation solver intermediate representation MAMO 2026'. No new decisive comparison found."
  nearest: "[IR2Solve, arXiv:2608.02641](https://arxiv.org/html/2608.02641v1), §§4.4 and 5.3, Table 3. [arXiv:2610.36952](https://arxiv.org/html/2610.36952v1), Fixed Truncation and discussion. [s1, arXiv:2501.19393](https://arxiv.org/html/2501.19393v1), budget forcing and Figure 3. E-0268 p2 development probe, E-0266 infeasible, E-0267 abandoned, E-0243 audited PROMOTE, E-0258 HOLD."
  shown: "E-0268 p2 establishes compiler feasibility on the reused development IRs. Among 131 problems per MAMO model, DET obtains 74.0% at 2,459 tokens on 4B and 88.5% at 2,229 on 8B. Its unconditional paired advantage over IRCODE is (51−6)/131 = 34.35 points and (37−7)/131 = 22.90 points respectively. The compiler change recovered 11 and 17 correct answers without new generation. These results contain no live reasoning-budget intervention. IR2Solve explicitly leaves deterministic versus LLM compilation unisolated. The prefix paper finds no significant loss from half-trace handoff on Python tasks with a 32B writer. It establishes neither the proposed direction of the budget interaction nor the quantitative M2 prediction on these OR models."
  open: "Does extra reasoning increase the benefit of deterministic lowering relative to a repaired writer operating on the identical IR, and does the selected live reasoning budget improve the complete deliverable accuracy–token frontier over no-thinking lowering, failure escalation and repaired code?"
  reason: |
    The original split objection is resolved. My earlier objection was “without introducing a separately falsifiable allocation principle.” The revision now predicts “the DET-minus-IRCODE gap at B ≥ 1k stays ≥ 0.8 × its B = 0 value” against a decline of at least half, and registers two reasoning budgets. This addresses the opposing gate's “only a configuration choice survives” objection. The compiler-versus-writer interaction remains independently falsifiable even though deployment WIN uses the method frontier. The older results do not settle it.

    The compiler prerequisite is resolved by E-0268 p2's G of 0.130 and 0.053. The earlier objection that a K1 loss cannot retire K3 is answered by “A K1 loss or win in a cell is not used to retire or ship K3 there.” The overbroad retirement objection is answered by “only the tested B and model.” The earlier s1+FACT omission is repaired explicitly. Historical FACT-3 is appropriately separated under D-108. The cheaper failure-escalation rival is a useful addition. The original 10.7-GPU-hour objection is addressed by the narrower panel and corrected accounting. Step A projects to 1.31 GPU-hours and Step B to 4.83 per model at 800 tokens/s, before overhead. Both Step B cells together project to 9.66 hours, within the revision's stated 16-hour cap. Timing and eligible problem counts remain unverified.

    Created by this revision, decisive blocker: Step B explicitly runs “IR@B*→code + FACT-1 (sharing the first stage)” while WIN lists “s1-code + FACT-1, escalate-on-failure DET, no-think DET, FB-1>T, FRESH+FB>T, THINK, and their randomized mixtures.” The same-IR repaired writer is absent. This omission reverses deployment even when the added arm costs more than COMPILE. For example, suppose no-think DET gets 74% at 2,459 tokens, the listed hull reaches 74.5% at 3,300, and COMPILE gets 78% there with a positive paired lower bound. WIN fires. If the measured same-IR repaired writer gets 85% at 4,000 tokens, randomizing it with no-think DET gives approximately 80.0% at 3,300 tokens. The correct deployment is that mixture. This objection alone blocks adoption even if all other issues are fixed.

    Created by this revision, diagnostic correction: “on IR-correct units ... q4b +34 pt, q8b +23 pt in p2” substitutes unconditional discordance for conditional translation loss. E-0268 reports 103/131 and 123/131 as IR ceilings, numerically identical to the union of correct DET and IRCODE outputs. That union supplies no independent formulation-correctness labels. The claimed five points of formulation headroom therefore do not follow. Likewise, under the revision's own multiplicative equations the accuracy difference is P_B[(1−G_B)−(1−L_B)(1−e)]. Constant L alone does not imply growth when P, G or e change. A declining observed gap can coexist with unchanged translation loss. This reverses the proposed M1-versus-M2 interpretation, although it need not invalidate the deployment contest. Use a separate descriptive paired interaction on the measured outcomes and reserve a causal interpretation for an independently identified contrast.

    Still open: my previous “comparative retention under an affordable live cap” has a specified measurement but no result. The new “go if COMPILE@B retains at least 2/3 ... while s1-code@B + FACT retains at most 1/3” answers the requested screen design. Select B* only among budgets passing that screen, using the registered retention criterion and a fixed tie rule. Otherwise a budget with higher retention but excessive damage can displace the qualifying budget. The planned 656 problems per model remain unverified. Two seeds do not create 1,312 independent problems. The borrowed 1.5-point SE is a projection, not an observed bound. No existing unit-level evidence proves the proposed margin unresolvable.
  contribution: "A win would establish that allocating short reasoning to formulation and delegating execution to a compiler improves small-model MAMO solving beyond both repaired code and cheaper compiler-based allocation policies. A valid loss would retire this allocation at the selected cap for the tested model while retaining the strongest measured alternative."
  repair: "Include the already-generated same-IR repaired writer and all eligible mixtures in the deployment frontier. Correct the budget-selection rule and distinguish the observable lowering interaction from unmeasured conditional translation loss. Preserve the development screen and per-cell deployment endpoint."
  accept_if: |
    Step A evaluates the two registered budgets separately per model. A budget qualifies only if COMPILE retains at least two thirds of the THINK fixes, damages at most 10% of CHEAP-right controls, and s1-code plus FACT retains at most one third of the fixes. Select the qualifying budget with the higher COMPILE retention, breaking ties in favor of the shorter budget. If neither qualifies, apply the registered retirement or inconclusive screen without making a deployment claim. Time the complete paths in Step A and verify eligible problem counts and projected clustered precision before Step B.

    On the same Step B problems and seeds, include IR@B*→code plus FACT-1 as an eligible deployment recipe alongside s1-code@B* plus FACT-1, no-thinking DET, visible-failure escalation, and all other eligible registered controls. Construct the upper accuracy frontier over these recipes and their randomized mixtures at cost no greater than COMPILE@B*'s charged mean tokens. Charge each recipe its complete deployment cost even when generations are shared experimentally. Enforce one repair total per deployment path, including escalation. Report historical multi-repair results separately under D-108. Recompute frontier selection and costs in the paired problem-clustered interval. WIN requires a point gain of at least three points and a lower 95% bound above zero against this complete frontier. Retire only the tested budget and model when the upper bound is below three points, retaining the best qualified alternative.

    Separately report the paired DET-minus-same-IR-repaired-writer accuracy difference on the common development units at each available budget. Test the registered persistence and shrinkage predictions against the same outcome definition and population wherever the zero-budget records are comparable. Otherwise report the directly paired 1k-to-2k interaction and leave zero-budget persistence unresolved. Treat the E-0268 IR ceiling as an empirical output-union ceiling. Do not identify it with formulation correctness, identify unconditional discordance with conditional translation loss, or infer the cause of a deployment win or loss from those quantities. The mechanism diagnostic does not enter deployment WIN.
  design: "decision: whether to spend extra inference tokens on reasoning followed by deterministic lowering or retain a cheaper compiler or repaired-code policy; rival / controls: same-IR code plus FACT-1, s1-code plus FACT-1, no-thinking DET, DET escalating on visible failure, CHEAP, FACT-1, FB-1>T, FRESH+FB>T, THINK and their feasible mixtures, with historical FACT-3 reported separately; contrast: use the registered 239 MAMO development rows, 52 and 107 THINK-fixed replays plus 40 CHEAP-right controls per model. At 1k and 2k, share the IR generation between deterministic and model-written lowering. Compare retention and damage with repaired direct code, and measure paired lowering differences separately. Replay eligible existing controls. Enforce a single repair across each path; cost: 3.78M projected tokens, 1.31 GPU-hours at the assumed 800 tokens/s, within two GPU-hours and four hours wall clock if the timed shard supports it. Step B projects to 4.83 GPU-hours per model before overhead, using the shared K1 controls; go if: a registered budget meets all retention and damage thresholds and the timed complete contest fits the stated allowance with adequate clustered precision; retire if: compilation retains under one third or repaired code matches retention within one sixth at both budgets, retiring the proposed retention advantage. On full cells retire the selected policy if its upper bound is below +3 points against the complete frontier; in between: retain the incumbent, report inconclusive feasibility or deployment evidence and make no causal inference from the accuracy gap."
```
## Claude regate_2 gate row
```gate
gate:
- {id: "K3", verdict: PARK, class: moderate, pattern: "", parent: "", missing: "Fact: whether a live 1k/2k reasoning prefix raises paired DET accuracy over no-think DET on the same rows enough to clear the full hull, and whether the DET-minus-IRCODE gap holds (M1) or shrinks (M2). Cheapest measurement: Step A (about 1.3 GPU-h projected, timed shard first) on slice rows disjoint from the E-0270 ids, with IR@0/1k/2k->DET, IR@B->code+FACT-1 and s1-code@B+FACT-1. If IR@B->DET's net fixes over IR@0->DET on the slice and controls are positive and large enough at some B (see accept_if), with control damage <= 10% and s1+FACT not within 1/6 -> run Step B at that B*. If net fixes over IR@0->DET are <= 0 at both budgets, or s1+FACT matches -> retire reasoning-then-lowering on these cells.", searched: "2026-12-15; nothing new added beyond internal E-0268 p2; reused this conversation's IR2Solve full-text read (arXiv:2608.02641: GPT-4o, no thinking-budget arm) and the deterministic-compiler search, plus Codex's filed reads of arXiv:2610.36952 (Fixed Truncation) and arXiv:2501.19393 (budget forcing)", nearest: "arXiv:2610.36952 (half-trace to reasoning-off Qwen3-32B, no significant loss on Python: M2); arXiv:2501.19393 s1; arXiv:2608.02641 IR2Solve (no budget arm, no LLM-compiler isolation); internal E-0268 p2 (dev, seen units, unaudited: q4b MAMO DET 74.0% @2,459, G 0.13, IR ceiling 78.6%, DET-right/IRCODE-wrong 51 vs 6 of 131; q8b MAMO 88.5% @2,229, G 0.05, 37 vs 7; OptiBench G 0.30/0.43), E-0266 p4-p9 (decisive formulation at 5-37%; cut-and-close kept 8/27), E-0270 confirmatory prereg in review", shown: "No-think deterministic lowering beats model-written code from the same IR on Qwen MAMO dev (large paired discordance). Python-task evidence says an early prefix plus ordinary code loses nothing. No source tests whether reasoning changes the lowering gap on OR tasks.", open: "On q4b MAMO (q8b secondary): does IR@B->DET at B in {1k, 2k} beat the hull {no-think DET, escalate-on-failure DET, s1-code@B+FACT-1, FB-1>T, FRESH+FB>T, THINK, mixtures} by >= 3 pt at its mean tokens; and on a fixed IR-correct set, does the DET-minus-IRCODE gap stay >= 0.8x its B=0 value (M1) or shrink by at least half (M2)?", reason: "My earlier reason ('only a configuration choice survives') is removed: the revision registers gap_B = P_B*(L_B - G_B) with opposite-sign predictions under M1 and M2, two fixed budgets, and s1-code@B+FACT-1, no-think DET and escalate-on-failure DET as hull arms. Codex's r0 points (principle, no inference from K1, cost) are met. Deciding objections, all about the test: (a) present earlier, first raised now: the Step A go rule ('COMPILE@B retains at least 2/3 of the fixes') is relative to THINK, not to the hull point no-think DET; if DET already fixes about 40/52 of the q4b slice, a 41/52 COMPILE@2k passes the screen and Step B ties DET, reversing the go decision. Single blocker. (b) present earlier, first raised now: the slice (stored E-0258 rows) and the B* choice are not shown disjoint from Step B's 'E-0270 confirmatory MAMO units', which biases the Step B gain at B*. (c) created by this revision: the M1/M2 read 'on IR-correct units' conditions on a set that changes with B, so composition can mimic M1. Not settled anywhere, so PARK on Step A.", contribution: "Win: on small models' LP/MILP word problems, translation loss does not shrink with reasoning (M1), so a short reasoning prefix pays only when it ends in a compiled IR. Practitioners would stop reasoning before code is written and compile, rather than budget-force code and repair it. Loss: either reasoning closes the translation gap (M2), retiring the compile-after-reasoning allocation in favour of s1-code + FACT, or reasoning does not raise formulation correctness, so no-think lowering is the recipe and the reasoning stage is retired for these cells.", repair: "", accept_if: "Three edits, no new arm, unit or run: (1) Step A uses only E-0266 slice problems and CHEAP-right controls whose problem ids are outside the E-0270 confirmatory ids (report the remaining counts), and B* is chosen on those rows only. (2) The Step A go rule is: at some B in {1k, 2k}, IR@B->DET has positive paired net fixes over IR@0->DET (the B=0 rows the registered gap_B secondary already requires) on the slice rows, with net control damage <= 10%, and s1-code@B+FACT-1 retains at least 1/6 fewer fixes than IR@B->DET. Retire if IR@B->DET's net fixes over IR@0->DET are <= 0 at both budgets or s1-code@B+FACT-1 is within 1/6. Retention relative to THINK is reported only. (3) The M1/M2 secondary reads the DET-minus-IRCODE gap on units IR-correct at both B=0 and B, and reports units newly IR-correct at B separately.", design: "decision: whether small-model LP/MILP pipelines spend extra tokens on a short reasoning prefix that ends in a deterministically lowered IR, or on budget-forced code plus repair, or on neither (no-think lowering); rival / controls: IR@0->DET (no-think DET), escalate-on-visible-failure DET->COMPILE@B, s1-code@B+FACT-1, IR@B->model-code+FACT-1 (shared first stage), FB-1>T, FRESH+FB>T, THINK, historical FACT-3 reported separately (D-108); contrast: Step A on E-0266 THINK-fixed slice rows plus 40 CHEAP-right controls per cell (q4b MAMO primary, q8b MAMO secondary), restricted to problems outside the E-0270 ids, arms IR@{0,1k,2k}->DET, IR@B->code+FACT-1, s1-code@B+FACT-1, all tokens charged, budgets frozen before scoring; cost: about 3.8M tokens, about 1.3 GPU-h projected at 800 tok/s, one timed shard first, within 4 h wall clock; go if: at some B, IR@B->DET has positive paired net fixes over IR@0->DET on the slice with <= 10% control damage, and s1-code@B+FACT-1 trails it by more than 1/6 -> Step B at that B* on the E-0270 q4b MAMO units (about 4.8 GPU-h), WIN = >= +3 pt over the full hull with paired 95% LB > 0; retire if: IR@B->DET net fixes over IR@0->DET <= 0 at both budgets, or s1-code@B+FACT-1 within 1/6 -> retire reasoning-then-lowering for these cells at these budgets (M2 or formulation-bound); in between: no Step B, report the gap_B read on the fixed IR-correct set, keep no-think DET as the incumbent."}
```

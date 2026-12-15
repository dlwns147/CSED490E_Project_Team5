# E-0286: First test of batch scouts/261215-1945-Mw2G K1 (plain-Python problem semantics + deterministic engine vs direct CP-SAT, DET and the solver-code hull)

Gate: Codex REJECT strong (cannot-fail: the savings branch must compare against the joint frontier incl. mixtures and CPSAT; both routes carried; fallback charged). Claude REJECT moderate (missing comparator: DET, which also removes the solver API). Both valuable, every objection about the test -> First test (PROCESS step 1 table).

## First test brief (PI, from both gates' design lines; the more cautious rule where they differ)
- Units: 30 development problems per task (BWOR, LogiOR, optc) x Qwen3-4B, Qwen3-8B, seed 1; the same corrected-key strict reader for every arm. Development IDs only; record which.
- Arms (fresh): EVAL-1 (model writes feasible/objective predicate in plain Python; deterministic enumerate / trace engine; one repair; predetermined fallback CHEAP+FACT-1, charged), CPSAT-1 (same model writes direct OR-Tools CP-SAT code; one repair), DET->FB (E-0268 harness; IR + deterministic lowering, fallback charged). Every engine and solver call: 1 core, 30 s per attempt; timeouts = no answer; every repair and fallback counted in tokens and CPU-s.
- Arms (stored, re-executed under the common cap where incompatible): CHEAP, FACT-1..7 where available, FB-1>T, THINK; hull H = convex frontier of these plus CPSAT-1 and DET, mixtures included.
- Measure per arm per task x model: executable-within-cap rate, visible-failure rate, accuracy, in+out tokens, CPU-s, GPU-s, active params x tokens, finish reasons; EVAL path split (enumerate / trace / fallback); silent errors, rescues, damage vs CHEAP. A_E - H(T_E) and T_E / H^-1(A_E - 0.015), with the frontier recomputed in paired problem resamples (95% interval).
- Cost: about 0.3 GPU-h (+ repairs, fallback) and <= 6 CPU-h (CPU work on a Slurm CPU job or the GPU node, never the login node; Slurm output per D-129).
- **Go** (per task x model cell; both gates): EVAL executable rate >= 30% and >= 10 pt above both CPSAT-1 and DET, AND (A_E - max(CPSAT-1, DET) >= +3 pt AND A_E - H(T_E) >= +3 pt) or (T_E / H^-1(A_E - 0.015) <= 0.70 with CPU ratio <= 3). Go -> provisional claim + confirmatory prereg on untouched units for the passing cells only.
- **Retire**: DET or CPSAT-1 within 1.5 pt of EVAL and cheaper in every cell, or > 60% of EVAL units take the fallback path, or paired bounds exclude both routes in every cell.
- **In between**: stop with a `finding` line; the question and new facts go to the next batch.
- Cause is not inferred from execution rate or shared wrong answers (secondary read only).

## Codex gate (K1)
- id: "K1"
  verdict: REJECT
  class: strong
  pattern: "cannot-fail"
  parent: ""
  missing: ""
  searched: "2026-12-15. Reused searches dated 2026-12-15: 'LLM writes feasibility predicate and objective in plain Python, solver-free enumeration or tracing to MILP, optimization word problems', 'constraint programming automatic tabulation finite-domain predicates LLM-generated combinatorial solvers', and 'LLM generate MiniZinc or AMPL modeling language vs Python solver code accuracy comparison Text2Zinc small models'. Extended with 'LLM symbolic execution python checker to solver combinatorial optimization black box predicate CP-SAT arxiv 2026 December' and 'LLM predicate combinatorial problems python verification to solver optimization symbolic compilation Holey puzzle solving'. Searched project records for predicates, enumeration, itertools, CP-SAT, solver-free generation, deterministic compilation and API grounding."
  nearest: "arXiv:2605.12421 §§3.1–3.3, 4.2–4.4, Table 1 and Appendix F, https://arxiv.org/html/2605.12421v1. arXiv:2202.13250v2 TabID, literature map. E-0283 p2 retired, unaudited. E-0267 abandoned. E-0278 and E-0281 audited. E-0282 p1 descriptive, unaudited. C-0389 parked on scalar IR lowering."
  shown: "CP-SynC-XL compares model-written search, direct CP-SAT and MiniZinc on 100 problems and 2,565 instances, with four refinement rounds and 256 s evaluation. DeepSeek-V3.2 correctness is 43.9% for direct CP-SAT versus 29.1% for native Python. The audit covers 750/837 UNSAT instances across models, all attributed to mistranslation. It does not characterize every incorrect answer. TabID compiles an existing constraint model. E-0283's whitelist leaves 219/384 and 116/276 first-pass API inventions and gains only 0.35 pp over the hull in each tested cell. E-0278 confirms persistent failures and 7–17% Qwen accuracy. E-0267 shows that asking for a specification can damage correct answers. None tests model-written executable predicates with external search."
  open: "Can a small model express a sufficiently large fraction of these problems as executable predicates for exact external search to beat both direct CP-SAT and the complete measured accuracy–token frontier under common execution limits?"
  reason: "The representation decision is consequential and the deficit is real. The proposed decision rule can nevertheless ship an inferior recipe. For example, suppose CHEAP achieves 18% at 500 tokens, CPSAT 20% at 1,500, THINK 30% at 1,500 and EVAL 20% at 700, with equal CPU. EVAL saves over 30% against every individual rival within 1.5 pp or better, yet a 20% THINK / 80% CHEAP mixture achieves 20.4% at 700, and the mixture attaining 20% costs only 667. The savings branch must compare against the inverse convex frontier, including mixtures with CPSAT. Independently, advancing only cells with seed-1 gains of at least 3 pp excludes the expressly valuable equal-accuracy, low-token outcome from the three-seed decision. The executable-rate gate can also discard a winner with equal execution rates and fewer silent mistakes. Large-domain value-dependent branching aborts precisely the ordinary Python logic claimed as the advantage. The archive supplies no paired EVAL variance. At n=100, even 10% discordance and a 3 pp difference imply a single-seed half-width of about 6.2 pp. Three seeds need not narrow it substantially. The quoted 20 CPU-hours allows one attempt per arm only. One repair doubles that ceiling to 40 CPU-hours before any extra fallback or additional seeds."
  contribution: "A win would establish executable problem semantics as a cheaper or more accurate interface than solver programming for small general models on combinatorial OR tasks. A decisive loss would retire this enumeration-and-tracing interface under the stated CPU budget and establish when direct solver modeling or the existing frontier should remain the first pass."
  repair: "Use a single joint frontier containing CPSAT and every eligible measured recipe and mixture. Require paired evidence for accuracy superiority or noninferiority and savings against the least-cost frontier attaining the target accuracy. Carry both winning routes through screening. Specify the charged fallback and count every repair and fallback. Keep executable rate and branch failures diagnostic."
  accept_if: "Re-gate only if the development comparison shows an attainable frontier advantage on either registered route, with complete execution accounting and problem-cluster precision sufficient for the intended decision."
  design: "First test on the proposed 30 development problems per task for each Qwen model. Run EVAL-1 and CPSAT-1 through the actual one-repair policy, with one core and 30 s per attempt, identical strict reader and predetermined fallback. Reuse compatible CHEAP, FACT-1..7 where available, FB-1>T and THINK rows, re-executing incompatible controls under the common cap. Include CPSAT in the convex hull. For accuracy A and tokens T, estimate A_E−H(T_E) and T_E/H_inverse(A_E−0.015), recomputing the frontier in paired problem resamples. Record successful enumeration, trace aborts, silent errors, rescues and damage, tokens, logits, finish reasons, active parameters × tokens and GPU/CPU seconds. The 360 initial calls permit 720 attempts, at most 6 CPU-hours before fallback. The packet's initial 0.2 GPU-hour estimate excludes repairs and fallback. Advance cells showing ≥3 pp or ≤0.70 token ratio with noninferiority and CPU ratio ≤3, subject to projected precision. Retire this implementation where paired bounds exclude both useful routes. Otherwise hold the result as inconclusive. Do not infer the cause from execution rate or shared wrong answers."


## Claude gate (K1)
- {id: "K1", verdict: REJECT, class: moderate, pattern: "strawman-rival", parent: "C-0389 (DET, parked; E-0268 harness)", missing: "", searched: "2026-12-15 reused searches.jsonl l.468 ('LLM writes feasibility predicate and objective in plain Python, solver-free enumeration or tracing to MILP') and l.469 (CPMpy/MiniZinc/OR-Tools); 2026-12-15 web: 'LLM writes feasibility predicate and objective function, brute-force enumeration engine, optimization word problems, versus solver code, small models'; opened arXiv:2605.12421 abs, arXiv:2502.10938 abs", nearest: "arXiv:2605.12421 (arms: native Python search / Python+OR-Tools / MiniZinc+OR-Tools on CP-SynC-XL; recommends LLM 'formalize variables, constraints, and objectives for verified solvers'); arXiv:2502.10938 PEA (predicate+enumeration program, SAT/Game-of-24/planning, no OR, no solver arm); internal DET E-0268 / C-0389 parked (model IR + deterministic lowering, MAMO q4b 74.0 vs 39.7% code+FACT, OptiBench below FB-1>T; never run on BWOR/LogiOR/optc), E-0283 retired (API-whitelist decoding +0.35 pt; invention 219/384 persists)", shown: "With frontier models, solver-API formalization beats model-written search on correctness. On MAMO, removing the API with an IR and a deterministic lowering beats code+repair. Restricting decoding to the real API does not remove invention on the Qwen hard cells.", open: "On Qwen3-4B/8B and gpt-oss-20b on BWOR/LogiOR/optc, does a plain-Python predicate searched by an engine beat (i) direct CP-SAT, (ii) the stored hull and (iii) DET (the other representation with no API) at matched tokens and CPU?", reason: "Premise holds: the Qwen hard cells are 7-17% with API invention dominant (E-0278), and E-0283 shows decoding-side grounding fails, so a representation with no API is a live route that no paper tests. But the WIN compares EVAL only to max(CPSAT-1, hull). DET is the project's own eligible no-API representation (E-0268 harness exists) and is in neither. Concrete rival: DET->FB at ~2.3k tokens ties EVAL on BWOR/LogiOR/optc. The WIN still selects EVAL, though the recipe that should be selected is whichever of DET and EVAL is cheaper, and the 'plain Python semantics' mechanism is not separated from 'no API'. CP-SAT is integer-only, so continuous LP units (common in BWOR/LogiOR) fall back. The fallback recipe is unnamed, and if it is CHEAP then EVAL partly is CHEAP.", contribution: "Win: for 4-20B open models on combinatorial OR word problems, asking for a plain-Python feasibility predicate and objective searched by a deterministic engine beats direct CP-SAT code, the repair hull and a scalar IR with lowering at matched tokens and CPU. Small models should state semantics, not write solver code. Loss: the paper's 'formalize in a solver API' recipe (or DET) holds for small models on these tasks, and the solver-free predicate route is retired for them.", repair: "Add DET->FB (E-0268 harness, its fallback charged) as a third arm. WIN becomes EVAL >= +3 pt over max(CPSAT-1, DET->FB, hull) at <= its tokens, or <= 0.7x the tokens of every arm within -1.5 pt. Tie rule covers all three. Name the fallback recipe for non-enumerable / non-traceable units (continuous vars) and charge it. Report the share of units on each path.", accept_if: "", design: "First test (dev, exploratory). Arms: EVAL-1 (fallback = CHEAP+FACT-1, charged), CPSAT-1, DET->FB, plus the stored hull (CHEAP, FACT-1..5, FB-1>T, THINK and mixtures). Units: 30 dev problems per task (BWOR, LogiOR, optc), Qwen3-4B and Qwen3-8B, seed 1, 30 s / 1-core cap on every engine and solver call, same corrected-key reader. Cost ~0.3 GPU-h + <=4 CPU-h. Measure per arm: executable-within-cap rate, visible-failure rate, accuracy, in+out tokens, CPU-s, and the EVAL path split (enumerate / trace / fallback). Go to the full contest (candidate step 1 plus the DET arm) if EVAL's executable rate is >= 30% and >= 10 pt above both CPSAT-1 and DET in some Qwen task, AND EVAL accuracy minus max(CPSAT-1, DET) >= +3 pt on that task. Retire EVAL if DET or CPSAT-1 is within 1.5 pt of EVAL and cheaper in every task x model, or if more than 60% of EVAL units take the fallback path. Between the two: run the full contest only on the task x model cells that passed the go rule; record the others as not decided."}

**K1 (rated moderate; verdict REJECT for a missing comparator).**
- **Why it's worth running:** It targets the cells where the project is stuck. Qwen accuracy on BWOR, LogiOR and optc is 7–17% (E-0278). Restricting decoding to the real solver API already failed to help (E-0283: +0.35 pt, and invented API calls barely fell).
- **What is new:** No paper has tested this setup: the model writes only a `feasible`/`objective` predicate and a deterministic engine searches. The closest papers are arXiv:2605.12421 (frontier models, no predicate arm) and PEA (no OR tasks, no solver contest).
- **The missing comparator:** The contest leaves out the project's own DET arm (E-0268): the model writes an intermediate formulation and a deterministic compiler translates it for the solver. DET also has no solver API, so it removes API invention too. It has never been run on these three tasks.
  - If DET ties EVAL, the current win rule would still ship EVAL, even though the gain would come from removing the API, not from plain-Python semantics.
  - The design below adds DET as an arm and folds it into the comparator.

## K1

- **title:** Plain-Python problem semantics with a deterministic engine, contested against direct CP-SAT modeling code and the solver-code hull, for small models on BWOR, LogiOR and optc.

- **root_question:** For small general models on combinatorial OR word problems, which first-pass representation should a training-free pipeline ask for: plain-Python semantics (domains, a `feasible(x)` predicate and an `objective(x)`) searched by a deterministic engine, or direct CP-SAT modeling code? The decision turns on at least +3 pt, or at most 0.7× the tokens at non-inferior accuracy, against both direct CP-SAT and the solver-code hull, under the same per-attempt CPU cap.

- **contribution:** The two outcomes change different practices.
  - If EVAL wins: practitioners stop asking small models for solver code on combinatorial word problems. The model only states what is feasible and what is optimized, and the engine guarantees the optimum over the declared domains.
  - If direct CP-SAT wins or ties more cheaply: the field's recommendation "formalize in a solver API" (arXiv:2605.12421) extends to 4-20B open models. The solver-free direction is retired on these tasks.

- **source_type:** bridge (our observation × a paper's account)

- **source:**
  - **E-0282 p1** (unchanged). On BWOR/LogiOR/optc, THINK's fixes drop the solver for itertools/math enumeration in 12-19 units per cell. Without it, the intervention has no measured basis.
  - **E-0266 p9.** On the hard tasks, THINK's fixes are formulation changes and CHEAP give-ups; Qwen3-4B's visible failures are 52-81%, mostly its own library errors. Without it, the API-error share of the mechanism is unsupported.
  - **Codex read of E-0267 SPEC.** BWOR specs were fully correct in 0/6 cases with sequential, priority or logical structure. Without it, the encoding-error share is unsupported.
  - **arXiv:2605.12421, Table 1 and audit.** Direct Python + OR-Tools has the highest all-instance correctness (DeepSeek-V3.2 0.439 vs native Python 0.291). The audited UNSAT mass is entirely mistranslation of the text (attention drift 38%, schema 36%, recall 16%, sentinels 10%), not encoding. This supplies the rival and the omitted control. My earlier "60.9%" was native Python's fidelity conditional on returning an answer, not correctness; this candidate corrects that.
  - **E-0266 p2.** Independent samples give the same wrong number in 39-55% of wrong pairs on BWOR/LogiOR. This bounds the share that is misreading.
  - E-0268 (DET on MAMO) is dropped from the source list: it does not run on these tasks, so it changes neither the test nor the rival.

- **first_pass:** Stage-2 K1, repaired after the pre-gate attack. Three changes:
  - a direct CP-SAT arm under the same backend, CPU cap, reader and one-repair rule;
  - CPU charged inside the decision;
  - a live generation pilot replaces the THINK-program proxy as the feasibility step.

- **thesis:** new. On combinatorial OR word problems for small models, is the residual caused by solver encoding and the API, or by reading the text? arXiv:2605.12421 found reading errors dominate for frontier models.

- **hypothesis:** Small models fail in two ways that a predicate avoids and direct CP-SAT does not:
  1. **API invention.** Qwen3-4B on the hard tasks has 52-81% visible failures, mostly its own library errors. EVAL has no API by construction; CP-SAT keeps one.
  2. **Encoding logic as solver constructs.** CP-SAT requires `OnlyEnforceIf` reification, `AddCircuit` or `AddElement` for priority, sequencing, routing and linking. In a predicate these are plain if/for statements over concrete values.

  Algorithm EVAL is unchanged:
  - One no-think call writes DOMAINS, `feasible` and `objective`.
  - The engine enumerates if the domain product is at most 1e7, a size computed before any search starts, so oversized problems cost no CPU.
  - Otherwise it traces the predicate into CP-SAT. Branching on a variable value aborts the trace, and the unit falls back.
  - On a crash or a timeout, the model gets one FACT-style repair; per D-123, a new method gets one repair.

  Prediction, with each mechanism carrying its own signature:
  - EVAL minus CP-SAT is at least +3 pt for Qwen3-4B and Qwen3-8B, coming mostly from fewer visible failures and from units labelled structure, linking or logic.
  - For gpt-oss-20b, with fewer API errors, EVAL ties CP-SAT within ±1.5 pt.
  - Units labelled misread data or coefficient show no difference.

  An alternative intervention was weighed and rejected: CP-SAT restricted to the real API by decoding. That is E-0283, retired at +0.35 pt, and it would leave encoding errors untouched. EVAL is the stronger option because it removes both failure modes.

- **rival:**
  - **(a) Direct CP-SAT (CPSAT-1): the paper's recipe, the strongest omitted eligible arm.** Same model, a one-shot `cp_model` program, one FACT repair, same CPU cap and reader. Under the paper's account (the bottleneck is reading), EVAL and CP-SAT carry the same misreading, and CP-SAT is cheaper or ties. The attacker's outcome is CPSAT 56% at 800 tokens against EVAL 55% at 840. It must select CPSAT, and the WIN below does select it.
  - **(b) The measured hull** of stored CHEAP, FACT-1..5, FB-1>T and THINK rows, with their mixtures. Its outcome: EVAL is at most +1 pt over it, and the hull is kept.

- **estimand:** Per task × model (BWOR, LogiOR, optc × Qwen3-4B, Qwen3-8B, gpt-oss-20b), the paired accuracy difference EVAL-1 minus max(CPSAT-1, matched-token hull), with:
  - all in+out tokens charged, including repairs and fallbacks;
  - the same per-attempt CPU cap for every arm;
  - mean CPU-s per problem in each arm, counting failed enumeration, tracing, timeouts and repair execution.

- **poc:**
  - **Step 0, the missing feasibility fact, measured live.** Qwen3-8B and Qwen3-4B, 30 dev problems per task, arms EVAL and CPSAT, one sample each, no repair.
    - Measure per arm: (i) compile and finish within 30 s on 1 core; (ii) visible-failure rate; (iii) accuracy.
    - PARK if EVAL's executable rate is below 30%, or if it is not at least 10 pt above CPSAT's executable rate in either model. Either result removes the API/encoding route to a win.
    - Cost: about 0.2 GPU-h, and at most 360 × 30 s ≈ 3 CPU-h worst case (it should be far less).
  - **Step 1.** All problems of the three tasks; per-task counts to be read from the records (about 80-170 each, unverified).
    - Seed 1, arms EVAL-1 and CPSAT-1, live, per model. Stored seed-1 rows supply the hull, re-scored with the same corrected-key reader.
    - Cap for every solver or engine call in every arm: 1 core, 30 s. CP-SAT runs with `num_workers=1`. A timeout counts as no answer.
    - Seeds 2-3 only for cells with a point estimate of at least +3 pt.
    - Cost: about 2 × 1.2k tokens × ~400 problems × 3 models, about 1.5 GPU-h. CPU at most 2,400 attempts × 30 s ≈ 20 CPU-h worst case, on Slurm CPU. Wall clock under 3 h.

- **win_kill:** Per task × model, never pooled; seeds 1-3; paired 95% intervals clustered by problem.
  - **WIN (EVAL ships as the first pass in that cell):** both conditions hold in at least 2 of 3 tasks for one model:
    - EVAL-1 is at least +3 pt above max(CPSAT-1, hull) at no more tokens than the comparator, or it uses at most 0.7× the tokens of every arm within -1.5 pt of its accuracy;
    - its mean CPU-s per problem is at most 3× CPSAT-1's.
  - **Tie rule:** when EVAL and CPSAT are within ±1.5 pt, select the one cheaper in tokens, then in CPU-s.
  - **CPSAT ships instead:** CPSAT-1 meets the WIN conditions against the hull and EVAL does not beat CPSAT. EVAL is retired, and the recipe of arXiv:2605.12421 is adopted for small models in that cell.
  - **KILL, family retired for small models on these tasks:** the upper bound of EVAL minus max(CPSAT, hull) is below +3 pt and the token ratio is above 0.85 in every cell.
  - **Inconclusive:** an interval that crosses +3 pt after seeds 1-3. Report it as inconclusive with its half-width.
  - **Both EVAL and CPSAT beat the hull and they tie:** the cheaper ships. If they rescue disjoint units, an EVAL→CPSAT cascade is a separate follow-up question, not part of this WIN.
  - +3 pt is the project's standing minimum useful margin (E-0280).

- **secondary:**
  - Visible-failure rate per arm, with API invention zero in EVAL by construction.
  - EVAL minus CPSAT split by E-0282 error label (structure/linking/logic vs misread data/coefficient).
  - Same-wrong-number rate between EVAL and CPSAT on units both get wrong. A high rate supports the reading account (arXiv:2605.12421 audit).
  - Engine path split (enumeration / trace / fallback) and CPU-s distribution.

- **arithmetic:**
  - **Tokens:** CHEAP is about 0.8-1.1k (E-0267 dev MAMO; borrowed from another task). EVAL and CPSAT one-shot are each assumed at about 1.0-1.4k, unmeasured; step 0 measures them. One repair at about 1.5k × the visible-failure share f is charged to its arm.
  - **CPU:** at most 30 s per attempt for every arm. Mean CPU-s per problem is reported, and enters the WIN and tie rules.
  - **Borrowed sizes:**
    - THINK-enumeration fixes of 12-19 units per cell (E-0282 p1; THINK on loop misses). This is an upper indication, not an estimate of EVAL's gain.
    - The DeepSeek-V3.2 gap of +14.8 pt between direct CP-SAT and native Python (arXiv:2605.12421, frontier model, model-written search). It does not transfer to a predicate-plus-engine design and is only the rival's prior.
  - **Precision:** at n ≈ 100 per cell and seed with paired correlation about 0.5 (assumed), the half-width is about 5-7 pt at seed 1 and about 3-4 pt over seeds 1-3. Effects near +3 pt may remain inconclusive; that outcome is allowed and is reported as such.

```repair
repair:
- {id: "K1", answers: ["omitted direct CP-SAT control -> CPSAT-1 arm (same model, backend, 30 s/1-core cap, reader, one repair); WIN requires EVAL above max(CPSAT-1, hull); tie rule selects the cheaper", "counterexample CPSAT 56%@800 vs EVAL 55%@840 -> under the new WIN, EVAL is neither +3 pt nor <=0.7x tokens vs CPSAT, so CPSAT ships", "60.9% misquoted as correctness -> corrected to fidelity; all-instance correctness 0.439 vs 0.291 now cited as the rival's prior", "CPU reported but not decisive -> equal per-attempt CPU cap for all arms, timeouts count as no answer, failed enumeration/trace/repair charged, CPU-s ratio <=3x inside WIN and tie rule; the domain product is computed before any search starts so oversized problems cost no CPU", "THINK programs do not measure EVAL executability -> step 0 is a live EVAL vs CPSAT pilot measuring compile/finish rate within the cap, PARK unless EVAL is executable on >=30% and >=10 pt above CPSAT"], changed: "contest now EVAL vs direct CP-SAT plus hull under equal CPU caps; mechanism split into API invention and solver-construct encoding, each with its own prediction (Qwen gain, gpt-oss tie, no gain on misread data); feasibility measured on live EVAL generations; E-0268 dropped from the sources as decoration", dropped: ""}
```


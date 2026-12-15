# E-0258 · Repeat the fact-only re-solve up to 3 times, with usage facts (signatures + accepted argument forms), on Qwen3-4B (D-091)

**In plain words**: after a cheap solve fails visibly, we re-solve without the failed code, giving checked facts about the
library calls that failed. Re-solves still fail mostly because the model invents a different wrong call (E-0246: 38% of
Qwen3-4B re-solves), and our facts gave names more than usage. Here the facts give, for each failing call and for the real
members to use instead, the verified signature / accepted argument forms and one doc line, and the re-solve is repeated up to
3 times (facts accumulate). Does accuracy keep rising, and at what tokens compared with THINK and with self-debugging?

- Id: E-0258 · Type: discriminative
- Model: Qwen3-4B only (E-0239 serving / sampling / sandbox / strict reader). Tasks: OptiBench third 202, MAMO audited 656,
  BWOR 82, LogiOR 92, optc 128; seeds 1..3 (E-0239 seed formula; round r uses seed + 1000 r); all problems.
- Visible failure (label-free, fixed): runtime error, timeout, or no parseable answer (E-0239 rule).
- Facts (E-0247 v2 extractor, extended; frozen code before any eval lane; no executed examples): for each library symbol named
  in the failure (attribute / import / type / overload errors): exists or not; if it exists, its verified signature or the list
  of accepted argument forms (overloads) and the first doc line; if not, the top-3 real members by name similarity (and members
  of the same object that match the failing call's role, e.g. value / objective / constraint), EACH with its signature or
  accepted argument forms and first doc line. Rendered compactly (<= 400 tokens per round).
- Arms (all tokens charged, in+out per problem):
  - Stored (E-0239 rows, Qwen3-4B): CHEAP; THINK; SD-1..SD-3 = self-debugging rounds 1-3 (failed program + error, chained,
    repplain1..3); DOC-1 (BM25 docstrings in the repair).
  - New: FACT-k (ours, k = 1..3): CHEAP; on a visible failure, a fresh re-solve = original prompt + the facts of every
    failure so far (no failed code); repeat on a new visible failure, at most 3 re-solves. FACT-1 / FACT-2 / FACT-3 are
    prefixes of the same run.
  - New: FRESH-k (rival, k = 1..3): the same loop with the original prompt only (no facts), same seeds and trigger.
- Primary decision (per task):
  (D2) gain of FACT-3 and FACT-1 vs the upper hull of {CHEAP, THINK, SD-1, SD-2, SD-3, DOC-1, FRESH-1, FRESH-2, FRESH-3}
  (+ null, mixtures, free disposal) at their in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt
  per draw); studentized max-t over 10 tests with the E-0253 Review-2 finite-sample rule for sparse cells; WIN gain >= +0.01
  and lcb > 0; FUTILE upper bound < +0.01.
  (D1) FACT-3 vs THINK: accuracy >= THINK - 1 pt (one-sided paired 95% bound) at <= 0.5 x THINK's mean in+out tokens.
  Rows: tasks_won = tasks with a D2 WIN. WIN iff >= 2 tasks including >= 1 of BWOR / LogiOR / optc; KILL iff all 10 FUTILE.
- Secondary: accuracy by round (FACT-1..3 vs FRESH-1..3 vs SD-1..3); share of re-solves that invent a new wrong call, repeat a
  flagged call, switch library; fact length; D1 per task.
- Hypothesis: usage facts + 2-3 fresh rounds remove the API chain errors that one round leaves (E-0246), so FACT-3 beats
  self-debugging and plain resampling at matched tokens, and on MAMO / OptiBench reaches THINK's accuracy at < 1/2 tokens.
- Rival: further rounds mainly add samples: FACT-k == FRESH-k; or the remaining failures are formulation errors.
- Sanity: (0) stored rows reproduce E-0239 q4b cells; (1) facts frozen (code sha) before eval lanes; (2) smoke 2 tasks x 5
  problems x new arms through the production scorer.
- Budget: ~6,500 re-solves x 2 arms x ~1.5k tokens; ~2-3 GPU-h; gpu-server + gs11 + gpu-server-2. Executor $12. Speed first (D-087).
- Actions: win -> repeated fact re-solve is the method; next model family; kill -> stop repeating.

```predictions
- {role: win, metric: tasks_won, group: fact, direction: above, threshold: 1.5, p: 0.35}
- {role: kill, metric: tests_not_futile, group: fact, direction: below, threshold: 0.5, p: 0.2}
```

Review 1 (Codex, 3 blocking). Issues 1 and 2 accepted as proposed; issue 3 overridden by the user (overrides the lines above):
- Prefix frontier (issue 1): FACT-2 is tested against the hull + FACT-1; FACT-3 against the hull + FACT-1 + FACT-2 (charged
  costs). A task counts toward promoting REPETITION only if FACT-2 or FACT-3 clears that frontier; FACT-1 has its own decision
  (vs the hull). tasks_won counts tasks where FACT-1, FACT-2 or FACT-3 wins its test; the repetition claim is reported separately.
- Fallback policies (issue 2): the stored Qwen3-4B one-repair and fallback policies used in E-0246 (FB-1, FB-1>T, CHEAP>T,
  FRESH+FB, FRESH+FB>T where stored) join every task's hull with paired accuracy and charged tokens per draw.
- Names-only control (issue 3): NOT added. User, 2026-12-08 (D-092): "애초에 이렇게 정확한 정보를 주는게 목표잖아" - the
  method is giving accurate checked facts; splitting names from usage is not a question we are deciding. The result is stated
  as "facts (names + usage)", never as "usage details beat names". Decision row in process/decisions.jsonl.
- Revision 1: 2026-12-08, before any data. Locked after review 1.

Revision 2 (2026-12-08 ~03:0x, user: "좀 결과 빨리 찍어야 되는데 ... 베이스라인 중요한 거만 남겨봐" / "다른 모델들에 대해서도 실험해봐야 되잖아";
before any eval data; overrides the lines above where they differ):
- Models (each alone): Qwen3-4B, Qwen3-8B, gpt-oss-20b (cheap = reasoning effort "low", THINK = "high"), Llama-3.1-Nemotron-Nano-8B
  (cheap = "detailed thinking off", THINK = "detailed thinking on"). Same harness, prompt, strict reader, sandbox for all.
- Arms kept (all tokens charged): CHEAP; THINK; SD-1..SD-3 (Self-Debugging, Chen et al. ICLR 2024: failed program + error,
  chained); DAG++ (Jain et al. ICSE-SEIP 2025, adapted: before running, the program's library calls are checked against the
  installed library index; if any is missing, BM25 docstrings of those names (E-0239 doc index) are added and the program is
  regenerated once, no execution feedback); FACT-1..FACT-3 (ours). Stored rows are reused where they exist (Qwen3-4B / 8B:
  CHEAP, THINK, SD-1..3; plus E-0246 fallback policies in the hull per Review 1); everything else is generated.
  THINK for gpt-oss-20b and Nemotron: seed 1 only (cost; stated); all other arms seeds 1-3.
- Dropped: FRESH-k (plain resampling; the stored Qwen RESAMPLE-1 stays in the Qwen hulls), DOC-1 outside the Qwen hulls,
  De-Hallucinator (cited, not run).
- Decision per model x task (20 cells): FACT-1 / FACT-2 / FACT-3 vs the hull of the kept arms (+ shorter FACT prefixes per
  Review 1 issue 1); max-t over the 60 tests; finite-sample rule as before. models_improved = models with WIN cells in >= 2
  tasks including >= 1 of BWOR / LogiOR / optc. WIN iff >= 2 models including >= 1 non-Qwen; KILL iff all 60 tests FUTILE.

Deviation (2026-12-08 05:2x, PI, user "다시 돌려봐"; before any final scoring): gpt-oss-20b THINK (reasoning high) was cut at
max_tokens 16,000 on 27-85% of rows (no program), so it did not measure the thinking mode. It is regenerated with
max_tokens 32,000 (seed 1, rows in rloop_raw/E-0258/raw_t32k) and REPLACES the 16k THINK rows in every gpt-oss hull; the 16k
rows are reported as a secondary line. No other arm changes.

Deviation 2 (2026-12-08 ~07:5x, PI error corrected, user "다시 측정해봐"): the Revision-2 choice THINK = reasoning effort "high" for
gpt-oss-20b was a PI error (E-0232 had validated "medium": <6% cut at 16k). gpt-oss THINK is regenerated at "medium", 16k cap
(E-0232 setting), seed 1, rows in rloop_raw/E-0258/raw_tmed; it REPLACES the high rows as the gpt-oss THINK baseline in every
hull; high (16k and 32k) is reported as a secondary line. The verdict is recomputed with it. Medium runs seeds 1-3 (seed 1 first; user).

Deviation 3 (2026-12-08 ~08:4x, user: does the information itself help, incl. gpt-oss?): FRESH-1..3 restored as a descriptive
control: the identical FACT loop (same trigger, rounds, seeds (100 r + seed) * 1000 + crc) with no fact block, for gpt-oss-20b,
Qwen3-8B, Qwen3-4B, seeds 1-3. Reported as FACT-k minus FRESH-k per model x task (paired, problem bootstrap); the registered
verdict is not changed by it.

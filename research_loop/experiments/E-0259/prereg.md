# E-0259 · Verified tool facts injected into the thinking stream (no restart), Qwen3-8B and Qwen3-4B (D-095)

**In plain words**: in thinking mode the model still writes programs that crash on invented solver APIs (Qwen3-8B THINK:
18-36% runtime errors on the hard tasks; Qwen3-4B 40-67%). Instead of a new solve after it finishes, we pause generation as
soon as a program block is closed, run that program in the sandbox, and if it fails visibly we append to the SAME stream a
short note with the checked facts of the failing calls (E-0258 FACT block: verified signatures / accepted argument forms /
one doc line for the failing symbol and its top-3 real replacements), then let the model continue. No failed-code re-paste,
no new conversation; the prefix is reused.

- Id: E-0259 · Type: discriminative
- Models (each alone): Qwen3-8B, Qwen3-4B (E-0239 serving, THINK prompt and sampling, sandbox, strict reader; max_tokens as
  E-0239 THINK, counted over the whole stream including injected text).
- Tasks: OptiBench third 202, MAMO audited 656, BWOR 82, LogiOR 92, optc 128; seeds 1..3 (E-0239 THINK seed formula); all problems.
- Arms (all tokens charged; in = prompt + every injected note re-read as context of the continuation calls, out = generated):
  - THINK: stored E-0239 rows (reference; same seeds).
  - THINK-NOINJ: the new pause-and-continue harness with the check run but nothing injected (same pauses, same seeds) -
    isolates the harness from the facts.
  - THINK-INJ (ours): pause at each closed ```python block (inside or after thinking); run it (E-0239 sandbox, same time
    limit); on a visible failure (runtime error / timeout / no parseable answer printed) append "\n\nI checked this against the
    installed libraries:\n<facts>\n" and continue; at most 3 injections; the final answer is read from the final program as in
    E-0239 (last program run).
- Primary decision (per model x task, 10 cells): THINK-INJ vs the upper hull of {THINK, THINK-NOINJ} (+ null, mixtures, free
  disposal) at THINK-INJ's in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt per draw);
  studentized max-t over 10 tests with the E-0253 Review-2 finite-sample rule; WIN gain >= +0.01 and lcb > 0; FUTILE upper < +0.01.
  Rows: cells_won. WIN iff >= 3 cells including >= 1 of BWOR / LogiOR / optc; KILL iff all 10 FUTILE.
- Secondary: injections per problem; share of injected problems that end correct; runtime-error share per arm; extra tokens
  vs THINK; THINK-INJ vs E-0258 FACT-3 and SD-3 (cheap-mode policies) on accuracy and tokens.
- Hypothesis: verified facts at the moment of failure let the thinking model fix the API slip in place at a small token cost.
- Rival: the model ignores notes inside its own stream, or the pause harness alone changes the outputs (THINK-NOINJ == THINK-INJ).
- Sanity: (0) THINK-NOINJ reproduces THINK's accuracy within seed noise per cell (|diff| <= 3 pt); (1) smoke 2 tasks x 5
  problems per model through the production scorer.
- Budget: 2 models x 2 arms x 1,160 x 3 at ~8-13k tokens; ~10-15 GPU-h; gpu-server + gs11 + gpu-server-2 after E-0258. Seed 1 lanes first.
  Executor $15.
- Actions: win -> facts-in-thinking is the method's thinking-mode variant; next model family; kill -> drop it.

```predictions
- {role: win, metric: cells_won, group: inj, direction: above, threshold: 2.5, p: 0.35}
- {role: kill, metric: tests_not_futile, group: inj, direction: below, threshold: 0.5, p: 0.25}
```

Review 1 (Codex, 3 blocking). Issues 1 and 3 accepted as proposed; issue 2 overridden by the user's scope (overrides above):
- Frontier (issue 1): the paired E-0258 FACT-1..3 and SD-1..3 (cheap-mode) policies of the same Qwen model x task join the
  primary hull, rebuilt per bootstrap draw; the next-family decision uses that frontier.
- Trigger position (issue 3): the mixed trigger (a closed block before OR after the thinking delimiter) is kept; the decision is
  scoped to "same-stream repair during or right after thinking". The position of every injection (inside / after thinking) is
  recorded and reported per cell; no claim specific to intervening inside the reasoning is made unless the inside-only subset
  carries the gain (reported, descriptive).
- Status-only control (issue 2): NOT added. User D-095 ("우리거만 ... 빨리 결과 보고 싶은데": only our arm, fast). Consequence:
  the result is stated as "same-stream feedback with verified facts", never as "the facts (beyond a failure notice) cause the
  gain". Decision row in process/decisions.jsonl.
- Revision 1: 2026-12-08, before any data. Locked after review 1.

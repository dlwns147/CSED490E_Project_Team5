# E-0261 · Better replacement selection in the fact block (FACT-v3) vs E-0258 FACT, Qwen3-4B / 8B (D-096)

**In plain words**: E-0258's facts list, for a missing member, the 3 real members with the most similar NAME; often 2 of 3 are
internal (e.g. SumArray.Value -> solution_value, AddSelfToCoeffMapOrStack, OVERRIDDEN_OPERATOR_METHODS). FACT-v3 picks the 3
replacements by fixed rules: drop private / dunder / ALL-CAPS constant / non-callable internal members; prefer members with a
docstring; prefer members whose name shares the failing call's role word (value / solution, minimize / maximize / objective,
constraint / add, var / variable, status / optimal, infinity); ties by name similarity; fill with the owner's documented public
methods. Everything else (signatures / accepted forms / doc line, <= 400 tokens, no failed code, up to 3 rounds, accumulation,
seeds, trigger) is E-0258 FACT unchanged.

- Id: E-0261 · Type: discriminative · Models: Qwen3-4B, Qwen3-8B · Tasks: the five, seeds 1..3, all problems.
- Arms: FACT-v3-1..3 (new); stored E-0258 rows: CHEAP, THINK, SD-1..3, DAG++, FACT-1..3, and the Qwen fallback policies.
- Primary decision (per model x task, 10 cells): FACT-v3-k (k = 1..3) vs the E-0258 hull + E-0258 FACT-1..3 + shorter FACT-v3
  prefixes, at its in+out tokens; paired bootstrap over problems (2,000 draws, seed 0, hull rebuilt per draw); studentized max-t
  over 30 tests with the E-0253 Review-2 finite-sample rule; WIN gain >= +0.01 and lcb > 0; FUTILE upper < +0.01.
  WIN iff >= 2 cells; KILL iff all 30 FUTILE.
- Secondary: share of fact blocks whose replacements include the member the model then uses successfully; paired FACT-v3 - FACT
  per round; fact tokens.
- Sanity: (0) on stored E-0258 failures, FACT-v3 and FACT blocks differ only in the replacement lists (diff check on 50);
  (1) smoke 2 tasks x 5 problems x q4b through the production scorer.
- Budget: ~2-3 GPU-h (cheap-mode re-solves on failures only). Executor $10. Speed (D-087): lanes right after smoke.
- Actions: win -> FACT-v3 replaces FACT in the method; kill -> keep FACT.

```predictions
- {role: win, metric: cells_won, group: v3, direction: above, threshold: 1.5, p: 0.3}
- {role: kill, metric: tests_not_futile, group: v3, direction: below, threshold: 0.5, p: 0.3}
```

Review 1 (Codex, 3 blocking, all accepted as proposed; overrides the lines above):
- Development evidence (issues 1, 3): the role-word rules were informed by stored E-0258 / E-0246 failure messages on these
  tasks (aggregate error counts and the mamo_easy-27 example), so no untouched problems remain. E-0261 is an IMPLEMENTATION
  decision between two selectors of the same checked-facts method (development evidence), not a research claim; no statement
  that role matching retrieves missing members or that distractors mislead is made from it. Both lists (FACT and FACT-v3), the
  emitted call and its success are recorded for descriptive reporting.
- Cell-specific adoption (issue 2): adoption is per model x task x prefix; FACT stays wherever FACT-v3 does not win its own
  test. The overall row counts winning cells only for reporting.
- Revision 1: 2026-12-08, before any data. Locked after review 1.

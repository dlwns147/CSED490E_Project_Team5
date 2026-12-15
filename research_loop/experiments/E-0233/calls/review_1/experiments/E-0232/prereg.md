# E-0232 · Error-type routing without examples vs agents and cascades (idea 1, D-037)

- Id: E-0232
- Gap: idea 1's gains so far came with a retrieved solved example (E-0228; OURS = DIFF), which the user dropped. Agents
  (Self-Debugging, Chen et al. 2023; Reflexion, Shinn et al. 2023) retry every failure the same way; cascades (MoT, Yue
  et al. 2023; Snell et al. 2024 / DIFF) escalate on disagreement or difficulty without asking what failed. E-0231 shows
  two kinds of failure in no-example cheap OR programs: visible ones (API misuse, environment, status, output, own-code
  crash: 21-56% of rows by model) and silent wrong values (~15%, mostly formulation). Whether routing BY FAILURE TYPE
  (visible -> cheap repair with the tool's own information; silent -> think) beats both families at equal cost is open.
- Estimand: pooled over 15 cells (Qwen3-8B, gpt-oss-20b, Qwen3-32B-AWQ x OptiBench third 202, MAMO audited 656, BWOR 82,
  LogiOR 92, optc 128), OURS's accuracy minus the upper hull of the baseline (tokens, accuracy) points at OURS's tokens.
- Hypothesis (mechanism): a visible failure carries its own cause (the traceback names the call; the library states the
  signature), so a non-thinking repair fixes it at a fraction of a think's cost; a silent wrong value carries no cause,
  so only re-reasoning can fix it, and only disagreement can reveal it. Spending thinking only on silent-suspect items
  therefore dominates agents (which spend repairs on silent errors they cannot see, or think on everything) and
  cascades (which think on visible failures a cheap repair would fix).
- Rival mechanism: visible failures are markers of a model that does not understand the problem; a cheap repair turns a
  crash into a running but wrong program (records 10-18: fixing the API raised pass-but-wrong 30% -> 38%). Opposite
  prediction: cheap-repair fix rate on visible failures << THINK's on the same items, repaired programs disagree or are
  silently wrong, and OURS falls at or below DIFF.
- Code change: new
- Inputs: experiments/E-0230/code (gen.py, lane.sh, launch scripts; copy), experiments/E-0228/code (build / common reader;
  copy), experiments/E-0231/code/classify.py (failure categories; copy), E-0230 / results/x3 no-example rows where prompt,
  model, settings and seed match (list them), experiments/E-0232/inputs/run_nlopt.py (P_FREE, P_MIP on MAMO as E-0230 N,
  correct(), OR_CLEAN=1). No example of any kind in any prompt.
- FEEDBACK (identical in every repair arm, built deterministically, no human text beyond fixed field labels): the last
  1,500 characters of stderr / the status line; for each library symbol named in the traceback, its signature and
  docstring read by introspection in the sandbox (inspect.signature / __doc__, first 600 characters); the list of solver
  packages importable in the sandbox (probed once by import); the reader's output contract (one number on the last line).
  PLAIN feedback (ablation) = the stderr / status line only (standard self-debug).
- Answer contract (review_2 issue 3; one contract for routing, feedback and grading): an answer is a number on the last
  stdout line OR the exact terminal line "No Best Solution" (the generation prompt's required output for infeasible /
  unbounded problems, credited by correct()); two "No Best Solution" answers agree. Visible failure = crash, timeout, or
  no answer under this contract (incl. a solver diagnostic without a terminal answer) (E-0231 A, B, C, D, X). Silent = an
  answer. The FEEDBACK's output-contract line states this same contract. The smoke exercises both a terminal "No Best
  Solution" answer and a diagnostic without one.
- Arms (each per seed s in 1..3, s' = s%3+1; no example anywhere):
  - CHEAP: one non-thinking program (Qwen3 no thinking, gpt-oss low effort), seed s.
  - THINK: one full-think program, seed s, all problems.
  - SC-3: majority of THINK s1..s3.
  - DIFF (MoT / Snell): CHEAP s and s' both give values and agree (run_nlopt.correct tolerance) -> accept, else THINK s.
  - AGENT-3: CHEAP s; on a visible failure, FEEDBACK -> non-thinking repair, up to 3 turns; answer = first value.
  - AGENT-THINK-2: THINK s; on a visible failure, FEEDBACK -> thinking repair, up to 2 turns.
  - OURS: CHEAP s and CHEAP s', each with ONE non-thinking FEEDBACK repair on a visible failure; both give values and agree
    -> accept; else THINK s.
  - OURS-PLAIN (ablation): OURS with PLAIN feedback.
  - RESAMPLE (review_1 issue 1; decision rival): OURS with the repair replaced by a FRESH cheap draw from the original
    prompt (seed 100+s for branch s, 100+s' for branch s'; independent of the sibling), same trigger, same agreement gate,
    same THINK fallback, actual tokens charged.
  - REVISE (review_2 issue 1; decision rival): OURS with the repair prompt = the problem + the failed program + a fixed
    revision request ("The program above did not produce a valid answer. Revise it."), WITHOUT any execution detail
    (no stderr, no status line, no library information); same branches, trigger, gate, fallback; actual tokens charged.
- Hull (decision): per cell, the upper hull of CHEAP, THINK, SC-3, DIFF, AGENT-3, AGENT-THINK-2, RESAMPLE, REVISE (+ null point, randomised
  mixtures, free disposal) at OURS's tokens; not OURS / OURS-PLAIN. gain_vs_hull = problem-weighted mean of cell gains
  (scorer fixture: 656 x +4 pt, 504 x -7 pt -> -0.78 pt, positive cell gains not capped).
- Tokens (review_2 issue 2): the DECISION frontier charges input + output tokens of every call (repairs re-read the
  problem, the program and the feedback); the same hull on output tokens only is reported (accuracy at matched generation
  length). GPU seconds per shard reported.
- Mechanism rows (reported; the predicted direction is the hypothesis's): per E-0231 category of CHEAP s, the fix rate of
  one FEEDBACK repair vs THINK s on the same items, and their tokens; the share of repaired programs that run but are wrong;
  OURS's accepted-but-wrong rate vs DIFF's.
- Units: problem x cell (3,480), 3 seeds averaged into the unit.
- Units per arm: 3480
- Scorer: E-0228's common reader (last stdout line, 60 s / 4 GiB) and run_nlopt.correct against OR_CLEAN keys;
  scripts/score.py on results/per_unit.jsonl.
- Sanity test: (0) FEEDBACK builder on 10 stored E-0231 crashes: every named symbol resolved or marked unresolved, no
  example code in the text; (1) the hull fixture; (2) smoke: 1 model x 2 tasks x 5 problems x every arm through the
  production scorer, values in every predictions row.
- Decision with uncertainty (review_1 issue 2): paired bootstrap (2,000 draws, seed 0) over problem ids WITHIN task,
  carrying all models, seeds and arms of a problem together, REBUILDING every cell's hull on each draw; gain_lcb /
  gain_ucb = the 2.5 / 97.5 percentiles of the pooled gain. WIN iff gain_vs_hull >= +0.01 AND gain_lcb > 0; KILL iff
  gain_ucb < 0; else HOLD. finalize.sh writes gain_lcb and gain_ucb into every per_unit row (constant columns) so that
  score.py reads them as point rows.
- Threshold basis: WIN needs a real margin over the agent / cascade frontier (+1 pt: E-0228 pooled CI half-width ~1 pt);
  KILL if OURS is below the frontier at its own tokens.
- Budget: 40 GPU-h (D-034 / D-035 scale; THINK on all problems is ~10k long generations); executor $25.
- Where (D-030, D-035): every gpu-server GPU with < 1 GB used immediately before start + as many parallel Slurm shards as
  -p RTX6000ADA,L40S,A6000,RTXPro6000 accept. E-0230's still-running N shards (no example) may be reused when complete.
- Actions: win -> idea 1 = error-type routing without examples; the mechanism rows are the report's analysis. hold ->
  report the mechanism rows as the finding (which failures a cheap repair fixes, at what cost) without a method claim.
  kill -> OURS is dropped for the registered five-task mixture only (review_1 issue 3); per-task gains and the
  mechanism rows are reported, and no wider inference about idea 1 or T-1 is drawn from the pooled mean.

```predictions
- {role: win, metric: gain_vs_hull, group: ours, direction: above, threshold: 0.0099, p: 0.3}
- {role: win, metric: gain_lcb, group: ours, direction: above, threshold: 0.0, p: 0.3}
- {role: kill, metric: gain_ucb, group: ours, direction: below, threshold: 0.0, p: 0.3}
```

Review 1 (Codex, 3 blocking, all adopted): RESAMPLE rival (fresh cheap draw instead of the repair) in the decision hull;
WIN / KILL on a paired, hull-rebuilding bootstrap (WIN: +1 pt and lcb > 0; KILL: ucb < 0); KILL scoped to the five-task
mixture.

Review 2 (Codex, 3 blocking, all adopted): REVISE rival (failed program + generic revision request, no execution detail)
in the decision hull; decision frontier on input + output tokens; one answer contract with "No Best Solution" as a terminal
answer for routing, feedback and grading.

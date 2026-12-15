status: running        # running | smoke_pending | done | failed | infeasible | blocked

# Report E-0227

## Restart (executor call exec_2, base correction D-024)
The PI stopped exec_1 and cancelled its jobs because exec_1 used full Mathlib + Reference.lean as the base. Under the newest
prereg amendment (D-024) the base is EXACTLY MatchingProofs.Basic and its import closure (Mathlib.Data.Finset.Card) + the
teammate's 15 rules. exec_2 redoes: base build + import check, sanity 0-4, the freeze on the 12 tasks, the smoke, the run.
No exec_1 result enters any number below. exec_1's text is kept under "exec_1 (SUPERSEDED)" for history.

### exec_2 progress
- (in progress) rebuilding the base.

## exec_1 (SUPERSEDED by exec_2)
### Current state
Code written; Lean base built (E-0227-setup, slurm:1734820, done rc 0); model-free sanity job E-0227-sanity
(slurm:1734841, CPU) running. Next: development run on the 12 teammate tasks (freeze B, n0; refuter_dev.json), then the
smoke through the production scorer.

## Milestones
- [x] code written (files below)
- [ ] sanity test (result)
- [ ] smoke through the production scorer (1-2 units; per_unit.jsonl written; score.py runs)
- [ ] full run launched (run ids in jobs.jsonl)
- [ ] done (results/per_unit.jsonl complete; `python scripts/score.py` output saved as verdict.json)

## Code (experiments/E-0227/code/)
- setup227.sh: copy of E-0226 setup226.sh (RAW = nlp_data/rloop_raw/E-0227): Lean base MatchingProofs.Given (Mathlib +
  teammate Basic + Reference, d5cb40a byte copies) / GivenDev (Mathlib + Basic; dev), ProofAudit227 (teammate ProofAudit,
  trusted module swapped by sed), intended modules, REPL v4.15.0 (copied from E-0226's build). Closure check: the only
  non-Mathlib modules in the base closure are MatchingProofs.Basic / Reference / Given.
- lean227.py: copy of E-0226 lean226.py (REPL, import check, ProofAudit, Lean bridge) + pool env chain (PoolEnv),
  witness replay, `audit_with_pool` (pool lemmas inlined in Candidate.lean, all kernel-replayed by ProofAudit) and the
  transitive pool dependency set of `candidate` (Lean `getUsedConstants` walk).
- v4.py: byte copy of E-0221 v4.py (parsing unchanged). grammar227.py: the frozen conjecture grammar = v4 minus
  `augmenting_path`, rendered over Basic only (no Lib221 definitions: nbr / degree as Finset filter/image terms; nu / tau
  inside `compare` rendered by binding a maximum matching / minimum cover); small-graph semantics; exhaustive refuter
  over every bipartite graph with 0 <= |L|, |R| <= n0 (step cap 3e6 -> 'unchecked'); witness rendering for Lean replay
  (`¬ (...)` at the counterexample over Fin a / Fin b, `decide`).
- arms227.py: copy of E-0226 arms226.py (statement step and DIRECT prompts unchanged; DIRECT gets the pool listing) +
  conjecture prompt (v4 language text from E-0221 arms221 minus augmenting_path; 2 generic examples, neither dev nor panel).
- run227.py: driver (statement step shared by all arms; dev calibration; the three arms concurrently on one vLLM server
  with identical budget rules); lane227.sh (vLLM gpt-oss-20b + driver); jobs227.py (sbatch + jobs.jsonl rows).
- score227.py (CPU: ProofAudit with pool, pool-lemma audits, bridge), review227.py (copy of E-0220 review220: two
  fresh-Claude reviewers + adjudicator; reviewers are LLMs), metrics227.py (per_unit.jsonl, metrics.json),
  sanity227.py (model-free sanity tests 0, 1, 2, 4).

## Frozen settings (before any panel run)
J = 3 helpers per target; n0 = 3; refuter cap 3e6 steps; 2 proof draws per helper; first pass = 0.75 B with per-target
share and rollover, second pass = rest of B over still-open targets; B = 16 x b, b = 4 x mean tokens of one DIRECT draw
measured on the 12 dev tasks (results/freeze.json, written by the dev run).

## Deviations from the prereg
- Online Lean checks (REPL) and the refuter run inside the GPU job (on its 4 CPUs) because every step depends on their
  outcome; the binding checks (ProofAudit, bridge) run in a CPU-partition job. Does not change what win / kill compare.
- The three arms share one vLLM server in one GPU job (budget: 6 GPU-h). Arms are independent threads with their own
  REPL and ledgers; does not change the comparison.
- The prereg says the v4 grammar has "an executable small-graph semantics in the E-0221 / E-0171 evaluator"; no v4
  evaluator existed (E-0171 fl.py covers the v2 language only), so grammar227.py implements it (same bit-mask
  representation as fl.py). The v4 Lean rendering used Lib221 definitions (forbidden by D-021), so a Basic-only rendering
  was written; `augmenting_path` (a Lib221 definition) is excluded from the conjecture grammar.

## Problems / what a fix round needs

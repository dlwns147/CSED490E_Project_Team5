# Preregistration — Routing headroom among math solving modes

- Type: diagnostic
- Tier: pilot, Part A, standard no-check setting
- Target claims: C-0269 (code-versus-text computation gap)
- Candidate: frontier-premise-screen
- Code change: new
- Depends on: none
- Inputs: `~/SJ/POSTECH/nlp_data/compute/euler_dev.json`, `~/SJ/POSTECH/nlp_data/compute/euler_test.json`, `~/SJ/POSTECH/nlp_data/aime/aime.csv`. All paths exist. Use the installed `openai/gpt-oss-20b` serving environment. Resolve and record the exact deployed revision and tokenizer before launch.
- Start from: none
- One-item command: none
- Expected fields: problem ID, benchmark, cluster, split, arm, seed, explicit answer, offline correctness, interpreter execution status, finish reason, token IDs and available log probabilities, billed input and output, timings and job provenance.
- Question: At a fixed mean token budget, how much accuracy can per-problem choice among these modes add to frozen benchmark-specific mixtures?
- Size: Target 100 evaluation problem clusters, balanced across the two benchmarks if available, with three fresh seeds per arm. Planning paired standard deviation is 0.35 accuracy units, giving a minimum detectable effect of approximately 9.8 percentage points at 100 clusters using \(2.80s_D/\sqrt n\). This is a sizing assumption. Ten percentage points at matched cost is the proposed minimum for investing in an observable router after this favorable hindsight screen.
- Actions: resolved headroom at the investment threshold → test a pre-answer routing signal on held-out problems; optimistic bound below threshold → stop routing among these policies at the tested budgets.

## Hypotheses and predictions

Let \(A,T\) be correctness and charged tokens. At budget \(B\), any selector of the tested modes has expected accuracy at most \(\lambda B+\mathbb E[\max_j(A_j-\lambda T_j)]\) for any nonnegative \(\lambda\). This follows by bounding the selected outcome by the maximum on each paired seed tuple. The maximum lets the selector see realized outcomes. Subtract the frozen comparator’s accuracy for an optimistic bound on improvement. Choose each \(\lambda\) on development as a supporting slope for its budget. The decision stays on the accuracy–tokens plane.

## Design

- Manipulated variable: text-only at medium and high reasoning effort, code-allowed at medium effort, and code-forced at medium effort using the published MathArena Euler instructions adapted to Python. The tool arms share the same interpreter and up to 20 calls. Use the same cumulative generated-token cap of 8,192 tokens and one explicit final answer contract.
- Controlled variables: frozen model and tokenizer, sampled problems, seed schedule, grading, interpreter limits, and request accounting. Run three independent sessions per arm per problem. Rotate the evaluation seed across three folds, using the other two seeds to choose modes at frozen development slopes. Weight the folds equally.
- Strongest simple baseline: freeze benchmark-specific mixtures of the measured arms on development problems. Use a primary budget at the development code-allowed mean and report the full measured frontier. At evaluation, use cost-only interpolation among frozen policy points to match realized mean costs. Require a supported cost bracket and bootstrap the interpolation. Report each benchmark separately alongside the equally weighted pooled estimand.
- Split and feasibility: use Euler development for calibration and Euler test for evaluation. Split AIME by whole contest year using a stable hash, with one fifth of year buckets reserved for development. Deduplicate before sampling and keep near-duplicate problems in one cluster. Use the first two development clusters for smoke and ten development problems for a throughput dry run. Freeze the manifest, budget, variance input and projected runtime before scaling. Apply the 2.80 multiplier to the paired, benchmark-stratified problem-cluster bootstrap standard error for both the cross-fitted gain and the optimistic bound. If either exceeds ten points, or the forecast exceeds the cap, do not launch the full run.
- Known-answer test: identical arms with identical token counts give zero headroom. Two equal-cost modes that always solve disjoint halves give 50 percentage points of headroom over either frozen mode when selector and evaluation seeds reproduce those outcomes.
- Evaluation audit: before interpreting differences, plant equivalent explicit answer encodings and missing-answer fixtures, then audit a seed-fixed, arm-blinded sample of up to 20 disagreements across benchmarks for parser, gold and statement defects. Recompute contrasts with corrected scores and bound the decision impact of unresolved cases. Use only explicit final submissions.

## Metrics

- Primary: accuracy gain at the primary matched mean token budget and its optimistic upper bound, with paired 95% problem-cluster intervals. Carry all seeds of a problem together in each resample.
- Secondary: arm and mixture accuracy and tokens, active parameters times tokens, interpreter time, calls, returned output, repeated input, retries, short or truncated output, log probability summaries, and failure categories. Charge every request and stage, including tool output when passed to the model.

## Decision rule

| Outcome | Interpretation | Claim status change | Next stage |
|---|---|---|---|
| Lower bound for split-seed gain reaches 10 percentage points | Enough headroom to justify testing an observable router | None | P |
| Upper bound on optimistic headroom falls below 10 points at the primary budget | Insufficient useful headroom at that budget for the tested modes | None | P, redirect to other budgets only if their reported bounds justify it |
| Intervals straddle the decision threshold | Imprecise | None | A, report uncertainty |
| Missing logs, unsupported budget match or preflight cannot reach target precision | Infeasible as designed | None | D if repair is affordable |

## Budget

- Max GPU-hours: 2, including smoke and dry run
- Max wall-clock: 3 hours after resource allocation

## Pseudocode

```text
validate inputs and scoring fixtures
freeze disjoint development and evaluation manifests
smoke, dry-run and lock cost and precision certificates
run all arms on each evaluation problem with three fresh seeds
audit disagreements and reconcile every request charge
score seed-held-out selections and compute the optimistic paired bound
bootstrap problems and report arm points and matched-budget contrasts
```

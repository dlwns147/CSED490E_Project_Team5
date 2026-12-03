**Rank 1: a stored-row diagnostic separating answer-selection value from stopping value at \(K=2\).** E-0035 establishes priced hindsight headroom under recorded labels and tokens; it does not establish that observable signals can capture that headroom. [OBS:E-0035] One narrowly specified diagnostic is preferable to reopening the full policy search. [INFER]

I follow the S1 stage specified in `PROMPT.md`; `STATE.yaml` instead records S3. No measurements, labels, code changes, or experiment runs were performed here. [OBS:PROMPT.md] [OBS:STATE.yaml]

### Target and scope

Target C-0029 and restricted versions of C-0034/C-0035: **can a fixed trace probe distinguish useful answer selection from savings obtained by stopping?** C-0042 remains the prerequisite observation, not evidence for signal usefulness. [OBS:knowledge/claims.jsonl]

This is a diagnostic of existing signal information, not a proposed research method. It does not revive provenance-gated PHP, whose graveyard condition remains unmet. [OBS:knowledge/graveyard.jsonl]

### Smallest setup

Use the exact E-0035 populations and readers:

| Family | Stored attempts | Reader |
|---|---|---|
| Euler | Seeds 1–6; 170 problems | `ma_effort.ans` and `run_compute.norm` |
| OR | Seeds 1, 2, 5; 2,596 problems | `or_reader` |
| MathConstruct | OWN-EF seeds 1–12; 276 instances | Recorded correctness and boxed-answer normalization |

These are recorded populations, not newly verified counts. [OBS:E-0035]

Claude should reuse the input definitions in `poc/headroom.py`, freeze file hashes and problem/seed identities, and implement the diagnostic in a proposed `poc/signal_diagnostic.py`. Average over ordered distinct seed pairs within each problem; retain MathConstruct source-problem clusters. Treat the result as a finite stored-panel diagnostic, without assuming that continuation seeds are independent replications. [SPEC]

Use only first-attempt information when deciding whether to acquire attempt two. Freeze the feature vector as:

- `log1p(out_tokens_total)`;
- finish category: submitted, stop, length, error, other;
- answer-empty indicator;
- execution-support provenance computed from that attempt’s stored outputs using one frozen extractor.

The submission code stores token totals, finish reasons, execution outputs, and submissions, but its returned record does not expose token logprobs. Confidence is therefore excluded from this minimal probe; missing logits must be reported as unavailable. Claude must verify the selected files’ actual schema before locking. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [SPEC]

### Mathematical model and measurements

Let \(Y_j\) denote correctness, \(T_j\) all charged tokens for attempt \(j\), and \(X_j\) its observable trace features. [SPEC]

Fit a fixed logistic correctness probe on training problems:

\[
\widehat p_j=\sigma(\widehat\beta^\top X_j).
\]

After paying for both attempts, select \(J=\arg\max_j\widehat p_j\), breaking ties toward attempt one. Under calibrated conditional correctness probabilities, this maximizes expected correctness among the two available answers. [INFER]

Measure **selection value with identical acquisition costs**:

\[
W_i=100(Y_J-Y_1).
\]

Both arms pay \(T_1+T_2\), so their token charges cancel. Positive \(W\) identifies operational answer-selection value within the observed pairs; it does not by itself identify a causal provenance mechanism. [INFER]

Next define the realized incremental utility of acquiring attempt two and using that selector:

\[
Z_i=100(Y_J-Y_1)-0.5T_2/1000.
\]

Fit a fixed linear conditional-mean probe \(\widehat g(X_1)\) for \(Z\), using training-only out-of-fold selector predictions. Continue iff \(\widehat g(X_1)>0\); otherwise return attempt one. This threshold follows directly from maximizing conditional expected utility, with no threshold grid. [INFER]

The resulting utility contrast against ONE is

\[
G_i=\mathbf1\{\widehat g(X_1)>0\}Z_i.
\]

If \(g(X_1)=E[Z\mid X_1]\) were known, its expected gain would be \(E[\max(0,g(X_1))]\). The diagnostic tests whether the frozen fitted approximation achieves useful held-out gain. [INFER]

Report accuracy, charged ktokens, \(U=100\,acc-0.5\,ktok\), \(W\), and \(G\). Stratify descriptively by finish reason, truncation, execution support, and failure kind. Report same-answer and different-answer pairs separately without treating these selected strata as population estimates. [SPEC]

### Competing predictions

The following are operational hypotheses for this fixed probe, with the existing useful-effect threshold \(2.0\,U\). They are not exhaustive theories of all possible selectors. [SPEC]

| Hypothesis | Quantitative prediction | Interpretation |
|---|---|---|
| Useful selection and conversion | \(W\ge2\) and \(G\ge2\) | Trace information supports both answer choice and acquisition decisions. |
| Useful selection, insufficient conversion | \(W\ge2\), \(G<2\) | Selection information exists, but acquisition cost or stopping estimation prevents useful gain. |
| Useful stopping without useful selection | \(W<2\), \(G\ge2\) | Combined utility cannot be presented as evidence of useful answer-selection information. |
| No useful conversion by this probe | \(W<2\), \(G<2\) | Hindsight headroom remains unconverted by the registered probe. |

### Fitting, inference, and detectable effect

Use five deterministic outer folds assigned by a hash of the problem-cluster identifier. Standardization and both fits occur within training folds. Freeze ridge penalty \(1\), with unpenalized intercepts and no model search. Generate the continuation model’s training targets through an inner five-fold split, preventing correctness-model training labels from leaking into its targets. [SPEC]

Bootstrap whole problem clusters, retaining duplicate copies of a cluster in the same fold and repeating all fitting. Use 20,000 replicates and simultaneous intervals across the six primary endpoints: three families × \(\{W,G\}\). Report all cells; do not select the best family. [SPEC]

**The detectable effect is presently unknown.** E-0035’s oracle intervals do not supply the variance of these fitted-policy contrasts. Claude must estimate the paired cluster variance in a disjoint calibration partition before opening confirmatory outcomes and report

\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt{n_{\mathrm{clusters}}}.
\]

Account additionally for simultaneous testing and verify power with the complete fitting procedure. If the detectable effect exceeds \(2.0\,U\), do not run that cell as a confirmatory test of useful conversion. Redesign or retain it as exploratory only. I cannot honestly declare this gate passed from the supplied record. [INFER]

### Evaluation and provenance gate

Before interpreting gains, Claude must audit a frozen sample of selector–comparator disagreements for grader, gold, and specification defects, with selection direction concealed during review. Unresolved errors prevent promotion beyond recorded-label results. [SPEC]

E-0035 charges recorded output tokens; the submission code separately exposes specification-token totals, prefill tokens, and tool tokens. Accordingly, report an E-0035-compatible contrast separately from the all-stage accounting required here. Missing failed/retried work makes full-cost utility unidentified; repricing selected rows at a maximum observed cost is a sensitivity analysis, not proof of complete accounting. [OBS:E-0035] [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py] [INFER]

Replay also requires that purchasing attempt two does not change its generation recipe or session state. Unsupported counterfactual continuations are infeasible, not negative outcomes. [INFER]

### Known-answer sanity checks

Before real-data fitting, Claude should run synthetic fixtures with independently calculated expectations: [SPEC]

- **Perfectly informative traces:** selector correctness must equal two-attempt oracle correctness.
- **Constant correctness with positive acquisition cost:** the optimal acquisition decision is always stop.
- **Future-information protection:** changing \(X_2\) must never change the decision to purchase attempt two.
- **Accounting:** buying an unused second answer still incurs its entire cost.
- **Cluster isolation:** no problem or source-problem cluster may appear in both training and evaluation.

### Cost and ledger consequences

Estimated additional generation cost: **0 GPU-hours**. CPU runtime is unknown until Claude benchmarks the nested bootstrap; no GPU run is needed. [SPEC]

- A powered, audited \(G\) interval with lower bound above zero and point estimate at least \(2.0\,U\) supports conversion **for this probe and comparator**. It does not establish superiority over the strongest measured baseline. [SPEC]
- Positive \(G\) without corresponding \(W\) evidence must not promote C-0035’s within-problem selection interpretation. [INFER]
- Upper bounds below \(2.0\,U\) support scoped exclusion; wider intervals are **imprecise**. Missing costs, incompatible trajectories, or failed controls are **infeasible**. [SPEC]
- Keep C-0042 unchanged. Record diagnostic evidence under C-0029; do not decide the broader parked C-0034/C-0035 from this narrower probe. Next comes S2 gap review, followed by S3 only if the evidence warrants it. [SPEC]

### Why the top proposal beats the others

It directly distinguishes selection value from stopping value, the unresolved ambiguity noted in C-0035, while using already generated attempts. [OBS:knowledge/claims.jsonl] [INFER] A larger \(K=3\) policy search adds configurations before this distinction is resolved. The proof resource ladder already has a frozen registration in E-0036, so proposing another would duplicate existing work. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0036/prereg.md] No new method or novelty claim is warranted yet. [INFER]
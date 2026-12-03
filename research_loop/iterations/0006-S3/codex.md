The target is **why recorded hindsight headroom has not yet yielded an established, fully priced decision gain beyond agreement**. E-0035 supports the headroom claim; it does not establish that observable signals can identify the useful attempts. Nor does the present record establish that every eligible signal fails. [OBS:E-0035] [OBS:knowledge/claims.jsonl]

The six hypotheses below are proposed explanations, not new findings. They may coexist; their discriminating predictions concern specified model components, rather than mutually exclusive explanations of the entire dataset. No measurements, labels, experiments, or file changes were made.

**Common mathematical frame**

Let \(Y_j\) denote validated correctness, \(T_j\) all-stage generated tokens, and \(c_j=0.5T_j/1000\). Let \(\mathcal F_1\) contain only information available before purchasing attempt two. An acquisition decision \(g\) must be measurable with respect to \(\mathcal F_1\); selection \(J\) may use both purchased attempts. Relative to ONE,

\[
\Delta\mathrm{acc}=E[g(Y_J-Y_1)],\qquad
\Delta U=100\Delta\mathrm{acc}-E[gc_2].
\]

Every purchased attempt is charged, including discarded answers and failed auxiliary work. Selection among already purchased attempts has a separate matched-cost contrast \(W=100E[Y_J-Y_1]\). Neither contrast alone establishes superiority over the strongest measured baseline. [INFER]

**H1 — Signals primarily identify problem difficulty, not which attempt is correct**

- **Mechanism and model.** Problems have heterogeneous success probabilities \(p_i\), but attempts are conditionally exchangeable and the complete trace-feature vector is independent of the correctness vector given problem \(i\). Pooled confidence can therefore predict correctness without identifying the better answer within a problem. [SPEC]
- **Distinct prediction.** On randomly oriented, correctness-discordant pairs, any selector using only those features has correct-selection probability \(1/2\). Consequently \(E[W]=0\) and \(E[\Delta U]=-E[gc_2]\leq0\), despite positive pooled predictive performance. These conclusions require the joint independence assumption, not merely marginal independence of each feature. [INFER]
- **Falsifier.** A powered, problem-separated evaluation establishes positive matched-cost selection value after controlling agreement and recipe/session differences, with validated labels. [SPEC]
- **Evidence.** C-0032 records substantially stronger pooled discrimination than within-pair selection in several historical analyses. Against a universal version, E-0017/E-0018 report incremental Euler prediction from provenance; those descriptive results do not directly test the joint null above. [OBS:knowledge/claims.jsonl]
- **Prior:** medium; the pooled-versus-paired discrepancy supports this explanation, but Euler evidence prevents a blanket conclusion. [INFER]
- **Solution space if true:** information that distinguishes attempts within a problem, rather than improved estimation of problem difficulty. [SPEC]

**H2 — Useful information arrives after the acquisition decision**

- **Mechanism and model.** Terminal traces distinguish good answers, but the first attempt’s available history poorly predicts whether buying another attempt will pay. The oracle avoids costs using information unavailable at decision time. [SPEC]
- **Distinct prediction.** Define the generous continuation payoff
  \[
  V=100(1-Y_1)Y_2-c_2.
  \]
  Even granting perfect answer selection after acquisition, the best \(\mathcal F_1\)-measurable gate gains at most
  \[
  A_{\rm early}=E[(E[V\mid\mathcal F_1])_+]
  \leq E[V_+]=H_2.
  \]
  The proposed mechanism predicts \(H_2>2\) but \(A_{\rm early}<2\), alongside positive terminal matched-cost selection value. The inequality follows from conditional Jensen; the numerical threshold is the project’s useful-effect criterion, not a measured estimate. [INFER] [SPEC]
- **Falsifier.** A valid early-information gate achieves at least 2 U over ONE, or a powered terminal-selection contrast excludes meaningful terminal information. [SPEC]
- **Evidence.** E-0035 establishes hindsight headroom, while the prior synthesis identifies future-information leakage as an execution risk. Neither establishes a timing gap. [OBS:E-0035] [OBS:prev/synthesis.md]
- **Prior:** medium; oracle access and online access differ, but their empirical separation is unknown. [INFER]
- **Solution space if true:** earlier availability of decision-relevant information. [SPEC]

A poorly performing fitted gate does **not** establish \(A_{\rm early}<2\): it supplies a lower bound on achievable value, not an upper bound. Testing the ceiling requires a justified information model or finite, prespecified information partition. [INFER]

**H3 — Shared erroneous reasoning makes agreement misleading**

- **Mechanism and model.** Attempts sharing an execution lineage inherit a latent reasoning state \(Z\). Conditional on \(Z\), correctness has probability \(q_{iZ}\), and erroneous states concentrate mass on the same wrong answer. [SPEC]
- **Distinct prediction.** Under conditionally independent attempts within a shared state,
  \[
  \operatorname{Cov}(Y_1,Y_2\mid i)
  =\operatorname{Var}(q_{iZ}\mid i)>0.
  \]
  Writing \(w_{iZa}\) for the conditional probability of wrong answer \(a\), shared-state wrong-answer collision exceeds independent-state collision by
  \[
  \sum_{a\ \mathrm{wrong}}\operatorname{Var}(w_{iZa}\mid i).
  \]
  Thus same-lineage pairs should show excess wrong agreement relative to matched independent-lineage pairs, beyond problem difficulty. [INFER]
- **Falsifier.** Adequately powered, provenance-matched comparisons exclude the prespecified positive covariance and wrong-collision excess. Mere agreement frequency cannot test this mechanism. [SPEC]
- **Evidence.** E-0019 records increased agreement and smaller point-estimated plurality gain on a selected OEIS panel. This is compatible with concentrated errors but supplies neither lineage identification nor evidence for the E-0035 populations. [OBS:knowledge/claims.jsonl]
- **Prior:** low–medium; plausible, but the required comparison is not established in the available summaries. [INFER]
- **Solution space if true:** control of dependence between attempts and evidence about shared failure causes. [SPEC]

**H4 — Stored provenance is a censored measurement of actual execution support**

- **Mechanism and model.** An answer may genuinely have been printed by code but disappear from the retained tool-output prefix. Observed absence of support then mixes unsupported answers with logging false negatives. [SPEC]
- **Distinct prediction.** Let latent support be \(S\), recorded support \(P=SB\), and \(B\sim\mathrm{Bernoulli}(q)\), independent of correctness and support within a fixed stratum. Then
  \[
  \operatorname{Cov}(P,Y)=q\,\operatorname{Cov}(S,Y).
  \]
  Under this nondifferential-censoring model, the support–correctness covariance attenuates with retention probability. Complete logs should reveal support among some recorded negatives; provenance effects should be stronger where retention is complete. [INFER]
- **Falsifier.** Complete paired logs show no missed support, or a powered validation sample contradicts the stated attenuation model. Without complete logs, latent support remains unidentified. [SPEC]
- **Evidence.** The producer explicitly truncates stored tool outputs to 300 characters. That establishes a measurement limitation, not its frequency or utility impact. [OBS:~/SJ/POSTECH/nlp/poc/tir_submit.py]
- **Prior:** medium; the censoring mechanism exists, but consequential false negatives remain unmeasured. [INFER]
- **Solution space if true:** reliable execution evidence and inference that accounts for missing observations. [SPEC]

**H5 — Evaluation and cost artifacts inflate apparent convertible headroom**

- **Mechanism and model.** Recorded correctness differs from specification-valid correctness, or omitted costs affect oracle and comparator unequally. Hindsight maximization can preferentially select misgraded or undercharged attempts. [SPEC]
- **Distinct prediction.** For a frozen policy–comparator contrast, let \(e_\pi=\widetilde Y_\pi-Y_\pi\) and \(m_\pi\) be omitted ktokens. Then
  \[
  \widetilde{\Delta U}-\Delta U
  =100E[e_\pi-e_b]+0.5E[m_\pi-m_b].
  \]
  The artifact explanation predicts a positive correction concentrated in contributing disagreements, sufficient to remove the useful-effect margin in affected cells. Oracle choices must be recomputed after correction; the fixed-policy identity cannot simply be applied to a changed maximizer. [INFER] [SPEC]
- **Falsifier.** A valid weighted audit and reconciled accounting bound the correction below that margin, leaving corrected headroom above 2 U. An unweighted defect fraction cannot establish this. [SPEC]
- **Evidence.** E-0035 reports graded-right MathConstruct rows with empty stored boxed text, while its audit leaves their bias direction unresolved. Earlier OR and MathConstruct evaluation defects make this a necessary competitor. [OBS:E-0035] [OBS:knowledge/claims.jsonl]
- **Prior:** high as a validity concern; unknown as a complete explanation across families. [INFER]
- **Solution space if true:** specification-valid verification and trustworthy utility objectives. [SPEC]

**H6 — Apparent signal value comes from recipe or session drift**

- **Mechanism and model.** Features identify a stronger seed block, recipe, or continuation state rather than an attempt-specific correctness advantage. Pooling those states makes the feature appear useful. [SPEC]
- **Distinct prediction.** For state \(b\), suppose
  \[
  P(Y=1\mid i,b,X)=p_{ib}.
  \]
  Within \((i,b)\), trace selection has zero expected correctness advantage. Across states, a feature that identifies the stronger state can gain \(100(p_{iB}-p_{iA})\) accuracy points before acquisition costs. The distinctive signature is cross-state selection value that vanishes within matched states and fails on held-out states. [INFER]
- **Falsifier.** Positive, validated within-state selection value transfers across independently generated blocks. Equality of one symmetrized statistic is insufficient to establish exchangeability. [SPEC]
- **Evidence.** C-0038 explicitly leaves exchangeability open; C-0032’s confidence results involve panels distinct from the primary headroom panel. Neither establishes drift. [OBS:knowledge/claims.jsonl] [OBS:prev/synthesis.md]
- **Prior:** medium; execution heterogeneity is a credible confound, with no established magnitude. [INFER]
- **Solution space if true:** transportable inference under explicit execution-state models. [SPEC]

**Discrimination table**

Entries are conditional predictions, not observations. “Unrestricted” means the hypothesis alone imposes no prediction. [SPEC]

| Hypothesis | Matched within-problem selection | Early versus terminal information | Complete versus censored support | Validity/cost correction | Matched execution lineage |
|---|---|---|---|---|---|
| H1: difficulty | \(W=0\) | Neither supplies attempt-ranking value | No restoration under joint null | Null persists | Null persists |
| H2: information timing | Terminal \(W>0\) | \(A_{\rm early}<2<H_2\) | Unrestricted | Timing gap persists | Gap persists within state |
| H3: shared errors | May remain weak despite agreement | Unrestricted | Unrestricted | Wrong collisions persist | Positive shared-state collision excess |
| H4: censored support | Weakened recorded-support contrast | Unrestricted | Covariance attenuation follows \(q\) | Not sufficient to resolve censoring | Effect follows retention |
| H5: artifacts | Apparent value may disappear | Apparent gap may change | Unrestricted | Correction removes useful margin | No required lineage effect |
| H6: drift | Zero within matched state | Pooled contrast may mislead | Unrestricted | Drift persists | Cross-state gain disappears within state |

**Highest-value next measurement**

Choose **validated matched-cost selection value beyond agreement on stored, same-problem pairs**, preserving execution state and support-retention strata. It directly challenges H1, separates H6’s between-state explanation, and checks whether H4/H5 compromise interpretation before any acquisition-policy experiment. It requires no new GPU generation, although Claude’s labeling and CPU work still have costs. [INFER]

This should be one frozen contrast using an already recorded signal and an agreement-only comparator, not a signal search or a rerun of the parked PROV2 acquisition rule. Report paired accuracy difference, total charged ktokens, \(U\), finish reasons, generation truncation, tool-output truncation, execution provenance, and failure kinds. Logits or logprobs enter only where actually stored. [SPEC]

Before execution, Claude must establish feasibility and compute the contrast-specific, problem-clustered detectable effect,

\[
\mathrm{MDE}\approx 2.80\,s_D/\sqrt n,
\]

with multiplicity adjustment where needed. Its plausible effect and numerical MDE are currently **unknown**; oracle-headroom variance cannot substitute for selection-contrast variance. If the gate fails, redesign before confirmatory evaluation. Missing evidence is **infeasible**, a contradicted powered prediction is **falsified**, and an interval spanning the alternatives is **imprecise**. [INFER]

C-0042 remains supported within its recorded-label/token scope. C-0029 remains open; C-0034/C-0035 and C-0043 retain their current parked status. No graveyard revival or method change is proposed. [OBS:knowledge/claims.jsonl] [OBS:knowledge/graveyard.jsonl]
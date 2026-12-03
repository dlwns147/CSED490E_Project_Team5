[INFER] Three candidate problems merit further scrutiny. The strongest theory–practice gap is whether proof decomposition reduces the actual search burden; the cheapest prerequisite is resolving evaluation-dependent method rankings. No method is proposed here.

[OBS:knowledge/literature/matrix.csv] The literature matrix contains only its header. [OBS:STATE.yaml] [OBS:prev/decision.yaml] Calibration status conflicts across records. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] The corrected refit bootstrap withdraws the claim that a zero-success mass was refuted. These inconsistencies prevent treating the imported summaries as settled evidence.

**1. Evaluation error can change both measured performance and the inference trajectory.**  
`kind: problem`

- **Evidence.** [OBS:knowledge/claims.jsonl:C-0005] Corrected PHP performance cannot be recovered by imputing corrected base answers. [OBS:~/SJ/POSTECH/nlp/docs/prereg/PREREG_DIFF.md] The reconciliation attributes 23 of 56 recorded PHP repairs to the grading artifact. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/prereg.md] The replacement experiment changes answer reading for hints, agreement, stopping and grading; its results file was unavailable.
- **Scientific importance.** [INFER] This is an identification problem: an apparent reasoning improvement can combine improved answers, changed measurement and changed feedback. Correcting final scores alone cannot identify the latter.
- **Mathematical diagnostic.** [INFER] For fixed outputs, let \(Y_m\) denote statement-valid correctness and \(\widetilde Y_m\) recorded correctness for arm \(m\). Then
  \[
  \Delta\widetilde U-\Delta U
  =100\{\mathbb E[\widetilde Y_A-Y_A]-\mathbb E[\widetilde Y_B-Y_B]\}.
  \]
  Token costs cancel only when outputs and trajectories remain fixed. If a changed reader alters hints or stopping, that cancellation no longer identifies the corrected policy’s utility.
- **Fundamental versus engineering.** [INFER] Fixing the parser is engineering. Identifying policy effects when the evaluator also supplies feedback is fundamental.
- **Closest work.** [FACT:arXiv:2502.03461] [*Do Large Language Model Benchmarks Test Reliability?*](https://arxiv.org/abs/2502.03461) documents label-error contamination and curated evaluation. [FACT:arXiv:2511.16842] [*Fantastic Bugs and Where to Find Them in AI Benchmarks*](https://arxiv.org/abs/2511.16842) studies systematic detection of problematic items. [INFER] These establish that benchmark defects are known; their retrieved abstracts do not resolve the narrower feedback-dependent policy estimand. Novelty remains provisional.
- **What makes it a non-problem?** [INFER] Corrected rankings and utility contrasts remain stable, and reader changes leave feedback trajectories unchanged.
- **Cheapest establishing experiment.** [SPEC] Claude first reconciles frozen paired outputs under a gold-independent reader and audited statement interpretation: **0 additional GPU-h**, with CPU and adjudication costs recorded. This establishes differential scoring bias, not corrected-policy performance. The existing E-0026 rerun has a **4 GPU-h registered cap** and addresses the trajectory component; avoid duplicating it. [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0026/prereg.md]

**2. A small number of remaining proof holes may not imply a small remaining proof burden.**  
`kind: question`

- **Evidence.** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0022/results.md] FILL, WHOLE and SHOW each closed 0/30 selected statements, despite substantial localization compliance and substantial truncation. Those results do not distinguish false obligations, insufficient budgets and intrinsically difficult true obligations.
- **Correction that matters.** [OBS:~/SJ/POSTECH/nlp/host/PROOF.md] The later relabelling reports 29/40 multi-hole obligations as standalone false but only eight as not entailed in context, with one unknown; 21 had an earlier false claim in scope. These are stored annotations, not newly verified labels. [INFER] Neither the original nor revised obligation tally licenses a population rate of independent mathematical errors.
- **Scientific importance and model.** [INFER] For a frozen decomposition \(D\), let \(V_D\) mean that its required obligations are valid under discharged dependencies, and \(S_D\) mean successful completion while preserving that decomposition. Sound completion requires \(S_D\subseteq V_D\), hence
  \[
  \Pr(S_D)\leq\Pr(V_D).
  \]
  Conditional on validity, if every required hole must close,
  \[
  \Pr(S_D\mid V_D)\leq\min_j\Pr(\text{hole }j\text{ closes}\mid V_D).
  \]
  Thus fewer holes imply no quantitative success guarantee. These bounds concern fixed decompositions; globally rewriting the proof changes the object being evaluated.
- **Fundamental versus engineering.** [INFER] Context reconstruction is engineering. Whether decomposition reduces search difficulty, rather than merely moving it into an obligation, is fundamental.
- **Closest work.** [FACT:arXiv:2505.05758] [*APOLLO: Automated LLM and Lean Collaboration for Advanced Formal Reasoning*](https://arxiv.org/abs/2505.05758) isolates and repairs subgoals. [FACT:arXiv:2610.25920] [*Maestro: Agentic Formal Proof Development by Coordination*](https://arxiv.org/abs/2610.25920) explicitly distinguishes false lemmas, insufficient guidance and flawed decompositions. [FACT:arXiv:2607.28110] [*BlueprintRepair: Typed Local Edits for Failed Lean Proof Blueprints*](https://arxiv.org/abs/2607.28110) evaluates repair interfaces on controlled failures. [INFER] “False lemmas obstruct repair” is already addressed. The remaining candidate is the quantitative relationship between validity, dependency closure and residual difficulty on naturally generated KIT-G dev attempts.
- **What makes it a non-problem?** [INFER] Faithfully reconstructed, valid holes are substantially easier than their parent theorems at matched total cost; the recorded failures are explained by truncation or extraction defects.
- **Cheapest establishing experiment.** [SPEC] Claude validates existing development-only context/dependency annotations against stored Lean artifacts, distinguishing certified counterexamples from numerical evidence: **0 additional GPU-h**, CPU cost unknown. This can establish invalid-decomposition obstruction. Comparative difficulty remains unknown until a powered, matched-budget experiment is specified; do not infer it from textual hole size.
- **Graveyard boundary.** [OBS:knowledge/graveyard.jsonl:G-0010] Single-hole repair remains closed until truth filtering and a strictly easier true hole are demonstrated. This diagnosis does not revive it.

**3. Execution provenance may predict correctness without changing which answer should be selected.**  
`kind: question`

- **Evidence.** [OBS:~/SJ/POSTECH/nlp/host/rloop/experiments/E-0018/results.md] Adding output-support fraction improved recorded grouped-CV log loss by 0.016 nats beyond multiplicity and effort on retained Euler answers. The detector means “value printed,” not “value verified.” [OBS:knowledge/claims.jsonl:C-0017] The reported increment was much smaller on the analyzed OR and MathConstruct rows.
- **Scientific importance and model.** [INFER] Predictive information and decision value differ. Let \(X\) contain agreement and effort, \(Z\) provenance, and \(Y_a\) indicate candidate \(a\)’s correctness. The idealized selection value is
  \[
  V_Z=\mathbb E\!\left[\max_a\Pr(Y_a=1\mid X,Z)\right]
      -\mathbb E\!\left[\max_a\Pr(Y_a=1\mid X)\right].
  \]
  Improved probability estimates can yield \(V_Z=0\) when the preferred answer never changes. With additional cost \(\Delta k\) in thousands of tokens, utility improvement requires \(100V_Z>0.5\Delta k\). This is a diagnostic criterion, not an estimated benefit.
- **Fundamental versus engineering.** [INFER] Reliable execution logging is engineering. Establishing when evidence improves decisions rather than merely calibration is fundamental.
- **Closest work.** [FACT:arXiv:2603.02203] [*Tool Verification for Test-Time Reinforcement Learning*](https://arxiv.org/abs/2603.02203) already uses tool evidence to upweight rollouts in voting for test-time training. [INFER] Execution-weighted voting is therefore not a novelty claim. Its retrieved abstract does not establish the marginal decision value of the project’s weaker “printed value” signal beyond agreement under the stipulated utility.
- **What makes it a non-problem?** [INFER] The predictive increment disappears after evaluation repair, never changes useful selections, or has insufficient utility headroom to detect.
- **Cheapest establishing experiment.** [SPEC] Claude performs a frozen, problem-held-out replay of existing candidate pools, comparing decisions with and without the already-recorded provenance feature: **0 additional GPU-h**. Include all eligible problems, abstentions and invalid outputs; audit disagreements before interpretation. This establishes at most retrospective decision value, not prospective policy superiority.
- **Graveyard boundary.** [OBS:knowledge/graveyard.jsonl:G-0007] No evidence here satisfies the revival condition for provenance-gated PHP.

**Shared pre-flight conditions**

[INFER] None of these candidates currently has a computed detectable effect. Before any new inference run, Claude must supply paired problem-level differences, an externally justified plausible effect, and
\[
\mathrm{MDE}\approx2.80\,s_D/\sqrt n,
\]
with uncertainty estimated by paired, problem-clustered bootstrap. If MDE exceeds the plausible effect, redesign rather than run.

[INFER] Every comparison must report accuracy and \(U=100\,acc-0.5\,ktok\), charging all stages. Trace review must include token use, available logits, finish reasons, truncation, execution provenance and failure kinds; missing logits remain missing evidence. Failed execution is **infeasible**, a contradicted prediction is **falsified**, and an unresolved interval is **imprecise**.

[INFER] Ranking by significance × probability of reality / verification cost is qualitative because defensible probability and CPU-cost estimates are unavailable:

1. **Evaluation-dependent effects:** first because documented defects already obstruct interpretation and stored-output checks are cheap.
2. **Residual proof burden:** highest theoretical significance, but context validity and difficulty remain separate unresolved endpoints.
3. **Provenance decision value:** cheapest direct replay, but the signal is modest, family-specific and adjacent to existing work.
4. These are problem-validation steps toward a methods project, not proposals for an analysis-only paper.
I checked the synthesis against both candidates, both reviews, and the supplied ledger. It preserves the main objections to prefix forking and artifact falsification, but reintroduces unsupported conclusions in the brief and research overview. These are substantive faithfulness problems; I recommend rejection with targeted repairs. [OBS:synthesis.md] [INFER]

1. **The brief incorrectly rules out mechanisms from equal early and late validity.** Its “What would prove it wrong” section says that equivalence within ±8 percentage points undermines early lock-in and long-thinking waste, leaving only budget allocation. C-0105 (early route lock-in) permits routes with different validity but identical completion-time distributions. C-0107 (thinking-related token waste) explicitly permits improved yield with equal early and late validity. Restrict the conclusion to C-0120 (lower validity of late completions), requiring the specified confidence interval and power gate; leave the other mechanisms unresolved. The shortlist and `threads.why` need the same correction to their either-or interpretation. [OBS:reviews/review_of_A.md] [OBS:knowledge/claims.jsonl] [INFER]

2. **The promised restoration of the yield endpoint is missing.** The synthesis says C-0107’s hazard-and-yield interpretation must return to the discrimination table, but the table still substitutes a negative late-validity gap. Candidate B and both reviews preserve the distinction between yield, single-submission accuracy, and method performance. Restore the separate yield prediction and explicitly carry forward submission-policy comparisons with measured baselines, accuracy, fully charged tokens, active-parameter-weighted tokens, and utility. A complete preregistration is unnecessary at this stage, but dropping these requirements without explanation is not faithful. [OBS:synthesis.md] [OBS:candidates/B.md] [OBS:reviews/review_of_A.md] [OBS:reviews/review_of_B.md]

3. **The two-attempt bound is broadened again.** The shortlist says recorded mixedness “bounds every two-attempt policy,” and the overview says it caps “any two-attempt selector.” C-0109 (limited opportunity for unchanged-distribution two-attempt reselection) excludes changed budgets and generation distributions and assumes independent attempts with symmetric selection accuracy. Recorded mixedness also does not establish the true-validity bound without grading assumptions. Restore these restrictions everywhere the bound appears. [OBS:knowledge/claims.jsonl] [OBS:reviews/review_of_A.md] [INFER]

4. **Several passages are not independently interpretable.** The synthesis uses R4 without defining its precision-weighted conditional contrast; the research overview uses \(Q\) and \(r\) without definitions. It also groups C-0110 (broad grading/accounting artifacts), C-0111 (length-dependent grader errors), and C-0119 (proof-specific false accepts) without explaining their distinct predictions. Define these quantities and claims locally. The overview’s PHP and OR abbreviations and G1/G2 population labels likewise need explanations. [OBS:synthesis.md]

The machine-readable blocks appear syntactically valid on inspection. They update existing claims without promoting their status, introduce no new claim identifier, and contain no preregistration requiring queue admission. [OBS:synthesis.md]

```verdict
approved: false
issues:
  - "Correct the brief, shortlist, and threads.why: equivalent early and late validity does not rule out early route lock-in or thinking-related yield improvements; restrict the equivalence conclusion to the late-validity hypothesis with its confidence-interval and power requirements."
  - "Restore the separate hazard-and-yield prediction for C-0107 and carry forward explicit submission-policy comparisons against measured baselines, reporting accuracy, fully charged tokens, active-parameter-weighted tokens, and utility."
  - "Restrict every two-attempt ceiling statement to independent attempts from the unchanged generation distribution with symmetric selection accuracy; recorded mixedness alone does not establish a true-validity ceiling."
  - "Make the synthesis and research overview self-contained by defining R4, Q, r, PHP, OR, G1/G2, and the distinct grading-artifact claims C-0110, C-0111, and C-0119 where they are used."
```

Calibration has passed, and this thread has neither pending experiments nor returned results; S1 is available and S8 is not. [OBS:STATE.yaml] [OBS:PROMPT.md]  
The cheapest useful next step is one executable fresh pilot design with audited grading, separate economic and mechanistic endpoints, and a dry-run-based power calculation. Prefix forking should remain deferred. [INFER]

```vote
next: S1
focus: [C-0102, C-0104, C-0120, C-0107, C-0109, C-0110]
reason: "Design one executable fresh pilot for C-0102 (efficient natural-language proof generation without answer-time checks), separating late-completion validity from token yield and submitted-proof accuracy; audit grading, retain measured baselines, and establish feasibility and power before the full run."
est_cost_gpu_h: 0
unresolved_fatal:
  - "The fresh-screen design requires consistent endpoint definitions, grading sequence, population, cost accounting, and problem-clustered power before admission."
  - "Prefix forking cannot distinguish early route lock-in from local errors until remaining inference exposure and existing prefix errors are adequately controlled."
kill: []
park: []
kill_direction: false
exploration_exception: false
calibration_passed: null
split: []
priority: high
escalate: false
escalate_reason: ""
```
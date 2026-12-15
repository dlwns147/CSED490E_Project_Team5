# Blocking issues from audit round 0

- experiment/code/effort_size.py:61-69 and 99-106 subtract the variance of two disjoint pair-policy runs from an all-pairs mean whose sampling variance generally differs. Correct the decomposition and validate the production pair-policy estimator; the correction can change restart and shortest-of-two sample sizes, feasibility classifications, and the four-utility-unit router decision.
- experiment/code/effort_size.py:73-75 omits randomized-mixture variance and conflates future-run variance with mixture-mean estimation variance. Correct both quantities and regenerate the analysis; the correction can change the matched-token mixture's sample sizes, affordability classifications, and router decision.

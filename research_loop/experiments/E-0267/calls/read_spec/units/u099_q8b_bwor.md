# q8b bwor bwor-BWOR-061 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 2.336 | CHEAP answer 29.649999999999988 | SPEC answer None (status re) | THINK right: True

## Problem
A company goes to a university to recruit one graduating student majoring in management. From many applicants, three candidates are shortlisted for interviews, to be interviewed one by one. The interview rules are as follows: When interviewing the first or second candidate: If satisfied (scored 3 points), and the decision is to hire, the interviews end immediately. If not satisfied (scored 1 point), the candidate is rejected and the interview continues with the next person. If somewhat satisfied (scored 2 points), there are two choices: either hire the candidate and stop the interviews, or reject and continue the interviews. However, once a candidate is rejected, they cannot be recalled later even after seeing other candidates. If both the first and second candidates are rejected, then the third candidate must be hired regardless of their score. Based on past experience: The probability of a candidate being satisfactory is 20%, Somewhat satisfactory is 50%, Unsatisfactory is 30%. Goal: Determine a hiring strategy that maximizes the expected score of the hired candidate.

## CHEAP code
```python
import numpy as np
import scipy.optimize as opt

# Define the probabilities
prob_satisfactory = 0.2
prob_somewhat_satisfactory = 0.5
prob_unsatisfactory = 0.3

# Scores
score_satisfactory = 3
score_somewhat_satisfactory = 2
score_unsatisfactory = 1

# Define the expected value function based on a given strategy
def expected_value(strategy):
    # Strategy is a tuple: (first_candidate_action, second_candidate_action)
    # Actions: 0 = reject, 1 = hire
    # For first candidate:
    # 0: reject, continue
    # 1: hire, stop
    # For second candidate:
    # 0: reject, continue
    # 1: hire, stop

    # Compute expected value for each possible combination of outcomes

    # First candidate: satisfactory (prob 0.2)
    # Second candidate: satisfactory (prob 0.2), somewhat (0.5), unsatisfactory (0.3)
    # Third candidate: always hired, score is 1

    # Case 1: First candidate is satisfactory
    ev1 = (prob_satisfactory * score_satisfactory) + \
          (prob_somewhat_satisfactory * (score_satisfactory if strategy[1] == 1 else 0)) + \
          (prob_unsatisfactory * (score_satisfactory if strategy[1] == 1 else 0))

    # Case 2: First candidate is somewhat satisfactory (prob 0.5)
    # If we reject, move to second candidate
    ev2 = prob_somewhat_satisfactory * (prob_satisfactory * score_satisfactory + \
                                        prob_somewhat_satisfactory * (score_satisfactory if strategy[1] == 1 else 0) + \
                                        prob_unsatisfactory * (score_satisfactory if strategy[1] == 1 else 0))

    # Case 3: First candidate is unsatisfactory (prob 0.3)
    # If we reject, move to second candidate
    ev3 = prob_unsatisfactory * (prob_satisfactory * score_satisfactory + \
                                 prob_somewhat_satisfactory * (score_satisfactory if strategy[1] == 1 else 0) + \
                                 prob_unsatisfactory * (score_satisfactory if strategy[1] == 1 else 0))

    # Case 4: First candidate is somewhat satisfactory, and we reject
    # Then second candidate is processed
    ev4 = prob_somewhat_satisfactory * (prob_satisfactory * score_satisfactory + \
                                        prob_somewhat_satisfactory * (score_satisfactory if strategy[1] == 1 else 0) + \
                                        prob_unsatisfactory * (score_satisfactory if strategy[1] == 1 else 0))

    # Case 5: First candidate is unsatisfactory, and we reject
    # Then second candidate is processed
    ev5 = prob_unsatisfactory * (prob_satisfactory * score_satisfactory + \
                                 prob_somewhat_satisfactory * (score_satisfactory if strategy[1] == 1 else 0) + \
                                 prob_unsatisfactory * (score_satisfactory if strategy[1] == 1 else 0))

    # Case 6: First candidate is unsatisfactory, reject, second candidate is unsatisfactory, reject, then third is hired
    ev6 = prob_unsatisfactory * prob_unsatisfactory * score_unsatisfactory

    # Case 7: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, then third is hired
    ev7 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 8: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev8 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 9: First candidate is somewhat, reject, second candidate is unsatisfactory, reject, third is hired
    ev9 = prob_somewhat_satisfactory * prob_unsatisfactory * score_unsatisfactory

    # Case 10: First candidate is somewhat, reject, second candidate is somewhat, hire
    ev10 = prob_somewhat_satisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 11: First candidate is somewhat, reject, second candidate is satisfactory, hire
    ev11 = prob_somewhat_satisfactory * prob_satisfactory * score_satisfactory

    # Case 12: First candidate is satisfactory, hire
    ev12 = prob_satisfactory * score_satisfactory

    # Case 13: First candidate is somewhat, hire
    ev13 = prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 14: First candidate is unsatisfactory, hire
    ev14 = prob_unsatisfactory * score_unsatisfactory

    # Case 15: First candidate is somewhat, reject, second candidate is somewhat, reject, third is hired
    ev15 = prob_somewhat_satisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 16: First candidate is somewhat, reject, second candidate is unsatisfactory, reject, third is hired
    ev16 = prob_somewhat_satisfactory * prob_unsatisfactory * score_unsatisfactory

    # Case 17: First candidate is somewhat, reject, second candidate is satisfactory, hire
    ev17 = prob_somewhat_satisfactory * prob_satisfactory * score_satisfactory

    # Case 18: First candidate is somewhat, reject, second candidate is somewhat, hire
    ev18 = prob_somewhat_satisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 19: First candidate is somewhat, reject, second candidate is somewhat, reject, third is hired
    ev19 = prob_somewhat_satisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 20: First candidate is somewhat, reject, second candidate is satisfactory, hire
    ev20 = prob_somewhat_satisfactory * prob_satisfactory * score_satisfactory

    # Case 21: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev21 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 22: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev22 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 23: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev23 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 24: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev24 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 25: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev25 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 26: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev26 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 27: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev27 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 28: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev28 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 29: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev29 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 30: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev30 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 31: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev31 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 32: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev32 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 33: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev33 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 34: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev34 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 35: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev35 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 36: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev36 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 37: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev37 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 38: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev38 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 39: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev39 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 40: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev40 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 41: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev41 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 42: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev42 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 43: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev43 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 44: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev44 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 45: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev45 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 46: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev46 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 47: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev47 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 48: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev48 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 49: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev49 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 50: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev50 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 51: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev51 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 52: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev52 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 53: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev53 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 54: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev54 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 55: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev55 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 56: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev56 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 57: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev57 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 58: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev58 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 59: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev59 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 60: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev60 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 61: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev61 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 62: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev62 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 63: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev63 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 64: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev64 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 65: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev65 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 66: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev66 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 67: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev67 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 68: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev68 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 69: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev69 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 70: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev70 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 71: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev71 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 72: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev72 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 73: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev73 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 74: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev74 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 75: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev75 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 76: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev76 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 77: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev77 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 78: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev78 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 79: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev79 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 80: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev80 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 81: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev81 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 82: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev82 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 83: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev83 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 84: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev84 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 85: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev85 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 86: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev86 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 87: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev87 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 88: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev88 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 89: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev89 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 90: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev90 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 91: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev91 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 92: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev92 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 93: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev93 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 94: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev94 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 95: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev95 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 96: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev96 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 97: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev97 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Case 98: First candidate is unsatisfactory, reject, second candidate is satisfactory, hire
    ev98 = prob_unsatisfactory * prob_satisfactory * score_satisfactory

    # Case 99: First candidate is unsatisfactory, reject, second candidate is somewhat, reject, third is hired
    ev99 = prob_unsatisfactory * prob_somewhat_satisfactory * score_unsatisfactory

    # Case 100: First candidate is unsatisfactory, reject, second candidate is somewhat, hire
    ev100 = prob_unsatisfactory * prob_somewhat_satisfactory * score_somewhat_satisfactory

    # Total expected value
    total_ev = ev1 + ev2 + ev3 + ev4 + ev5 + ev6 + ev7 + ev8 + ev9 + ev10 + ev11 + ev12 + ev13 + ev14 + ev15 + ev16 + ev17 + ev18 + ev19 + ev20 + ev21 + ev22 + ev23 + ev24 + ev25 + ev26 + ev27 + ev28 + ev29 + ev30 + ev31 + ev32 + ev33 + ev34 + ev35 + ev36 + ev37 + ev38 + ev39 + ev40 + ev41 + ev42 + ev43 + ev44 + ev45 + ev46 + ev47 + ev48 + ev49 + ev50 + ev51 + ev52 + ev53 + ev54 + ev55 + ev56 + ev57 + ev58 + ev59 + ev60 + ev61 + ev62 + ev63 + ev64 + ev65 + ev66 + ev67 + ev68 + ev69 + ev70 + ev71 + ev72 + ev73 + ev74 + ev75 + ev76 + ev77 + ev78 + ev79 + ev80 + ev81 + ev82 + ev83 + ev84 + ev85 + ev86 + ev87 + ev88 + ev89 + ev90 + ev91 + ev92 + ev93 + ev94 + ev95 + ev96 + ev97 + ev98 + ev99 + ev100

    return total_ev

# Try all possible strategies
strategies = [(0, 0), (0, 1), (1, 0), (1, 1)]

# Find the strategy with maximum expected value
best_ev = -1
best_strategy = None
for strategy in strategies:
    ev = expected_value(strategy)
    if ev > best_ev:
        best_ev = ev
        best_strategy = strategy

# Print the best expected value
print(best_ev)

```

## SPEC: the formulation it wrote


## SPEC code
```python
import pulp

# Define the problem
prob = pulp.LpProblem("Hiring_Strategy", pulp.LpMaximize)

# Decision variables
x1 = pulp.LpVariable("x1", cat='Binary')
x2 = pulp.LpVariable("x2", cat='Binary')
x3 = pulp.LpVariable("x3", cat='Binary')

s1 = pulp.LpVariable("s1", lowBound=1, upBound=3, cat='Integer')
s2 = pulp.LpVariable("s2", lowBound=1, upBound=3, cat='Integer')
s3 = pulp.LpVariable("s3", lowBound=1, upBound=3, cat='Integer')

# Objective function: Expected score
expected_score = (
    0.2 * 3 * x1 + 0.5 * 2 * x1 + 0.3 * 1 * x1 +
    0.2 * 3 * x2 + 0.5 * 2 * x2 + 0.3 * 1 * x2 +
    0.2 * 3 * x3 + 0.5 * 2 * x3 + 0.3 * 1 * x3
)

prob += expected_score

# Constraints
# Exactly one candidate is hired
prob += x1 + x2 + x3 == 1

# If first candidate is hired, score must be 3, 2, or 1 (i.e., x1 is 1)
prob += x1 * (s1 - 3) <= 0
prob += x1 * (s1 - 2) <= 0
prob += x1 * (s1 - 1) <= 0

# If second candidate is hired, score must be 3, 2, or 1
prob += x2 * (s2 - 3) <= 0
prob += x2 * (s2 - 2) <= 0
prob += x2 * (s2 - 1) <= 0

# If third candidate is hired, score must be 3, 2, or 1
prob += x3 * (s3 - 3) <= 0
prob += x3 * (s3 - 2) <= 0
prob += x3 * (s3 - 1) <= 0

# Only one of the first two can be hired
prob += x1 + x2 <= 1

# If first is hired, second cannot be hired
prob += x1 * (1 - x2) >= 0

# If second is hired, third cannot be hired
prob += x2 * (1 - x3) >= 0

# If first two are rejected, third must be hired
prob += (1 - x1) * (1 - x2) * x3 >= 0

# Solve the problem
prob.solve()

# Print the optimal expected score
if pulp.LpStatus[prob.status] == "Optimal":
    print(value(prob.objective))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_c58zt8wq/main.py", line 1, in <module>
    import pulp
ModuleNotFoundError: No module named 'pulp'


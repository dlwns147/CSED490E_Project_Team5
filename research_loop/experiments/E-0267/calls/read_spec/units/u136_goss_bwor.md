# goss bwor bwor-BWOR-061 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 2.336 | CHEAP answer 3.0 | SPEC answer 2.321 (status ok) | THINK right: False

## Problem
A company goes to a university to recruit one graduating student majoring in management. From many applicants, three candidates are shortlisted for interviews, to be interviewed one by one. The interview rules are as follows: When interviewing the first or second candidate: If satisfied (scored 3 points), and the decision is to hire, the interviews end immediately. If not satisfied (scored 1 point), the candidate is rejected and the interview continues with the next person. If somewhat satisfied (scored 2 points), there are two choices: either hire the candidate and stop the interviews, or reject and continue the interviews. However, once a candidate is rejected, they cannot be recalled later even after seeing other candidates. If both the first and second candidates are rejected, then the third candidate must be hired regardless of their score. Based on past experience: The probability of a candidate being satisfactory is 20%, Somewhat satisfactory is 50%, Unsatisfactory is 30%. Goal: Determine a hiring strategy that maximizes the expected score of the hired candidate.

## CHEAP code
```python
import itertools

# probabilities for each score
p = {1: 0.30, 2: 0.50, 3: 0.20}

def expected_value(d1_2, d1_3, d2_2, d2_3):
    """
    Compute expected score given hiring decisions for scores 2 and 3
    at first and second candidates.
    dX_Y is 1 if we hire when candidate X has score Y, else 0.
    """
    exp = 0.0

    # First candidate
    for s1, ps1 in p.items():
        if s1 == 1:
            # must reject
            # go to second
            for s2, ps2 in p.items():
                if s2 == 1:
                    # must reject, go to third
                    exp += ps1 * ps2 * 3  # third must be hired, score 3
                else:
                    # decision at second
                    hire_second = (s2 == 2 and d2_2) or (s2 == 3 and d2_3)
                    if hire_second:
                        exp += ps1 * ps2 * s2
                    else:
                        # go to third
                        exp += ps1 * ps2 * 3
        else:
            # s1 is 2 or 3
            hire_first = (s1 == 2 and d1_2) or (s1 == 3 and d1_3)
            if hire_first:
                exp += ps1 * s1
            else:
                # go to second
                for s2, ps2 in p.items():
                    if s2 == 1:
                        exp += ps1 * ps2 * 3
                    else:
                        hire_second = (s2 == 2 and d2_2) or (s2 == 3 and d2_3)
                        if hire_second:
                            exp += ps1 * ps2 * s2
                        else:
                            exp += ps1 * ps2 * 3
    return exp

best = -1.0
for d1_2, d1_3, d2_2, d2_3 in itertools.product([0,1], repeat=4):
    # feasibility: can't hire for score 1, but that's already handled
    val = expected_value(d1_2, d1_3, d2_2, d2_3)
    if val > best:
        best = val

print(best)

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_1 \in \{0,1\}\) – hire candidate 1 when score = 2 (1 = hire, 0 = reject)  
  \(x_2 \in \{0,1\}\) – hire candidate 2 when score = 2

- **Objective and direction**  
  Maximize the expected score \(V_0\) of the hired candidate  
  \(V_0 = 2.296 + 0.025x_2 - 0.06x_1 - 0.025x_1x_2\)

- **Constraints**  
  \(x_1, x_2\) are binary integers.

- **Reported value**  
  The optimal expected score is the objective value of the solution.



## SPEC code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables
    x1 = model.NewBoolVar('x1')  # hire candidate 1 if score=2
    x2 = model.NewBoolVar('x2')  # hire candidate 2 if score=2

    # Auxiliary variable for the product x1 * x2
    prod = model.NewBoolVar('prod')
    model.AddMultiplicationEquality(prod, [x1, x2])

    # Objective: maximize expected score V0
    # V0 = 2.296 + 0.025*x2 - 0.06*x1 - 0.025*prod
    # Multiply by 1000 to avoid fractions in integer model
    obj = (2296
           + 25 * x2
           - 60 * x1
           - 25 * prod)
    model.Maximize(obj)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # Convert back to the real objective value
        best_obj = solver.ObjectiveValue() / 1000.0
        print(best_obj)
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
2.321



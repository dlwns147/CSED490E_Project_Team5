# goss mamo mamo_easy-555 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1850 | CHEAP answer 1850.0 | SPEC answer None (status re) | THINK right: True

## Problem
In a sports training scenario, a coach needs to allocate weekly training hours among three groups: strength conditioning (X), skill development (Y), and strategy & tactics (Z). Each group must have whole numbers of training hours due to scheduling practicalities. The total number of training hours for all three groups combined is constrained to a maximum of 1000 hours. Group X requires at least 200 hours, while group Y needs at least 150 hours, and group Z requires no less than 250 hours. The fatigue scores associated with each hour of training are 2 for group X, 3 for group Y, and 4 for group Z respectively. The coach aims to minimize the total fatigue score while meeting all these constraints. What would be the minimum total fatigue score rounded to the nearest whole number?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables (whole hours)
    X = solver.IntVar(200, solver.infinity(), 'X')
    Y = solver.IntVar(150, solver.infinity(), 'Y')
    Z = solver.IntVar(250, solver.infinity(), 'Z')

    # Constraints
    solver.Add(X + Y + Z <= 1000)

    # Objective: minimize fatigue score
    objective = solver.Objective()
    objective.SetCoefficient(X, 2)
    objective.SetCoefficient(Y, 3)
    objective.SetCoefficient(Z, 4)
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # The objective value is already an integer
        print(int(round(objective.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  `X, Y, Z ∈ ℤ, X ≥ 0, Y ≥ 0, Z ≥ 0`

- **Objective and direction**  
  Minimize `2X + 3Y + 4Z` (total fatigue score)

- **Constraints**  
  1. `X + Y + Z ≤ 1000` (total training hours)  
  2. `X ≥ 200` (strength conditioning)  
  3. `Y ≥ 150` (skill development)  
  4. `Z ≥ 250` (strategy & tactics)

- **Reported value**  
  Minimum total fatigue score (rounded to the nearest whole number)



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    X = solver.IntVar(0, solver.infinity(), 'X')
    Y = solver.IntVar(0, solver.infinity(), 'Y')
    Z = solver.IntVar(0, solver.infinity(), 'Z')

    solver.Add(X + Y + Z <= 1000)
    solver.Add(X >= 200)
    solver.Add(Y >= 150)
    solver.Add(Z >= 250)

    objective = solver.Minimize(2 * X + 3 * Y + 4 * Z)

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        print(int(round(objective.Value())))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_uniqo0ft/main.py", line 27, in <module>
    main()
  File "/tmp/sbx_uniqo0ft/main.py", line 22, in main
    print(int(round(objective.Value())))
                    ^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'Value'


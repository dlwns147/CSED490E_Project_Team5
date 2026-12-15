# q4b mamo mamo_easy-447 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 112 | CHEAP answer 110.0 | SPEC answer None (status re) | THINK right: False

## Problem
A telecommunications company is planning to allocate resources between two projects: X and Y. The projects could involve upgrading network infrastructure or implementing new technologies. Each unit of resource allocation to project X costs 4 units, while each unit allocated to project Y costs 5 units. The total resource allocation across both projects has a maximum limit of 100 units, with three times the allocation for project Y included in this calculation. To meet certain strategic objectives, the combined allocation of twice that for project X and that for project Y must be at least 50 units. Additionally, the difference between allocations for project X and Y should not exceed 20 units. Due to resource limitations, the allocation for Project X can't exceed 60 units while that for Project Y can't exceed 30 units.\n\nThe aim is to minimize the total cost while adhering to these constraints and ensuring all allocations are in whole numbers due to indivisible nature of resources.\n\nWhat is the minimum total cost given optimal resource allocation within these constraints? Provide your answer rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Decision variables
    x = solver.NumVar(0, 60, "x")
    y = solver.NumVar(0, 30, "y")

    # Objective function: minimize cost
    cost = 4 * x + 5 * y
    solver.Minimize(cost)

    # Constraint 1: Total resource allocation (with Y counted three times) <= 100
    solver.Add(1 * x + 3 * y <= 100)

    # Constraint 2: 2x + y >= 50
    solver.Add(2 * x + y >= 50)

    # Constraint 3: |x - y| <= 20
    solver.Add(x - y <= 20)
    solver.Add(y - x <= 20)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(4 * x.solution_value() + 5 * y.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and domains:**
- $ x $: Allocation to Project X (in units), $ 0 \leq x \leq 60 $
- $ y $: Allocation to Project Y (in units), $ 0 \leq y \leq 30 $

**Objective and direction:**
- Minimize total cost: $ 4x + 5y $
- Direction: Minimize

**Constraints:**
1. Total resource allocation (with Y counted three times): $ x + 3y \leq 100 $
2. Combined allocation of twice X and once Y: $ 2x + y \geq 50 $
3. Difference between allocations: $ |x - y| \leq 20 $
4. Allocation limits: $ x \leq 60 $, $ y \leq 30 $

**Reported value:**
- Minimum total cost (rounded to nearest whole number)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.NumVar(0, 60, 'x')
    y = solver.NumVar(0, 30, 'y')

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetMinimize(solver.Sum([4 * x, 5 * y]))
    objective.SetCoefficient(x, 4)
    objective.SetCoefficient(y, 5)

    # Constraint 1: x + 3y <= 100
    solver.Add(x + 3 * y <= 100)

    # Constraint 2: 2x + y >= 50
    solver.Add(2 * x + y >= 50)

    # Constraint 3: |x - y| <= 20
    solver.Add(x - y <= 20)
    solver.Add(y - x <= 20)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = round(4 * x.solution_value() + 5 * y.solution_value())
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

aceback (most recent call last):
  File "/tmp/sbx_2h_ocria/main.py", line 40, in <module>
    main()
  File "/tmp/sbx_2h_ocria/main.py", line 16, in main
    objective.SetMinimize(solver.Sum([4 * x, 5 * y]))
    ^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetMinimize'


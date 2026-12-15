# q4b mamo mamo_easy-603 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 22100 | CHEAP answer 5900.0 | SPEC answer None (status re) | THINK right: True

## Problem
A retail store manager is planning the allocation of monthly budget across four categories: Stock (inventory purchase), Rent, Wages (employee salaries), and Utilities. Each category has a different cost per unit, being 5 units for Stock, 4 units for Rent, 3 units for Wages, and 2 units for Utilities. The following constraints must be adhered to due to operational and financial requirements:\n\n- The difference between the allocation for Stock and Rent should be at least 1000 units.\n- The combined allocation for Wages and Utilities cannot exceed 5000 units.\n- The difference between the allocation for Stock and Wages should be at least 1500 units.\n- The sum of allocations for Rent and Utilities must exactly equal to 2000 units.\n\nIn addition to these constraints, each category has a minimum budget requirement that must be met: \n\n- Stock requires at least 1000 units,\n- Rent requires at least 500 units,\n- Wages require at least 1200 units,\n- Utilities require at least 300 units. \nThe manager aims to minimize the total monthly expenditure while meeting all the above constraints. Given that all allocations are made in whole numbers due to accounting requirements, calculate the minimum possible total monthly expenditure in unit currency rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Decision variables
    stock = solver.NumVar(1000, solver.infinity(), "Stock")
    rent = solver.NumVar(500, solver.infinity(), "Rent")
    wages = solver.NumVar(1200, solver.infinity(), "Wages")
    utilities = solver.NumVar(300, solver.infinity(), "Utilities")

    # Objective: minimize total expenditure
    total_expenditure = stock + rent + wages + utilities
    solver.Minimize(total_expenditure)

    # Constraints

    # 1. Difference between Stock and Rent >= 1000
    solver.Add(stock - rent >= 1000)

    # 2. Wages + Utilities <= 5000
    solver.Add(wages + utilities <= 5000)

    # 3. Difference between Stock and Wages >= 1500
    solver.Add(stock - wages >= 1500)

    # 4. Rent + Utilities = 2000
    solver.Add(rent + utilities == 2000)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total = int(round(solver.Objective().Value()))
        print(total)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Compact Formulation

**Variables and domains:**
- $ S $: Allocation for Stock (in units), $ S \geq 1000 $
- $ R $: Allocation for Rent (in units), $ R \geq 500 $
- $ W $: Allocation for Wages (in units), $ W \geq 1200 $
- $ U $: Allocation for Utilities (in units), $ U \geq 300 $

**Objective and direction:**
- Minimize total monthly expenditure: $ 5S + 4R + 3W + 2U $
- Direction: Minimize

**Constraints:**
- $ S - R \geq 1000 $ (Stock - Rent ≥ 1000)
- $ W + U \leq 5000 $ (Wages + Utilities ≤ 5000)
- $ S - W \geq 1500 $ (Stock - Wages ≥ 1500)
- $ R + U = 2000 $ (Rent + Utilities = 2000)
- $ S \geq 1000 $ (Stock minimum)
- $ R \geq 500 $ (Rent minimum)
- $ W \geq 1200 $ (Wages minimum)
- $ U \geq 300 $ (Utilities minimum)

**Reported value:**
- Minimum total monthly expenditure (in units)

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

    # Create variables
    S = solver.NumVar(1000, solver.infinity(), "S")
    R = solver.NumVar(500, solver.infinity(), "R")
    W = solver.NumVar(1200, solver.infinity(), "W")
    U = solver.NumVar(300, solver.infinity(), "U")

    # Objective: minimize 5S + 4R + 3W + 2U
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(S, 5)
    objective.SetCoefficient(R, 4)
    objective.SetCoefficient(W, 3)
    objective.SetCoefficient(U, 2)
    objective.SetObjectiveValue(0)

    # Constraints
    # S - R >= 1000
    solver.Add(S - R >= 1000)

    # W + U <= 5000
    solver.Add(W + U <= 5000)

    # S - W >= 1500
    solver.Add(S - W >= 1500)

    # R + U = 2000
    solver.Add(R + U == 2000)

    # Minimum values
    solver.Add(S >= 1000)
    solver.Add(R >= 500)
    solver.Add(W >= 1200)
    solver.Add(U >= 300)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_expenditure = 5 * S.solution_value() + 4 * R.solution_value() + 3 * W.solution_value() + 2 * U.solution_value()
        print(int(round(total_expenditure)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_u02_yl21/main.py", line 54, in <module>
    main()
  File "/tmp/sbx_u02_yl21/main.py", line 23, in main
    objective.SetObjectiveValue(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'


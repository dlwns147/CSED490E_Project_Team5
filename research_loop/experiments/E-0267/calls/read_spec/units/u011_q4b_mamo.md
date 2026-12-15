# q4b mamo mamo_easy-24 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 28 | CHEAP answer 27.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation company is planning to allocate vehicles between two routes, X and Y. The total number of vehicles that can be allocated is limited to 50 due to logistical constraints. To achieve a transportation efficiency objective, the combined capacity of 3 vehicles of X and 2 vehicles of Y must be at least 40 units. Each vehicle on route X and Y requires 2 and 3 fuel units respectively, and the company aims to minimize the total fuel units consumed while adhering to these constraints and ensuring that the number of vehicles for both X and Y are integers. Calculate the minimum total fuel units required for this operation, rounded to the nearest whole number.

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
    x = solver.NumVar(0, 50, 'x')  # number of vehicles on route X
    y = solver.NumVar(0, 50, 'y')  # number of vehicles on route Y

    # Objective: minimize total fuel units
    total_fuel = 2 * x + 3 * y
    solver.Minimize(total_fuel)

    # Constraints
    # 1. Total number of vehicles cannot exceed 50
    solver.Add(x + y <= 50)

    # 2. Combined capacity of 3X + 2Y >= 40
    solver.Add(3 * x + 2 * y >= 40)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        # Calculate and print the minimum total fuel units
        min_fuel = int(round(2 * x.solution_value() + 3 * y.solution_value()))
        print(min_fuel)
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of vehicles on route X, $ x \in \mathbb{Z}_{\geq 0} $
  - $ y $: Number of vehicles on route Y, $ y \in \mathbb{Z}_{\geq 0} $

- **Objective and direction:**
  - Minimize total fuel units: $ 2x + 3y $
  - Direction: Minimization

- **Constraints:**
  - Total vehicles: $ x + y \leq 50 $
  - Combined capacity: $ 3x + 2y \geq 40 $
  - Non-negativity and integrality: $ x, y \in \mathbb{Z}_{\geq 0} $

- **Reported value:**
  - Minimum total fuel units consumed, rounded to the nearest whole number.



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
    x = solver.NumVar(0, 50, 'x')
    y = solver.NumVar(0, 50, 'y')

    # Objective: minimize 2x + 3y
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)
    objective.SetObjectiveConstant(0)

    # Constraint 1: x + y <= 50
    constraint1 = solver.Constraint(0, 50)
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 1)

    # Constraint 2: 3x + 2y >= 40
    constraint2 = solver.Constraint(40, solver.infinity())
    constraint2.SetCoefficient(x, 3)
    constraint2.SetCoefficient(y, 2)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_fuel = 2 * x.solution_value() + 3 * y.solution_value()
        print(round(total_fuel))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

eback (most recent call last):
  File "/tmp/sbx_xf1ih2j7/main.py", line 41, in <module>
    main()
  File "/tmp/sbx_xf1ih2j7/main.py", line 19, in main
    objective.SetObjectiveConstant(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveConstant'


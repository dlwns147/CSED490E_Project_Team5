# q4b mamo mamo_easy-243 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 3400 | CHEAP answer 3333.0 | SPEC answer None (status re) | THINK right: True

## Problem
A construction manager is planning the allocation of resources across three types of tasks: $X, Y$, and $Z$. These tasks could represent different phases in a construction project such as foundation laying (task X), structure building (task Y), and interior finishing (task Z). The total number of man-hours allocated across all three tasks cannot exceed 50 due to labor constraints. In order to ensure the quality and timely completion of the project, it is necessary that the combined effort calculated as thrice the man-hours for task X plus four times the man-hours for task Y plus single man-hour for task Z must be at least 100. Additionally, another measure computed as twice the man-hours for task X minus those for task Y plus those for task Z should not exceed 75. Each hour of work on tasks $X, Y$, and $Z$ incurs costs of $100 , 200 , and 150 units respectively. The company aims to minimize these costs while adhering to all project constraints and ensuring that all allocations are whole numbers due to practicality in scheduling manpower. Calculate the minimum total cost required for this scenario, rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables: X, Y, Z are integers >= 0
    X = solver.NumVar(0, solver.infinity(), "X")
    Y = solver.NumVar(0, solver.infinity(), "Y")
    Z = solver.NumVar(0, solver.infinity(), "Z")

    # Constraints
    # 1. Total man-hours <= 50
    solver.Add(X + Y + Z <= 50)

    # 2. 3X + 4Y + Z >= 100
    solver.Add(3 * X + 4 * Y + Z >= 100)

    # 3. 2X - Y + Z <= 75
    solver.Add(2 * X - Y + Z <= 75)

    # Objective: minimize cost = 100X + 200Y + 150Z
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(X, 100)
    objective.SetCoefficient(Y, 200)
    objective.SetCoefficient(Z, 150)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 100 * X.solution_value() + 200 * Y.solution_value() + 150 * Z.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of man-hours for task X (integer, $ x \geq 0 $)
  - $ y $: Number of man-hours for task Y (integer, $ y \geq 0 $)
  - $ z $: Number of man-hours for task Z (integer, $ z \geq 0 $)

- **Objective and direction:**
  - Minimize total cost: $ 100x + 200y + 150z $
  - Direction: Minimize

- **Constraints:**
  - Total man-hours: $ x + y + z \leq 50 $
  - Quality and timing constraint: $ 3x + 4y + z \geq 100 $
  - Additional measure constraint: $ 2x - y + z \leq 75 $
  - Non-negativity and integrality: $ x, y, z \in \mathbb{Z}_{\geq 0} $

- **Reported value:**
  - Minimum total cost (in units), rounded to the nearest dollar.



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
    z = solver.NumVar(0, 50, 'z')

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 200)
    objective.SetCoefficient(z, 150)
    objective.SetObjectiveValue(100 * x + 200 * y + 150 * z)

    # Constraint 1: total man-hours <= 50
    constraint1 = solver.Constraint(0, 50)
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 1)
    constraint1.SetCoefficient(z, 1)

    # Constraint 2: 3x + 4y + z >= 100
    constraint2 = solver.Constraint(100, solver.infinity())
    constraint2.SetCoefficient(x, 3)
    constraint2.SetCoefficient(y, 4)
    constraint2.SetCoefficient(z, 1)

    # Constraint 3: 2x - y + z <= 75
    constraint3 = solver.Constraint(-solver.infinity(), 75)
    constraint3.SetCoefficient(x, 2)
    constraint3.SetCoefficient(y, -1)
    constraint3.SetCoefficient(z, 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(100 * x.solution_value() + 200 * y.solution_value() + 150 * z.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

t call last):
  File "/tmp/sbx_ujuyjtiy/main.py", line 51, in <module>
    main()
  File "/tmp/sbx_ujuyjtiy/main.py", line 21, in main
    objective.SetObjectiveValue(100 * x + 200 * y + 150 * z)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'


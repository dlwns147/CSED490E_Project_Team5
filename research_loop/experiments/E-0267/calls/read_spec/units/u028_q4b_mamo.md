# q4b mamo mamo_easy-73 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: False

## Problem
In an agricultural optimization scenario, a farmer is planning to plant two types of crops: crop $X$ and crop $Y$. The planting must adhere to the following constraints due to land, irrigation, and manpower limitations:  - The combined acreage for twice the area of crop $X$ and thrice the area of crop $Y$ cannot exceed 50 acres.- The acreage for crop $X$ must be at least 10 acres more than that of crop $Y$.Each acre of land planted with crops X and Y incurs costs such as seeds, fertilizers, labor etc., quantified as $\$100$ for crop X and $\$200$ for crop Y. The farmer aims to minimize the total cost while adhering to these constraints (considering only whole numbers of acres due to practicalities). What is the minimum total cost in dollars required for this farming plan, rounded to the nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("Could not create solver.")
        return

    # Decision variables
    x = solver.NumVar(0, solver.infinity(), "X")
    y = solver.NumVar(0, solver.infinity(), "Y")

    # Constraints
    # 1. 2x + 3y <= 50
    constraint1 = solver.Constraint(0, 50)
    constraint1.SetCoefficient(x, 2)
    constraint1.SetCoefficient(y, 3)

    # 2. x >= y + 10
    constraint2 = solver.Constraint(10, solver.infinity())
    constraint2.SetCoefficient(x, 1)
    constraint2.SetCoefficient(y, -1)

    # Objective function: minimize cost
    # Cost is 100*X + 200*Y
    objective = solver.Objective()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 200)
    objective.SetMinimization()

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        # Check if the solution is integer (since we need whole acres)
        if x.solution_value() == int(x.solution_value()) and y.solution_value() == int(y.solution_value()):
            total_cost = int(round(objective.Value()))
            print(total_cost)
        else:
            print("No Best Solution")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: acres of crop X, $ x \in \mathbb{Z}^+ $
  - $ y $: acres of crop Y, $ y \in \mathbb{Z}^+ $

- **Objective and direction:**
  - Minimize total cost: $ 100x + 200y $
  - Direction: Minimize

- **Constraints:**
  - $ 2x + 3y \leq 50 $: Combined acreage constraint
  - $ x \geq y + 10 $: Crop X must be at least 10 acres more than crop Y
  - $ x \geq 0 $, $ y \geq 0 $: Non-negativity

- **Reported value:**
  - Minimum total cost in dollars, rounded to the nearest dollar



## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Variables
x = solver.NumVar(0, solver.infinity(), 'x')
y = solver.NumVar(0, solver.infinity(), 'y')

# Objective: minimize cost
objective = solver.Objective()
objective.SetMinimize(solver.LinearExpr.NewConstant(100) * x + solver.LinearExpr.NewConstant(200) * y)

# Constraints
# 2x + 3y <= 50
constraint1 = solver.Constraint(0, 50)
constraint1.SetCoefficient(x, 2)
constraint1.SetCoefficient(y, 3)

# x >= y + 10
constraint2 = solver.Constraint(0, solver.infinity())
constraint2.SetCoefficient(x, 1)
constraint2.SetCoefficient(y, -1)
constraint2.SetUpperBound(10)

# Solve the problem
status = solver.Solve()

if status == solver.OPTIMAL:
    total_cost = round(100 * x.solution_value() + 200 * y.solution_value())
    print(total_cost)
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_veq7qq3n/main.py", line 12, in <module>
    objective.SetMinimize(solver.LinearExpr.NewConstant(100) * x + solver.LinearExpr.NewConstant(200) * y)
    ^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetMinimize'


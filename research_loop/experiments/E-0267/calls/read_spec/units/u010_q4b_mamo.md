# q4b mamo mamo_easy-189 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 20000 | CHEAP answer 20000.0 | SPEC answer None (status re) | THINK right: False

## Problem
A manufacturing company produces three types of products: X, Y, and Z. The costs to produce one unit of each product are $\$10$, $\$15$, and $\$20$ respectively. Due to resource constraints, the combined production of X and Y cannot exceed 5000 units, while the combined production of Y and Z cannot exceed 4000 units. To meet market demand, the combined production of X and Z must be at least 2000 units.\n\nGiven these constraints, what is the minimum total cost for producing these products if all productions are in whole numbers due to the indivisible nature of the resources being allocated? Provide your answer rounded to the nearest dollar.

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
    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')
    z = solver.NumVar(0, solver.infinity(), 'z')

    # Objective function: minimize total cost
    cost_x = 10
    cost_y = 15
    cost_z = 20
    solver.Minimize(solver.Sum([cost_x * x, cost_y * y, cost_z * z]))

    # Constraints
    # x + y <= 5000
    solver.Add(x + y <= 5000)

    # y + z <= 4000
    solver.Add(y + z <= 4000)

    # x + z >= 2000
    solver.Add(x + z >= 2000)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of units of product X (integer, $ x \geq 0 $)
  - $ y $: Number of units of product Y (integer, $ y \geq 0 $)
  - $ z $: Number of units of product Z (integer, $ z \geq 0 $)

- **Objective and direction:**
  - Minimize total cost: $ 10x + 15y + 20z $
  - Direction: Minimize

- **Constraints:**
  - $ x + y \leq 5000 $ (combined production of X and Y cannot exceed 5000 units)
  - $ y + z \leq 4000 $ (combined production of Y and Z cannot exceed 4000 units)
  - $ x + z \geq 2000 $ (combined production of X and Z must be at least 2000 units)
  - $ x, y, z \in \mathbb{Z}_{\geq 0} $ (all variables are non-negative integers)

- **Reported value:**
  - Minimum total cost (in dollars)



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
    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')
    z = solver.NumVar(0, solver.infinity(), 'z')

    # Objective function: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetObjectiveValue(10 * x + 15 * y + 20 * z)

    # Constraint 1: x + y <= 5000
    solver.Add(x + y <= 5000)

    # Constraint 2: y + z <= 4000
    solver.Add(y + z <= 4000)

    # Constraint 3: x + z >= 2000
    solver.Add(x + z >= 2000)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

cent call last):
  File "/tmp/sbx_kzprb4_q/main.py", line 42, in <module>
    main()
  File "/tmp/sbx_kzprb4_q/main.py", line 21, in main
    objective.SetObjectiveValue(10 * x + 15 * y + 20 * z)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'


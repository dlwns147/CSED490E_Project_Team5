# q4b mamo mamo_easy-463 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_RIGHT
gold 50000 | CHEAP answer NBS | SPEC answer 50000.0 (status ok) | THINK right: True

## Problem
A supply chain manager is planning the allocation of resources between two warehouses, $X$ and $Y$, to optimize inventory levels. The total amount of resources allocated to both warehouses combined should not exceed 5000 units due to budget constraints. Warehouse $X$ requires a minimum allocation of 1000 units for efficient operations, while warehouse $Y$ has a maximum capacity of 3000 units.\n\nEach unit of resource allocated to warehouse $X$ and $Y$ incurs costs of $\$50$ and $\$75$, respectively. Given these conditions and aiming for whole numbers in terms of resource allocation due to the indivisible nature of resources, what is the minimum total cost required for optimal resource allocation? Please provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Variables
    x = solver.NumVar(1000, 5000 - 1000, "X")
    y = solver.NumVar(0, 3000, "Y")

    # Objective: minimize cost
    cost_x = solver.NumVar(0, 0, "CostX")
    cost_y = solver.NumVar(0, 0, "CostY")
    solver.Add(cost_x == 50 * x)
    solver.Add(cost_y == 75 * y)
    solver.Minimize(solver.Sum([cost_x, cost_y]))

    # Constraints
    solver.Add(x + y <= 5000)
    solver.Add(x >= 1000)
    solver.Add(y <= 3000)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 50 * x.solution_value() + 75 * y.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: amount of resources allocated to warehouse X (integer, $ 1000 \leq x \leq 3000 $)
  - $ y $: amount of resources allocated to warehouse Y (integer, $ 0 \leq y \leq 3000 $)

- **Objective and direction:**
  - Minimize total cost: $ 50x + 75y $
  - Direction: Minimize

- **Constraints:**
  - Total resources: $ x + y \leq 5000 $
  - Minimum for X: $ x \geq 1000 $
  - Maximum for Y: $ y \leq 3000 $
  - Integer constraints: $ x, y \in \mathbb{Z} $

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
    x = solver.NumVar(1000, 3000, "x")
    y = solver.NumVar(0, 3000, "y")

    # Objective: minimize 50x + 75y
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 50)
    objective.SetCoefficient(y, 75)

    # Constraints
    total_resources = solver.Constraint(0, 5000, "total_resources")
    total_resources.SetCoefficient(x, 1)
    total_resources.SetCoefficient(y, 1)

    min_x = solver.Constraint(1000, solver.infinity(), "min_x")
    min_x.SetCoefficient(x, 1)

    max_y = solver.Constraint(0, 3000, "max_y")
    max_y.SetCoefficient(y, 1)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 50 * x.solution_value() + 75 * y.solution_value()
        print(f"{int(total_cost)}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)
50000



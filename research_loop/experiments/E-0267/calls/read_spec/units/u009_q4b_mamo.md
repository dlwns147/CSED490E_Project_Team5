# q4b mamo mamo_easy-170 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1500 | CHEAP answer 1500.0 | SPEC answer None (status re) | THINK right: True

## Problem
A marketing firm is planning the distribution of their budget between three different advertising channels: X, Y, and Z. The total budget for channel X and Y combined cannot exceed \$1000 due to limited resources. Similarly, the combined budget for channels Y and Z cannot surpass \$800. However, to meet the campaign's reach and frequency objectives, the combined effort of channels X and Z must yield a minimum expenditure of at least \$500. Given that the cost per unit of effectiveness for channel X is \$5, for channel Y is \$4, and for channel Z is \$3, while trying to minimize the total cost(X,Y,Z are integers). Find out what would be the minimum possible total cost in dollars? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Variables: X, Y, Z (amounts spent on channels X, Y, Z)
    X = solver.NumVar(0, solver.infinity(), "X")
    Y = solver.NumVar(0, solver.infinity(), "Y")
    Z = solver.NumVar(0, solver.infinity(), "Z")

    # Objective: minimize total cost
    # Cost per unit: X: $5, Y: $4, Z: $3
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(X, 5)
    objective.SetCoefficient(Y, 4)
    objective.SetCoefficient(Z, 3)
    objective.SetMinimization()

    # Constraints
    # X + Y <= 1000
    solver.Add(X + Y <= 1000)

    # Y + Z <= 800
    solver.Add(Y + Z <= 800)

    # X + Z >= 500
    solver.Add(X + Z >= 500)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 5 * X.solution_value() + 4 * Y.solution_value() + 3 * Z.solution_value()
        print(round(total_cost))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: budget for channel X (integer, ≥ 0)
  - $ y $: budget for channel Y (integer, ≥ 0)
  - $ z $: budget for channel Z (integer, ≥ 0)

- **Objective and direction:**
  - Minimize total cost: $ 5x + 4y + 3z $
  - Direction: Minimize

- **Constraints:**
  - $ x + y \leq 1000 $ (budget for X and Y combined cannot exceed \$1000)
  - $ y + z \leq 800 $ (budget for Y and Z combined cannot exceed \$800)
  - $ x + z \geq 500 $ (combined effort of X and Z must be at least \$500)
  - $ x, y, z \in \mathbb{Z}_{\geq 0} $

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

    # Variables
    x = solver.NumVar(0, 1000, 'x')
    y = solver.NumVar(0, 800, 'y')
    z = solver.NumVar(0, 800, 'z')

    # Objective: minimize 5x + 4y + 3z
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 5)
    objective.SetCoefficient(y, 4)
    objective.SetCoefficient(z, 3)
    objective.SetMinequality(0)  # Ensure objective is minimized

    # Constraints
    # x + y <= 1000
    solver.Add(x + y <= 1000)
    # y + z <= 800
    solver.Add(y + z <= 800)
    # x + z >= 500
    solver.Add(x + z >= 500)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 5 * x.solution_value() + 4 * y.solution_value() + 3 * z.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ent call last):
  File "/tmp/sbx_kzonvl5x/main.py", line 41, in <module>
    main()
  File "/tmp/sbx_kzonvl5x/main.py", line 21, in main
    objective.SetMinequality(0)  # Ensure objective is minimized
    ^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetMinequality'


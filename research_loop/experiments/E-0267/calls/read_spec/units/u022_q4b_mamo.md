# q4b mamo mamo_easy-501 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 20000 | CHEAP answer 20000.0 | SPEC answer None (status re) | THINK right: True

## Problem
In a real estate investment scenario, an investor is considering investing in two types of properties: residential (represented by $x$) and commercial (represented by $y$). Each type of property requires a certain amount of capital for investment. The cost per unit of investment for residential properties is $\$1000$, while the cost for commercial properties is $\$500$. Due to budget constraints, the total units of both residential and commercial properties cannot exceed 50.\n\nHowever, to diversify risk and ensure stable returns, there are some restrictions on the allocation between these two types of investments:\n- The investor must invest in at least 10 units of residential properties ($x \geq 10$).\n- The investor must also invest in at least 20 units of commercial properties ($y \geq 20$).\n- Moreover, the number of residential property units should not exceed the number of commercial property units by more than 10 ($x - y \leq 10$).\n\nGiven that all investments need to be made in whole numbers due to indivisibility considerations and each type has specific bounds on unit allocation. How much would it cost for this investor if he wants to minimize his total investment cost under these conditions? Please give your answer rounded to the nearest dollar.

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
    x = solver.NumVar(10, 50, 'x')  # x >= 10, x <= 50
    y = solver.NumVar(20, 50, 'y')  # y >= 20, y <= 50

    # Objective: minimize total cost
    cost_x = 1000
    cost_y = 500
    objective = cost_x * x + cost_y * y
    solver.Minimize(objective)

    # Constraints
    # 1. Total units cannot exceed 50
    solver.Add(x + y <= 50)

    # 2. x >= 10
    solver.Add(x >= 10)

    # 3. y >= 20
    solver.Add(y >= 20)

    # 4. x - y <= 10
    solver.Add(x - y <= 10)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of residential property units, $ x \in \mathbb{Z}^+ $, $ x \geq 10 $
  - $ y $: Number of commercial property units, $ y \in \mathbb{Z}^+ $, $ y \geq 20 $

- **Objective and direction:**
  - Minimize total investment cost: $ 1000x + 500y $
  - Direction: Minimize

- **Constraints:**
  - Total units: $ x + y \leq 50 $
  - Residential minimum: $ x \geq 10 $
  - Commercial minimum: $ y \geq 20 $
  - Residential not exceeding commercial by more than 10: $ x - y \leq 10 $

- **Reported value:**
  - Minimum total investment cost (in dollars)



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
    x = solver.NumVar(10, 50, 'x')  # x >= 10, x <= 50
    y = solver.NumVar(20, 50, 'y')  # y >= 20, y <= 50

    # Objective: minimize 1000x + 500y
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 1000)
    objective.SetCoefficient(y, 500)
    objective.SetObjectiveValue(1000 * x + 500 * y)

    # Constraints
    # 1. Total units <= 50
    solver.Add(x + y <= 50)

    # 2. x - y <= 10
    solver.Add(x - y <= 10)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = int(round(1000 * x.solution_value() + 500 * y.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ost recent call last):
  File "/tmp/sbx__a3gonub/main.py", line 38, in <module>
    main()
  File "/tmp/sbx__a3gonub/main.py", line 19, in main
    objective.SetObjectiveValue(1000 * x + 500 * y)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'


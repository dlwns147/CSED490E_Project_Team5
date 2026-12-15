# q8b mamo mamo_easy-20 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 500 | CHEAP answer 500.0 | SPEC answer None (status re) | THINK right: True

## Problem
A manufacturing company produces two types of products: $X$ and $Y$. The production cost for each unit of product $X$ is $\$50$, while the cost for each unit of product $Y$ is $\$10$. There are constraints in the production process, such that twice the number of units produced from product $X$, plus the number of units from product $Y$, cannot exceed 200 due to resource limitations. In addition, to meet market demand, four times the number of units produced from product $X$, plus the number of units from product $Y$, must be at least 50.\n\nConsidering these constraints and given that both products can only be produced in whole numbers due to their physical nature, what is the minimum total cost needed for producing these items while satisfying all conditions? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(0, solver.infinity(), 'x')  # Number of units of product X
    y = solver.IntVar(0, solver.infinity(), 'y')  # Number of units of product Y

    # Objective function: minimize cost = 50x + 10y
    cost = 50 * x + 10 * y
    solver.Minimize(cost)

    # Constraints
    # 2x + y <= 200
    solver.Add(2 * x + y <= 200)

    # 4x + y >= 50
    solver.Add(4 * x + y >= 50)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        min_cost = cost.solution_value()
        print(int(round(min_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Objective: minimize cost
    cost = 50 * x + 10 * y
    solver.Minimize(cost)

    # Constraints
    solver.Add(2 * x + y <= 200)
    solver.Add(4 * x + y >= 50)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(cost.Value()))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_e078vun8/main.py", line 27, in <module>
    main()
  File "/tmp/sbx_e078vun8/main.py", line 22, in main
    print(int(cost.Value()))
              ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


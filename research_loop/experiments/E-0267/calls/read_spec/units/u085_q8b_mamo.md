# q8b mamo mamo_easy-92 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 200 | CHEAP answer 200.0 | SPEC answer None (status re) | THINK right: True

## Problem
A supply chain manager needs to decide the quantity of two products, $X$ and $Y$, to produce. Each unit of product $X$ has a production cost of $\$10$, while each unit of product $Y$ costs $\$15$. To meet customer demand, the company must manufacture at least twice as many units of product X plus three times as many units of product Y totaling at least 40 units. Due to capacity constraints, they cannot produce more than a combined total of 100 units from five times the number of units for product X plus four times the number of units for product Y. Both quantities need to be whole numbers due to the nature of manufacturing process. Given these conditions, what is the minimum total cost in dollars for producing products $X$ and $Y$, rounded to the nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Objective: minimize cost = 10x + 15y
    cost = 10 * x + 15 * y
    solver.Minimize(cost)

    # Constraints
    # 1. At least twice as many units of X plus three times as many units of Y totaling at least 40
    constraint1 = solver.Constraint(40, solver.infinity())
    constraint1.SetCoefficient(x, 2)
    constraint1.SetCoefficient(y, 3)

    # 2. Combined total of 5x + 4y cannot exceed 100
    constraint2 = solver.Constraint(0, 100)
    constraint2.SetCoefficient(x, 5)
    constraint2.SetCoefficient(y, 4)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        min_cost = cost.solution_value()
        print(f"{int(round(min_cost))}")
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
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Objective: minimize cost
    cost = 10 * x + 15 * y
    solver.Minimize(cost)

    # Constraints
    solver.Add(2 * x + 3 * y >= 40)
    solver.Add(5 * x + 4 * y <= 100)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"{cost.Value():.0f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_mkbuohzv/main.py", line 29, in <module>
    main()
  File "/tmp/sbx_mkbuohzv/main.py", line 24, in main
    print(f"{cost.Value():.0f}")
             ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


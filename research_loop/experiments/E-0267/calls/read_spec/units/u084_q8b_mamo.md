# q8b mamo mamo_easy-81 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 44000 | CHEAP answer 44000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A construction company is planning to allocate resources between two projects, X and Y. The allocations must be whole numbers due to the nature of the resources. They have the following constraints:- The combined resource allocation for twice of project X and thrice of project Y must be at least 200 units, reflecting specific project requirements.- The allocation for four times project X plus project Y cannot exceed 300 units, ensuring balanced resource distribution.- Project X's resource allocation must not be less than that of Project Y.Additionally, there are specific bounds on resource allocation: Project X can receive a maximum of 100 units and Project Y can receive up to 80 units.\nEach unit allocated to projects X and Y incurs costs of \$500 and \$600 respectively. Calculate the minimum total cost required in dollars, rounded to the nearest dollar.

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
    x = solver.IntVar(0, 100, 'x')  # Project X allocation (0 to 100)
    y = solver.IntVar(0, 80, 'y')   # Project Y allocation (0 to 80)

    # Objective: minimize cost = 500x + 600y
    cost = 500 * x + 600 * y
    solver.Minimize(cost)

    # Constraints
    # 1. 2x + 3y >= 200
    solver.Add(2 * x + 3 * y >= 200)

    # 2. 4x + y <= 300
    solver.Add(4 * x + y <= 300)

    # 3. x >= y
    solver.Add(x >= y)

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
    x = solver.IntVar(0, 100, 'x')
    y = solver.IntVar(0, 80, 'y')

    # Objective: minimize cost
    cost = 500 * x + 600 * y
    solver.Minimize(cost)

    # Constraints
    solver.Add(2 * x + 3 * y >= 200)
    solver.Add(4 * x + y <= 300)
    solver.Add(x >= y)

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
  File "/tmp/sbx_g7fivwqq/main.py", line 28, in <module>
    main()
  File "/tmp/sbx_g7fivwqq/main.py", line 23, in main
    print(int(cost.Value()))
              ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


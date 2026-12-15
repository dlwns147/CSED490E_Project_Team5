# q8b mamo mamo_easy-517 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation manager is in charge of allocating resources to three different routes, X, Y, and Z. The total resource allocation across all three routes cannot exceed 1000 units due to budget constraints. To maintain service quality, the allocation for twice the route X minus that for route Y must be at least 200 units. Furthermore, the difference in resources between route Y and Z must not exceed 50 units to ensure a balanced distribution.\n\nThe cost associated with each unit of resource varies for each route: it's $10$ for route X, $20$ for route Y and $30$ for route Z. The objective of the manager is to minimize the total cost while meeting these constraints.\n\nGiven that the resource allocations are whole numbers due to operational requirements and considering specific bounds on resource allocation for each project:\nWhat is the minimum total cost in dollars required under this scenario? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables for resource allocations
    x = solver.IntVar(0, 1000, 'x')  # Route X allocation
    y = solver.IntVar(0, 1000, 'y')  # Route Y allocation
    z = solver.IntVar(0, 1000, 'z')  # Route Z allocation

    # Objective: minimize total cost
    # Cost per unit: $10 for X, $20 for Y, $30 for Z
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 20)
    objective.SetCoefficient(z, 30)
    objective.SetMinimization()

    # Constraints
    # 1. Total resource allocation <= 1000
    total_resource = solver.Constraint(0, 1000, 'total_resource')
    total_resource.SetCoefficient(x, 1)
    total_resource.SetCoefficient(y, 1)
    total_resource.SetCoefficient(z, 1)

    # 2. 2x - y >= 200
    constraint_2x_minus_y = solver.Constraint(200, solver.infinity(), '2x - y')
    constraint_2x_minus_y.SetCoefficient(x, 2)
    constraint_2x_minus_y.SetCoefficient(y, -1)

    # 3. |y - z| <= 50
    # This is equivalent to two constraints:
    # y - z <= 50 and z - y <= 50
    constraint_y_minus_z_upper = solver.Constraint(-solver.infinity(), 50, 'y - z <= 50')
    constraint_y_minus_z_upper.SetCoefficient(y, 1)
    constraint_y_minus_z_upper.SetCoefficient(z, -1)

    constraint_z_minus_y_upper = solver.Constraint(-solver.infinity(), 50, 'z - y <= 50')
    constraint_z_minus_y_upper.SetCoefficient(z, 1)
    constraint_z_minus_y_upper.SetCoefficient(y, -1)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_cost = objective.Value()
        print(round(total_cost))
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
    x = solver.IntVar(0, 1000, 'x')
    y = solver.IntVar(0, 1000, 'y')
    z = solver.IntVar(0, 1000, 'z')

    # Objective: minimize cost = 10x + 20y + 30z
    cost = 10 * x + 20 * y + 30 * z
    solver.Minimize(cost)

    # Constraints
    # 1. Total resource allocation cannot exceed 1000
    solver.Add(x + y + z <= 1000)

    # 2. 2x - y ≥ 200
    solver.Add(2 * x - y >= 200)

    # 3. |y - z| ≤ 50
    solver.Add(y - z <= 50)
    solver.Add(z - y <= 50)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Minimum total cost: ${int(cost.Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ent call last):
  File "/tmp/sbx_wuq52m2h/main.py", line 35, in <module>
    main()
  File "/tmp/sbx_wuq52m2h/main.py", line 30, in main
    print(f"Minimum total cost: ${int(cost.Value())}")
                                      ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


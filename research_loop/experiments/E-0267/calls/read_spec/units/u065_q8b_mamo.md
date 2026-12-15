# q8b mamo mamo_easy-300 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 11340 | CHEAP answer 11340.0 | SPEC answer None (status re) | THINK right: True

## Problem
An environmental agency is planning to allocate resources to three different projects: X, Y, and Z. These projects could involve pollution control, conservation efforts, and renewable energy initiatives, respectively. The objective is to minimize the total cost associated with these projects, with costs being \$50 for project X, \$60 for project Y and \$70 for project Z per unit of resource allocated.\n\nThe allocation must adhere to the following constraints due to budget limitations and strategic importance:\n- The combined resource allocation for twice the allocation for X plus thrice the allocation for Y and Z cannot be less than 500 units.\n- The sum of allocations for X, Y and four times the allocation for Z should not exceed 800 units.\n- The difference between allocations of X and Y added with that of Z should be at least 100 units.\n\nAlso note that each project has specific bounds on resource allocation: \n0 <= x <= 200,\n0 <= y <= 150,\n0 <= z <= 300\n\nGiven these conditions and aiming for whole numbers of resources due to practicalities (as resources can't be divided), what is the minimum total cost in dollars required given optimal allocation? Round your answer to the nearest dollar.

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
    x = solver.IntVar(0, 200, 'x')
    y = solver.IntVar(0, 150, 'y')
    z = solver.IntVar(0, 300, 'z')

    # Objective: minimize total cost: 50x + 60y + 70z
    objective = solver.Objective()
    objective.SetCoefficient(x, 50)
    objective.SetCoefficient(y, 60)
    objective.SetCoefficient(z, 70)
    objective.SetMinimization()

    # Constraints
    # 1. 2x + 3y + 3z >= 500
    constraint1 = solver.Constraint(500, solver.Infinity())
    constraint1.SetCoefficient(x, 2)
    constraint1.SetCoefficient(y, 3)
    constraint1.SetCoefficient(z, 3)

    # 2. x + y + 4z <= 800
    constraint2 = solver.Constraint(0, 800)
    constraint2.SetCoefficient(x, 1)
    constraint2.SetCoefficient(y, 1)
    constraint2.SetCoefficient(z, 4)

    # 3. (x - y) + z >= 100
    constraint3 = solver.Constraint(100, solver.Infinity())
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)
    constraint3.SetCoefficient(z, 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        total_cost = 50 * x.solution_value() + 60 * y.solution_value() + 70 * z.solution_value()
        print(int(round(total_cost)))

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.IntVar(0, 200, 'x')
    y = solver.IntVar(0, 150, 'y')
    z = solver.IntVar(0, 300, 'z')

    # Objective: minimize cost
    cost = 50 * x + 60 * y + 70 * z
    solver.Minimize(cost)

    # Constraints
    # 2x + 3y + 3z >= 500
    solver.Add(2 * x + 3 * y + 3 * z >= 500)

    # x + y + 4z <= 800
    solver.Add(x + y + 4 * z <= 800)

    # x - y + z >= 100
    solver.Add(x - y + z >= 100)

    # Solve the problem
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
  File "/tmp/sbx_9kb1i42l/main.py", line 39, in <module>
    main()
  File "/tmp/sbx_9kb1i42l/main.py", line 34, in main
    print(f"Minimum total cost: ${int(cost.Value())}")
                                      ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


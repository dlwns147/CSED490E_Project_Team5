# q8b mamo mamo_easy-230 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 25000 | CHEAP answer 25000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A telecommunications company is planning to allocate resources to three different projects: X, Y, and Z. These projects could involve upgrading network infrastructure, expanding service coverage, and implementing new technologies respectively. The objective is to minimize the total cost associated with these projects, with costs being \$10 per unit for project X, \$20 per unit for project Y, and \$30 per unit for project Z.\n\nThe allocation must adhere to the following constraints due to budget limitations:\n- The combined resource allocation for all three projects cannot exceed 10000 units.\n- The sum of twice the allocation for project X plus thrice the allocation for project Y and the allocation for project Z must be at least 5000 units in order to meet specific requirements.\n- For balanced resource distribution, the difference between allocations of projects X and Y plus the allocation of project Z should not exceed 3000 units.\n\nGiven that all allocations must be whole numbers due to indivisible nature of resources:\nWhat is the minimum total cost in dollars (rounded to nearest dollar) that can be achieved by optimally allocating resources across these three projects?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables for the allocations (must be integers)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')
    z = solver.IntVar(0, solver.infinity(), 'z')

    # Objective: minimize total cost (10x + 20y + 30z)
    objective = solver.Objective()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 20)
    objective.SetCoefficient(z, 30)
    objective.SetMinimization()

    # Constraints
    # 1. Total allocation cannot exceed 10000 units
    constraint1 = solver.Constraint(0, 10000, 'total_allocation')
    constraint1.SetCoefficient(x, 1)
    constraint1.SetCoefficient(y, 1)
    constraint1.SetCoefficient(z, 1)

    # 2. 2x + 3y + z >= 5000
    constraint2 = solver.Constraint(5000, solver.infinity(), 'constraint_2')
    constraint2.SetCoefficient(x, 2)
    constraint2.SetCoefficient(y, 3)
    constraint2.SetCoefficient(z, 1)

    # 3. |x - y| + z <= 3000
    # We split this into two inequalities: (x - y) + z <= 3000 and (y - x) + z <= 3000
    constraint3a = solver.Constraint(-solver.infinity(), 3000, 'constraint_3a')
    constraint3a.SetCoefficient(x, 1)
    constraint3a.SetCoefficient(y, -1)
    constraint3a.SetCoefficient(z, 1)

    constraint3b = solver.Constraint(-solver.infinity(), 3000, 'constraint_3b')
    constraint3b.SetCoefficient(x, -1)
    constraint3b.SetCoefficient(y, 1)
    constraint3b.SetCoefficient(z, 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == pywraplp.Solver.OPTIMAL:
        total_cost = objective.Value()
        print(int(round(total_cost)))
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
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, 10000, 'x')
    y = solver.IntVar(0, 10000, 'y')
    z = solver.IntVar(0, 10000, 'z')

    # Objective: minimize cost
    cost = 10 * x + 20 * y + 30 * z
    solver.Minimize(cost)

    # Constraints
    solver.Add(x + y + z <= 10000)
    solver.Add(2 * x + 3 * y + z >= 5000)
    solver.Add(solver.Abs(x - y) + z <= 3000)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        total_cost = cost.solution_value()
        print(round(total_cost))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_hif3k09_/main.py", line 31, in <module>
    main()
  File "/tmp/sbx_hif3k09_/main.py", line 19, in main
    solver.Add(solver.Abs(x - y) + z <= 3000)
               ^^^^^^^^^^
AttributeError: 'Solver' object has no attribute 'Abs'


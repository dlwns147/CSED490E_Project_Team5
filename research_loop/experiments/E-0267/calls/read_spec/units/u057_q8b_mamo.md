# q8b mamo mamo_easy-118 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A tourism manager is planning to allocate resources for two tour packages: X and Y. Each package needs a certain number of buses and guides, which are the main resources in this context. The total resource constraints are such that twice the resources for package X plus thrice the resources for package Y cannot exceed 50 units. To meet a minimum threshold of services offered, at least 10 units of combined resources should be allocated to both packages together. Additionally, due to logistical constraints, the difference in resources between package X and package Y must not exceed 20 units.\n\nThe cost associated with each unit of resource is $100$ for package $X$ and $200$ for package $Y$. Given these conditions, if we consider the indivisibility of buses and guides (i.e., they can't be split into fractions), hence both X and Y must be integers:\n\nWhat is the minimum total cost required to allocate resources optimally among the two tour packages? Please provide your answer rounded to the nearest dollar.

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
    x = solver.IntVar(0, solver.infinity(), 'x')  # Resources for package X
    y = solver.IntVar(0, solver.infinity(), 'y')  # Resources for package Y

    # Objective: minimize cost = 100x + 200y
    objective = solver.Objective()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 200)
    objective.SetMinimization()

    # Constraints
    # 1. 2x + 3y <= 50
    constraint1 = solver.Constraint(-solver.infinity(), 50, 'constraint1')
    constraint1.SetCoefficient(x, 2)
    constraint1.SetCoefficient(y, 3)

    # 2. x + y >= 10
    constraint2 = solver.Constraint(10, solver.infinity(), 'constraint2')
    constraint2.SetCoefficient(x, 1)
    constraint2.SetCoefficient(y, 1)

    # 3. |x - y| <= 20
    # This is equivalent to x - y <= 20 and y - x <= 20
    constraint3 = solver.Constraint(-solver.infinity(), 20, 'constraint3')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    constraint4 = solver.Constraint(-solver.infinity(), 20, 'constraint4')
    constraint4.SetCoefficient(y, 1)
    constraint4.SetCoefficient(x, -1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Get the optimal values
    optimal_x = x.solution_value()
    optimal_y = y.solution_value()
    total_cost = 100 * optimal_x + 200 * optimal_y

    print(round(total_cost))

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
    cost = 100 * x + 200 * y
    solver.Minimize(cost)

    # Constraints
    # 2x + 3y <= 50
    solver.Add(2 * x + 3 * y <= 50)

    # x + y >= 10
    solver.Add(x + y >= 10)

    # |x - y| <= 20
    solver.Add(x - y <= 20)
    solver.Add(y - x <= 20)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Optimal objective value: ${int(cost.Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ast):
  File "/tmp/sbx_lysthvx1/main.py", line 34, in <module>
    main()
  File "/tmp/sbx_lysthvx1/main.py", line 29, in main
    print(f"Optimal objective value: ${int(cost.Value())}")
                                           ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


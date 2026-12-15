# q4b mamo mamo_easy-118 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: False

## Problem
A tourism manager is planning to allocate resources for two tour packages: X and Y. Each package needs a certain number of buses and guides, which are the main resources in this context. The total resource constraints are such that twice the resources for package X plus thrice the resources for package Y cannot exceed 50 units. To meet a minimum threshold of services offered, at least 10 units of combined resources should be allocated to both packages together. Additionally, due to logistical constraints, the difference in resources between package X and package Y must not exceed 20 units.\n\nThe cost associated with each unit of resource is $100$ for package $X$ and $200$ for package $Y$. Given these conditions, if we consider the indivisibility of buses and guides (i.e., they can't be split into fractions), hence both X and Y must be integers:\n\nWhat is the minimum total cost required to allocate resources optimally among the two tour packages? Please provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.NumVar(0, solver.infinity(), "X")
    y = solver.NumVar(0, solver.infinity(), "Y")

    # Constraints
    # 1. 2*X + 3*Y <= 50
    solver.Add(2 * x + 3 * y <= 50)

    # 2. X + Y >= 10
    solver.Add(x + y >= 10)

    # 3. |X - Y| <= 20
    solver.Add(x - y <= 20)
    solver.Add(y - x <= 20)

    # Objective: minimize cost = 100*X + 200*Y
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 200)

    # Solve
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 100 * x.solution_value() + 200 * y.solution_value()
        print(f"{int(total_cost + 0.5)}")  # Round to nearest dollar
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ x $: Number of resource units allocated to package X (integer, $ x \geq 0 $)
  - $ y $: Number of resource units allocated to package Y (integer, $ y \geq 0 $)

- **Objective and direction:**
  - Minimize total cost: $ 100x + 200y $
  - Direction: Minimize

- **Constraints:**
  - $ 2x + 3y \leq 50 $ (resource constraint)
  - $ x + y \geq 10 $ (minimum combined resources constraint)
  - $ |x - y| \leq 20 $ (logistical constraint)
  - $ x, y \in \mathbb{Z}_{\geq 0} $ (indivisibility of resources)

- **Reported value:**
  - Minimum total cost (in dollars)

---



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
    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 200)
    objective.SetObjectiveCoefficient(x, 100)
    objective.SetObjectiveCoefficient(y, 200)

    # Constraint 1: 2x + 3y <= 50
    constraint1 = solver.Constraint(0, 50)
    constraint1.SetCoefficient(x, 2)
    constraint1.SetCoefficient(y, 3)

    # Constraint 2: x + y >= 10
    constraint2 = solver.Constraint(10, solver.infinity())
    constraint2.SetCoefficient(x, 1)
    constraint2.SetCoefficient(y, 1)

    # Constraint 3: |x - y| <= 20
    # This is split into two constraints: x - y <= 20 and y - x <= 20
    constraint3a = solver.Constraint(-solver.infinity(), 20)
    constraint3a.SetCoefficient(x, 1)
    constraint3a.SetCoefficient(y, -1)

    constraint3b = solver.Constraint(-solver.infinity(), 20)
    constraint3b.SetCoefficient(x, -1)
    constraint3b.SetCoefficient(y, 1)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 100 * x.solution_value() + 200 * y.solution_value()
        print(f"{int(round(total_cost))}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

cent call last):
  File "/tmp/sbx_omc14z45/main.py", line 52, in <module>
    main()
  File "/tmp/sbx_omc14z45/main.py", line 19, in main
    objective.SetObjectiveCoefficient(x, 100)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveCoefficient'


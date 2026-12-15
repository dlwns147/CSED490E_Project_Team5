# q4b mamo mamo_easy-640 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 2100 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: False

## Problem
An environmental management agency is planning to allocate resources across four projects: $X1$, $X2$, $X3$ and $X4$. These projects could represent different environmental initiatives such as reforestation, pollution control, wildlife conservation, and sustainable infrastructure development. Each project requires a certain amount of funding with costs being 2, 3, 4 and 5 units for $X1$, $X2$, $X3$ and $X4$ respectively.\n\nThe allocation must adhere to the following conditions due to budgetary constraints and specific project requirements:\n- The difference between twice the allocation for project X2 and the allocations for projects X1 and X3 added to the allocation for project X4 must be at least 1000 units.\n- The combined allocation for projects X1 and X3 cannot exceed half of that allocated to project X2 plus 70% of that allocated to project X4 by more than 500 units.\n- The sum of 80% of the allocation for project X1, all of that for project X3 but subtracting from it about 90% of that allocated to project X2 should not exceed 1500 units.\n- The total resource distribution across all four projects should be no less than 200 units.\n- Additionally, the difference between about three-fifths of the resources given to Project x2 from those given to Projects x1 and x3 cannot exceed 300 units.\n\nAll allocations are made in whole numbers due to accounting procedures. Moreover, each individual initiative has its specific bounds on resource allocation: \nThe resources assigned to initiatives $X1$, $X2$, $X3$ &amp; &amp; shall not be less than \$100,\$50,\$20 &amp; \$40 respectively while their maximum limits have been set at \$800,\$600,\$400 &amp; \$200 respectively.\n\nGiven these conditions and the objective function, what is the minimum total cost for the agency, given the optimal allocation of resources to the four projects within their specified bounds? Please provide your answer rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No best solution")
        return

    # Variables
    x1 = solver.NumVar(100, 800, "x1")
    x2 = solver.NumVar(50, 600, "x2")
    x3 = solver.NumVar(20, 400, "x3")
    x4 = solver.NumVar(40, 200, "x4")

    # Objective: minimize total cost (costs are 2, 3, 4, 5 units for x1, x2, x3, x4)
    solver.Minimize(solver.Sum([2 * x1, 3 * x2, 4 * x3, 5 * x4]))

    # Constraint 1: 2x2 - x1 - x3 + x4 >= 1000
    solver.Add(2 * x2 - x1 - x3 + x4 >= 1000)

    # Constraint 2: x1 + x3 <= 0.5*x2 + 0.7*x4 - 500
    solver.Add(x1 + x3 <= 0.5 * x2 + 0.7 * x4 - 500)

    # Constraint 3: 0.8*x1 + x3 - 0.9*x2 <= 1500
    solver.Add(0.8 * x1 + x3 - 0.9 * x2 <= 1500)

    # Constraint 4: x1 + x2 + x3 + x4 >= 200
    solver.Add(x1 + x2 + x3 + x4 >= 200)

    # Constraint 5: 0.6*x2 - (x1 + x3) <= 300
    solver.Add(0.6 * x2 - (x1 + x3) <= 300)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 2 * x1.solution_value() + 3 * x2.solution_value() + 4 * x3.solution_value() + 5 * x4.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Compact Formulation

**Variables and domains:**
- $ X1 \in [100, 800] $ (units)
- $ X2 \in [50, 600] $ (units)
- $ X3 \in [20, 400] $ (units)
- $ X4 \in [40, 200] $ (units)

**Objective and direction:**
- Minimize total cost: $ 2X1 + 3X2 + 4X3 + 5X4 $
- Direction: Minimize

**Constraints:**
1. $ 2X2 - X1 - X3 + X4 \geq 1000 $
2. $ X1 + X3 \leq 0.5X2 + 0.7X4 + 500 $
3. $ 0.8X1 + X3 - 0.9X2 \leq 1500 $
4. $ X1 + X2 + X3 + X4 \geq 200 $
5. $ 0.6X2 - (X1 + X3) \leq 300 $

**Reported value:**
- Minimum total cost (in units)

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

    # Define variables
    X1 = solver.NumVar(100, 800, 'X1')
    X2 = solver.NumVar(50, 600, 'X2')
    X3 = solver.NumVar(20, 400, 'X3')
    X4 = solver.NumVar(40, 200, 'X4')

    # Objective: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(X1, 2)
    objective.SetCoefficient(X2, 3)
    objective.SetCoefficient(X3, 4)
    objective.SetCoefficient(X4, 5)
    objective.SetObjectiveValue(0)

    # Constraint 1: 2X2 - X1 - X3 + X4 >= 1000
    constraint1 = solver.Constraint(1000, solver.infinity())
    constraint1.SetCoefficient(X1, -1)
    constraint1.SetCoefficient(X2, 2)
    constraint1.SetCoefficient(X3, -1)
    constraint1.SetCoefficient(X4, 1)

    # Constraint 2: X1 + X3 <= 0.5X2 + 0.7X4 + 500
    constraint2 = solver.Constraint(-solver.infinity(), 500)
    constraint2.SetCoefficient(X1, 1)
    constraint2.SetCoefficient(X2, -0.5)
    constraint2.SetCoefficient(X3, 1)
    constraint2.SetCoefficient(X4, 0.7)

    # Constraint 3: 0.8X1 + X3 - 0.9X2 <= 1500
    constraint3 = solver.Constraint(-solver.infinity(), 1500)
    constraint3.SetCoefficient(X1, 0.8)
    constraint3.SetCoefficient(X2, -0.9)
    constraint3.SetCoefficient(X3, 1)
    constraint3.SetCoefficient(X4, 0)

    # Constraint 4: X1 + X2 + X3 + X4 >= 200
    constraint4 = solver.Constraint(200, solver.infinity())
    constraint4.SetCoefficient(X1, 1)
    constraint4.SetCoefficient(X2, 1)
    constraint4.SetCoefficient(X3, 1)
    constraint4.SetCoefficient(X4, 1)

    # Constraint 5: 0.6X2 - (X1 + X3) <= 300
    constraint5 = solver.Constraint(-solver.infinity(), 300)
    constraint5.SetCoefficient(X1, -1)
    constraint5.SetCoefficient(X2, 0.6)
    constraint5.SetCoefficient(X3, -1)
    constraint5.SetCoefficient(X4, 0)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 2 * X1.solution_value() + 3 * X2.solution_value() + 4 * X3.solution_value() + 5 * X4.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_t74472cw/main.py", line 70, in <module>
    main()
  File "/tmp/sbx_t74472cw/main.py", line 23, in main
    objective.SetObjectiveValue(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'


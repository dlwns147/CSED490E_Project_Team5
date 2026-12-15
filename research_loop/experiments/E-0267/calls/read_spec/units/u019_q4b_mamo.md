# q4b mamo mamo_easy-396 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: True

## Problem
An environmental agency is planning to allocate resources to four different projects: x1, x2, x3, and x4. These projects could involve pollution control, habitat restoration, climate change research, and public education respectively. The objective is to minimize the total cost associated with these projects, with costs being 2, 3, 4 and 5 units for each unit of resource allocated to x1, x2, x3 and x4 respectively.\n\nThe allocation must adhere to the following constraints due to budget limitations and strategic considerations:\n- The combined resource allocation for projects x1 and x2 cannot exceed 1000 units.\n- The sum of twice the allocation for project x3 and the allocation for project x4 must be at least 500 units.\n- The combined resource allocation for project x1 and thrice the allocation for project x4 cannot exceed 1200 units.\n- The difference between the resource allocations for projects x2 and twice that of project X3 should not exceed 300 units.\n\nGiven these conditions and considering that all allocations must be whole numbers due to indivisibility of certain resources involved in each project: What is the minimum total cost (in arbitrary monetary unit) required by this agency under an optimal allocation plan? Provide your answer rounded off to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver("SCIP")
    if not solver:
        print("No Best Solution")
        return

    # Decision variables
    x1 = solver.NumVar(0, solver.infinity(), "x1")
    x2 = solver.NumVar(0, solver.infinity(), "x2")
    x3 = solver.NumVar(0, solver.infinity(), "x3")
    x4 = solver.NumVar(0, solver.infinity(), "x4")

    # Objective function: minimize total cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, 2)
    objective.SetCoefficient(x2, 3)
    objective.SetCoefficient(x3, 4)
    objective.SetCoefficient(x4, 5)
    objective.SetMinimization()

    # Constraints
    # 1. x1 + x2 <= 1000
    constraint1 = solver.Constraint(0, 1000)
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)

    # 2. 2*x3 + x4 >= 500
    constraint2 = solver.Constraint(500, solver.infinity())
    constraint2.SetCoefficient(x3, 2)
    constraint2.SetCoefficient(x4, 1)

    # 3. x1 + 3*x4 <= 1200
    constraint3 = solver.Constraint(0, 1200)
    constraint3.SetCoefficient(x1, 1)
    constraint3.SetCoefficient(x4, 3)

    # 4. x2 - 2*x3 <= 300
    constraint4 = solver.Constraint(-solver.infinity(), 300)
    constraint4.SetCoefficient(x2, 1)
    constraint4.SetCoefficient(x3, -2)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = objective.Value()
        # Round to nearest whole number
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Problem Formulation

**Variables and Domains:**
- $ x_1 $: Resource allocated to project x1 (integer, ≥ 0)
- $ x_2 $: Resource allocated to project x2 (integer, ≥ 0)
- $ x_3 $: Resource allocated to project x3 (integer, ≥ 0)
- $ x_4 $: Resource allocated to project x4 (integer, ≥ 0)

**Objective and Direction:**
- Minimize total cost: $ 2x_1 + 3x_2 + 4x_3 + 5x_4 $
- Direction: Minimize

**Constraints:**
1. $ x_1 + x_2 \leq 1000 $
2. $ 2x_3 + x_4 \geq 500 $
3. $ x_1 + 3x_4 \leq 1200 $
4. $ x_2 - 2x_3 \leq 300 $

**Reported Value:**
- Minimum total cost (in arbitrary monetary units)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Create variables
    x1 = solver.NumVar(0, solver.infinity(), 'x1')
    x2 = solver.NumVar(0, solver.infinity(), 'x2')
    x3 = solver.NumVar(0, solver.infinity(), 'x3')
    x4 = solver.NumVar(0, solver.infinity(), 'x4')

    # Objective: minimize 2x1 + 3x2 + 4x3 + 5x4
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, 2)
    objective.SetCoefficient(x2, 3)
    objective.SetCoefficient(x3, 4)
    objective.SetCoefficient(x4, 5)
    objective.SetObjectiveExpression()

    # Constraint 1: x1 + x2 <= 1000
    constraint1 = solver.Constraint(0, 1000)
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)

    # Constraint 2: 2x3 + x4 >= 500
    constraint2 = solver.Constraint(500, solver.infinity())
    constraint2.SetCoefficient(x3, 2)
    constraint2.SetCoefficient(x4, 1)

    # Constraint 3: x1 + 3x4 <= 1200
    constraint3 = solver.Constraint(0, 1200)
    constraint3.SetCoefficient(x1, 1)
    constraint3.SetCoefficient(x4, 3)

    # Constraint 4: x2 - 2x3 <= 300
    constraint4 = solver.Constraint(0, 300)
    constraint4.SetCoefficient(x2, 1)
    constraint4.SetCoefficient(x3, -2)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        total_cost = 2 * x1.solution_value() + 3 * x2.solution_value() + 4 * x3.solution_value() + 5 * x4.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

 (most recent call last):
  File "/tmp/sbx_c9_wd3hh/main.py", line 55, in <module>
    main()
  File "/tmp/sbx_c9_wd3hh/main.py", line 23, in main
    objective.SetObjectiveExpression()
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveExpression'


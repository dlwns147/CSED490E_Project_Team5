# q8b mamo mamo_easy-396 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 1000 | CHEAP answer 1600.0 | SPEC answer 1600.0 (status ok) | THINK right: False

## Problem
An environmental agency is planning to allocate resources to four different projects: x1, x2, x3, and x4. These projects could involve pollution control, habitat restoration, climate change research, and public education respectively. The objective is to minimize the total cost associated with these projects, with costs being 2, 3, 4 and 5 units for each unit of resource allocated to x1, x2, x3 and x4 respectively.\n\nThe allocation must adhere to the following constraints due to budget limitations and strategic considerations:\n- The combined resource allocation for projects x1 and x2 cannot exceed 1000 units.\n- The sum of twice the allocation for project x3 and the allocation for project x4 must be at least 500 units.\n- The combined resource allocation for project x1 and thrice the allocation for project x4 cannot exceed 1200 units.\n- The difference between the resource allocations for projects x2 and twice that of project X3 should not exceed 300 units.\n\nGiven these conditions and considering that all allocations must be whole numbers due to indivisibility of certain resources involved in each project: What is the minimum total cost (in arbitrary monetary unit) required by this agency under an optimal allocation plan? Provide your answer rounded off to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define decision variables
    x1 = solver.IntVar(0, solver.infinity(), 'x1')
    x2 = solver.IntVar(0, solver.infinity(), 'x2')
    x3 = solver.IntVar(0, solver.infinity(), 'x3')
    x4 = solver.IntVar(0, solver.infinity(), 'x4')

    # Objective: minimize total cost
    # Costs: 2, 3, 4, 5 per unit for x1, x2, x3, x4 respectively
    objective = solver.Objective()
    objective.SetCoefficient(x1, 2)
    objective.SetCoefficient(x2, 3)
    objective.SetCoefficient(x3, 4)
    objective.SetCoefficient(x4, 5)
    objective.SetMinimization()

    # Constraints
    # 1. x1 + x2 <= 1000
    constraint1 = solver.Constraint(-solver.infinity(), 1000, 'c1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)

    # 2. 2*x3 + x4 >= 500
    constraint2 = solver.Constraint(500, solver.infinity(), 'c2')
    constraint2.SetCoefficient(x3, 2)
    constraint2.SetCoefficient(x4, 1)

    # 3. x1 + 3*x4 <= 1200
    constraint3 = solver.Constraint(-solver.infinity(), 1200, 'c3')
    constraint3.SetCoefficient(x1, 1)
    constraint3.SetCoefficient(x4, 3)

    # 4. |x2 - 2*x3| <= 300
    # This is equivalent to: -300 <= x2 - 2*x3 <= 300
    constraint4_upper = solver.Constraint(-solver.infinity(), 300, 'c4_upper')
    constraint4_upper.SetCoefficient(x2, 1)
    constraint4_upper.SetCoefficient(x3, -2)

    constraint4_lower = solver.Constraint(-300, solver.infinity(), 'c4_lower')
    constraint4_lower.SetCoefficient(x2, 1)
    constraint4_lower.SetCoefficient(x3, -2)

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
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x1 = solver.IntVar(0, solver.infinity(), 'x1')
    x2 = solver.IntVar(0, solver.infinity(), 'x2')
    x3 = solver.IntVar(0, solver.infinity(), 'x3')
    x4 = solver.IntVar(0, solver.infinity(), 'x4')

    # Objective: minimize cost
    cost = 2 * x1 + 3 * x2 + 4 * x3 + 5 * x4
    solver.Minimize(cost)

    # Constraints
    solver.Add(x1 + x2 <= 1000)
    solver.Add(2 * x3 + x4 >= 500)
    solver.Add(x1 + 3 * x4 <= 1200)
    solver.Add(x2 - 2 * x3 <= 300)
    solver.Add(2 * x3 - x2 <= 300)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        min_cost = cost.solution_value()
        print(round(min_cost))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
1600



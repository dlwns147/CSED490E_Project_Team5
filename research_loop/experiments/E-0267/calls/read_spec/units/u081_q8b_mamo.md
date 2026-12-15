# q8b mamo mamo_easy-634 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 32500 | CHEAP answer 32500.0 | SPEC answer None (status ok) | THINK right: False

## Problem
A tourism agency is planning to allocate its resources among four different destinations: x1, x2, x3, and x4. These destinations could represent different countries or cities that the agency plans to promote. The cost associated with promoting each destination differs, being 200 units for x1, 150 units for x2, 100 units for x3, and 50 units for x4.\n\nThe allocation must adhere to the following constraints due to budget limitations and strategic considerations:\n- The combined resource allocation for destinations x1 and x2 cannot exceed 300 units.\n- Similarly, the combined resource allocation for destinations x3 and x4 cannot exceed 200 units.\n- To ensure a minimum level of promotion across all regions represented by the destinations, at least 150 units of resources should be allocated collectively to destinations x1 and x3.\n- Likewise, at least 150 units of resources should be allocated collectively to destinations x2 and x4.\n\nGiven these constraints along with the requirement that allocations must be whole numbers due to the indivisible nature of resources being used (e.g., advertising slots), what is the minimum total cost in promoting all four travel destinations within their respective bounds? Provide your answer rounded off to the nearest unit.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP as the underlying solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables for the allocation to each destination
    x1 = solver.IntVar(0, solver.infinity(), 'x1')
    x2 = solver.IntVar(0, solver.infinity(), 'x2')
    x3 = solver.IntVar(0, solver.infinity(), 'x3')
    x4 = solver.IntVar(0, solver.infinity(), 'x4')

    # Objective: minimize total cost
    # Cost per unit: x1=200, x2=150, x3=100, x4=50
    objective = solver.Objective()
    objective.SetCoefficient(x1, 200)
    objective.SetCoefficient(x2, 150)
    objective.SetCoefficient(x3, 100)
    objective.SetCoefficient(x4, 50)
    objective.SetMinimization()

    # Constraints
    # 1. x1 + x2 <= 300
    constraint1 = solver.Constraint(0, 300, 'c1')
    constraint1.SetCoefficient(x1, 1)
    constraint1.SetCoefficient(x2, 1)

    # 2. x3 + x4 <= 200
    constraint2 = solver.Constraint(0, 200, 'c2')
    constraint2.SetCoefficient(x3, 1)
    constraint2.SetCoefficient(x4, 1)

    # 3. x1 + x3 >= 150
    constraint3 = solver.Constraint(150, solver.infinity(), 'c3')
    constraint3.SetCoefficient(x1, 1)
    constraint3.SetCoefficient(x3, 1)

    # 4. x2 + x4 >= 150
    constraint4 = solver.Constraint(150, solver.infinity(), 'c4')
    constraint4.SetCoefficient(x2, 1)
    constraint4.SetCoefficient(x4, 1)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_cost = objective.Value()
        print(f"{total_cost:.0f}")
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

    # Define variables
    x1 = solver.IntVar(0, solver.infinity(), 'x1')
    x2 = solver.IntVar(0, solver.infinity(), 'x2')
    x3 = solver.IntVar(0, solver.infinity(), 'x3')
    x4 = solver.IntVar(0, solver.infinity(), 'x4')

    # Objective: Minimize cost
    cost = 200 * x1 + 150 * x2 + 100 * x3 + 50 * x4
    solver.Minimize(cost)

    # Constraints
    solver.Add(x1 + x2 <= 300)
    solver.Add(x3 + x4 <= 200)
    solver.Add(x1 + x3 >= 150)
    solver.Add(x2 + x4 >= 150)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f'Optimal objective value: {cost.solution_value():.0f}')
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
Optimal objective value: 32500



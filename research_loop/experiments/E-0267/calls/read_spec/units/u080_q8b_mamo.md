# q8b mamo mamo_easy-603 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 22100 | CHEAP answer 13600.0 | SPEC answer 13600.0 (status ok) | THINK right: False

## Problem
A retail store manager is planning the allocation of monthly budget across four categories: Stock (inventory purchase), Rent, Wages (employee salaries), and Utilities. Each category has a different cost per unit, being 5 units for Stock, 4 units for Rent, 3 units for Wages, and 2 units for Utilities. The following constraints must be adhered to due to operational and financial requirements:\n\n- The difference between the allocation for Stock and Rent should be at least 1000 units.\n- The combined allocation for Wages and Utilities cannot exceed 5000 units.\n- The difference between the allocation for Stock and Wages should be at least 1500 units.\n- The sum of allocations for Rent and Utilities must exactly equal to 2000 units.\n\nIn addition to these constraints, each category has a minimum budget requirement that must be met: \n\n- Stock requires at least 1000 units,\n- Rent requires at least 500 units,\n- Wages require at least 1200 units,\n- Utilities require at least 300 units. \nThe manager aims to minimize the total monthly expenditure while meeting all the above constraints. Given that all allocations are made in whole numbers due to accounting requirements, calculate the minimum possible total monthly expenditure in unit currency rounded to the nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    stock = solver.IntVar(1000, solver.infinity(), 'Stock')
    rent = solver.IntVar(500, solver.infinity(), 'Rent')
    wages = solver.IntVar(1200, solver.infinity(), 'Wages')
    utilities = solver.IntVar(300, solver.infinity(), 'Utilities')

    # Objective: minimize total expenditure
    # Since the cost per unit is given, the objective is to minimize total cost
    # The total cost is: 5*stock + 4*rent + 3*wages + 2*utilities
    objective = solver.Objective()
    objective.SetCoefficient(stock, 5)
    objective.SetCoefficient(rent, 4)
    objective.SetCoefficient(wages, 3)
    objective.SetCoefficient(utilities, 2)
    objective.SetMinimization()

    # Add constraints

    # 1. The difference between the allocation for Stock and Rent should be at least 1000 units.
    constraint1 = solver.Constraint(-solver.infinity(), 1000, 'Constraint1')
    constraint1.SetCoefficient(stock, 1)
    constraint1.SetCoefficient(rent, -1)

    # 2. The combined allocation for Wages and Utilities cannot exceed 5000 units.
    constraint2 = solver.Constraint(0, 5000, 'Constraint2')
    constraint2.SetCoefficient(wages, 1)
    constraint2.SetCoefficient(utilities, 1)

    # 3. The difference between the allocation for Stock and Wages should be at least 1500 units.
    constraint3 = solver.Constraint(-solver.infinity(), 1500, 'Constraint3')
    constraint3.SetCoefficient(stock, 1)
    constraint3.SetCoefficient(wages, -1)

    # 4. The sum of allocations for Rent and Utilities must exactly equal to 2000 units.
    constraint4 = solver.Constraint(2000, 2000, 'Constraint4')
    constraint4.SetCoefficient(rent, 1)
    constraint4.SetCoefficient(utilities, 1)

    # Solve the problem
    status = solver.Solve()

    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        total_cost = 5 * stock.solution_value() + 4 * rent.solution_value() + 3 * wages.solution_value() + 2 * utilities.solution_value()
        print(int(round(total_cost)))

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
    S = solver.IntVar(1000, solver.infinity(), 'Stock')
    R = solver.IntVar(500, solver.infinity(), 'Rent')
    W = solver.IntVar(1200, solver.infinity(), 'Wages')
    U = solver.IntVar(300, solver.infinity(), 'Utilities')

    # Objective: minimize 5S + 4R + 3W + 2U
    objective = solver.Objective()
    objective.SetCoefficient(S, 5)
    objective.SetCoefficient(R, 4)
    objective.SetCoefficient(W, 3)
    objective.SetCoefficient(U, 2)
    objective.SetMinimization()

    # Constraints
    # 1. |S - R| ≥ 1000
    constraint1a = solver.Constraint(-solver.infinity(), 1000, 'S - R ≥ 1000')
    constraint1a.SetCoefficient(S, 1)
    constraint1a.SetCoefficient(R, -1)

    constraint1b = solver.Constraint(-1000, solver.infinity(), '|S - R| ≥ 1000')
    constraint1b.SetCoefficient(S, -1)
    constraint1b.SetCoefficient(R, 1)

    # 2. W + U ≤ 5000
    constraint2 = solver.Constraint(-solver.infinity(), 5000, 'W + U ≤ 5000')
    constraint2.SetCoefficient(W, 1)
    constraint2.SetCoefficient(U, 1)

    # 3. |S - W| ≥ 1500
    constraint3a = solver.Constraint(-solver.infinity(), 1500, 'S - W ≥ 1500')
    constraint3a.SetCoefficient(S, 1)
    constraint3a.SetCoefficient(W, -1)

    constraint3b = solver.Constraint(-1500, solver.infinity(), '|S - W| ≥ 1500')
    constraint3b.SetCoefficient(S, -1)
    constraint3b.SetCoefficient(W, 1)

    # 4. R + U = 2000
    constraint4 = solver.Constraint(2000, 2000, 'R + U = 2000')
    constraint4.SetCoefficient(R, 1)
    constraint4.SetCoefficient(U, 1)

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    total_expenditure = 5 * S.solution_value() + 4 * R.solution_value() + 3 * W.solution_value() + 2 * U.solution_value()
    print(round(total_expenditure))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
13600



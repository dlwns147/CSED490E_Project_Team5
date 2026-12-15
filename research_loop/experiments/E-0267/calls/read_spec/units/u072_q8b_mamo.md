# q8b mamo mamo_easy-475 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1000 | CHEAP answer 1000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A tourism manager is planning the allocation of resources between two types of tourist packages, X and Y. The total number of packages that can be offered is limited to 50 due to logistical constraints. To maintain a diverse offering, the combined number of package X and package Y should be at least 10. Additionally, to maintain balance in the offerings, the number of package X should not exceed twice the number of package Y by more than 20 packages.\n\nEach package X requires 100 units of resources and each package Y requires 150 units. Given these conditions, if all numbers are whole numbers due to indivisible nature of the packages, what is the minimum amount of resources required for this operation? Provide your answer in units rounded to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Decision variables
    x = solver.IntVar(0, 50, 'x')  # Number of package X
    y = solver.IntVar(0, 50, 'y')  # Number of package Y

    # Constraints
    # 1. Total number of packages is at most 50
    solver.Add(x + y <= 50)

    # 2. Combined number of packages is at least 10
    solver.Add(x + y >= 10)

    # 3. Number of package X should not exceed twice the number of package Y by more than 20
    solver.Add(x <= 2 * y + 20)

    # Objective function: minimize resource usage
    # Resources: 100 per X, 150 per Y
    objective = solver.Objective()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 150)
    objective.SetMinimization()

    # Solve the problem
    result_status = solver.Solve()

    # Check if the problem is feasible
    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Get the optimal solution
    min_resources = objective.Value()
    print(int(round(min_resources)))

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    x = solver.IntVar(0, 50, 'x')
    y = solver.IntVar(0, 50, 'y')

    # Objective: minimize 100x + 150y
    objective = solver.Objective()
    objective.SetCoefficient(x, 100)
    objective.SetCoefficient(y, 150)
    objective.SetMinimization()

    # Constraints
    # x + y <= 50
    solver.Constraint(x + y, solver.infinity()).SetBounds(0, 50)

    # x + y >= 10
    solver.Constraint(x + y, solver.infinity()).SetBounds(10, solver.infinity())

    # x - 2y <= 20
    solver.Constraint(x - 2 * y, solver.infinity()).SetBounds(-solver.infinity(), 20)

    # Solve
    result_status = solver.Solve()

    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        min_resources = 100 * x.solution_value() + 150 * y.solution_value()
        print(round(min_resources))

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ototypes are:
    operations_research::MPSolver::MakeRowConstraint(double,double)
    operations_research::MPSolver::MakeRowConstraint()
    operations_research::MPSolver::MakeRowConstraint(double,double,std::string const &)
    operations_research::MPSolver::MakeRowConstraint(std::string const &)



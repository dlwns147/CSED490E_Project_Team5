# q8b mamo mamo_easy-52 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1300 | CHEAP answer 1300.0 | SPEC answer None (status re) | THINK right: False

## Problem
A retail manager needs to decide how many units of two products, $X$ and $Y$, to order for the upcoming sales season. The unit cost for product $X$ is $\$2$ and for product $Y$ is $\$3$. The total number of units that can be ordered due to storage constraints is limited to 1000. To ensure a balanced inventory, at least 200 units of product $X$ and at least 300 units of product $Y$ must be ordered. Both $X$ and $Y$ are sold in integer quantities. What is the minimum total cost for ordering these products under these conditions? Please give your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP as the underlying solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Decision variables
    x = solver.IntVar(200, 1000, 'x')  # At least 200, at most 1000
    y = solver.IntVar(300, 1000, 'y')  # At least 300, at most 1000

    # Objective: minimize total cost
    cost_x = 2
    cost_y = 3
    objective = solver.Objective()
    objective.SetCoefficient(x, cost_x)
    objective.SetCoefficient(y, cost_y)
    objective.SetMinimization()

    # Constraint: total units ordered cannot exceed 1000
    solver.Add(x + y <= 1000)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_cost = objective.Value()
        print(f"{int(round(total_cost))}")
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
    x = solver.IntVar(200, 1000, 'x')
    y = solver.IntVar(300, 1000, 'y')

    # Objective: minimize 2x + 3y
    objective = solver.Objective()
    objective.SetCoefficient(x, 2)
    objective.SetCoefficient(y, 3)
    objective.SetMinimization()

    # Constraints
    solver.Constraint(x + y, solver.infinity()).SetName('storage')
    solver.Constraint(x, solver.infinity()).SetMin(200).SetName('min_x')
    solver.Constraint(y, solver.infinity()).SetMin(300).SetName('min_y')

    # Solve the problem
    result_status = solver.Solve()

    # Check if a solution exists
    if result_status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Print the optimal objective value
    print(f"{int(objective.Value())}")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ototypes are:
    operations_research::MPSolver::MakeRowConstraint(double,double)
    operations_research::MPSolver::MakeRowConstraint()
    operations_research::MPSolver::MakeRowConstraint(double,double,std::string const &)
    operations_research::MPSolver::MakeRowConstraint(std::string const &)



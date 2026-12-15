# q8b mamo mamo_easy-7 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 50000 | CHEAP answer 50000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A marketing manager is planning the distribution of resources between two different marketing strategies, X and Y. The total resources available for both strategies combined cannot exceed 5000 units due to budget constraints. To meet the company's reach and frequency objectives, the combined effort from these strategies must yield a minimum effectiveness score calculated as twice the resources allocated to strategy X plus thrice those allocated to strategy Y, with a minimum threshold of 10000 points. Each unit of resource in strategy X and Y has associated costs of 10 and 20 units respectively. The manager aims to minimize the total cost while meeting all these requirements (X,Y are integers). What is the minimum total cost in units, rounded to the nearest whole number?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    X = solver.IntVar(0, 5000, 'X')  # Resources allocated to strategy X
    Y = solver.IntVar(0, 5000, 'Y')  # Resources allocated to strategy Y

    # Objective: minimize total cost (10*X + 20*Y)
    cost = 10 * X + 20 * Y
    solver.Minimize(cost)

    # Constraints
    # 1. Total resources cannot exceed 5000
    solver.Add(X + Y <= 5000)

    # 2. Effectiveness score: 2*X + 3*Y >= 10000
    solver.Add(2 * X + 3 * Y >= 10000)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
        return

    # Get the optimal solution
    min_cost = cost.solution_value()
    print(f"{min_cost:.0f}")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the linear solver with SCIP
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
X = solver.IntVar(0, 5000, 'X')
Y = solver.IntVar(0, 5000, 'Y')

# Objective: minimize cost = 10*X + 20*Y
objective = solver.Objective()
objective.SetCoefficient(X, 10)
objective.SetCoefficient(Y, 20)
objective.SetMinimize()

# Constraints
# 1. Total resources cannot exceed 5000
constraint1 = solver.Constraint(-solver.infinity(), 5000)
constraint1.SetCoefficient(X, 1)
constraint1.SetCoefficient(Y, 1)

# 2. Minimum effectiveness score requirement
constraint2 = solver.Constraint(10000, solver.infinity())
constraint2.SetCoefficient(X, 2)
constraint2.SetCoefficient(Y, 3)

# Solve the problem
status = solver.Solve()

# Check for solution
if status == pywraplp.Solver.OPTIMAL:
    total_cost = objective.Value()
    print(int(round(total_cost)))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_a0dbtb6_/main.py", line 14, in <module>
    objective.SetMinimize()
    ^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetMinimize'


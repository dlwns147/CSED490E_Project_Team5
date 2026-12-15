# q8b optibench optibench-282 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 375.0 | CHEAP answer 375.0 | SPEC answer None (status re) | THINK right: True

## Problem
A milk tea shop owner would like to sell two different milk teas: black milk tea and matcha milk tea. Each contains both milk and honey. A bottle of black milk tea contains 600 grams of milk and 10 grams of honey, whereas a bottle of matcha milk tea contains 525 grams of milk and 5 grams of honey. The profit from each bottle of black milk tea sold is $7.5 and the profit from each bottle of matcha milk tea sold is $5. If his total production must not exceed his available stock of 30000 grams of milk and 500 grams of honey, how many bottles of each type of milk tea should be made to maximize profits?

## CHEAP code
```python
from cvxpy import Variable, Problem, Maximize, constraints, norm
import numpy as np

# Define the problem data
milk_black = 600
honey_black = 10
profit_black = 7.5

milk_matcha = 525
honey_matcha = 5
profit_matcha = 5

milk_stock = 30000
honey_stock = 500

# Define variables
x = Variable()  # number of black milk tea bottles
y = Variable()  # number of matcha milk tea bottles

# Objective: maximize profit
objective = Maximize(profit_black * x + profit_matcha * y)

# Constraints
constraints = [
    milk_black * x + milk_matcha * y <= milk_stock,
    honey_black * x + honey_matcha * y <= honey_stock,
    x >= 0,
    y >= 0
]

# Formulate and solve the problem
prob = Problem(objective, constraints)
result = prob.solve()

# Print the optimal objective value
if result == np.inf or result == -np.inf:
    print("No Best Solution")
else:
    print(f"{result:.2f}")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the linear solver with SCIP
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x = solver.IntVar(0, solver.infinity(), 'x')
y = solver.IntVar(0, solver.infinity(), 'y')

# Objective: maximize profit
profit = 7.5 * x + 5 * y
solver.Maximize(profit)

# Constraints
milk_constraint = solver.Constraint(0, 30000, 'milk')
milk_constraint.SetCoefficient(x, 600)
milk_constraint.SetCoefficient(y, 525)

honey_constraint = solver.Constraint(0, 500, 'honey')
honey_constraint.SetCoefficient(x, 10)
honey_constraint.SetCoefficient(y, 5)

# Solve the problem
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(f"Optimal profit: ${profit.Value():.2f}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_p1_y0g55/main.py", line 27, in <module>
    print(f"Optimal profit: ${profit.Value():.2f}")
                              ^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'


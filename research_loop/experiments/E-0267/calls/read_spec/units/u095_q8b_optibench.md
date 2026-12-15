# q8b optibench optibench-96 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 215000.0 | CHEAP answer 215000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A flooring company produces engineered hardwood and vinyl planks. Their sales forecasts show an expected demand of at least 20,000 square foot of hardwood and 10,000 square feet of vinyl planks each week. To satisfy a shipping contract, a total of at least 60,000 square feet of flooring much be shipped each week. Due to a labor shortage issue, no more than 50,000 square feet of hardwood and 30,000  square feet of vinyl  can be produced weekly. If a square foot of hardwood flooring yields a profit of $2.5 and a square foot of vinyl planks produces a $3 profit, how many of each type of flooring should be made weekly to maximize the company's profit?

## CHEAP code
```python
from cvxpy import *
import numpy as np

# Define variables
x = Variable()  # square feet of hardwood flooring
y = Variable()  # square feet of vinyl flooring

# Objective function: maximize profit
profit = 2.5 * x + 3 * y

# Constraints
constraints = [
    x >= 20000,                # Minimum demand for hardwood
    y >= 10000,                # Minimum demand for vinyl
    x + y >= 60000,            # Total shipment requirement
    x <= 50000,                # Maximum production of hardwood
    y <= 30000,                # Maximum production of vinyl
    x >= 0,                    # Non-negativity
    y >= 0
]

# Solve the problem
problem = Problem(Maximize(profit), constraints)
result = problem.solve()

# Output the result
if result == np.inf or result == -np.inf:
    print("No Best Solution")
else:
    print(result)

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
H = solver.IntVar(0, 50000, 'H')
V = solver.IntVar(0, 30000, 'V')

# Objective: Maximize profit
profit = 2.5 * H + 3 * V
solver.Maximize(profit)

# Constraints
solver.Add(H >= 20000)
solver.Add(V >= 10000)
solver.Add(H + V >= 60000)

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(f"{profit.value()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_ko2t33_n/main.py", line 23, in <module>
    print(f"{profit.value()}")
             ^^^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'value'


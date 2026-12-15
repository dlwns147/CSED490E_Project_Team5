# q4b optibench optibench-138 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 36.0 | CHEAP answer 35.99999999999999 | SPEC answer None (status re) | THINK right: False

## Problem
A bubble tea shop sells mango and lychee bubble tea. Each mango bubble tea requires 4 units of mango juice and 8 units of tea. Each lychee bubble tea requires 6 units of lychee juice and 6 units of tea. The shop has available 2000 units of mango juice and 3000 units of lychee juice. At least 40% of the bubble teas made must be lychee flavored. However, mango bubble tea sells better and thus the number of mango bubble teas made must be large than the number of lychee bubble teas made. How many of each bubble tea flavor should be made to minimize the total amount of tea needed?

## CHEAP code
```python
# Import necessary libraries
import numpy as np
from scipy.optimize import linprog

# Problem parameters
# Variables
# x: number of mango bubble teas
# y: number of lychee bubble teas

# Objective: minimize total tea used
# Tea used = 8x + 6y

# Constraints
# 1. Mango juice: 4x <= 2000
# 2. Lychee juice: 6y <= 3000
# 3. At least 40% lychee: y >= 0.4(x + y) => 0.6y >= 0.4x => 3y >= 2x
# 4. Mango must be more than lychee: x > y => x - y >= 1 (since x and y are integers, we use x - y >= 1)
# 5. Non-negativity: x >= 0, y >= 0

# Convert to standard form for linprog
# Objective: minimize 8x + 6y
# Constraints:
# -4x <= 0
# -6y <= 0
# -3y + 2x <= 0
# -x + y <= -1
# x >= 0
# y >= 0

# Coefficients for the objective function
c = [8, 6]

# Inequality constraints matrix (A_ub) and bounds (b_ub)
A_ub = [
    [-4, 0],         # 4x <= 2000
    [0, -6],         # 6y <= 3000
    [2, -3],         # 3y >= 2x => -3y + 2x <= 0
    [-1, 1]          # x > y => x - y >= 1 => -x + y <= -1
]
b_ub = [0, 0, 0, -1]

# Bounds for x and y
bounds = [(0, None), (0, None)]

# Solve the linear program
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

# Check for solution
if result.success:
    print(result.fun)
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**
- Let $ x $ be the number of mango bubble teas.
- Let $ y $ be the number of lychee bubble teas.

**Objective and direction:**
- Minimize total amount of tea used: $ 8x + 6y $
- Direction: Minimize

**Constraints:**
- Mango juice constraint: $ 4x \leq 2000 $
- Lychee juice constraint: $ 6y \leq 3000 $
- At least 40% lychee: $ y \geq 0.4(x + y) $ → $ y \geq 0.4x + 0.4y $ → $ 0.6y \geq 0.4x $ → $ 3y \geq 2x $
- Mango must be more than lychee: $ x > y $
- Non-negativity: $ x \geq 0, y \geq 0 $

**Reported value:**
- Minimum total tea used: $ 8x + 6y $



## SPEC code
```python
import ortools.linear_solver.pywraplp as pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Create variables
    x = solver.NumVar(0, 2000, 'x')  # mango bubble tea
    y = solver.NumVar(0, 3000, 'y')  # lychee bubble tea

    # Objective: minimize total tea used
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 8)
    objective.SetCoefficient(y, 6)
    objective.SetObjectiveExpression(objective)

    # Constraints
    # 4x <= 2000 (mango juice)
    solver.Add(4 * x <= 2000)

    # 6y <= 3000 (lychee juice)
    solver.Add(6 * y <= 3000)

    # 3y >= 2x (at least 40% lychee)
    solver.Add(3 * y >= 2 * x)

    # x > y (mango must be more than lychee)
    solver.Add(x > y)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_tea = 8 * x.solution_value() + 6 * y.solution_value()
        print(f"{total_tea:.2f}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

cent call last):
  File "/tmp/sbx_oh6xwzyt/main.py", line 41, in <module>
    main()
  File "/tmp/sbx_oh6xwzyt/main.py", line 16, in main
    objective.SetObjectiveExpression(objective)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveExpression'


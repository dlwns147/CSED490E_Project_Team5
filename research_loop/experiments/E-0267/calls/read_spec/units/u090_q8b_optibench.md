# q8b optibench optibench-288 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 0.0 | CHEAP answer 12.0 | SPEC answer 14.0 (status ok) | THINK right: False

## Problem
A candy company is making peach flavored candy and cherry flavored candy. Each pack of peach flavored candy requires 3 units of peach flavoring and 5 units of special syrup. Each pack of cherry flavored candy requires 5 units of cherry flavoring and 4 units of special syrup. The company has available 3000 units of peach flavoring and 4000 units of cherry flavoring. Peach candy is much more popular and thus the number of peach candy packs must be larger than the number of cherry candy packs. In addition, at least 30% of the pack must be cherry flavored. How many of each should be made to minimize the total amount of special syrup used?

## CHEAP code
```python
from scipy.optimize import linprog

# Define the problem parameters
# Objective: Minimize total special syrup used
# Peach candy uses 5 units of special syrup
# Cherry candy uses 4 units of special syrup
# So objective function coefficients are [5, 4]

# Constraints:
# 1. Peach flavoring: 3 * x1 <= 3000
# 2. Cherry flavoring: 5 * x2 <= 4000
# 3. Peach packs > Cherry packs: x1 - x2 >= 1 (since x1 > x2)
# 4. At least 30% of total packs must be cherry: x2 >= 0.3 * (x1 + x2)

# Let's use x1 = number of peach packs, x2 = number of cherry packs

# Convert the 4th constraint into standard form:
# x2 >= 0.3x1 + 0.3x2 => 0.7x2 - 0.3x1 >= 0 => -0.3x1 + 0.7x2 >= 0

# So the constraints are:
# 3x1 <= 3000
# 5x2 <= 4000
# x1 - x2 >= 1
# -0.3x1 + 0.7x2 >= 0

# Inequality form for linprog:
# A_ub * [x1, x2] <= b_ub
# But we need to convert the inequalities to <= form

# 3x1 <= 3000
# 5x2 <= 4000
# -x1 + x2 <= -1 (from x1 - x2 >= 1)
# 0.3x1 - 0.7x2 <= 0 (from -0.3x1 + 0.7x2 >= 0)

# So A_ub = [[3, 0], [0, 5], [-1, 1], [0.3, -0.7]]
# b_ub = [3000, 4000, -1, 0]

# Objective function coefficients (to minimize total special syrup)
c = [5, 4]

# Inequality constraints
A_ub = [
    [3, 0],     # 3x1 <= 3000
    [0, 5],     # 5x2 <= 4000
    [-1, 1],    # -x1 + x2 <= -1
    [0.3, -0.7] # 0.3x1 - 0.7x2 <= 0
]
b_ub = [3000, 4000, -1, 0]

# Bounds: x1 >= 0, x2 >= 0
bounds = [(0, None), (0, None)]

# Solve the linear programming problem
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if result.success:
    print(f"{result.fun:.0f}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x = solver.IntVar(0, solver.infinity(), 'x')
y = solver.IntVar(0, solver.infinity(), 'y')

# Objective: minimize total special syrup used
objective = solver.Objective()
objective.SetCoefficient(x, 5)
objective.SetCoefficient(y, 4)
objective.SetMinimization()

# Constraints
# Peach flavoring: 3x ≤ 3000
peach_flavoring = solver.Constraint(-solver.infinity(), 3000)
peach_flavoring.SetCoefficient(x, 3)
peach_flavoring.SetCoefficient(y, 0)

# Cherry flavoring: 5y ≤ 4000
cherry_flavoring = solver.Constraint(-solver.infinity(), 4000)
cherry_flavoring.SetCoefficient(x, 0)
cherry_flavoring.SetCoefficient(y, 5)

# Peach packs must be larger than cherry packs: x > y
peach_more_cherry = solver.Constraint(-solver.infinity(), solver.infinity())
peach_more_cherry.SetCoefficient(x, 1)
peach_more_cherry.SetCoefficient(y, -1)
peach_more_cherry.SetBounds(1, solver.infinity())

# At least 30% of the packs must be cherry flavored: y ≥ 0.3(x + y)
# Rearranged to: y ≥ 0.3x + 0.3y → 0.7y ≥ 0.3x → 7y ≥ 3x
cherry_percentage = solver.Constraint(-solver.infinity(), solver.infinity())
cherry_percentage.SetCoefficient(x, -3)
cherry_percentage.SetCoefficient(y, 7)
cherry_percentage.SetBounds(0, solver.infinity())

# Solve the problem
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(5 * x.solution_value() + 4 * y.solution_value()))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
14



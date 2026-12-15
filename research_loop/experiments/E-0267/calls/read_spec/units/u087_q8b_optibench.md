# q8b optibench optibench-249 seed 1 — CHEAP_SILENT_WRONG_SPEC_RIGHT
gold 603.0 | CHEAP answer 600.0 | SPEC answer 603.0 (status ok) | THINK right: False

## Problem
A woman eats cashews and almonds to get her calorie and protein intake. A serving of almonds contains 200 calories and 20 grams of protein. A serving of cashews contains 300 calories and 25 grams of protein. The woman decides to eat at least twice as many servings of almonds as cashews. Furthermore, a serving of almonds contains 15 grams of fat while a serving of cashews contains 12 grams of fat. If the woman needs to consume at least 10000 calories and 800 grams of protein this week, how many servings of each should she eat to minimize her fat intake?

## CHEAP code
```python
from scipy.optimize import linprog

# Define the variables:
# x = number of servings of almonds
# y = number of servings of cashews

# Objective function: minimize fat intake
# Fat per serving: almonds = 15g, cashews = 12g
# Objective: minimize 15x + 12y

# Constraints:
# 1. Calories: 200x + 300y >= 10000
# 2. Protein: 20x + 25y >= 800
# 3. Almonds servings >= 2 * Cashews servings: x >= 2y
# 4. x >= 0, y >= 0

# Convert inequalities to standard form for linprog
# Inequality constraints in the form: A_ub @ [x, y] <= b_ub
# So we need to reverse the inequalities:
# -200x - 300y <= -10000
# -20x - 25y <= -800
# -x + 2y <= 0
# x >= 0, y >= 0

A_ub = [
    [-200, -300],   # -200x -300y <= -10000
    [-20, -25],     # -20x -25y <= -800
    [-1, 2]         # -x + 2y <= 0
]
b_ub = [-10000, -800, 0]

# Objective function coefficients (to minimize fat: 15x + 12y)
c = [15, 12]

# Bounds for variables (x >= 0, y >= 0)
bounds = [(0, None), (0, None)]

# Solve the linear programming problem
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if result.success:
    # Print only the optimal objective value
    print(result.fun)
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the linear solver with SCIP
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x = solver.IntVar(0, solver.infinity(), 'almonds')
y = solver.IntVar(0, solver.infinity(), 'cashews')

# Objective: minimize total fat (15x + 12y)
objective = solver.Objective()
objective.SetCoefficient(x, 15)
objective.SetCoefficient(y, 12)
objective.SetMinimization()

# Constraints
# Calories: 200x + 300y >= 10000
constraint_calories = solver.Constraint(10000, solver.infinity())
constraint_calories.SetCoefficient(x, 200)
constraint_calories.SetCoefficient(y, 300)

# Protein: 20x + 25y >= 800
constraint_protein = solver.Constraint(800, solver.infinity())
constraint_protein.SetCoefficient(x, 20)
constraint_protein.SetCoefficient(y, 25)

# Almonds at least twice as many as cashews: x >= 2y
constraint_almonds_cashews = solver.Constraint(0, solver.infinity())
constraint_almonds_cashews.SetCoefficient(x, 1)
constraint_almonds_cashews.SetCoefficient(y, -2)

# Solve the problem
result_status = solver.Solve()

if result_status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    min_fat = 15 * x.solution_value() + 12 * y.solution_value()
    print(f"{min_fat:.2f}")

```

## SPEC stdout / error (tail)
603.00



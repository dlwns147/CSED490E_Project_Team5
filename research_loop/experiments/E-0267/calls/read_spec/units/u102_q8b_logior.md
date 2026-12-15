# q8b logior logior-prob_077 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 253590.0 | CHEAP answer 211325.0 | SPEC answer None (status re) | THINK right: False

## Problem
A regional grocery chain is launching a new energy drink product and needs to optimally allocate initial stock to its stores. There are 6 stores (S1-S6) with varying characteristics. Each store has a known customer traffic (daily visits: S1-1200, S2-800, S3-1500, S4-900, S5-1100, S6-700), shelf space allocation (units: S1-50, S2-30, S3-60, S4-35, S5-45, S6-25), and historical sales similarity score for similar products (0-1 scale: S1-0.8, S2-0.6, S3-0.9, S4-0.7, S5-0.75, S6-0.5). The warehouse has 300 units available for initial distribution. There are two types of display setups: standard (costs $5 per store) and promotional (costs $15 per store but increases effective shelf space by 20%). The total display budget is $120. The goal is to maximize expected product exposure, calculated as: (customer traffic) × (units allocated) × (sales similarity score).

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Data
stores = {
    'S1': {'traffic': 1200, 'shelf': 50, 'similarity': 0.8},
    'S2': {'traffic': 800, 'shelf': 30, 'similarity': 0.6},
    'S3': {'traffic': 1500, 'shelf': 60, 'similarity': 0.9},
    'S4': {'traffic': 900, 'shelf': 35, 'similarity': 0.7},
    'S5': {'traffic': 1100, 'shelf': 45, 'similarity': 0.75},
    'S6': {'traffic': 700, 'shelf': 25, 'similarity': 0.5}
}

total_units = 300
total_budget = 120
standard_cost = 5
promotional_cost = 15
promotional_multiplier = 1.2

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Decision variables
# x_i: units allocated to store i
# y_i: binary variable for promotional display (1 if used, 0 otherwise)
# z_i: binary variable for standard display (1 if used, 0 otherwise)

x = {}
y = {}
z = {}

for store in stores:
    x[store] = solver.IntVar(0, stores[store]['shelf'], f'x_{store}')
    y[store] = solver.BoolVar(f'y_{store}')
    z[store] = solver.BoolVar(f'z_{store}')

# Objective: maximize (traffic * units * similarity)
objective = solver.Objective()
for store in stores:
    objective.SetCoefficient(x[store], stores[store]['traffic'] * stores[store]['similarity'])
objective.SetMaximization()

# Constraints
# 1. Total units allocated <= 300
total_units_constraint = solver.Constraint(0, total_units, 'total_units')
for store in stores:
    total_units_constraint.SetCoefficient(x[store], 1)

# 2. Display budget constraint
display_budget_constraint = solver.Constraint(0, total_budget, 'display_budget')
for store in stores:
    display_budget_constraint.SetCoefficient(y[store], promotional_cost)
    display_budget_constraint.SetCoefficient(z[store], standard_cost)

# 3. Promotional display increases shelf space by 20%
for store in stores:
    # Promotional display implies shelf space is increased by 20%
    # So, x[store] <= shelf * (1 + 20%) if y[store] is 1
    # x[store] <= shelf * (1 + 20%) * (y[store]) + shelf * (1 - y[store])
    # => x[store] <= shelf * (1 + 20% * y[store])
    # => x[store] <= shelf * (1 + 0.2 * y[store])
    # => x[store] - shelf <= 0.2 * shelf * y[store]
    # => x[store] - shelf <= 0.2 * shelf * y[store]
    # => x[store] <= shelf + 0.2 * shelf * y[store]
    shelf = stores[store]['shelf']
    constraint = solver.Constraint(-solver.infinity(), 0, f'promotional_shelf_{store}')
    constraint.SetCoefficient(x[store], -1)
    constraint.SetCoefficient(y[store], 0.2 * shelf)

# 4. A store can have at most one display type
for store in stores:
    # y[store] + z[store] <= 1
    constraint = solver.Constraint(0, 1, f'display_type_{store}')
    constraint.SetCoefficient(y[store], 1)
    constraint.SetCoefficient(z[store], 1)

# Solve
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    # Calculate the objective value
    print(solver.Objective().Value())

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Store data
stores = [
    {'traffic': 1200, 'shelf': 50, 'similarity': 0.8},
    {'traffic': 800, 'shelf': 30, 'similarity': 0.6},
    {'traffic': 1500, 'shelf': 60, 'similarity': 0.9},
    {'traffic': 900, 'shelf': 35, 'similarity': 0.7},
    {'traffic': 1100, 'shelf': 45, 'similarity': 0.75},
    {'traffic': 700, 'shelf': 25, 'similarity': 0.5}
]

# Problem parameters
total_units = 300
display_budget = 120

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Variables
x = [solver.IntVar(0, store['shelf'], f'x_{i}') for i, store in enumerate(stores)]
y = [solver.BoolVar(f'y_{i}') for i, store in enumerate(stores)]

# Objective: maximize sum(traffic * x * similarity)
objective = solver.Objective()
for i in range(6):
    objective.SetCoefficient(x[i], stores[i]['traffic'] * stores[i]['similarity'])
objective.SetMaximization()

# Constraints
# 1. Total units allocated <= 300
total_units_constraint = solver.Constraint(0, total_units, 'total_units')
for i in range(6):
    total_units_constraint.SetCoefficient(x[i], 1)

# 2. Display budget <= 120
display_budget_constraint = solver.Constraint(0, display_budget, 'display_budget')
for i in range(6):
    display_budget_constraint.SetCoefficient(y[i], 15)

# 3. Promotional display increases shelf space: x_i <= shelf_space_i * 1.2 if y_i = 1
for i in range(6):
    max_shelf_promo = stores[i]['shelf'] * 1.2
    solver.Constraint(x[i], solver.infinity(), f'promo_shelf_{i}').SetCoefficient(x[i], -1)
    solver.Constraint(x[i], solver.infinity(), f'promo_shelf_{i}').SetCoefficient(y[i], max_shelf_promo)

# Solve
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(f"{objective.Value()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

ototypes are:
    operations_research::MPSolver::MakeRowConstraint(double,double)
    operations_research::MPSolver::MakeRowConstraint()
    operations_research::MPSolver::MakeRowConstraint(double,double,std::string const &)
    operations_research::MPSolver::MakeRowConstraint(std::string const &)



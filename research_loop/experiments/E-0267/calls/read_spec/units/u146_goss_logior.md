# goss logior logior-prob_077 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 253590.0 | CHEAP answer 253590.0 | SPEC answer 211325.0 (status ok) | THINK right: False

## Problem
A regional grocery chain is launching a new energy drink product and needs to optimally allocate initial stock to its stores. There are 6 stores (S1-S6) with varying characteristics. Each store has a known customer traffic (daily visits: S1-1200, S2-800, S3-1500, S4-900, S5-1100, S6-700), shelf space allocation (units: S1-50, S2-30, S3-60, S4-35, S5-45, S6-25), and historical sales similarity score for similar products (0-1 scale: S1-0.8, S2-0.6, S3-0.9, S4-0.7, S5-0.75, S6-0.5). The warehouse has 300 units available for initial distribution. There are two types of display setups: standard (costs $5 per store) and promotional (costs $15 per store but increases effective shelf space by 20%). The total display budget is $120. The goal is to maximize expected product exposure, calculated as: (customer traffic) × (units allocated) × (sales similarity score).

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Data
stores = ['S1','S2','S3','S4','S5','S6']
traffic = {'S1':1200,'S2':800,'S3':1500,'S4':900,'S5':1100,'S6':700}
shelf = {'S1':50,'S2':30,'S3':60,'S4':35,'S5':45,'S6':25}
similarity = {'S1':0.8,'S2':0.6,'S3':0.9,'S4':0.7,'S5':0.75,'S6':0.5}
standard_cost = 5
promo_cost = 15
promo_increase = 0.20
max_units = 300
budget = 120

# Solver
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# Variables
x = {}  # units per store
y = {}  # 1 if promotional display, 0 if standard
for s in stores:
    x[s] = solver.IntVar(0, shelf[s]*1.2, f'x_{s}')   # upper bound already includes promo
    y[s] = solver.IntVar(0, 1, f'y_{s}')

# Constraints
# Total units
solver.Add(solver.Sum(x[s] for s in stores) <= max_units)

# Budget
solver.Add(solver.Sum((standard_cost + (promo_cost-standard_cost)*y[s]) for s in stores) <= budget)

# Shelf capacity
for s in stores:
    max_cap = shelf[s] * (1 + promo_increase * y[s])
    solver.Add(x[s] <= max_cap)

# Objective: maximize exposure
objective = solver.Sum(traffic[s] * x[s] * similarity[s] for s in stores)
solver.Maximize(objective)

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(solver.Objective().Value()))
else:
    print('No Best Solution')

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  `u_i ∈ ℤ_≥0`  (units allocated to store *i*, i = 1…6)  
  `d_i ∈ {0,1}`  (display type for store *i*: 0 = standard, 1 = promotional)

- **Objective (maximize)**  
  `∑_{i=1}^6 traffic_i · u_i · score_i`

- **Constraints**  
  1. Shelf‑space limit: `u_i ≤ shelf_i · (1 + 0.2·d_i)` for each i  
  2. Display budget: `∑_{i=1}^6 (5 + 10·d_i) ≤ 120`  
  3. Warehouse stock: `∑_{i=1}^6 u_i ≤ 300`

- **Reported value**  
  Optimal value of the objective function (maximized exposure).



## SPEC code
```python
from ortools.sat.python import cp_model

# Data
traffic = [1200, 800, 1500, 900, 1100, 700]
shelf   = [50, 30, 60, 35, 45, 25]
score   = [0.8, 0.6, 0.9, 0.7, 0.75, 0.5]

n = 6
max_units = 300
budget = 120

model = cp_model.CpModel()

# Decision variables
u = [model.NewIntVar(0, shelf[i], f'u_{i}') for i in range(n)]
d = [model.NewBoolVar(f'd_{i}') for i in range(n)]

# Shelf space constraint with promotional multiplier
for i in range(n):
    # u_i <= shelf_i * (1 + 0.2*d_i)
    # Equivalent to u_i <= shelf_i + 0.2*shelf_i*d_i
    # Since 0.2*shelf_i may be fractional, use a scaled integer constraint
    # Multiply all by 5 to avoid fractions: 5*u_i <= 5*shelf_i + shelf_i*d_i
    model.Add(5 * u[i] <= 5 * shelf[i] + shelf[i] * d[i])

# Display budget constraint
# cost per store = 5 + 10*d_i
model.Add(sum(5 + 10 * d[i] for i in range(n)) <= budget)

# Warehouse stock constraint
model.Add(sum(u) <= max_units)

# Objective: maximize exposure
objective = sum(traffic[i] * u[i] * int(score[i]*1000) for i in range(n))
# Multiply scores by 1000 to keep integer arithmetic; divide by 1000 later
model.Maximize(objective)

solver = cp_model.CpSolver()
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    # Recover real objective value
    best = solver.ObjectiveValue() / 1000.0
    print(best)
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
211325.0



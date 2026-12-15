# goss bwor bwor-BWOR-015 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 0.0 | CHEAP answer NBS | SPEC answer 325.0 (status ok) | THINK right: True

## Problem
Jinyuan Company produces three types of products over a planning period divided into three stages. A production plan needs to be formulated to determine the quantity of each product to be produced at each stage.
 The plan is constrained by market demand, equipment working hours, and financial capital. Relevant data are shown in Table 4-16 and Table 4-17. It is assumed that the initial and final inventories of all products are zero. 

\begin{table}[h]
    \centering
    \caption{Table 4-16: Product Demand at Each Stage}
    \renewcommand{\arraystretch}{1.2}
    \begin{tabular}{c|ccc}
        \toprule
        Demand Stage & Product 1 & Product 2 & Product 3 \\
        \midrule
        1 & 500 & 750 & 900 \\
        2 & 680 & 800 & 800 \\
        3 & 800 & 950 & 1000 \\
        \bottomrule
    \end{tabular}
\end{table}

\begin{table}[h]
    \centering
    \caption{Table 4-17: Resource Consumption per Unit Product and Stage Resource Limits}
    \renewcommand{\arraystretch}{1.2}
    \begin{tabular}{c|ccc|c}
        \toprule
        Item & Product 1 & Product 2 & Product 3 & Stage Resource Limit \\
        \midrule
        Equipment Working Hours (h) & 2.0 & 1.0 & 3.1 & 5000 \\
        Working Capital Occupied (yuan) & 40 & 20 & 55 & 93000 \\
        \bottomrule
    \end{tabular}
\end{table}

The company sets the following three prioritized objectives: 1.Timely delivery to meet demand, minimizing stockouts. The importance of timely delivery for Product 3 is twice that of Products 1 and 2. 2.Minimize overloading of processing equipment at each stage. 3.Ensure that working capital usage does not exceed the limit.Please formulate a mathematical model and optimize it accordingly.

## CHEAP code
```python
import sys
from ortools.linear_solver import pywraplp

# Data
demand = {
    1: [500, 750, 900],
    2: [680, 800, 800],
    3: [800, 950, 1000]
}
hours = [2.0, 1.0, 3.1]          # per unit for products 1,2,3
capital = [40, 20, 55]           # per unit for products 1,2,3
limit_hours = 5000
limit_capital = 93000
weights = [1, 1, 2]              # weight for stockout: P3 twice others

# Indices
products = [1, 2, 3]
stages = [1, 2, 3]

# Helper: solve LP with given objective and constraints
def solve_lp(objective_coeffs, constraints, name_suffix=""):
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        return None, None

    # Decision variables
    x = {}
    for t in stages:
        for p in products:
            x[(p, t)] = solver.NumVar(0.0, solver.infinity(), f'x_{p}_{t}')

    # Inventory variables (non‑negative)
    inv = {}
    for t in stages:
        for p in products:
            inv[(p, t)] = solver.NumVar(0.0, solver.infinity(), f'inv_{p}_{t}')

    # Stock‑out variables (non‑negative)
    stock = {}
    for t in stages:
        for p in products:
            stock[(p, t)] = solver.NumVar(0.0, solver.infinity(), f'stock_{p}_{t}')

    # Initial inventory zero, final inventory zero
    for p in products:
        # at stage 1: inv[0] = 0 (implicit)
        # at stage 3: inv[3] = 0 (enforced below)
        pass

    # Balance equations
    for p in products:
        for t in stages:
            prod = x[(p, t)]
            dem = demand[t][p-1]
            inv_prev = inv[(p, t-1)] if t > 1 else 0
            inv_curr = inv[(p, t)]
            # production + previous inventory = demand + current inventory + stockout
            solver.Add(prod + inv_prev == dem + inv_curr + stock[(p, t)])

    # Final inventory zero
    for p in products:
        solver.Add(inv[(p, 3)] == 0)

    # Capital constraint
    capital_expr = solver.Sum([capital[p-1] * x[(p, t)] for p in products for t in stages])
    solver.Add(capital_expr <= limit_capital)

    # Equipment usage constraints per stage
    for t in stages:
        hours_expr = solver.Sum([hours[p-1] * x[(p, t)] for p in products])
        solver.Add(hours_expr <= limit_hours)

    # Objective
    obj = solver.Objective()
    for p in products:
        for t in stages:
            obj.SetCoefficient(stock[(p, t)], weights[p-1])
    obj.SetMinimization()

    status = solver.Solve()
    if status != pywraplp.Solver.OPTIMAL:
        return None, None
    return solver, obj.Value()

# 1. Minimize weighted stock‑out
solver1, val1 = solve_lp(None, None)
if solver1 is None:
    print("No Best Solution")
    sys.exit()

# 2. Add constraint that stock‑out <= val1 + eps and minimize equipment overload
eps = 1e-6
solver2 = pywraplp.Solver.CreateSolver('SCIP')
if not solver2:
    print("No Best Solution")
    sys.exit()

# Re‑declare variables (same names)
x2 = {}
for t in stages:
    for p in products:
        x2[(p, t)] = solver2.NumVar(0.0, solver2.infinity(), f'x_{p}_{t}')

inv2 = {}
for t in stages:
    for p in products:
        inv2[(p, t)] = solver2.NumVar(0.0, solver2.infinity(), f'inv_{p}_{t}')

stock2 = {}
for t in stages:
    for p in products:
        stock2[(p, t)] = solver2.NumVar(0.0, solver2.infinity(), f'stock_{p}_{t}')

# Balance equations
for p in products:
    for t in stages:
        prod = x2[(p, t)]
        dem = demand[t][p-1]
        inv_prev = inv2[(p, t-1)] if t > 1 else 0
        inv_curr = inv2[(p, t)]
        solver2.Add(prod + inv_prev == dem + inv_curr + stock2[(p, t)])

# Final inventory zero
for p in products:
    solver2.Add(inv2[(p, 3)] == 0)

# Capital constraint
capital_expr2 = solver2.Sum([capital[p-1] * x2[(p, t)] for p in products for t in stages])
solver2.Add(capital_expr2 <= limit_capital)

# Equipment usage constraints
for t in stages:
    hours_expr2 = solver2.Sum([hours[p-1] * x2[(p, t)] for p in products])
    solver2.Add(hours_expr2 <= limit_hours)

# Stock‑out constraint
stock_overall = solver2.Sum([weights[p-1] * stock2[(p, t)] for p in products for t in stages])
solver2.Add(stock_overall <= val1 + eps)

# Objective: minimize equipment overloading (here simply sum of hours used, since limits already enforced)
equip_obj = solver2.Objective()
for t in stages:
    equip_obj.SetCoefficient(solver2.Sum([hours[p-1] * x2[(p, t)] for p in products]), 1)
equip_obj.SetMinimization()

status2 = solver2.Solve()
if status2 != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
    sys.exit()

# 3. Capital is already constrained; no further objective

# Print final objective value (overall weighted stock‑out)
print(f'{val1:.6f}')

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_{i,t}\ge 0\) – production of product \(i\) in stage \(t\) (continuous).  
  \(s_{i,t}\ge 0\) – stock‑out of product \(i\) in stage \(t\) (continuous).  
  \(o_t\ge 0\) – equipment overload in stage \(t\) (continuous).  

- **Objective and direction**  
  1. Minimize weighted stock‑outs: \(\displaystyle \min \sum_{i,t} w_i\,s_{i,t}\) with \(w_1=w_2=1,\;w_3=2\).  
  2. Minimize equipment overload: \(\displaystyle \min \sum_t o_t\).  
  (The third priority is a hard constraint: capital usage \(\le 93\,000\) yuan per stage.)

- **Constraints**  
  1. Inventory flow:  
     \(\displaystyle \sum_i x_{i,t} + s_{i,t} = d_{i,t}\) for all \(i,t\).  
  2. Equipment hours:  
     \(\displaystyle \sum_i h_i\,x_{i,t} \le 5000 + o_t\) for all \(t\).  
  3. Working capital:  
     \(\displaystyle \sum_i c_i\,x_{i,t} \le 93\,000\) for all \(t\).  

  where \(h=[2.0,1.0,3.1]\) and \(c=[40,20,55]\).

- **Reported value** – the optimal value of the second‑stage objective (total equipment overload).

---



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

# Data
demand = [
    [500, 750, 900],   # stage 1
    [680, 800, 800],   # stage 2
    [800, 950, 1000]   # stage 3
]
hours = [2.0, 1.0, 3.1]
capital = [40, 20, 55]
hour_limit = 5000
capital_limit = 93000
weights = [1, 1, 2]

# Create solver
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    sys.exit(0)

# Variables
x = {}
s = {}
for i in range(3):
    for t in range(3):
        x[(i, t)] = solver.NumVar(0, solver.infinity(), f'x_{i}_{t}')
        s[(i, t)] = solver.NumVar(0, solver.infinity(), f's_{i}_{t}')

o = [solver.NumVar(0, solver.infinity(), f'o_{t}') for t in range(3)]

# Constraints
for i in range(3):
    for t in range(3):
        solver.Add(x[(i, t)] + s[(i, t)] == demand[t][i])

for t in range(3):
    solver.Add(solver.Sum([hours[i] * x[(i, t)] for i in range(3)]) <= hour_limit + o[t])
    solver.Add(solver.Sum([capital[i] * x[(i, t)] for i in range(3)]) <= capital_limit)

# First objective: minimize weighted stockouts
obj1 = solver.Objective()
for i in range(3):
    for t in range(3):
        obj1.SetCoefficient(s[(i, t)], weights[i])
obj1.SetMinimization()
status = solver.Solve()
if status != pywraplp.Solver.OPTIMAL:
    print('No Best Solution')
    sys.exit(0)

best_stockout = obj1.Value()

# Add constraint that stockout equals optimal found
solver.Add(obj1.Value() == best_stockout)

# Second objective: minimize overload
obj2 = solver.Objective()
for t in range(3):
    obj2.SetCoefficient(o[t], 1)
obj2.SetMinimization()
status = solver.Solve()
if status != pywraplp.Solver.OPTIMAL:
    print('No Best Solution')
    sys.exit(0)

print(f'{obj2.Value():.6f}')

```

## SPEC stdout / error (tail)
325.000000



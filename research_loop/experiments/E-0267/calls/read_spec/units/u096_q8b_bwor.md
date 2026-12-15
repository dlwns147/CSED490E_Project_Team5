# q8b bwor bwor-BWOR-015 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 0.0 | CHEAP answer 325.0 | SPEC answer None (status re) | THINK right: True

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
from ortools.linear_solver import pywraplp

# Initialize solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
# x[i][j] = quantity of product j produced in stage i
# i ranges from 1 to 3 (stages)
# j ranges from 1 to 3 (products)
x = {}
for i in range(1, 4):
    for j in range(1, 4):
        x[(i, j)] = solver.IntVar(0, solver.infinity(), f'x_{i}_{j}')

# Objective function: Minimize weighted stockouts (only for Product 3)
# We will minimize the sum of (demand - production) for each product, but with different weights
# We will use a penalty approach to represent the stockout cost

# Stockout variables: s[i][j] = max(0, demand[i][j] - production[i][j])
s = {}
for i in range(1, 4):
    for j in range(1, 4):
        s[(i, j)] = solver.IntVar(0, solver.infinity(), f's_{i}_{j}')

# Constraints for stockouts
demand = {
    1: [500, 750, 900],
    2: [680, 800, 800],
    3: [800, 950, 1000]
}

for i in range(1, 4):
    for j in range(1, 4):
        solver.Add(s[(i, j)] >= demand[i][j - 1] - x[(i, j)])
        solver.Add(s[(i, j)] >= 0)

# Weight for stockout of Product 3 is twice that of Product 1 and 2
# So we multiply s[i][3] by 2
# Objective function: minimize weighted stockouts
objective = solver.Objective()
for i in range(1, 4):
    for j in range(1, 4):
        if j == 3:
            objective.SetCoefficient(s[(i, j)], 2)
        else:
            objective.SetCoefficient(s[(i, j)], 1)
objective.SetMinimization()

# Constraints: equipment working hours
equipment_hours = {
    1: 2.0,
    2: 1.0,
    3: 3.1
}
equipment_limit = 5000
for i in range(1, 4):
    total_hours = 0.0
    for j in range(1, 4):
        total_hours += equipment_hours[j] * x[(i, j)]
    solver.Add(total_hours <= equipment_limit)

# Constraints: working capital
capital_per_product = {
    1: 40,
    2: 20,
    3: 55
}
capital_limit = 93000
for i in range(1, 4):
    total_capital = 0.0
    for j in range(1, 4):
        total_capital += capital_per_product[j] * x[(i, j)]
    solver.Add(total_capital <= capital_limit)

# Solve
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    # Objective value is the total weighted stockouts
    print(f"{objective.Value()}")

```

## SPEC: the formulation it wrote
**Formulation:**

**Variables and domains:**  
- $ x_{ij} $: Quantity of product $ i $ produced in stage $ j $, where $ i \in \{1, 2, 3\} $, $ j \in \{1, 2, 3\} $, and $ x_{ij} \geq 0 $

**Objective and direction:**  
- **Primary objective:** Minimize stockouts, weighted by the importance of Product 3 (twice that of Products 1 and 2).  
- **Secondary objective:** Minimize equipment overloading at each stage.  
- **Tertiary objective:** Ensure working capital usage does not exceed the limit.  

**Constraints:**  
- **Demand satisfaction:**  
  $$
  x_{i1} + \text{inventory}_{i0} = \text{demand}_{i1} + \text{inventory}_{i1} \quad \forall i \in \{1, 2, 3\}
  $$
  $$
  x_{i2} + \text{inventory}_{i1} = \text{demand}_{i2} + \text{inventory}_{i2} \quad \forall i \in \{1, 2, 3\}
  $$
  $$
  x_{i3} + \text{inventory}_{i2} = \text{demand}_{i3} + \text{inventory}_{i3} \quad \forall i \in \{1, 2, 3\}
  $$
  Given: $ \text{inventory}_{i0} = \text{inventory}_{i3} = 0 $

- **Resource constraints:**  
  $$
  \sum_{i=1}^3 x_{ij} \cdot \text{equipment}_{ij} \leq 5000 \quad \forall j \in \{1, 2, 3\}
  $$
  $$
  \sum_{i=1}^3 x_{ij} \cdot \text{capital}_{ij} \leq 93000 \quad \forall j \in \{1, 2, 3\}
  $$

- **Stockout penalty:**  
  Minimize the weighted sum of stockouts (negative production relative to demand) for each product at each stage.  
  $$
  \text{Minimize} \sum_{j=1}^3 \left( \text{demand}_{i j} - x_{i j} \right)^+ \cdot w_i \quad \text{where } w_1 = w_2 = 1, w_3 = 2
  $$

**Reported value:**  
- The weighted sum of stockouts (minimized) subject to all constraints.

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

# Problem data
demand = {
    1: [500, 680, 800],
    2: [750, 800, 950],
    3: [900, 800, 1000],
}

resource_limits = {
    'equipment': 5000,
    'capital': 93000,
}

resource_per_unit = {
    'equipment': [2.0, 1.0, 3.1],
    'capital': [40, 20, 55],
}

# Weights for stockout penalty (Product 3 has double weight)
stockout_weights = [1, 1, 2]

# Number of products and stages
num_products = 3
num_stages = 3

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Variables
x = {}
for i in range(num_products):
    for j in range(num_stages):
        x[(i, j)] = solver.NumVar(0, solver.Infinity(), f'x_{i}_{j}')

# Objective: Minimize weighted stockouts
objective = solver.Objective()
for j in range(num_stages):
    for i in range(num_products):
        demand_ij = demand[j+1][i]
        stockout = solver.Solver.Sum([x[(i, j)] for i in range(num_products)]) - demand_ij
        objective.SetCoefficient(stockout, stockout_weights[i])
objective.SetMinimization()

# Constraints: Resource limits per stage
for j in range(num_stages):
    # Equipment constraint
    equipment_constr = solver.Constraint(-solver.infinity(), resource_limits['equipment'], f'equipment_{j}')
    for i in range(num_products):
        equipment_constr.SetCoefficient(x[(i, j)], resource_per_unit['equipment'][i])
    
    # Capital constraint
    capital_constr = solver.Constraint(-solver.infinity(), resource_limits['capital'], f'capital_{j}')
    for i in range(num_products):
        capital_constr.SetCoefficient(x[(i, j)], resource_per_unit['capital'][i])

# Solve the problem
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    # Calculate the objective value
    objective_value = objective.Value()
    print(objective_value)

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx__go4l9j9/main.py", line 41, in <module>
    stockout = solver.Solver.Sum([x[(i, j)] for i in range(num_products)]) - demand_ij
               ^^^^^^^^^^^^^
AttributeError: 'Solver' object has no attribute 'Solver'. Did you mean: 'Solve'?


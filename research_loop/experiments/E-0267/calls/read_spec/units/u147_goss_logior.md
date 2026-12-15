# goss logior logior-prob_079 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 545000.0 | CHEAP answer 661666.666667 | SPEC answer None (status re) | THINK right: True

## Problem
A specialty coffee roasting company has received shipments of two premium green coffee beans: Ethiopia Yirgacheffe (8,000 kg) and Colombia Supremo (12,000 kg). The company needs to allocate these beans to two different product lines to maximize its weekly profit:
1.  **Single-Origin Bags (SO):** High-end bags of whole beans sold to specialty cafes.
2.  **House Blend (HB):** A signature blend sold ground to retail partners.

**Economic & Quality Data:**
The profitability of each product line depends on the cost of the beans and the processing involved. Furthermore, each product line must meet a minimum average quality standard, measured by the coffee's "cupping score" (a 0-100 scale).

| Bean Origin | Available (kg) | Cupping Score |
|:-----------:|:--------------:|:-------------:|
| Ethiopia    | 8,000          | 92            |
| Colombia    | 12,000         | 87            |

| Product Line      | Revenue per kg | Processing Cost per kg | Minimum Avg. Cupping Score |
|:------------------|:--------------:|:----------------------:|:--------------------------:|
| Single-Origin (SO)| $40.00         | $5.00                  | 90                         |
| House Blend (HB)  | $28.00         | $8.50                  | 88                         |

**Operational Constraints:**
- The company's primary roaster, used for the House Blend, has a maximum weekly processing capacity of 10,000 kg.
- Due to a contract with a key client, the company must produce at least 2,000 kg of Single-Origin bags per week.

The goal is to determine the optimal quantity (in kg) of each type of green bean to allocate to each product line to maximize total weekly profit, while respecting all inventory, quality, and operational constraints.

## CHEAP code
```python
import sys
from scipy.optimize import linprog

# Decision variables order:
# xE_SO, xC_SO, xE_HB, xC_HB
c = [-35.0, -35.0, -19.5, -19.5]   # maximize => minimize negative

# Inequality constraints A_ub * x <= b_ub
A_ub = []
b_ub = []

# Availability constraints
A_ub.append([1, 0, 0, 0])   # Ethiopia
b_ub.append(8000)
A_ub.append([0, 1, 0, 0])   # Colombia
b_ub.append(12000)

# House Blend processing capacity
A_ub.append([0, 0, 1, 1])
b_ub.append(10000)

# Quality constraints (converted to linear)
# 2*xE_SO - 3*xC_SO >= 0  ->  -2*xE_SO + 3*xC_SO <= 0
A_ub.append([-2, 3, 0, 0])
b_ub.append(0)

# 4*xE_HB - 1*xC_HB >= 0  ->  -4*xE_HB + 1*xC_HB <= 0
A_ub.append([0, 0, -4, 1])
b_ub.append(0)

# Minimum SO production: xE_SO + xC_SO >= 2000  ->  -xE_SO - xC_SO <= -2000
A_ub.append([-1, -1, 0, 0])
b_ub.append(-2000)

A_ub = [row for row in A_ub]
b_ub = [val for val in b_ub]

# Bounds for variables (non-negative)
bounds = [(0, None)] * 4

res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if res.success:
    # Objective value (max profit)
    profit = -res.fun
    # Print only the objective value
    print(f"{profit:.6f}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_{E,SO},x_{C,SO},x_{E,HB},x_{C,HB}\ge 0\) (kg)  
  (E = Ethiopia, C = Colombia; SO = Single‑Origin, HB = House Blend)

- **Objective and direction**  
  Maximize total profit  
  \[
  \max\; 35\,(x_{E,SO}+x_{C,SO}) + 19.5\,(x_{E,HB}+x_{C,HB})
  \]
  (profit per kg = revenue – processing cost)

- **Constraints**  
  1. Inventory limits  
     \[
     \begin{aligned}
     x_{E,SO}+x_{E,HB} &\le 8000\\
     x_{C,SO}+x_{C,HB} &\le 12000
     \end{aligned}
     \]
  2. Processing capacity for HB  
     \[
     x_{E,HB}+x_{C,HB}\le 10000
     \]
  3. Minimum Single‑Origin production  
     \[
     x_{E,SO}+x_{C,SO}\ge 2000
     \]
  4. Minimum average cupping scores (linearized)  
     \[
     \begin{aligned}
     92\,x_{E,SO}+87\,x_{C,SO} &\ge 90\,(x_{E,SO}+x_{C,SO})\\
     92\,x_{E,HB}+87\,x_{C,HB} &\ge 88\,(x_{E,HB}+x_{C,HB})
     \end{aligned}
     \]

- **Reported value**  
  Optimal objective value (total weekly profit in dollars)



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Create linear solver with SCIP backend
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables
    xE_SO = solver.NumVar(0.0, solver.infinity(), 'xE_SO')
    xC_SO = solver.NumVar(0.0, solver.infinity(), 'xC_SO')
    xE_HB = solver.NumVar(0.0, solver.infinity(), 'xE_HB')
    xC_HB = solver.NumVar(0.0, solver.infinity(), 'xC_HB')

    # Inventory constraints
    solver.Add(xE_SO + xE_HB <= 8000)
    solver.Add(xC_SO + xC_HB <= 12000)

    # House Blend processing capacity
    solver.Add(xE_HB + xC_HB <= 10000)

    # Minimum Single‑Origin production
    solver.Add(xE_SO + xC_SO >= 2000)

    # Minimum average cupping scores (linearized)
    solver.Add(92 * xE_SO + 87 * xC_SO >= 90 * (xE_SO + xC_SO))
    solver.Add(92 * xE_HB + 87 * xC_HB >= 88 * (xE_HB + xC_HB))

    # Objective: maximize profit
    profit_SO = 35.0  # $40 revenue - $5 cost
    profit_HB = 19.5  # $28 revenue - $8.5 cost
    objective = solver.Objective()
    objective.SetCoefficient(xE_SO + xC_SO, profit_SO)
    objective.SetCoefficient(xE_HB + xC_HB, profit_HB)
    objective.SetMaximization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(objective.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ckages/ortools/linear_solver/pywraplp.py", line 584, in SetCoefficient
    return _pywraplp.Objective_SetCoefficient(self, var, coeff)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
SystemError: <built-in function Objective_SetCoefficient> returned NULL without setting an exception


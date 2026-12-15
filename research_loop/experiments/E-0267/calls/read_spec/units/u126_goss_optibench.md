# goss optibench optibench-33 seed 1 — CHEAP_SILENT_WRONG_SPEC_RIGHT
gold 0.0 | CHEAP answer 21.03 | SPEC answer 0.0 (status ok) | THINK right: False

## Problem
Chip Green is the head groundskeeper at Birdie Valley Golf Club. For the mix of grass for the golf course, Chip has decided that the best fertilizer would be a 10-8-12 mixture. (Fertilizer is defined by three values: a, b and c where a is the percentage of nitrogen, b is the percentage of phosphorus, and c is the percentage of potash in the fertilizer. The remaining material is inert matter.) Chip can buy a 10-8-12 mix of fertilizer for $21.75 per 100 pounds, but there are other fertilizers on the market at a variety of prices. The chemical content of [nitrogen, phosphorus, potash] and prices are given below. Fertilizer 1: [10,8,12] for $21.75 per 100 pounds; Fertilizer 2: [8,11,15] for $23.75 per 100 pounds; Fertilizer 3: [12,7,12] for $22.00 per 100 pounds; Fertilizer 4: [10,10,10] for $19.50 per 100 pounds; Fertilizer 5: [15,10,6] for $18.50 per 100 pounds;. Chip would like to determine whether or not he could buy several fertilizers and mix them together to obtain a 10-8-12 mixture at a lower cost than $21.75 per 100 pounds. Recognizing that it might be impossible to obtain an exact 10-8-12 mix from the fertilizers, Chip is willing to accept chemical percentages of at least the target amounts, but no more than 0.5% above them (so the nitrogen level should be between 10% and 10.5%; the phosphorus level should be between 8% and 8.5%; the potash level should be between 12% and 12.5%). Please determine the proportion of each fertilizers in the compost.

## CHEAP code
```python
import sys
import numpy as np
from scipy.optimize import linprog

# Data: [N, P, K] percentages and cost per 100 lbs
fert = [
    ([10, 8, 12], 21.75),
    ([8, 11, 15], 23.75),
    ([12, 7, 12], 22.00),
    ([10, 10, 10], 19.50),
    ([15, 10, 6], 18.50)
]

n = len(fert)
c = np.array([f[1] for f in fert])          # objective coefficients

# Build inequality constraints A_ub x <= b_ub
# For each element we need: lower <= sum a_i x_i <= upper
# Convert lower bounds to -sum a_i x_i <= -lower
A_ub = []
b_ub = []

# Nitrogen
a = np.array([f[0][0] for f in fert])
A_ub.append(-a)
b_ub.append(-10.0)
A_ub.append(a)
b_ub.append(10.5)

# Phosphorus
b = np.array([f[0][1] for f in fert])
A_ub.append(-b)
b_ub.append(-8.0)
A_ub.append(b)
b_ub.append(8.5)

# Potash
c_k = np.array([f[0][2] for f in fert])
A_ub.append(-c_k)
b_ub.append(-12.0)
A_ub.append(c_k)
b_ub.append(12.5)

A_ub = np.vstack(A_ub)
b_ub = np.array(b_ub)

# No bounds on x except nonnegativity
bounds = [(0, None)] * n

res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

if res.success:
    # objective value per 100 lbs
    print(f"{res.fun:.2f}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  \(x_i \ge 0\) for \(i=1,\dots,5\) (weight in 100‑lb units of fertilizer \(i\))  

- **Objective and direction**  
  Minimize \(\displaystyle \sum_{i=1}^{5} p_i\,x_i\)  (total cost in dollars)

- **Constraints**  
  Let \(W=\sum_{i=1}^{5}x_i\).  
  \(10\,W \le \sum_{i=1}^{5} a_i\,x_i \le 10.5\,W\)  (nitrogen)  
  \(8\,W \le \sum_{i=1}^{5} b_i\,x_i \le 8.5\,W\)   (phosphorus)  
  \(12\,W \le \sum_{i=1}^{5} c_i\,x_i \le 12.5\,W\) (potash)

- **Reported value**  
  Optimal objective value (total cost in dollars)

---



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Fertilizer data: (a, b, c, price per 100 lb)
    fert = [
        (10, 8, 12, 21.75),
        (8, 11, 15, 23.75),
        (12, 7, 12, 22.00),
        (10, 10, 10, 19.50),
        (15, 10, 6, 18.50)
    ]

    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    x = [solver.NumVar(0.0, solver.infinity(), f'x{i}') for i in range(5)]

    # total weight
    W = solver.Sum(x)

    # constraints
    a_sum = solver.Sum(f[0]*x[i] for i, f in enumerate(fert))
    b_sum = solver.Sum(f[1]*x[i] for i, f in enumerate(fert))
    c_sum = solver.Sum(f[2]*x[i] for i, f in enumerate(fert))

    solver.Add(a_sum >= 10 * W)
    solver.Add(a_sum <= 10.5 * W)
    solver.Add(b_sum >= 8 * W)
    solver.Add(b_sum <= 8.5 * W)
    solver.Add(c_sum >= 12 * W)
    solver.Add(c_sum <= 12.5 * W)

    # objective
    objective = solver.Sum(f[3]*x[i] for i, f in enumerate(fert))
    solver.Minimize(objective)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
0.0



# goss optibench optibench-348 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_RIGHT
gold 11664.00 | CHEAP answer NBS | SPEC answer 11664.000022 (status ok) | THINK right: True

## Problem
You need to construct a box with square front and back to send it through the U.S. post office. The sum of the length and girth is at most 108 in. (Girth is the maximum distance around the package perpendicular to the length; for a rectangular box, the length is the largest of the three dimensions.) Find the dimensions of the box with largest volume.

## CHEAP code
```python
import sys
import numpy as np
from scipy.optimize import minimize

# Objective: negative volume (to maximize)
def obj(vars):
    L, x = vars
    return -(L * x * x)

# Constraints
cons = (
    # L + 4x <= 108  -> 108 - L - 4x >= 0
    {'type': 'ineq', 'fun': lambda vars: 108 - vars[0] - 4 * vars[1]},
    # L - x >= 0
    {'type': 'ineq', 'fun': lambda vars: vars[0] - vars[1]},
)

# Bounds: x >= 0, L >= 0
bnds = ((0, None), (0, None))

# Initial guess
x0 = np.array([30.0, 10.0])

res = minimize(obj, x0, method='SLSQP', bounds=bnds, constraints=cons, options={'ftol':1e-9, 'disp':False})

if not res.success:
    print("No Best Solution")
else:
    # Ensure constraints satisfied
    L, x = res.x
    if L + 4*x > 108 + 1e-6 or L < x - 1e-6:
        print("No Best Solution")
    else:
        vol = L * x * x
        # Print only the optimal objective value (volume)
        print(f"{vol:.12f}")

```

## SPEC: the formulation it wrote
**Formulation**

- Variables: \(L,W,H>0\) (length, width, height in inches)  
- Objective: maximize \(V = L\cdot W\cdot H\) (volume in cubic inches)  
- Constraints:  
  1. \(L \ge W\) (length is the largest dimension)  
  2. \(L \ge H\) (length is the largest dimension)  
  3. \(L + 2\,(W+H) \le 108\) (sum of length and girth)  
- Reported value: the optimal volume \(V^*\)



## SPEC code
```python
import sys
import math
import numpy as np
from scipy.optimize import minimize

# Objective: negative volume (since we minimize)
def objective(x):
    L, W, H = x
    return -L * W * H

# Constraints
cons = (
    {'type': 'ineq', 'fun': lambda x: x[0] - x[1]},  # L >= W
    {'type': 'ineq', 'fun': lambda x: x[0] - x[2]},  # L >= H
    {'type': 'ineq', 'fun': lambda x: 108 - (x[0] + 2*(x[1] + x[2]))}  # L + 2(W+H) <= 108
)

# Bounds: all dimensions > 0
bounds = [(1e-6, None), (1e-6, None), (1e-6, None)]

# Initial guess
x0 = np.array([36.0, 12.0, 12.0])  # satisfies constraints

result = minimize(objective, x0, method='SLSQP', bounds=bounds, constraints=cons)

if result.success:
    optimal_volume = -result.fun
    print(f"{optimal_volume:.6f}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
11664.000022



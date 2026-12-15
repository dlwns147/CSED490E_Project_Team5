# optibench-312 seed 3 (optibench) group FIXED
gold 1.2 | CHEAP answer 0.3 | THINK answer 1.2

## Problem
Two paints of different quality, cheap and expensive, have quality ratings of 50 and 90, respectively. The cheap paint costs $0.30 per liter while the expensive paint costs $1.50 per liter. In order to paint his fence, John wants to use a mix of paint with a quality of at least 80. This ensures that the paint on the fence will withstand a few storms. What blend of the two paints should he mix in order to minimize his cost? [Hint: Let x be the fraction of each liter that is cheap paint and y be the fraction that is expensive paint.]

## CHEAP code (no reasoning)
```python
import sys
import numpy as np
from scipy.optimize import linprog

# Objective: minimize 0.3*x + 1.5*y
c = np.array([0.3, 1.5])

# Constraints:
# 1) x + y = 1
# 2) 50x + 90y >= 80(x + y)  ->  -30x + 10y >= 0  ->  -30x + 10y >= 0
A_eq = np.array([[1, 1]])
b_eq = np.array([1])

A_ub = np.array([[-30, 10]])   # inequality: -30x + 10y <= 0
b_ub = np.array([0])

bounds = [(0, None), (0, None)]

res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

if res.success:
    # Print only the optimal objective value
    print(f"{res.fun:.10g}")
else:
    print("No Best Solution")

```

## THINK reasoning (486 tokens)
We need to formulate linear optimization: minimize cost = 0.30 x + 1.50 y, where x+y=1 (fractions sum to 1). Quality constraint: 50 x + 90 y >= 80. Also x,y >=0. This is linear programming.

We can solve with scipy.optimize.linprog.

We need to print only optimal objective value. If infeasible or unbounded, print "No Best Solution".

We need to implement: objective vector c = [0.30, 1.50], constraints: A_ub? Let's do inequality: -x - y <= -1? Actually x+y=1, we can use equality constraint: A_eq = [[1,1]], b_eq=[1]. Quality: 50x+90y >=80 -> -50x -90y <= -80. So A_ub = [[-50,-90]], b_ub=[-80].

Also bounds: x>=0, y>=0. Use linprog with method='highs'.

If result.success True, print objective value result.fun. Else print "No Best Solution".

We should ensure we output as plain number. Use print(result.fun). Format: default prints maybe 0.30? Actually compute optimum: We need to find cheapest mix with quality >=80. Solve.

Compute: x+y=1. Want minimize cost. Since expensive paint cost more, we want minimal y. But quality constraint: 50x+90y >=80 -> 50(1-y)+90y >=80 -> 50-50y+90y >=80 -> 50+40y >=80 -> 40y >=30 -> y >= 0.75. So need at least 0.75 expensive paint. So x=0.25. Cost = 0.30*0.25 + 1.50*0.75 = 0.075 + 1.125 = 1.2. So objective value 1.2. Should print "1.2". Might print 1.200000? Acceptable. Let's just print with default.

Edge: Should we round? Just print result.fun.

Make sure to import numpy? Not necessary. Use SciPy. Provide code. Use try-except? Not needed.

We need to ensure SciPy installed. But typical environment.

Ok produce final answer.

## THINK code
```python
import sys
from scipy.optimize import linprog

# Objective coefficients: cost per liter
c = [0.30, 1.50]          # cheap paint, expensive paint

# Equality constraint: fractions sum to 1
A_eq = [[1, 1]]
b_eq = [1]

# Inequality constraint: quality >= 80
# 50*x + 90*y >= 80  ->  -50*x - 90*y <= -80
A_ub = [[-50, -90]]
b_ub = [-80]

# Bounds for x and y
bounds = [(0, None), (0, None)]

res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
              bounds=bounds, method='highs')

if res.success:
    # Print only the optimal objective value
    print(res.fun)
else:
    print("No Best Solution")

```

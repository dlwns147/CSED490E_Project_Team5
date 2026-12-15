# optibench-225 seed 1 (optibench) group FIXED
gold 112.50000 | CHEAP answer NBS | THINK answer 112.50000000000001

## Problem
Suppose you have 30 feet of fencing and want to fence in a rectangular garden next to a house. You want the largest possible garden, so you decide to use one wall of the house as a border and use the fencing for the other three sides. What should the dimensions of the rectangle be?

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Decision variables: width perpendicular to the house (x) and length along the house (y)
x = cp.Variable(nonneg=True)
y = cp.Variable(nonneg=True)

# Constraints: fencing for the three sides (2x + y = 30)
constraints = [2 * x + y == 30]

# Objective: maximize the area A = x * y
area = x * y
objective = cp.Maximize(area)

# Problem definition
prob = cp.Problem(objective, constraints)

# Solve the problem
try:
    prob.solve(solver=cp.SCS, verbose=False)
except Exception:
    print("No Best Solution")
    exit()

# Check if the solution is optimal
if prob.status not in ["optimal", "optimal_inaccurate"]:
    print("No Best Solution")
else:
    # Print only the optimal objective value
    print(prob.value)

```

## THINK reasoning (545 tokens)
We need to write a Python program that solves the optimization problem: maximize area of rectangle with one side along house, so we have two sides perpendicular to house, one side opposite house. Let x be width perpendicular to house, y be length parallel to house. Fencing used for three sides: two widths x each, and one length y. Total fence: 2x + y = 30. Maximize area A = x*y.

We can solve analytically: y = 30 - 2x. A(x) = x(30-2x) = 30x - 2x^2, derivative 30 - 4x = 0 => x = 7.5. Then y = 30 - 15 = 15. So dimensions: width 7.5 ft, length 15 ft, area 112.5 sq ft.

We need to write a program that solves this via a solver library. Let's choose cvxpy. It's convex: maximize quadratic. Use cvxpy. Or OR-Tools CP-SAT but that's integer. Use cvxpy. We'll formulate variable x,y >=0, constraint 2x+y==30. Objective maximize x*y. That's quadratic concave? x*y is not concave over non-negative? Actually product of two nonnegative variables is convex? Let's check: f(x,y)=xy is not concave or convex over positive orthant; it's neither. But we can express with second-order cone? It's not linear. But we can solve via quadratic programming with nonconvex? But cvxpy may not solve nonconvex. We could use sympy? But problem expects a solver. We can use scipy.optimize.minimize with bounds. Use unconstrained? But we have linear equality. Use minimize with negative area. Use SLSQP. That is fine.

Better: Use scipy.optimize.minimize with constraints. That is easy. Print optimal objective value (area). So program:

import scipy.optimize as opt

Define objective f(x) = -(x[0]*(30-2*x[0]))? Actually we can reduce dimension to one variable x. But we can use two variables with constraint.

Define x vector [x, y]. Constraint: 2*x[0]+x[1]-30=0. Bounds: x>=0. Use minimize with method='SLSQP'.

Compute optimum. Print area value.

Edge: Might be unbounded? No.

We should print only optimal objective value. That is area. So print area. Format maybe as float. Just print number.

We need to ensure if solver fails, print "No Best Solution".

Implement.

Let's write code.

## THINK code
```python
import sys
import numpy as np
from scipy.optimize import minimize

# Variables: x = width (perpendicular to house), y = length (parallel to house)
def objective(vars):
    x, y = vars
    return -(x * y)  # maximize area => minimize negative area

# Equality constraint: 2x + y = 30
cons = ({
    'type': 'eq',
    'fun': lambda vars: 2 * vars[0] + vars[1] - 30
})

# Bounds: x >= 0, y >= 0
bounds = ((0, None), (0, None))

# Initial guess
x0 = np.array([5.0, 20.0])

res = minimize(objective, x0, method='SLSQP', bounds=bounds, constraints=cons)

if res.success:
    area = -res.fun
    print(area)
else:
    print("No Best Solution")

```

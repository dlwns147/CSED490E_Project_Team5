# optibench-459 seed 3 (optibench) group FIXED
gold 164.5685424949238 | CHEAP answer 1.9999992554646808 | THINK answer 164.56854249492503

## Problem
You are designing a poster to contain a fixed area of 100 square inches, and have margins of 2 inches at the top and bottom and 1 inch at the sides. Find the ratio of vertical dimension to horizontal dimension of the printed area on the poster if you want to minimize the amount of posterboard needed.

## CHEAP code (no reasoning)
```python
import sys
import numpy as np
from scipy.optimize import minimize

# Objective: minimize poster area W*H
def objective(x):
    W, H = x
    return W * H

# Equality constraint: printed area = 100
def constraint(x):
    W, H = x
    return (W - 2) * (H - 4) - 100

# Bounds: dimensions must be larger than margins
bounds = [(2 + 1e-6, None), (4 + 1e-6, None)]  # W>2, H>4

# Initial guess
x0 = np.array([12.0, 12.0])

cons = ({'type': 'eq', 'fun': constraint})

res = minimize(objective, x0, method='SLSQP', bounds=bounds, constraints=cons)

if res.success:
    W_opt, H_opt = res.x
    print(H_opt / W_opt)  # ratio of vertical to horizontal
else:
    print("No Best Solution")

```

## THINK reasoning (1194 tokens)
We need to design a poster with fixed area of 100 square inches for printed area. Margins: top and bottom 2 inches each, sides 1 inch each. So total poster dimensions: horizontal width = printed width + 2*1 = printed width + 2. Vertical height = printed height + 2*2 = printed height + 4. The area of poster = (printed width + 2)*(printed height + 4). We need to minimize poster area subject to printed area = 100. Print ratio of vertical to horizontal dimension of printed area. Actually the problem: "Find the ratio of vertical dimension to horizontal dimension of the printed area on the poster if you want to minimize the amount of posterboard needed." So we need to minimize poster area subject to printed area = 100. Then compute ratio printed height / printed width.

This is continuous optimization with nonlinear objective. It's a nonlinear programming problem. We can use cvxpy with second-order cone? The objective is product of two linear functions. This is a bilinear objective. It's not convex. But we can transform: Let w, h be printed width and height. Constraints: w*h = 100. Minimize (w+2)*(h+4). This is a nonlinear optimization but we can solve analytically: We can express h = 100/w. Then objective f(w) = (w+2)*(100/w+4) = (w+2)*(100/w + 4). Expand: = (w+2)*(100/w) + (w+2)*4 = 100*(w+2)/w + 4w + 8. Simplify: 100 + 200/w + 4w + 8 = 108 + 4w + 200/w. So minimize 4w + 200/w. Derivative: 4 - 200/w^2 = 0 => 4 = 200/w^2 => w^2 = 50 => w = sqrt(50) = 5*sqrt(2) ≈ 7.071. Then h = 100 / w = 100 / (5 sqrt2) = 20 / sqrt2 = 10 sqrt2 ≈ 14.142. Ratio h/w = (10 sqrt2) / (5 sqrt2) = 2. So ratio is 2. So answer: 2. But we need to output only optimal objective value? Wait problem statement: "Print ONLY the optimal objective value." It says: "Print ONLY the optimal objective value." But earlier question: "Find the ratio of vertical dimension to horizontal dimension of the printed area on the poster if you want to minimize the amount of posterboard needed." However final instruction says to print only the optimal objective value. That is contradictory. But the final instruction is the one to follow for the program. So we need to print optimal objective value, which is minimal poster area. Compute minimal poster area: (w+2)*(h+4). Compute w= sqrt(50)=5*sqrt2. h = 100/w = 10*sqrt2. Then poster area: (5 sqrt2 + 2)*(10 sqrt2 + 4). Let's compute numeric: sqrt2 ≈ 1.414213562. 5 sqrt2 ≈ 7.071067811. +2 => 9.071067811. 10 sqrt2 ≈ 14.14213562 +4 => 18.14213562. Multiply: 9.071067811*18.14213562 ≈ 164.522... Let's compute precisely: 9.071067811*18.14213562 =? 9.071067811*18 = 163.260... plus 9.071067811*0.14213562 = 1.289... sum ~164.55. Let's compute accurately: 9.071067811 * 18.14213562 = 164.522... We'll compute using Python. But we need to print optimal objective value. Should we print as float? Probably numeric value. Let's compute with high precision: Use Python to compute. We'll produce result. Also we need to solve via solver library. We can use cvxpy with nonlinear? cvxpy cannot handle product constraints. But we can solve via scipy.optimize: minimize f(w) subject to w>0 and h=100/w. We can use optimize.minimize_scalar on w. Or use two variables with constraint w*h=100. But easier: use optimize.minimize with constraint. Provide objective: (w+2)*(h+4). Constraints: w*h=100, w>0, h>0. Use SLSQP. Then print objective. Let's do that. Or use sympy to solve analytically. But requirement: "Write a complete Python 3 program that formulates this problem and solves it with a suitable solver library". So we should use a solver library, e.g., scipy.optimize. We'll use minimize with constraints.

Let's code: from scipy.optimize import minimize. Define objective function f(x) where x[0]=w, x[1]=h. f = (w+2)*(h+4). Constraints: w*h-100=0. Bound: w>0, h>0. Use SLSQP. Then print f(x). Use rounding? Print numeric as default. If infeasible/unbounded, print "No Best Solution". But it's feasible.

Implement. Use initial guess w=10, h=10. Solve. Then print f(x). Ensure minimal. Could also use analytical solution. But we must use solver library. So do that.

Edge: solver may converge. Use tol. Print objective to e.g. 10 decimal places? Just print the float.

Let's produce code.

## THINK code
```python
import sys
import numpy as np
from scipy.optimize import minimize

def main():
    # Variables: w = printed width, h = printed height
    # Objective: minimize poster area (w+2)*(h+4)
    # Constraint: w * h = 100, w > 0, h > 0
    def objective(x):
        w, h = x
        return (w + 2.0) * (h + 4.0)

    cons = ({
        'type': 'eq',
        'fun': lambda x: x[0] * x[1] - 100.0
    })

    bounds = [(1e-8, None), (1e-8, None)]  # enforce positivity

    # Initial guess
    x0 = np.array([7.0, 14.0])

    res = minimize(objective, x0, method='SLSQP', bounds=bounds,
                   constraints=cons, options={'ftol': 1e-12, 'disp': False})

    if not res.success:
        print("No Best Solution")
        return

    # Compute optimal objective value
    opt_val = objective(res.x)

    # Print only the optimal objective value
    print(opt_val)

if __name__ == "__main__":
    main()

```

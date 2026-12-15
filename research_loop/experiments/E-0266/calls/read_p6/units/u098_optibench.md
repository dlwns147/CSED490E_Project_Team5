# optibench-564 seed 2 (optibench) group FIXED
gold 125.0 | CHEAP answer NBS | THINK answer 125.0

## Problem
A company is planning to optimize its energy consumption by investing in three types of renewable energy sources: Solar, Wind, and Hydro. The company aims to balance cost efficiency with environmental impact. The company has a budget of $150,000 for energy investments. The company aims to produce at least 360 units of energy in total. The company wants to ensure that at least 100 units of energy come from each source. The cost of producing one unit of solar energy is $500, wind energy is $300, and hydro energy is $400. The environmental impact score for producing one unit of solar energy is 3, wind energy is 2, and hydro energy is 4. The company wants to minimize the Cost-Impact ratio of the investment. (The Cost-Impact ratio is defined as the total cost of energy production divided by the total environmental impact score.)

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Decision variables: units of solar, wind, hydro
S = cp.Variable(nonneg=True)
W = cp.Variable(nonneg=True)
H = cp.Variable(nonneg=True)

# Auxiliary variable for the cost‑impact ratio
t = cp.Variable()

# Parameters
cost = cp.Parameter(3, value=[500, 300, 400])        # cost per unit
impact = cp.Parameter(3, value=[3, 2, 4])           # impact per unit
budget = 150000
min_energy = 360
min_each = 100

# Total cost and impact
total_cost = cp.sum(cp.multiply(cost, cp.vstack([S, W, H])))
total_impact = cp.sum(cp.multiply(impact, cp.vstack([S, W, H])))

# Constraints
constraints = [
    total_cost <= budget,
    S + W + H >= min_energy,
    S >= min_each,
    W >= min_each,
    H >= min_each,
    # Fractional objective transformation:
    total_cost <= t * total_impact,
    total_impact >= 1   # normalizing constraint
]

# Problem
prob = cp.Problem(cp.Minimize(t), constraints)

try:
    prob.solve(solver=cp.SCS, verbose=False)
    if prob.status in ["infeasible", "unbounded"]:
        print("No Best Solution")
    else:
        # Output only the optimal objective value
        print(round(t.value, 6))
except Exception:
    print("No Best Solution")

```

## THINK reasoning (1440 tokens)
We need to formulate an optimization problem: variables: x_solar, x_wind, x_hydro units of energy. Constraints: cost budget <=150000, energy total >=360, each >=100. Minimize cost-impact ratio = total cost / total impact. Total cost = 500 x_solar + 300 x_wind + 400 x_hydro. Total impact = 3 x_solar + 2 x_wind + 4 x_hydro. We want to minimize ratio.

This is a fractional objective: minimize C/I. This can be turned into a linear fractional programming problem. We can solve via linear programming by introducing scaling variable t, minimize t subject to C <= t I, and other constraints. Equivalent: minimize t, subject to C - t I <=0. But t is variable. The constraint is nonlinear because t * I. However we can linearize by using a trick: because I >0, we can fix something? Another approach: solve via linear programming using variable substitution: minimize C/I. Since all variables are continuous, we can use cvxpy to solve fractional programming as a convex problem: minimize C/I is not convex? But we can convert to equivalent: minimize C subject to I >= 1? Wait ratio minimization can be solved via Dinkelbach's algorithm: iterative solving of paramized linear program: minimize C - lambda * I. For each lambda, solve linear program minimize C - lambda I, then update lambda = C/I. That is doable.

But easier: we can solve by enumerating? But we can use linear programming with epigraph transformation: minimize t, subject to C <= t I, I >= epsilon >0. This is linear if we treat t as variable and I as variable? But t*I is product of variable t and I. Not linear. So can't.

Better: use cvxpy's ability to solve convex fractional programming? Actually ratio minimization is quasi-convex if numerator and denominator linear and denominator positive. This can be solved by using cvxpy's "Minimize(C/I)" with cvxpy's "QuasiConvex" maybe? Let's check: cvxpy supports "Minimize(C/I)"? Not directly. But we can use cvxpy's "Minimize(C/I)" as a convex function? The ratio of two affine functions is convex if denominator is positive? Not exactly; it's quasi-convex but not convex. But cvxpy can handle it via "Minimize(C/I)" as a convex function? I think cvxpy cannot directly handle that. But we can use Dinkelbach algorithm.

Alternatively, we can solve directly by enumerating possible integer? but variables continuous.

Let's use Dinkelbach algorithm: iterate:

Initialize lambda=0. Solve linear program minimize C - lambda I subject to constraints. Get solution values x. Compute new lambda = C/I. Repeat until |C - lambda I| < tolerance.

Because objective linear, we can use scipy.optimize linprog. But we need to solve linear program with linear objective coefficients: objective = c - lambda * d, where c = [500,300,400], d=[3,2,4] (impact coefficients). So objective vector = c - lambda * d.

Constraints: cost <= 150000? Actually cost budget constraint: total cost <=150000. So linear: 500 x_solar + 300 x_wind + 400 x_hydro <=150000.

Energy total >=360: x_solar + x_wind + x_hydro >=360.

Each >=100.

Also variables >=0.

We also need I > 0: but constraints ensure each >=100, so I >= (3+2+4)*100=900>0.

Thus we can run Dinkelbach.

Implementation details: Use scipy.optimize.linprog with method='highs'.

Iteration until improvement small.

Edge cases: infeasible? But constraints may be feasible? Let's check feasibility: min energy each 100, so total 300 units. But need 360 units, so we need additional 60 units. Since each variable can increase, feasible. Cost: each at least 100 units cost: 500*100 + 300*100 + 400*100 = 50000+30000+40000=120000. Budget 150000, so feasible. So solution exists.

We need to compute optimal ratio.

We can also solve directly using linear fractional programming with cvxpy? Actually we can solve via cvxpy's "Minimize((cost)/(impact))" using "cvxpy.Problem" with objective function as "cvxpy.Minimize(cost/impact)". According to cvxpy docs, division of two affine expressions results in a convex function? I think ratio of linear positive function is quasi-convex but not convex. But cvxpy can handle it using "Minimize(cost/impact)" as a convex problem? The solver might treat as a convex problem if denominator positive. I think cvxpy can handle it because it's a special case: it uses "cvxpy" to transform into a convex problem? But I'm not entirely sure. However, we can test: In cvxpy, dividing an affine expression by another affine expression is not automatically recognized as convex. But you can use "cvxpy.Minimize(cost/impact)" and it will raise error: "The expression is not convex." So we can't rely on that.

Thus Dinkelbach with linprog is good.

Implementation steps:

- Import numpy, scipy.optimize.

- Define arrays.

- Initialize lambda=0.

- Set tolerance eps=1e-6.

- For iteration in range(max_iter):

  - Solve linear program: objective = c - lambda*d

  - Use constraints: A_ub: [cost coefficients], b_ub: [budget].

    Also energy constraint: -1 * [1,1,1] <= -360? Actually we need >=360. So we can use A_ub: -[1,1,1] <= -360. Equivalent to -x <= -360 -> x >=360.

  - Bounds: each variable >=100.

  - Solve.

  - If infeasible: print "No Best Solution".

  - Get solution x.

  - Compute C = dot(c,x), I = dot(d,x).

  - Compute new_lambda = C/I.

  - If abs(C - lambda*I) <= eps: break.

  - lambda = new_lambda.

- After loop, objective value = C/I.

- Print value with maybe 6 decimal places? Problem says "Print ONLY the optimal objective value." So just print numeric value. We can format with default.

- If infeasible or unbounded: print "No Best Solution".

We need to check if linprog can handle unbounded? But we have bounds and constraints.

Edge: If solution not found due to unbounded? But with bounds, no unbounded.

Implementation details: Use method='highs'.

Now produce final code.

## THINK code
```python
import sys
import numpy as np
from scipy.optimize import linprog

# Coefficients
c = np.array([500, 300, 400])   # cost per unit
d = np.array([3,   2,   4])     # impact per unit

# Bounds: each source at least 100 units
bounds = [(100, None), (100, None), (100, None)]

# Inequality constraints: cost <= 150000
A_ub = [c]
b_ub = [150000]

# Energy constraint: x1 + x2 + x3 >= 360  ->  -x1 - x2 - x3 <= -360
A_ub.append([-1, -1, -1])
b_ub.append(-360)

A_ub = np.array(A_ub)
b_ub = np.array(b_ub)

# Dinkelbach's algorithm
lam = 0.0
tol = 1e-9
max_iter = 1000

for _ in range(max_iter):
    # Objective: minimize c - lambda*d
    obj = c - lam * d
    res = linprog(obj, A_ub=A_ub, b_ub=b_ub, bounds=bounds,
                  method='highs', options={'presolve': True})
    if res.status != 0:
        print("No Best Solution")
        sys.exit(0)

    x = res.x
    C = c @ x
    I = d @ x

    # Avoid division by zero (should not happen)
    if I <= 0:
        print("No Best Solution")
        sys.exit(0)

    new_lam = C / I
    if abs(C - lam * I) < tol:
        break
    lam = new_lam

# Final optimal ratio
optimal_ratio = C / I
print(optimal_ratio)

```

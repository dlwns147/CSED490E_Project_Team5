# optibench-399 seed 1 (optibench) group FIXED
gold 6618.1818299999995 | CHEAP answer NBS | THINK answer 6618.181818181818

## Problem
An investor has $70,000 to divide among several investment instruments. The returns for municipal bonds, CDs, t-bills, and growth stocks are given in the following Table. The investor must adhere to specific guidelines for the investment distribution: 1. No more than 20% in municipal bonds. 2. Investment in CDs should not exceed the other three alternatives. 3. At least 30% invested in t-bills and CDs. 4. More should be invested in CDs and t-bills than in municipal bonds and growth stocks by a ratio of 1.2 to 1. 5. All $70,000 should be invested. Formulate an LP to maximize the profit.

Table (Investment returns for each instrument):
| Investment Instrument | Return Rate |
| --------------------- | ----------- |
| Municipal Bonds       | 8.5%        |
| CDs                   | 5%          |
| T-bills               | 6.5%        |
| Growth Stocks         | 13%         |

## CHEAP code (no reasoning)
```python
import cvxpy as cp

# Total capital
total = 70000.0

# Decision variables
x_muni = cp.Variable(nonneg=True)   # municipal bonds
x_cd   = cp.Variable(nonneg=True)   # CDs
x_tb   = cp.Variable(nonneg=True)   # t‑bills
x_stock = cp.Variable(nonneg=True)  # growth stocks

# Objective: maximize profit
objective = cp.Maximize(
    0.085 * x_muni + 0.05 * x_cd + 0.065 * x_tb + 0.13 * x_stock
)

# Constraints
constraints = [
    # 1. No more than 20% in municipal bonds
    x_muni <= 0.20 * total,
    # 2. Investment in CDs should not exceed the other three alternatives
    x_cd <= x_muni + x_tb + x_stock,
    # 3. At least 30% invested in t‑bills and CDs
    x_tb + x_cd >= 0.30 * total,
    # 4. More should be invested in CDs and t‑bills than in municipal bonds and growth stocks by a ratio of 1.2 to 1
    x_cd + x_tb >= 1.2 * (x_muni + x_stock),
    # 5. All $70,000 should be invested
    x_muni + x_cd + x_tb + x_stock == total
]

# Problem definition
prob = cp.Problem(objective, constraints)

# Solve
try:
    prob.solve(solver=cp.GLPK, verbose=False)
    if prob.status in ["optimal", "optimal_inaccurate"]:
        print(prob.value)
    else:
        print("No Best Solution")
except Exception:
    print("No Best Solution")

```

## THINK reasoning (1485 tokens)
We need to formulate LP maximizing profit. Variables: amount invested in each instrument (x1 municipal, x2 CDs, x3 T-bills, x4 growth). Sum = 70,000. Returns: 0.085, 0.05, 0.065, 0.13. Constraints:

1. No more than 20% in municipal bonds: x1 <= 0.20*70,000 = 14,000.

2. Investment in CDs should not exceed the other three alternatives: x2 <= x1 + x3 + x4? Wait "investment in CDs should not exceed the other three alternatives." Means amount in CDs <= sum of other three? Could also mean not exceed each individually? Likely sum of others. So x2 <= x1 + x3 + x4.

3. At least 30% invested in t-bills and CDs: x2 + x3 >= 0.30*70,000 = 21,000.

4. More should be invested in CDs and t-bills than in municipal bonds and growth stocks by a ratio of 1.2 to 1. Means (x2 + x3) = 1.2 * (x1 + x4). Or at least? "More ... by a ratio of 1.2 to 1." That implies equality? Usually ratio constraint: (x2+x3) / (x1+x4) = 1.2. We'll implement equality: x2 + x3 == 1.2*(x1 + x4).

5. All $70k invested: sum = 70,000.

All variables nonnegative.

Objective maximize profit: 0.085*x1 + 0.05*x2 + 0.065*x3 + 0.13*x4.

This is linear. We'll use OR-Tools pywraplp.

Check feasibility: Let's solve manually maybe.

Let s = x1 + x4. Then x2 + x3 = 1.2 s.

Also x2 + x3 >= 21,000, but 1.2 s >= 21,000 -> s >= 17,500.

Also sum: x1 + x2 + x3 + x4 = 70,000 -> s + 1.2 s = 2.2 s = 70,000 -> s = 31,818.1818. Then x2 + x3 = 38,181.8182. Check x2+x3 >= 21k satisfied.

Now x1 <= 14,000. Also x2 <= x1 + x3 + x4 = x1 + (x2 + x3) - x2 + x4? Wait x3 unknown. But we can find x2 upper bound: x2 <= x1 + x3 + x4. Since x1 + x3 + x4 = 70,000 - x2. So inequality becomes x2 <= 70,000 - x2 -> 2x2 <= 70,000 -> x2 <= 35,000. So not restrictive.

Also nonnegativity.

We need to allocate amounts to maximize profit. Since growth stocks highest return 13%, municipal 8.5, t-bills 6.5, CDs 5%. To maximize profit, we want as much in growth stocks as possible, but constraints restrict.

Given ratio constraint, we can express x1 + x4 = s = 31,818.18. To maximize profit, we want as much of this s to be in growth stocks (x4) because higher return. So set x1 minimal (subject to <= 14,000). Also x1 >= 0. So we set x1 = 0? But ratio uses x1 + x4. If x1=0, x4 = 31,818.18. That seems okay. Check other constraints: x1 <= 14,000 satisfied. x2 + x3 = 38,181.818. Need x2 + x3 >= 21k satisfied. Also x2 <= sum of others? x2 <= 70,000 - x2 -> same bound 35k. No issue.

Thus optimum likely at x1=0, x4=31,818.18, and allocate x2 + x3 = 38,181.818. Among x2 and x3, returns 5% vs 6.5%. So maximize profit by allocating all to t-bills (higher return). But check constraint 2: x2 <= other three sum. At x1=0, x4=31,818, x3=38,181.818, x2=0. Then x2 <= 70,000 - x2 -> 0 <= 70k true. So feasible. Also at least 30% in t-bills and CDs: x2 + x3 = 38,181 >21k. So feasible.

Thus optimal: x1=0, x2=0, x3=38,181.818, x4=31,818.182. Profit: 0.085*0 + 0.05*0 + 0.065*38181.818 + 0.13*31818.182 = 0.065*38181.818 = 2,482.2727 + 0.13*31818.182 = 4,136.3636 -> total = 6,618.6363.

But maybe we can increase profit by reducing x1 >0 and increasing x2? Wait x1 is low return; maybe we could shift some from x4 to x1 to satisfy ratio? Ratio uses sum s; if we increase x1, s stays same? Actually s fixed by ratio and total sum. If we increase x1, we must decrease x4 to keep s constant. Since x1 has lower return, that would reduce profit. So best to minimize x1.

Also could we increase x2 and reduce x3? But x3 has higher return than x2. So set x2=0, x3=38,181.818.

Thus optimum profit as above.

Check if any other constraints restrict x3? No.

Thus solution feasible and bounded.

Now code: use pywraplp. Variables: x1,x2,x3,x4. Add constraints. Solve. Print objective value formatted? The instruction: "Print ONLY the optimal objective value." So just print number. Should we format to some decimals? Not specified. We'll print as float with maybe 6 decimals. But can just print value.

We'll compute objective from model's objective value. But OR-Tools gives objective value from solver. We'll output as float.

Edge: solver may produce rational or approximate. We'll print with default str. Should we round? Not specified. We'll just print as is.

Also if no optimal solution: print "No Best Solution".

Check solver status: status = solver.Solve(). If status == pywraplp.Solver.OPTIMAL: print. Else: print No Best Solution.

Make sure to import from ortools.linear_solver import pywraplp.

Let's produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver with the SCIP backend
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: amounts invested in each instrument (in dollars)
    x_muni = solver.NumVar(0, solver.infinity(), 'Municipal')
    x_cd   = solver.NumVar(0, solver.infinity(), 'CD')
    x_tb   = solver.NumVar(0, solver.infinity(), 'TBill')
    x_stock = solver.NumVar(0, solver.infinity(), 'GrowthStock')

    # Total investment constraint
    solver.Add(x_muni + x_cd + x_tb + x_stock == 70000)

    # 1. No more than 20% in municipal bonds
    solver.Add(x_muni <= 0.20 * 70000)

    # 2. Investment in CDs should not exceed the other three alternatives
    solver.Add(x_cd <= x_muni + x_tb + x_stock)

    # 3. At least 30% invested in t-bills and CDs
    solver.Add(x_cd + x_tb >= 0.30 * 70000)

    # 4. More invested in CDs and t-bills than in municipal bonds and growth stocks by a ratio of 1.2 to 1
    #    (x_cd + x_tb) = 1.2 * (x_muni + x_stock)
    solver.Add(x_cd + x_tb == 1.2 * (x_muni + x_stock))

    # Objective: maximize profit
    profit = (0.085 * x_muni +
              0.05  * x_cd +
              0.065 * x_tb +
              0.13  * x_stock)
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

# optibench-72 seed 2 (optibench) group FIXED
gold 55333.33333333333 | CHEAP answer 1660000.0 | THINK answer 55333.333333

## Problem
A tech company is planning to launch five new software products: AppX, AppY, AppZ, AppW, and AppV. They need to decide how many development teams to allocate to each product for the upcoming quarter. For product APPY, the Estimated Revenue per Team is $150,000, the Development Cost per Team is $80,000, and the Marketing Cost per Team is $30,000. For product APPZ, the Estimated Revenue per Team is $200,000, the Development Cost per Team is $100,000, and the Marketing Cost per Team is $40,000. For product APPW, the Estimated Revenue per Team is $120,000, the Development Cost per Team is $70,000, and the Marketing Cost per Team is $25,000. For product APPV, the Estimated Revenue per Team is $180,000, the Development Cost per Team is $90,000, and the Marketing Cost per Team is $35,000. The company wants to maximize the average net profit per team. The company has a total of 30 development teams available for the quarter. Due to market research, the company knows that AppX must have at least twice as many development teams as AppY. The company has a budget of $2,500,000 for marketing costs for the quarter. The company wants to ensure that each product has at least one team working on it. For product APPX, the Estimated Revenue per Team is $100,000, the Development Cost per Team is $60,000, and the Marketing Cost per Team is $20,000.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Data
    products = ['APPX', 'APPY', 'APPZ', 'APPW', 'APPV']
    revenue = {'APPX':100000, 'APPY':150000, 'APPZ':200000,
               'APPW':120000, 'APPV':180000}
    dev_cost = {'APPX':60000, 'APPY':80000, 'APPZ':100000,
                'APPW':70000, 'APPV':90000}
    marketing_cost = {'APPX':20000, 'APPY':30000, 'APPZ':40000,
                      'APPW':25000, 'APPV':35000}
    profit_per_team = {p: revenue[p]-dev_cost[p]-marketing_cost[p] for p in products}

    # Variables: number of teams per product (integer)
    x = {p: solver.IntVar(1, 30, p) for p in products}

    # Total teams constraint
    solver.Add(solver.Sum([x[p] for p in products]) == 30)

    # Marketing budget constraint
    solver.Add(solver.Sum([marketing_cost[p] * x[p] for p in products]) <= 2500000)

    # AppX >= 2 * AppY
    solver.Add(x['APPX'] >= 2 * x['APPY'])

    # Objective: maximize total net profit
    objective = solver.Sum([profit_per_team[p] * x[p] for p in products])
    solver.Maximize(objective)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (1418 tokens)
We need to write a Python program that sets up and solves an optimization problem: allocate integer number of development teams to each product (AppX, AppY, AppZ, AppW, AppV). Variables: x_X, x_Y, x_Z, x_W, x_V >=1 integer. Total teams sum <=30 (exactly 30? says total of 30 development teams available for quarter. Usually that's sum <= 30; but also each product at least one team. We'll use <=30.

Constraints:

- x_X >= 2 * x_Y (at least twice as many teams as Y). Actually "AppX must have at least twice as many development teams as AppY." So x_X >= 2 * x_Y.

- Marketing budget: sum over products of (Marketing Cost per Team) * x_product <= 2,500,000.

- Each product at least one team: x_X, x_Y, x_Z, x_W, x_V >=1.

Objective: maximize average net profit per team. Net profit per team for each product: revenue - development cost - marketing cost. Let's compute:

AppX: 100k - 60k - 20k = 20k
AppY: 150k - 80k - 30k = 40k
AppZ: 200k - 100k - 40k = 60k
AppW: 120k - 70k - 25k = 25k
AppV: 180k - 90k - 35k = 55k

Average net profit per team = (sum_i (profit_i * x_i)) / (sum_i x_i). Since sum_i x_i <= 30, but we want average per team across all teams. Because sum_i x_i variable, maximizing average is a fractional objective. Equivalent to maximizing total profit / total teams. Since total teams <=30, but we want average, we might want to use all teams? Let's analyze: The objective function is fractional: maximize (pX*xX + pY*xY + pZ*xZ + pW*xW + pV*xV) / (xX + xY + xZ + xW + xV). This is a fractional objective that can be transformed into a linear objective using Dinkelbach's algorithm or by scaling: maximize numerator subject to denominator fixed? Since denominator variable, we cannot simply scale. But we can transform: maximize average profit per team is equivalent to maximize total profit given that we must allocate all 30 teams? Wait, if we can choose fewer than 30 teams, we might skip low-profit products to raise average. But each product must have at least one team, so at least 5 teams used. The marketing budget may also restrict usage. So we can choose between 5 and 30 teams. Since average profit per team increases with higher profit per team, we might allocate all 30 teams to the highest profit per team product within constraints. But there is constraint x_X >= 2 x_Y and marketing budget. So it's a mixed integer nonlinear fractional objective. We can solve by integer programming with linear objective using Dinkelbach's algorithm or by enumerating denominator.

Simpler: Because denominator is integer between 5 and 30, we can solve for each possible total team count T, and maximize total profit subject to sum = T. Then compute average = total profit / T. Choose best T. Since T small range, we can just brute force solve an integer linear programming for each T. That's fine.

We can use OR-Tools CP-SAT or pywraplp. Let's use OR-Tools CP-SAT because it's good for integer linear constraints. But CP-SAT is discrete; but we need linear objective; we can use CP-SAT with linear objective. We'll solve for each T.

Approach: For T from 5 to 30: create model; add constraints sum x_i == T; add others. Solve maximize total profit. Keep best average. But we also need to respect marketing budget. The solver may produce optimum for each T; we record best average and best objective. At the end, print best average net profit per team. But the problem says "Print ONLY the optimal objective value." That could be the average net profit per team or maybe the objective value: "average net profit per team". So we print that value. Format? Just number? Probably print as integer or float. They didn't specify rounding. We'll print as integer if it's integer else as float. Let's print as integer if close to integer.

Edge: If infeasible for all T? maybe no feasible solution. Then print "No Best Solution".

Let's implement:

- Use OR-Tools CP-SAT: from ortools.sat.python import cp_model.

- For each T, create model, variables: xX, xY, xZ, xW, xV int >=1.

- Constraint: sum == T.

- xX >= 2*xY.

- Marketing budget: 20000*xX + 30000*xY + 40000*xZ + 25000*xW + 35000*xV <= 2500000.

- Objective: maximize total profit: 20000*xX + 40000*xY + 60000*xZ + 25000*xW + 55000*xV.

- Solve with solver. Use model.NewIntVar(1, T, 'xX') etc. Upper bound: T.

- Use solver parameters: maybe set time limit. But small.

- For each T, store best objective and average. Keep best average.

- After loop, if best average None: print "No Best Solution" else print best average.

Potential fractional: average = best_total_profit / T. That might be decimal. Print as float with maybe 6 decimals? The problem didn't specify. We'll print as integer if it's integer else as float with maybe 6 decimal places. Use round? Let's just print float with default printing; but that may produce scientific notation. Safer: print with `print(f"{best_avg:.6f}".rstrip('0').rstrip('.'))`. That prints up to 6 decimals, trimmed.

Edge: The solver may find multiple solutions for same T, but we only need best objective.

Let's code.

Also, we need to check if there is any feasible solution for given T. If solver status is cp_model.OPTIMAL or cp_model.FEASIBLE, we consider.

If no feasible for all T, print "No Best Solution".

Let's implement.

We also need to consider that the objective is maximizing average. We can compute average after solving each T.

Potential improvement: The maximum average likely occurs at max T or near. But we brute force.

Implementation details: Use cp_model.CpSolver().

Set `solver.parameters.max_time_in_seconds = 5` maybe.

Let's produce final code.

## THINK code
```python
# -*- coding: utf-8 -*-
"""
Optimal team allocation for 5 products to maximize average net profit per team.
"""

from ortools.sat.python import cp_model

# Product data
products = {
    'X': {'rev': 100_000, 'dev': 60_000,  'mkt': 20_000},
    'Y': {'rev': 150_000, 'dev': 80_000,  'mkt': 30_000},
    'Z': {'rev': 200_000, 'dev': 100_000, 'mkt': 40_000},
    'W': {'rev': 120_000, 'dev': 70_000,  'mkt': 25_000},
    'V': {'rev': 180_000, 'dev': 90_000,  'mkt': 35_000}
}

# Net profit per team for each product
profit = {k: p['rev'] - p['dev'] - p['mkt'] for k, p in products.items()}
mkt_cost = {k: p['mkt'] for k, p in products.items()}

# Solver parameters
total_teams_available = 30
marketing_budget = 2_500_000

best_avg = None
best_total_profit = None
best_T = None

# Try all possible total team counts from 5 (one per product) to 30
for T in range(5, total_teams_available + 1):
    model = cp_model.CpModel()

    # Decision variables: number of teams for each product
    x = {k: model.NewIntVar(1, T, f"x_{k}") for k in products}

    # Total teams constraint
    model.Add(sum(x.values()) == T)

    # Marketing budget constraint
    model.Add(
        sum(mkt_cost[k] * x[k] for k in products) <= marketing_budget
    )

    # AppX must have at least twice as many teams as AppY
    model.Add(x['X'] >= 2 * x['Y'])

    # Objective: maximize total profit
    total_profit = sum(profit[k] * x[k] for k in products)
    model.Maximize(total_profit)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 5.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        current_total_profit = solver.Value(total_profit)
        current_avg = current_total_profit / T
        if best_avg is None or current_avg > best_avg:
            best_avg = current_avg
            best_total_profit = current_total_profit
            best_T = T

# Output
if best_avg is None:
    print("No Best Solution")
else:
    # Format: print as integer if no fractional part, otherwise up to 6 decimals
    if abs(best_avg - round(best_avg)) < 1e-6:
        print(int(round(best_avg)))
    else:
        print(f"{best_avg:.6f}".rstrip('0').rstrip('.'))

```

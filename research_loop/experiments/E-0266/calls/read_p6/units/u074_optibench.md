# optibench-228 seed 2 (optibench) group FIXED
gold 55333.33333333333 | CHEAP answer 1660000.0 | THINK answer 55333.333333333336

## Problem
A tech company is planning to launch five new software products: AppX, AppY, AppZ, AppW, and AppV. They need to decide how many development teams to allocate to each product for the upcoming quarter. The Estimated Revenue per Team, Development Cost per Team, and Marketing Cost per Team for each product are given in the following Table.

| Product | Estimated Revenue per Team | Development Cost per Team | Marketing Cost per Team |
|---------|----------------------------|---------------------------|-------------------------|
| AppX    | $100,000                   | $60,000                   | $20,000                 |
| AppY    | $150,000                   | $80,000                   | $30,000                 |
| AppZ    | $200,000                   | $100,000                  | $40,000                 |
| AppW    | $120,000                   | $70,000                   | $25,000                 |
| AppV    | $180,000                   | $90,000                   | $35,000                 |

The company has a total of 30 development teams available for the quarter. Due to market research, the company knows that AppX must have at least twice as many development teams as AppY. The company has a budget of $2,500,000 for marketing costs for the quarter. The company wants to ensure that each product has at least one team working on it. The company wants to maximize the average net profit per team.

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
import sys
from ortools.linear_solver import pywraplp

def main():
    # Data
    products = ["AppX", "AppY", "AppZ", "AppW", "AppV"]
    revenue = {"AppX":100000, "AppY":150000, "AppZ":200000,
               "AppW":120000, "AppV":180000}
    dev_cost = {"AppX":60000, "AppY":80000, "AppZ":100000,
                "AppW":70000, "AppV":90000}
    mkt_cost = {"AppX":20000, "AppY":30000, "AppZ":40000,
                "AppW":25000, "AppV":35000}

    # Solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables: number of teams per product (integer)
    x = {}
    for p in products:
        x[p] = solver.IntVar(1, solver.infinity(), f"x_{p}")

    # Constraints
    solver.Add(solver.Sum([x[p] for p in products]) == 30)

    solver.Add(x["AppX"] >= 2 * x["AppY"])

    solver.Add(solver.Sum([mkt_cost[p] * x[p] for p in products]) <= 2500000)

    # Objective: maximize total net profit
    net_profit_per_team = {p: revenue[p] - dev_cost[p] - mkt_cost[p] for p in products}
    objective = solver.Sum([net_profit_per_team[p] * x[p] for p in products])
    solver.Maximize(objective)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (2479 tokens)
We need to parse: 5 products, each has variable number of teams, integer? Development teams, presumably integer. Maximize average net profit per team. Net profit per team = Estimated Revenue per Team - Development Cost per Team - Marketing Cost per Team. For each product, net profit per team is fixed: compute.

Compute net profit per team:

AppX: 100k - 60k - 20k = 20k
AppY: 150k - 80k - 30k = 40k
AppZ: 200k - 100k - 40k = 60k
AppW: 120k - 70k - 25k = 25k
AppV: 180k - 90k - 35k = 55k

Goal: maximize average net profit per team across all teams.

Let x_i be number of teams for product i. We have constraints:
- x_i >= 1 integer
- sum x_i <= 30? Actually they have 30 teams available. They might allocate all? Usually use exactly 30 teams. The statement: "The company has a total of 30 development teams available for the quarter." Typically means cannot exceed 30, but could use fewer? But they want maximize average net profit per team; using fewer teams might increase average if some products have negative net profit. But all products have positive net profit per team. So adding more teams always increases total profit but average may be affected. Let's think: average net profit per team = (sum over i of x_i * profit_i) / (sum x_i). Since all profit_i > 0, average is weighted average of profit_i. The maximum average would be achieved by allocating all teams to the product with highest profit per team, i.e., AppZ (60k). But constraints: at least one team each product, and AppX >= 2*AppY. So we need to allocate at least 5 teams (one each). Then we have 25 remaining teams to distribute.

To maximize average, we want to allocate as many teams as possible to product with highest profit per team, subject to constraints. The constraint AppX >= 2*AppY ties them. To maximize average, we might set Y minimal, X minimal but satisfying constraint. Since X >= 2Y. To minimize number of teams on low profit products, we set Y = 1 (minimum) and X = 2. That satisfies. Then we have 1 team each for Z, W, V also 1 each. That uses 1+2+1+1+1 = 6 teams. Wait we had 5 products: X=2, Y=1, Z=1, W=1, V=1 uses 6 teams. We have 30 total, leaving 24 teams to allocate. We should allocate them to the highest profit product Z (60k). That yields average: total profit = 2*20k + 1*40k + 24*60k + 1*25k + 1*55k = 40k + 40k + 1.44M + 25k + 55k = 1.99M? Let's compute: 40+40=80k, +1,440k=1,520k, +25k=1,545k, +55k=1,600k. Actually 80k + 1,440k = 1,520k. +25k = 1,545k. +55k = 1,600k. So total profit 1.6M. Total teams 30. Average = 1.6M / 30 = 53,333.33. That is less than 60k because some lower profit products included. If we try to reduce low profit product teams? But we must allocate at least one each. So the average cannot exceed weighted average of profits with at least one of each. That average is (20+40+60+25+55)/5 = 200/5 = 40. Wait that's average of profits per product if each had equal weight? Not exactly. Weighted average depends on counts. The maximum average given constraints is maybe 53.33k as computed. But we need to confirm if any other allocation could yield higher average. The only constraint that ties counts is X >= 2Y. Setting Y minimal 1, X minimal 2 is best. Then allocate rest to Z. So average 53.33k. Let's confirm with linear programming: maximize (sum profit_i * x_i) / (sum x_i). This is fractional objective; can be linearized by maximizing total profit subject to fixed total teams? But we have sum x_i <= 30. Actually we can treat objective as average; we can maximize total profit with fixed number of teams? But we might use <= 30. If we can use fewer than 30, we might choose to allocate only the high profit teams. But we must allocate at least one each product, so min 5 teams. Suppose we use 5 teams: 1 each product. Total profit = 20+40+60+25+55 = 200k. Average = 200k/5 = 40k. That is lower. So using more teams on high profit product increases average until 30 teams. So optimum uses all 30 teams. So objective 53,333.33.

Now we need to write a Python 3 program that uses a solver library. We can use OR-Tools CP-SAT (mixed integer). Since objective is fractional, we can transform: maximize total profit, with constraint sum x_i = 30? Actually to maximize average, we can maximize total profit subject to sum x_i = 30, because average = total profit / 30. So maximizing total profit is equivalent to maximizing average when denominator fixed. We have constraint sum x_i <= 30, but if we can allocate all 30, that will maximize profit. So we can set equality. But we should also consider that maybe we cannot allocate all 30 due to marketing budget constraint. We have marketing budget 2,500,000. Marketing cost per team for each product: X:20k, Y:30k, Z:40k, W:25k, V:35k. So marketing cost total = sum marketing_cost_i * x_i <= 2.5M. We need to check if our allocation meets that: marketing cost = 2*20k + 1*30k + 24*40k + 1*25k + 1*35k = 40k + 30k + 960k + 25k + 35k = 1,070k? Let's compute: 40+30=70k, +960k=1,030k, +25k=1,055k, +35k=1,090k. Actually 1,090k = 1.09M. That's within budget 2.5M. So fine.

But we need to ensure marketing cost <= 2.5M. So the optimum solution might allocate more to high profit product Z, but marketing cost per team is 40k. With 30 teams, marketing cost = 40k*30 = 1.2M, still within budget. So marketing budget not binding.

Thus optimum solution found earlier stands.

Now we need to output only the optimal objective value: average net profit per team: 53,333.33? But we must print numeric value. Should we print as float with maybe 2 decimal places? The instruction: "Print ONLY the optimal objective value." So just print the number. Could be a float. Might need to format with default python print. Let's compute exactly: 1,600,000 / 30 = 53,333.333333333336. So maybe print that exact float.

But to avoid rounding issues, we can compute objective as total profit / 30. But we might also compute by solving maximize total profit and then compute average.

Let's implement with OR-Tools CP-SAT:

- Variables: x_X, x_Y, x_Z, x_W, x_V integer.
- constraints: x_i >= 1.
- x_X >= 2 * x_Y.
- sum x_i <= 30. But we can set equality to 30: sum x_i == 30. That ensures using all teams. But if marketing budget prohibits using all, the solver might find solution with less than 30. But we can keep <= 30. Then objective maximize average = total profit / (sum x_i). But to linearize, we can maximize total profit subject to sum x_i == 30. But if we use <=, we can't guarantee optimum uses all. But we can also include objective as maximizing total profit, and then the solver might allocate less than 30 if marketing cost is high. But we need to maximize average net profit per team. Equivalent to maximize total profit / sum x_i. With sum x_i <= 30, maximizing total profit might not maximize average. Because if we allocate fewer teams with higher average, we might get higher average. But since all profits positive, the average is weighted average of profits. The maximum average is achieved by allocating all teams to the highest profit product. But we must allocate at least 1 team each product. So the optimum uses all 30. So we can set sum x_i == 30 to ensure optimum. But we can also set <= and then compute objective as total profit / sum x_i. However CP-SAT can't handle division in objective. We can linearize by maximizing total profit with denominator fixed. So set sum x_i == 30.

Thus we will set sum x_i == 30.

We also need marketing budget: sum marketing_cost_i * x_i <= 2,500,000.

Now objective: maximize total profit = sum (estimated revenue - development cost - marketing cost) * x_i.

We can compute profit_i for each product. Then maximize sum profit_i * x_i.

After solving, compute objective_value = model.ObjectiveValue() / 30? Actually objective value is total profit. But we need average net profit per team. So compute avg = total_profit / 30. Print that.

Edge cases: If solver returns infeasible or unbounded, print "No Best Solution". But here it's feasible.

Let's produce code:

- Import ortools.sat.python.cp_model.

- Define arrays for profit per team and marketing cost.

- Create model.

- Variables: x = [model.NewIntVar(1, 30, name) for each product] Actually upper bound can be 30, but we set sum == 30.

- Add constraint x[0] >= 2 * x[1] (X >= 2*Y).

- Add marketing cost constraint.

- Add sum constraint.

- Objective: maximize sum profit[i] * x[i].

- Solve.

- If solution found: compute total_profit = sum profit[i] * value(x[i]); avg = total_profit / 30. Print avg.

- Else: print "No Best Solution".

Need to set solver parameters? Use cp.Solver. Use cp_model.CpSolver.

Let's test quickly mentally: solution: X=2, Y=1, Z=24, W=1, V=1. Total profit: 20k*2 + 40k*1 + 60k*24 + 25k*1 + 55k*1 = 40k + 40k + 1,440k + 25k + 55k = 1,600k. Average = 53,333.333333333336.

Now print that. Should we print with default float? `print(avg)` will print with many decimals. That's fine.

Edge: We need to ensure we print only objective value. So no extra text.

Now produce code.

## THINK code
```python
import sys
from ortools.sat.python import cp_model

def main():
    # Data
    products = ["AppX", "AppY", "AppZ", "AppW", "AppV"]
    revenue = [100_000, 150_000, 200_000, 120_000, 180_000]
    dev_cost = [60_000, 80_000, 100_000, 70_000, 90_000]
    mkt_cost = [20_000, 30_000, 40_000, 25_000, 35_000]

    # Net profit per team
    profit = [r - d - m for r, d, m in zip(revenue, dev_cost, mkt_cost)]

    # Model
    model = cp_model.CpModel()

    # Decision variables: number of teams for each product
    x = [model.NewIntVar(1, 30, f"x_{p}") for p in products]

    # Constraint: AppX >= 2 * AppY
    model.Add(x[0] >= 2 * x[1])

    # Marketing budget constraint
    model.Add(sum(mkt_cost[i] * x[i] for i in range(5)) <= 2_500_000)

    # Total teams available
    model.Add(sum(x) == 30)

    # Objective: maximize total profit
    model.Maximize(sum(profit[i] * x[i] for i in range(5)))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        total_profit = sum(profit[i] * solver.Value(x[i]) for i in range(5))
        avg_profit_per_team = total_profit / 30.0
        print(avg_profit_per_team)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

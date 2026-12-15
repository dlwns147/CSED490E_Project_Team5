# optibench-228 seed 1 (optibench) group FIXED
gold 55333.33333333333 | CHEAP answer 1660000.0 | THINK answer 55333.0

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
from ortools.sat.python import cp_model

# Data
products = ['AppX', 'AppY', 'AppZ', 'AppW', 'AppV']
rev = [100000, 150000, 200000, 120000, 180000]
dev = [60000, 80000, 100000, 70000, 90000]
mkt = [20000, 30000, 40000, 25000, 35000]

profit_per_team = [rev[i] - dev[i] - mkt[i] for i in range(len(products))]

# Model
model = cp_model.CpModel()

# Decision variables: number of teams for each product
x = [model.NewIntVar(1, 30, f'x{i}') for i in range(len(products))]

# Constraints
model.Add(sum(x) == 30)                                   # total teams
model.Add(sum(x[i] * mkt[i] for i in range(len(products))) <= 2500000)  # marketing budget
model.Add(x[0] >= 2 * x[1])  # AppX >= 2 * AppY

# Objective: maximize total net profit
model.Maximize(sum(x[i] * profit_per_team[i] for i in range(len(products))))

# Solve
solver = cp_model.CpSolver()
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    total_profit = sum(solver.Value(x[i]) * profit_per_team[i] for i in range(len(products)))
    print(total_profit)
else:
    print("No Best Solution")

```

## THINK reasoning (2613 tokens)
We need to solve optimization: maximize average net profit per team. Variables: integer number of teams per product: x_X, x_Y, x_Z, x_W, x_V. Constraints: sum x_i = 30. Each x_i >= 1 integer. Marketing budget: sum (marketing cost per team * x_i) <= 2,500,000. And AppX >= 2 * AppY: x_X >= 2*x_Y. Maximize average net profit per team: net profit per team = revenue per team - development cost per team - marketing cost per team? Wait marketing cost per team is separate cost; net profit per team = revenue - development - marketing. So compute profit per team for each product: AppX: 100k - 60k - 20k = 20k. AppY: 150k-80k-30k=40k. AppZ:200k-100k-40k=60k. AppW:120k-70k-25k=25k. AppV:180k-90k-35k=55k.

Average net profit per team = (sum profit_i * x_i)/30. Since denominator constant 30, maximizing average is equivalent to maximizing total profit sum profit_i * x_i. So objective: maximize sum profits * x_i.

Thus linear integer programming. Use OR-Tools CP-SAT or pywraplp. Provide python program that prints only optimal objective value. If infeasible/unbounded print "No Best Solution". Use cp-sat? It's a maximization, bounded. So feasible. Use cp-sat or pywraplp. Let's use OR-Tools CP-SAT for speed. Variables int >=1. Sum constraint. Marketing cost constraint. Ratio constraint: x_X >= 2*x_Y.

Define profits list. Solve. Print objective value. If infeasible print message.

Edge: average net profit per team is objective value/30? Wait objective is total profit. But requirement: maximize average net profit per team. So objective should be average, but maximizing total profit equivalent. However to print objective value, should we print average or total? The problem says print ONLY the optimal objective value. Which objective? The objective value is average net profit per team. So we should output average net profit per team. So compute total profit, divide by 30. Print that value. But maybe they expect integer or float. Let's output as integer or float? Use integer division? The profits are in thousands. Total profit will be integer thousands. Average will be integer if total divisible by 30. Might not be divisible. Let's compute optimum manually? Let's solve quickly. Let's brute force? 30 teams, each at least 1. So 5 variables, sum 30. Constraints: x_X >= 2*x_Y. All >=1. Marketing cost constraint: sum marketing cost * x_i <= 2,500,000. Marketing costs: 20k,30k,40k,25k,35k. So 20x_X + 30x_Y + 40x_Z + 25x_W + 35x_V <= 2500k.

We need maximize profit: 20x_X + 40x_Y + 60x_Z + 25x_W + 55x_V.

Let's attempt to find optimum via reasoning: Highest profit per marketing cost ratio? Profit per marketing cost: AppZ: 60/40=1.5. AppV:55/35=1.571. AppY:40/30=1.333. AppW:25/25=1.0. AppX:20/20=1.0. So choose high profit per marketing cost. Also development cost not a constraint. Only marketing budget. So we want allocate as many teams to AppV and AppZ, subject to marketing budget and ratio constraints and at least 1 each.

Also ratio constraint: AppX >= 2*AppY. So if we allocate many to AppY, need at least double to AppX. But AppX has low profit. So we might want to minimize AppY. Since each product at least 1, we set x_Y=1 minimal. Then x_X>=2. So set x_X=2 minimal. That uses 3 teams. Leaves 27 teams for AppZ, AppW, AppV.

Marketing costs used: 2*20 + 1*30 = 70k. Budget left 2430k.

Profit used: 2*20 + 1*40 = 80k.

Now we allocate 27 teams to Z, W, V. We want maximize profit. Profit per marketing cost: V > Z > Y > others. So allocate to V first. Marketing cost V:35k. Profit:55k. Profit per marketing cost 1.571.

Z: 40k cost, 60k profit, 1.5 ratio.

W:25k cost, 25k profit, 1.0 ratio.

X:20k cost,20k profit,1.0 ratio.

Thus allocate to V until marketing budget used. 2430k /35k ≈ 69.4 teams, but only 27 available. So allocate all 27 to V? Let's compute marketing cost for 27 V: 27*35=945k. Add previous 70k = 1015k <= 2500k. So we can allocate all remaining to V. That gives total profit: previous 80k + 27*55 = 80k + 1485k = 1565k. Total teams 30. Average profit per team = 1565k/30 ≈ 52.1667k.

But check marketing budget: 1015k < 2500k, so we can allocate more teams maybe to Z or W? But we already used all 27 teams. We could consider reducing some V to Z to maybe increase profit? Let's compute profit per team: V gives 55k per team. Z gives 60k per team. So Z gives higher profit per team, but also higher marketing cost per team (40k vs 35k). But profit per marketing cost: V slightly better. But since marketing budget is not binding (we have 1015k used, leaving 1485k unused), we could allocate more teams to Z or W if we had more teams. But we have fixed 30 teams. So we can't add more. So we used all 30 teams. So optimum is as above? But we might check if reducing V to Z increases profit? Let's compute profit difference: replace one V team with one Z team: profit difference = 60k - 55k = +5k, marketing cost difference = 40k - 35k = +5k. So if we replace V with Z, profit increases by 5k but marketing cost increases by 5k. Since marketing budget not binding, we can replace V with Z until we hit marketing budget or until we run out of teams? We have 30 teams fixed. So we could consider moving from V to Z to increase profit until marketing budget hits limit? But we are not limited by marketing cost? Actually we have budget 2500k, but we used only 1015k. So we could allocate more teams to Z but we cannot because total teams fixed 30. So we could replace some V with Z to increase profit, but we would also need to adjust marketing cost. But marketing cost would increase but still below budget. So we can increase profit by replacing V with Z until we run out of teams or until marketing budget is saturated. Since we have 30 teams, we can allocate all to Z except the required 3 teams. Let's test: allocate 27 Z instead of V. Marketing cost: 27*40=1080k + 70k =1150k <= 2500k. Profit: 27*60=1620k + 80k = 1700k. Average profit: 1700k/30 ≈ 56.667k. This is higher. So optimum likely allocate all to Z. Since Z has higher profit per team than V. So we should allocate all remaining to Z.

Check ratio constraint: x_X>=2*x_Y still satisfied with X=2, Y=1.

Thus optimum: X=2, Y=1, Z=27, W=1? Wait we set at least 1 for each product. We have 5 products. We used 2+1+27+?+? = 30. We still need to allocate at least 1 to W and V. But we have only 30 teams; if we allocate 27 to Z, we used 30? Actually 2+1+27=30. That leaves 0 for W and V. But each product must have at least 1. So we cannot allocate all to Z. We must allocate at least 1 to W and V. That reduces Z count. Let's enforce each >=1. So we need at least 1 to W, 1 to V. So we must allocate at least 1 each. So minimal: X=2, Y=1, Z=?, W=1, V=1. Sum=5. Remaining 25 to allocate among Z, W, V? Wait we already gave 1 each to W and V. So we have 25 left to allocate among Z, W, V? But we already gave 1 each. We can allocate additional to any. Since Z has highest profit per team, we allocate remaining to Z. So Z = 1 + 25 = 26. So final: X=2, Y=1, Z=26, W=1, V=1. Sum=31? Let's calculate: 2+1+26+1+1=31 >30. Wait miscount. Let's compute: we need total 30. Starting with base minimal: X=2, Y=1, Z=1, W=1, V=1 sum=6. Remaining 24 to allocate. So we allocate all 24 to Z. So Z=1+24=25. So final: X=2, Y=1, Z=25, W=1, V=1. Sum=30. Good.

Check marketing cost: 2*20=40k; 1*30=30k; 25*40=1000k; 1*25=25k; 1*35=35k. Total=40+30+1000+25+35=1120k <=2500k. Profit: 2*20=40k; 1*40=40k; 25*60=1500k; 1*25=25k; 1*55=55k. Total=40+40+1500+25+55=1650k. Average=1650/30=55k. So optimum average 55k.

But is there better by adjusting? Let's consider if we reduce Z to allocate some to V or W. V profit per team 55 vs Z 60. So Z better. So no reason to allocate to V or W. So optimum is as above.

But we also could consider increasing X and Y ratio? But X and Y produce low profit. So we keep minimal.

Thus optimum average = 55k.

Let's confirm with solver.

We will code using OR-Tools CP-SAT.

We'll create integer variables xX, xY, xZ, xW, xV >=1.

Add sum constraint =30.

Marketing cost constraint.

Ratio: xX >= 2*xY.

Objective: maximize sum(profits * var). Then compute average = objective/30.

Print average as integer? Should we print integer or float? The objective value is integer thousands. In this case 1650k. Divided by 30 gives 55k exactly? 1650/30=55. Yes integer. So print 55.

But they might expect value in dollars? They might expect 55000. But profits are in dollars. So average net profit per team is 55,000. So we print 55000. They didn't specify format. So print integer value 55000.

Let's produce program that prints 55000.

Also handle infeasible: catch if solver status not optimal. Print "No Best Solution".

Use CP-SAT solver.

Implement.

Check constraints: sum marketing cost * var <= 2500000.

Profit objective.

Return objective value.

Let's write code.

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

    model = cp_model.CpModel()

    # Decision variables: number of teams per product
    x = {p: model.NewIntVar(1, 30, p) for p in products}

    # Total teams constraint
    model.Add(sum(x[p] for p in products) == 30)

    # Marketing budget constraint
    model.Add(sum(mkt_cost[i] * x[p] for i, p in enumerate(products)) <= 2_500_000)

    # Ratio constraint: AppX >= 2 * AppY
    model.Add(x["AppX"] >= 2 * x["AppY"])

    # Objective: maximize total profit
    model.Maximize(sum(profit[i] * x[p] for i, p in enumerate(products)))

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        total_profit = sum(profit[i] * solver.Value(x[p]) for i, p in enumerate(products))
        avg_profit = total_profit // 30  # integer division, profit in dollars
        print(avg_profit)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

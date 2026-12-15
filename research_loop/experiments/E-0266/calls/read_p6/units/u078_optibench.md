# optibench-72 seed 3 (optibench) group FIXED
gold 55333.33333333333 | CHEAP answer 1660000.0 | THINK answer 55333.333333333336

## Problem
A tech company is planning to launch five new software products: AppX, AppY, AppZ, AppW, and AppV. They need to decide how many development teams to allocate to each product for the upcoming quarter. For product APPY, the Estimated Revenue per Team is $150,000, the Development Cost per Team is $80,000, and the Marketing Cost per Team is $30,000. For product APPZ, the Estimated Revenue per Team is $200,000, the Development Cost per Team is $100,000, and the Marketing Cost per Team is $40,000. For product APPW, the Estimated Revenue per Team is $120,000, the Development Cost per Team is $70,000, and the Marketing Cost per Team is $25,000. For product APPV, the Estimated Revenue per Team is $180,000, the Development Cost per Team is $90,000, and the Marketing Cost per Team is $35,000. The company wants to maximize the average net profit per team. The company has a total of 30 development teams available for the quarter. Due to market research, the company knows that AppX must have at least twice as many development teams as AppY. The company has a budget of $2,500,000 for marketing costs for the quarter. The company wants to ensure that each product has at least one team working on it. For product APPX, the Estimated Revenue per Team is $100,000, the Development Cost per Team is $60,000, and the Marketing Cost per Team is $20,000.

## CHEAP code (no reasoning)
```python
# -*- coding: utf-8 -*-
# Python 3 program to solve the team allocation problem

from ortools.sat.python import cp_model
import sys

def main():
    # Parameters
    products = ["AppX", "AppY", "AppZ", "AppW", "AppV"]
    rev = {"AppX": 100000, "AppY": 150000, "AppZ": 200000,
           "AppW": 120000, "AppV": 180000}
    dev = {"AppX": 60000, "AppY": 80000, "AppZ": 100000,
           "AppW": 70000, "AppV": 90000}
    mkt = {"AppX": 20000, "AppY": 30000, "AppZ": 40000,
           "AppW": 25000, "AppV": 35000}

    # Net profit per team for each product
    profit_per_team = {p: rev[p] - dev[p] - mkt[p] for p in products}

    # Create model
    model = cp_model.CpModel()

    # Decision variables: number of teams for each product
    teams = {p: model.NewIntVar(1, 30, p) for p in products}

    # Constraint: total teams = 30
    model.Add(sum(teams[p] for p in products) == 30)

    # Constraint: marketing budget <= 2,500,000
    model.Add(sum(mkt[p] * teams[p] for p in products) <= 2500000)

    # Constraint: AppX >= 2 * AppY
    model.Add(teams["AppX"] >= 2 * teams["AppY"])

    # Objective: maximize total net profit
    model.Maximize(sum(profit_per_team[p] * teams[p] for p in products))

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        total_profit = solver.ObjectiveValue()
        # Print only the optimal objective value
        print(int(total_profit))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (4255 tokens)
We need to write a Python program that models the described problem. We have five products: AppX, AppY, AppZ, AppW, AppV. Variables: number of development teams assigned to each product: x_X, x_Y, x_Z, x_W, x_V. All integers? The problem likely integer because teams count. We have constraints: sum of teams <= 30 (but "total of 30 development teams available" likely exactly 30? Usually available means at most 30. We'll assume at most 30). Each product at least one team: x_i >=1. For AppX must have at least twice as many teams as AppY: x_X >= 2*x_Y. Marketing budget: sum over products of MarketingCost per team * x_i <= 2,500,000. Objective: maximize average net profit per team: net profit per team for each product = Revenue - DevelopmentCost - MarketingCost. So average net profit per team = (sum_i net_i * x_i) / (sum_i x_i). Since sum_i x_i <= 30, but average per team might be defined as overall average. Since denominator depends on decision variables, objective is fractional. This is a fractional objective with linear numerator and denominator. We can transform into linear by maximizing total net profit while keeping denominator fixed? But denominator variable. We can use linear fractional programming: maximize (c^T x) / (e^T x). This can be transformed to linear by introducing scaling variable t, or by using Dinkelbach's algorithm. But easier: since denominator variable is sum of x_i, we can maximize total net profit (c^T x) with the same constraints, but that would not maximize average. Actually maximizing total net profit with bounded number of teams might produce same as maximizing average if total teams always equal 30? Let's think: if we maximize total net profit subject to sum <=30, we might not use all teams if some products have negative net profit. But each product must have at least one team, so we will use at least 5 teams. Suppose some product has negative net profit; we still must allocate at least one team, but we might allocate more teams to positive net products. The objective of average net profit per team could be improved by not using all teams if negative net ones exist. But we are required to allocate at least one team per product, but not required to use all 30. So maximizing total net profit might not maximize average. Example: Suppose we have 2 positive and 3 negative net. Using fewer total teams reduces denominator but also reduces total net profit. But average could be higher if we exclude negative net teams. But we cannot exclude negative net product because each must have at least one team. But we could allocate minimal 1 team to negative net, and allocate more to positive net. The average will depend on ratio. For maximizing average, we might want to allocate minimal teams to negative net, maximal to positive net within constraints. So we need to solve fractional objective.

We can solve fractional objective via linear programming with variable t: maximize t subject to c^T x >= t * e^T x, and constraints. This is linear (if t is continuous). But we also need t to be objective variable. However we also need to ensure denominator >0; since each product at least one team, denominator >=5 >0. So we can linearize: maximize t subject to c^T x - t * e^T x >= 0. But this introduces t times x_i; it's bilinear. Not linear. Wait, Dinkelbach transforms to parametric problem: for a given t, check feasibility of c^T x - t * e^T x >= 0. But that is still linear if t is constant. But we need to find t maximizing. Dinkelbach's algorithm solves fractional programming by iteratively solving linear problems. But we can also use Mixed Integer Linear Programming by rewriting as: maximize t, subject to c^T x - t * e^T x >= 0. This is not linear because t * e^T x is product of variable t with sum of x_i. So not linear.

Alternative: Use continuous relaxation: Since x_i are integer, we might use integer linear programming with objective maximize (c^T x) / (e^T x). But that's not linear. We can use branch and bound with custom objective? Some solvers support fractional objective? Not typical.

We can instead solve with nonlinear programming: objective function f(x) = (c^T x) / (e^T x). This is a linear fractional function, which is concave/convex? For maximizing over convex set with positive denominator, it's quasi-concave? Actually linear fractional function with positive denominator is quasi-concave, can be handled by convex optimization? But we have integer variables, so it's Mixed Integer Nonlinear Programming (MINLP). We can use cvxpy? cvxpy supports convex problems; this objective is not convex. But we can transform by introducing variable t and rewriting as maximize t subject to c^T x - t * e^T x >= 0. This is not linear. But we can use Dinkelbach algorithm: iterate t, solve linear integer programming for each t. That might work. But we need to implement algorithm manually.

Simpler: Since number of teams is small (<=30), we can brute force over integer combinations? 5 variables each at least 1, sum <=30. Number of possibilities is combinatorial but maybe manageable. Let's estimate: number of integer solutions to x1+x2+...+x5 <=30, xi>=1. Equivalent to y1+...+y5 <=25, yi>=0. Number of solutions is C(25+5,5) = C(30,5)=142506. That's 142k combos. For each combo we also need to satisfy marketing budget and x_X >= 2 x_Y. So we can brute force. That's fine.

Thus we can write Python program that iterates over all possibilities and compute average net profit per team. Keep best.

We need to ensure integer loops efficient: 142k combos is fine. We'll implement loops using nested loops or recursion. Use loops for xX from 1 to 30 etc. But we need to ensure sum <=30. Let's implement nested loops with pruning: For xX in range(1,31): For xY in range(1,31): but we can limit by sum. Use loops for 5 variables but prune by sum.

But we also have marketing constraint: sum marketing costs <= 2,500,000. Compute marketing cost per team: X:20000, Y:30000, Z:40000, W:25000, V:35000. So marketing cost per team. For each combination compute marketing cost = sum(M_cost_i * x_i). Must be <= 2.5M.

Also constraint x_X >= 2 * x_Y.

Also sum x_i <= 30.

We need to maximize average net profit per team = (sum net_i * x_i) / (sum x_i). net_i = revenue - dev - marketing. Let's compute each:

AppX: revenue 100k, dev 60k, marketing 20k => net = 100k-60k-20k = 20k.
AppY: 150k-80k-30k = 40k.
AppZ: 200k-100k-40k = 60k.
AppW: 120k-70k-25k = 25k.
AppV: 180k-90k-35k = 55k.

All positive, so average will increase with more teams? Actually all positive, so total net profit increases with more teams. The average net profit per team might be constant? Let's compute average net profit per team weighted by each product's net per team. Since all nets are positive, average will be weighted average of net per team. The maximum average would be achieved by allocating all teams to product with highest net per team, which is AppZ with net 60k. But there are constraints: x_X >= 2 x_Y, each at least 1, marketing budget. Let's see if we can allocate all 30 to AppZ while satisfying constraints: x_X >=2 x_Y, but if we set x_Y=1, x_X>=2. So we need at least 3 teams for X and Y. That leaves 27 for others. We can allocate 27 to AppZ. But marketing budget: marketing cost per team for X=20k, Y=30k, Z=40k. So cost: X: 2*20k=40k, Y:1*30k=30k, Z:27*40k=1,080k. Total = 1,150k <=2.5M. So feasible. So optimum is to allocate as many as possible to AppZ, but we must keep at least 1 for each product and satisfy X>=2Y. We can allocate 1 for Y, 2 for X, 1 for W, 1 for V, rest to Z. Let's compute: sum teams = 1+2+1+1+? = 5 + ? = 30 => ?=25. So allocate 25 to Z. Marketing cost: X:2*20k=40k, Y:1*30k=30k, Z:25*40k=1,000k, W:1*25k=25k, V:1*35k=35k. Total = 1,130k <=2.5M. Net profit: X:2*20k=40k, Y:1*40k=40k, Z:25*60k=1,500k, W:1*25k=25k, V:1*55k=55k. Total = 1,560k. Total teams = 30. Average = 1,560k / 30 = 52k. Is that maximum? Let's see if we can allocate more to Z by reducing teams in other products while still satisfying constraints. We cannot reduce below 1 for each. And X>=2Y. So minimal Y=1, X>=2. Minimal X=2. Minimal W=1, V=1. That's 5 teams minimal. So we can allocate 25 to Z. So the maximum average is 52k. But maybe we could allocate more to Z by increasing Y to 2, X>=4, but that reduces Z teams by 3. That might lower average because Z has highest net, so we want minimize teams in others. So Y=1, X=2, W=1, V=1 is minimal. So optimum average is 52k.

But we need to check marketing budget: 1,130k < 2.5M, so okay.

Thus optimum average = 52000.00? We need to print only objective value. Should we print with decimals? The problem says print ONLY the optimal objective value. So we can print 52000.0 or 52000. They didn't specify formatting. We can print as integer if it's integer. It's 52000.0? Let's compute exactly: 1,560,000 / 30 = 52,000. So integer.

Thus we can brute force and confirm.

Implementation: Use nested loops with pruning. We'll iterate x_X from 1 to 30. For each x_X, iterate x_Y from 1 to min( (x_X//2) maybe? Wait constraint x_X >= 2*x_Y => x_Y <= x_X//2. So we can limit Y accordingly. For each Y, iterate x_W from 1 to 30 - x_X - x_Y - 1 - 1? Actually we still need at least 1 for V. So we need to allocate at least 1 for V, and at least 1 for Z. We'll iterate W and V maybe. But easier: Use nested loops for X, Y, W, V, and compute Z = remaining. But we need Z >=1. So we compute Z = remaining = 30 - X - Y - W - V. But we also allow sum <=30. Wait we can allocate less than 30? But we want maximize average, so we might use all teams? But maybe we don't use all if marketing budget restricts. But marketing budget is generous. So we might use all 30. But if marketing budget were restrictive, we might use less. So we need to consider all sum <=30. But we can brute force by enumerating X, Y, W, V, and Z can be from 1 to 30 - X - Y - W - V (if sum <=30). But we also need marketing cost <=2.5M. So we can compute marketing cost for given X,Y,W,V,Z. But we need to allow Z variable. But we can choose Z as 1..(30 - X - Y - W - V). However this leads to many combos. But we can limit by marketing budget: Since marketing cost per team for Z is 40k, the maximum Z we can allocate given budget is floor((2.5M - marketing_other)/40k). So we can compute maxZ accordingly. So we can set Z to min(maxZ, remaining). But we want maximize average, so we might choose Z as large as possible. So we can set Z to remaining (since all nets positive). But we must also check marketing budget. If remaining > maxZ, we set Z = maxZ, and leftover teams cannot be used? But we might not use all teams. So we need to consider possibility that not all 30 teams used. So we might need to consider all combinations of X,Y,W,V, and Z can be from 1 to min(remaining, maxZ). But to maximize average, we want Z as large as possible, so we set Z = min(remaining, maxZ). But we also need to consider if remaining > maxZ, then we cannot allocate remaining teams to Z, we might leave some teams unused. But we might also allocate them to other products? But we already fixed X,Y,W,V. So leftover teams cannot be used. But maybe we could allocate to other products, but they are at minimal 1 each. So if we allocate minimal to others, we cannot allocate more to Z due to marketing budget. So some teams unused.

Thus we can iterate X, Y, W, V, compute marketing_other = X*20k + Y*30k + W*25k + V*35k. Compute maxZ = floor((2.5M - marketing_other)/40k). If maxZ < 1 => infeasible. Compute remaining = 30 - X - Y - W - V. Then Z = min(remaining, maxZ). But we also need Z >=1. If remaining < 1 => infeasible. So we can compute Z accordingly. But we also need to consider possibility that maxZ > remaining, so we use all remaining. So we allocate Z=remaining. That ensures sum <=30.

But we also need to consider that we might want to allocate fewer than maxZ to Z to reduce marketing cost? But marketing budget is upper bound, not lower bound. So less marketing cost is fine. So we want as many Z teams as possible. So we set Z as min(remaining, maxZ). That yields maximum net profit for given X,Y,W,V. So we can compute objective.

Thus we only need loops over X,Y,W,V. 4 loops. X from 1 to 30. Y from 1 to min(30-X, X//2). W from 1 to 30-X-Y. V from 1 to 30-X-Y-W. Then compute remaining = 30 - X - Y - W - V. If remaining >=1. Compute marketing_other. Compute maxZ. If maxZ >=1 and remaining <= maxZ, then Z=remaining. Else if remaining > maxZ, we set Z=maxZ but then leftover teams unused. But we can also consider leaving some teams unused, but we want maximize average; leaving teams unused might reduce denominator but also reduce numerator. But if marketing budget restricts Z, leaving some unused may increase average? Let's examine: Suppose we have marketing budget constraint that limits Z to less than remaining. Then we can't allocate all remaining to Z. We might consider not using some of the remaining teams at all. But that reduces denominator but also reduces numerator by some net profit. Since net profit per team for Z is positive, using them increases numerator by net_i*Z. So average = total_net / total_teams. Suppose we have total_net = N, total_teams = T. If we add one more team with net profit p, new average = (N+p)/(T+1). This is higher than N/T if p > average. Since p is 60k, which is higher than current average maybe. So adding a team increases average if p > current average. But average will eventually converge to the highest net per team as more teams allocated to that product. So adding a team increases average until average reaches p. If current average < 60k, adding Z team increases average. So if we can add more Z teams, it's beneficial. So we should allocate as many Z teams as possible within marketing budget. So if marketing budget restricts Z to maxZ < remaining, we should set Z = maxZ. The leftover teams are unused. That might reduce denominator but not numerator. But average will be (N+p*maxZ)/(T+maxZ). Since p is high, it might be beneficial. So we choose Z = maxZ. But we also need to consider that we could allocate those leftover teams to other products with lower net, which might reduce average. So better to leave them unused. So we set Z = maxZ.

Thus algorithm: iterate X,Y,W,V as above. Compute remaining = 30 - X - Y - W - V. If remaining <1: continue. Compute marketing_other. Compute maxZ = floor((2.5M - marketing_other)/40000). If maxZ <1: continue. Let Z = min(remaining, maxZ). Compute total_teams = X+Y+W+V+Z. Compute total_net = X*20000 + Y*40000 + W*25000 + V*55000 + Z*60000. Compute average = total_net / total_teams. Keep best.

Edge: if marketing budget is high enough for all teams, then Z=remaining. So we allocate all 30. That should be optimum.

Let's compute best objective: 52,000. Let's verify with loops.

We'll implement loops accordingly.

Print best objective value. Format as integer if close to integer. We'll compute as float but print as integer if close to int. Use round? We'll compute best_avg = max_avg. Print int(round(best_avg)). But careful: if best_avg is 52000.0, round gives 52000. So print int.

If no feasible solution, print "No Best Solution".

Edge: We also need to ensure each product at least one team. We enforce by loops.

Also constraint x_X >= 2*x_Y: we enforce by limiting Y <= X//2.

Also marketing cost <=2.5M: we check marketing_other + Z*40000 <= 2.5M. We enforce by maxZ.

We also must consider that marketing budget may limit Z to less than remaining. We set Z = min(remaining, maxZ). But we also need to check if marketing_other + Z*40000 <= 2.5M. It will because we computed maxZ.

Ok.

Edge: Suppose marketing_other > 2.5M => no feasible.

Let's implement.

Complexity: loops: X 1..30 (~30). Y up to X//2 (~15). W up to 30-X-Y (~30). V up to 30-X-Y-W (~30). So worst-case loops ~30*15*30*30 ~405k combos, fine.

Let's write code.

We'll use python.

We'll need to parse problem: but we can hardcode numbers.

Let's implement.

Check for best solution.

Edge: If best remains None, print "No Best Solution".

Ok.

Let's produce final code.

## THINK code
```python
#!/usr/bin/env python3
import sys

def main():
    # Net profit per team for each product (revenue - dev - marketing)
    net = {
        'X': 100_000 - 60_000 - 20_000,   # 20,000
        'Y': 150_000 - 80_000 - 30_000,   # 40,000
        'Z': 200_000 - 100_000 - 40_000,  # 60,000
        'W': 120_000 - 70_000 - 25_000,   # 25,000
        'V': 180_000 - 90_000 - 35_000    # 55,000
    }

    # Marketing cost per team for each product
    mkt = {
        'X': 20_000,
        'Y': 30_000,
        'Z': 40_000,
        'W': 25_000,
        'V': 35_000
    }

    total_teams_available = 30
    marketing_budget = 2_500_000

    best_avg = None

    # Iterate over possible numbers of teams for X, Y, W, V
    for x in range(1, total_teams_available + 1):
        # Y must satisfy x >= 2*y  => y <= x//2
        max_y = min(total_teams_available - x, x // 2)
        for y in range(1, max_y + 1):
            # remaining teams after allocating X and Y
            rem_after_xy = total_teams_available - x - y
            if rem_after_xy < 3:  # at least 1 for W, V, Z
                continue
            for w in range(1, rem_after_xy - 1 + 1):
                rem_after_xyw = rem_after_xy - w
                if rem_after_xyw < 2:  # at least 1 for V and Z
                    continue
                for v in range(1, rem_after_xyw - 1 + 1):
                    remaining = rem_after_xyw - v  # teams that could go to Z
                    if remaining < 1:
                        continue

                    # Marketing cost for X,Y,W,V
                    mkt_other = x * mkt['X'] + y * mkt['Y'] + w * mkt['W'] + v * mkt['V']
                    if mkt_other > marketing_budget:
                        continue

                    # Max Z allowed by marketing budget
                    max_z = (marketing_budget - mkt_other) // mkt['Z']
                    if max_z < 1:
                        continue

                    z = min(remaining, max_z)

                    total_teams = x + y + w + v + z
                    total_net = (
                        x * net['X'] +
                        y * net['Y'] +
                        w * net['W'] +
                        v * net['V'] +
                        z * net['Z']
                    )
                    avg = total_net / total_teams

                    if best_avg is None or avg > best_avg:
                        best_avg = avg

    if best_avg is None:
        print("No Best Solution")
    else:
        # Print as integer if it's effectively an integer
        if abs(best_avg - round(best_avg)) < 1e-9:
            print(int(round(best_avg)))
        else:
            print(best_avg)

if __name__ == "__main__":
    main()

```

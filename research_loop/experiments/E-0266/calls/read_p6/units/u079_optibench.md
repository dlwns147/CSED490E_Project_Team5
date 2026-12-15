# optibench-72 seed 1 (optibench) group FIXED
gold 55333.33333333333 | CHEAP answer 1660000.0 | THINK answer 55333.333333333336

## Problem
A tech company is planning to launch five new software products: AppX, AppY, AppZ, AppW, and AppV. They need to decide how many development teams to allocate to each product for the upcoming quarter. For product APPY, the Estimated Revenue per Team is $150,000, the Development Cost per Team is $80,000, and the Marketing Cost per Team is $30,000. For product APPZ, the Estimated Revenue per Team is $200,000, the Development Cost per Team is $100,000, and the Marketing Cost per Team is $40,000. For product APPW, the Estimated Revenue per Team is $120,000, the Development Cost per Team is $70,000, and the Marketing Cost per Team is $25,000. For product APPV, the Estimated Revenue per Team is $180,000, the Development Cost per Team is $90,000, and the Marketing Cost per Team is $35,000. The company wants to maximize the average net profit per team. The company has a total of 30 development teams available for the quarter. Due to market research, the company knows that AppX must have at least twice as many development teams as AppY. The company has a budget of $2,500,000 for marketing costs for the quarter. The company wants to ensure that each product has at least one team working on it. For product APPX, the Estimated Revenue per Team is $100,000, the Development Cost per Team is $60,000, and the Marketing Cost per Team is $20,000.

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Data for each product
    products = ["APPX", "APPY", "APPZ", "APPW", "APPV"]
    revenue = {"APPX": 100000, "APPY": 150000, "APPZ": 200000,
               "APPW": 120000, "APPV": 180000}
    dev_cost = {"APPX": 60000, "APPY": 80000, "APPZ": 100000,
                "APPW": 70000, "APPV": 90000}
    mkt_cost = {"APPX": 20000, "APPY": 30000, "APPZ": 40000,
                "APPW": 25000, "APPV": 35000}

    # Decision variables: number of teams for each product
    teams = {p: model.NewIntVar(1, 30, p) for p in products}

    # Total teams constraint
    model.Add(sum(teams[p] for p in products) == 30)

    # Marketing budget constraint
    model.Add(sum(teams[p] * mkt_cost[p] for p in products) <= 2500000)

    # AppX >= 2 * AppY
    model.Add(teams["APPX"] >= 2 * teams["APPY"])

    # Objective: maximize total net profit
    net_profit_per_team = {p: revenue[p] - dev_cost[p] - mkt_cost[p] for p in products}
    total_profit = sum(teams[p] * net_profit_per_team[p] for p in products)
    model.Maximize(total_profit)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (5550 tokens)
We need to parse the problem: There are five products: AppX, AppY, AppZ, AppW, AppV. Variables: number of teams allocated to each product, presumably integer (since teams). They want to maximize average net profit per team. Net profit per team = revenue per team minus development cost per team minus marketing cost per team. So average net profit per team across all teams? If we allocate x_i teams to product i, total net profit = sum_i x_i * profit_i. Average net profit per team = total net profit / total teams. Total teams = sum_i x_i = 30. So objective is (sum_i x_i * profit_i) / 30. Since denominator constant 30, maximizing that is equivalent to maximizing sum_i x_i * profit_i. So objective: maximize sum_i profit_i * x_i. Equivalent.

Constraints:

- Each product at least one team: x_i >= 1 for all i.
- Total teams = 30: sum_i x_i = 30.
- AppX must have at least twice as many teams as AppY: x_X >= 2 * x_Y.
- Marketing budget: sum_i marketing_cost_i * x_i <= 2,500,000.

All variables integers.

Profit per team:

- AppX: revenue 100k, dev cost 60k, marketing 20k => profit = 100k - 60k - 20k = 20k.
- AppY: 150k - 80k - 30k = 40k.
- AppZ: 200k - 100k - 40k = 60k.
- AppW: 120k - 70k - 25k = 25k.
- AppV: 180k - 90k - 35k = 55k.

Marketing costs: given per team.

All constraints linear.

Thus MILP with integer variables.

We'll implement using OR-Tools CP-SAT or SCIP? We can use OR-Tools linear solver with SCIP.

Let's use ortools.linear_solver pywraplp. We'll create solver, define integer variables. Solve. If solution found, compute objective value (average net profit per team) = (sum_i profit_i * x_i)/30. Print that value. The problem says "Print ONLY the optimal objective value." So print the value. Should we print as integer or float? The objective value is average net profit per team. Profit per team values are multiples of 5k. So average will be maybe decimal. We'll print maybe as integer? Let's compute: But we can compute after solving.

We need to handle infeasible/unbounded: if solver status is OPTIMAL, print objective. Else print "No Best Solution".

Let's design code.

Edge: The solver may produce integer variables but objective is linear integer. Use solver.SolverParameters? We'll use default.

We'll create solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING). Then variables x_X, x_Y, x_Z, x_W, x_V.

Constraints:

- Each >=1.
- Sum == 30.
- x_X >= 2 * x_Y.
- Marketing: 20000*x_X + 30000*x_Y + 40000*x_Z + 25000*x_W + 35000*x_V <= 2500000.

Profit per team: profit_X=20000, profit_Y=40000, profit_Z=60000, profit_W=25000, profit_V=55000.

Objective: maximize sum_i profit_i * x_i.

Then solve.

If status is OPTIMAL or FEASIBLE? For integer programming, we want OPTIMAL. If status is INFEASIBLE or UNBOUNDED, print "No Best Solution".

We'll check status = solver.Solve(). Then if status == pywraplp.Solver.OPTIMAL: compute objective value.

Compute avg_profit = total_profit / 30. But they might want the average net profit per team. So print that as integer? The average may be integer because total profit is multiple of 5000 and 30 maybe not divisible. Let's compute: 5000? Actually profits: 20000, 40000, 60000, 25000, 55000. Sum of profits per team maybe not multiple of 30. But average can be decimal. We'll print as integer or float? The problem statement says "Print ONLY the optimal objective value." No formatting specified. Usually they expect a numeric value. We'll print as integer if it's integer else as float with maybe decimal.

But we can compute avg_profit as float and print it. Maybe they'd expect integer? Let's compute potential optimum.

Let's analyze the problem manually to see optimum solution.

We need to maximize total profit subject to constraints. Let's compute profits per team.

Profit per team:

X: 20k
Y: 40k
Z: 60k
W: 25k
V: 55k

Marketing cost per team: X20k, Y30k, Z40k, W25k, V35k.

Budget: 2.5M.

We have 30 teams.

We want high profit per team, so choose high profit: Z(60k), V(55k), Y(40k), W(25k), X(20k). But marketing cost also matters because budget might limit high marketing cost products. Marketing cost per profit ratio: Let's compute.

- Z: 40k marketing / 60k profit = 0.6667
- V: 35k / 55k = 0.6364
- Y: 30k / 40k = 0.75
- W: 25k / 25k = 1.0
- X: 20k / 20k = 1.0

So high profit also high marketing cost but ratio better for Z and V. So likely choose Z and V.

Constraints: x_X >= 2*x_Y. At least one each. So X at least 2*Y. So Y can't be too many. And X must be at least 2*Y. So Y <= X/2. Also both at least 1.

We have budget 2.5M. Let's see if we can allocate many Z and V.

Let's attempt to maximize profit. Let's treat as linear programming but with integer.

We can try to guess optimum.

Because marketing budget may constrain Z and V.

Let's compute marketing cost per team for Z and V: 40k and 35k. Suppose we allocate all 30 to Z: marketing cost 30*40k = 1.2M <= 2.5M. Profit total 30*60k = 1.8M. But we must have at least one team each product. So can't allocate all to Z. Must allocate at least 1 to each product: X,Y,W,V each at least 1, Z at least 1. That uses 5 teams. Then remaining 25 teams can go to Z, V, Y, W, X.

Also marketing budget must consider all.

Let's attempt to find optimum via reasoning.

We can treat variables:

Let x_X, x_Y, x_Z, x_W, x_V.

Constraints:

x_X >= 1
x_Y >= 1
x_Z >= 1
x_W >= 1
x_V >= 1

Sum = 30.

x_X >= 2 * x_Y.

Marketing: 20000*x_X + 30000*x_Y + 40000*x_Z + 25000*x_W + 35000*x_V <= 2500000.

We want maximize total profit: 20000*x_X + 40000*x_Y + 60000*x_Z + 25000*x_W + 55000*x_V.

We can try to solve manually.

Let’s denote.

We can consider that X is low profit and low marketing cost relative to profit, but it's required at least 2Y. So if Y is high, X must be at least 2Y. That may reduce profit.

Thus likely Y will be minimal (1). Then X must be at least 2. So X=2. That satisfies X>=2*1. Good.

Now we have X=2, Y=1. Then we have remaining teams: 30-3=27. We need allocate to Z,W,V.

Marketing cost used by X and Y: 20000*2 + 30000*1 = 40000 + 30000 = 70000.

Budget left: 2500000 - 70000 = 2430000.

Profit used by X and Y: 20000*2 + 40000*1 = 40000 + 40000 = 80000.

Now we need allocate 27 teams to Z,W,V.

Let variables: z,w,v. Constraints: z>=1, w>=1, v>=1. z+w+v=27.

Marketing: 40000*z + 25000*w + 35000*v <= 2430000.

Profit: 60000*z + 25000*w + 55000*v.

We want maximize profit.

This is similar to knapsack. Since profit per marketing ratio: Z: 60k/40k = 1.5; V: 55k/35k ≈ 1.571; W: 25k/25k = 1. So V best, then Z, then W. But marketing cost for V is 35k, for Z 40k, for W 25k. So we might want allocate to V and Z. But we also have marketing budget limit.

Let's solve.

Let’s denote remaining budget for Z,V,W: 2430000.

We need to choose z,w,v.

We can treat w as variable. Because w has lowest profit per marketing ratio, we might set w minimal (1). Then we have z+v=26.

Marketing: 40000*z + 35000*v + 25000*1 <= 2430000.

=> 40000*z + 35000*v <= 2430000 - 25000 = 2405000.

Also z+v=26.

Let's solve for maximizing profit: 60000*z + 55000*v.

We can write v = 26 - z.

Plug into marketing constraint:

40000*z + 35000*(26 - z) <= 2405000
40000*z + 910000 - 35000*z <= 2405000
(40000-35000)*z <= 2405000 - 910000
5000*z <= 1495000
z <= 299

So z <= 299, but we only need 26 max. So constraint not binding. So marketing constraint not binding. So we can allocate all 26 to V? Let's check marketing cost for 26 V: 35000*26 = 910000. Plus 25000 for w: 25000. Total marketing for Z,V,W: 910k+25k=935k. Wait we also had 40000*z? Actually if z=0, v=26, marketing 35000*26 + 25000*1 = 910k + 25k = 935k <= 2405000. So constraint not binding. So we can allocate all 26 to V to maximize profit. But we must keep z>=1? We had z>=1. Let's check. We set w=1, z>=1, v>=1. We can set z=1, v=25. That uses marketing: 40000*1 + 35000*25 + 25000*1 = 40000 + 875000 + 25000 = 940k <= 2405000. So still fine. But profit: 60000*1 + 55000*25 + 25000*1 = 60000 + 1375000 + 25000 = 1450000? Wait compute: 55000*25=1,375,000. plus 60,000 = 1,435,000. plus 25,000 = 1,460,000. That's less than if we had z=0? But z>=1. So minimal z=1. So we can set z=1, v=25, w=1. That uses 27 teams: 1+1+25=27. That's valid.

But we could consider w=1, z=1, v=25. That seems to maximize profit because v has higher profit than z. But we can also consider w=1, z=2, v=24. Profit difference: 60k*2 + 55k*24 + 25k*1 = 120k + 1,320k + 25k = 1,465k. Wait compute: 55k*24 = 1,320k. plus 120k = 1,440k. plus 25k = 1,465k. That's higher than 1,460k. So increasing z increases profit by 60k per z but reduces v by 1, losing 55k. Net increase 5k. So more z increases profit. So we want z as high as possible subject to marketing constraint.

But we found marketing constraint not binding for z up to 26. Let's check marketing if z=26, v=0? v>=1. So max z=25? Because v>=1. So z max 25, v=1, w=1. That uses marketing: 40000*25 + 35000*1 + 25000*1 = 1,000,000 + 35,000 + 25,000 = 1,060,000 <= 2405000. So still fine. So we can set z=25, v=1, w=1. Profit: 60000*25 + 55000*1 + 25000*1 = 1,500,000 + 55,000 + 25,000 = 1,580,000. That's higher.

So we can increase z to 25. Let's check if z=25, v=1, w=1, total teams: 2+1+25+1+1? Wait we have X=2, Y=1, Z=25, W=1, V=1. That sums to 30. Good.

Profit total: X=2*20k=40k, Y=1*40k=40k, Z=25*60k=1,500k, W=1*25k=25k, V=1*55k=55k. Sum: 40+40+1,500+25+55=1,660k. Wait compute: 40k+40k=80k. 80k+1,500k=1,580k. +25k=1,605k. +55k=1,660k. Yes 1,660k.

Marketing cost: X 2*20k=40k, Y 1*30k=30k, Z 25*40k=1,000k, W 1*25k=25k, V 1*35k=35k. Sum: 40+30+1,000+25+35=1,130k. That's well below 2.5M.

Thus we can allocate more teams to Z and V to use marketing budget fully? But we are limited by total teams 30. So we used all 30. So this seems feasible.

Profit per team average = 1,660k / 30 = 55,333.33... Actually 1,660,000 / 30 = 55,333.3333333. Wait 1,660,000 / 30 = 55,333.333... yes.

Is there any better allocation? We can try to increase Y beyond 1, but then X must be at least 2Y, raising X and reducing Z and V. Y has profit 40k, X 20k, Z 60k, V 55k. The ratio of Y to X: Y gives 40k profit per team, X 20k. So increasing Y by 1 and X by at least 2 increases profit by 40k + 2*20k = 80k. But we lose 3 teams from Z/V/W. We can reallocate those 3 teams to Z or V. Suppose we lose 3 teams from Z (or V). Losing 3 Z gives -180k profit, losing 3 V gives -165k. So net change: +80k -180k = -100k if we lose 3 Z. +80k -165k = -85k if we lose 3 V. So negative. So Y >1 reduces profit. So Y=1 is optimal.

What about X bigger than 2? If X > 2Y, we might allocate more X, but X has low profit and marketing cost. That would reduce profit. So X minimal allowed: X=2.

Thus optimum likely is X=2, Y=1, Z=25, W=1, V=1. But we might consider W=1 minimal. But maybe we could allocate more W if marketing budget allows? But W has low profit per marketing ratio. But we cannot exceed team count 30. We used 30 teams. If we change W >1, we must reduce some other product. That would reduce profit. So W minimal 1.

Thus optimum solution: X=2, Y=1, Z=25, W=1, V=1.

We should confirm no better solution with different distribution of Z and V. We set z=25, v=1. What if z=24, v=2? Profit: Z 24*60k=1,440k, V 2*55k=110k. Sum = 1,550k. Compare to z=25, v=1: 1,500k + 55k = 1,555k? Wait compute: z=25 => 1,500k; v=1 => 55k; sum 1,555k. So z=25,v=1 yields 1,555k. z=24,v=2 yields 1,440k + 110k = 1,550k. So lower by 5k. So z=25,v=1 is better. z=23,v=3: 1,380k + 165k = 1,545k. Lower. So best is z=25,v=1.

What about z=25,v=1,w=1 is optimum.

Thus average profit 1,660k / 30 = 55,333.33... The solver will produce integer variables but objective value may be integer 1,660,000? Wait total profit is 1,660,000. So average profit per team = 1,660,000 / 30 = 55,333.333333. If we print as float, maybe 55333.33333333333. But they might expect integer? Let's examine typical tasks: They ask "Print ONLY the optimal objective value." Usually they want the optimal value of the objective function. Here the objective function we defined is sum of profits. But the statement says "maximize the average net profit per team." So objective value should be average net profit per team. So we should compute that and print. So average net profit per team is 55,333.3333333. They might want integer? But average net profit may be fractional.

We could print as integer truncated? But no guidance. Let's print as integer if it's integer else as float with maybe 2 decimal places? Many problems ask to print the objective value exactly. We can print as integer if divisible by 30? But 1,660,000 / 30 = 55,333.333333. Not integer. So we should print a float. Use maybe print(avg_profit). That will produce something like 55333.33333333333. That might be accepted.

But we might also compute objective as total profit / total teams. That is average. So print that.

Alternatively we could define objective as average directly: (profit per team * x_i)/30. But solver expects linear objective, but we can multiply by 1/30 constant. It's fine.

But we need to ensure objective is linear: average = (sum_i profit_i * x_i)/30. That's linear but with constant denominator. We can set objective as sum_i profit_i * x_i and then compute average after solving.

Ok.

Edge: We must print "No Best Solution" if infeasible or unbounded. For this problem, it's feasible.

Implementation details:

We'll import from ortools.linear_solver import pywraplp.

Set solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING).

Define variables as integers: solver.IntVar(1, 30, 'x_X') etc. Actually lower bound 1, upper bound 30.

Add constraints.

After solving, compute objective_value = solver.Objective().Value() / 30. Or compute manually.

Print objective_value. Use print with maybe formatting to avoid trailing zeros? Print as float.

We can use print(f"{objective_value:.6f}")? But not required. I'll just print objective_value. But we might want to print integer if it's integer. But we can just print objective_value.

However, if we print float, the output might contain many decimal places. But typical tasks accept that.

Alternatively, we can round to 0 decimal places? But no.

Better to print as integer if objective_value is close to integer, else print float. We can check if abs(round(objective_value)-objective_value)<1e-6. But not necessary.

Let's just print objective_value.

Also, we need to handle case of solver status not optimal: print "No Best Solution".

Edge: In OR-Tools, solver.Solve() returns status. Use solver.StatusName(status). But we can check status == pywraplp.Solver.OPTIMAL.

Ok.

Let's produce code.

We also need to parse the problem? Not necessary; we just hard-code data.

Let's write code:

```
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)

    # variables
    X = solver.IntVar(1, 30, 'X')
    Y = solver.IntVar(1, 30, 'Y')
    Z = solver.IntVar(1, 30, 'Z')
    W = solver.IntVar(1, 30, 'W')
    V = solver.IntVar(1, 30, 'V')

    # constraints
    solver.Add(X + Y + Z + W + V == 30)
    solver.Add(X >= 2 * Y)

    marketing_budget = 2500000
    marketing_costs = {
        X: 20000,
        Y: 30000,
        Z: 40000,
        W: 25000,
        V: 35000
    }
    solver.Add(20000 * X + 30000 * Y + 40000 * Z + 25000 * W + 35000 * V <= marketing_budget)

    # objective: maximize total profit
    profit_per_team = {
        X: 20000,
        Y: 40000,
        Z: 60000,
        W: 25000,
        V: 55000
    }
    objective = solver.Objective()
    objective.SetCoefficient(X, profit_per_team[X])
    objective.SetCoefficient(Y, profit_per_team[Y])
    objective.SetCoefficient(Z, profit_per_team[Z])
    objective.SetCoefficient(W, profit_per_team[W])
    objective.SetCoefficient(V, profit_per_team[V])
    objective.SetMaximization()

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        total_profit = objective.Value()
        avg_profit = total_profit / 30.0
        # print only the objective value
        # print with enough precision
        print(avg_profit)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()
```

But note: we used profit_per_team dictionary with keys X variable objects. But that's not typical; we can just set coefficients directly.

Better:

objective.SetCoefficient(X, 20000)
objective.SetCoefficient(Y, 40000)
...

Also marketing constraint: we used 20000*X etc. But we need to use solver.NumVar? Actually X is variable. So we can write 20000 * X, etc. That's fine.

But we need to import pywraplp.

Ok.

Edge: In Python, variable names cannot be used as dictionary keys easily? But we can use variable objects as keys; but not necessary.

We need to ensure the code prints objective value. Let's test quickly mentally: The solver should find solution as we found: X=2, Y=1, Z=25, W=1, V=1. Total profit 1,660,000. Divided by 30 = 55,333.33333333333. Print that.

But we should confirm solver's result: The solver may choose other optimum with same total profit? For example, X=2, Y=1, Z=25, W=1, V=1 is unique optimum? Let's check if any other combination yields same profit.

Let's see if we can exchange Z and V: Suppose we set Z=24, V=2: profit 1,550k. lower. So not optimum.

What if we set Y=1, X=2, Z=24, V=1, W=2? That gives profit: Z 1,440k, V 55k, W 2*25k=50k, plus X 40k, Y 40k. Sum: 1,585k? Wait compute: 1,440k + 55k + 50k + 40k + 40k = 1,585k. That's less than 1,660k. So not optimum.

Thus unique optimum.

Thus solver will produce that.

Ok.

Let's produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver('solve',
                             pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)

    # Decision variables: number of teams for each product
    X = solver.IntVar(1, 30, 'X')  # AppX
    Y = solver.IntVar(1, 30, 'Y')  # AppY
    Z = solver.IntVar(1, 30, 'Z')  # AppZ
    W = solver.IntVar(1, 30, 'W')  # AppW
    V = solver.IntVar(1, 30, 'V')  # AppV

    # Total teams constraint
    solver.Add(X + Y + Z + W + V == 30)

    # AppX must have at least twice as many teams as AppY
    solver.Add(X >= 2 * Y)

    # Marketing budget constraint
    marketing_budget = 2_500_000
    solver.Add(20000 * X + 30000 * Y + 40000 * Z + 25000 * W + 35000 * V <= marketing_budget)

    # Objective: maximize total profit (sum of profit per team * teams)
    objective = solver.Objective()
    objective.SetCoefficient(X, 20000)   # profit per team for AppX
    objective.SetCoefficient(Y, 40000)   # AppY
    objective.SetCoefficient(Z, 60000)   # AppZ
    objective.SetCoefficient(W, 25000)   # AppW
    objective.SetCoefficient(V, 55000)   # AppV
    objective.SetMaximization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        total_profit = objective.Value()
        avg_profit = total_profit / 30.0
        print(avg_profit)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

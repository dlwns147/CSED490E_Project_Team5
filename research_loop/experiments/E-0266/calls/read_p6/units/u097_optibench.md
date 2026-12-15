# optibench-603 seed 3 (optibench) group FIXED
gold 15.00000 | CHEAP answer 1500.0 | THINK answer 15.0

## Problem
A company produces four types of gadgets: G1, G2, G3, and G4, and a new type of gadget G5. They need to determine the quantities of each gadget to produce. For G2, the revenue per unit is $60, the production time per unit is 3 hours, and the material cost per unit is $25. For G3, the revenue per unit is $70, the production time per unit is 4 hours, and the material cost per unit is $30. For G4, the revenue per unit is $80, the production time per unit is 5 hours, and the material cost per unit is $35. For G5, the revenue per unit is $90, the production time per unit is 6 hours, and the material cost per unit is $40. The company only has one production line and can only produce one gadget at a time. The company wants to maximize the profit efficiency (profit per hour of production time). The company has a limited production time of 100 hours. The company has a budget of $5000 for material costs. To meet market demand, the company needs to produce at least 40 gadgets in total. For G1, the revenue per unit is $50, the production time per unit is 2 hours, and the material cost per unit is $20.

## CHEAP code (no reasoning)
```python
#!/usr/bin/env python3
from ortools.sat.python import cp_model
import sys

def main():
    # Data
    rev =   [50, 60, 70, 80, 90]
    time =  [2,  3,  4,  5,  6]
    cost =  [20, 25, 30, 35, 40]
    profit = [rev[i] - cost[i] for i in range(5)]

    # Create model
    model = cp_model.CpModel()

    # Decision variables: integer number of each gadget
    x = [model.NewIntVar(0, 1000, f'x{i}') for i in range(5)]

    # Constraints
    # Production time limit
    model.Add(sum(time[i] * x[i] for i in range(5)) <= 100)
    # Material cost limit
    model.Add(sum(cost[i] * x[i] for i in range(5)) <= 5000)
    # Minimum total gadgets
    model.Add(sum(x[i] for i in range(5)) >= 40)

    # Objective: maximize total profit
    model.Maximize(sum(profit[i] * x[i] for i in range(5)))

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        total_profit = sum(profit[i] * solver.Value(x[i]) for i in range(5))
        print(total_profit)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (2059 tokens)
We need to write a Python program that sets up optimization problem: maximize profit efficiency = profit per hour of production time. Profit per unit = revenue - material cost. But we need profit efficiency: (total profit)/(total production time). That's a fractional objective, non-linear. But we can transform: maximize ratio. We can handle as linear fractional programming: maximize (c^T x) / (a^T x). Equivalent to maximize t subject to c^T x >= t * a^T x, with a^T x >0. Or we can maximize t with constraints. So we can use linear programming with CP-SAT? But CP-SAT supports linear constraints but not ratio. However we can use linear programming solver like OR-Tools linear solver with SCIP. But ratio is linear fractional; we can linearize by introducing variable t and constraint c^T x >= t * a^T x. But t is variable. Then we maximize t. This is linear but with product t*a^T x? Wait: constraint is linear: c^T x >= t * a^T x. But t times a^T x is product of variable t and expression a^T x, which is bilinear if a^T x is variable. That's not linear. But we can fix denominator: we can maximize ratio by using substitution: maximize profit efficiency = (total profit) / (total time). Let t = total time. Then objective: maximize (total profit)/t. Not linear. Alternatively we can maximize total profit subject to average profit per hour constraint? Wait: objective is ratio; we can use linear fractional programming approach: maximize (c^T x) / (a^T x). Equivalent to maximize c^T x subject to a^T x = 1? Not exactly; we can scale. Actually we can convert to maximize c^T x subject to a^T x <= 1, but we also have constraints on total time <= 100. But we also need at least 40 gadgets. Hmm.

Alternate: We can compute profit efficiency as total profit / total time. Since total time <= 100, maximizing ratio may lead to using full time? But we also have material cost budget 5000, at least 40 gadgets. So we can solve by enumeration? Use integer programming with objective maximize ratio: we can use linear programming with ratio as variable using linear fractional programming: maximize t, subject to c^T x >= t * a^T x, a^T x > 0. This is bilinear. But we can use linear programming with param t and solve via linear programming by binary search on t. Since t is objective value, we can binary search feasible t. For each t, we check if there exists feasible x such that c^T x >= t * a^T x. This is linear constraints. So we can do binary search on t. Use linear solver to test feasibility. Since variables are integers? Problem: gadget counts likely integer. So we need integer variables. We'll use CP-SAT to check feasibility for each t. We can binary search t over a range [0, max possible profit per hour]. Upper bound: profit per unit / time: For each gadget compute profit per hour: (revenue - cost) / time. For G5: (90-40)/6=50/6≈8.33. G4: (80-35)/5=45/5=9. G3: (70-30)/4=40/4=10. G2: (60-25)/3=35/3≈11.67. G1: (50-20)/2=30/2=15. So maximum possible is 15. So t in [0,15]. Binary search with tolerance 1e-4. For each t, solve feasibility: maximize 0 subject to constraints: profit >= t * time. profit= sum (revenue-cost)*x. time= sum time_per_unit*x. Also constraints: time <= 100, material cost <=5000, total gadgets >=40, variables non-negative integer. Use CP-SAT to solve feasibility.

We need to find maximum t. We'll binary search for 50 iterations. At each step, create CP-SAT model, add constraints, and call Solve() with a small time limit maybe. But CP-SAT is fine.

Alternatively, we can use OR-Tools linear solver with MILP. We'll use CP-SAT. We'll need to handle big numbers: profit and time integers, t is real. Constraint c^T x >= t * a^T x is non-linear. CP-SAT cannot handle non-linear. But we can linearize by using t as integer? Not possible. Instead we can convert to linear constraints by scaling t to rational? Wait we can't use product of variable t and linear expression. So we need to use binary search and treat t as constant in each feasibility check: we set constraint: profit >= t * time. Here t is constant from binary search. But time is variable, product of t and time is constant times variable: that's linear. Good. So we can use CP-SAT.

So algorithm:

- Read nothing, just compute.
- Compute profit per unit for each gadget: G1: 30, G2:35, G3:40, G4:45, G5:50.
- Time per unit: 2,3,4,5,6.
- Material cost per unit: 20,25,30,35,40.

Define variables x1..x5 integer >=0.

Constraints:
- sum(time_i * x_i) <= 100
- sum(cost_i * x_i) <= 5000
- sum(x_i) >= 40

Feasibility for given t: sum(profit_i * x_i) >= t * sum(time_i * x_i)

We binary search t.

Edge: If no feasible solution at all, print "No Best Solution".

Feasibility: We also need to check if any solution exists ignoring t. Solve feasibility with CP-SAT: set up constraints same but without ratio constraint. If unsat, print No Best Solution.

If feasible, binary search.

Implementation details: Use cp_model.CpModel. Variables are IntVar with domain [0, big]. Upper bound for each variable: limited by time and cost constraints. For time: max per unit time 6, so at most floor(100/2)=50 units if G1. For cost: 20 min cost per unit, so at most floor(5000/20)=250. So upper bound 250. We'll set each variable upper bound 250.

Feasibility check: use solver.Solve with no objective, just check SAT. Use solver.parameters.max_time_in_seconds = 1 maybe.

Binary search: low=0, high=15. For 60 iterations: mid=(low+high)/2. Build model with ratio constraint using mid. If solver finds SAT, low=mid; else high=mid. After binary search, print low with high precision maybe 6 decimal? Problem says print only optimal objective value. Should we print with default float? We'll print with 6 decimal places maybe. But they didn't specify formatting. We'll print as number. Use print("{:.6f}".format(low)).

Edge: If solver finds solution at high=15? We'll binary search.

Check feasibility of any solution: Build model with only constraints (no ratio). If unsat, print "No Best Solution".

Return.

Let's code.

We'll need to import ortools.sat.python.cp_model. Use cp_model.CpModel().

We need to convert real numbers to integer? t is real. Constraint: profit >= t * time. t * time is real. CP-SAT supports linear constraints with coefficients integers. But t is real, so t*time is real; we need integer coefficients. We can multiply both sides by a common denominator to make integer. But t is double; we can use model.AddScaledLinearConstraint? Actually CP-SAT supports linear constraints with integer coefficients. But if we have a real constant, we can convert to integer by scaling. For each constraint, we can multiply both sides by 1000 maybe to avoid floating rounding. Approach: Instead of using t directly, we can treat t as rational with denominator 1000. For each t we compute t_scaled = int(t * 1000). Then constraint: profit * 1000 >= t_scaled * time. Both sides integers. This is linear. But we must ensure scaling doesn't introduce errors. We'll use scaling factor 1000.

Thus for each feasibility test: t_scaled = int(mid * 1000 + 0.5). Then add constraint: sum(profit_i * 1000 * x_i) >= t_scaled * sum(time_i * x_i). profit_i and time_i are integers. So left side: sum(profit_i * 1000 * x_i) integer. Right side: t_scaled * sum(time_i * x_i) integer.

We also need to ensure t_scaled not too large: mid <=15, so t_scaled <=15000.

Implement.

Time constraints: sum(time_i * x_i) <= 100. We'll use IntVar.

Material cost: sum(cost_i * x_i) <= 5000.

Total gadgets: sum(x_i) >= 40.

All good.

Let's code.

Check for feasibility: create solver, add constraints, call solver.Solve. If status == cp_model.FEASIBLE or OPTIMAL, feasible.

During binary search, we just need feasibility. So we don't need objective.

Ok.

Return final objective value low. If low < 1e-6? But still feasible. We'll print low.

Edge: if any solution exists but ratio may be 0? But we need maximize ratio; if no positive ratio? but there is at least one feasible with profit>0? Profit per unit all positive, so ratio positive.

Let's produce final code.

## THINK code
```python
import sys
from ortools.sat.python import cp_model

def solve():
    # Data for each gadget: (revenue, time, material cost)
    gadgets = {
        'G1': (50, 2, 20),
        'G2': (60, 3, 25),
        'G3': (70, 4, 30),
        'G4': (80, 5, 35),
        'G5': (90, 6, 40)
    }

    # Precompute profit per unit and store integer values
    profit = {k: rev - cost for k, (rev, _, cost) in gadgets.items()}
    time   = {k: t for k, (_, t, _) in gadgets.items()}
    cost   = {k: c for k, (_, _, c) in gadgets.items()}

    # Upper bound for each variable (based on time and material budget)
    U = 250  # safe upper bound

    # Helper to check feasibility for a given ratio t (float)
    def is_feasible(t):
        model = cp_model.CpModel()
        vars = {}
        for k in gadgets:
            vars[k] = model.NewIntVar(0, U, k)

        # Total time constraint
        total_time = sum(time[k] * vars[k] for k in gadgets)
        model.Add(total_time <= 100)

        # Material cost constraint
        total_cost = sum(cost[k] * vars[k] for k in gadgets)
        model.Add(total_cost <= 5000)

        # Minimum total gadgets
        total_gadgets = sum(vars[k] for k in gadgets)
        model.Add(total_gadgets >= 40)

        # Profit efficiency constraint: profit >= t * time
        # Scale to avoid floating point: multiply both sides by 1000
        t_scaled = int(t * 1000 + 0.5)  # round to nearest integer
        left = sum(profit[k] * 1000 * vars[k] for k in gadgets)
        right = t_scaled * total_time
        model.Add(left >= right)

        solver = cp_model.CpSolver()
        solver.parameters.max_time_in_seconds = 1.0
        status = solver.Solve(model)
        return status in (cp_model.FEASIBLE, cp_model.OPTIMAL)

    # First check if any feasible solution exists
    if not is_feasible(0.0):
        print("No Best Solution")
        return

    # Binary search for maximum t
    low, high = 0.0, 15.0  # upper bound from profit/time analysis
    for _ in range(60):
        mid = (low + high) / 2.0
        if is_feasible(mid):
            low = mid
        else:
            high = mid

    print(f"{low:.6f}")

if __name__ == "__main__":
    solve()

```

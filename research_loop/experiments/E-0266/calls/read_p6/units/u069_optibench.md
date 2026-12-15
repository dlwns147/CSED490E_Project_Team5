# optibench-603 seed 2 (optibench) group FIXED
gold 15.00000 | CHEAP answer 1500.0 | THINK answer 15.0

## Problem
A company produces four types of gadgets: G1, G2, G3, and G4, and a new type of gadget G5. They need to determine the quantities of each gadget to produce. For G2, the revenue per unit is $60, the production time per unit is 3 hours, and the material cost per unit is $25. For G3, the revenue per unit is $70, the production time per unit is 4 hours, and the material cost per unit is $30. For G4, the revenue per unit is $80, the production time per unit is 5 hours, and the material cost per unit is $35. For G5, the revenue per unit is $90, the production time per unit is 6 hours, and the material cost per unit is $40. The company only has one production line and can only produce one gadget at a time. The company wants to maximize the profit efficiency (profit per hour of production time). The company has a limited production time of 100 hours. The company has a budget of $5000 for material costs. To meet market demand, the company needs to produce at least 40 gadgets in total. For G1, the revenue per unit is $50, the production time per unit is 2 hours, and the material cost per unit is $20.

## CHEAP code (no reasoning)
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: number of each gadget to produce (integer, >=0)
    G1 = solver.IntVar(0, solver.infinity(), 'G1')
    G2 = solver.IntVar(0, solver.infinity(), 'G2')
    G3 = solver.IntVar(0, solver.infinity(), 'G3')
    G4 = solver.IntVar(0, solver.infinity(), 'G4')
    G5 = solver.IntVar(0, solver.infinity(), 'G5')

    # Parameters
    rev  = [50, 60, 70, 80, 90]
    time = [2, 3, 4, 5, 6]
    cost = [20, 25, 30, 35, 40]

    # Constraints
    # Total production time <= 100 hours
    solver.Add(G1*time[0] + G2*time[1] + G3*time[2] + G4*time[3] + G5*time[4] <= 100)

    # Material budget <= 5000
    solver.Add(G1*cost[0] + G2*cost[1] + G3*cost[2] + G4*cost[3] + G5*cost[4] <= 5000)

    # Minimum total gadgets >= 40
    solver.Add(G1 + G2 + G3 + G4 + G5 >= 40)

    # Objective: maximize total profit (revenue - material cost)
    profit = [rev[i] - cost[i] for i in range(5)]
    solver.Maximize(G1*profit[0] + G2*profit[1] + G3*profit[2] + G4*profit[3] + G5*profit[4])

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(solver.Objective().Value())
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

## THINK reasoning (1593 tokens)
We need to write a Python program that models this optimization problem.

We have 5 gadget types: G1, G2, G3, G4, G5. Variables: number of units produced for each type: x1, x2, x3, x4, x5. Likely integer variables because units. Problem: maximize profit efficiency: profit per hour of production time. Profit per unit = revenue - material cost? Actually profit = revenue - material cost? Yes. So profit per unit: G1: 50-20=30; G2: 60-25=35; G3: 70-30=40; G4: 80-35=45; G5: 90-40=50.

Production time per unit: G1:2, G2:3, G3:4, G4:5, G5:6. Material cost per unit: given.

Constraints:
- total production time <= 100 hours.
- total material cost <= 5000.
- total gadgets produced >= 40.
- Only one production line, produce one at a time: that means they can't produce multiple at same time, but since production time is additive, this constraint is already captured by time constraint. So no additional constraint.

Goal: maximize profit efficiency: profit per hour of production time. Profit per hour = total profit / total production time. That's a fractional objective: maximize (sum profit_i * xi) / (sum time_i * xi). That's a ratio optimization. This is a nonlinear fractional objective. But we can transform to linear by using a variable for efficiency and maximizing it with constraint that efficiency <= profit/time. Equivalent to maximize t such that t * total_time <= total_profit. Since t is variable to maximize, we can linearize: maximize t subject to t * sum(time_i * xi) <= sum(profit_i * xi). All variables nonnegative integers.

This is a linear fractional program that can be linearized as above. However, the inequality involves t times sum(time_i*xi). That's a bilinear term t * sum(time_i*xi). But we can rewrite as: sum(profit_i * xi) - t * sum(time_i * xi) >= 0. This is still bilinear because t times sum(time_i *xi). But we can treat t as variable and xi as variables. So it's a linear fractional programming problem but can be solved by Dinkelbach's algorithm or by converting to linear via change of variables: Let y_i = t * xi? Wait we can treat t as variable and the product t * xi is bilinear. So not linear.

But we can use a solver that handles nonlinear. But we can also solve by enumerating possible t values? Since we only have 5 variables, we could solve as a linear program with variable t and constraint that t <= profit/time for each feasible solution. But that's not linear. Alternatively, we can use a nonlinear solver. Since we have integer variables, we could use CP-SAT which handles linear constraints only. But objective is nonlinear. However, we can transform to maximize profit per hour by maximizing profit subject to total_time <= 100? Wait that would maximize profit not efficiency. But the requirement is maximize profit efficiency. So we need fractional objective.

We could solve by enumerating all feasible integer solutions and compute efficiency. But the search space is huge: each variable can be up to 100/2=50 for G1, etc. But maybe we can brute force with nested loops? 5 variables with constraints: time <= 100, cost <= 5000, total >= 40. We can loop over x1 from 0 to 50, x2 0-33, etc. That's maybe 51*34*... but still large: 51*34*25*20*16 ~ 8.8 million. That's okay for brute force. But we can prune with time constraint.

But we can use integer programming solver with non-linear objective? For example, use scipy.optimize? Not straightforward.

Alternatively, we can use linear programming with variable t and add constraints t * time_i <= profit_i? Wait we can express: profit per hour <= t? Actually we want t <= profit per hour. So we want to maximize t such that for all feasible solutions, t <= profit/time. But to enforce that, we need to ensure t <= profit/time for the chosen xi. That's equivalent to t * sum(time_i * xi) <= sum(profit_i * xi). That's bilinear but if we treat t as variable and xi as decision variables, it's a bilinear constraint. We can linearize by introducing new variable z = t * sum(time_i * xi). But t and sum(time_i*xi) are both variables. Not linear.

We can instead use a linear programming with binary variables for possible t values? We could discretize t. But simpler: brute force enumeration.

Given the small size, brute force enumeration with loops and constraints is fine. We'll compute max efficiency.

We need to print only the optimal objective value (efficiency). If no solution, print "No Best Solution".

We need to ensure we handle integer units.

Let's implement enumeration using loops, but we can use nested loops with pruning: for each x1 in range(max_x1+1): compute time used so far, cost used, etc. Then loop x2, etc. Use early break if time > 100 or cost > 5000 or partial time > 100 etc. Also we need at least 40 units total. So at end compute.

We can compute max_efficiency as -inf. If found, print value with maybe 6 decimal places? Problem says print ONLY the optimal objective value. No formatting specified. We can print as float with default representation. But better to print with maybe 6 decimal places. Let's print as float with 6 decimal places.

Edge: If no feasible solution, print "No Best Solution".

Let's compute max_x1 = min(100//2, 5000//20, 5000//20? Actually cost limit: 5000//20=250. But time limit 100//2=50. So max_x1=50. For x2: time limit 100//3=33, cost limit 5000//25=200. So 33. x3: time limit 25, cost limit 166. x4: time limit 20, cost limit 142. x5: time limit 16, cost limit 125.

We can loop.

We can compute profit per hour for each type: 30/2=15, 35/3≈11.6667, 40/4=10, 45/5=9, 50/6≈8.3333.

But we still need to compute overall efficiency.

Let's implement.

Compute total_time = 2*x1+3*x2+4*x3+5*x4+6*x5
total_cost = 20*x1+25*x2+30*x3+35*x4+40*x5
total_gadgets = x1+x2+x3+x4+x5
total_profit = 30*x1+35*x2+40*x3+45*x4+50*x5
If total_time <=100 and total_cost <=5000 and total_gadgets >=40:
efficiency = total_profit/total_time
Update max.

Time complexity: 51*34*26*21*17 ~ 8 million. That's fine.

Let's implement.

Edge: total_time might be 0? But with total_gadgets >=40, time>0.

If no feasible, print "No Best Solution".

Ok.

Let's produce final code.

## THINK code
```python
#!/usr/bin/env python3
import sys

def main():
    # Parameters
    rev = [50, 60, 70, 80, 90]          # revenue per unit
    time = [2, 3, 4, 5, 6]              # production time per unit
    cost = [20, 25, 30, 35, 40]         # material cost per unit
    profit = [rev[i] - cost[i] for i in range(5)]

    # Bounds from constraints
    max_time = 100
    max_cost = 5000
    min_units = 40

    max_x = [max_time // t for t in time]
    max_x[0] = min(max_x[0], max_cost // cost[0])
    max_x[1] = min(max_x[1], max_cost // cost[1])
    max_x[2] = min(max_x[2], max_cost // cost[2])
    max_x[3] = min(max_x[3], max_cost // cost[3])
    max_x[4] = min(max_x[4], max_cost // cost[4])

    best_efficiency = None

    for x1 in range(max_x[0] + 1):
        time1 = time[0] * x1
        cost1 = cost[0] * x1
        profit1 = profit[0] * x1
        if time1 > max_time or cost1 > max_cost:
            break
        for x2 in range(max_x[1] + 1):
            time2 = time1 + time[1] * x2
            cost2 = cost1 + cost[1] * x2
            profit2 = profit1 + profit[1] * x2
            if time2 > max_time or cost2 > max_cost:
                break
            for x3 in range(max_x[2] + 1):
                time3 = time2 + time[2] * x3
                cost3 = cost2 + cost[2] * x3
                profit3 = profit2 + profit[2] * x3
                if time3 > max_time or cost3 > max_cost:
                    break
                for x4 in range(max_x[3] + 1):
                    time4 = time3 + time[3] * x4
                    cost4 = cost3 + cost[3] * x4
                    profit4 = profit3 + profit[3] * x4
                    if time4 > max_time or cost4 > max_cost:
                        break
                    for x5 in range(max_x[4] + 1):
                        total_time = time4 + time[4] * x5
                        total_cost = cost4 + cost[4] * x5
                        total_profit = profit4 + profit[4] * x5
                        total_units = x1 + x2 + x3 + x4 + x5
                        if total_time > max_time or total_cost > max_cost:
                            break
                        if total_units < min_units:
                            continue
                        if total_time == 0:
                            continue
                        efficiency = total_profit / total_time
                        if best_efficiency is None or efficiency > best_efficiency:
                            best_efficiency = efficiency

    if best_efficiency is None:
        print("No Best Solution")
    else:
        # Print with default precision
        print(best_efficiency)

if __name__ == "__main__":
    main()

```

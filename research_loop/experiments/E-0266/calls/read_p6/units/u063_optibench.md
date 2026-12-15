# optibench-213 seed 1 (optibench) group FIXED
gold 45500.0 | CHEAP answer 50110.0 | THINK answer 45500.0

## Problem
Four-product T-shirt/sweatshirt manufacturing company. Must complete production within 72 hours Truck capacity = 1,200 standard sized boxes. Standard size box holds12 T-shirts. One-dozen sweatshirts box is three times size of standard box. $25,000 available for a production run.  500 dozen blank T-shirts and sweatshirts in stock. How many dozens (boxes) of each type of shirt to produce for maximizing profit? Resource requirements for the product mix example. Processing Time (hr) Per dozen, Cost ($) per dozen, Profit ($) per dozen. Sweatshirt -F: 0.10 $36 $90. Sweatshirt - B/F:0.25 48 125. T-shirt - F:0.08 25 45. T-shirt - B/F: 0.21 35 65.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: dozens of each product
    x1 = solver.IntVar(0, solver.infinity(), 'sweatshirt_F')
    x2 = solver.IntVar(0, solver.infinity(), 'sweatshirt_BF')
    x3 = solver.IntVar(0, solver.infinity(), 'tshirt_F')
    x4 = solver.IntVar(0, solver.infinity(), 'tshirt_BF')

    # Constraints
    # Production time (hrs)
    solver.Add(0.10 * x1 + 0.25 * x2 + 0.08 * x3 + 0.21 * x4 <= 72)

    # Truck capacity in standard boxes
    solver.Add(x1 + x2 + 3 * x3 + 3 * x4 <= 1200)

    # Stock availability (dozens)
    solver.Add(x1 + x2 + x3 + x4 <= 500)

    # Budget
    solver.Add(36 * x1 + 48 * x2 + 25 * x3 + 35 * x4 <= 25000)

    # Objective: maximize profit
    profit = 90 * x1 + 125 * x2 + 45 * x3 + 65 * x4
    solver.Maximize(profit)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(solver.Objective().Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (5591 tokens)
We need to interpret the problem: Four-product T-shirt/sweatshirt manufacturing company. Must complete production within 72 hours. Truck capacity = 1,200 standard sized boxes. Standard size box holds 12 T-shirts. One-dozen sweatshirts box is three times size of standard box. $25,000 available for a production run. 500 dozen blank T-shirts and sweatshirts in stock. How many dozens (boxes) of each type of shirt to produce for maximizing profit? Resource requirements for the product mix example. Processing Time (hr) Per dozen, Cost ($) per dozen, Profit ($) per dozen.

We have 4 products: Sweatshirt-F (S_F), Sweatshirt-B/F (S_BF), T-shirt-F (T_F), T-shirt-B/F (T_BF). Each is per dozen? The resource requirements: time per dozen, cost per dozen, profit per dozen. For each product, we have:

Sweatshirt -F: Time 0.10 hr per dozen, Cost $36 per dozen, Profit $90 per dozen.
Sweatshirt - B/F: 0.25 hr per dozen, Cost $48 per dozen, Profit $125 per dozen.
T-shirt - F: 0.08 hr per dozen, Cost $25 per dozen, Profit $45 per dozen.
T-shirt - B/F: 0.21 hr per dozen, Cost $35 per dozen, Profit $65 per dozen.

We need to decide how many dozens (boxes) of each type to produce. But the boxes: Standard sized box holds 12 T-shirts. One-dozen sweatshirts box is three times size of standard box. Wait: One-dozen sweatshirts box is 3 times size of standard box. That implies that a sweatshirt box holds 12 sweatshirts? Actually, "One-dozen sweatshirts box is three times size of standard box." Means that a box for sweatshirts is three times as big as a standard box. Standard box holds 12 T-shirts. So sweatshirts box holds 12 sweatshirts? But it's 3 times size: maybe it holds 36 sweatshirts? But they mention "one-dozen sweatshirts box" meaning a box that holds a dozen sweatshirts. That box is 3 times size of standard box. So the box volume is 3 times, but holds a dozen sweatshirts. So the box capacity in terms of standard boxes: 1 sweatshirt box equals 3 standard boxes. So truck capacity of 1200 standard boxes means we can load at most 1200 standard boxes, or equivalently 1200/3 = 400 sweatshirt boxes? Actually, if a sweatshirt box is 3 standard boxes, then one sweatshirt box counts as 3 standard boxes capacity. So if we load x sweatshirt boxes, that uses 3x standard box capacity. Similarly, T-shirt boxes each use 1 standard box. So constraint: 1* (# of T-shirt boxes) + 3* (# of sweatshirt boxes) <= 1200.

But careful: "How many dozens (boxes) of each type of shirt to produce" They say "Dozens (boxes)". So each product's decision variable is number of dozens (boxes). So we decide number of dozens of each product. But the time and cost and profit are per dozen. So decision variable x_i is number of dozens. We also have stock of 500 dozen blank T-shirts and sweatshirts in stock. That likely means we cannot produce more than 500 dozen of each type? Wait, 500 dozen blank T-shirts and sweatshirts in stock. That might mean we have 500 dozen blank T-shirts and 500 dozen blank sweatshirts. But we produce shirts, each shirt uses 1 blank of that type. So we cannot produce more than 500 dozen of T-shirts and 500 dozen of sweatshirts. But we have 4 product types: T-shirt-F, T-shirt-B/F, Sweatshirt-F, Sweatshirt-B/F. So the total dozens of T-shirt products cannot exceed 500 (since we only have 500 dozen blanks). Similarly, total dozens of sweatshirt products cannot exceed 500. So constraints: T_F + T_BF <= 500. Sweatshirt_F + Sweatshirt_BF <= 500.

Also we have processing time constraint: total time <= 72 hours. So sum_i (time_i * x_i) <= 72.

Also cost constraint: total cost <= 25000.

Goal: maximize profit: sum_i (profit_i * x_i).

All decision variables must be non-negative integers? Since it's number of dozens, likely integer. We can formulate as integer programming. But we can also treat as continuous? But it's integer but we can use integer solver. Let's use OR-Tools CP-SAT or MILP with SCIP.

We need to output only the optimal objective value (profit). If infeasible or unbounded, print "No Best Solution".

We need to produce code that solves. We'll use OR-Tools with pywraplp, which uses SCIP.

Define variables: x1 = Sweatshirt_F dozens, x2 = Sweatshirt_BF dozens, x3 = T_F dozens, x4 = T_BF dozens. All integer >=0.

Constraints:

1. Time: 0.10*x1 + 0.25*x2 + 0.08*x3 + 0.21*x4 <= 72.

2. Truck capacity: 3*(x1 + x2) + 1*(x3 + x4) <= 1200. Because each sweatshirt box counts 3 standard boxes. Wait: Is each sweatshirt box a dozen sweatshirts? Yes. So capacity uses 3 boxes per sweatshirt box.

3. Cost: 36*x1 + 48*x2 + 25*x3 + 35*x4 <= 25000.

4. Stock: x1 + x2 <= 500 (sweatshirts blanks). x3 + x4 <= 500 (T-shirt blanks).

Objective: maximize profit: 90*x1 + 125*x2 + 45*x3 + 65*x4.

All constraints linear.

We can solve with MILP.

Edge: maybe they want dozens of boxes, but we used dozens. Good.

Potential issue: using integer variables with continuous coefficients may cause fractional times etc. But it's fine.

We need to print only optimal objective value. If no solution, print "No Best Solution".

Let's implement with OR-Tools.

Implementation details:

- Use from ortools.linear_solver import pywraplp.

- Create solver = pywraplp.Solver('Solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)

- Variables: x1 = solver.IntVar(0, solver.infinity(), 'x1'), etc.

- Add constraints.

- Solve.

- Check status: if status == pywraplp.Solver.OPTIMAL: print objective value. Else: print "No Best Solution".

But we need to be careful: if problem is unbounded, status may be pywraplp.Solver.UNBOUNDED. But we have upper bounds (cost, time, capacity, stock). So it's bounded.

Also we need to output objective value as integer? The profit is integer multiples of dollars. Variables integer => profit integer. So print integer.

Potential rounding: But maybe solver returns floating objective. We can cast to int.

Also we need to ensure solver is available. Use SCIP. If not, fallback? But code just uses solver. Provide fallback: If solver not available, we can use cvxpy with integer? cvxpy can't handle integer? It can but slower.

But we can just use OR-Tools.

Edge: we need to ensure that we set variable bounds to integer. The solver will handle.

Let's compute manually to check if solution exists: Let's attempt to find optimum quickly.

We can solve by hand? But not necessary.

Let's approximate: profit per hour and profit per dollar? We can compute profit per hour: 90/0.10=900; 125/0.25=500; 45/0.08=562.5; 65/0.21≈309.5. So best per time is Sweatshirt-F. Next T-shirt-F, then Sweatshirt-BF, then T-shirt-BF.

Profit per cost: 90/36=2.5; 125/48≈2.604; 45/25=1.8; 65/35≈1.857. So best per cost: Sweatshirt-BF > Sweatshirt-F > T-shirt-BF > T-shirt-F.

Profit per capacity: For sweatshirts, each box uses 3 capacity. Profit per capacity: 90/3=30; 125/3≈41.67; T-shirts: 45/1=45; 65/1=65. So best per capacity: T-shirt-BF, T-shirt-F, Sweatshirt-BF, Sweatshirt-F.

Thus constraints interplay.

Let's attempt to solve quickly: We can use linear programming with integer.

We can approximate by solving continuous and then rounding.

Let's solve continuous: Use LP solver.

But we can trust solver.

Let's just write code.

Edge: we need to ensure we don't print trailing spaces or newlines beyond the value. But it's okay.

Also we need to ensure we print integer value.

Let's produce code.

Check: If solver returns OPTIMAL, we print int(profit). But if it's float with decimal .0, cast to int. But maybe solver returns 0? But we need to print.

Edge: The solver might return status INFEASIBLE or something. Then print "No Best Solution".

Also we might need to set time limit? Not necessary.

Let's produce code.

Note: We need to import sys.

Let's write:

```
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return
    ...
```

But pywraplp.Solver.CreateSolver('SCIP') returns None if not found.

But we can use pywraplp.Solver('SCIP').

We'll implement.

We'll set variable bounds: 0 to 500 for each? Actually each variable might be up to 500 (since each product can't exceed 500 dozens individually due to stock). But we can set upper bound as 500.

So IntVar(0, 500, 'x1') etc.

Now constraints:

time: solver.Add(0.10*x1 + 0.25*x2 + 0.08*x3 + 0.21*x4 <= 72).

truck: solver.Add(3*(x1 + x2) + 1*(x3 + x4) <= 1200).

cost: solver.Add(36*x1 + 48*x2 + 25*x3 + 35*x4 <= 25000).

stock: solver.Add(x1 + x2 <= 500); solver.Add(x3 + x4 <= 500).

Objective: solver.Maximize(90*x1 + 125*x2 + 45*x3 + 65*x4).

Solve.

If status == pywraplp.Solver.OPTIMAL: print int(profit). Else: print "No Best Solution".

We need to ensure profit is solver.Objective().Value().

Let's compute.

Potential issue: The solver might return profit as float with rounding errors. Use round.

Let's test quickly mentally: But we cannot run code here.

We can approximate solution manually maybe to cross-check.

Let's attempt to solve continuous with linear programming ignoring integer. Use linear programming.

Define variables continuous.

Constraints:

1) 0.10x1 + 0.25x2 + 0.08x3 + 0.21x4 <= 72.

2) 3(x1+x2)+x3+x4 <= 1200.

3) 36x1+48x2+25x3+35x4 <= 25000.

4) x1+x2 <= 500.

5) x3+x4 <= 500.

All >=0.

We want maximize 90x1+125x2+45x3+65x4.

We can solve by inspecting.

Because we have multiple constraints, the optimum may be at intersection of some constraints.

We can attempt to find best combination of two variables maybe.

Because profit per time and per cost etc.

Let's consider we might produce only T-shirt-BF because high profit per capacity. But cost per dozen 35, profit 65, time 0.21.

But we have cost limit 25000, time 72, capacity 1200, stock 500.

Let's check if we produce only T-shirt-BF: x4 <= 500 due to stock. Each uses 1 capacity. So capacity used = x4 <= 1200. So capacity not binding. Time: 0.21*x4 <= 72 => x4 <= 342.857. So time binds. Cost: 35*x4 <= 25000 => x4 <= 714.285. So time is binding. So max x4 = 342 (since integer). Profit = 65*342 = 22230. This is one candidate.

Now consider T-shirt-F only: time 0.08, cost 25, capacity 1. Time limit: 72/0.08 = 900. So capacity 1200, stock 500. So max 500 due to stock. Profit = 45*500 = 22500. Slightly higher.

Consider Sweatshirt-BF only: time 0.25, cost 48, capacity 3. Time limit: 72/0.25 = 288. Stock 500. Capacity: 3x <= 1200 => x <= 400. So time 288. Profit = 125*288 = 36000. This seems higher.

Consider Sweatshirt-F only: time 0.10, cost 36, capacity 3. Time limit: 720. Capacity: 3x <= 1200 => x <= 400. Stock 500. So capacity 400. Profit = 90*400 = 36000. So same profit as SBF? 90*400 = 36000. So both produce same profit.

So optimum might involve a mix of sweatshirts. But we must consider cost: For SBF, cost 48*288 = 13824 < 25000. For SF, cost 36*400 = 14400 < 25000. So cost not binding.

Thus we can produce 400 SF or 288 SBF. But we might produce mix to increase profit? Let's compare profit per time: SF 900 per hour, SBF 500 per hour. So SF is better per time. So we should use SF until some other constraint binds. After 400 SF, time used = 0.10*400 = 40 hours. So still have 32 hours left. We could produce more sweatshirts? But stock of sweatshirts is 500, we used 400, so 100 left. But capacity used 3*400 = 1200, so capacity full. So capacity is binding after 400 SF. So we cannot produce more sweatshirts or T-shirts because capacity used up. But maybe we can produce T-shirts in the remaining capacity? Wait capacity uses 3 per sweatshirt, 1 per T-shirt. After 400 SF, capacity used = 1200 (3*400). So capacity full, cannot produce any T-shirts. So we used all capacity with sweatshirts. So optimum profit is 36000.

But maybe we can produce mix of sweatshirts and T-shirts to use capacity more efficiently? For example, produce fewer sweatshirts and some T-shirts. Since T-shirts use less capacity per shirt, but profit per capacity is higher for T-shirt-BF. But we must check other constraints.

Let's consider mixing T-shirt-BF and Sweatshirt-F.

Let x1 = SF, x4 = T_BF. Constraints:

Capacity: 3x1 + x4 <= 1200.

Time: 0.10x1 + 0.21x4 <= 72.

Stock: x1 <= 500; x4 <= 500.

Cost: 36x1 + 35x4 <= 25000.

Goal: 90x1 + 65x4.

We can try to solve this 2-var LP. Let's consider binding capacity and time. Solve intersection of capacity and time: 3x1 + x4 = 1200; 0.10x1 + 0.21x4 = 72. Solve.

From first: x4 = 1200 - 3x1. Substitute into time: 0.10x1 + 0.21*(1200 - 3x1) = 72 => 0.10x1 + 252 - 0.63x1 = 72 => -0.53x1 + 252 = 72 => -0.53x1 = -180 => x1 = 339.6226. Then x4 = 1200 - 3*339.6226 = 1200 - 1018.8678 = 181.1322. So approximate solution: x1=339.62, x4=181.13.

Check cost: 36*339.62 + 35*181.13 = 12234.72 + 6339.55 = 18574.27 <= 25000. Stock: x1 <=500, x4 <=500, fine.

Profit: 90*339.62 + 65*181.13 = 30566.8 + 11777.45 = 42344.25. This is higher than 36000. So mixing increases profit. But note x1 and x4 are fractional. But integer near 340 and 181? Let's compute integer approximate: x1=340, x4=181. Check constraints:

Capacity: 3*340+181=1020+181=1201 >1200, so slightly over. Try x1=339, x4=181: 3*339+181=1017+181=1198 <=1200. Time: 0.10*339 + 0.21*181 = 33.9 + 38.01 = 71.91 <=72. Cost: 36*339 + 35*181 = 12204 + 6335 = 18539 <=25000. Stock: 339 <=500, 181 <=500. Profit: 90*339 + 65*181 = 30510 + 11765 = 42275. So profit 42275 > 36000.

Thus optimum likely near that intersection. Let's check if we can produce more by adding T-shirt-F maybe. But T-shirt-F has lower profit per capacity. So probably not.

What about mixing all four? Might increase profit further? But likely not.

Let's attempt to solve LP fully: We can do a quick solving by linear programming manually or by code. But we can trust solver.

We need to output the objective value.

Let's approximate optimum profit: maybe around 42375? Let's try to compute optimum using linear programming.

We can use Python to solve, but we cannot run here. But we can approximate.

Let's consider solving LP with all four variables. Since we have four constraints plus stock, time, cost, capacity.

We can solve by considering extreme points. The optimum will be at intersection of 4 constraints (since 4 variables). We can consider candidate solutions at intersection of 4 constraints among the 6 constraints (time, cost, capacity, stock1, stock2, non-negativity). But we can brute force.

However, easier is to run solver. But we need to produce code that prints optimum. The code will run when executed. So we don't need to compute manually.

But we can test by manual: The optimum profit maybe 42375? Let's approximate with solving using linear programming in mind.

We can try to solve by eliminating variables. Let's use only two variables as we did: x1 and x4, ignoring x2 and x3. But maybe adding x2 or x3 could increase profit. Let's examine adding x2 (Sweatshirt-BF). Profit per time 500, per cost 2.604, per capacity 41.67. That's better per cost and capacity than T-shirt-F but worse per time than SF. But maybe time is not binding if we reduce some SF. Let's consider including x2.

We can try to solve 3-var LP with x1, x2, x4. But we can approximate.

Given the time is 72, capacity 1200, cost 25000, stock 500 each.

Let's treat time constraint: 0.10x1 + 0.25x2 + 0.21x4 <=72.

Capacity: 3x1 + 3x2 + x4 <=1200.

Cost: 36x1 + 48x2 + 35x4 <=25000.

Stock: x1 + x2 <=500.

Goal: 90x1 +125x2 +65x4.

We might want to fill capacity with SF and SBF and T_BF. But maybe we can replace some SF with SBF to use capacity better? But SF uses 3 capacity per dozen and 0.10 time. SBF uses 3 capacity and 0.25 time. So per capacity, SBF gives 125 profit vs SF 90. So per capacity, SBF is better. But per time, SF is better. So if time is not binding, we might use SBF more. But time may bind.

Let's check if time is binding with only SF: we used 400 SF, time 40, capacity 1200, cost 14400, profit 36000. We have 32 hours left, but capacity full. So time not binding. So capacity binds first. So we should consider using capacity more efficiently by using SBF or T_BF, which give higher profit per capacity. So optimum will use capacity fully with mix of SBF and T_BF (since they both use 1 capacity per T_BF and 3 per SBF). But SBF per capacity profit 41.67 vs T_BF 65. So T_BF better per capacity. So we want to fill capacity with T_BF as much as possible, but we also have stock limit 500. So we can produce at most 500 T_BF. That uses 500 capacity. We still have 1200-500=700 capacity left. We can fill with SBF or SF. SBF profit per capacity 125/3 ≈ 41.67. SF profit per capacity 30. So SBF better. So we should fill the remaining capacity with SBF. So produce 700 capacity of sweatshirts, which is 700/3 ≈ 233.333 dozens of sweatshirts (rounded down to 233 or 234). But we also have stock 500 for sweatshirts, so fine. But we must also satisfy time and cost.

Let's try to fill capacity with 500 T_BF (x4=500) and 233 SBF (x2=233). Capacity: 500 + 3*233 = 500 + 699 = 1199 <=1200. Time: 0.21*500 + 0.25*233 = 105 + 58.25 = 163.25 > 72. So time is binding. So we cannot produce that many T_BF. So time restricts production of high time-consuming T_BF. So we need to reduce T_BF or choose lower time options.

Thus we need to balance time.

The earlier intersection gave time and capacity binding with SF and T_BF. That gave profit 42275. Let's see if adding SBF can increase profit further.

Let's consider intersection of time, capacity, and stock1 maybe.

We can attempt to solve with all four variables using linear programming.

Alternatively, we can approximate optimum by solving LP via simplex algorithm manually? Hard.

But we can trust solver.

Thus code will produce objective value. Let's just produce code.

Edge: The solver may output optimum objective as float with many decimals. We need to print only integer. Use round.

But we should also cast to int. Let's use int(round(obj_value)). But if objective is something like 42275.0, int is fine.

If solver returns no optimal solution, print "No Best Solution".

Also, we need to ensure we import pywraplp.

Let's write code accordingly.

Potential improvements: Use cp-sat? But cp-sat is for integer but may not support objective with cost? It does.

But using MILP is easier.

Ok.

We'll produce code:

```
from ortools.linear_solver import pywraplp
import sys

def main():
    solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)
    if not solver:
        print('No Best Solution')
        return
    # decision variables: dozens of each product
    x1 = solver.IntVar(0, 500, 'Sweatshirt_F')
    x2 = solver.IntVar(0, 500, 'Sweatshirt_BF')
    x3 = solver.IntVar(0, 500, 'Tshirt_F')
    x4 = solver.IntVar(0, 500, 'Tshirt_BF')

    # constraints
    solver.Add(0.10 * x1 + 0.25 * x2 + 0.08 * x3 + 0.21 * x4 <= 72)  # time
    solver.Add(3 * (x1 + x2) + (x3 + x4) <= 1200)  # truck capacity
    solver.Add(36 * x1 + 48 * x2 + 25 * x3 + 35 * x4 <= 25000)  # cost
    solver.Add(x1 + x2 <= 500)  # stock of sweatshirts
    solver.Add(x3 + x4 <= 500)  # stock of tshirts

    # objective
    solver.Maximize(90 * x1 + 125 * x2 + 45 * x3 + 65 * x4)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        profit = solver.Objective().Value()
        print(int(round(profit)))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()
```

We should also consider the possibility that solver returns UNBOUNDED or OPTIMAL or INFEASIBLE. We'll handle accordingly.

Thus final answer: print only the objective value.

Ok.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver('solve', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)
    if not solver:
        print('No Best Solution')
        return

    # Decision variables: dozens of each product (integer, 0..500 due to stock)
    x_sf = solver.IntVar(0, 500, 'Sweatshirt_F')
    x_sbf = solver.IntVar(0, 500, 'Sweatshirt_BF')
    x_tf = solver.IntVar(0, 500, 'Tshirt_F')
    x_tbf = solver.IntVar(0, 500, 'Tshirt_BF')

    # Constraints
    # 1. Processing time (hours)
    solver.Add(0.10 * x_sf + 0.25 * x_sbf + 0.08 * x_tf + 0.21 * x_tbf <= 72)

    # 2. Truck capacity (standard boxes)
    #   Sweatshirt boxes are 3 times the size of a standard box
    solver.Add(3 * (x_sf + x_sbf) + (x_tf + x_tbf) <= 1200)

    # 3. Cost limit
    solver.Add(36 * x_sf + 48 * x_sbf + 25 * x_tf + 35 * x_tbf <= 25000)

    # 4. Stock limits for sweatshirts and t‑shirts
    solver.Add(x_sf + x_sbf <= 500)  # sweatshirts blanks
    solver.Add(x_tf + x_tbf <= 500)  # t‑shirt blanks

    # Objective: maximize profit
    solver.Maximize(90 * x_sf + 125 * x_sbf + 45 * x_tf + 65 * x_tbf)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        profit = solver.Objective().Value()
        print(int(round(profit)))
    else:
        print('No Best Solution')

if __name__ == '__main__':
    main()

```

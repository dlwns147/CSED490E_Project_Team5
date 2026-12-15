# mamo_easy-72 seed 3 (mamo) group FIXED
gold 500 | CHEAP answer 2500.0 | THINK answer 500.0

## Problem
A farmer is planning the allocation of his limited land resources to two crops: Wheat and Corn. Each unit of land (assumed to be an integer value) allocated to Wheat and Corn yield profits of \$5 and \$3 respectively. However, due to the availability of specific farming equipment and manpower constraints, he can allocate a maximum combined total of 1000 units for both crops such that twice the amount for Wheat plus four times the amount for Corn does not exceed this limit. Furthermore, because Wheat tends to bring in higher market prices, he wants to ensure that the land allocated to Wheat exceeds that allocated to Corn by at least 100 units. Given these conditions, what is the minimum profit (in dollars) that the farmer can expect from his crop cultivation plan? Please provide your answer rounded down to the nearest dollar.

## CHEAP code (no reasoning)
```python
from ortools.linear_solver import pywraplp

def main():
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print('No Best Solution')
        return

    # Variables: integer amounts of Wheat (x) and Corn (y)
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Constraints
    solver.Add(2 * x + 4 * y <= 1000)   # land usage constraint
    solver.Add(x - y >= 100)            # Wheat must exceed Corn by at least 100

    # Objective: maximize profit 5*x + 3*y
    profit = solver.Objective()
    profit.SetCoefficient(x, 5)
    profit.SetCoefficient(y, 3)
    profit.SetMaximization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Print only the optimal objective value
        print(int(profit.Value()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (985 tokens)
We need to write Python program to formulate the described LP problem.

We have integer decision variables x for wheat, y for corn. Profit: 5x + 3y. Constraints:

- 2x + 4y <= 1000 (combined limit)
- x - y >= 100 (wheat exceeds corn by at least 100)
- x, y >= 0 integer.

Goal: minimize profit? Wait the question: "minimum profit that the farmer can expect from his crop cultivation plan?" That seems to ask for minimum profit under constraints. Usually you would maximize profit, but they ask minimum profit. So we set objective minimize 5x+3y. But constraints may force certain minimal profit. There may be feasible solutions; we minimize profit. Since profit coefficients are positive, minimizing profit will push to minimal amounts of wheat and corn but subject to constraints. The lower bound constraints: x - y >= 100, and 2x+4y <=1000. Also x,y >=0.

We need to find minimal profit. Let's solve analytically.

Let y be variable. Then x >= y+100. Also 2x + 4y <= 1000 => divide by 2: x + 2y <= 500. Substitute x >= y+100 into that: y+100 + 2y <= 500 => 3y <= 400 => y <= 133.333. Since integer, y <=133. Also x >= y+100. To minimize profit 5x+3y, we want minimal x and y.

Given y, choose minimal x satisfying both constraints: x >= y+100, also x <= 500-2y (from x+2y <=500). So feasibility requires y+100 <= 500-2y => 3y <= 400 => y <= 133 (as above). For a given y, minimal x is y+100 (since it's the lower bound). So profit = 5(y+100)+3y = 5y+500+3y = 8y+500.

We want to minimize profit, so minimize y. y must be integer >=0. But also must satisfy x >= y+100. No lower bound on y except non-negativity. However we must also satisfy x+2y <=500 with x=y+100: (y+100)+2y <=500 => 3y <=400 => y <=133. So y can be as low as 0? Let's check y=0: then x=100, check 2x+4y <=1000: 2*100+0=200 <=1000 OK. Also x - y >=100: 100-0=100 OK. So y=0 feasible. Profit = 8*0+500=500.

Could we get less profit by increasing y? No, profit increases with y. So minimal profit is 500 dollars. Wait but we want to output the minimum profit. But the solver will minimize objective 5x+3y. So optimum is 500. But check if any other constraints like integer requirement: yes. So solution: x=100, y=0. Profit 500.

But is there any possibility of x negative? No, non-negative. So optimum found.

Edge: if no feasible solution, print "No Best Solution". But there is feasible solution.

We need to produce code that uses OR-Tools solver SCIP. Write solver = pywraplp.Solver('SolveMinProfit', pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING). Add variables x,y as integer. Add constraints. Minimize objective. Solve. Then if status is optimal, print objective value as int? The objective value is 500. But maybe solver returns float? We can cast to int. Use int(solver.Objective().Value()). Round down? Already integer. Print only the optimal objective value. If infeasible or unbounded, print "No Best Solution".

We need to check status codes: solver.Status() returns enumerated status: pywraplp.Solver.OPTIMAL, INFEASIBLE, UNBOUNDED, etc. So if status==pywraplp.Solver.OPTIMAL: print int(solver.Objective().Value()). Else print "No Best Solution".

Edge: We should round down if objective not integer: use math.floor.

Let's implement.

Note: The constraints: 2x+4y <= 1000: solver.Add(2*x + 4*y <= 1000). x - y >= 100: solver.Add(x - y >= 100). Non-negativity automatically from variable definition: solver.IntVar(0, solver.infinity(), 'x'). Infinity: solver.infinity().

Ok.

We'll produce final answer: Python code.

## THINK code
```python
from ortools.linear_solver import pywraplp
import math

def main():
    solver = pywraplp.Solver('min_profit',
                             pywraplp.Solver.SCIP_MIXED_INTEGER_PROGRAMMING)

    # Decision variables (integer, non‑negative)
    x = solver.IntVar(0, solver.infinity(), 'x')  # Wheat
    y = solver.IntVar(0, solver.infinity(), 'y')  # Corn

    # Constraints
    solver.Add(2 * x + 4 * y <= 1000)   # Combined land limit
    solver.Add(x - y >= 100)            # Wheat > Corn by at least 100

    # Objective: minimize profit
    solver.Minimize(5 * x + 3 * y)

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        # Objective value is guaranteed to be integral, but floor for safety
        print(int(math.floor(solver.Objective().Value())))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
